---
title: Sign-in by Mobile Number
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-11
---

# Sign-in by Mobile Number

Field staff such as ANM and ASHA often have no email address of their own.
Owner decision 2026-10-03 (digitva-l7c2): such a person signs in with their
mobile number, so long as that number is present and unique. This page is
the baseline for the mobile-number details; onboarding and passwords for
every account are in
[account-onboarding-and-passwords.md](account-onboarding-and-passwords.md),
and [authentication-factors.md](authentication-factors.md) still governs
everything not said here.

## 1. Identity

- An account has an email, a mobile number, or both. One of the two is
  required; an account with neither cannot be created.
- **Mobile number form.** A 10-digit Indian mobile number. On input, keep
  digits only and drop a leading `0` (11 digits) or `91` (12 digits); what is
  left must be exactly 10 digits. The stored and compared value is that
  canonical number (the rule the DM lookup already uses, digitva-i0zb).
- **Creation forms.** Admin Users and Add worker accept exactly ten digits
  for a supplied mobile, checked in the browser and again on submission. A
  new account without email requires the same number entered twice. The
  sign-in and import canonicalization rules above remain available.
- **Unique.** No two accounts may hold the same canonical number. Creating
  an account, importing users or editing a phone number refuses a number
  another account holds, with a plain message.
- **Existing data.** Accounts that already share a number, or hold a number
  that is not 10 digits, keep signing in by email and cannot sign in by
  mobile until a data manager or admin corrects the number. Dev and
  production (identical) have two shared numbers (each looks like one
  person with two accounts) and four 9-digit numbers; these are listed for
  correction, never changed automatically.

## 2. Sign-in

- The first login step takes "Email or mobile number". A value containing
  `@` is an email; anything else is read as a mobile number.
- A mobile number is at most 16 characters as typed (`+91 98765 43210` is
  15; owner 2026-11-19). The app's mobile field shows +91 and holds the
  10 digits after it: an 11th digit or a malformed paste is refused (the
  field keeps its value), while a paste with `+91` still fits. International
  numbers may widen this later. The web
  sign-in, "I have a code" and forgot-password forms and the app's sign-in
  APIs (`/sessions`, `/password-enroll`, `/sign-in-code/redeem`,
  `/forgot-password`) refuse a longer value without `@` with "A mobile
  number has at most 16 characters." (400 `invalid_request` on the API).
  Only the length is checked, so the refusal says nothing about whether an
  account exists; public-demo usernames are exempt.
- Everything else in authentication-factors.md section 1 applies unchanged:
  the same second page for every value (known or not), passkey or password,
  no additional factor, rate limits per IP and per account, and CAPTCHA. The
  native app's device sign-in (field-data-collection.md) takes the same email
  or mobile number with the same rules and the same indistinguishable answer
  (digitva-kmoy).
  A mobile number that matches no account, or matches a number shared by
  two accounts, gets the same page and the wrong-credentials result, never a
  message saying which.
- A mobile number becomes usable for sign-in when its holder first redeems
  a code (section 3), or when the account's email is verified (onboarding
  policy section 5.1).
- **Project collection switched off (digitva-7amd.24).** Device sign-in
  (password enrolment and `POST /auth/sessions`) that finds no device access
  but finds an active `interviewer` grant on an active project whose web
  intake mode is `off` is refused with the same 403 and a distinct code,
  `project_intake_off`, and the message "Data collection is switched off for
  your project. Ask your project administrator." A user with no such grant
  keeps `no_interviewer_grant`. Only the `code` and message differ; status
  and response shape are unchanged. Phones on Collect 0.3.19 and older do
  not know the code and show their generic "Something went wrong. Try
  again."; nothing is lost or wiped.

### Interview supervisors on the phone (owner 2026-11-23, `digitva-hftq`; built)

- **Who.** A user holding an active `interview_supervisor` unit grant may
  enrol a phone and sign in on it, like an interviewer. `has_device_access`
  admits that grant, and the device credential carries the
  `interview_supervisor` role (`NATIVE_DEVICE_ROLES`). As for an interviewer,
  a grant on a project whose web intake is `off` does not count: there is
  nothing to supervise there.
- **How.** Password enrolment and password sign-in only. The sign-in QR
  (section 8) stays limited to interviewer, death reporter and coder
  accounts, and a supervisor grant still makes an account ineligible for it.
- **What the phone may do with it.** Online only, and the same rules as the
  browser:
  - the supervision list and case screen, with their actions;
  - editing the death report, with the same fields as the browser (owner
    2026-11-24, "match the browser"): the deceased, place and notes fields,
    and also the informant's name and phones, ABHA number and address, the
    GPS fix and the registration numbers. The server's own validation and
    authorization apply unchanged (`PATCH /intake/deaths/<id>`: the phone
    rule that a stored phone is checked only when it changes, the
    registration-number write permission, the closed-case refusal). Where the
    project requires respondent consent, an informant field the edit fills
    needs a granted decision recorded in the same edit, as in the browser;
    the decision is sent with the change.
  - correcting interviews where the supervisor's cadre has "Can edit
    interviews" ticked ([Interview Revisions](interview-revisions.md),
    "Supervisor correction").
  A supervisor's interview correction is sent at once and never queued on
  the phone. The answers stay in memory only while the screen is open.
- **Personal data on the phone.** The death report edit reads the case from
  the server when it opens and holds its values, the informant details, ABHA,
  GPS and registration numbers included, in memory only while the screen is
  open. Nothing of the case is written to the phone's database or files, and
  no value is logged, put in an error report or a URL. Leaving the screen,
  locking the app, signing out or a revoked device drops them; there is no
  stored copy to clear. Only non-personal project settings (registration
  number types, the consent setting) are read live, or from the account's
  encrypted SQLCipher cache where the phone already keeps them.
- **Only the explicit supervisor grant counts on the phone.** The powers an
  In-charge, project PI or data manager holds as supervisors stay
  browser-only. A device credential never carries `data_manager`, `site_pi`
  or `project_pi`. `data_manager` on the phone: "not now" (owner
  2026-11-24); data managers supervise in the browser only.
- **Mobile sign-in codes.** `interview_supervisor` is not a privileged role
  for codes (owner 2026-11-23): a project's data manager may still issue a
  code to a supervisor, though it now yields a phone that shows the
  supervisor's register. The data manager already manages those supervisors
  and sees the same records in the browser.
- **Older apps.** A supervisor-only account on an app version without the
  supervision screens enrols, but sees the "no collection work" home and
  has nothing to do. Nothing is stored and nothing can be lost. An older
  app's death report edit simply leaves the informant, ABHA, GPS and
  registration-number keys out of its request; the server changes only the
  keys a request names, so an absent key is never read as a clear.

### Manual native device enrolment

Owner decision 2026-10-28 (`digitva-hs7e.6`): the welcome screen ("Enrol
this device") offers both QR enrolment ("Scan your enrolment QR") and, under
"Sign in with email or mobile", a manual server address, username
(the existing email/mobile identifier) and password form. Demo enrolment
remains a distinct flow and target. The manual Active flow must not reuse
the demo enrolment endpoint or silently change the selected target server.

The native credential endpoint creates the device and session atomically,
using existing credential validation, native-role/grant authorization,
terms gates, rate limits and the three-active-device limit. Failure creates
neither a device nor a session; it never evicts another phone. Return the
existing combined enrolment/session shape. Passwords, tokens and device
secrets must not enter logs, diagnostics or persisted form state.

With no project picker, use the first active native-access project in
project-id order, preferring collection/registration projects, as the
device's administrative home. This home does not grant or narrow data
access: every request still checks its named project and scope. Server
addresses use the existing trusted-origin validation, with existing exact
debug-only local exceptions; credentials are never sent to a rejected URL.

### Choosing the device's home project (owner 2026-11-07, `digitva-kspl`)

Owner decision: "ask to select a project rather than have a silent default".

- When the person signing in (email/mobile password or sign-in QR) has more
  than one eligible project, the app asks them to pick one before it goes
  on; there is no silent default in the new app. Exactly one eligible
  project is chosen without a prompt.
- Eligible: every active project where the person may interview, register
  a death, or code/review natively (the same reach that opens the app).
- The enrolment reply keeps `project` (the lowest eligible id across interviewing and death register, else native coding/review; always one of `projects` when that is non-empty) so older
  APKs behave exactly as before, and adds `projects: [{project_id, name}]`.
- The app sets its choice with `POST /api/v1/auth/devices/current/project
  {project_id}` on the bearer session. A project outside the caller's
  eligible list is refused 403 `project_not_eligible`; a change is audited
  as `device_project_changed`. Choosing the device's current project is a
  no-op 200. A device that holds station state (a signing key, signing-key
  history, station config or custodian, an ingested bundle, or outstanding
  work a session reported) is refused 409 `device_project_locked` when the
  project would change, because its project binds offline-station trust.
  The same call may later back a Settings
  change; the app's worklist project switcher remains the in-app way to
  change the working project.

## 3. Server-generated password, released by a one-time code

Owner decision 2026-10-03: mobile-only accounts never choose their own
password. The server generates it, so every such password meets the
hygiene rules by construction. There is no SMS provider; the data manager
passes a short one-time code to the person instead.

- **Issuing a code.** When a data manager, In-charge or admin creates a
  mobile-only account (on the web page, the project user import or as
  mentoring-institute staff), or later from the person's details panel --
  for an account without a verified email (mobile-only, or an email never
  verified; an admin may issue for any account, digitva-kmoy) -- the page
  shows a **one-time code** once: 8 capitals and digits shown `XXXX-XXXX`,
  without the look-alikes 0 O 1 I L, in a monospaced font, so it is never
  mistaken for a numeric PIN (2026-11-16). It is accepted in any case, with
  or without the dash or spaces; a 6-digit code issued before then still
  redeems until it expires. The issuer gives it to
  the person in person or by phone. It expires after 6 hours (owner decision 2026-12-11; 90 minutes
  from 2026-11-16 to 2026-12-11, 72 hours before), so issue it at the session, is stored
  only as a hash, and issuing a new one voids the old. Who may issue: an admin,
  or someone who may manage **every** active grant the person holds
  (`can_grant`); nobody but an admin issues a code for an admin, a project
  PI, a data manager, an In-charge (`site_pi`), or anyone holding a grant
  the issuer could not write. An admin may issue a code for an administrator
  or data-manager account. A code lets its
  redeemer sign in as the person, so partial authority over them is not
  enough. When a code is redeemed for an account with any email on file,
  that address is sent a short notice ("your password was changed using a
  sign-in code; if this wasn't you, contact your administrator") carrying
  no password and no code.
- **From the project roster (owner 2026-11-16, `digitva-dcdb`).** The
  Project Setup People roster ("All Users") has a **Generate code** button
  in each row's contact cell, shown only when the server says the viewer
  may issue for that row. There the rule is project-scoped
  (`may_issue_code_in_project`): only for an active account (a deactivated
  one gets no code from the roster, admin or not: 2026-11-18,
  `digitva-42yo`); an admin always; otherwise the issuer must
  be the project's `project_pi` or a project-scope `data_manager` of that
  project (not a site- or unit-scope DM, not an In-charge, not through the
  training project), **and** either
  (a) the rule above holds (they may manage every active grant the person
  holds, none privileged, no verified email), or
  (b) the person is an **unplaced roster member**: holds no active grant
  anywhere, is a member of this project (`map_project_members`), every
  project they are a member of is one the issuer manages in the same sense,
  has no verified email, is not an admin and the account is active.
  Rule (b) exists for people uploaded with the roster CSV who are not
  placed yet, so rule (a) has no grant to reason about. The "every
  membership" clause stops a PI from adding another project's unplaced
  member to their own roster and then taking the account over with a code:
  being added to a roster must never hand the account to that roster's
  managers alone while another project also holds it. Refusals answer 404,
  like an unknown account.
  **Both rules also require** (security review of digitva-dcdb) that the
  person is already **on this project's roster** (a member of it, holding
  an active grant in it, or a worker in it) and is a member of no project
  the issuer does not manage. Without the first, a PI or data manager could
  grant a role to an arbitrary account from the bulk bar or Place and then
  issue its code; those writes are refused for a non-admin whose target is
  not on the roster (access-control-model.md, "Project membership"). Without
  the second, an admin's grant here to another project's member would hand
  the account to this project's managers.
  **A later import elsewhere does not lock this project out (owner
  2026-11-17, `digitva-l9dp.3`).** Another project's members upload may
  still attach the account. That **bare** membership (no active grant in
  the other project) does not count as "a member of another project" when
  it was added **after** the person already held an active grant in one of
  the issuer's projects (project, pair or unit scope). Added before such a
  grant, or at the same moment, it still counts: that order is the
  grant-then-take-over attack above. The grant is dated by the later of its
  creation and its last update, so revoking and reactivating it re-dates
  it: a membership added while it was revoked counts. A grant in the other project always
  counts, as before (rule (a) refuses it). The same holds for the
  data-management code endpoint and for the roster panel's account edits.
  **Mentoring-institute staff never (owner 2026-11-17, `digitva-l9dp.2`).**
  An active member or administrator of an active mentoring institute is
  managed from their institute. A non-admin gets no roster code and no
  roster account edit for them, even when they are on the roster, and the
  members upload refuses to add them for a non-admin ("account is
  unavailable for this project import").
  **Who can be adopted by rule (b), stated plainly.** A PI or project data
  manager who adds an existing account to the roster with the members
  upload may then issue it a code when that account holds no active grant
  anywhere, has no verified email, is active, is not an admin and is a
  member of no other project they do not manage. This is accepted by
  design: such an account has no access to take and no verified email to
  reset by, so a code is the only way its owner can sign in, and the
  person it belongs to gets their access only through that roster anyway.
  Every code issued from the roster is audited as `mobile_code_issued` with
  the issuer, the project id and `via = "project_roster"`.
- **Nobody signed in on a phone gets a code from a non-admin (owner
  2026-11-16).** A person who moves projects keeps their account, password
  and phone, so someone already signed in on a phone never needs a code.
  On **both** code endpoints a non-admin issuer is refused (the same 404)
  when the person has a **live phone sign-in**: a device session that is
  not revoked, whose refresh token has not expired, on a device that is not
  revoked -- the same rule as the roster's "on N phones" count
  (`device_auth_service.live_session_clauses`). The roster then shows no
  Generate code button on that row, only "Signed in on a phone; no code
  needed". An admin may still issue one (a lost phone, say).
- **From the data-management pages (security review of digitva-dcdb).**
  A data manager may grant a role to any account it looks up
  (`GET /data-management/api/users/lookup`; owner 2026-11-16, no roster
  restriction on those grant writes), so the rule above alone would let
  them grant a stranger a role and then take the account over with a code.
  `POST /data-management/api/users/<id>/sign-in-code` therefore also
  requires, for a non-admin (`may_issue_code_from_data_management`), that
  the person is a member (`map_project_members`) of no project outside the
  projects of the issuer's grant-writing grants (`authz.writer_grants`:
  project PI, data manager at any scope, In-charge) and has no live phone
  sign-in. **Accepted residual:** an account with no grant elsewhere, no
  membership elsewhere, no live phone and no verified email can still be
  granted a role and given a code by a data manager who looked it up. Such
  an account has no access to take and no verified email to reset by; its
  owner has never signed in on a phone. The sign-in QR has the same rule
  and the same residual (`digitva-sjts`). Kept on purpose (owner
  2026-11-19): grant, then code or QR, is how a data manager onboards
  ASHAs, ANMs and other field workers in one sitting; do not add a
  waiting period or an admin-only step for freshly granted accounts.
- **Redeeming it.** On the sign-in page the person chooses "I have a code",
  enters their email or mobile number and the code. If both match, the server
  generates a new password and shows it **once**, on that screen only, with
  a prompt to write it down or save it. The code then stops working. After
  signing in, a web user may add a passkey from Profile.
- **Redeeming it in the app (2026-11-16, `digitva-42y3`).** At the field
  sign-in on 2026-11-16 people lost their way in the browser page and typed
  the code into the app's password box. So the app's welcome screen offers
  "I have a sign-in code" next to "Sign in with email or mobile": the same
  server address, Email/Mobile identifier, the code (monospaced, capitals,
  shown `XXXX-XXXX`) and the terms tick, which is required as on the web.
  The app sends them to `POST /api/v1/auth/sign-in-code/redeem`, the same
  redemption as the web page with the same answers, attempt counting,
  notice email and terms record. On a match the app shows "Code accepted" and
  the password **once**, in a monospaced font, with a reminder that it is
  needed on a new phone or after signing out. "I have saved it" then signs
  the phone in with that password itself (the manual sign-in, its project
  choice and its device-limit chooser); nobody retypes it. The password is
  held only on that screen: it is never stored and is dropped on success,
  on Cancel and when the screen closes. If signing in fails (no network, too
  many attempts) the screen stays so the person can try again without
  losing the password. Redeeming and signing in are two calls, so a refused
  sign-in never spends the code. If the manual form's Password box holds a
  code (8 code characters, or 6 digits) and that sign-in is refused as a
  wrong password, the app opens the code form with the server, identifier
  and code carried over, asking only for the terms tick. Password sign-in is
  tried first because a password set before generated passwords
  ("Existing passwords keep working", account-onboarding-and-passwords.md
  section 8) could have that shape. The app's sign-in screen on an already
  enrolled phone still opens the web page.
- **The generated password**: words and digits that are easy to read aloud
  and type on a phone keypad (for example three short words and a 4-digit
  number), at least 16 characters, from a cryptographic random source,
  checked against the breach list (password-breach-checks.md). It is never
  stored in clear, logged, or shown to the data manager; an account with a
  verified email gets later passwords by email
  (account-onboarding-and-passwords.md section 6).
- **Changing or forgetting it.** The person cannot set a password of their
  own. When signed in they may ask for a new generated password (after
  reauthentication); if they forget it, their data manager issues a new
  code. Either way the old password stops working and existing sessions
  end.
- **Guessing.** Code attempts are rate-limited per IP and per identifier;
  five wrong codes void the code (a new one must be issued). A wrong email
  or number and a wrong code give the same answer. The app endpoint's per-IP
  limit is loose (200 a minute), because a training room of about 30 phones
  shares one Wi-Fi address; the five-attempt void and 10 an hour per
  identifier are the guess limits there.
- **Audit** records who issued a code and when, and when it was redeemed,
  never the code or the password.

- **Changing the email of a mobile account.** A data manager may set or
  change the email only on an account that has never signed in. After
  that only an admin can, and any email change clears verification, ends
  the person's sessions and sends a verification link to the new address.
  Otherwise an issuer could point the account at their own mailbox and
  take it over through "Forgot password".

## 4. Not changing

Email accounts sign in exactly as today. Mobile numbers are not shown to
unit data managers in search or lookup results
([dm-user-grant-management.md](dm-user-grant-management.md)). A mobile
number is personal data: kept out of logs, exports and URLs.

A mobile number signs in on the app like an email. The app accepts any
account that holds an interviewer, coder, coding_tester or reviewer grant that
opens its gate in at least one project, not only interviewers (owner,
2026-10-05; [Field Data Collection](field-data-collection.md), "Who may sign
in on a device").

## 5. App distribution

The signed-in Help page's **Get the Mobile App** guide links to the approved
Android APK only when the deployment supplies a credential-free HTTPS release
URL. Until a release is published, it directs users to the browser application
and tells them to obtain the approved link from an administrator. DigitVA does
not guess a GitHub release URL or publish an APK from the application server.

## 6. Enrolment email for new data collectors (digitva-o0nq)

Owner decision 2026-10-22: when Add worker gives a person (new or linked) a
new or reactivated `interviewer` or `death_reporter` grant, the server emails
that person the app enrolment QR, so the data manager need not be beside
them. Coders and other roles get no such email.

- **Same QR as the Devices page.** The email carries the same QR the
  project's Devices page shows (owner decision): a project enrolment code
  issued through the same service, with the same payload, plus the code as
  text. Each email gets its own code, valid for **3 days and one device** (owner decision 2026-12-11; 24 hours before)
  (within the Devices page's 5 minutes to 7 days). The QR enrols a device;
  the person still signs in with their own email or mobile number and
  password and then sets the device PIN.
- **Contents.** The QR as an inline image, the code text, the approved
  Android APK link (section 5; when no valid link is configured the email
  says the supervisor will share the app), and steps: install from the link,
  allow installs from that source, open the app, scan the QR from another
  screen (a computer, or a second phone; the phone being enrolled cannot
  scan its own screen), sign in, set a PIN. English only: email templates
  have no language selection.
- **When.** After the save is committed, never inside it, and synchronously,
  never through the task queue, because the code is a credential (like the
  password emails, account-onboarding-and-passwords.md section 4). A failed
  send never fails the save: the save reports "Enrolment email could not be
  sent" and logs the project and user ids only. A re-save that adds no new
  data-collector grant sends nothing. An account with no email gets no
  email; use the Devices page QR. `MAIL_SUPPRESS_SEND` and
  `EMAIL_DELIVERY_ENABLED` apply as to every email.
- **Resend.** An admin, or a project PI who may manage the project, may
  resend from the worker row; each resend issues a fresh code. This is also
  the owner's decision that a project PI may cause an enrolment code to be
  issued, which the Devices page still limits to admins.
- **Users page (owner, 2026-10-22, digitva-75wn).** The web app's Users
  page offers **Issue enrolment code** on a listed user who holds an active
  `interviewer`, `death_reporter`, `coder`, `coding_tester` or `reviewer`
  grant (the device roles; coders for the coder app to come) in the chosen
  project. Owner decision: besides admins and project PIs, a **data
  manager** (the In-charge included) may issue it, for a user whose such
  grant lies inside their own subtree, so a district data manager need not
  ask the PI. The target account must be active. Two deliveries:
  - **Show**: a project enrolment code with the Devices page's rules
    (default 60 minutes and one device; 5 minutes to 7 days, up to the
    Devices page's use limit), shown once in a dialog as code and QR; the
    server keeps its hash only. Only an admin may widen it: a PI or data
    manager gets one device within at most 60 minutes, since the code
    enrols any phone into the whole project (`code_too_wide` otherwise).
  - **Email**: the section above's email (its own 3-day, one-device code).
  Every issue is audited as `device_enrolment_code_created` with the actor
  and the user it was issued for. 10 requests a minute.
- **Risk.** Anyone who reads the email can enrol a device to the project
  within the 3 days (a wider window than the 60-minute PI and data-manager
  codes, accepted by the owner on 2026-12-11). Enrolment alone gives no data: every session still
  needs the person's password. An admin can revoke any device on the
  Devices page, which ends its sessions.
- **Revoking from the Users page (owner 2026-10-22, `digitva-342x`).** The
  Status view lists the person's codes and signed-in devices. Whoever may
  issue a code for that person (admin, project PI, data manager in scope,
  same scope check: an active device-role grant in the code's or device's
  project inside the viewer's scope, else 404) may
  - **revoke a code** that is still valid (issued by show or email): it
    stops working at once. A used, expired or already revoked code is
    refused 409 `code_used`, `code_expired` or `code_revoked`. A code can
    only be reached through the person it was issued for. Audited as
    `device_enrolment_code_revoked` (actor, person, project, code id).
  - **revoke a device** the person has signed in on, optionally as lost or
    stolen (`compromised`, as on the Devices page). It is
    `device_auth_service.revoke_device`: every session on the device ends,
    so a shared phone signs out everyone on it. Audited as `device_revoked`
    (actor, `reason` `users_page`, `compromised`). The phone's unsent work
    follows `digitva-tnr6`: kept, read-only. That device-wide revoke is for
    an admin, or when every other live session on the phone belongs to
    someone the viewer fully sees (the same rule as decommissioning a
    device). Otherwise the phone is shared with people outside the viewer's
    scope: only this person's sessions end (audited `device_decommissioned`,
    actor and person, `reason` `users_page`), the phone stays enrolled for
    the others, and `compromised` is refused 409 `device_shared` (ask an
    admin). The Status device list shows only devices whose project is in
    the viewer's scope.
  The app asks for confirmation before either revoke.

## 7. Enrolment server (digitva-k4jt)

Owner decision 2026-10-22. The enrolment QR names the server; the Android app
checks it against a rule compiled into the build (`src/enrolment.ts`,
`acceptedServerOrigin`), so a forged QR cannot point the phone at a server
that would collect an interviewer's password.

- **Release builds** accept an `https` origin whose host is exactly
  `causeofdeathindia.com` or ends with `.causeofdeathindia.com`, matched by
  whole DNS labels after lower-casing: production
  (`digitva.causeofdeathindia.com`), staging
  (`digitvav3.causeofdeathindia.com`) and any other host the organisation
  puts under its domain. Refused: `http`, a non-default port, user
  information, a path, query or fragment, look-alikes such as
  `evilcauseofdeathindia.com` or `causeofdeathindia.com.evil.io`, a trailing
  dot or empty label, and Unicode look-alike hosts (they parse to `xn--`
  labels that do not match). The build's `EXPO_PUBLIC_API_BASE_URL`, when
  set, is one more exact origin accepted.
- **Debug builds** also accept exactly `http://10.0.2.2:8051` and
  `http://localhost:8051`.
- **Before redeeming**, the enrol screen shows the server host and project
  and waits for the user to confirm.
- The native app opens no server page for sign-in (owner 2026-11-19,
  `digitva-mb0d.3`): "I have a code" on the sign-in screen redeems the code
  in the app (`POST /api/v1/auth/sign-in-code/redeem`, as the welcome
  screen does), and "Forgot password" posts the identifier to
  `POST /api/v1/auth/forgot-password`, which applies
  account-onboarding-and-passwords.md section 6 exactly as the web page
  does. Only the emailed reset link opens in a browser.
- **Changing server is re-enrolling.** Settings shows the enrolled server
  read-only. **Change server / re-enrol** is refused while any signed-in
  interviewer on the phone has unsent work (drafts, registrations, queued
  case actions, revisions) or a locked store whose contents cannot be
  counted; the refusal names each interviewer and says to unlock and sync. A
  signed-out profile's store is always locked and does not refuse (owner
  decision 2026-10-27): the confirmation names each one and says its data
  stays on this phone, encrypted, and work in it can be sent only from this
  server; the interviewer can still go ahead. Otherwise it asks once, signs
  every interviewer out (the ordinary sign-out, which keeps each encrypted
  store, its PIN and its fingerprint and screen-lock entries) and drops the
  enrolment, then opens the enrol screen for the new server's QR. Profiles of
  the old server are then hidden but kept on the phone.

## 8. Sign-in QR (owner decision 2026-10-23; server, phone scan and Users-page controls built)

**Approved by the owner 2026-10-23; server built** (digitva-3g19: tables,
issue, redeem, revoke, status and audit). The phone scan screen and the Users
page controls (issue, email or show once, revoke) are built. Sections 1 to 7 stay authoritative.

Today a new data collector needs two things: the enrolment QR (a device
credential, section 6) and then their own password. This proposal lets one
scan do both for the least-privileged accounts.

- **Who.** A user holding an active `interviewer`, `death_reporter` or `coder`
  grant (owner decision 2026-11-17, below). Never for an admin, project PI, data manager,
  In-charge, coding tester, reviewer or any other privileged account. If the
  person also holds any such other grant, in any project, no sign-in QR is
  offered or redeemable (checked at issue and again at redeem); they get the
  enrolment QR and password sign-in only.
  **Amended 2026-11-17** (owner decision, supersedes the 2026-10-27
  amendment `digitva-5bzf.15`): a `coder` grant alone is eligible, as is any
  mix of only `interviewer`, `death_reporter` and `coder` grants. Self-coding
  is a project setting on a coder grant, not a role, so it counts as coder.
  Any other grant anywhere (reviewer, data manager, coding tester, PI,
  In-charge, admin) still makes the account ineligible. The Users page and the
  People and grants roster show "valid until" in the project's time zone with
  the zone ID (UTC if unset), and the roster QR can be hidden and shown again.
- **What one scan does.** It enrols the device (as `enrol_device` does today)
  and opens the normal device session for that one user: same device API
  scope only, same 15-minute access and sliding refresh lifetimes, same
  `has_device_access` check, pending-terms behaviour, reuse detection and
  revocation as a password sign-in. The app then runs PIN setup and the
  biometric / screen-lock prompt as after any sign-in. No password is typed
  or created.
- **Token.** `secrets.token_urlsafe(32)`, stored only as its SHA-256 hash,
  never logged, never shown again after issue. Single use; bound to one user
  and to the user's `auth_session_version` at issue (sign out everywhere, a
  password or factor reset voids a pending QR), and to the one device that
  redeems it first (that enrolment records the
  token as `enrolled_via`). Expires after **6 hours**. Issuing a new one voids the previous. Redeem is rate-limited per
  IP, per device and per token, and a wrong token gives one indistinguishable
  answer. Revocable from the Users page.
- **Delivery.** Emailed only to a **verified** email address of that user, as
  QR and code text; the email says it signs them in on the phone and to report
  it if they did not expect it. Or shown on screen once to an admin, with the
  person present, on the same Users page rules as section 6. An account
  without a verified email (mobile-number-only included) gets the on-screen,
  in-person delivery only. Who may issue: an admin, a project PI, or a data
  manager who may manage every active grant the person holds (the section 3
  `can_grant` rule), 10 requests a minute.
  **Non-admin issuers meet the section 3 refusals too (owner 2026-11-17,
  `digitva-l9dp.1`).** A non-admin may not show the QR on screen for an
  account with a verified email (they email it instead), and gets no QR at
  all for someone signed in on a phone or a member of a project outside
  their grant-writing projects (the data-management code rule, with the
  later-import exception of section 3). Each refusal is the same 404
  `not_found` as an account they may not manage. Status and revoke are not
  affected.
- **Audit** (security events, never the token): `sign_in_qr_issued` (actor,
  user), `sign_in_qr_redeemed` (device id), `sign_in_qr_expired` and
  `sign_in_qr_revoked` (actor). A redeem also sends the user's email address
  a notice ("this phone was signed in with a sign-in QR; if this wasn't you,
  tell your supervisor"), no token in it, sent only to a **verified** address.
  A redeem refused because the person is no longer eligible, or because their
  sessions were reset since issue, audits `sign_in_qr_refused` (reason, no
  token).
- **Threat model.** Whoever holds an unredeemed token becomes that person on
  a phone: a compromised mailbox, a forwarded email or a photographed QR
  grants device-API access to the user's cases until redeemed or expired.
  Mitigations: single use; short expiry; one device binding; notification on
  redeem; the user and supervisors can see and revoke devices (revoking ends
  the sessions); the phone still demands the PIN and screen lock on every
  unlock; the credential reaches only the device API, never web pages,
  account-security APIs or any admin or supervisory power; privileged roles
  are excluded outright. Adopting standalone data
  into the account is an explicit, PIN-confirmed step on the phone
  ([Field Data Collection](field-data-collection.md) "Path C"). Residual risk: the window before redeem, and a
  stranger redeeming first. This is weaker than password sign-in, which
  needs something the person knows.
- **Show-QR needs no verified sign-in.** Redeem does not require the person's
  `sign_in_verified` flag: the issuer hands the on-screen QR over in person and
  so verifies who is holding the phone. The email route is limited to a
  verified address for the same reason.
- **What stays.** Password sign-in (email or mobile, section 2) and the
  one-time code (section 3) are unchanged. The enrolment QR (device only,
  sections 6 and 7) continues for everyone else, including all roles above.
  The app's server-origin rule (section 7) applies to this QR too.
- **Owner decisions (2026-10-23).** Expiry 6 hours; delivery by verified
  email or on screen in person; one scan, no second code at redeem; issued by
  an admin, a project PI or a data manager under the section 3 `can_grant`
  rule; first-time accounts (no password set yet) are the main use.

Shipped endpoints, fields, rate limits and error codes: [Authentication, Login and Onboarding](../current-state/authentication-and-onboarding.md).

## 9. Phone unlock: PIN boxes, fingerprint, phone screen lock (owner 2026-10-23, digitva-mhjg)

The device PIN (6 to 16 digits in `src/vault.ts`; the entry and setup screens
take **six digits**, one per box) keys the interviewer's encrypted store. The
rules of sections 1 to 8 and the 3-wrong-PIN warning are unchanged. Wrong PINs
lock the store for a growing time and never wipe it, and a forgotten PIN is
reset after a password sign-in for the same account made from "Forgot PIN?" (an
ordinary sign-in grants no reset)
([field data collection](field-data-collection.md), "Wrong PINs and PIN reset",
owner 2026-11-06, `digitva-kfi`).

- **Entry.** PIN entry and PIN setup use six separate boxes: one digit each,
  moving on as a digit is typed, backspace stepping back, the numeric keypad
  opening at once, masked with a Show / Hide toggle, and a pasted six-digit
  PIN filling every box. A wrong PIN clears the boxes and shakes them. A PIN
  of 7 to 16 digits (set before the boxes existed) is typed through "My PIN is
  longer than 6 digits", one masked numeric field accepting 6 to 16 digits; the
  PIN length is recorded at setup (never the PIN) so the field opens directly,
  and an entry is never cut to six digits.
- **Unlock options**, per account on this phone, all optional; the app PIN is
  always the fallback (cancelled or failed prompt, a lost option such as a new
  fingerprint enrolment or a removed screen lock):
  - **Fingerprint** (existing): the PIN is kept behind a Keystore key usable
    only after a strong biometric.
  - **Use phone screen lock** (new): `expo-local-authentication` asks the
    phone's own lock (fingerprint, face, pattern, PIN or password, as the
    phone allows, device-credential fallback). On success the app releases
    the PIN it holds in Keystore-backed SecureStore. Weaker than the
    fingerprint option, which binds the key itself to the biometric: the PIN
    sits in Keystore **without per-use key authentication** and the prompt is
    an app check, so this option is weaker than fingerprint, and the weakness
    matters only on a compromised (for example rooted) phone running modified
    code, which could skip the prompt. It is
    offered only when the phone has a screen lock set.
  Turning an option on needs the PIN (or the first-run PIN just set) and one
  successful prompt. A wipe (a revoked session with nothing unsent) erases
  both entries with the store, and a PIN reset drops both; sign-out and
  re-enrolment keep them, and a signed-out profile is not offered either
  option and must sign in again before its PIN, fingerprint or screen lock
  opens the store.
- **First-run prompt.** After the first PIN setup the app offers, once and
  skippably, fingerprint and phone screen lock (whichever the phone supports).
  If skipped it is offered **once more** on a later PIN unlock, then never
  again; nothing is offered when an option is already on or the phone
  supports neither. Settings can turn either option on or off at any time.


## 10. Profile recovery and deleting a profile (owner 2026-11-12, `digitva-srqg`)

- **Recovery link, always.** The unlock screen shows a recovery link under
  "Switch profile" for every profile, not only when a PIN reset copy exists.
  - **With a reset copy:** the existing "Forgot PIN?" flow (section 9):
    password sign-in for the same account, new PIN, local data kept.
  - **Without a reset copy:** a password sign-in for the same account
    (`POST /auth/sessions` with this device's id and secret) that is then
    signed out (`DELETE /auth/sessions/current`). The server session ends;
    the profile's encrypted local store stays on the phone untouched (never
    deleted; it reopens if the PIN is remembered), so the phone can add
    profiles or go standalone. Only that user's session on this device ends;
    the device and other profiles' sessions are not touched.
- **Delete profile** removes one profile and its data from the phone.
  - Needs the profile's PIN or a password sign-in for the same account.
  - Unsent count known and above zero: refused until the work is sent.
  - Unsent count unknown (locked, no PIN): allowed only after the user types a
    confirmation that any unsent work on the phone is lost.
  - The phone reports the deletion (`POST /auth/profile-deletions`). The
    server records a `device_profile_deleted` security event against the
    device (user id, device id, time, whether the unsent count was known, the
    count if known, that the confirmation was typed) and ends that user's
    sessions on the device. No names, emails or case data are sent. A retry
    records nothing new. The server refuses a known non-zero count and an
    unknown count without the typed confirmation, mirroring the phone.
  - Offline or an older server (owner 2026-11-13): the phone deletes locally
    anyway (the same guards apply) and queues the report in device-level
    storage, outside the deleted profile, sending it with the device
    credentials on the next sync until it gets 200 or 201. A 404 from an
    older server drops the report.


## Account device limit and decommissioning (`digitva-65m5`)

Owner 2026-10-28: one account may be signed in on at most **three distinct
active devices**. Active means at least one unrevoked device session whose
refresh expiry has not passed and that no later password or factor reset
ended (its session version is current), on an unrevoked device. Web sessions do not
consume app-device slots. Re-login on an existing phone replaces its old
sessions without using another slot; refresh does not create a slot. The
issuer locks the account while checking and adding a device session. A fourth
phone receives an explicit `409 device_limit`; no device is silently evicted
(a phone is signed out only when the user picks it, below).
This applies to password, sign-in QR and demo entry. A refused QR remains
retryable and no unused device is created by the refusal.

Users can list and decommission their own devices from Profile or an already
signed-in app. A user blocked on phone four can use a normal web login to
free a slot, or pick a phone to sign out in the refused sign-in itself
(below). Do not add any other pre-authenticated device-management credential
flow.
Admins can manage any account. A data manager may act only when their existing
writer scope covers all the target account's active native-device-role grants;
partial shared-project access does not confer global device authority. Project
PI alone is not sufficient for these management actions.

Decommissioning ends that user's sessions on the selected device. It does not
revoke the shared physical device, another person's sessions, server cases or
interviews. The app receives a keep-data session-ended reason: encrypted local
work remains available for safe sign-in/recovery and is never silently wiped.
Every management action is audited without credentials or clinical payloads.

### Replacing a phone at sign-in (owner 2026-11-16)

The cap stays three. When a sign-in is refused at the cap, the phone says the
device limit is reached and sign-in cannot continue here, that a phone can be
removed from Profile on the web portal, and offers the account's signed-in
phones to sign one out now.

- The `409 device_limit` reply of `POST /auth/sessions`, `/auth/password-enroll`,
  `/auth/sign-in-qr/redeem` and `/auth/demo-enroll` adds `devices`: that
  account's live phones (the ones counted against the cap), each
  `{device_id, label (the stored device name), last_seen_at (ISO or null),
  unsent_count (the last reported outstanding count, or null)}`, most recently
  seen first. It is sent only because the cap check runs after the caller's
  password, device credential or one-time QR token was verified in that request.
  It carries no other account's phones, no tokens and no IP addresses. An older
  app ignores the field and shows its usual message.
- The same sign-in request may be repeated with `replace_device_id`
  (`/auth/sessions`, `/auth/password-enroll`, `/auth/sign-in-qr/redeem`,
  `/auth/demo-enroll`). At the cap it must name one of those live phones, other than
  the phone signing in, else 400 `invalid_request` with
  `fields: ["replace_device_id"]` and nothing changes. The server then
  decommissions that phone exactly as Profile does (only this account's sessions
  on it end, reason `device_decommissioned`, so that phone keeps its data and
  must sign in again; audited `device_decommissioned` with the user as actor and
  `reason: replaced_at_sign_in`) and continues the sign-in, in one transaction
  under the account lock. A refusal after that point (for demo enrolment, 429 `demo_limit`) rolls the
  decommission back; the replaced phone has no live session, so it does not
  count toward that limit.
  Below the cap `replace_device_id` is ignored. Rate limits are unchanged.
- The app confirms the choice first and warns when the chosen phone reported
  unsent items: they stay on that phone, which must sign in again to send them.
