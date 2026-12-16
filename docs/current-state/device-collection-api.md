---
title: Device Collection API (Path B server side)
doc_type: current-state
status: active
owner: engineering
last_updated: 2026-12-16
---

# Device Collection API (Path B server side)

The 2026-10-28 refusal boundary supersedes older covered-fields-only
descriptions below. See [the consent policy](../policy/respondent-consent-notice-draft.md#refusal-boundary-owner-2026-10-28). Browser saves and phone sync keep only validated refusal fields; attachment uploads under refusal return `consent_refused`. A deliberate resumption after either refusal uses `resume_refused: true` with a current browser `if_updated_at` or phone `base_updated_at`; later writes must carry a version at or after the refusal barrier. Earlier removed answers are not restored; the first resume rebuilds the draft's prefill (area presets, interviewer, registration answers, `lockedQuestionNames`) from the current case and unit, as for a new draft, so `GET /drafts/<id>` returns it again (same shape). A shared case keeps earlier lawful identity; other interviewers’ open drafts on it are cleared to refusal-only answers (files and saved versions included) when the refusal is recorded, and a hold blocks their further writes. A fresh grant on the holding draft, or submitting it, ends the hold (`digitva-hs7e.15.2`); the submitted case is `refused` and the team may restart it after fresh consent. Each other open draft still requires its own explicit current-version resume. An already-open parallel attempt can record a refusal even after another lawful submission has won the case; the prior submission and its case identity remain unchanged.

Native passkey sign-in is deferred. Enrolled devices currently open a session
with the account password. The local encrypted store still requires the user's
PIN or optional device biometric; this is independent of web sign-in factors.
Web passkeys are created and managed through the browser Profile. See
[Authentication, Login and Onboarding](authentication-and-onboarding.md) for
the web contract.

Server side of the Android collection app (beads `digitva-kmk.1`, hardened
in `digitva-kmk.6`, offline cases in `digitva-kmk.4`, case detail, one
case list and multi-project devices for the Expo app in `digitva-p6fs.24`).
Policy:
[Field Data Collection](../policy/field-data-collection.md) (Path B). Design
and the API contract the app is built against:
`.tasks/2026-09-30-android-collection-app.md`.

## Code

- `app/services/device_auth_service.py`: enrolment codes, device enrolment,
  interviewer sessions, token rotation, bearer resolution, outstanding
  report, admin device list. The module re-exports the code, which lives in
  `app/services/device/` (`tokens`, `eligibility`, `registry`, `sessions`,
  `enrolment`, `demo_enrolment`, `outstanding_work`); import from the facade.
- `app/routes/api/auth.py`: `/api/v1/auth/*` (enrolment, sessions, refresh,
  sign-out), CSRF-exempt; sign-in and refresh replies carry `access`, the
  `GET /api/v1/me/access` body (`app/routes/api/me.py`).
- `app/routes/api/intake/`: `/api/v1/intake/*`, the one intake route set (a package by section: `register`, `cases`, `drafts`, `uploads`, `supervision`; hooks in `_common`)
  (cases, death register, drafts, offline uploads, supervision), either
  credential: the browser cookie (CSRF on a state change) or a device
  bearer token (no CSRF). `app/routes/api/request_helpers.py`: the request
  parsing both blueprints share. The Jinja pages (`app/routes/intake.py`)
  call it and render their CSRF token and interviewer context into the
  template; they have no bootstrap route.
  Removed (owner, 2026-10-04): `/intake/api/*`, the `/api/v1/device/*`
  routes (including `bootstrap`, `units`, `terms`, `instruments`) and
  `/api/v1/client/bootstrap`; they 404.
- `app/routes/admin_devices.py`: admin JSON API (extends the `admin`
  blueprint).
- `app/models/va_users.py::load_user_from_device_token`: the Flask-Login
  `request_loader`.
- `app/services/web_intake_service.py` (facade; code in `app/services/web_intake/`
  by section, digitva-r8nh.12; import from the facade): `submit_device_interview`,
  `find_device_upload`, `serialize_device_upload`; cases (shared with the
  browser): `worklist_page`, `get_case_detail`, `serialize_case_detail`;
  also: `case_prefill`, `case_row`, `get_device_case`,
  `find_device_registration`, `find_device_attempt`, `supervised_case_row`,
  `prefill_policy`.
- UI: **Devices** card in the Setup home People section
  (`admin/panels/project_setup.html`), admin only.

## Tables (migration `d7a3c9e1f5b2`)

| Table | Holds |
|---|---|
| `auth_device_enrolment_codes` | project, `code_hash` (unique), `expires_at`, `max_uses`, `use_count`, `created_by`, `revoked_at`; on a public-demo deployment also one hidden, revoked row per demo account that its `POST /auth/demo-enroll` devices name in `enrolled_via` (the device cap and the purge use it; [authentication](authentication-and-onboarding.md) section 6.8) |
| `auth_devices` | `device_id`, project, name, platform, app version, `secret_hash`, `enrolled_at`, `enrolled_via` (code id), `revoked_at`, `revoked_by`, `last_seen_at`, nullable `client_device_uuid` (migration `c7a3e9d1f5b8`, below); migration `b9e4f2a7c1d3` adds `revoked_compromised`, `signing_public_key`, `signing_key_id`, `signing_key_set_at` (below) |
| `auth_device_signing_keys` | every Ed25519 bundle-signing key a device has held (migration `b9e4f2a7c1d3`): `signing_public_key` (raw 32 bytes), `signing_key_id`, `set_at`, `retired_at` (NULL for the current key); unique `(device_id, signing_key_id)` |
| `auth_device_sessions` | one per (device, interviewer) sign-in: `access_hash` / `refresh_hash` (unique) and expiries, `previous_refresh_hash` (reuse detection), `user_session_version`, `last_seen_at`, `revoked_at` + `revoked_reason`, `outstanding_count`, `outstanding_unique_ids` (JSONB), `outstanding_reported_at` |
| `va_web_intake_drafts.client_draft_id` | the app's draft UUID, unique where not null (`uq_va_web_intake_drafts_client_draft_id`) |

Migration `e4b8d2f6a1c7` adds to `auth_device_sessions`:
`retired_refresh_hashes` (JSONB, the last 5 rotated-away refresh hashes,
newest first; GIN `jsonb_path_ops` index for the `@>` reuse lookup),
`refreshed_at` (last rotation) and `outstanding_client_draft_ids` (JSONB);
and `ix_auth_security_events_user_type_time` on `auth_security_events`
`(user_id, event_type, occurred_at)` for the lockout count.

Migration `f2c6a8d4b1e9` (`digitva-kmk.4`) adds `va_death_register.client_death_id`
(`uq_va_death_register_client_death_id`) and
`map_case_contact_attempts.client_attempt_id`
(`uq_map_case_contact_attempts_client_attempt_id`), both UUIDs unique where
not null, and `auth_device_sessions.outstanding_client_death_ids` (JSONB).

Every code, secret and token is `secrets.token_urlsafe(32)` and stored only
as its SHA-256 hex digest (a slow hash adds nothing for 256-bit random
values). The device secret is compared with `hmac.compare_digest`.

## Authentication

- The `/api/v1/` authentication hook accepts device bearer credentials for
  supported collection/coding APIs. Authorization projects the account onto
  its native worker grants; admin, data-manager, PI and supervisory powers
  are excluded. Account-security, area, people/roles and translation-suggestion
  APIs require a browser session. A bearer request is exempt from CSRF and
  sets no cookie; outside `/api/v1/` a device token is ignored.
- `DELETE /auth/sessions/current` (a cookie: 401) and `POST
  /auth/devices/current/signing-key` (a cookie: 403
  `device_session_required`) need the device session the loader
  stamped on `g.device_session`; the sign-in calls are
  exempt from the bearer pre-step (`UNAUTHENTICATED_ENDPOINTS`, full
  endpoint names). The auth blueprint is CSRF-exempt, which is safe because
  nothing in it acts on a cookie. Bearer responses set no cookie.
- The loader resolves only an unexpired, unrevoked session on an unrevoked
  device whose user is active with an unchanged `auth_session_version` (a
  password or security reset ends device sessions too). `last_seen_at` is
  written at most once a minute.
- The grant is checked at sign-in and at every refresh, not per request:
  the worker needs access in at least one project (`has_device_access`:
  `interviewer_context` non-empty, so a project whose `web_intake_mode` is
  off does not count there, or an explicit coder, coding_tester or reviewer
  grant whose gate is open; owner 2026-10-05; or, since 2026-11-23, an explicit
  `interview_supervisor` unit grant whose gate is open, `digitva-hftq`). Under a
  device credential only that explicit grant supervises: In-charge, project PI
  and data manager powers stay browser-only (`authz.supervision._covering_grants`
  filters grants to `NATIVE_DEVICE_ROLES`). Routes still check their own role. Losing the last one ends
  the session at the next refresh (`session_revoked`), within the 15-minute
  access lifetime. The enrolment project (`AuthDevice.project_id`) is not
  required: it is the device's admin home (listed, revoked and closed
  there) and does not limit which projects the device serves.
- Sign-in mirrors the web password step. The body's `email` field (name
  kept for the app contract) takes an email or a mobile number
  (digitva-kmoy): a value without `@` is canonicalised and matches only a
  unique sign-in number (`va_users.mobile_login`), so an unknown, shared or
  malformed number -- and a mobile-only account that never redeemed a code --
  gets the same timing-equalised `invalid_credentials` as an unknown email.
  Then: active, `sign_in_verified` (verified email or redeemed code), the
  maintenance cutoff. Rate limits: 10/min per IP, 10/min per
  device, 20/hour per account (keyed on the canonical number for a mobile). Every refused
  sign-in is audited as `device_session_failed` with the device id and the
  reason only (`invalid_credentials`, `email_unverified`, `maintenance`,
  `no_interviewer_grant`, `project_intake_off`).
  Other security events: `device_enrolment_code_created`, `device_enrolled`,
  `device_session_opened`, `device_session_revoked`, `device_revoked`
  (detail `compromised`), `device_signing_key_set` (detail `signing_key_id`,
  `via`: `enroll`, `device` or `enrolment_file`; never the key),
  `device_registered_from_file`.
- **Collect Plus install UUID** (digitva-5bzf.4, migration `c7a3e9d1f5b8`).
  `POST /auth/enroll` and `POST /auth/sign-in-qr/redeem` accept an optional
  `client_device_uuid`, the UUID the Plus app minted once per install
  (`offlineIdentity`); the plain build sends none. It is validated before the
  code or token is consumed (a non-string or non-UUID is 400
  `invalid_request`, nothing burned) and stored on the new `auth_devices` row.
  Every enrolment adds a row, so re-enrolling the same install repeats the
  UUID across rows: the column has a plain index, not a unique one (a unique
  client claim would let anyone block an install's enrolment).
  `device_auth_service.device_for_client_uuid(session, uuid)` returns the
  session's own device only when it carries that UUID, for the standalone
  push (offline-api-contract.md section 17); it never returns another row.
- **Bundle-signing keys** (digitva-gb8w.5,
  `app/services/device_signing_service.py`; policy
  `docs/policy/offline-bundle-and-transfer.md` 3.2). An offline station sends
  its raw Ed25519 public key as base64url: at enrolment (`signing_public_key`
  on `POST /auth/enroll`), once later from its own bearer session (`POST
  /auth/devices/current/signing-key`), or, never online, through an admin
  who pastes its enrolment file in Project Setup > Devices (`POST
  /admin/api/projects/<id>/station-registrations`; the row gets an unusable
  secret hash, so it never signs in). A key must decode to 32 bytes on the
  Ed25519 curve. `signing_key_id` is the first 16 lowercase hex characters
  of its SHA-256 (as `compute_signing_key_id` in
  `desktop/crates/digitva-bundle`). The current key is on `auth_devices`;
  every key, the current one included, is in `auth_device_signing_keys`. Set
  once: there is no re-key call yet. Bundle ingest (digitva-gb8w.2) calls
  `bundle_signing_key(device_id, signing_key_id, created_at)`, which refuses
  `device_unknown`, `device_revoked` (compromised, or `created_at` not before
  `revoked_at`) or `signing_key_unknown`, and `verify_bundle_signature`
  (Ed25519 over `b"digitva-bundle-v1\x00"` and the manifest line).
- **Pending terms do not refuse sign-in** (digitva-9an9; onboarding policy
  5.4). The session opens and the token body carries `terms_required: true`
  (refresh too); until `POST /api/v1/me/terms` with `{"accept_terms": true}` records
  acceptance (`terms_accepted`, via `device` for a bearer), every bearer call
  except `DELETE /auth/sessions/current` and `POST /me/terms` answers 403
  `terms_required`,
  and a refresh does not record the outstanding-work report. Contract:
  `docs/current-state/authentication-and-onboarding.md` section 6.5.
- Refresh presents the device id and secret (constant-time), rotates both
  tokens, and slides the refresh lifetime (`DEVICE_REFRESH_TTL_DAYS`,
  default 30, proposed C1) but never past `DEVICE_SESSION_MAX_DAYS` (default
  90) from sign-in (proposed C1 addition). Presenting any of the last 5
  retired refresh tokens revokes the session as reuse (`refresh_reused`);
  the one rotated away under 60 s ago revokes it as a lost-response race
  (409 `refresh_retry_race`). `session_revoked` is kept for administrative
  or device revocation and for a worker left with no active project (grant
  withdrawn or last project closed), the only code the app wipes on; an
  account change (password reset, security reset or deactivation) answers 401
  `session_ended`, which keeps the data.

## Endpoints

The route reference is [API v1 Reference](api-v1.md) (sign-in under
`/api/v1/auth`, access and reference under `/api/v1/me` and
`/api/v1/organization`, intake under `/api/v1/intake`). The admin
enrolment calls and the CLI stay here:

| Call | Notes |
|---|---|
| Admin `POST .../device-enrolments` | Also returns `qr_svg` (segno) and `max_uses`; `Cache-Control: no-store`. The QR server URL is `DEVICE_PUBLIC_URL` (default: scheme and host of `PUBLIC_BASE_URL`; set `http://10.0.2.2:8051` for an emulator). Outside debug/testing a plain-http URL other than localhost, 127.0.0.1 or 10.0.2.2 refuses the code (503, logged); checked when a code is issued, not at startup, so a bad value cannot stop the server. |
| CLI `flask devices create-enrolment-code --project <id> --actor <admin email> [--minutes N] [--uses N]` | `app/commands/devices.py`: same `create_enrolment_code` service, bounds and `device_enrolment_code_created` event; the named active global admin is the recorded actor (`created_by` is not null). Prints the QR payload JSON only. For the emulator run it with `-e DEVICE_PUBLIC_URL=http://10.0.2.2:8051`. |

## Uploads

`submit_device_interview` runs the web path in the named project only:
`start_draft` (scope, case, prefill), which returns the interviewer's own open
draft on the case when there is one (one open draft per interviewer per case;
the upload completes it and sets its `client_draft_id` and `answers_sha256`;
another interviewer's draft is never touched); the envelope's `data` saved as
one section named `device` (taken from the request's `answers_json`, not from `draft.data`); then `submit_draft` with `intake_source =
"device"` (payload `DeviceID` `digitva-device`). The draft records
`meta.deviceId` and `meta.interviewOutcome`.

- **Validity.** `submit_draft` treats a questionnaire as complete only when
  the client's form engine says `valid: true`. The contract's envelope has no
  such field, so the app must send `completion.valid` (or a `valid` member on
  `draft`); without it a complete interview is refused 422 unless it picks an
  incomplete `interview_outcome`.
- **Answers hash** (`digitva-2bxa`; policy "Upload integrity under connection
  drops"). The request carries `answers_json` (the exact JSON text of the
  answers) and `answers_sha256` (64 hex, either case). The route validates
  before any lookup or write: a missing or non-string field or a malformed
  hash is 422 `answers_hash_required`; text over 1 MB (UTF-8 bytes) is 422
  `invalid_interview`; `sha256(answers_json bytes)` compared (constant time)
  with the sent hash, a difference is 422 `answers_hash_invalid`; only then
  `json.loads`, which must give an object (else 422 `invalid_interview`),
  nested at most 6 deep (`check_device_answers`). The hash is stored in
  `va_web_intake_drafts.answers_sha256` (nullable; migration
  `d5f1b8a3c6e2`) as received, before locked answers are overwritten or
  irrelevant answers stripped, on the normal and the superseded path, and is
  echoed as `answers_sha256` in the result. `draft.data` is no longer read.
- **Form slice identity** (`digitva-6pwq.2`). The `draft` envelope may carry
  `definitionSha256` (64 lowercase hex) and `definitionExtensions` (list of at
  most 16 names, `[a-z][a-z0-9_]{0,31}`) beside `instrumentVersion`: the exact
  served slice the answers were filled on. Malformed is 422 `invalid_interview`
  (`check_definition_identity`, via `check_device_times`; the browser PATCH
  path 422s too). They are kept in the draft meta by `/drafts/sync`, PATCH,
  `/submissions` and `/submissions/<va_sid>/revisions`, and `GET /drafts/<id>`
  and the sync reply's `envelope` echo them when recorded. Fetch the slice
  with `GET /instruments/<code>/definition?project_id=&version=&extensions=`
  ([api-v1.md](api-v1.md)).
- **Interview times and clock skew** (`digitva-latk`; policy "Interview
  times"). The `draft` envelope may carry `startedAt` and `completedAt` (the
  device's interview start and completion) and `deviceClockAt` (the device
  clock at the moment of upload), each an ISO 8601 string with a UTC offset
  (`2026-10-01T10:45:00+05:30` or `...Z`). Present but not text, unparsable
  or without an offset is 422 `invalid_interview` naming the field
  (`check_device_times`, in the route before the idempotency lookup, nothing
  stored). Absent is fine. `startedAt` and `completedAt` are kept in
  `meta` (also in a superseded copy) and become payload `start` and `end`
  (else `createdAt` and the server submit time); payload `today` is the
  completion date. The server's re-check (`derive_validation_errors`,
  `strip_irrelevant_answers`) evaluates `today()` at `completedAt` in its own
  offset, not skew-corrected; without it, as before, at the submit time in
  the interviewer's timezone. `meta.clockSkewSeconds` is
  `round(server receipt - deviceClockAt)` in seconds (positive: the device is
  behind), audit only, stored for device uploads and never applied to the
  times. `SubmissionDate` stays the server receipt time. The browser path
  sets no skew and keeps `createdAt` as start and the submit time as end.
- **Idempotency and later versions** (`digitva-xpqm`; the last completed
  version of one interviewer's own interview wins). A resend of the same
  `client_draft_id` with the same hash returns the stored result with 200
  (current case status). With **other answers** it is a later version of the
  interview, never a conflict (`hash_mismatch` is gone, a row stored without
  a hash included): `revise_submission` with `resubmit` and the internal
  reason `resubmitted`, 200. A **new** `client_draft_id` for a case where the
  caller already has a submitted draft (the case's winner, else their latest;
  not when a teammate won or a supervisor closed the case and theirs is not
  the winner: that stays a superseded copy) is the same correction, 201, no
  new draft. The version's completion time is `meta.effectiveSavedAt` on the
  submitted draft: the device `completedAt` corrected by `deviceClockAt`
  (`min(now, now - (deviceClockAt - completedAt))`, as the draft sync), the
  server time without both. The incoming version becomes the coder's when its
  time is not older than the stored (`kept: "incoming"`; a changed payload is
  a new payload version, `revision_reason_code = resubmitted`, the earlier raw
  answers a `replaced` row, a KPI recount queued); an older one is stored as a
  `replaced` history row only (`meta {source: "resubmission",
  effectiveSavedAt, receivedAt}`), once per hash, a retry stores no second
  row (`kept: "server"`). Coding finished (a protected or Not codeable workflow state with no
  open send-back or reopen), a case `duplicate` or `cancelled`, or one a
  teammate's winning submission has overtaken: history only, `kept: "server"`,
  `locked: true`. A resend of a superseded copy with other answers is history
  too, `kept: "server"`, `locked: true`. A phone completion whose interviewer
  has an open server draft with browser saves newer than the completion is
  submitted as today; that draft's content is first kept as a `replaced`
  history row (its own earlier phone syncs are not). A concurrent resend that
  loses the unique index is handled the same way. Another interviewer's id is
  409 `conflict`.
- **Result body.** `{va_sid, case: {death_id, unique_id, status}, outcome,
  superseded, answers_sha256, kept, received_sha256, locked, can_code_now}`.
  `can_code_now` is true when the caller may be offered "Code this case now"
  (`web_intake_service.can_code_now`). `answers_sha256` is the hash of the coder version's answers;
  `received_sha256` is the hash of the answers this request sent, as the
  server received them: the app deletes its copy when it equals what it sent,
  whatever `kept` is (`kept: "server"` is an acknowledgement). `kept` is
  `"incoming"` or `"server"`; `locked` is true when coding is final or the
  case closed, so no version can change the coder's answers.
- **Superseded copy.** When the named case is already `submitted`,
  `duplicate` or `cancelled`, the upload is stored as a draft with status
  `superseded`: its answers kept under the case, no submission, no routing,
  and the case (identity included) untouched. Response `va_sid: null`,
  `superseded: true`. Supervisors cannot yet list these copies.
- Scope: a site outside the interviewer's context in the named project is
  403; a case outside it, or in another project, is 404.
- **Locked answers.** The draft's server-computed prefill decides which
  answers are locked (interviewer identity, area presets, ABHA); their
  values overwrite whatever the upload carries, in the stored section and
  the submission payload, and in a superseded copy (whose draft now stores
  that prefill). A tampered value is never persisted; nothing is refused
  for it (docs/policy/web-intake.md, "Locked prefill").
- **Bounds.** `answers_json` over 1 MB, or answers nested deeper than 6
  levels, is 422 before anything is stored, on the superseded path too
  (`check_device_answers`).

## Cases (`digitva-kmk.4`, simplified in `digitva-p6fs.24`)

Policy: [Field Data Collection](../policy/field-data-collection.md)
("Offline contact details", "Multi-project devices") and
[Web Intake](../policy/web-intake.md) ("Contact data and attempts", "Who
sees which cases"). No migration.

One route set, `/api/v1/intake`, serves the browser (cookie and CSRF) and
the device (bearer); where the two once differed it takes the richer
behaviour.

- **List.** `GET /intake/cases` is the worklist, `worklist_page`. Query:
  `project_id` (optional filter), `mine`
  (true/false), `state` (comma-separated `CASE_STATES`), `limit` (default
  50, clamped to 1..200), `cursor` (from `next_cursor`, opaque); malformed:
  400 `invalid_request`. Body `{cases, counts, next_cursor}`: each row is
  `serialize_worklist_row` (`death_id`, `unique_id`, `project_id`,
  `site_id`, `org_unit_id`, `unit_name`, `source`, `state`,
  `details_pending`, `deceased_name`, `deceased_sex`, `age_years`,
  `date_of_death`, `pending_flag`, `next_visit_at`, `last_contact_at`,
  `has_informant_phone`, `has_informant_phone_2` (booleans), `registered_by_me`,
  `started_by_me`, `my_draft_id`, `other_draft_active`,
  `other_draft_started_at`, `other_draft_started_by`, `va_sid`,
  `other_complete_interview`, `code_now`,
  `created_at`, `updated_at`; `updated_at` is the death row's change stamp, bumped on every edit
  to it)
  plus `possible_duplicates` (`[{death_id, unique_id}]`, up to three, from
  the whole scope); `counts` per state cover the scope, the project and
  `mine` but not `state`. Every state in scope is listed; the app picks its
  active download with `state=`. Order: next visit soonest first (undated
  last), then `updated_at` newest first, then `death_id`; keyset-paged on
  those three, looking one row ahead (a last page of exactly `limit` rows
  already has `next_cursor` null). No phone digits (only the `has_informant_phone` booleans), no
  informant name, address or prefill. `Cache-Control: no-store`.
- **`va_sid`** (the submission id) in a list row and in the detail only
  to the interviewer whose draft became the submission, else null: interview
  forms are their interviewer's own. The supervision list keeps it for
  every case.
- **`other_draft_active`** (bool) and **`other_draft_started_at`** (ISO time
  or null): another interviewer holds an open draft on the case, and the
  earliest `created_at` among those drafts. **`other_draft_started_by`**
  (string or null, owner 2026-11-05, `digitva-vg51`): the display name
  (`va_users.name`) of the interviewer whose open draft is that earliest one;
  null with no other draft. Never the other user's id; only as fresh as that
  draft's last sync. Absent, with the other two, for a reporter-only viewer
  (`can_interview: false`). Additive: older apps ignore it. Computed in the
  same query as the row (`_worklist_select`, a second correlated scalar
  subquery), from `ix_va_web_intake_drafts_death` and
  `uq_va_web_intake_drafts_user_death_open`. Not in supervision rows.
- **`code_now`** (bool, in a list row and in the detail): the caller's own
  submission is `ready_for_coding` in a self-coding project where they code
  (`_code_now`, from the row's `ready_for_coding` column and the resolved
  grants: no extra query). Not in supervision rows.
- **`other_complete_interview`** (bool, in a list row and in the detail): a
  second complete interview of the submitted case exists (a superseded copy
  whose outcome is `completed`, a candidate a supervisor may choose, see
  `GET /intake/supervision/cases/<id>`). Never whose or what; a correlated
  EXISTS on `ix_va_web_intake_drafts_death` in the same query. Also in
  supervision rows.
- **Detail.** `GET /intake/cases/<death_id>` returns `{"case": ...}` built by
  `get_case_detail` (one query over `_worklist_select` with
  `_worklist_scope`, every project of the worker's) and
  `serialize_case_detail`: visible exactly when the worklist would list it,
  any state, else (or a malformed id) 404. Fields: `death_id`, `unique_id`,
  `project_id`, `site_id`, `org_unit_id`, `unit_name`, `source`, `state`,
  `details_pending`, `pending_flag`, `deceased {name, sex, age_years,
  date_of_birth, date_of_birth_partial, date_of_death, place_of_death}`,
  `household_address {address, house_street, village_ward, landmark}`,
  `informant {name, phone, phone_2}` in full, `remarks`, `next_visit_at`,
  `last_contact_at`, `registered_by_me`, `started_by_me`, `my_draft_id`,
  `other_draft_active`, `other_draft_started_at`, `other_draft_started_by`, `va_sid`,
  `other_complete_interview`, `code_now`, `created_at`, `updated_at`. No ABHA, parents' names, other
  users' ids, client ids or duplicate ids. `no-store`. With `prefill`
  (`case_prefill`, the object the web form page receives for the case, so an
  interview started offline opens prefilled; it carries the questionnaire's
  own answers, ABHA and parents' names included, never a phone) only when the
  caller may start or resume the interview: they hold the case's own draft, or
  the case is open (not submitted, duplicate or cancelled); another
  interviewer's draft does not matter. Otherwise the key is absent. The same body,
  prefill rule included, is the reply of every interviewer single-case action
  (`POST /intake/deaths`, `/cases/<id>/flags`, `/visit`, `/attempts`, `/pause`).
  `links`: `{self, attempts, visit, start_interview}` plus `form`
  (the Jinja questionnaire page) when `my_draft_id` is set.
  The submitted interview (`case_submission_view`, digitva case view
  2026-10-22): `submission` `{va_sid, submitted_at, interview_outcome}`
  (plus the caller's `draft_id`) for the interviewer whose draft became the
  case's submission or a supervisor of the case, else null;
  `can_view_answers` follows it; `can_revise` only for that interviewer,
  while `POST /intake/submissions/<va_sid>/revisions` would take a revision
  (case not `duplicate`/`cancelled`, workflow not protected or Not codeable unless
  sent back or reopened; open during active coding); `revise_reason_required` is
  always true; `links.revise` when `can_revise`. The answers open read-only
  at `GET /api/v1/va/<va_sid>/workspace?mode=view`, which admits that
  interviewer and that supervisor without `Action.VIEW`
  (`may_read_submitted_answers`): no COD reference, no SmartVA, and
  `case.history_available: false` (workflow events stay `READ_EVENTS`'s).
- **Offline download.** The app reads the list with its active states
  (`state=registered,scheduled,not_reachable,paused,refused,in_progress`,
  every page) per project, then the detail of each listed case, and keeps
  contact details only for cases in active states, purging them when a case
  leaves those states, on logout and on `session_revoked`.
- **Scope (`_worklist_scope`)**, shared by the list and the detail: per
  project-site of the intake context, no unit filter when a project grant or
  a site grant on that site exists, else the subtrees of the worker's unit
  grants in that project (a sub-select per project over
  `authz.subtree_select`; grants from the request-memoised
  `authz.resolve_grants`); "details pending" only for its starter. A wider
  grant beside a unit grant sees the whole site. The intake
  blueprint computes `interviewer_context` once per request
  (`interviewer_context`, request environ) and passes it to the service.
- **Registration.** `POST /intake/deaths` (body `project_id`, `site_id`,
  `org_unit_id`, optional `client_death_id` and the web register form's
  fields) looks up `client_death_id` first, when sent (the registrant's own -> 200 with the
  case, current state; another user's -> 409; out of scope or another
  project now -> 404, `get_device_case`), then `register_death(...,
  client_death_id=...)`. A concurrent resend that loses the unique index is
  answered 200 the same way. The reply is `{"case": <detail>}` (`case_row`, no
  second scope query), the registrant's own new case, so its prefill is
  present. `register_death`'s content refusals (400), and a list or object in a
  field, are always 422 `invalid_registration`, with or without a
  `client_death_id`. `date_of_birth_partial` (`YYYY-MM` or `YYYY`,
  never with `date_of_birth`) maps in the prefill to `Id10020` = no and the
  WHO `dob_precision` fields.
- **Attempts.** `POST /intake/cases/<id>/attempts`: with a
  `client_attempt_id`, `find_device_attempt` first (same user and case -> 200,
  even after the case has moved on; otherwise 409), then `log_contact_attempt(...,
  client_attempt_id=...)`; 422 `invalid_attempt` for a bad outcome or date,
  with or without a client id. Replies `{"case": <detail>}`, 201 (200 on a
  resend).
- **Visits.** `set_visit` stores no row, so no client id: a resend sets the
  same date again. A bad date is 422 `invalid_visit`. Replies `{"case": <detail>}`.
- Attempts and visits run the browser's service calls, which scope the case
  (`get_death`): a case outside the worker's scope is 404, whatever its
  project.
- Ordering: a case registered offline gets its `death_id` from `/intake/deaths`;
  the app sends registrations, then attempts and visits, then interviews
  (with `death_id`), so `/intake/submissions` always names a case that exists.
- Known gap: an attempt's `attempted_at` (and the case's `last_contact_at`)
  is the sync time, not when it happened offline.

## Multi-project devices (`digitva-p6fs.24`)

- A device works in every project the signed-in worker is an interviewer in
  (the interviewer projects of `GET /me/access`), with no admin step; every project-scoped call
  names its `project_id`. The session lasts while at least one remains.
- **Per-project setup** (replacing the removed device bootstrap, which
  joined these): `GET /me/access` lists the projects, sites and units;
  `GET /organization/<project>/form-options` is `form_options_payload`
  (`config_version`, `enabled_extensions`, `translation_versions`,
  `web_intake_mode`, `instrument_version`, ...); and
  `GET /intake/projects/<project>/prefill-policy` is
  `web_intake_service.prefill_policy`: `direct` (the
  prefill a direct start with no unit gets: interviewer and its locked
  questions), `units` (`{org_unit_id: {answers, lockedQuestionNames}}`, the
  area answers and locked presets a direct start in that unit adds, for every
  unit the worker may pick; presets and org paths resolved in three queries,
  `_unit_prefill_parts`), `answer_fields` (`PREFILL_ANSWER_FIELDS`, WHO
  question -> register column) and `locked_fields` (`PREFILL_LOCKED_FIELDS`).
  All derived from `_prefill_from_death`, which stays the authority: locked
  answers are recomputed on upload. Not described: name, sex, dates and age
  (sent as `prefill.deceased` and mapped by the package), the age and
  partial-birth-date brackets and the place-of-death keyword match
  (conditional; see the builder).
- The app drops a project's local data (drafts, cases, contact details) when
  the project leaves the interviewer projects of `/me/access`, and everything on
  `session_revoked`.
- The enrolment project does not bound the device: closing it ends nothing
  while the worker has another active project. Only an admin revoke (lost
  phone) ends the device; a worker with no active project left gets
  `session_revoked` and the app wipes.

## Collection gate (`digitva-jeyy`)

Policy: [Project Clock and Gates](../policy/project-clock-and-gates.md)
("Data-collection gate"). Code: `app/services/collection_gate.py`.

- **Where:** `va_project_sites.collection_enabled` / `collection_start_date` /
  `collection_end_date` / `daily_interviewer_limit`, and one optional
  `map_org_unit_collection_gate` row per unit (nearest gated ancestor wins,
  `org_grant_service.resolve_unit_collection_gates`). Site and unit both
  apply; the first closed one decides, site first. Dates are inclusive and
  "today" is the project clock (`va_project_master.timezone`).
- **A new start** is a new `va_death_register` row with `source` `register`
  or `direct` (a registration, or an interview with no registration).
  `today_count` counts the caller's such rows since project midnight, for the
  site, or anywhere in the gated unit's subtree, however they arrived (device
  uploads count, though they are never refused). A recorded refusal
  (`POST /intake/refusals`) also creates a `direct` row but is not counted:
  the gate excludes rows whose draft carries `meta.registration_refusal_sha256`.
- **Refused (403 `collection_closed`) only at a new start with no client
  id**, whichever client sends it (in practice the browser):
  `POST /intake/deaths` without `client_death_id`, and `POST /intake/drafts`
  with neither `death_id` nor `client_draft_id`. The check runs after the
  scope check, so a caller without access gets the usual 403 and learns
  nothing about the gate.
- **Never refused:** anything carrying a client id (a phone pushing work it
  already made, maybe offline: `POST /deaths` with `client_death_id`,
  `POST /submissions`, `POST /drafts/sync`, the attachment draft of
  `POST /drafts` with `client_draft_id`, `POST /intake/refusals`, bundles),
  the interview of a registered death (`POST /drafts` with `death_id`), edits
  (`PATCH /deaths/<id>`, identifiers) and revisions. The server cannot tell a
  phone's online start from a later push of offline work, so the phone
  enforces the gate itself from `/me/access`. The phone applies it only when online and the
  stored answer came from a successful `/me/access` within the last 15
  minutes; otherwise it never blocks a new start. ODK Collect sync is not gated.
- **Refusal body** (the usual `{"error", "code"}` plus the gate):

```json
{
  "error": "Data collection for Yelahanka PHC ended on November 5, 2026.",
  "code": "collection_closed",
  "reason": "collection_ended",
  "display_name": "Yelahanka PHC",
  "date": "2026-11-05",
  "daily_interviewer_limit": null
}
```

  `reason`: `collection_paused` (switched off), `collection_not_started`
  (`date` is the start date), `collection_ended` (`date` is the end date),
  `collection_daily_limit` (`daily_interviewer_limit` is the limit reached).
  `date` is null for paused and the daily limit.

- **`GET /me/access`, per project (additive):** `timezone` (IANA),
  `project_today` (`YYYY-MM-DD` on the project clock when the response was
  built), `server_time` (ISO UTC with `Z`), and `collection_gate` with
  `sites` (one entry per site of `actions.interview` or
  `actions.register_death`: the site gate alone) and `units` (tree projects:
  one entry per such site and per selectable unit an interviewer or
  death_reporter reaches there, within that site's action units: site and
  unit resolved together). The keys are the `site_id` and `org_unit_id` the
  app sends on `POST /deaths` and `POST /drafts` / `/submissions`. A closed
  gate never removes `actions.interview` or `actions.register_death`: the
  app (and older APKs) purge a project that loses them.

```json
{
  "project_id": "UNSW01",
  "timezone": "Asia/Kolkata",
  "project_today": "2026-11-06",
  "server_time": "2026-11-06T09:12:30.512000Z",
  "collection_gate": {
    "sites": [
      {"site_id": "KA01", "open": true, "enabled": true,
       "start_date": "2026-11-01", "end_date": null,
       "daily_interviewer_limit": null, "today_count": 2,
       "display_name": "Bengaluru Rural",
       "reason": null, "date": null, "message": null}
    ],
    "units": [
      {"site_id": "KA01", "org_unit_id": "6f0d…", "open": false, "enabled": true,
       "start_date": "2026-11-01", "end_date": "2026-11-30",
       "daily_interviewer_limit": 5, "today_count": 5,
       "display_name": "Yelahanka PHC",
       "reason": "collection_daily_limit", "date": null,
       "message": "You have reached today's limit of 5 new interviews for Yelahanka PHC."}
    ]
  }
}
```

  Per entry: `enabled` (site and unit both on), `start_date` / `end_date`
  (the narrowest window of the two, inclusive), `daily_interviewer_limit` /
  `today_count` (the binding pair: the gate with the fewest starts left;
  `today_count` is the caller's at response time; when neither gate has a
  limit, the most specific gate's count: the unit subtree's, else the
  site's), `open`, and while closed `reason`, `date`,
  `message` (English, for older clients; the app localises from `reason`).
  `display_name` is the deciding gate's name when closed, else the unit
  gate's (if one applies) or the site's. The app adds its own starts since
  the response to `today_count`. At most six queries for all projects together
  (`collection_gate.resolve`), however many units.

## Uploads outside the collection period are held (`digitva-nuy9`)

Policy: [Project Clock and Gates](../policy/project-clock-and-gates.md)
("Uploads outside the collection period are accepted and held"). Code:
`app/services/collection_hold.py`; migration `e5c1h7d3k9a2`.

- **Every upload is accepted** and no reply changes shape (`POST
  /submissions`, the browser submit, any app version). The only visible effect
  is `can_code_now` false for a held interview.
- **Decided once, at the first upload** (`web_intake_service.submit_draft`, the
  funnel of web and device submits; resends, corrections and revisions do not
  re-enter it), for a completed interview with valid consent (a refused or
  incomplete one is already out of coding): the start date on the project clock
  is `draft.startedAt` (with an offset), else the draft's `created_at` (when the
  server first received it, an older APK). Held when, at upload,
  `collection_gate.resolve` (site and unit, stricter wins, `counts=False`) says
  switched off, or the start date is before its start date or after its end
  date. The daily limit never holds.
- **Held** sets `va_web_intake_drafts.collection_hold = 'held'` with
  `collection_hold_reason` (`collection_paused`, `collection_not_started`,
  `collection_ended`) and an audit row `collection_hold_held`. SmartVA is not
  queued; the shared exclusion predicate keeps the interview out of
  allocation, pick lists, coding and review queues, SmartVA, dashboards, KPIs,
  analytics and exports (`duplicate_exclusion.not_confirmed_duplicate_condition`).
- **Clears by itself** when an admin saves the site gate (`PUT
  /admin/api/project-sites/<p>/<s>/collection-settings`) or sets or clears a
  unit gate (`/admin/api/organization/<p>/units/<u>/collection-gate`): the
  `held` rows of that site, or of that unit's subtree, whose start date is now
  covered become `released` (audit `collection_hold_cleared`). No trigger is
  needed: the SmartVA sweep and allocation read them on their next pass.
- **Data manager** (`/api/v1/data-management`, role data_manager or admin):
  `GET collection-holds?status=held|rejected&project_id=&site_id=&limit=&cursor=`
  lists the caller's scope (`dm_grant_scope`: project, project-site, unit
  subtree; admin all), newest first, `limit` clamped to 1..200 (default 50),
  `next_cursor` for the next page; items carry ids, site, reason and times
  only, no personal data. `POST submissions/<va_sid>/collection-hold/release`
  (held or rejected to `released`) and `.../reject` (held to `rejected`), body
  `{"note"}` optional (500 characters), authz TRIAGE on the submission (403 out
  of scope, 409 wrong state), CSRF `X-CSRFToken`. Each writes a
  `va_submissions_auditlog` row (`collection_hold_released` /
  `collection_hold_rejected`, who, when, `va_audit_note`). The data-manager
  dashboard shows the list with Release and Reject buttons.
- **ODK Collect** submissions (no intake draft) are never held.

## Draft sync (`digitva-xz83` part B)

Policy: [Web Intake](../policy/web-intake.md) "Parallel interviews". No
migration (draft `status` is free text; `replaced` is new).

`POST /api/v1/intake/drafts/sync` (role interviewer, either credential, CSRF
for a cookie; body cap 2 MB). The phone's in-progress interview for a
registered case, into the caller's one open draft of it. Covered answers
(`consent_service.strip_unconsented_answers`) are dropped from what is stored
when the consent on file would not pass the gate; the sync is never refused for it.

- **Body**: `project_id`, `site_id`, `death_id` (required; 400 without),
  `org_unit_id`, `client_draft_id` (UUID), `answers_json` +
  `answers_sha256` (exactly as `/submissions`, same 422 codes), `draft`
  (envelope meta: `currentSection`, `startedAt`, `schemaVersion`, ... as the
  upload), `savedAt` (the phone's last local save) and `deviceClockAt` (the
  phone's clock now), both ISO 8601 with a UTC offset and required, and
  `base_updated_at` (the `draft.updated_at` of the phone's last download or
  sync reply, `null` if never).
- **Reply 200** `{draft, kept, conflict, answers_sha256, message, envelope}`:
  `draft` is `serialize_draft` (`updated_at` is the next `base_updated_at`);
  `kept` is `incoming` (the phone's version is the draft) or `server` (the
  draft's own is newer; `envelope` is then present and the phone replaces
  its copy); `conflict` is true when the draft had changed somewhere the
  phone had not seen (draft has content and `base_updated_at` is null or not
  the draft's `updated_at`); `message` is "This interview was also edited on
  another device; the newer version was kept." when `conflict`, else null;
  `answers_sha256` is the draft's content hash while it is the phone's
  untouched version, else null.
- **Errors** (nothing stored): 422 `answers_hash_required`,
  `answers_hash_invalid`, `invalid_interview` (answers not an object,
  too large or deep; `savedAt`, `deviceClockAt`, `base_updated_at` or
  `draft.startedAt` unparsable or offset-less); 400 `invalid_request` (no
  `death_id`, bad `client_draft_id`); 409 `conflict` when the case is
  `submitted`, `duplicate` or `cancelled` (`start_draft`'s refusal, which
  the case lock makes safe against a concurrent submit); 403/404 as
  `start_draft`.
- **Rule** (`web_intake_service.sync_device_draft`): save age on the device
  is `deviceClockAt - savedAt`, so the phone's save is dated `now - that` on
  the server clock (never later than now); the stored `clockSkewSeconds`
  is `now - deviceClockAt`. The draft is dated by `updated_at`, or by its
  stored `effectiveSavedAt` while it is an untouched phone version. The phone
  wins ties and always wins when it saw the current version or is itself the
  draft's last writer. The loser (only on a conflict) is kept as a
  `va_web_intake_drafts` row with `status = 'replaced'`, `client_draft_id`
  NULL, one `history` section, `meta {replacedDraftId, source: web|device,
  effectiveSavedAt, receivedAt}` (`clientDraftId` for a losing phone
  version). A phone win replaces every section with one `device` section
  (locked answers enforced as in any save); a server win writes no change to
  the draft (so a browser tab's `updated_at` stays valid). A browser save
  over a phone version removes the phone's value for every question it wrote.
- **Idempotent**: a resend of the draft's current phone version
  (`answers_sha256` and `client_draft_id` as stored in `meta.lastSync`)
  answers 200 with the same reply and writes nothing; a resend of a losing
  version finds its `replaced` row and stores no second one.
- The draft's `client_draft_id` is never set by a sync (a sync must not
  match `find_device_upload`); the final `POST /submissions` with the same
  `client_draft_id` completes this draft through `start_draft`.
- **Browser guard**: `PATCH /drafts/<id>` takes optional `if_updated_at` (the
  `draft.updated_at` of the last GET/PATCH reply). A different current value
  is 409 `draft_stale` with the message above and nothing written; an
  unparsable value is 400; without it a save works as before. The form sends
  it with every save and asks the interviewer to reload on a 409.

## Interviewer revisions (`digitva-bhpl` part A)

Policy: [Interview Revisions](../policy/interview-revisions.md).

`POST /api/v1/intake/submissions/<va_sid>/revisions` (role interviewer, either
credential, CSRF for a cookie; body cap 2 MB). Code:
`web_intake_service.revise_submission`.

- **Body**: `reason_code` (one of `interviewer_correction`,
  `respondent_correction`, `more_information`, `finish_partial`; no free
  text), `answers_json` + `answers_sha256` (the complete answers, exactly as
  `/submissions`, same 422 codes), `completion` (`{valid, issues}`), `draft`
  (envelope; only `startedAt` and `completedAt` are taken, checked as on an
  upload).
- **Reply 200** `{changed, va_sid, payload_version_id, answers_sha256,
  outcome, workflow_state}`. `changed: false` when the rebuilt coding
  payload's canonical fingerprint equals the active version's: no version, no
  release, no routing, no case move and no audit row. The sent raw answers are
  still kept when their hash differs from the stored one (only answers stripped
  as irrelevant changed): the previous ones as a `replaced` row, the new ones
  as the `final` section, `answers_sha256` set to the sent hash and echoed; the
  same hash writes nothing. The rebuilt payload takes the submitter's name, the
  organization-unit codes and names and the register's ABHA from the active
  version, and locked answers the submit held keep their stored value, so a
  rename after the submit is not a change. Otherwise a new active version
  (`revision_reason_code`, `answers_sha256` set), the previous raw answers kept
  as a `replaced` draft row (`history` section, `meta.source = revision`), the
  draft's `final` section replaced by the new raw answers, the coding
  artifacts and active allocations released
  (`release_coding_for_changed_payload`; allocation audit action
  `interviewer_revision`, the others `..._during_interviewer_revision`), the
  submission re-routed (`reason interviewer_revision`; to `smartva_pending`
  when no attachment is referenced) and one audit row
  `va_submission_revised_by_interviewer` (entity: the new version; the reason
  is on the version, never an answer).
- **Who**: only the user whose draft became the submission (`draft.va_sid`,
  `user_id`, `status = submitted`); anything else, a superseded copy
  included, is 404 `not_found`.
- **Errors** (nothing stored): 409 `revision_locked` (a protected or Not codeable
  workflow state with no open send-back or reopen, ODK-changed ones included; `revision_unlocked` is False until part B), 409
  `case_already_submitted` (finishing a partial after a teammate's complete
  submission), 409 `case_closed` (case duplicate or cancelled), 409
  `case_state_conflict` (an incomplete outcome changed to another while the
  case is in a state the move cannot leave, a teammate's winning submission
  included), 422 `invalid_reason` (the server's own `resubmitted` is not a
  public reason), 422 `answers_hash_required` / `answers_hash_invalid` /
  `invalid_interview`. `outcome_regression` is gone: see **Completed to
  incomplete or refused**.
- **Partial to completed**: the case moves to `submitted`, `death.va_sid` is
  set and the submission enters coding, as a first complete submit. The
  case is taken under `lock_case` first, as `submit_draft` does, and the
  organization unit must still be live (`_require_live_org_unit`).
- **Completed to incomplete or refused** (`digitva-xpqm`, owner: the latest
  completed version wins even then): coding is released first
  (`release_coding_for_changed_payload`), the submission is routed to
  `consent_refused`, the case moves from `submitted` to the outcome's state
  (case transitions `submitted -> paused | refused | not_reachable`, any
  interviewer) and `death.va_sid` is cleared when it was this submission. A
  teammate's superseded copies stay superseded. Applies to the public revision
  and to a `resubmitted` correction alike.
- **Every changed revision** stores the version's completion time in the draft's
  `meta.effectiveSavedAt` (`_completion_time` of the envelope: `completedAt`
  corrected by `deviceClockAt`, else now). No revision or correction sends
  `case_submitted_by_other`.
- **Browser submit of an already submitted draft** (`POST
  /intake/drafts/<id>/submit`, a stale tab or a second completion): decided
  before the draft write lock and the `if_updated_at` check (which stay for a
  draft still `draft`). It is a `resubmitted` correction completed now (the
  answers hashed over their canonical JSON, a browser draft having none):
  200 `{va_sid, draft, superseded: false, validation_err, kept, locked, can_code_now}`.
- **Incomplete to another incomplete outcome** (`partially_completed`,
  `respondent_unavailable`, `refused`): the case moves to
  `OUTCOME_CASE_STATES[outcome]` via `in_progress`, as a submit does.
- Refusals are decided before any write. The two that cannot be (a coder
  finalising in between, a case transition refused) raise after writes and the
  route's error handler rolls the transaction back.
- A completed-to-completed revision syncs the form's identity answers onto
  the case again.
- `GET /intake/drafts/<id>` of a submitted draft returns the complete raw
  answers (the `final` section) in `envelope.data` and, as `answers_sha256`,
  the hash of the answers text held now (null for a browser submit). Every
  submit now stores the `final` section.

## What the Expo phone app sends and keeps (`digitva-0vgh`, `digitva-3nui`)

Client side of the endpoints above; policy in
[Respondent Consent Notice, Draft Text](../policy/respondent-consent-notice-draft.md)
"Phone flow" and [Expo Web Client Boundary](../policy/expo-client.md)
"Refused uploads on the phone". No server change.

- **Consent settings.** Each sync fetches `GET /intake/consent-config` per
  project and caches it in the interviewer's encrypted store
  (`mobile/digitva-collect/src/consentStore.ts`); a failed fetch keeps the old
  copy.
- **Consent decisions** are stored in the same store (`consent:reg:<client
  death id>`, `consent:draft:<client draft id>`, `consent:death:<death id>`
  after the server accepts a registration) and sent as the `consent` object
  (contract 5.3): with `POST /intake/deaths` (`client_draft_id` null) and with
  `POST /intake/submissions` (`client_draft_id` = the body's). A registration's
  decision is not sent again with its interviews. Under a refusal the covered
  fields are removed from the registration fields and from `answers_json` and
  `draft.data` before the hash is computed.
- **Refusals** (409, 422) are stored per item with the server's `error` text,
  `fields`, code, status, Ref and time (`senderr:<id>` in `meta`). A 422 on an
  interview reopens it; a 422 `consent_*` also drops its stored decision so the
  form asks again. A 409 on `/submissions` sets `upload_issue = case_conflict`
  (`code` is always the bare `conflict`; the message tells "already submitted"
  from "closed"): not resent until the interviewer asks, never deleted.

## Notifications (`digitva-hdrv`)

`GET /api/v1/me/notifications?after=<id>` (either credential; contract in
`api-v1.md`) is how the app learns that sync is worth running. Poll on
foreground, about every 60 s while the app is open, and from an Android
background task; each non-empty reply is followed by the normal sync, and
`next_cursor` is kept as the next `after`. The inbox is a nudge: do not act on
a notification alone, a missed poll costs nothing, and ids and kinds carry no
personal data. An empty poll is free for the server, so there is no need to back
off, but do not poll faster than every 30 s.

## Direct start with attachments

A phone interview started without a registered case sends its files to a
server draft identified by its `client_draft_id`:

1. `POST /api/v1/intake/drafts` with `{project_id, site_id, org_unit_id?,
   client_draft_id}` and no `death_id`. A new draft (and its direct case) is
   201; the same id again with the same project, site and unit is the same
   draft, 200. Another interviewer's id, an id already uploaded, or another
   project/site/unit is 409; a malformed id is 400. With a `death_id` the
   `client_draft_id` is ignored (the case's own open draft is returned, as
   before).
2. `PUT /api/v1/intake/drafts/<draft.draft_id>/attachments/<id>` per file.
3. `POST /api/v1/intake/submissions` with the same `client_draft_id`, no
   `death_id`, same project and site: the submit completes that draft instead
   of starting another, so the files are on the submission. Resends are
   idempotent on `client_draft_id` as always. An interview submitted without
   step 1 still works (no files). An answer naming a file the draft does not
   hold (purged, discarded) is 409 `attachments_pending` with nothing stored,
   as for a browser submit; the phone sends the files again, or holds the
   interview as `attachment_missing` when it has no copy of one.

The attachment draft is an ordinary open draft of the interviewer: one never
submitted follows the existing open-draft rules (listed under `GET /drafts`,
discardable with `POST /drafts/<id>/discard`). Its id is set only here, never
by `/drafts/sync`.

## Standalone push (Collect Plus Path C, `digitva-5bzf.6`)

Contract: [offline-api-contract.md](../policy/offline-api-contract.md)
section 17 (wire names, codes). `POST /api/v1/intake/submissions` with a
`standalone` object, optionally `offline_coding`; code in
`app/services/offline_coding_import_service.py` and the route.

- **Device.** `standalone.client_device_uuid` (and `offline_coding.device_uuid`)
  must be the bearer session's device as enrolled
  (`device_auth_service.device_for_client_uuid`), else 403 `device_mismatch`
  before anything is written. A resend of the same `client_draft_id` from
  another device (`meta.deviceId` differs) is 409 `conflict`.
- **Interview.** The ordinary upload (`submit_device_interview`). The unit is
  the live unit `standalone.org_code` names, when the interviewer may name it;
  otherwise the upload starts without a unit (`unrouted_ok`, the one exception
  to `_require_scope`'s unit rule) and routing gives the mapping fallback or the
  unrouted queue. Draft meta `standalone` keeps the device UUID claim, the
  profile snapshot, the org code and whether it matched, the process token and
  the pack versions.
- **Consent.** `standalone.consent` (`{envelope, notice_text, bundle_version,
  bundle_sha256}`) becomes a 5.3 consent on a notice version with `source =
  standalone` (`consent_service.standalone_consent`), stored once per
  (project, language, text hash), never served in the consent config.
- **Coding.** Held in `va_bundle_pending_coding` (key `client_draft_id`,
  `bundle_ids` empty, `result.origin = collect_plus_offline`); a refusal at push
  is stored `rejected` with its code. `_push_refusal` checks the project's
  `self_coding_enabled` for standalone and enrolled codings alike (refused
  `self_coding_required`, the interview kept, `digitva-ssg7.7`). The bundle applier
  (`apply_pending_coding`) hands these rows to `apply_held` once the case is
  ready: allocation for the pushing coder, the server's allowability re-check
  over `mas_icd11_mms` (no WHO call, no DORIS), the final saved with
  `cod_entry_mode_snapshot.coding_origin` and `offline` provenance,
  `coder_finalized`, and `reviewer_eligible` at once when the re-check
  disagrees. The reply's `offline_coding` is `{status, code}` (`pending`,
  `applied`, `refused`).
- **App (`digitva-5bzf.7`, uncommitted).** The standalone store stays its own
  push queue: on the standalone home (behind its PIN) the user confirms "Send
  your standalone records to <server>?" with the counts, the enrolled account
  and a direct-start site (`mobile/digitva-collect/src/standalone/adopt.ts`,
  `AdoptionCard.tsx`); the store keeps that choice and each "Send now" runs
  `uploadQueuedWork` with the account's bearer and `standalone`. The coding row
  keeps `answers_sha256` from coding time (`sync.ts` `sentAnswers`, the hash
  the upload sends); a stale or foreign-device coding is not sent. The draft,
  its coding row and `standaloneConsent:<id>` are deleted together on the 2xx
  only, and only when the reply carries `offline_coding` for a coding sent;
  `refused` codes are kept as notices. 403 `device_mismatch` and 422
  `consent_*`, `standalone_invalid`, `offline_coding_invalid` hold the draft
  (`upload_issue = standalone_refused`), 409 holds it as `case_conflict`;
  both are sent again only on "Send again". `conclusive_cod` is the bare code
  (the server takes the title from its MMS row).
- **Tables.** Migration `f3d9b5c7a2e4`: `mas_consent_notice_versions.source`
  (`project` | `standalone`), `bundle_version`, `bundle_sha256`; the
  (project, version, language) unique key is now partial on `source =
  'project'`, beside a partial unique (project, language, text_sha256) for
  standalone rows. Tests: `tests/routes/test_offline_coding_import_api.py`,
  `tests/migrations/test_add_consent_notice_source.py`.

## Not built

- A standalone push to an unrouted case's attachment draft: `POST
  /intake/drafts` still requires a unit in a project with a tree, so a
  standalone interview with files and no matching org code cannot use the
  direct-start attachment draft.
- Admin UI for per-session revocation (device revoke ends all its sessions).
- Chunked, resumable attachment upload (`attachment_chunk`). The phone sends each file as one
  `PUT /intake/drafts/<id>/attachments/<id>` before the interview, as
  [Phone Attachments](../policy/phone-attachments.md) decides; a direct start (no case) attaches through the attachment draft ("Direct start with attachments", above); the phone makes step 1 with its interview id.
- The admin Devices card shows the unsent count only, not the registration
  ids (they are in the JSON).
- A supervisor view of `replaced` copies. (The phone's draft sync client is
  built: `mobile/digitva-collect/src/draftSync.ts`.)
- A supervisor view of superseded copies and telling the interviewer in the
  web list.

Login, onboarding and device sign-in endpoints: [Authentication, Login and Onboarding](authentication-and-onboarding.md).
