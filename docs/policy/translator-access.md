---
title: Translator Access
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-14
---

# Translator Access

Owner decisions, 2026-12-12. An administrator may allocate a user account as a
**translator** for specific languages. A translator works on those languages in
the questionnaire (instrument) translations and the UI strings, and on nothing
else.

## Role and storage

- `translator` is not a grant role and has no scope in the sense of
  [Access Control Model](access-control-model.md). It is a per-user list of
  language codes in `auth_translator_locales` (`user_id`, `locale_code`,
  `granted_by_user_id`, `granted_at`; primary key `(user_id, locale_code)`).
- One list serves both editors. A user assigned `ta` may work on the Tamil
  questionnaire strings and the Tamil UI strings.
- `locale_code` is a plain code shared by `mas_instrument_locales` and
  `mas_ui_locale`, with no foreign key to either. A code is checked against the
  known languages when it is granted: a set-up instrument locale or a UI
  language the UI strings page lists. `en`, the reference, is never granted.
- Only an administrator grants or revokes, from the **Translators** button at
  the top of the Instrument Translations page, which opens a dialog
  (`/admin/api/translators`): search a user by email or name (the admin user
  search, `/admin/api/users`) and pick languages shown by name and code, e.g.
  "Odia (or)". Revoking deletes the
  row and takes effect on the translator's next request. Deleting the user
  account deletes its rows.
- Every grant and revoke is written to `grants.log` with the actor id, the
  target user id and the language code (`action=translator_granted` or
  `translator_revoked`); no email or name is logged. It is also stored as an
  `auth_security_events` row (same two event types, the target as `user_id`, the
  actor as `actor_user_id`, `detail.locale`), because a revoke deletes the grant
  row and the database would otherwise keep no trace.

## What a translator may do, for an assigned language only

- Open the Translator Workbench (`/admin/translator-workbench`), which lists only
  their assigned languages with per-track review progress (`WHO 2022 VA`,
  `Social Autopsy`, `DigitVA Layers`, and `Home, Interview & Coding Screens`),
  and work question-by-question or screen-by-screen using the revalidation
  ledger (`confirmed`, `corrected`, `flagged`). Each field of an item is its own
  section card, and the footer's primary and Flag buttons move on to the next
  unreviewed item; Previous and Next browse without saving.
- Open the admin console (`/admin/`), which shows them only the Instrument
  Translations and UI Strings panels, each listing only their languages.
- See a language's coverage and its strings (the workbench, the instrument
  editor, and the UI strings table).
- Edit a string; confirm an unchanged question or screen as verified; flag a
  question or screen for follow-up; accept a machine draft or candidate; revert a
  UI string correction.
- Trigger rate-limited, single-question or single-screen AI proposal regeneration
  (Google Vertex AI Flash/Argon, Anthropic Sonnet, and OpenAI GPT on configured
  workers, sending only English reference text, English context, and static
  human-translated question labels for consistency — never PII) for an
  assigned language only, so alternatives appear alongside the live text to copy
  or edit before saving. Bulk machine drafting remains admin only.
- Export the language as XLIFF 2.0 and as JSON (the instrument serving JSON and
  the UI strings JSON), for an assigned language only.
- Download printable questionnaire review PDFs (`published` and `review`
  versions) for an assigned language only; pending district-staff suggestions
  (`map_instrument_translation_suggestions`) remain admin-only and are never
  included in PDFs downloaded by translators.
- Approve the language: move an instrument locale through draft, in_review and
  approved; activate it; publish a UI language that already exists. A
  translator may change only the published flag of a UI language, and only to
  published, never its name, tag or direction.
- Open "Translations" under More in the Collect web app (shown to a
  translator and to an administrator; it opens the Translator Workbench at
  `/admin/translator-workbench`).

**Owner decision: a translator may approve their own language.** No separate
administrator sign-off follows. The approval is recorded with the translator's
identity exactly as an administrator's is today (`approved_by_user_id` and
`approved_at` on the instrument locale, `updated_by` on the UI language).

**Machine drafts of medical terms still need a clinician-translator's check
before they are accepted.** Accepting is a translator action; the check is the
translator's responsibility, as it is an administrator's.

## What a translator may not do

- Import a workbook or an XLIFF document.
- Add a language (instrument or UI) or change a UI language's metadata.
- Deactivate an instrument locale or unpublish a UI language (both take a
  language away from users, so they are admin only).
- Run bulk machine-translation runs or see bulk run status (only single-item
  proposal regeneration on the workbench for an assigned language is open to
  translators).
- Bulk operations and the district staff suggestion queue.
- Anything on a language not assigned to them.
- Anything outside the two translation panels. Translator status opens no other
  admin panel, no submission data and no project.

Every rule is enforced on the server, per request and per language. A refused
request gets 403. Hiding a control in the page is a convenience only.

## Decisions of 2026-12-12 (after first delivery)

- **A. Suggestions queue.** The district staff suggestions queue stays hidden
  from translators and admin only.
- **B. JSON exports.** A translator may download the instrument serving JSON
  and the UI strings JSON for an assigned language; another language is 403.
- **C. No deactivation.** A translator cannot deactivate an instrument locale
  or unpublish a UI language, even an assigned one. Activation, approval and UI
  publish stay. The server refuses (403); the Deactivate and Unpublish controls
  are hidden from them. (A locale cannot leave `approved` while active, so the
  lifecycle route is no way round it.)
- **D. Entry point.** The Collect web app shows **Translations** under More to
  a user who holds a translator language, linking to `/admin/translator-workbench`
  (with access to the scoped admin panels still available from the hub). The access
  summary (`GET /api/v1/me/access`) carries `translator_locales`, a sorted list
  of codes, empty for others. An administrator also sees **Translations**
  (owner decision 2026-12-14), placed just before the Admin console entry they
  keep. The menu is a convenience; every route still checks the language.
- **E. Multi-model single-item proposal regeneration (2026-12-13).** A
  translator may trigger rate-limited proposal generation for a single question
  or UI screen (all its fields, one job per model) in an assigned language (Vertex Flash/Argon, Anthropic
  Sonnet, and OpenAI GPT), sending only English text/context and static human
  question labels (never PII) and never saving automatically into live
  translations.

## Personal data

Translators see no personal data. The translation panels hold the questionnaire
and app text only. The Translators dialog, which shows user emails, is admin only.

## Administrators

Administrators keep everything they had before this policy: every language,
import, adding languages, machine drafts, exports and the suggestion queue.

## CSRF

Every state change a translator makes comes from the browser and carries the
`X-CSRFToken` header, as the administrator's does.
