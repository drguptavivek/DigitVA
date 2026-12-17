---
title: Email Delivery Resilience Policy
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-17
---

# Email Delivery Resilience Policy

## Purpose

Define safe operational behavior for outbound authentication emails
(verification and password reset) to avoid SMTP provider abuse, bounce storms,
and accidental delivery from tests.

## Scope

Applies to:

- verification emails
- password reset/setup emails
- Celery email dispatch in `app/services/email_service.py`

## Baseline Rules

1. Outbound delivery is controlled by `EMAIL_DELIVERY_ENABLED`.
2. In tests, real SMTP sends are suppressed with `MAIL_SUPPRESS_SEND=True`.
3. Permanent SMTP recipient failures (5xx, including `SMTPRecipientsRefused`)
   must not be retried.
4. Permanent recipient failures must be written to Redis/cache as a suppression
   entry using `EMAIL_SUPPRESSION_CACHE_PREFIX` and
   `EMAIL_SUPPRESSION_TTL_SECONDS`.
5. While a suppression entry exists, further sends to that recipient are
   skipped at both enqueue-time and task execution time.
6. Transient SMTP failures remain retryable via Celery task retries.
7. `MAIL_BACKEND` picks the transport: `smtp` (default, Flask-Mail) or `ses`
   (Amazon SES v2 `SendEmail` with a raw message, region `SES_REGION`,
   default `ap-south-1`). The message, templates, retry and synchronous-only
   rules above apply to both. Recipient suppression (rules 3-5) only ever
   triggers on SMTP: SES accepts the message and reports bounces later, so
   under `ses` the account-level SES suppression list does that job.
8. The `ses` backend authenticates through the AWS default credential chain
   (the EC2 instance role). No AWS key or SMTP password is stored in `.env`
   or the database. The role needs `ses:SendEmail` (and `ses:SendRawEmail`),
   scoped with an `ses:FromAddress` condition to the sending domain, and
   `MAIL_DEFAULT_SENDER` must be on a verified SES identity. Do not set
   `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` or `AWS_PROFILE` in the
   containers: boto3 would use them before the role. Containers reach the
   role through the instance metadata service, so its hop limit must be 2
   when the app runs in Docker bridge networking.
9. The sender comes only from `MAIL_DEFAULT_SENDER` in the environment; no
   address is set in code. While it is empty no mail is sent, on either
   backend.
10. An SES failure surfaces as `RuntimeError("SES send failed: <ErrorCode>")`
   carrying the AWS error code only, never the AWS message (it can echo an
   address). SES errors are not treated as permanent recipient failures and
   so are retried, bounded by the task's retry limit and backoff; a sandbox
   or identity misconfiguration must not suppress recipients for 14 days.
   `MAIL_SUPPRESS_SEND` suppresses SES sends too.

## Operational Notes

- Suppression entries are TTL-bound and expire automatically.
- Suppression cache read/write failures must fail open (do not break request
  flow), with warning logs for observability.
- This policy does not change account security behavior: users still require
  verification and password setup to complete onboarding.
