import os
import re
import tempfile
from datetime import timedelta
from urllib.parse import urlparse

import redis
from dotenv import load_dotenv

load_dotenv()

basedir = os.path.abspath(os.path.dirname(__file__))


# --- Attachment object store -------------------------------------------------
# DigitVA keeps its own permanent copy of every attachment. ``ATTACHMENT_STORE``
# selects the backend: local files under APP_DATA (development, tests, and the
# pre-cutover state) or a private DigitVA-owned S3 bucket.
# Baseline: docs/policy/attachment-storage.md.

#: The Celery queue of the export and import jobs (minerva_jobs_worker).
JOBS_QUEUE = "jobs"

ATTACHMENT_STORE_LOCAL = "local"
ATTACHMENT_STORE_S3 = "s3"
ATTACHMENT_STORES = (ATTACHMENT_STORE_LOCAL, ATTACHMENT_STORE_S3)

# Names only — values are secrets and are never logged or echoed.
REQUIRED_S3_CONFIG_KEYS = (
    "S3_SERVER",
    "S3_BUCKET",
    "S3_REGION",
    "S3_ACCESS_KEY_ID",
    "S3_SECRET_ACCESS_KEY",
)

_AWS_S3_HOST_RE = re.compile(r"^s3[.-]([a-z0-9-]+)\.amazonaws\.com$", re.IGNORECASE)


def _region_from_s3_server(server: str) -> str:
    """Derive the region from an AWS endpoint host, else "".

    ``https://s3.ap-south-1.amazonaws.com`` -> ``ap-south-1``. A non-AWS or
    unrecognised endpoint returns "" so that S3_REGION becomes required.
    """
    if not server:
        return ""
    host = urlparse(server if "//" in server else f"https://{server}").hostname or ""
    match = _AWS_S3_HOST_RE.match(host)
    return match.group(1).lower() if match else ""


def validate_attachment_store_config(config) -> None:
    """Fail closed at startup when the selected attachment store is unusable.

    Called from ``create_app``. With ``ATTACHMENT_STORE=s3`` every required key
    must be present: a missing key is a hard startup error, never a silent
    fallback to local disk, because that would scatter PHI across app servers
    that are expected to hold nothing. Only key *names* appear in the message.
    """
    store = (config.get("ATTACHMENT_STORE") or "").strip().lower()
    if store not in ATTACHMENT_STORES:
        raise RuntimeError(
            f"ATTACHMENT_STORE must be one of {', '.join(ATTACHMENT_STORES)}; got '{store}'."
        )

    expiry = config.get("ATTACHMENT_PRESIGN_EXPIRY_SECONDS")
    if not isinstance(expiry, int) or not (1 <= expiry <= 604800):
        raise RuntimeError(
            "ATTACHMENT_PRESIGN_EXPIRY_SECONDS must be an integer between 1 and 604800."
        )

    if store != ATTACHMENT_STORE_S3:
        return

    missing = [key for key in REQUIRED_S3_CONFIG_KEYS if not config.get(key)]
    if missing:
        raise RuntimeError(
            "ATTACHMENT_STORE=s3 requires these environment variables: "
            + ", ".join(missing)
            + ". Set them or switch ATTACHMENT_STORE back to 'local'; "
            "DigitVA never falls back to local disk silently."
        )


def _require_env(key: str) -> str:
    value = os.environ.get(key)
    if not value:
        raise RuntimeError(
            f"Required environment variable '{key}' is not set. "
            f"Add it to your .env file or container environment."
        )
    return value


def _parse_public_url(base_url: str):
    """Parse ``PUBLIC_BASE_URL`` (or any bare-host/full-URL string) once.

    ``email_service`` and ``trusted_hosts_for`` accept a bare host too, so a
    scheme is added before parsing when one is missing. Shared by
    ``trusted_hosts_for`` and the WebAuthn RP ID/origin defaults below so
    there is exactly one URL parser for this string.
    """
    base_url = (base_url or "").strip()
    return urlparse(base_url if "//" in base_url else "//" + base_url)


def trusted_hosts_for(base_url: str) -> list[str]:
    """Hosts a production app answers: the public host plus the container
    healthcheck's localhost. Any other Host header gets a 400, so a forged
    X-Forwarded-Host cannot reach the app."""
    host = _parse_public_url(base_url).hostname
    if not host:
        raise RuntimeError(
            "PUBLIC_BASE_URL must be set to the public URL "
            "(e.g. https://digitva.example.org) in production."
        )
    return [host, "localhost", "127.0.0.1"]


def _webauthn_rp_id_default(base_url: str) -> str:
    """RP ID default: the host of PUBLIC_BASE_URL, else localhost for dev."""
    return _parse_public_url(base_url).hostname or "localhost"


def _webauthn_origin_default(base_url: str) -> str:
    """Origin default: scheme + host[:port] of PUBLIC_BASE_URL, else the local
    dev server. WebAuthn allows an http origin only for localhost."""
    parsed = _parse_public_url(base_url)
    if not parsed.hostname:
        return "http://localhost:8051"
    scheme = parsed.scheme or "https"
    netloc = parsed.netloc or parsed.hostname
    return f"{scheme}://{netloc}"


class Config:
    # Every request body is capped here; routes that take larger uploads raise it
    # in the table in app/hooks/upload_limits.py (_upload_limits), before the CSRF hook.
    MAX_CONTENT_LENGTH = int(os.environ.get("MAX_CONTENT_LENGTH", str(2 * 1024 * 1024)))

    # SECURITY: SECRET_KEY must be set via environment variable in production.
    # The fallback is only for development convenience and should never be used in production.
    # Docker Compose will fail to start if .env is missing required variables.
    SECRET_KEY = _require_env("SECRET_KEY")
    # Keep provenance tied to the immutable digest in docker-compose.yml.
    DORIS_WHO_IMAGE_DIGEST = (
        "sha256:1b77eb6dc43e0c65a12e9e9340ad178493c93488e728d0d936507cc57ada1b7c"
    )
    if os.environ.get("DORIS_WHO_IMAGE_DIGEST", DORIS_WHO_IMAGE_DIGEST) != DORIS_WHO_IMAGE_DIGEST:
        raise RuntimeError("DORIS_WHO_IMAGE_DIGEST differs from the pinned WHO image")
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=30)
    # Absolute cap from sign-in, whatever the activity (auth-decorator-rbac.md section 5).
    SESSION_ABSOLUTE_LIFETIME = timedelta(hours=12)
    STATIC_ASSET_CACHE_MAX_AGE = int(
        os.environ.get("STATIC_ASSET_CACHE_MAX_AGE", str(60 * 60 * 24 * 30))
    )
    # Requests at or above this many ms are written to logs/slow_requests.log.
    SLOW_REQUEST_LOG_MS = int(os.environ.get("SLOW_REQUEST_LOG_MS", "300"))
    # Debug only: log the full WHO DORIS/CoDEdit request and response to
    # logs/doris_calls.log (docs/current-state/doris-cod-workflow.md). Keep off.
    DORIS_CALL_LOG = os.environ.get("DORIS_CALL_LOG", "").strip().lower() in {"1", "true", "yes", "on"}
    # AI analytics questions (docs/policy/ai-analytics-questions.md). Off
    # unless set; saved queries still run while it is off. A provider is
    # enabled when its credentials are set: anthropic with ANTHROPIC_API_KEY;
    # gemini on Vertex AI when GOOGLE_CLOUD_PROJECT is set (Application
    # Default Credentials), else the Gemini API with GEMINI_API_KEY. No key or
    # project id is hard-coded.
    AI_ANALYTICS_ENABLED = os.environ.get("AI_ANALYTICS_ENABLED", "").strip().lower() in {"1", "true", "yes", "on"}
    AI_ANALYTICS_MODEL_ANTHROPIC = os.environ.get("AI_ANALYTICS_MODEL_ANTHROPIC") or "claude-sonnet-5-5"
    AI_ANALYTICS_MODEL_GEMINI = os.environ.get("AI_ANALYTICS_MODEL_GEMINI") or "gemini-3.5-flash"
    ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
    AI_ANALYTICS_WEEKLY_QUOTA = int(os.environ.get("AI_ANALYTICS_WEEKLY_QUOTA") or "50")
    GOOGLE_CLOUD_PROJECT = os.environ.get("GOOGLE_CLOUD_PROJECT", "")
    GOOGLE_CLOUD_LOCATION = os.environ.get("GOOGLE_CLOUD_LOCATION") or "asia-south1"
    GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
    STATIC_ASSET_VERSION = os.environ.get("STATIC_ASSET_VERSION", "1")
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = os.environ.get("SESSION_COOKIE_SAMESITE", "Lax")
    SESSION_COOKIE_SECURE = True
    REMEMBER_COOKIE_HTTPONLY = True
    REMEMBER_COOKIE_SAMESITE = os.environ.get("REMEMBER_COOKIE_SAMESITE", "Lax")
    REMEMBER_COOKIE_SECURE = True
    WTF_CSRF_SSL_STRICT = True
    
    # Session Configuration
    SESSION_TYPE = "sqlalchemy"
    SESSION_PERMANENT = True
    SESSION_USE_SIGNER = True
    SESSION_SQLALCHEMY_TABLE = "va_sessions"
    
    SQLALCHEMY_DATABASE_URI = _require_env("DATABASE_URL")
    # Database connection pool, per process. Defaults: 3 services x (3 + 5) = 24
    # connections, within the bundled database's max_connections=40. A process
    # needs at least as many as it runs request threads, so a multi-threaded
    # gunicorn sizes it up and Celery (one task at a time) sizes it down per
    # container with DB_POOL_SIZE / DB_MAX_OVERFLOW
    # (docs/current-state/runtime-and-operations.md, connection budget).
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_pre_ping": True,      # Detect stale connections before use
        "pool_size": int(os.environ.get("DB_POOL_SIZE", "3")),
        "max_overflow": int(os.environ.get("DB_MAX_OVERFLOW", "5")),
        "pool_recycle": 300,        # Recycle connections after 5 minutes
        "pool_use_lifo": True,      # Reuse most-recently-used connections; lets cold ones expire naturally
        "pool_timeout": 20,         # Fail fast if pool exhausted (default is 30s)
    }
    APP_BASEDIR = basedir
    APP_RESOURCE = os.path.join(basedir, "resource")
    APP_DATA = os.path.join(basedir, "data")
    APP_SMARTVA_RUNS = os.environ.get(
        "APP_SMARTVA_RUNS",
        os.path.join(basedir, "smartva_runs"),
    )
    APP_LOG = os.path.join(basedir, "logs")

    # Validated at runtime when first used — see app/utils/credential_crypto.py
    ODK_CREDENTIAL_PEPPER: str = os.environ.get("ODK_CREDENTIAL_PEPPER", "")
    ODK_CONNECTION_FAILURE_THRESHOLD = int(
        os.environ.get("ODK_CONNECTION_FAILURE_THRESHOLD", "3")
    )
    ODK_CONNECTION_FAILURE_COOLDOWN_SECONDS = int(
        os.environ.get("ODK_CONNECTION_FAILURE_COOLDOWN_SECONDS", "300")
    )
    ODK_CONNECTION_MIN_REQUEST_INTERVAL_SECONDS = float(
        os.environ.get("ODK_CONNECTION_MIN_REQUEST_INTERVAL_SECONDS", "0.5")
    )
    # Azure Translator (free F0 tier) for machine candidates of the Expo UI
    # strings (digitva-cqw9, docs/policy/ui-strings.md). Unset = not configured.
    AZURE_TRANSLATOR_KEY = os.environ.get("AZURE_TRANSLATOR_KEY", "")
    AZURE_TRANSLATOR_REGION = os.environ.get("AZURE_TRANSLATOR_REGION", "")
    AZURE_TRANSLATOR_ENDPOINT = os.environ.get(
        "AZURE_TRANSLATOR_ENDPOINT", "https://api.cognitive.microsofttranslator.com"
    ).rstrip("/")
    # Characters per minute the client sends (F0 allows about 33,300).
    AZURE_TRANSLATOR_CHARS_PER_MINUTE = int(
        os.environ.get("AZURE_TRANSLATOR_CHARS_PER_MINUTE", "30000")
    )
    # Machine drafting provider: "azure" (default), "vertex" (Google Vertex AI,
    # translates in context; Application Default Credentials, no key here), or
    # "anthropic" (Anthropic Claude, translates in context; uses ANTHROPIC_API_KEY).
    MACHINE_TRANSLATION_PROVIDER = os.environ.get("MACHINE_TRANSLATION_PROVIDER", "azure").strip().lower()
    # Defaults to the GCP project and location the analytics providers already use.
    VERTEX_PROJECT = os.environ.get("VERTEX_PROJECT") or os.environ.get("GOOGLE_CLOUD_PROJECT", "")
    VERTEX_LOCATION = (
        os.environ.get("VERTEX_LOCATION") or os.environ.get("GOOGLE_CLOUD_LOCATION") or "asia-south1"
    )
    VERTEX_TRANSLATION_MODEL = os.environ.get("VERTEX_TRANSLATION_MODEL", "gemini-3.5-flash")
    ANTHROPIC_TRANSLATION_MODEL = os.environ.get("ANTHROPIC_TRANSLATION_MODEL", "")
    OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")
    OPENAI_TRANSLATION_MODEL = os.environ.get("OPENAI_TRANSLATION_MODEL", "gpt-6.2-sol")
    # Optional JSON list overriding the translator workbench multi-model proposal roster
    # (defaults in app/services/translation_proposal_service.py: Vertex Flash/Argon, Anthropic Sonnet, OpenAI GPT).
    TRANSLATION_PROPOSAL_MODELS = os.environ.get("TRANSLATION_PROPOSAL_MODELS", "")
    HIBP_PASSWORD_BREACH_CHECK_ENABLED = os.environ.get(
        "HIBP_PASSWORD_BREACH_CHECK_ENABLED", "true"
    ).lower() in ("true", "1", "yes")
    HIBP_PASSWORD_BREACH_CHECK_TIMEOUT_SECONDS = float(
        os.environ.get("HIBP_PASSWORD_BREACH_CHECK_TIMEOUT_SECONDS", "5")
    )
    ODK_CONNECTION_TEST_TIMEOUT_SECONDS = int(
        os.environ.get("ODK_CONNECTION_TEST_TIMEOUT_SECONDS", "10")
    )
    ODK_CONNECT_TIMEOUT_SECONDS = float(
        os.environ.get("ODK_CONNECT_TIMEOUT_SECONDS", "10")
    )
    ODK_READ_TIMEOUT_SECONDS = float(
        os.environ.get("ODK_READ_TIMEOUT_SECONDS", "60")
    )
    # Request-path attachment fetches from ODK Central (Phase 4a of
    # docs/planning/s3-attachment-plan.md). Deliberately tighter than the sync
    # timeouts above: these run inside a coder's HTTP request, so a stalled
    # Central must fail fast instead of occupying a web worker.
    ATTACHMENT_FETCH_CONNECT_TIMEOUT_SECONDS = float(
        os.environ.get("ATTACHMENT_FETCH_CONNECT_TIMEOUT_SECONDS", "5")
    )
    ATTACHMENT_FETCH_READ_TIMEOUT_SECONDS = float(
        os.environ.get("ATTACHMENT_FETCH_READ_TIMEOUT_SECONDS", "30")
    )
    # How long a request-path fetch will queue behind the shared ODK pacing
    # interval before giving up (see OdkRequestSlotBusyError). 0 = never wait.
    ATTACHMENT_FETCH_MAX_SLOT_WAIT_SECONDS = float(
        os.environ.get("ATTACHMENT_FETCH_MAX_SLOT_WAIT_SECONDS", "1")
    )

    # --- Attachment object store ---------------------------------------
    # 'local' keeps the historical files under APP_DATA/<form_id>/media/.
    # 's3' puts every original and MP3 derivative in a private DigitVA-owned
    # bucket and delivers each one as a short-lived presigned redirect.
    # Validated by validate_attachment_store_config() at app startup.
    ATTACHMENT_STORE = os.environ.get("ATTACHMENT_STORE", ATTACHMENT_STORE_LOCAL).strip().lower()
    # Endpoint URL, e.g. https://s3.ap-south-1.amazonaws.com
    S3_SERVER = os.environ.get("S3_SERVER", "").strip()
    S3_BUCKET = os.environ.get("S3_BUCKET", "").strip()
    # Derived from the endpoint host when it is an AWS one; otherwise required.
    S3_REGION = (
        os.environ.get("S3_REGION", "").strip() or _region_from_s3_server(S3_SERVER)
    )
    # Secrets: read from the environment, never logged and never sent to a client.
    S3_ACCESS_KEY_ID = os.environ.get("S3_ACCESS_KEY_ID", "")
    S3_SECRET_ACCESS_KEY = os.environ.get("S3_SECRET_ACCESS_KEY", "")
    # Optional key prefix inside the bucket, e.g. "staging/" (empty by default).
    # A missing trailing slash is added and a leading one dropped
    # (attachment_store.normalize_key_prefix).
    S3_PREFIX = os.environ.get("S3_PREFIX", "")
    # Lifetime of a delivery presigned URL. Short by design: the URL is a
    # bearer capability for PHI bytes and is never stored, cached or logged.
    ATTACHMENT_PRESIGN_EXPIRY_SECONDS = int(
        os.environ.get("ATTACHMENT_PRESIGN_EXPIRY_SECONDS", "300")
    )
    # How often the Celery sweep copies any attachment blob still held only on
    # the VM into the bucket (``run_attachment_s3_upload``). The sweep is an
    # instant no-op when the store is local or the backlog is empty, so it is
    # left scheduled permanently: it is both the cutover mechanism and the
    # self-heal for any row that later ends up with store_state='local'.
    ATTACHMENT_S3_UPLOAD_SWEEP_MINUTES = int(
        os.environ.get("ATTACHMENT_S3_UPLOAD_SWEEP_MINUTES", "10")
    )

    # --- SmartVA run archive -------------------------------------------
    # A SmartVA run directory is a local working area the CLI needs while it
    # runs; once its likelihood rows are in va_smartva_run_outputs nothing in
    # the app reads it again. With ATTACHMENT_STORE=s3 the whole directory is
    # archived under the smartva_runs/ prefix of the same private bucket and
    # the local copy is removed once this many days have passed since the run
    # completed. 0 = remove immediately after a verified archive. Raise it only
    # to keep a debugging window on the VM; the objects are never presigned and
    # never served. Ignored entirely on the local store.
    # Baseline: docs/policy/smartva-generation-policy.md.
    SMARTVA_RUNS_KEEP_LOCAL_DAYS = int(
        os.environ.get("SMARTVA_RUNS_KEEP_LOCAL_DAYS", "0")
    )
    # Minutes between scheduled sweeps of the run-directory backlog (historical
    # runs, `failed` retries, local copies past the keep-days window). Idle
    # ticks cost one count query. Baseline: smartva-generation-policy.md.
    SMARTVA_RUN_ARCHIVE_SWEEP_MINUTES = int(
        os.environ.get("SMARTVA_RUN_ARCHIVE_SWEEP_MINUTES", "60")
    )
    # Hours a `failed` run (or an archived run whose local delete failed)
    # waits before any sweep, button or CLI retries it, so a permanent failure
    # does not log a `partial` run every tick. 0 retries every time.
    SMARTVA_RUN_ARCHIVE_RETRY_HOURS = int(
        os.environ.get("SMARTVA_RUN_ARCHIVE_RETRY_HOURS", "24")
    )
    # SmartVA charts are for debugging only: off, SmartVA runs without
    # matplotlib at all (app/utils/va_smartva/smartva_cli_no_charts.py).
    SMARTVA_CHARTS = os.environ.get("SMARTVA_CHARTS", "0") == "1"
    # SmartVA engine: "rust" runs the pure-Rust smartva-rs binary (built into
    # the image at SMARTVA_RS_BIN); "python" is the rollback to Python SmartVA.
    # Both write the same CSV tree. Owner decision 2026-10-22.
    SMARTVA_ENGINE = os.environ.get("SMARTVA_ENGINE", "rust").strip().lower()
    SMARTVA_RS_BIN = os.environ.get("SMARTVA_RS_BIN", "/usr/local/bin/smartva-rs")
    # The rust engine runs in-process through this C-ABI library (models stay
    # cached per worker, so warm runs skip the ~85 ms model build). Empty runs
    # the smartva-rs CLI subprocess instead: the rollback.
    SMARTVA_RS_LIB = os.environ.get("SMARTVA_RS_LIB", "/usr/local/lib/libsmartva_rust.so")

    # --- Database backups ----------------------------------------------
    # The nightly ``pg_dump -Fc`` of the application database. With
    # ATTACHMENT_STORE=s3 the dump goes straight to the DigitVA bucket under
    # the db-backups/ prefix and the VM keeps no dump history at all; on the
    # local store it lands in DB_BACKUP_LOCAL_DIR so development still has a
    # useful command. Retention is a count of dumps, applied to whichever of
    # the two the deployment uses.
    # Baseline: docs/current-state/backup.md.
    DB_BACKUP_DAILY_TIME = os.environ.get("DB_BACKUP_DAILY_TIME", "01:30").strip()
    DB_BACKUP_KEEP_DAILY = int(os.environ.get("DB_BACKUP_KEEP_DAILY", "30"))
    # Where a dump is written on the local store. Inside the container this is
    # a directory of the project, not $HOME, so it survives neither more nor
    # less than the rest of the bind mount.
    DB_BACKUP_LOCAL_DIR = os.environ.get(
        "DB_BACKUP_LOCAL_DIR", os.path.join(basedir, "dailybackups")
    )
    # Scratch space for the dump on its way to the bucket. One file at a time,
    # removed in a finally: the VM never accumulates dumps.
    DB_BACKUP_TMP_DIR = os.environ.get("DB_BACKUP_TMP_DIR", tempfile.gettempdir())
    # Hard stop for one pg_dump. Well above the ~30 MB / few-seconds dump this
    # database produces today; a run that hits it is a hung connection.
    DB_BACKUP_TIMEOUT_SECONDS = int(
        os.environ.get("DB_BACKUP_TIMEOUT_SECONDS", "1800")
    )

    # --- TLS certificate expiry monitoring ------------------------------
    # Only split production has these certificates; every check reports
    # "not_configured" where its file or URL is absent. Baseline:
    # docs/policy/tls-certificate-monitoring.md.
    APP_TLS_CERT_FILE = os.environ.get(
        "APP_TLS_CERT_FILE", "/etc/digitva-app/tls/server.crt"
    )
    TLS_EXPIRY_WARN_DAYS = int(os.environ.get("TLS_EXPIRY_WARN_DAYS", "30"))
    TLS_EXPIRY_URGENT_DAYS = int(os.environ.get("TLS_EXPIRY_URGENT_DAYS", "7"))
    TLS_HEALTH_DAILY_TIME = os.environ.get("TLS_HEALTH_DAILY_TIME", "06:30").strip()

    # --- Data-manager CSV exports --------------------------------------
    # An export is derived data: a data manager can always ask for it again.
    # With ATTACHMENT_STORE=s3 it is written to the exports/ prefix of the same
    # private bucket and delivered as a short-lived presigned download, so the
    # app server keeps no export file; on the local store it lands under
    # APP_DATA/exports/. Either way it is deleted once this many hours old.
    # Baseline: docs/current-state/data-manager-dashboard.md.
    EXPORT_RETENTION_HOURS = int(os.environ.get("EXPORT_RETENTION_HOURS", "24"))

    # Email (SMTP)
    MAIL_SERVER = os.environ.get("MAIL_SERVER", "localhost")
    # Never let smtplib echo message bodies: password emails carry a password
    # (Flask-Mail otherwise defaults MAIL_DEBUG to app.debug).
    MAIL_DEBUG = False
    MAIL_PORT = int(os.environ.get("MAIL_PORT", "587"))
    MAIL_USE_TLS = os.environ.get("MAIL_USE_TLS", "true").lower() in ("true", "1", "yes")
    MAIL_USE_SSL = os.environ.get("MAIL_USE_SSL", "false").lower() in ("true", "1", "yes")
    MAIL_USERNAME = os.environ.get("MAIL_USERNAME", "")
    MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD", "")
    # Transport: "smtp" (Flask-Mail, above) or "ses" (Amazon SES v2 through the
    # EC2 instance role; no keys). Baseline: docs/policy/email-delivery-policy.md.
    MAIL_BACKEND = os.environ.get("MAIL_BACKEND", "smtp").strip().lower()
    SES_REGION = os.environ.get("SES_REGION", "ap-south-1")
    # Provisional: 1 bulk invitation per 2 s; MAX_ROWS 1000 x 2 s = 2000 s stays under
    # the broker's 1 h visibility timeout (beyond it delayed tasks are redelivered as duplicates).
    INVITE_PACE_SECONDS = int(os.environ.get("INVITE_PACE_SECONDS", "2"))
    MAIL_DEFAULT_SENDER = os.environ.get("MAIL_DEFAULT_SENDER", "")
    # Public base URL: email links, and in production the only trusted host
    # (see trusted_hosts_for). Development and tests accept any host.
    PUBLIC_BASE_URL = os.environ.get("PUBLIC_BASE_URL", "")

    # Signed-in synthetic organization demo. An empty project id keeps the
    # destructive weekly reset schedule disabled; the database opt-in is the
    # second activation gate (docs/policy/organization-demo.md).
    DIGITVA_WEEKLY_DEMO_PROJECT_ID = os.environ.get(
        "DIGITVA_WEEKLY_DEMO_PROJECT_ID", ""
    ).strip()
    DIGITVA_DEMO_PASSWORD = os.environ.get("DIGITVA_DEMO_PASSWORD", "")
    # Training & demo project (docs/policy/training-demo-project.md). On by
    # default (owner 2026-10-22); set DIGITVA_TRAINING_PROJECT_ID= (empty) to
    # turn it off. Setup and every training-session operation require "TRN01".
    DIGITVA_TRAINING_PROJECT_ID = os.environ.get(
        "DIGITVA_TRAINING_PROJECT_ID", "TRN01"
    ).strip()
    # Public demo (docs/policy/public-demo.md). Off everywhere but the demo
    # deployment: with it off the sign-up routes answer 404, a username never
    # resolves at sign-in and `flask public-demo` refuses. The limits are the
    # policy's section 8 defaults.
    # Public privacy policy, contact us, consent and data requests pages (docs/policy/public-privacy-and-data-requests.md).
    # Unset renders neutral wording; never a placeholder.
    PUBLIC_ORG_NAME = os.environ.get("PUBLIC_ORG_NAME", "").strip()
    PUBLIC_CONTACT_EMAIL = os.environ.get("PUBLIC_CONTACT_EMAIL", "").strip()
    PUBLIC_GRIEVANCE_OFFICER = os.environ.get("PUBLIC_GRIEVANCE_OFFICER", "").strip()
    PUBLIC_POSTAL_ADDRESS = os.environ.get("PUBLIC_POSTAL_ADDRESS", "").strip()
    PUBLIC_DEMO_ENABLED = os.environ.get("PUBLIC_DEMO_ENABLED", "false").lower() in (
        "true", "1", "yes",
    )
    PUBLIC_DEMO_PROJECT_ID = os.environ.get("PUBLIC_DEMO_PROJECT_ID", "PUB01").strip()
    # The public demo the main home page links to (the phone app's DEMO_SERVER).
    # Empty hides the link.
    PUBLIC_DEMO_URL = os.environ.get(
        "PUBLIC_DEMO_URL", "https://digitvademo.causeofdeathindia.com"
    ).strip()
    # Label shown in the header badge and page titles ("DEMO", "STAGING").
    # Unset: "DEMO" on the public demo, nothing elsewhere.
    SITE_ENV_LABEL = (
        os.environ.get("SITE_ENV_LABEL") or ("DEMO" if PUBLIC_DEMO_ENABLED else "")
    ).strip()
    # Sign-up limiter strings, counted on successful sign-ups only: per client
    # address (IPv6 per /64; a loose backstop, many people share a carrier NAT
    # or a training room) and across the whole demo.
    PUBLIC_DEMO_SIGNUP_RATE_LIMIT = os.environ.get(
        "PUBLIC_DEMO_SIGNUP_RATE_LIMIT", "30 per hour;200 per day"
    )
    PUBLIC_DEMO_SIGNUP_GLOBAL_RATE_LIMIT = os.environ.get(
        "PUBLIC_DEMO_SIGNUP_GLOBAL_RATE_LIMIT", "100 per hour"
    )
    PUBLIC_DEMO_MAX_ACCOUNTS = int(os.environ.get("PUBLIC_DEMO_MAX_ACCOUNTS", "500"))
    # Retention (policy sections 8 and 9). The purge and the eviction at the
    # account cap delete accounts and everything they created, so they stay off
    # until the nightly backup of the demo database is verified. Idle days count
    # from the last sign-in (creation if never signed in): 30 for the daily
    # purge, 7 for the account the cap evicts. BATCH bounds accounts per run.
    PUBLIC_DEMO_PURGE_ENABLED = os.environ.get("PUBLIC_DEMO_PURGE_ENABLED", "false").lower() in (
        "true", "1", "yes",
    )
    PUBLIC_DEMO_PURGE_IDLE_DAYS = int(os.environ.get("PUBLIC_DEMO_PURGE_IDLE_DAYS", "30"))
    PUBLIC_DEMO_EVICT_IDLE_DAYS = int(os.environ.get("PUBLIC_DEMO_EVICT_IDLE_DAYS", "7"))
    PUBLIC_DEMO_PURGE_BATCH = int(os.environ.get("PUBLIC_DEMO_PURGE_BATCH", "100"))
    PUBLIC_DEMO_SUBMISSIONS_PER_DAY = int(os.environ.get("PUBLIC_DEMO_SUBMISSIONS_PER_DAY", "5"))
    PUBLIC_DEMO_SUBMISSIONS_TOTAL = int(os.environ.get("PUBLIC_DEMO_SUBMISSIONS_TOTAL", "10"))
    PUBLIC_DEMO_REGISTRATIONS_PER_DAY = int(os.environ.get("PUBLIC_DEMO_REGISTRATIONS_PER_DAY", "5"))
    PUBLIC_DEMO_REGISTRATIONS_TOTAL = int(os.environ.get("PUBLIC_DEMO_REGISTRATIONS_TOTAL", "25"))
    # Live devices a demo account may enrol through POST /auth/demo-enroll.
    PUBLIC_DEMO_DEVICES_PER_ACCOUNT = int(os.environ.get("PUBLIC_DEMO_DEVICES_PER_ACCOUNT", "3"))
    PUBLIC_DEMO_OPEN_DRAFTS = int(os.environ.get("PUBLIC_DEMO_OPEN_DRAFTS", "3"))
    # Drafts started, whatever their status, so start-and-discard cannot loop.
    PUBLIC_DEMO_DRAFTS_PER_DAY = int(os.environ.get("PUBLIC_DEMO_DRAFTS_PER_DAY", "10"))
    PUBLIC_DEMO_DRAFTS_TOTAL = int(os.environ.get("PUBLIC_DEMO_DRAFTS_TOTAL", "30"))
    PUBLIC_DEMO_ATTACHMENT_MAX_BYTES = int(
        os.environ.get("PUBLIC_DEMO_ATTACHMENT_MAX_BYTES", str(10 * 1024 * 1024))
    )
    PUBLIC_DEMO_ATTACHMENTS_PER_DRAFT = int(
        os.environ.get("PUBLIC_DEMO_ATTACHMENTS_PER_DRAFT", "6")
    )
    # ICD-11 / DORIS lookups per demo account (the WHO API proxy, ECT search and
    # the DORIS clinical calls share one bucket), and one more bucket shared by
    # every demo account, which keeps them from starving the main deployment's
    # coders on the shared WHO container.
    PUBLIC_DEMO_ICD_RATE_LIMIT = os.environ.get("PUBLIC_DEMO_ICD_RATE_LIMIT", "300 per hour")
    PUBLIC_DEMO_ICD_GLOBAL_RATE_LIMIT = os.environ.get(
        "PUBLIC_DEMO_ICD_GLOBAL_RATE_LIMIT", "2000 per hour"
    )
    PUBLIC_DEMO_DOWNLOAD_RATE_LIMIT = os.environ.get(
        "PUBLIC_DEMO_DOWNLOAD_RATE_LIMIT", "10 per hour"
    )
    # How often the stale-allocation release and reviewer-eligible sweep runs
    # (release_stale_coding_allocations_task). None (unset) keeps the hourly
    # beat row as it is; the demo deployment sets a few minutes so a coded
    # case reaches review soon, which repoints the row.
    CODING_SWEEP_INTERVAL_MINUTES = (
        int(os.environ["CODING_SWEEP_INTERVAL_MINUTES"])
        if os.environ.get("CODING_SWEEP_INTERVAL_MINUTES", "").strip()
        else None
    )
    DIGITVA_ALLOW_TEST_SEED = os.environ.get("DIGITVA_ALLOW_TEST_SEED", "") == "1"
    # Credential-free HTTPS URL for the published Android APK, when one exists.
    DIGITVA_BUILD_REVISION = os.environ.get("DIGITVA_BUILD_REVISION", "")
    DIGITVA_ANDROID_APK_URL = os.environ.get("DIGITVA_ANDROID_APK_URL", "").strip()
    DIGITVA_PLUS_ANDROID_APK_TAG = os.environ.get("DIGITVA_PLUS_ANDROID_APK_TAG", "")
    # Folder holding the pinned APK the image downloaded (Dockerfile android_apk),
    # served at /download/android; empty or missing means none.
    DIGITVA_ANDROID_APK_DIR = os.environ.get("DIGITVA_ANDROID_APK_DIR", "/opt/digitva/android")
    MAIL_SUPPRESS_SEND = os.environ.get("MAIL_SUPPRESS_SEND", "false").lower() in (
        "true",
        "1",
        "yes",
    )
    EMAIL_DELIVERY_ENABLED = os.environ.get(
        "EMAIL_DELIVERY_ENABLED", "true"
    ).lower() in ("true", "1", "yes")
    EMAIL_SUPPRESSION_TTL_SECONDS = int(
        os.environ.get("EMAIL_SUPPRESSION_TTL_SECONDS", str(60 * 60 * 24 * 14))
    )
    EMAIL_SUPPRESSION_CACHE_PREFIX = os.environ.get(
        "EMAIL_SUPPRESSION_CACHE_PREFIX", "digitva_email_suppressed:"
    )
    METHOD_NOT_ALLOWED_BAN_ENABLED = os.environ.get(
        "METHOD_NOT_ALLOWED_BAN_ENABLED", "true"
    ).lower() in ("true", "1", "yes")
    METHOD_NOT_ALLOWED_BAN_METHODS = tuple(
        method.strip().upper()
        for method in os.environ.get(
            "METHOD_NOT_ALLOWED_BAN_METHODS",
            "POST,PATCH",
        ).split(",")
        if method.strip()
    )
    METHOD_NOT_ALLOWED_BAN_THRESHOLD = int(
        os.environ.get("METHOD_NOT_ALLOWED_BAN_THRESHOLD", "10")
    )
    METHOD_NOT_ALLOWED_BAN_WINDOW_SECONDS = int(
        os.environ.get("METHOD_NOT_ALLOWED_BAN_WINDOW_SECONDS", "600")
    )
    METHOD_NOT_ALLOWED_BAN_SECONDS = int(
        os.environ.get("METHOD_NOT_ALLOWED_BAN_SECONDS", "3600")
    )
    METHOD_NOT_ALLOWED_BAN_COUNTER_PREFIX = os.environ.get(
        "METHOD_NOT_ALLOWED_BAN_COUNTER_PREFIX",
        "digitva_method_not_allowed:count:",
    )
    METHOD_NOT_ALLOWED_BAN_PREFIX = os.environ.get(
        "METHOD_NOT_ALLOWED_BAN_PREFIX",
        "digitva_method_not_allowed:ban:",
    )
    METHOD_NOT_ALLOWED_BAN_MESSAGE = os.environ.get(
        "METHOD_NOT_ALLOWED_BAN_MESSAGE",
        (
            "Access temporarily blocked because this IP sent repeated invalid "
            "POST/PATCH requests to routes that do not allow those methods. "
            "Try again later."
        ),
    )

    # --- Two-step login: local proof-of-work CAPTCHA -------------------
    # docs/policy/authentication-factors.md section 5. Signs the email-step
    # challenge; empty here derives a key from SECRET_KEY at first use (dev
    # convenience only -- production must set this, see create_app).
    CAPTCHA_HMAC_KEY = os.environ.get("CAPTCHA_HMAC_KEY", "")
    # Expected work is 2^CAPTCHA_DIFFICULTY SHA-256 hashes. Measured ~122k
    # awaited crypto.subtle.digest() calls/sec on dev workstation hardware
    # (node --input-type=module benchmark); a modest phone's SubtleCrypto
    # loop is assumed roughly 5-8x slower (microtask overhead dominates at
    # this message size), so ~15-25k hashes/sec there. 2^14 = 16384 lands
    # at roughly 0.7-1.1s on that estimate. Tests set this low.
    CAPTCHA_DIFFICULTY = int(os.environ.get("CAPTCHA_DIFFICULTY", "14"))

    # --- Passkeys (WebAuthn) --------------------------------------------
    # docs/policy/authentication-factors.md section 2. RP ID/origin default
    # to the host/scheme+host of PUBLIC_BASE_URL; env overrides are for
    # development only -- production must not change the RP ID once a
    # passkey has been registered against it.
    WEBAUTHN_RP_ID = os.environ.get("WEBAUTHN_RP_ID", "").strip() or _webauthn_rp_id_default(
        os.environ.get("PUBLIC_BASE_URL", "")
    )
    WEBAUTHN_ORIGIN = os.environ.get("WEBAUTHN_ORIGIN", "").strip() or _webauthn_origin_default(
        os.environ.get("PUBLIC_BASE_URL", "")
    )
    WEBAUTHN_RP_NAME = "DigitVA"
    # --- Collection devices (Path B) --------------------------------------
    # docs/policy/field-data-collection.md. The server URL an enrolment QR
    # carries: the public scheme+host of PUBLIC_BASE_URL unless overridden (an
    # Android emulator reaches the dev host as http://10.0.2.2:8051). Outside
    # debug/testing it must be https (or http to localhost/10.0.2.2), or
    # issuing an enrolment code is refused. Refresh lifetime in days, sliding:
    # proposed decision C1; capped at DEVICE_SESSION_MAX_DAYS from sign-in
    # (proposed C1 addition).
    DEVICE_PUBLIC_URL = os.environ.get("DEVICE_PUBLIC_URL", "").strip() or _webauthn_origin_default(
        os.environ.get("PUBLIC_BASE_URL", "")
    )
    DEVICE_REFRESH_TTL_DAYS = int(os.environ.get("DEVICE_REFRESH_TTL_DAYS", "30"))
    DEVICE_SESSION_MAX_DAYS = int(os.environ.get("DEVICE_SESSION_MAX_DAYS", "90"))

    # --- Historical factor records ---------------------------------------
    # TOTP and recovery rows remain readable for explicit account resets and
    # audit compatibility. They are not a live sign-in requirement.
    AUTH_FACTOR_ENCRYPTION_KEY = os.environ.get("AUTH_FACTOR_ENCRYPTION_KEY", "")

    # --- Registration identifier encryption (app/utils/pii_crypto.py) ------
    # Public KEM key + key id + blind index key: not secret except the blind
    # key, present in every process that writes. The private key is read from
    # a mounted secret file, only by processes that read values (app, worker).
    # docs/current-state/runtime-and-operations.md, "Registration identifier keys".
    PII_KEM_PUBLIC_KEY = os.environ.get("PII_KEM_PUBLIC_KEY", "")
    PII_KEM_KEY_ID = os.environ.get("PII_KEM_KEY_ID", "")
    PII_KEM_PRIVATE_KEY_FILE = os.environ.get("PII_KEM_PRIVATE_KEY_FILE", "")
    PII_KEM_PREVIOUS_PRIVATE_KEY_FILES = os.environ.get("PII_KEM_PREVIOUS_PRIVATE_KEY_FILES", "")
    PII_BLIND_INDEX_KEY = os.environ.get("PII_BLIND_INDEX_KEY", "")
    # --- Station config signing (app/services/station_config_service.py) ---
    # A mounted file holding the server Ed25519 private key as a base64url
    # 32-byte seed (mode 0600, outside the checkout in production; `make
    # ensure-secrets`). Signs the offline station config; unset, issuing a
    # config answers 503. docs/current-state/runtime-and-operations.md,
    # "Station config signing key".
    BUNDLE_SERVER_SIGNING_KEY_FILE = os.environ.get("BUNDLE_SERVER_SIGNING_KEY_FILE", "")
    # Days a signed station config stays valid (bundle spec 6.4).
    STATION_CONFIG_VALID_DAYS = int(os.environ.get("STATION_CONFIG_VALID_DAYS", "180"))
    # Oldest offline bundle (.dvb) the ingest accepts, by its manifest
    # created_at (bundle spec 3.3, owner decision Q3). Keep a retired KEM
    # private key at least this long after a rotation.
    BUNDLE_MAX_AGE_DAYS = int(os.environ.get("BUNDLE_MAX_AGE_DAYS", "90"))
    # PII slice 1b part II-A (docs/kb/pii-slice-1b.md): payload writes store
    # the sealed set in map_payload_version_pii and compare by
    # version_fingerprint. Off until the readers are switched (part II-B);
    # flipped only in the release window, right after `flask pii
    # split-payloads --apply`, never on its own.
    PAYLOAD_PII_SPLIT_ENABLED = os.environ.get(
        "PAYLOAD_PII_SPLIT_ENABLED", "false"
    ).lower() in ("true", "1", "yes")
    # PII slice 2 (docs/kb/pii-slice-2.md): register writes seal the personal
    # columns of va_death_register into pii_sealed. Off until the readers and
    # the backfill ship; flipped only in the release window.
    REGISTER_PII_SPLIT_ENABLED = os.environ.get(
        "REGISTER_PII_SPLIT_ENABLED", "false"
    ).lower() in ("true", "1", "yes")
    # Most sealed name candidates of one subject the duplicate check opens and
    # scores (nearest first); the rest of a crowded window is not decrypted.
    # Candidates with a plaintext name are not capped.
    DUPLICATE_PREFILTER_MAX = int(os.environ.get("DUPLICATE_PREFILTER_MAX", "50"))
    # Most candidates one subject takes from each score-1 branch (registration
    # number, phone, ABHA), nearest first, so a shared number cannot fan out.
    DUPLICATE_STRONG_MAX = int(os.environ.get("DUPLICATE_STRONG_MAX", "50"))
    # The backup gate of every bulk personal-data rewrite (`flask pii
    # sweep-national-id/split-payloads/strip-upstream-copies --apply`, `flask
    # smartva scrub-runs --apply`): the named dump must be at most this old
    # unless --allow-old-backup is passed (logged).
    PII_BACKUP_MAX_AGE_HOURS = int(os.environ.get("PII_BACKUP_MAX_AGE_HOURS", "24"))
    # Per-user budget of requests that carry registration numbers (register,
    # correct, any-time write): one bucket, a limiter string. Number SEARCH
    # (GET /api/v1/cases identifier_number) has its own, wider bucket: a lookup
    # is read-only and a desk searches many numbers an hour.
    IDENTIFIER_RATE_LIMIT = os.environ.get("IDENTIFIER_RATE_LIMIT", "30 per hour")
    IDENTIFIER_SEARCH_RATE_LIMIT = os.environ.get("IDENTIFIER_SEARCH_RATE_LIMIT", "120 per hour")

    # Rows past which GET /api/v1/cases/export.csv answers 413 export_too_large.
    EXPORT_MAX_ROWS = int(os.environ.get("EXPORT_MAX_ROWS", "200000"))

    REDIS_URL = os.environ.get("REDIS_URL") or "redis://localhost:6379/0"

    # docs/policy/access-control-model.md, "Every access goes through authz".
    # A signed-in request to a non-exempt endpoint that authz never decided is
    # refused 403 (always logged; app/services/authz/consulted.py). On in
    # production only; tests turn it on where they probe for it.
    AUTHZ_ENFORCE_CONSULTED = True
    # Resolved grants cached in Redis across requests (authz/grant_cache.py),
    # through the Flask-Caching Redis client. Off in tests: fixtures write
    # grants behind the ORM's back between requests.
    AUTHZ_GRANT_CACHE_ENABLED = True
    AUTHZ_GRANT_CACHE_PREFIX = "digitva_authz:"
    AUTHZ_GRANT_CACHE_TTL_SECONDS = 300
    # Latest notification id per user in Redis (notification_service.py): lets
    # an empty poll skip the database. Raw client, so the key is exactly
    # <prefix><user_id>. Off in tests, which turn it on with a prefix of their own.
    NOTIFICATION_CACHE_ENABLED = True
    NOTIFICATION_CACHE_PREFIX = "digitva_msg:last:"
    # An allocation request runs the stale-allocation sweep at most this often
    # (coder_workflow_service); beat runs it unthrottled. 0 or less: every
    # request. Tests share a real Redis, so TestConfig sets 0.
    CODING_STALE_SWEEP_MIN_INTERVAL_SECONDS = 30
    ICD11_API_BASE_URL = os.environ.get(
        "ICD11_API_BASE_URL", "http://icd_api_service"
    ).rstrip("/")
    ICD11_API_TIMEOUT_SECONDS = float(
        os.environ.get("ICD11_API_TIMEOUT_SECONDS", "5")
    )
    # WHO ICD-11 API answers (GET and ECT search, 200/404) are cached in a
    # dedicated Redis (ICD11_API_CACHE_REDIS_URL) for this many seconds. Empty
    # URL or a timeout of 0 turns it off. DORIS and CoDEdit are never cached.
    ICD11_API_CACHE_REDIS_URL = os.environ.get("ICD11_API_CACHE_REDIS_URL", "")
    ICD11_API_CACHE_TIMEOUT = int(
        os.environ.get("ICD11_API_CACHE_TIMEOUT", str(60 * 60 * 24 * 30))
    )
    # ICD-11 client API (docs/policy/icd11-client-api.md): per-token limit,
    # shared across every operation, and per-IP limit, counted before the
    # token is checked so bad tokens are throttled too. Flask-Limiter strings.
    ICD11_CLIENT_RATE_LIMIT = os.environ.get("ICD11_CLIENT_RATE_LIMIT", "120 per minute")
    ICD11_CLIENT_IP_RATE_LIMIT = os.environ.get("ICD11_CLIENT_IP_RATE_LIMIT", "300 per minute")
    ICD_SEARCH_CACHE_TIMEOUT = int(
        os.environ.get("ICD_SEARCH_CACHE_TIMEOUT", str(60 * 60 * 24 * 7))
    )
    
    CELERY = {
        "broker_url": os.environ.get("CELERY_BROKER_URL") or REDIS_URL,
        "result_backend": os.environ.get("CELERY_RESULT_BACKEND") or REDIS_URL,
        "task_ignore_result": True,
        "beat_dburi": SQLALCHEMY_DATABASE_URI,
        "timezone": "UTC",
        "enable_utc": True,
        "worker_prefetch_multiplier": 1,    # Fetch one task at a time — prevents memory hoarding
        # Recycle a worker child mainly on memory: a child keeps SmartVA's
        # trained models (~240 MiB peak), and the old 100-task recycle idled
        # the worker ~4 s each time while a SmartVA backlog drained (skipped
        # duplicate tasks count too). A count recycle every 1000 tasks stays
        # as a safety net for leaks memory does not show (owner 2026-10-23).
        # The memory cap matches the worker's --max-memory-per-child, so a
        # worker started without that flag (the demo stack's) is capped too.
        "worker_max_tasks_per_child": 1000,
        "worker_max_memory_per_child": 300000,  # KB
        # Export and import jobs run on their own worker (minerva_jobs_worker,
        # -Q jobs), never behind an ODK sync or SmartVA backlog (digitva-wa14).
        "task_routes": {"app.tasks.background_job_tasks.*": {"queue": JOBS_QUEUE}},
    }


class TestConfig(Config):
    TESTING = True
    AUTHZ_ENFORCE_CONSULTED = False
    AUTHZ_GRANT_CACHE_ENABLED = False
    NOTIFICATION_CACHE_ENABLED = False
    # The cache test turns it on with a fake client.
    ICD11_API_CACHE_TIMEOUT = 0
    ICD11_API_CACHE_REDIS_URL = ""
    CODING_STALE_SWEEP_MIN_INTERVAL_SECONDS = 0
    SESSION_COOKIE_SECURE = False
    REMEMBER_COOKIE_SECURE = False
    WTF_CSRF_SSL_STRICT = False
    ODK_CREDENTIAL_PEPPER = "test-pepper-do-not-use-in-production"
    # Off whatever .env holds; the split tests turn it on per test.
    PAYLOAD_PII_SPLIT_ENABLED = False
    REGISTER_PII_SPLIT_ENABLED = False
    # Off and keyless whatever .env holds; the AI tests mock the client.
    AI_ANALYTICS_ENABLED = False
    ANTHROPIC_API_KEY = ""
    GOOGLE_CLOUD_PROJECT = ""
    GEMINI_API_KEY = ""
    # Throwaway in-process keys (app/utils/pii_crypto.py), whatever the
    # developer's .env holds: tests must read what they write.
    PII_KEM_PUBLIC_KEY = ""
    PII_KEM_KEY_ID = ""
    PII_KEM_PRIVATE_KEY_FILE = ""
    PII_KEM_PREVIOUS_PRIVATE_KEY_FILES = ""
    PII_BLIND_INDEX_KEY = ""
    # Tests point this at tests/fixtures/station_config/ when they sign.
    BUNDLE_SERVER_SIGNING_KEY_FILE = ""
    # Use in-memory storage for the rate limiter during tests.
    RATELIMIT_STORAGE_URI = "memory://"
    # Keep test sessions out of SQLAlchemy metadata/schema lifecycle.
    # This avoids Flask-Session redefining the va_sessions table every time
    # create_app() is called across multiple test classes.
    SESSION_TYPE = "filesystem"
    SESSION_FILE_DIR = os.path.join(
        tempfile.gettempdir(), "digitva_test_flask_session"
    )
    # Derive test DB URL from DATABASE_URL (swap db name to minerva_test) so
    # this works both inside Docker (minerva_db_service:5432) and locally
    # (localhost:8450).  TEST_DATABASE_URL overrides everything.
    _base_url = (
        os.environ.get("DATABASE_URL")
        or "postgresql://minerva:minerva@localhost:8450/minerva"
    )
    SQLALCHEMY_DATABASE_URI = (
        os.environ.get("TEST_DATABASE_URL")
        or _base_url.rsplit("/", 1)[0] + "/minerva_test"
    )
    # Use a fixed secret key so CSRF tokens are reproducible within a test session
    SECRET_KEY = "test-secret-key-not-for-production"
    WTF_CSRF_SECRET_KEY = "test-csrf-secret-key-not-for-production"
    METHOD_NOT_ALLOWED_BAN_COUNTER_PREFIX = "digitva_test_method_not_allowed:count:"
    METHOD_NOT_ALLOWED_BAN_PREFIX = "digitva_test_method_not_allowed:ban:"
    ODK_CONNECTION_MIN_REQUEST_INTERVAL_SECONDS = 0.0
    ODK_CONNECTION_FAILURE_COOLDOWN_SECONDS = 60
    ODK_CONNECT_TIMEOUT_SECONDS = 1.0
    ODK_READ_TIMEOUT_SECONDS = 5.0
    ATTACHMENT_FETCH_CONNECT_TIMEOUT_SECONDS = 1.0
    ATTACHMENT_FETCH_READ_TIMEOUT_SECONDS = 5.0
    ATTACHMENT_FETCH_MAX_SLOT_WAIT_SECONDS = 0.0
    # The suite runs against the local store by default so the existing
    # attachment tests keep their disk semantics. The S3 test classes flip
    # ATTACHMENT_STORE themselves and run entirely inside moto, which
    # intercepts botocore before any socket is opened. The endpoint has to be
    # AWS-shaped for moto to recognise the service; the bucket does not exist
    # and the credentials below are obvious fakes, so a test that forgot to
    # start the mock fails to authenticate rather than touching real data.
    ATTACHMENT_STORE = ATTACHMENT_STORE_LOCAL
    S3_SERVER = "https://s3.ap-south-1.amazonaws.com"
    S3_BUCKET = "digitva-test-attachments"
    S3_REGION = "ap-south-1"
    S3_ACCESS_KEY_ID = "testing-access-key"
    S3_SECRET_ACCESS_KEY = "testing-secret-key"
    S3_PREFIX = ""
    ATTACHMENT_PRESIGN_EXPIRY_SECONDS = 300
    SMARTVA_RUNS_KEEP_LOCAL_DAYS = 0
    # Each backup test points DB_BACKUP_LOCAL_DIR / DB_BACKUP_TMP_DIR at its own
    # temporary directory; the timeout is short so a hung pg_dump fails the test
    # rather than the session.
    DB_BACKUP_TIMEOUT_SECONDS = 120
    DB_BACKUP_KEEP_DAILY = 3
    # Characters per minute the client sends (F0 allows about 33,300).
    AZURE_TRANSLATOR_CHARS_PER_MINUTE = int(
        os.environ.get("AZURE_TRANSLATOR_CHARS_PER_MINUTE", "30000")
    )
    MACHINE_TRANSLATION_PROVIDER = "azure"  # a dev env var must not switch the tests
    VERTEX_PROJECT = ""
    VERTEX_LOCATION = "asia-south1"
    VERTEX_TRANSLATION_MODEL = "gemini-3.5-flash"
    ANTHROPIC_TRANSLATION_MODEL = ""
    OPENAI_API_KEY = ""
    OPENAI_TRANSLATION_MODEL = "gpt-6.2-sol"
    TRANSLATION_PROPOSAL_MODELS = ""
    HIBP_PASSWORD_BREACH_CHECK_ENABLED = False
    HIBP_PASSWORD_BREACH_CHECK_TIMEOUT_SECONDS = 1.0
    MAIL_SUPPRESS_SEND = True
    MAIL_DEFAULT_SENDER = "DigitVA Test <test@example.invalid>"
    # Off whatever .env holds: tests exercise the SMTP path and its outbox.
    MAIL_BACKEND = "smtp"
    # Low enough that a test solves it in microseconds; individual tests that
    # care about the difficulty check itself override this further.
    CAPTCHA_DIFFICULTY = 4

    CELERY = Config.CELERY.copy()
    CELERY["beat_dburi"] = SQLALCHEMY_DATABASE_URI
    # Admin COD bucket edits queue a rebuild of the precomputed report rows
    # after commit (app/services/cod_bucket_materialization.py); tests must
    # not send those to the dev broker, so they patch the task when they care.
    COD_BUCKET_REBUILD_ON_COMMIT = False


class DevelopmentConfig(Config):
    DEBUG = True
    AUTHZ_ENFORCE_CONSULTED = False
    SESSION_COOKIE_SECURE = False
    REMEMBER_COOKIE_SECURE = False
    WTF_CSRF_SSL_STRICT = False


def default_config_class():
    """The config class for this process, from FLASK_ENV (production by default)."""
    flask_env = os.environ.get("FLASK_ENV", "").lower().strip()
    if flask_env == "development":
        return DevelopmentConfig
    if flask_env == "testing":
        return TestConfig
    return Config


def demo_celery_settings(celery):
    """A public demo's Celery settings: its own queue and Redis key prefix
    (docs/policy/public-demo.md section 8a), so a demo pointed at the main
    Redis by mistake can neither send to nor consume the main deployment's
    tasks. Shared by the app factory and the beat entry point (make_beat.py)."""
    settings = dict(celery)
    keyprefix = {"global_keyprefix": "demo:"}
    settings["task_default_queue"] = "demo"
    # The demo has one worker: its jobs stay on "demo" (no jobs worker there).
    settings.pop("task_routes", None)
    for option in ("broker_transport_options", "result_backend_transport_options"):
        settings[option] = {**settings.get(option, {}), **keyprefix}
    return settings
