"""Email service — Flask-Mail + async Celery delivery.

Initialises Flask-Mail with SMTP config from environment variables and
provides a Celery task for async email delivery so that SMTP latency
never blocks a request.
"""

from __future__ import annotations

import logging
import smtplib
import threading
from datetime import UTC, datetime

from flask import current_app, render_template
from flask_mail import Mail, Message

from app.services.tls_health_service import ATTENTION_STATUSES as TLS_ATTENTION_STATUSES

log = logging.getLogger(__name__)

mail = Mail()


def init_mail(app) -> None:
    """Configure Flask-Mail from environment and initialise the extension."""
    app.config.setdefault("MAIL_SERVER", "localhost")
    app.config.setdefault("MAIL_PORT", 587)
    app.config.setdefault("MAIL_USE_TLS", True)
    app.config.setdefault("MAIL_USE_SSL", False)
    app.config.setdefault("MAIL_USERNAME", "")
    app.config.setdefault("MAIL_PASSWORD", "")
    mail.init_app(app)


def _uses_ses() -> bool:
    return (current_app.config.get("MAIL_BACKEND") or "smtp").strip().lower() == "ses"


def is_mail_configured() -> bool:
    """Return True if mail can be sent: a sender is set in MAIL_DEFAULT_SENDER
    (env only, no address in code) and either the SES backend (credentials come
    from the instance role) or SMTP with a non-empty MAIL_SERVER."""
    if not (current_app.config.get("MAIL_DEFAULT_SENDER") or "").strip():
        return False
    if _uses_ses():
        return True
    server = current_app.config.get("MAIL_SERVER", "")
    return bool(server and server != "localhost")


def can_send_mail() -> bool:
    """Whether an email sent now would really go out: SMTP configured, delivery
    enabled and sending not suppressed (the public demo suppresses it)."""
    return (
        is_mail_configured()
        and _email_delivery_enabled()
        and not current_app.config.get("MAIL_SUPPRESS_SEND")
    )


class SesSendError(RuntimeError):
    """An SES send failed. The text is the AWS error code only (no address)."""


_ses_clients: dict[str, object] = {}
_ses_client_lock = threading.Lock()


def _ses_client(region: str):
    """One SES v2 client per region per process. No keys are passed: boto3
    resolves the EC2 instance role through its default credential chain."""
    client = _ses_clients.get(region)
    if client is None:
        with _ses_client_lock:
            client = _ses_clients.get(region)
            if client is None:
                import boto3
                from botocore.config import Config as BotoConfig

                client = boto3.client(
                    "sesv2",
                    region_name=region,
                    config=BotoConfig(
                        retries={"max_attempts": 3, "mode": "standard"},
                        connect_timeout=5,
                        read_timeout=20,
                    ),
                )
                _ses_clients[region] = client
    return client


def reset_ses_clients() -> None:
    """Drop the cached clients. Tests only."""
    with _ses_client_lock:
        _ses_clients.clear()


def _send_via_ses(msg: Message) -> None:
    """Send the built Flask-Mail message as a raw SES v2 message, so inline
    images, Reply-To and the text/HTML parts travel exactly as over SMTP.
    Raises RuntimeError carrying the AWS error code only: the AWS message can
    echo an address."""
    from botocore.exceptions import BotoCoreError, ClientError

    if msg.has_bad_headers():
        raise SesSendError("SES send failed: BadHeaders")
    try:
        _ses_client(current_app.config.get("SES_REGION") or "ap-south-1").send_email(
            Destination={"ToAddresses": list(msg.send_to)},
            Content={"Raw": {"Data": msg.as_bytes()}},
        )
    except ClientError as exc:
        code = exc.response.get("Error", {}).get("Code", "Unknown")
        raise SesSendError(f"SES send failed: {code}") from exc
    except BotoCoreError as exc:
        raise SesSendError(f"SES send failed: {type(exc).__name__}") from exc


def _masked_recipients(to) -> str:
    """Recipients for logs with the local part hidden (a***@example.org)."""
    addresses = [to] if isinstance(to, str) else list(to or ())
    return ", ".join(
        f"{a[0]}***@{a.split('@', 1)[1]}" if "@" in a else "***" for a in addresses
    )


def _normalized_email(value: str) -> str:
    return (value or "").strip().lower()


def _email_delivery_enabled() -> bool:
    return bool(current_app.config.get("EMAIL_DELIVERY_ENABLED", True))


def _email_suppression_cache_key(to: str) -> str:
    prefix = current_app.config.get("EMAIL_SUPPRESSION_CACHE_PREFIX", "digitva_email_suppressed:")
    return f"{prefix}{_normalized_email(to)}"


def _is_suppressed_recipient(to: str) -> bool:
    from app import cache

    key = _email_suppression_cache_key(to)
    try:
        return bool(cache.get(key))
    except Exception as exc:
        log.warning("Email suppression read failed for %s: %s", _masked_recipients(to), exc)
        return False


def _mark_suppressed_email(to: str, exc: Exception) -> None:
    from app import cache

    key = _email_suppression_cache_key(to)
    ttl_seconds = int(current_app.config.get("EMAIL_SUPPRESSION_TTL_SECONDS", 60 * 60 * 24 * 14))
    payload = {
        "reason": type(exc).__name__,
        "message": str(exc),
        "suppressed_at": datetime.now(UTC).isoformat(),
    }
    try:
        cache.set(key, payload, timeout=ttl_seconds)
    except Exception as cache_exc:
        log.warning("Email suppression write failed for %s: %s", _masked_recipients(to), cache_exc)


def _should_attempt_email_delivery(to: str) -> bool:
    # A mobile-only account has no email and is never mailed
    # (docs/policy/mobile-sign-in.md); every sender passes through here.
    if not to:
        return False
    if not _email_delivery_enabled():
        log.info("Email delivery disabled by config — skipping %s", _masked_recipients(to))
        return False
    if _is_suppressed_recipient(to):
        log.warning("Email recipient is suppressed due to prior permanent failures: %s", _masked_recipients(to))
        return False
    return True


# ---------------------------------------------------------------------------
# High-level helpers (called from routes)
# ---------------------------------------------------------------------------

def can_deliver_to(to: str) -> bool:
    """True when a synchronous send to *to* would be attempted: mail is
    configured, delivery is on and the recipient is not suppressed."""
    return is_mail_configured() and _should_attempt_email_delivery(to)


def _email_link_base_url() -> str:
    """Return the scheme-qualified base URL used for links inside emails.

    Falls back to Flask's SERVER_NAME and finally to localhost.  Both config keys
    are read with `or` rather than a `.get()` default because Flask always defines
    SERVER_NAME (value None when unset), which would otherwise shadow the default.
    """
    base_url = current_app.config.get("PUBLIC_BASE_URL") or ""
    if not base_url:
        base_url = current_app.config.get("SERVER_NAME") or "localhost:5000"
    if not base_url.startswith("http"):
        base_url = "https://" + base_url
    return base_url


def send_password_reset_email(user, token: str) -> bool:
    """Queue the reset-link email via Celery. The link carries no password:
    opening it is what generates one (account-onboarding-and-passwords.md
    section 6), so it is safe in the broker."""

    reset_url = f"{_email_link_base_url()}/vaauth/reset-password/{token}"

    if not _should_attempt_email_delivery(user.email):
        return False

    _dispatch_email.delay(
        to=user.email,
        subject="Reset Your DigitVA Password",
        template_name="emails/reset_password",
        context={"name": user.name, "reset_url": reset_url},
    )
    return True


def login_page_url() -> str:
    """The sign-in page address: the only link a password email carries."""
    return f"{_email_link_base_url()}/vaauth/valogin"


def send_password_email(user, password: str) -> None:
    """Send a server-generated *password* to the user's email *synchronously*,
    never through Celery, so the password is never stored in the broker or
    its retries (account-onboarding-and-passwords.md sections 4 and 9).

    The message carries the password and the login page address only. Raises
    on any failure (unconfigured mail, suppressed recipient, SMTP error) so
    the caller can roll the new password back; the caller must never log the
    password or the exception text with it.
    """
    if not is_mail_configured():
        raise RuntimeError("Mail is not configured (MAIL_SERVER unset).")
    if not _should_attempt_email_delivery(user.email):
        raise RuntimeError("Email delivery is disabled, or this recipient is suppressed.")

    _actually_send_email(
        to=user.email,
        subject="Your DigitVA password",
        template_name="emails/new_password",
        context={"password": password, "login_url": login_page_url()},
    )


ENROLMENT_QR_CID = "enrolment-qr"


def send_enrolment_email(user, *, code: str, qr_png: bytes, apk_url: str | None) -> None:
    """Send a data collector the app enrolment QR *synchronously*, never
    through Celery: the enrolment code is a credential and must not sit in
    the broker (mobile-sign-in.md section 6). The QR travels as an inline
    PNG (``cid:enrolment-qr``); *apk_url* None means the supervisor shares
    the app. Raises on any failure; the caller logs ids only."""
    if not can_deliver_to(user.email):
        raise RuntimeError("Mail is not configured, delivery is off, or this recipient is suppressed.")

    _actually_send_email(
        to=user.email,
        subject="Set up the DigitVA Collect app",
        template_name="emails/enrolment_qr",
        context={"name": user.name, "code": code, "apk_url": apk_url, "qr_cid": ENROLMENT_QR_CID},
        inline_images=[(ENROLMENT_QR_CID, qr_png)],
    )


SIGN_IN_QR_CID = "sign-in-qr"


def send_sign_in_qr_email(user, *, code: str, qr_png: bytes) -> None:
    """Send a data collector their sign-in QR *synchronously*, never through
    Celery: the token signs them in, so it must not sit in the broker
    (mobile-sign-in.md section 8). Raises on any failure; the caller logs ids
    only."""
    if not can_deliver_to(user.email):
        raise RuntimeError("Mail is not configured, delivery is off, or this recipient is suppressed.")

    _actually_send_email(
        to=user.email,
        subject="Sign in to the DigitVA Collect app",
        template_name="emails/sign_in_qr",
        context={"name": user.name, "code": code, "qr_cid": SIGN_IN_QR_CID},
        inline_images=[(SIGN_IN_QR_CID, qr_png)],
    )


def send_sign_in_qr_redeemed_notice(user) -> bool:
    """Tell the address on file that a phone was signed in with a sign-in QR.
    Queued like the other notices: it carries no token. Only a verified
    address is told."""
    if not user.email or not user.email_verified or not _should_attempt_email_delivery(user.email):
        return False

    _dispatch_email.delay(
        to=user.email,
        subject="A phone was signed in to your DigitVA account",
        template_name="emails/sign_in_qr_redeemed",
        context={"name": user.name},
    )
    return True


def send_code_redeemed_notice(user) -> bool:
    """Tell the address on file that a sign-in code was used to set a new
    password (security review of digitva-kmoy). Queued like the other
    account emails: it carries no password, code or link."""
    if not _should_attempt_email_delivery(user.email):
        return False

    _dispatch_email.delay(
        to=user.email,
        subject="Your DigitVA password was changed",
        template_name="emails/code_redeemed",
        context={"name": user.name},
    )
    return True


def send_tls_expiry_notice(user, rows: list[dict]) -> bool:
    """Tell an admin that a health check is due, urgent, expired or failing.

    Carries only the report's label, expiry date, days left, status and fixed
    detail, plus a link to the admin console. Rows with no expiry (the S3 store
    checks) carry no date. No hostname with credentials, no exception text.
    """
    if not _should_attempt_email_delivery(user.email):
        return False

    certificates = [
        {
            "label": row["label"],
            "expires": row["not_after"].strftime("%d %b %Y") if row["not_after"] else "",
            "days_left": row["days_left"] if row["days_left"] is not None else "",
            "status": row["status"].replace("_", " "),
            "detail": row["detail"],
        }
        for row in rows
        if row["status"] in TLS_ATTENTION_STATUSES
    ]
    _dispatch_email.delay(
        to=user.email,
        subject="DigitVA: system health needs attention",
        template_name="emails/tls_expiry_notice",
        context={
            "name": user.name,
            "certificates": certificates,
            "admin_url": f"{_email_link_base_url()}/admin/",
        },
    )
    return True


def send_factor_reset_email(user) -> bool:
    """Notify a user that an admin reset their sign-in factors. Async via
    Celery like the other account emails; carries no secrets or link, since
    the user can sign in with their existing password and enrol again."""
    if not _should_attempt_email_delivery(user.email):
        return False

    _dispatch_email.delay(
        to=user.email,
        subject="Your DigitVA sign-in factors were reset",
        template_name="emails/factor_reset",
        context={"name": user.name, "reset_url": None},
    )
    return True


def factor_reset_link_url(token: str) -> str:
    """The full, scheme-qualified break-glass sign-in link for ``token``."""
    return f"{_email_link_base_url()}/vaauth/factor-reset/{token}"


def send_factor_reset_link_email(user, token: str) -> None:
    """Break-glass CLI only: send the single-use magic link *synchronously*,
    never through Celery. The CLI's contract is to print the link if and only
    if delivery failed, and a queued Celery task returns before delivery is
    attempted -- it cannot tell the caller that. Raises on any failure
    (unconfigured mail, suppressed recipient, SMTP error); the caller decides
    what to print.
    """
    if not is_mail_configured():
        raise RuntimeError("Mail is not configured (MAIL_SERVER unset).")
    if not _should_attempt_email_delivery(user.email):
        raise RuntimeError("Email delivery is disabled, or this recipient is suppressed.")

    _actually_send_email(
        to=user.email,
        subject="Reset your DigitVA sign-in",
        template_name="emails/factor_reset",
        context={"name": user.name, "reset_url": factor_reset_link_url(token)},
    )


def send_verification_email(
    user, token: str, *, actor_user_id=None, commit: bool = True, countdown: int = 0
) -> bool:
    """Queue an email-verification email via Celery. Returns False, sending
    nothing, when there is no address, delivery is off or the recipient is
    suppressed; callers must not report a send then.

    A queued send is audited (``verification_email_sent``, actor only, no
    address or token), committed before the email is queued so a send never
    goes unrecorded. Every caller sends after its own commit, and the public
    resend form commits nothing else; a batch caller passes ``commit=False``
    and commits once after its loop. ``countdown`` (seconds) delays the send so
    a bulk caller can pace invitations; 0 queues immediately.
    """
    verify_url = f"{_email_link_base_url()}/vaauth/verify-email/{token}"

    if not _should_attempt_email_delivery(user.email):
        return False

    from app import db
    from app.services.security_event_service import record_security_event

    to, name = user.email, user.name
    record_security_event(
        user_id=user.user_id, actor_user_id=actor_user_id, event_type="verification_email_sent"
    )
    if commit:
        db.session.commit()
    kwargs = {
        "to": to,
        "subject": "Verify Your DigitVA Email",
        "template_name": "emails/verify_email",
        "context": {"name": name, "verify_url": verify_url},
    }
    if countdown > 0:
        _dispatch_email.apply_async(kwargs=kwargs, countdown=countdown)
    else:
        _dispatch_email.delay(**kwargs)
    return True


def send_contact_confirmation_email(to: str, token: str) -> bool:
    """Queue the public contact form's confirmation link
    (docs/policy/public-privacy-and-data-requests.md section 7). The link
    carries only the token; the held message never enters this email.
    Returns False, sending nothing, when delivery is off or *to* is
    suppressed; the caller answers the same either way."""
    if not _should_attempt_email_delivery(to):
        return False
    _dispatch_email.delay(
        to=to,
        subject="Confirm your message to DigitVA",
        template_name="emails/contact_confirm",
        context={"confirm_url": f"{_email_link_base_url()}/contact/confirm/{token}"},
    )
    return True


def send_contact_message(*, to: str, reply_to: str, name: str, topic_label: str, message: str) -> None:
    """Queue a confirmed contact-form message to the programme mailbox *to*,
    with Reply-To the sender. The subject is fixed text plus the topic, never
    sender-supplied text."""
    _dispatch_email.delay(
        to=to,
        subject=f"DigitVA contact form: {topic_label}",
        template_name="emails/contact_message",
        context={"name": name, "email": reply_to, "topic_label": topic_label, "message": message},
        reply_to=reply_to,
    )


def send_account_deletion_request_notice(*, to: str, name: str, email: str | None) -> None:
    """Queue the notice that a signed-in staff account asked to be deleted
    (docs/policy/public-privacy-and-data-requests.md section 8), to the
    programme mailbox *to*, through the contact form's template. Reply-To is
    the account's email when it has one. Fixed text, nothing user-supplied
    but the account's own name."""
    _dispatch_email.delay(
        to=to,
        subject="DigitVA account deletion request",
        template_name="emails/contact_message",
        context={
            "intro": "A signed-in DigitVA account asked for its deletion from the app or the website.",
            "name": name,
            "email": email or "none on the account",
            "topic_label": "Account deletion request",
            "message": (
                "Review the request on the admin Users page, confirm it with the person, then delete or "
                "deactivate the account by hand and mark the request handled. The account's audit history "
                "is kept."
            ),
        },
        reply_to=email,
    )


# ---------------------------------------------------------------------------
# Celery task
# ---------------------------------------------------------------------------

def _actually_send_email(
    to: str, subject: str, template_name: str, context: dict, inline_images=None, reply_to=None
) -> None:
    """Render templates and send via Flask-Mail or SES. Runs inside Celery worker,
    or inline for credential-bearing mail. *inline_images* is a list of
    ``(content_id, png_bytes)`` the HTML references as ``cid:<content_id>``;
    synchronous senders only, never through the Celery task. *reply_to* sets
    the Reply-To header (the contact form's sender)."""
    if not is_mail_configured():
        log.warning("Mail not configured — skipping email to %s", _masked_recipients(to))
        return

    html = render_template(template_name + ".html", **context)
    text = render_template(template_name + ".txt", **context)

    msg = Message(
        subject=subject,
        recipients=[to],
        html=html,
        body=text,
        reply_to=reply_to,
    )
    for content_id, data in inline_images or ():
        msg.attach(
            f"{content_id}.png", "image/png", data,
            disposition="inline", headers={"Content-ID": f"<{content_id}>"},
        )
    if _uses_ses():
        if not current_app.config.get("MAIL_SUPPRESS_SEND"):
            _send_via_ses(msg)
    else:
        mail.send(msg)
    log.info("Email sent to %s: %s", _masked_recipients(to), subject)


def _is_permanent_email_failure(exc: Exception) -> bool:
    """Return True for SMTP failures that should not be retried."""
    if isinstance(exc, smtplib.SMTPRecipientsRefused):
        recipient_errors = getattr(exc, "recipients", None) or {}
        if recipient_errors:
            for value in recipient_errors.values():
                code = value[0] if isinstance(value, tuple) and value else None
                if not isinstance(code, int) or code < 500 or code >= 600:
                    return False
            return True
        return False

    if isinstance(exc, smtplib.SMTPResponseException):
        return 500 <= exc.smtp_code < 600

    return False


try:
    from celery import shared_task
    from celery.utils.time import get_exponential_backoff_interval

    @shared_task(
        name="email.send",
        time_limit=60,
        soft_time_limit=45,
        max_retries=6,
    )
    def _dispatch_email(
        to: str, subject: str, template_name: str, context: dict, reply_to: str | None = None
    ) -> None:
        """Celery task: render and send an email. *reply_to* defaults to None
        so jobs queued before it existed still run."""
        if not _should_attempt_email_delivery(to):
            return
        try:
            _actually_send_email(to, subject, template_name, context, reply_to=reply_to)
        except Exception as exc:
            if _is_permanent_email_failure(exc):
                _mark_suppressed_email(to, exc)
                log.error(
                    "Permanent email failure for %s (no retry): %s",
                    _masked_recipients(to),
                    exc,
                )
                return
            # One line per attempt: error class and errno/SMTP code only, so a
            # relay outage is greppable without tracebacks or server text.
            attempt = _dispatch_email.request.retries + 1
            attempts = _dispatch_email.max_retries + 1
            code = getattr(exc, "smtp_code", None) or getattr(exc, "errno", None)
            error = f"{type(exc).__name__}({code})" if code else type(exc).__name__
            if isinstance(exc, SesSendError):
                error = str(exc)  # the AWS error code only, by construction
            if attempt >= attempts:
                log.error(
                    "Email send gave up for %s after %d attempts (%s): %s",
                    _masked_recipients(to), attempt, subject, error,
                )
                raise exc
            # Capped exponential backoff with full jitter: an SMTP outage
            # must not burn every retry within seconds.
            countdown = get_exponential_backoff_interval(
                factor=30, retries=attempt - 1, maximum=600, full_jitter=True
            )
            log.warning(
                "Email send failed for %s, attempt %d of %d, retry in %ds (%s): %s",
                _masked_recipients(to), attempt, attempts, countdown, subject, error,
            )
            raise _dispatch_email.retry(exc=exc, countdown=countdown)

except ImportError:
    # Celery not available (e.g. in tests) — fall back to sync
    def _dispatch_email(
        to: str, subject: str, template_name: str, context: dict, reply_to: str | None = None
    ) -> None:
        if not _should_attempt_email_delivery(to):
            return
        _actually_send_email(to, subject, template_name, context, reply_to=reply_to)
