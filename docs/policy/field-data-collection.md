---
title: Field Data Collection Policy (paths, device data, encryption)
doc_type: policy
status: draft
owner: engineering
last_updated: 2026-12-10
---

# Field Data Collection Policy

On the phone, opening an authorised new death report creates or resumes an
encrypted form draft even before a value is entered. This draft stays local
until the registration is explicitly saved. A failed answer save keeps the
questionnaire open and shows a save-specific error. Finish succeeds once the
current answers and completion are durable. Attachment cleanup and clearing an
old send error can be retried separately if they fail after completion.

## Purpose

A verbal autopsy interview is collected with the deceased's name, the
informant's name, the place of death and, for health-system projects, ABHA
identifiers in front of the interviewer. Collection is therefore **unmasked by
necessity**, while coding is **masked**. That asymmetry is the reason this
policy exists: it fixes which collection paths are permitted, and what each one
may keep on the device it runs on.

It governs the WHO VA 2022 questionnaire in every DigitVA-owned client. ODK
Central collection is out of scope — that data is governed by the ODK
deployment and reaches DigitVA only through sync
([ODK Sync Policy](odk-sync-policy.md)).

## Permitted paths

Only these three collection paths are permitted: Path A and Path B, and since
2026-10-27 Path C (standalone Collect Plus, below; owner decision, `digitva-5bzf`).
Any further arrangement — in particular a browser client that persists answers
locally — requires this policy to be amended first.

### Path A — online browser intake

- The interviewer fills the questionnaire in a DigitVA page while connected.
- **No questionnaire answer or identifier is persisted on the device, and
  an attachment only in the one case below.** Drafts live server-side (`va_web_intake_drafts` and its section
  rows); the page's `draftStore` writes every save through
  `/api/v1/intake/...`. See [Web Intake Policy](web-intake.md).
- Authentication is the ordinary Flask-Login session cookie with
  `X-CSRFToken` on every state change. No long-lived credential is issued.
- Losing connectivity means losing only answers typed since the last section
  save. That is the accepted trade for holding nothing at rest.

Owner exception, 2026-10-06 (`digitva-ej1`): audio narration, images and
files the interviewer captures may wait in the browser, **encrypted** (WebCrypto
AES-GCM, a non-extractable per-user key), until the network returns and the
server confirms the upload, for at most seven days, and are deleted at
sign-out. The rules are in [Web Intake Policy](web-intake.md), "Attachments".
Nothing else is buffered: no answer, no identifier.

Specifically prohibited on this path:

- a browser-backed `draftStore` (`localStorage`, IndexedDB), including the
  package's deliberately named `createInsecureWhoVaBrowserDefaults()` helper,
  which exists for prototypes and must never be used here (its plaintext
  attachment store included; the encrypted buffer above replaces it);
- a service worker that caches answers, attachments or API responses carrying
  them;
- personal data in URL paths or query strings, which are logged by proxies and
  kept in browser history.

### Path B — native app with encrypted storage

For offline field work. A native app is required rather than a PWA: browser
storage cannot hold keys in hardware-backed storage, and on iOS it may be
evicted by the operating system while holding the only copy of a completed
interview — a data-loss risk, not only a confidentiality one.

Requirements, all of which must hold before the app collects real data:

- **Encrypted at rest.** Answers *and* attachments are encrypted on the
  device. Audio narration and document images are the bulkiest personal data
  and are covered by this rule, not exempt from it.
- **Keys in hardware-backed storage** (iOS Keychain / Android Keystore), never
  in the application database and never derivable from it alone.
- **One encrypted store per interviewer** (decision C2: phones are shared).
  Each interviewer's answers and attachments are encrypted under their own
  store's data key, released by their own PIN (or, after a forgotten PIN, by a
  password sign-in to that account), so unlocking as one interviewer never exposes another's
  in-flight interviews. A shared device holds several such stores side by side
  and no shared plaintext index of them: the device may reveal that other
  accounts exist, never what they hold.
- **Unlock gate.** A PIN or biometric unlock; the open store and its
  unwrapped key exist only in memory while unlocked (the stored copies stay
  in the Keystore); automatic lock after inactivity. Repeated failed
  attempts lock **only the store being unlocked** for a while and never erase
  it (see "Wrong PINs and PIN reset" below); another interviewer's store on
  the same phone is untouched.
- **Push and purge.** The device keeps only in-flight interviews. Once the
  server acknowledges a submission and its attachments, the local copy is
  deleted. The device is not an archive and holds no history of past cases.
  There is no time ceiling on unsent work (decision C3). This holds for every
  enrolled (non-standalone) account; a Path C standalone phone is the stated
  exception and keeps its records until pushed or removed by the user (owner
  decision 2026-10-27, `digitva-5bzf`; see Path C).
- **Revocable device sessions** (Path B; a Path C standalone phone has no
  server session until enrolled, owner decision 2026-10-27, `digitva-5bzf`).
  A refresh credential is bound to a
  (device, worker) pair, revocable server-side, and revoked automatically
  when the worker no longer holds any grant that opens a device session (see
  "Who may sign in on a device" below). Revocation wipes **that worker's store
  only**, and only when it holds no unsent work (see "Unsent work is never
  purged automatically" below), and refuses further use under that account;
  other accounts on the same handset are untouched.
- **Sign-out keeps the data** (owner decision 2026-10-27, `digitva-dxgj`;
  replaces "wipe on logout"). Sign-out ends the server session and drops
  that interviewer's tokens; their encrypted database, attachments, PIN and
  profile stay on the phone, listed as "Signed out". Signing in again with
  the same account, then that PIN, shows the data, and unsent work is sent
  then. The confirmation asks once, says the data stays and lists by kind
  what is not sent yet (interviews, registrations, contact attempts and
  visits, revisions); a locked store's count cannot be read without its PIN
  and is not shown, and no unencrypted count is kept. Signed-out profiles
  are never removed from the phone. The account menu also has "Switch
  profile" (lock and show the profiles list, session kept) and the profiles
  list "Add profile" (another person signs in alongside). What still deletes
  a store: a revoked session whose store is known to hold nothing unsent.
  Wrong PINs never delete it (owner decision 2026-11-06, `digitva-kfi`).
- **Unsent work is never purged automatically** (owner decision 2026-10-22,
  `digitva-tnr6`). A completed interview not yet acknowledged, an offline
  registration, a queued contact attempt or visit, a queued revision or an
  interview in progress stays on the device until the server acknowledges it
  or the interviewer or a supervisor resolves it. Only rows the server has
  acknowledged, and server copies the device can download again (cases and
  their contacts, settings, form definitions), are deleted automatically.
  - A project that leaves the worker's access (web intake turned off, a site
    form deactivated, a grant paused) keeps its unsent rows. The worklist
    shows "Project paused — N items waiting to send" with the reason; new
    work in that project is blocked; every sync still tries to send the rows
    first, before the access refresh, and a refusal keeps them and is shown.
  - `session_revoked` with unsent work (or while the store is locked, so its
    contents cannot be counted) does not wipe. The tokens are dropped and the
    account is locked into a read-only "access removed — N items not sent;
    contact your supervisor" state: no new work, the encrypted store kept.
    Signing in again (if the server allows it) resumes sending. A later
    unlock that finds nothing unsent completes the wipe.
  - A new death registration being typed in the native app is kept in the
    encrypted store with its client death id (`digitva-3o60`), cleared from
    the screen while the app is hidden and restored on return; only Save or a
    confirmed Discard removes it. The browser registration keeps its
    wipe-on-hide rule.
  - **Security trade-off, accepted by the owner:** after an administrative or
    lost-device revoke, unsent interviews (with names, phone numbers and
    answers) remain on the handset, encrypted under the interviewer's PIN and
    the Keystore-held keys; wrong PINs only lock it for a while. The
    server can no longer receive the outstanding-work report for that device,
    so the last report before revoke is the record of what it holds.
- **Outstanding work is visible server-side.** Each sync reports the device's
  count of unsent interviews and their unique ids. Because there is no
  retention ceiling, this is the only way anyone can tell what a lost phone was
  holding; without it, unsent interviews are invisible to the organization
  until they arrive.

### Path B design (updated 2026-10-11)

Built to `.tasks/2026-09-30-android-collection-app.md` (epic
`digitva-kmk`). The parts that are policy:

- **Enrolment by one-time QR.** An admin creates an enrolment code for one
  project (default single use, one hour); the QR holds only the server URL,
  the project id and that code. The app accepts only a server that passes
  the rule compiled into the build (an https host under
  `causeofdeathindia.com`; mobile-sign-in.md section 7) and shows that host
  before redeeming the code, so a forged QR cannot send an interviewer's
  password elsewhere. The device
  secret it receives is used only to open interviewer sessions.
- **Interviewer sign-in** takes the account's email or mobile number
  (unique, from a redeemed code or verified email; mobile-sign-in.md) and its
  password. Native passkey sign-in is deferred. A device session requires an
  active grant that opens its gate for `interviewer`, `coder`,
  `coding_tester` or `reviewer` in at least one project (or a `death_reporter`
  grant in a project that keeps a death register) (see "Who may sign
  in on a device" and "Multi-project devices" below), checked again at every
  refresh.
- **Tokens**: opaque, stored hashed; access 15 minutes; refresh rotated on
  every use and presented with the device secret; reuse of a retired refresh
  token revokes the session. Proposed C1: refresh lifetime 30 days, sliding,
  and (proposed addition) at most 90 days from sign-in, after which the
  interviewer signs in again. Expiry never loses data (the store is keyed by
  the PIN).
- **Only revocation wipes**, and then only a store with no unsent work (see
  "Unsent work is never purged automatically" above). The app wipes an
  interviewer's store only when the server answers `session_revoked`, which it sends only for an
  administrative or device revoke (a lost phone must not keep data) or when
  the worker has no access left (every interviewer, coder, coding_tester and
  reviewer grant withdrawn, or their last project closed). Closing the device's enrolment project alone ends nothing while
  the worker has another project, so moving between phones and projects is
  not hampered. A password or security reset or a deactivated account answers
  `session_ended`:
  the session is over but a forgotten-password reset must not destroy unsent
  field work. Token reuse (`refresh_reused`, or `refresh_retry_race` when a refresh
  response was lost), expiry and an unrecognised device end the session but
  keep the data: the interviewer signs in again and the unsent interviews are
  still there. A replayed token is a theft signal, not proof the phone is
  lost, and wiping on it would turn a flaky network into data loss.
- **Local unlock on the device**: after server sign-in, the encrypted store is
  opened with the interviewer's PIN or optional device biometric. This local
  unlock is not a server factor and does not add permissions.
- **Store key** (owner decision 2026-11-06, `digitva-kfi`): each store has
  its own data key, the SQLCipher passphrase, which never changes for the
  life of the store. It is kept in two wrapped copies in Keystore-backed
  SecureStore: one wrapped by a key derived from the PIN and a random
  per-store Keystore secret, and one the app releases only after a
  successful password sign-in to the server **for that same account** (the
  reset copy). A new store gets a random data key. A store created before
  this change keeps its original passphrase (the Keystore secret joined with
  the old PIN) as its data key: on the next correct PIN the app writes both
  copies beside it, so nothing in the database is rewritten or re-encrypted,
  and until both copies are written and verified the old PIN path keeps
  working. A store that never unlocks on the new version has no reset copy,
  so its PIN cannot be reset. Biometric unlock releases the PIN from a
  Keystore entry that requires a strong biometric. PIN at least 6 digits.
- **Wrong PINs and PIN reset** (owner decision 2026-11-06, `digitva-kfi`;
  replaces "five wrong PINs wipe that store"). No number of wrong PINs
  erases anything. The first five wrong PINs in a row are free (a warning
  from the third); after the fifth the store refuses any PIN for 1 minute,
  after the sixth 5 minutes, after the seventh 15 minutes, and after the
  eighth and every later one 60 minutes. A PIN tried while locked is not
  tried or counted. The count and the time of the last wrong PIN are stored
  beside the key copies, so the wait survives closing the app or restarting
  the phone. Only a correct PIN or a PIN reset clears them. Clock limit:
  setting the phone clock back restarts the full wait from the new time, but
  Android gives an app no clock that survives a restart and cannot be set,
  so setting the clock forward shortens the wait. An interviewer who forgot
  the PIN uses "Forgot PIN? Sign in with password" on the unlock screen:
  after the server accepts the password for that account, the app opens
  the store with the reset copy, asks for a new PIN and keeps every
  interview, unsent work included. The permission is granted only by a
  sign-in started from "Forgot PIN?" for that same account (an ordinary
  password sign-in grants nothing, so a deep link cannot set a PIN), held in
  memory for a few minutes, used once, and cleared on a successful unlock, on
  lock and when the reset flow is left; signing in as a different account
  never resets this one. Resetting drops the fingerprint and screen-lock entries (they
  held the old PIN). A standalone (Path C) account has no server password,
  so it has no reset; its only way out of a forgotten PIN is to erase
  (owner decision 2026-11-06). Once five wrong PINs in a row are used up
  (locked or not), the unlock screen shows "Forgot PIN?", never before. It
  opens a destructive confirmation saying every interview on the phone that
  was not exported is deleted for good, and the person must type the
  confirmation word before the button works. Confirming wipes that
  account through the same routine as any standalone wipe and returns to
  standalone setup; cancelling deletes nothing. The erase happens by this
  explicit typed choice only; nothing is ever wiped automatically.
  - **Threat model, accepted by the owner:** the PIN is a 6-digit gate, a
    million guesses. The lockout stops guessing through the app. Against an
    attacker who can run code as the app on the phone, or extract its
    Keystore entries, the PIN adds little: the PIN-wrapped copy can be
    brute-forced in seconds without SQLCipher's key stretching, and the
    reset copy is protected by the Keystore alone (app policy, not
    cryptography, ties it to a server sign-in). Protection at rest therefore
    rests on the Keystore and Android's own lock, as it did for the store
    secret before. The stronger form, a reset copy wrapped by a per-account
    secret the server returns only on sign-in, needs a server endpoint and
    is not built.
- **Idempotent upload**: each interview carries a client draft id; a resend
  returns the first result. An interview for a case a teammate already
  submitted is kept as a superseded copy, never left on the phone.

**Built, server side** (`digitva-kmk.1`, 2026-09-30): enrolment codes and
QR, device enrolment, interviewer sessions with password and the grant check,
hashed opaque tokens with rotation and reuse revocation,
device revoke, access summary, idempotent upload with the superseded-copy path,
and the outstanding-work report
([Device Collection API](../current-state/device-collection-api.md)).
Hardened (`digitva-kmk.6`): request and answer size bounds, the 90-day
absolute cap (`DEVICE_SESSION_MAX_DAYS`, proposed), device-bound refresh,
reuse codes separate from revocation, device units and translations endpoints,
outstanding draft ids, and refusal
of a plain-http `DEVICE_PUBLIC_URL` outside development. The refresh
lifetime is the proposed 30 days (C1) behind `DEVICE_REFRESH_TTL_DAYS`, and
enrolment codes are admin-only; both stay owner decisions.

**Built, app phase 2a** (`mobile/digitva-collect`): enrolment, password sign-in,
per-interviewer plain SQLite drafts, upload gated on the form's verdict or an
incomplete interview outcome, push and purge, wipe only on `session_revoked`
(other refusals mark the account "sign in again"), units and translations
from the device API.

**Built, app phase 2b** (2026-09-30): each interviewer's drafts are a
SQLCipher database keyed by a random Keystore-held secret joined with a PIN
of 6-16 digits; optional biometric unlock releases the PIN from a Keystore
entry that needs a strong biometric; wrong PINs lock that store for a growing
time and erase nothing (`digitva-kfi`, 2026-11-06; until then five wrong PINs
wiped it and ended the session); the app locks after 5 idle
minutes or over a minute in the background, saving the open draft first;
FLAG_SECURE covers every screen. Checked on the emulator (encrypted file,
lock, PIN counter, wipe); biometric enforcement needs a real device. Builds
stay debug-only and must not collect real interviews until C4 is settled.

**Deleting an unsent interview draft on the phone** (owner 2026-10-24,
`digitva-wy90`). "Delete draft" is in the interview's ⋮ menu and on a draft
row of the Interviews list, only for a draft that was never sent: not
completed (not queued, ready to send or sending), no server draft id, no
upload issue, no stored send refusal and no attachment the server confirmed.
A draft that was sent once and reopened is not offered. A danger
confirmation precedes it; the delete then removes, in one transaction, the
draft row, its consent record, its attachments, its stored form choices and
its send-error note, then returns to the worklist with "Draft deleted".
Nothing is deleted on the server (a never-sent draft has no server copy).
Registration and revision discards are unchanged.

**Built, phase 3 offline cases** (`digitva-kmk.4`, 2026-09-30; one case
list since `digitva-p6fs.24`): the device's case list is the browser
worklist of one project. The app downloads the cases in active states
(waiting for a visit, refused, in progress) with that list and then each
case's detail (with its prefill, which the server sends only for a case the
worker may start or resume) into the encrypted store, and replaces them
on every refresh, so a case that leaves the active states leaves the phone:
no history is kept. Deaths
registered, contact attempts logged and visit dates set offline are queued
with client ids, sent registrations first, and deleted on acknowledgement;
pending registrations are part of the outstanding-work report.
Attachments are not built yet.

**Offline contact details** (owner, 2026-10-03, `digitva-p6fs.24`). This
replaces the earlier "phones stay hidden on the device". An authorized native
worker may download the full contact details of an **active** case in their
scope (waiting for a visit, refused, or in progress; the app decides from the
case's `state`) into their encrypted per-interviewer store: the informant's
name, both full phone numbers, the household address fields (address, house
or street, village or ward, landmark) and the remarks. They come only from the
single-case detail call, never from a list. They are kept exactly like
drafts: deleted when the case leaves the active states, on logout, and on
`session_revoked` (device or administrative revoke, withdrawn grant); a case's
contact copy is a server copy, so it goes even when unsent drafts are kept. ABHA
number and address and the father's and mother's names are never in the
detail's own fields (the case prefill keeps what it already carried). Cases
in other states may be listed online without phone digits; the app does not
keep their contact details, so the device still holds no history of past
cases.

**Who may sign in on a device** (owner, 2026-10-05). Coders, coding testers
and reviewers may sign in to the app without any interviewer grant. Device
sign-in and refresh need at least one of: an interviewer grant that reaches a
project whose web intake is not off (so an interview can start), or an active
`coder`, `coding_tester` or `reviewer` grant whose gate is open (the same
"opens its gate" rule the web app applies). Demo-training grants never
count. A user holding only other roles (collaborator, data manager,
supervisor, site or project PI) is still refused with 403
`no_interviewer_grant`; the code keeps its name because the app matches on
it, only the message changed. The session carries no authority of its own:
every route still checks its own role, action and scope, so a worker who only
codes can use only the coding routes and the interview and intake routes
remain interviewer-only. The automatic revocation above applies when the
user holds none of these any more, and a worker with an interviewer grant in
a web-intake-off project but a coder grant elsewhere keeps the session. The
per-worker encrypted store and its wipe rules are unchanged; for a worker who
only codes the store holds no collected interviews, so a wipe loses nothing
that was not already on the server. A data manager or admin may use the app
only when they also hold an allowed collection or coding grant; the app has no
data-manager or administrator functions, and the bearer token cannot reach
those web routes. A device refresh token lasts up to 30 days (90 at most),
longer than a 30-minute web session; a lost phone is handled by revoking the
device.

**Unified collection and online coding** (owner 2026-10-28, `digitva-6rxf`;
supersedes the collection-only UI restriction in `digitva-cpx5`). Both APK
variants offer the existing online coding queue and shared case workspace to
signed-in users with coding access. The server remains authoritative for every
case and preserves the self-collected-case restriction outside self-coding
projects: a coder is never allocated, from the random pool or by pick, a case
they submitted themselves (server-enforced; owner 2026-11-12, `digitva-9xn9.22`). Plus adds local coding only under the same-project self-coding and
coder permission rule below. Review access has the same online reach in both variants
(see the Review tab below); offline review stays Plus-only. No separate app identifier or account migration is needed.

Code (online) tab (owner 2026-11-07, `digitva-toyw`): in both variants an enrolled
account with `coding_access` gets a bottom-tab "Code" that opens the online coding
queue (`/coding`), not only the case rows on Home and Interviews. Offline coding
stays Plus-only.

Review (online) tab (owner decision 2026-11-07, `digitva-toyw.1`): in both variants an
enrolled account with `reviewing_access` (not blocked, no sign-in pending) gets a
bottom-tab "Review", after Code and before Sync, opening the online review queue
(`/reviewing`). The server stays authoritative for who may review which case.
Offline review stays Plus-only.

**Multi-project devices** (owner, 2026-10-03; no older apps in the field,
so no compatibility path, 2026-10-04). A native device may hold data for
every project the signed-in worker is an interviewer in (the intake
context), with no admin step. Every project-scoped request names its
project, which must be one of those; the enrolment project is not a default
and does not limit access (it stays the device's admin home: listed and
revoked there, and its closure ends the device). The session lasts while the
worker holds at least one grant that opens a device session (an interviewer
project, or a coder, coding_tester or reviewer grant elsewhere) and is revoked
(`session_revoked`) when none remains. When a project drops out of the
access summary's project list the app deletes that project's server copies
(cases, contact details, settings, form definitions) but keeps its unsent
work (drafts, registrations, queued actions and revisions) as a paused
project until it is sent or resolved (owner decision 2026-10-22). The
browser (Path A, PWA included) is unchanged: no multi-project persistence
and no offline storage.

**Which cases a worker sees** (owner, 2026-10-03), on the device as in the
browser ([Web Intake](web-intake.md), "Who sees which cases"): the death list
and its contacts are shared by every worker of a unit; a worker granted on
several units, in one project or several, sees each granted unit's subtree in
its own project; a site grant sees that whole project-site and a project
grant the whole project, and where a wider grant overlaps a unit grant the
wider wins. Interview forms stay the worker's own: the submission id
(`va_sid`) appears in a case's list row and detail only for the worker who
started its interview.

### Interview times (owner, 2026-10-04, `digitva-latk`)

Every interview, from the browser or the app, records three times:

- **Interview start**: the device or browser time the interview was opened.
- **Interview completion**: the device time it was marked complete.
  Marking it complete again updates this time.
- **Upload (receipt)**: the server time the interview arrived.

**Clock skew** is one stored number: the difference between the device's
clock at upload and the server's receipt time. It is for audit and for the
two-device conflict rule ([Web Intake Policy](web-intake.md), "Parallel
interviews"). It does not change the interview times.

The submission payload's `start` and `end` come from the start and completion
times; `SubmissionDate` stays the server receipt time.

The server's re-check of relevance and constraints evaluates `today()` at the
device's raw completion time, whatever the device considered local, not the
upload time and not skew-corrected. An interview finished offline days earlier
is not refused for it.

Built server-side (`digitva-latk`; detail in
[Device Collection API](../current-state/device-collection-api.md)):

- The device envelope carries `startedAt`, `completedAt` and `deviceClockAt`
  (ISO 8601 with a UTC offset); a malformed or offset-less one is refused
  422 `invalid_interview`. Start and completion are stored in the draft's
  meta, and `deviceClockAt` yields the stored clock skew.
- Payload `start` and `end` are `startedAt` and `completedAt` when present
  (else the draft's open time and the server submit time, as before);
  `SubmissionDate` is the server receipt time.
- The re-check evaluates `today()` at `completedAt` in its own offset when
  present, else at the server submit time as before.

Still the app's (`digitva-latk`, `mobile/`): `markCompleted`
(`mobile/digitva-collect/src/drafts.ts`) sets only a flag and records no
completion time. It must record `completedAt`, update it when completion is
sent again, and send `startedAt`, `completedAt` and `deviceClockAt` in the
envelope. Until then an app upload has no times and the server falls back to
the old behaviour. The browser keeps the draft's `createdAt` as start and the
submit time as completion, with no skew.

### Upload integrity under connection drops (owner, 2026-10-04, `digitva-2bxa`)

Owner concern: another app saw dropped connections corrupt data and create
duplicate uploads. The rules:

- **Client ids.** Every offline write carries one: `client_death_id` for a
  registration, `client_attempt_id` for a contact attempt, `client_draft_id`
  for an interview. A resend returns the first result, never a second record.
- **One transaction.** The server commits the whole interview in one
  transaction before it replies.
- **Delete after a matching acknowledgement.** The device deletes its copy
  only after an acknowledgement that matches what it sent.
- **Exact text and hash.** The app sends the answers as one exact JSON text
  string (`answers_json`) plus `answers_sha256`, the SHA-256 of that exact
  string. The server hashes the bytes it received and compares. A mismatch is
  refused 422 and nothing is stored. Only then does it parse. Neither side
  re-serialises the answers, so JavaScript and Python number formatting
  cannot differ.
- **What the server stores.** It stores that hash, computed over what was
  sent, before locked answers are overwritten and irrelevant answers
  stripped. It echoes the hash in the acknowledgement. The app verifies the
  echoed hash and the death id before it deletes its copy.
- **Resend with the same `client_draft_id`, or a later upload of the same
  interview** (owner, 2026-10-05, `digitva-xpqm`). There is no hash conflict:
  `hash_mismatch` is gone. The same hash is 200 with the stored result. Other
  answers are a later version of the interviewer's own interview, and the
  last completed version wins by completion time
  ([Web Intake Policy](web-intake.md), "Parallel interviews"): a newer one
  becomes the coder's version through the revision path, an older one, or any
  one after coding is final, is stored as history. The reply always says
  which: `kept: "incoming"` (the coder has the answers just sent) or
  `kept: "server"` (the coder keeps a newer version; the sent answers are
  history), `locked` (coding is final or the case closed), and
  `received_sha256`, the hash of the answers the server received, while
  `answers_sha256` stays the coder version's hash. The server answers the
  app's old shape (answers only in `draft.data`) with 422
  `answers_hash_required`, so the app side ships with it.
- **Acknowledgement rule.** The app deletes its copy when `received_sha256`
  equals the hash it sent (and the case id matches), whatever `kept` says:
  `kept: "server"` is an acknowledgement, the server has the answers. It
  never deletes on `answers_sha256` alone. On `kept: "server"` with `locked`,
  the app tells the interviewer a newer completed version is already with the
  coder, and that a send-back or reopen is the way to change it.
- **Timeouts.** Every app request has a timeout, so a dead connection fails
  the run with everything kept instead of hanging.
- **Case list refresh.** The app writes the replacement case list in one
  local transaction, so a kill mid-write leaves the old list.

This closes a data-loss path that exists today: the upload succeeds, the reply
is lost, the interviewer edits the completed draft, and the resend returns the
old stored result, so the app deletes the edited copy.

Built, server half (`digitva-2bxa`, `digitva-xpqm`): `answers_json`,
`answers_sha256`, the 422 (`answers_hash_required`, `answers_hash_invalid`),
the stored hash, and the `kept` / `received_sha256` / `locked` reply (see
[Device Collection API](../current-state/device-collection-api.md), "Uploads").
Still to build in the app: dropping its `hash_mismatch` handling, deleting on
`received_sha256`, the notice for `kept: "server"`, request timeouts (none
today) and the transactional case list write.
Client-id idempotent resend is built (see "Idempotent upload" above).

### Form version (owner, 2026-10-04, `digitva-xuf9`)

The form is compiled into the app. A question or logic change needs a new app
build. The server records the phone's form version (envelope
`instrumentVersion`, stored as payload `FormVersion`) but never compares it,
and it re-checks answers against its own server instrument. So an older phone's
answers can be stripped by rules it never showed.

Rule:

- The server publishes its form version in form-options: the server
  instrument's own version, not the web bundle's file time.
- An app whose bundled version is older blocks **new** interviews with "update
  the app". It never blocks an upload.
- The server never refuses an upload on version. It flags
  `FormVersion` != current for QA.
- The app's version is refreshed at each sign-in.
- Owner, 2026-10-04: the server publishes the current form version and its
  history at `GET /api/v1/instruments/<code>/versions`: each version and the
  date-time it became active on this server, newest first. The server records
  a version the first time it serves it, so no deploy step is needed.

Built (server half, `digitva-xuf9`, 2026-10-05):

- `GET /api/v1/instruments/<code>/versions` and `mas_instrument_versions`
  (instrument code, version, `activated_at`, and the full composed definition;
  unique on code + version). A version is recorded the first time this server
  serves it, once per process, `INSERT ... ON CONFLICT DO NOTHING`.
- form-options `instrument_version` is the composed version string
  (`<WHO version>-<first 10 hex of the composed definition's SHA-256>`, e.g.
  `2026081401-3833e95fb5`), and `definition_sha256` fingerprints the project's
  slice so an app with it cached skips the fetch.
- Re-check by version (owner, 2026-10-04): `derive_validation_errors` and
  `strip_irrelevant_answers` in `app/services/web_form_relevance_service.py`
  take an optional `version`; a recorded version is judged by its stored
  definition, an unknown one by the current server instrument.
  `form_version_of(meta)` reads it from the envelope; submit and revision
  pass it. A version this server never served (the browser's bundled form)
  is judged by the reduced server instrument, as before.

Built server-side (`digitva-xuf9`, 2026-10-05): the versions endpoint and
`mas_instrument_versions`; form-options `instrument_version` is the composed
version; an upload is re-checked against the version it names when this
server served it (else the current rules); the payload carries
`form_version_outdated` (true for a served version older than the current
one; never a refusal); `auth_devices.app_version` is refreshed from an
optional `app_version` on `POST /auth/sessions` and `/auth/sessions/refresh`.

The app half (send `app_version` at sign-in and refresh, compare versions,
block new interviews on an outdated form) is built by the Expo session
(`digitva-6pwq.1`, closed).

### Form definition from the server (owner, 2026-10-04, `digitva-6pwq`)

The form is already data: a JSON definition (sections, questions, choices,
relevance, constraints, calculations) run by a generic engine
(`vendor/who-va-2022/src/generated/who-va-2022.instrument.json`,
`src/engine/`; the controls in `src/ui/question-controls.tsx` name no
question). Today it is bundled into the app at build time, and DigitVA's
extensions are added to it in code (`src/digitva-extension.ts`).

Rule:

- The server builds each project's complete form (the WHO definition plus
  that project's enabled extensions, with the package's own composer) and
  serves it as JSON, with its version, a SHA-256 fingerprint and an ETag.
  The server re-checks answers against that same definition.
- JSON only. No XForm XML (it would need a second engine) and no YAML.
- The app downloads the definition, checks the fingerprint, caches it per
  version and renders it. Question, label, choice, relevance, constraint and
  order changes need no app build.
- A draft stays on the version it started with. The app keeps a version
  cached until every draft on it has uploaded. Exception (2026-10-22,
  digitva-oxvt): a draft saved without a definition pin (an earlier build)
  whose form cannot be recovered exactly moves to the project's current form
  with a visible notice and is pinned to it; answers to questions that form
  no longer asks stay in the draft (section `_other`) but are not part of the
  submission.
- The definition names the engine version it needs. An app whose engine is
  older refuses it and asks for an update: new control types, expression
  functions or engine changes still need an app build.
- The bundled form stays as the fallback until the first download. With a
  served definition, "older version" in the rule above means the app has no
  current definition its engine can run; it then blocks new interviews,
  never uploads.

Built (server half, `digitva-6pwq`, 2026-10-05):

- `tooling/who-va-2022/build-composed-instrument.mjs` (`npm run
  build:composed-instrument`) composes the package's
  `createWhoVa2022Instrument(ALL_DIGITVA_EXTENSIONS)` (the form the app
  renders), keeps the full definition and tags every section and question a
  conditional extension (`social_autopsy`, `narration_language`,
  `death_summary`, `medical_records`, `abha`) contributes with
  `extensions: [..]`. It fails unless, for all 32 subsets, the tagged items
  filtered by the subset equal the package's own composition for it (names and
  order, every item deep-equal). `order` numbers may differ because a subset
  that omits a layer renumbers the layers after it; the check requires the
  relative order, ties included, to be identical. Output
  `app/data/who-va-2022.composed.json`, deterministic, with top-level
  `version` and `engineVersion: 1`.
- `app/services/served_form_service.py` loads the file once and serves
  `GET /api/v1/instruments/<code>/definition?project_id=`: the file minus the
  items whose tags are all disabled for the project, serialized once per
  distinct set of enabled extensions; ETag `"<sha256>"` and
  `X-Definition-SHA256`, `Cache-Control: private, no-cache`, 304 on
  `If-None-Match`. The SHA-256 is not in the body.
- Slice identity and historical fetch (`digitva-6pwq.2`). `version` names the
  composed (all-extensions) definition, so one version has up to 32 project
  slices. Every body therefore carries a top-level `extensions`: the sorted
  conditional extensions it contains. A slice is identified by
  (`version`, `extensions`) and verified by its SHA-256. The same route takes
  `?version=<v>&extensions=a,b` (both or neither; empty `extensions` = none)
  and serves that exact slice from the full definition recorded for `v` in
  `mas_instrument_versions`, with the same body shape, headers, gzip and 304.
  404 `version_unknown` (never recorded here), 422 `invalid_extensions` (names
  outside that version's tags), 400 when only one param is given. The
  authorization is the project access check alone: the project need not enable
  those extensions today, since its settings may have changed since the draft
  was filled. The current version with extensions equal to the project's
  returns the same bytes as the default call. The draft envelope stores
  `instrumentVersion`, `definitionSha256` and `definitionExtensions`
  (`web_intake_service._ENVELOPE_META_KEYS`; validated: 64 lowercase hex, at
  most 16 names of `[a-z][a-z0-9_]{0,31}`; 422 otherwise) and the server
  echoes them in the draft envelope. After cache loss the app fetches by
  version and extensions, verifies the SHA-256 and never substitutes the
  current or bundled form; if the fetch fails the interview is preserved and
  the app fails visibly.

Built in the app (`digitva-6pwq.1`, closed): download, SHA-256 check,
per-version cache, rendering the served definition, drafts pinned to their
version, the `engineVersion` constant and refusal of a higher one.

Not decided:

- Switching the server's re-check default from the reduced server instrument
  to the stored composed definition.

Narration languages are not narrowed in the served definition: `narr_language`
carries the composer's full choice list, and the client keeps narrowing it to
the project's form-options `narration_languages`, as the web form does today.

### Accepted risk: no retention ceiling

Decision C3 permits an interview to remain on a device indefinitely until it
syncs, so that a CHO on a multi-day circuit with no connectivity is never
blocked from working. The accepted consequence is that a handset lost after a
long offline spell holds every interview taken in that spell. The compensating
controls are per-interviewer encryption, the PIN gate, and the server-side
record of outstanding work above. This trade should be revisited if devices are
lost in practice.

### Path C: standalone Collect Plus (owner decision 2026-10-27, `digitva-5bzf`)

Status: core standalone collection, coding, export and backup are
implemented; remaining translations, definition pinning and hardware acceptance
are tracked in `digitva-5bzf`. Every
rule below carries the owner decision of 2026-10-27 (`digitva-5bzf`), except
the later 2026-10-28 local-only boundary, which supersedes adoption/upload.

Path C is Collect Plus (see "Collect Plus (experimental)") used **without a
server**: an unenrolled phone that collects interviews and codes them on the
device. Its records remain local even if the phone is later enrolled. It is a third
arrangement, so this section is the amendment this policy demands for one.
The collection storage and synchronization rules of Path A and Path B remain
unchanged for enrolled, non-standalone use; phone coding follows the unified
access rule below.

- **Who and where (owner decision 2026-10-27, `digitva-5bzf`).** Owner-controlled
  pilot phones only. A standalone phone is never handed to an interviewer;
  the person holding it is the owner's named pilot user. The plain build
  never offers Path C (it is Collect Plus only, and Android only like the
  device identity below).
- **Entry flow (owner decision 2026-10-27, `digitva-5bzf`).** The first-run
  screen offers "Use without a server" beside enrolment (the screen reads
  "Use on this phone only"). It creates, on the
  phone alone: an **offline profile** (name, age, sex, country, HIV and
  malaria mortality level required for a standalone account, see "Interview
  start gate" below; the other profile fields as the app defines them), a **local account** with its own
  PIN and its own encrypted store under the Path B rules (SQLCipher, Keystore
  keys, auto-lock, timed lockout after wrong PINs with no password reset), and a
  **project-less form path**: the interview runs from the instrument bundled in
  the app, with the DigitVA extension set the user picks in setup (default
  the medical and death document photographs, `medical_records` and
  `death_summary`, as an enrolled project asks them: owner 2026-10-30; the
  equity layer available once it ships). A draft keeps the set it started
  with. The local account is not
  a server account: it holds no grants, never calls the server, and is
  skipped by token refresh, notification polling and sync.
  Informant details are saved only after the standalone consent below.
- **Definition pin (owner decision 2026-11-06, `digitva-5bzf.12`).** A
  standalone draft is pinned to the full questionnaire bundled in the app, as
  an enrolled draft is pinned to its served form: the instrument version, the
  SHA-256 of the bundled instrument's JSON compiled for the draft's
  extensions, and those extensions (`definitionSha256`, `definitionExtensions`
  on the envelope). The pin is computed once per app start and stored on the
  draft's first save; it is never sent to a server. Only the instrument
  version decides (owner decision 2026-11-06): when a draft's recorded version
  differs from the bundled questionnaire's (an app update changed it), the
  draft opens **read-only**: its answers are listed, there is no editing, no
  Complete and no save, and a message says the app's questionnaire changed and
  that the owner should back up or export the data from Settings, or finish
  the interview on the earlier version of the app. The hash and extensions
  stay recorded but are not compared, so a label-only change keeps drafts
  editable. A draft saved before pins existed is judged by its version string
  the same way. Answers are never rewritten or deleted by the mismatch.
- **Interview start gate (owner decision 2026-10-30, `digitva-0vz7`).** No
  blocker may appear once a standalone interview has started, so the
  interviewer's name, age, sex, the country, and the HIV and malaria
  mortality levels must all be in the offline profile before one starts.
  - *Start gate.* "New interview" on the standalone home is disabled until
    the profile holds all six, names what is missing and offers "Complete
    profile". Standalone account setup refuses a profile without them, and
    the interview screen refuses to create a new standalone draft without
    them. The values must be ones the form accepts: a name with letters A-Z
    and spaces left after accents and other characters are removed (as for
    an account name), and an age of 18 to 89, or 99 for "not stated".
  - *Prefill and lock.* A new standalone interview starts with the
    interviewer's name (`Id10010`), age (`Id10010a`), sex (`Id10010b`) and
    the HIV (`Id10002`) and malaria (`Id10003`) levels filled from the
    profile (profile "none" is the form's "very low"; "other" sex is
    "intersex/ambiguous") and locked, through the same prefill and locked
    questions an enrolled case uses. The interviewer details recalled from
    the last interview never override them.
  - *SmartVA fallback.* A standalone interview whose frozen SmartVA settings
    are empty takes HIV and malaria from its own `Id10002`/`Id10003` answers
    (high is high; low or very low is not high) and the country from the
    profile, frozen at completion and marked as coming from the interview.
    With either answer or the country missing it stays empty and SmartVA
    asks for settings, as before.
  - *Drafts already started* (a saved row) are never blocked: they open,
    continue and complete as before, without new locks.
  - *Enrolled accounts* are unchanged: their offline profile still needs only
    name and country, and their prefill comes from the server.
- **Device identity (owner decision 2026-10-27, `digitva-5bzf`).** On first run
  the phone mints a device UUID, kept in the Keystore-backed secure store,
  never regenerated, and stamped on every standalone interview and coding
  result. It is provenance, not authentication: when the phone is later
  enrolled the server records it as the optional `client_device_uuid` of the
  device row (one device row per UUID; an idempotent re-enrol never makes a
  second), and the bearer token stays the only credential.
- **Retention (owner decision 2026-10-27, `digitva-5bzf`).** No hard ceiling,
  consistent with decision C3: unsent work is never purged automatically.
  Because a standalone phone has no server record of what it holds and no
  remote revoke or wipe, the app shows a visible **age warning** on any
  standalone interview or coding result that has not been pushed or backed up
  for longer than a stated number of days, and **backup reminders** (days since
  the last backup, count of records not in any backup). The thresholds are
  set in the implementation slice (open point 1 below).
- **Accepted risks (owner decision 2026-10-27, `digitva-5bzf`).** The
  "Outstanding work is visible server-side" control of Path B does not exist
  before enrolment: the server cannot tell what a lost standalone phone
  holds. Accepted, with these mitigations: per-store encryption, the PIN, the
  five-failure wipe, screen-capture blocking, and the backup reminders. There is no
  remote wipe, and a wiped or uninstalled phone destroys the only copy
  (OS backup is off), which is why the backup rules below are part of this
  policy. A phone that has never synced is not judged by the phone-clock
  check, so a standalone phone shows a standing "check Date & time" notice
  and its interview times are the phone's own until the first sync measures
  an offset.
- **Masking.** Coding on a standalone phone is not masked (accepted
  2026-10-26): the same person collects and codes. After enrolment the case
  reaches the server as an imported, coded result with its provenance, not as
  a masked coding (see [Offline API Contract](offline-api-contract.md)
  section 17).
- **Coding steps.** A standalone phone has no second reviewer, so coding is one
  direct save ("Save cause of death"), not the two-step propose and confirm
  flow. A coded case opens read-only in view mode showing the saved cause of
  death; "Revise" reopens coding pre-filled from the saved result. The case's
  workflow events are served locally.
- **Earlier adoption design (superseded 2026-10-28).** The historical server
  import contract remains for older APK compatibility, but the current app
  exposes no standalone adoption or upload action. Enrolling keeps standalone
  records separate and inaccessible until all server accounts are logged out.
  The following describes only the older import contract: enrolling
  the phone (enrolment QR or sign-in QR,
  [Sign-in by Mobile Number](mobile-sign-in.md) section 8) binds the device
  UUID to the server device row and moves the standalone records under the
  redeemed account only through an explicit, PIN-confirmed adoption step that
  shows how many interviews and coding results will be sent; adoption is never
  silent, because whoever redeems first would otherwise inherit the data.
  The offline profile carries an **optional org code**, a single code at one
  organisation level of the project tree: **any level** (district, block,
  facility unit, ...; owner decision 2026-10-27). On push the server routes the
  case to the unit that code names, at whatever level it sits (a unit code is
  unique in its project, so the code alone fixes the level). The code is a claim, validated
  against the project tree like any payload; free text such as the facility
  name never routes. A record whose code is absent, unknown or does not
  match goes to the project's **unrouted queue** for a data manager to
  place or pin, never guessed (see [Organization Model](organization-model.md),
  routing and the unrouted queue). What is pushed and how it is accepted:
  [Offline API Contract](offline-api-contract.md) section 17. Once the
  server acknowledges a record, the Path B push-and-purge rule applies to
  that record (open point 3).
- **Consent.** A standalone interview uses a notice bundled in the app,
  generated from the server seed, with the text snapshot sent on push:
  [Respondent Consent Notice](respondent-consent-notice-draft.md) "Standalone
  notice". A missing or unusable bundled notice behaves like no notice:
  covered fields stay locked empty, never "consent off".
- **SmartVA offline (owner update 2026-10-28, `digitva-hs7e.13`).** Bundle
  the existing Rust engine and embedded models in Plus. Local profile mortality
  settings now supply explicit local SmartVA inputs. This supersedes the
  2026-10-27 exclusion; see [SmartVA Generation Policy](smartva-generation-policy.md).
  An interview with no frozen settings falls back to its own answers
  (owner decision 2026-10-30, `digitva-0vz7`; "Interview start gate" above).
- **Plus-only.** Everything here requires the Plus variant on Android
  (arm64); the plain build is unchanged.

#### Export and backup (owner decision 2026-10-27, `digitva-5bzf`)

Both acts are allowed on a standalone account, from Settings > "Export and
backup" (owner 2026-10-30, `digitva-axim`; the standalone home shows only the
backup reminder, which opens Settings). Its record list has three tabs (In progress, Pending coding, Coded;
owner 2026-10-30, `digitva-31ci`) and titles each record with the deceased's name, age and sex, behind the PIN on
the encrypted store. Enrolled phones: encrypted
backup of unsent work, no CSV export (owner decision 2026-10-27,
`digitva-5bzf.14`), so "the device is not an archive" stays true for Path B.
The enrolled backup holds only the signed-in account's unsent drafts, their
attachments, offline coding and consent records, never acknowledged records,
downloaded cases or queues. It is offered in Settings on Collect Plus builds,
uses the same passphrase rule and share-sheet saving, and restores only into
the same account, only adding rows (an existing id is kept). The app keeps no
record of acknowledged drafts, so a draft acknowledged since the backup can
return; the server's idempotent upload on `client_draft_id` answers
`kept`/`superseded` and the sync deletes it. Whether a project may enable CSV
export for enrolled accounts stays open (open point 4). Neither is automatic, neither goes to a cloud service by the app,
and each is recorded in the on-device log as a kind and a count, never content.

**Export of your own records.** The user exports their own records as **CSV
or JSON**, one record or a chosen set, through the share sheet.

- *Included:* the interview answers, the consent record (decision, purposes,
  notice version and hash, mode, time), the offline coding result with its
  provenance (device UUID, pack and engine versions, process token), and the
  profile snapshot used at the time.
- *Excluded:* audio and document images (they are in the backup only), the
  PIN, the store secret and any key, the backup passphrase, and any other
  account's data. Aadhaar and VID are already reduced at capture and never
  re-expanded.
- *Identifiers:* the user may choose "omit identifiers", which strips the
  personal-field registry fields (`app/services/pii_field_registry.py`) and
  the consent notice's covered fields. Whether that option is on by default is
  open point 5 (the app currently starts with it on).
- *Handling:* an export is plaintext by nature, like a printout. The app
  confirms with a message naming the personal data it contains, writes the file
  only to its private cache, deletes it when the share ends, and never
  writes to shared storage on its own.

**Encrypted backup.** One file holding the whole store (interviews,
attachments, coding results, consent records, profile).

- *Passphrase:* a **user-chosen** passphrase of at least 12 characters, not
  the PIN, set at each backup. **There is no recovery**: the app, the owner
  and the server cannot open a backup whose passphrase is lost.
- *Format:* the store re-keyed under that passphrase with SQLCipher's own key
  derivation at a high iteration count (so no new format or KDF dependency).
  A copied live database file is useless on another phone, because its key is
  Keystore-bound; the backup is not. The exact export call is confirmed by
  an early spike (plan section 10) before the slice is built.
- *Saved* through the **share sheet** only. The app does not pick a folder
  and never uploads.
- *Restore* works on the same or a new Collect Plus phone, into an unlocked
  store, in one transaction: it needs the passphrase, imports rows whose ids do
  not already exist (existing ids are skipped, never overwritten) and marks
  each restored row with the backup's device UUID so the server can detect the
  same interview arriving from two phones. A restore never deletes anything.
  The app offers "back up only what is not yet sent" and says that restoring
  already-acknowledged cases is pointless.
- *Warning shown before every export and backup:* "This file contains
  names, phone numbers, addresses and the stories of real people. Anyone who
  has the file and (for a backup) the passphrase can read it. Save it only
  where you control access. Do not send it by WhatsApp, e-mail or any chat
  app. If you lose the passphrase, nothing can recover the backup. The PIN
  lock on this phone does not protect a file you have already saved."

#### Path C open points

1. Number of days for the standalone age warning and the backup reminder.
2. ~~Which organisation level the profile's optional org code names.~~ Decided 2026-10-27: any level.
3. Whether a standalone user may keep acknowledged records instead of the
   Path B purge.
4. Whether a project may enable export and backup for enrolled accounts.
5. Whether "omit identifiers" is on by default for an export.

### Pre-release builds

Until decision C4 is settled the app is built unsigned, for development only.
A debug-signed build is signed with a well-known shared key, so any party can
produce an update that replaces it. **Debug builds must not be used to collect
real interviews**, and must be pointed at a non-production DigitVA.

## Collect Home and Interviews by role (`digitva-aivk`)

Owner-approved simplification for CHO and ANM field users. Home shows one
primary action per role and nothing else competing with it:

- **Death reporter (ANM)**: "Register a death" and their reported deaths.
- **Interviewer (CHO)**: "Start interview" or "Resume draft", plus "Register a
  death" when the account also registers.
- **Coder links** ("Local cases" on Collect Plus with offline coding, "Online cases",
  "My coded cases") live only in the Code tab,
  never on Home or in the Interviews header.
- **Zero-count rows are hidden** (Unsent 0, Need a visit 0, Drafts 0).

Interviews offers "To do" and "Drafts" as filters; "Sent" and "Revisions" sit
behind "More". A case another interviewer started shows one plain line,
"<Name> started this on <d MMM>. Check with them before you start." Tapping a
case card opens its detail, Sent cases included.

## Phone clock

Owner decision 2026-10-23 (digitva-ltqg). A wrong phone date breaks
date checks ("not in the future", the 1 July rule, age from dates), the
interview start and end times and session expiry, so the phone checks its
clock against the server.

- **Measuring.** On each sync the phone compares its clock with the `Date`
  header of a server response (every response carries one) and keeps the
  difference, phone minus server. Offline it uses the last measured
  difference; a phone that has never synced is not judged.
- **5 minutes to 4 hours off:** a persistent warning with a button to the
  phone's Date & time settings ("set to automatic").
- **More than 4 hours off: no data entry.** No new registration or
  interview and no editing of drafts or revisions until the clock is fixed and
  a re-check passes. Viewing, Send now / Refresh (which re-measures),
  Settings and Export errors still work. If this is detected while a form is
  open, what was typed is saved first; nothing is lost.
- **On the server.** Uploads may carry `draft.clockOffsetSeconds` (integer,
  phone minus server; clamped to ±366 days, a non-integer is refused). The
  server stores it in the draft meta and marks the upload `clockSuspect` when
  the offset exceeds 4 hours or `startedAt` / `completedAt` is more than
  10 minutes ahead of the server. Such uploads are kept, never refused;
  coders and supervisors see `device_clock_offset_seconds` and
  `device_clock_suspect` with the submission.

## Coding is masked; collection is not

- The coding screen renders only fields carrying a mapped
  `subcategory_code`. Identifier questions are not mapped, so they are not
  rendered — the exclusion is structural, not a per-role filter.
- `mas_field_display_config.is_pii` redacts payload keys from the
  data-manager CSV export. The set is declared in
  `app/services/pii_field_registry.py` so it survives a mapping reseed and a
  fresh install; see
  [Field Mapping System](../current-state/field-mapping-system.md).
- Any new DigitVA extension field that carries a name, an identifier, free-text
  location or contact details **must be added to that registry in the same
  change that introduces it**. The registry is an allowlist of known-personal
  fields, so an unlisted new field defaults to exportable.

## Collect Plus (experimental)

Owner clarification 2026-10-28 (`digitva-hs7e.2`, `digitva-hs7e.5`): keep
the native engine and its WHO data together in the installed package. First
setup, repair and normal startup must use those packaged files without remote
code or WHO-data downloads. Updating the app supplies a new packaged version;
the old separate "Update WHO files" action is disabled. Engine startup remains
on demand, in its isolated process, with one pre-start (owner decision
2026-10-30, after a phone check showed a 15-20 s wait on opening coding): when
the standalone home shows at least one interview pending coding, and device
ICD-11/DORIS coding is on, the app starts the engine in the background once the
screen has settled, and starts it again on the next visit if Android has ended
the engine process. A warm engine holds about 600-900 MB in its own process
while the coder is not coding; a phone with nothing pending never starts it.
Later on 2026-10-28 the owner explicitly
authorized public signed Collect and Collect Plus APKs (`digitva-hs7e.17`),
overriding the earlier Plus publication hold. Written WHO redistribution
confirmation remains pending; this owner decision is not WHO permission.

The three operating boundaries apply to navigation, reference data, coding,
lists, caches, recoding and receipts. Standalone is local-only and never syncs
to a server. Enrolled accounts can work online or offline and sync only to
their enrolled target. Demo accounts can also work online or offline and sync
only to their demo target. Connectivity changes never change mode or target.
Standalone must not enter enrolled reference-refresh or server-sync paths.
Explicit enrolment creates server-backed work separately and does not adopt
or send standalone records.
Server-backed caches must be isolated by mode, target server and account.

The initial setup presents three explicit choices with short instructions:
"Enroll This Device with Server", "Standalone Mode" and "Demo Server".
Standalone setup and use are available only after server accounts are explicitly
logged out; an expired sign-in does not silently enable standalone mode.
Existing standalone records remain on the phone, but must not be usable alongside
a signed-in enrolled or demo account. Enforcing this boundary must not erase
unsent work or automatically sign out another shared-phone user.
Every standalone screen, including forms, visibly states at the top
"Standalone Mode - Server Disabled". Every demo screen states "Demo Mode".
The mode notice must remain visible when the normal navigation header is hidden.

Owner-approved coding reliability additions (`digitva-hs7e.4`, 2026-10-28):

ICD-11 / DORIS coding is on by default in Collect and Collect Plus alike, with
no first-run question (owner decision, 2026-11-21; it replaces the Plus prompt
of `digitva-hs7e.7`, off by default, and the 2026-11-06 plain-Collect default).
A missing, corrupt or unreadable preference reads as on and follows the
account's server permissions; the Settings switch stays and an explicit stored
off (an earlier "Not now" included) is honoured. The choice is device-wide and
editable in Settings. It applies to online server-backed ICD-11/DORIS and
eligible bundled local tools in Enrolled, Demo and Standalone modes. It grants
no account/project permission, changes no server target, downloads nothing and
does not start the engine. Disabling preserves all work. ICD-10 coding,
collection, queues and read-only history remain available under their existing
permissions; web coding is unchanged.

Settings exposes bundled open-source licence notices (`digitva-hs7e.8`):
DigitVA and SmartVA retain their MIT notices; WHO ICD-11 retains its separate
WHO licence and official link. A notice does not confer redistribution rights.

Profile and project access (`digitva-hs7e.11`) shows the selected account's
profile, exact server/mode, project roles/scopes, coding settings and available
languages. Online data is server-authoritative. Offline display uses only a
sanitized account-encrypted projection matching the exact slot, origin,
account and latest validated access digest, labelled with its refresh time.
Authentication/permission/schema failures never fall back. This display grants
no permission. Standalone shows only its local profile and server-disabled
status, with no server call. Hindi is bundled for standalone at the owner's
request (`digitva-hs7e.10`); its existing in-review status is retained and
missing strings fall back visibly to English. No server publication is implied.

- An offline-coding receipt identifies the complete submitted coding snapshot
  with `coding_sha256`, not only its interview answers. Client and server use
  one deterministic representation, verified by shared digest vectors. Local
  deletion requires both the matching interview receipt and matching coding
  digest. Missing, malformed or different coding receipts retain local work.
- An exact resend is idempotent. Different coding (a recode) replaces a
  pending, applied or refused hold after current policy/answer checks (owner
  2026-11-12, `digitva-9cll.14`); the older snapshot stays in the hold's
  history and the audit log, and an applied final is superseded through the
  online recode path, never deleted.
- Every code the coder saved is sent as their final, whatever DORIS said
  (rejected, or no verdict when the engine was unavailable); a coding with no
  saved code is not sent and the interview goes without it. A coding made on
  older answers is sent marked stale (its own coded answers hash) with the new
  answers: the server keeps it unapplied and the phone asks for a recode.
- Coding refusals are durably recorded in the encrypted account store before
  acknowledged local work is removed, and remain visible after restart. A
  pending coding receipt is not displayed as an applied coding result.
- The native My coded cases cache holds bounded, reconstructible display
  metadata only, isolated by mode, server, account and project. It carries a
  fetched timestamp and an explicit saved/read-only label while offline.
  Cached records never authorize viewing an editable workspace, claiming,
  releasing or recoding. Authentication/permission failures do not fall back
  to cached history; access changes and successful coding mutations invalidate
  affected cached data. No answers, narrative, contacts or attachments are cached.
- Offline reference data includes versioned, generated ICD-11 to VA bucket
  mappings and active VA definitions from the canonical catalog. It follows
  the server's primary-stem and ancestor precedence and existing attribution;
  it is separate from ICD code selectability/allowability.
- Enrolled/Demo local coding requires explicit server support metadata for
  self-coding, an actual coder grant, `unmasked_doris` mode and ICD-11.
  Missing support metadata fails closed; an ICD-10 project is not silently
  converted to ICD-11. Standalone retains its explicitly local ICD-11 workflow.

"DigitVA Collect Plus" (`APP_VARIANT=plus`, Android package
`com.causeofdeathindia.digitvacollect.plus`, versionName `<version>-plus`) is a
build variant of the collect app that also enables the native Coding, Review and
case-workspace screens and carries the offline WHO ICD-11 / DORIS engine from the
owner's private spike (`private/icd11-offline-spike`, never committed). It exists
to profile coding on a phone (bead digitva-hs7e).

- **Experimental offline engine.** The owner authorized public signed Collect
  Plus and Collect APKs on 2026-10-28 (`digitva-hs7e.17`), superseding the earlier
  no-public-Plus decision. Each variant has a separate package, download and
  release record; ordinary Collect links never select Plus accidentally.
  Download pages show version and actual file size. Keep the WHO notices and
  pending written-confirmation caveat from `icd11-local-api-runtime.md`.
  The owner permitted local release builds in this session.
- It installs beside the plain app and shares nothing with it: another package,
  another encrypted store, another URL scheme (`digitvacollectplus`).
- The plain build has no engine, engine assets or native engine module. Its
  authorized online coding routes use the shared server-backed app workspace.
- Connected (enrolled) coding screens still call the server for DORIS; the
  offline engine is exercised by the hidden Settings > "Offline engine check"
  screen and, on a standalone phone (Path C), by on-device coding with the
  same ICD-11 allowability rules as the server
  ([DORIS COD Workflow Policy](doris-cod-workflow.md) "Collect Plus offline
  parity"). Amended 2026-10-27 (`digitva-5bzf`): this replaces "Phase A coding
  screens still call the server for DORIS". The masking rules above apply
  unchanged to the connected coding screens.

## Phone numbers

Informant phones (`informant_phone`, optional `informant_phone_2`) are exactly
10 digits with no country code and no restriction on the first digit, shown
3-3-4 ("987 654 3210") and stored and sent as the plain 10 digits; a leading
`+91`, `91` or `0` is dropped from a pasted number when 10 digits remain. The
server is authoritative (the same validation error as the other
registration fields, no new error code) and validates a phone on an edit only when the edit changes it, so an older
non-conforming stored value never blocks an unrelated correction.

Age information (owner, 2026-10-20). A registration carries a date of birth
(exact date, month and year, or year only) or, when "Date of birth unknown" is
chosen, an estimated `age_years`. Both clients mark the field required (Date of
birth *, or Estimated age * under unknown) and block the save with an inline
message; the server is authoritative with the same validation error as the other
registration fields, on create and on edit. An edit is checked only when it
changes `date_of_birth`, `date_of_birth_partial` or `age_years`, so an older row
holding none of them (or an ODK-sourced or direct-start case) stays editable while
they are untouched; clearing them on a row that had one is refused.

## Hidden answers are dropped at submit, as ODK Collect does (`digitva-asur`)

Answers to questions that are not shown are cleaned up when an interview is
submitted. That covers Finish, Finish with an incomplete outcome, an
interviewer revision and a supervisor correction. This matches ODK Collect:
the XForms spec says non-relevant nodes "are removed from the primary
instance on submission". Collect's draft saves write the instance with
non-relevant values kept (`JavaRosaFormController.getFilledInFormXml`,
`XFormSerializingVisitor(false)`). Finalize writes `submission.xml` without
them (`getSubmissionXml`, relevance respected) and replaces the instance file
with it (`SaveFormToDisk.exportData`, getodk/collect master). We clean up
once, at that moment, on the form the interview is pinned to (the engine's
`validateSubmission`). We never clean up again on load, resend or reopen.
A revision frozen at Finish stays as frozen if it is resumed after an
interrupted queue (`queueRevision` freezes the cleaned answers before hashing
them). A consent refusal is deliberately not cleaned this way
(`mobile/digitva-collect/src/nativeRoutes/form.tsx`, the refusal finish): its
answers are already reduced to the refusal answers (`refusalData`), and the
server refuses a refusal whose answers hash changes.
Drafts may keep hidden answers until submit, but that is not a requirement
either way. A blocked Finish already drops them from the draft
(`digitva-njuz`), a minor departure from ODK. The server's submit strip
(`app/services/web_intake/submission.py` `build_final_payload`) stays
authoritative for what is stored. Skip logic already ignores hidden answers
(`digitva-ctj9`, docs/policy/xform-expression-evaluator.md).

## Data minimization

- The collector requests only what the questionnaire and routing need. Host
  identifiers (draft UUIDs, grant ids) stay outside the WHO answer payload.
- Structured geography (`survey_state`, `survey_district`,
  `org_<level>_code`) is operational and not treated as personal data.
  Free-text location (`Id10055`, `Id10057`) is.
- Personal data is never written to application logs, including on the device.
  Logged identifiers are the submission id, the draft id and the unit code.

## Open decisions

| # | Question | Status |
|---|---|---|
| C1 | Device credential lifetime and refresh-rotation interval | ~~Open.~~ Sharpened by C2: the credential is per (device, interviewer), so a lifetime long enough for a multi-day offline circuit sits on a handset other people also use. **Deferred 2026-09-19:** with the native app, not open; decided when that work starts. Proposed and built behind config: 30 days sliding, 90-day absolute cap |
| C2 | One device per interviewer, or shared? | **Decided 2026-09-18:** shared, with one encrypted store per interviewer |
| C3 | Retention ceiling for an unsent interview | **Decided 2026-09-18:** no ceiling; purge only after a confirmed push. Accepted risk recorded above |
| C4 | Distribution and signing-key custody | ~~Deferred 2026-09-18: unsigned development builds for now; must be settled before the app collects real interviews~~ **Deferred 2026-09-19:** with the native app, not open; decided when that work starts |
| C5 | Standalone Collect Plus (Path C) | **Updated 2026-10-28** (`digitva-5bzf`, `digitva-hs7e.13`): owner-controlled pilot phones only; no retention ceiling with age warning and backup reminders; bundled SmartVA uses the device/profile coding eligibility and explicit options. Open points listed under Path C |

## References

- [Web Intake Policy](web-intake.md)
- [Interview Revisions Policy](interview-revisions.md)
- [Organization Model Policy](organization-model.md)
- [Offline API Contract](offline-api-contract.md) (standalone push, section 17)
- [Respondent Consent Notice](respondent-consent-notice-draft.md) (standalone notice)
- [DORIS COD Workflow Policy](doris-cod-workflow.md) (offline parity)
- [Access Control Model](access-control-model.md)
- [Attachment Storage Policy](attachment-storage.md)
- `docs/planning/who-va-2022-web-intake-plan.md`


### Unified phone coding access (owner 2026-10-28, `digitva-6rxf`)

The cases surface uses **Local cases** and **Online cases** chips; online
cases are available while connected, and local work stays available offline.
Connection loss does not discard an open case. The app presents onboarded,
standalone and demo contexts over the existing
Active/Demo slots and local accounts. Changing context never merges or deletes
records; standalone records remain local and are never adopted for sync. Standalone
setup and later profile editing use the same complete profile fields and
validation. Demo credentials remain separate from local profile information.

Online coding uses the existing shared native queue/workspace and server
authorization in both APK variants. A signed-in enrolled user must have coding
access; the server continues to enforce project/site/unit scope and the rule
against coding one's own collected cases outside self-coding projects.

Local ICD-11/MMS/DORIS tools require Collect Plus and either a standalone
self-coding account or **self-coding enabled and an active coder permission in
the same project**. Direct-interview availability is unrelated. Demo accounts
follow their demo project's access, not Active grants. Missing cached capability
is treated as unavailable until refreshed. Losing eligibility hides new coding
entry points and blocks direct routes without deleting drafts or results.
The engine remains initialized only on entering eligible offline coding.

Runtime gating can avoid engine RAM/startup cost; it cannot remove assets already
bundled in a Plus APK. The lighter Collect package continues to exclude those
assets. Optional delivery or a package migration is outside this change and
WHO offline distribution remains experimental pending written licence approval.
Standalone CSV/JSON exports and demo own-response downloads remain available;
enrolled phones keep encrypted backup/restore without CSV export.


## Account device limit and decommissioning (`digitva-65m5`)

Owner 2026-10-28: one account may be signed in on at most **three distinct
active devices**. Active means at least one unrevoked device session whose
refresh expiry has not passed and that no later password or factor reset
ended (its session version is current), on an unrevoked device. Web sessions do not
consume app-device slots. Re-login on an existing phone replaces its old
sessions without using another slot; refresh does not create a slot. The
issuer locks the account while checking and adding a device session. A fourth
phone receives an explicit `409 device_limit`; no device is silently evicted.
This applies to password, sign-in QR and demo entry. A refused QR remains
retryable and no unused device is created by the refusal.

Users can list and decommission their own devices from Profile or an already
signed-in app. A user blocked on phone four can use a normal web login to
free a slot. Do not add a pre-authenticated device-management credential flow.
Admins can manage any account. A data manager may act only when their existing
writer scope covers all the target account's active native-device-role grants;
partial shared-project access does not confer global device authority. Project
PI alone is not sufficient for these management actions.

Decommissioning ends that user's sessions on the selected device. It does not
revoke the shared physical device, another person's sessions, server cases or
interviews. The app receives a keep-data session-ended reason: encrypted local
work remains available for safe sign-in/recovery and is never silently wiped.
Every management action is audited without credentials or clinical payloads.
