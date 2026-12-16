---
title: DORIS COD Workflow Policy
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-16
---

# DORIS COD Workflow Policy

Every check from search to final save, with known gaps: [DORIS Validation Checks](../current-state/doris-validation-checks.md).

## Step 2 card order

Owner decision 2026-11-17, web and phone. Masked Step 2 shows, top to bottom:
Your Step 1 certificate, DORIS result from Step 1, Your Step 1 assigned causes,
SmartVA Analysis. The final-cause card shows the quick-add buttons (Use SmartVA
result), then "Or search ICD-11 for your own code", then "Your choice: ..." with
its info and remove buttons. Order only; content and coding decisions unchanged.

## Cause reference presentation

The suggested and independently selected underlying COD show their associated
VA cause code and title directly underneath the ICD code and title. This applies
to the single-stage editor and both steps of masked coding. The selected cause's
case definition appears in a note-style card beside the selection on wide screens
and below it on narrow screens. Mapping and definition content retain their
existing attribution; the display does not change coding or mapping decisions.

The technical note about omitting year-only dates from the WHO request is not
shown in result panels. Recorded dates and the existing WHO request adaptation
remain unchanged; actionable processing errors remain visible.

Opening a case for coding queues SmartVA automatically when there is no result
for the current payload and the caller may run it. Existing queued, running or
completed work is not regenerated; failed work retains its explicit retry action.
This uses the authenticated, CSRF-protected run action, not a side effect of a GET.
Queued or running status is refreshed while the case workspace is in the
foreground, independently of whether the navigation drawer is open. Once
processing finishes, the workspace reloads the permitted result without requiring
a manual page refresh. This does not expose SmartVA during a masked first step
or change the training project's masking and NQA settings.

## Browser reload recovery (2026-10-25)

After a fresh authorized workspace read, a per-tab session-storage draft may
restore ordered Part I/II conditions, intervals, the selected underlying cause,
COD remarks and pending private-note text. Its opaque context binds it to the
actor, allocation, form and active payload. It excludes demographic fields,
interview narrative, credentials and processing proof. Free text entered into
the permitted COD and note fields remains the user's responsibility.

Restoring requires DORIS processing again before certificate submission. Reset
reapplies the current interview's WHO prefill and clears cause assignments and
processing, while retaining remarks, notes and server-held SmartVA results.
Final submission, release/lost access, another form, logout or session expiry
clear recovery data. Step 1 submission clears only the COD portion so an unsaved
note can continue into Step 2. Failed processing or submission retains the draft.
This is reload recovery, not an offline submission queue.

## Project modes

**ICD-11 means DORIS (implemented, `digitva-0n3` phase 1).** Choosing
`icd_classification='icd11'` always sets `cod_entry_mode='doris'`; choosing
`icd10` always means simple entry. The `selectable` classification (ICD-10
or ICD-11 chosen per death) is retired; the migration moved every dev
project on it to `icd10`. Masked and DORIS may now combine at the settings
level (`masked_cod_required` no longer forbids `cod_entry_mode='doris'`);
masked ICD-11 has its own Step 1/Step 2 flow (below). A project's settings
do not rewrite completed assessments.

Masked/simple retains the current two-step coder and reviewer workflow.
Unmasked/simple has one final assessment with an independently validated
immediate COD, underlying COD and optional associated-condition free text.
The underlying COD alone controls final authority and VA bucket reporting.
Unmasked/DORIS keeps today's one-step DORIS final assessment. Masked
ICD-11 is described below.

### Masked ICD-11 (`digitva-0n3`: coder and reviewer flows implemented)

Owner decision in docs/policy/doris-cod-workflow.md; design record
`.tasks/2026-09-27-icd11-means-doris.md`. DigitVA is not deployed anywhere,
so no production data is affected.

- **Masked ICD-11** keeps the two steps. Step 1 is the DORIS certificate,
  entered and processed without SmartVA. Step 2 only confirms the final
  underlying COD, which may be the DORIS result, the SmartVA result or the
  coder's own judgement; its code entry is the DORIS picker's ICD-11 search
  (the shared `digitva_icd11_picker.js` module), with no second certificate.
- **The masked ICD-11 reviewer** does the same. Their Step 1 certificate
  starts as a copy of the coder's Step 1 certificate (or their own saved
  one); they process it with DORIS themselves and confirm their own
  underlying cause. The coder's records never change. Their Step 2 confirms
  the final underlying COD with the same quick picks as the coder, from
  their own Step 1 (docs/policy/final-cod-quick-picks.md).
- **SmartVA for the masked reviewer.** The masked reviewer sees SmartVA in
  Step 2 (never in Step 1) for every masked project, ICD-10 included.
- The local ICD-11 catalogue search (`search_icd11_mms`) remains for the
  admin ICD-11 browser and Help pages, not for ICD-11 coding.

## DORIS entry and confirmation

The MO enters an ordered Part I/II certificate. One interval applies to each
line and is copied onto every condition on that line in the WHO request.
New blank editors show three Part I lines. Unused blank lines are omitted
from the processed certificate; filled lines retain their visible order.
A blank line between filled lines must be filled or removed before processing.
After a line's condition codes, the editor asks for the interval from onset
to death as a value and time unit. It serializes the answer as the WHO
certificate's ISO 8601 `Interval`, while existing saved durations remain
lossless on load and resubmission. Changing either interval control
invalidates current processor results and the final UCOD.
The server rejects nonempty intervals that are not valid ISO 8601 durations;
an empty interval and WHO unknown-duration markers remain valid.
Unknown fetal or infant measurements are omitted, rather than represented
by `9`. Every selected code/URI pair is checked against the pinned WHO
release before processing. DORIS computes guidance; CoDEdit findings are
advisory. Neither automatically sets the MO's final underlying COD.

The certificate picker may start with an ICD-11 stem, show its location in
the WHO hierarchy, and show matching terms, related maternal/perinatal
categories, and extension axes and choices supplied by the pinned WHO release.
Required postcoordination is identified before selection. A selected
extension or additional stem produces one complete condition expression
and WHO URI expression, using WHO's `&` or `/` separator as applicable;
the UI must not split it into separate certificate conditions or lines.
The same picker is available for coder, reviewer and synthetic Help entry.
The completed expression goes through the existing server selection check
before it is added. Changing a chosen extension has the same invalidation
effect as any other certificate edit.

Only final codes reach the certificate (owner decision 2026-10-30,
`digitva-9cll.12`). The stem of a condition, and the stem after each `/`, must
be a final MMS code: an extension code (WHO chapter X) alone, or a category
that has children in the MMS linearization, is refused at selection with
`422 INVALID_SELECTION` and these words: "XK8G is an extension code. It cannot
be used alone: add it to a stem through + Build." and "NC72 is a category, not
a final code. Choose a more specific code under it." (Hindi in Collect Plus:
"{code} एक श्रेणी है, अंतिम कोड नहीं। इसके अंतर्गत कोई अधिक विशिष्ट कोड चुनें।").
Since 2026-11-12 (`digitva-dn15`) the picker opens the category's children with
a search box. WHO objects to both only
after processing: CoDEdit flags an extension alone (FER-CE-883) and a category
("not a terminal code", BER-CE-10), and DORIS silently recodes NC72 to NC72.Z. The pickers (web and Collect Plus) offer no Use and
no + Build on such a result: a category shows "Choose specific", which opens
its hierarchy, and an extension shows an "Extension" marker. Extension codes
stay choosable as parts of an expression in the builder. The server's
selection check holds the rule for older apps and for codes the search did
not flag.

Required postcoordination is enforced by the pickers only (owner decision
2026-11-19, `digitva-nhzt`). The builder adds a stem whose WHO entity marks
an axis `requiredPostcoordination` only once that axis is filled or, for a
causing condition, the coder chooses "Causing condition not known"
(`digitva-xmpx`). The selection check accepts a bare stem, so "Use DORIS
result", the Step 1 underlying cause and the SmartVA result are taken as
returned. Rationale: the final COD is reduced to a VA cause by its first
stem, so the causing condition changes no VA result, and DORIS itself returns
bare stems (`JA43.Z` with uterine atony on another line). Details:
docs/policy/icd11-code-selection-principles.md, section 4.

Extension axes follow WHO's presentation: required axes come first, each
axis is its own section in WHO order with WHO's instruction wording, and
each axis offers a search limited to that axis's WHO subtree. A final
"Other postcoordination?" search over the extension-code chapter appears
only for MMS category stems outside that chapter, as WHO's coding tool
does. Uncoded WHO folders can be expanded to their coded children but are
never selectable themselves. Related maternal or perinatal panels present
WHO's exact composite category first, before the broader category list.

Editing any certificate input clears the displayed processor results and
the MO's final UCOD choice. Save remains disabled until the edited form is
processed and the MO confirms a final UCOD again. A clinical Process response
includes a short-lived signed token binding certificate and result digests
to the case, allocation, payload version, WHO release and image. At final
save, the server checks the submitted certificate and processor outputs
against that token. If the certificate changed, it reprocesses it, returns
`409 DORIS_CERTIFICATE_CHANGED` with fresh results, saves nothing and asks
for reconfirmation. If the token and data match, it saves the final
certificate, verified DORIS/CoDEdit outputs and the MO's separate final UCOD
atomically. It does not store drafts or intermediate Process responses.

DORIS never fills the final UCOD on its own. A "Use DORIS result" button in the
final UCOD step copies DORIS's suggested code into the field only when the MO
clicks it; the code is checked through WHO `codeinfo` and the selection check
like a searched code, and the MO may replace it before saving.

### Quick picks in the final step (owner 2026-12-16, `digitva-2k8rz`)

Beside "Use DORIS result", every final UCOD step (masked Step 2 and the
unmasked final, online and offline, coder and reviewer) offers the SmartVA
result and, in masked Step 2, the coder's Step 1 underlying cause as
one-click buttons. They
only fill the field. Full rules: docs/policy/final-cod-quick-picks.md.

A DORIS or CoDEdit failure does not by itself bar a human final UCOD when
independent WHO codeinfo validation works. A whole WHO API outage blocks
ICD-11 final-code provenance validation and final save. Coder and reviewer
assessments remain separate; the reviewer may start from the coder's saved
certificate but never changes it.

## Prefill from the interview (`digitva-hln`, approved 2026-09-29, built)

A new DORIS certificate starts with the non-cause fields the interview
already answers, so the coder checks rather than re-types them. Causes,
intervals, `PregnancyContribute` and `PerinatalDescription` are never
prefilled.

- Every prefilled value is a suggestion: editable, marked with its source
  question ("from interview, Id10312"), and recorded in the saved envelope
  with whether the coder changed it.
- Only what the interview states. Don't know / refused give DORIS `9` only
  where DORIS has that code and the question was asked; unasked or blank
  questions leave the field empty (a blank optional answer is not "no").
- Interview facts, not SmartVA output, so masked Step 1 shows them too.
- The prefill ignores PII access (owner 2026-11-17, `digitva-9cll.22.10`):
  "DORIS prefill on the server and app is regardless of PII access since the
  age, sex etc are part of VA form anyways and so are visible", and "DOB and
  DOD are fine to prefill too". Every coder who may code the case gets the
  full prefill (administrative data, manner and the injury date, maternal,
  fetal, surgery, autopsy) on the web partials and
  `GET /api/v1/va/<sid>/workspace`, online and offline, read from the payload
  joined with its sealed fields. Device-token grants are not widened for it.
  Saved certificates keep `AdministrativeData` for every viewer too.
- One function serves web and ODK cases from the active payload version.
  Extra questions (extension `doris_support_whova_2022`) fill the gaps the
  WHO questions leave; names and rules are Annex A of
  `docs/kb/DORIS/who-va-2022-doris-consistency-proposal.md`, for the web
  form and the ODK rows alike (`docs/kb/WHO_VA_2022_Docs/odk-doris-support-rows.md`).
  The partial birth date, `doris_hours_survived` and the birth-weight check
  are agreed for the ODK workbooks; the others are proposed there, and ODK
  cases without them use the WHO fallbacks. Integer answers 88 (refused)
  and 99 (don't know) prefill nothing, except as noted for surgery.
- Numbers may arrive as strings or floats (`"9.0"`, `2000.0`); flags as
  `"1"` or `1`. Dates take the calendar date as recorded (no time zone
  shift); a year-only death (Id10024) is sent as `YYYY`.

| DORIS field | Source, in order | Rule |
|---|---|---|
| `Sex` | Id10019 | male 1, female 2, undetermined 9 |
| `DateBirth` | Id10021 when Id10020 = yes; else `dob_month_year` -> `YYYY-MM`, `dob_year` -> `YYYY` | as recorded; 1 January at age >= 50 -> `YYYY` (year-only answers keyed as 1 January) |
| `DateDeath` | Id10023 when Id10022 = yes; else Id10024 year | |
| `EstimatedAge` | `age_neonate_*`, `age_child_*`, `age_adult` | ISO duration, always (rule V7 in `doris-certificate-rules.md`) |
| `Stillborn` | Id10104, Id10109 or Id10110 = yes -> 0; else Id10114 | neonates; yes 1, no 0, dk/ref 9 |
| `DeathWithin24h` | `age_neonate_hours` < 24; else `doris_hours_survived` (asked when birth and death dates are the same day) | hours survived, not a flag |
| `MultiplePregnancy` | Id10354 | under one year |
| `BirthWeight` | Id10366 | grammes, 100-9999 only: below 100 (blank 0, or kilogrammes such as 2 or 3 in older answers) -> empty; health card only. The forms reject values under 100 and ask an acknowledgement outside 500-6000 g |
| `PregnancyWeeks` | `doris_pregnancy_weeks` (8-48); else floor(Id10367 months x 4.345) | weeks or months 88, 99 skipped, months 0 skipped; converted value marked |
| `AgeMother` | `doris_mother_age` (10-60) | 88, 99 -> empty |
| `WasPregnant` | Id10305, 10312, 10313, 10314, 10306, 10334, 10308 any yes -> 1; Id10310 confirmed -> 0; asked answers all dk/ref -> 9 | women only; nothing asked -> empty |
| `TimeFromPregnancy` | Id10305 or Id10312 -> 0; Id10314, 10306 or 10334 -> 1; Id10308 -> 2; Id10313 yes, timing dk/ref -> 9 | band 3 never prefilled |
| `MannerOfDeath` | Id10077 no -> 0; `doris_injury_legal_war` legal 4 / war 5; Id10095 force of nature -> 1; Id10098 -> 1; Id10099 -> 2; Id10100 -> 3; no yes: all no -> 6, any dk/ref -> 9 | 7 stays the coder's |
| `DescriptionExternalCause` | injury-type answers Id10079..Id10097 as text | |
| `DateOfExternalCauseOrPoisoning` | `doris_injury_date_known` full -> `doris_injury_date`; month_year -> `doris_injury_month_year` as `YYYY-MM` | unknown -> empty |
| `PlaceOfOccuranceExternalCause` | `doris_injury_place` | 9 = unknown |
| `Surgery\WasPerformed` | `doris_surgery_performed` no -> 0, dk/ref -> 9; yes with `doris_surgery_when` + unit <= 28 days -> 1, longer -> 0, `doris_surgery_when` 88/99 -> 9; else Id10340 = yes with a pregnancy event -> 1; else Id10426 (1 month, accepted for 4 weeks) | Id10340 alone is ignored (asked of every post-menopausal woman); neonates without the direct answer stay empty |
| `Surgery\Reason` | "`doris_surgery_type` for `doris_surgery_reason`"; "Hysterectomy" from Id10340 with a pregnancy event | `Surgery\Date` is never prefilled: only time elapsed is asked |
| `Autopsy\WasRequested`, `Autopsy\Findings` | `doris_autopsy_requested`, `doris_autopsy_findings` | |

Working notes and the question-by-question evidence:
`docs/kb/DORIS/who-va-2022-to-doris.md`.

## Collect Plus offline parity (owner decision 2026-10-27, `digitva-5bzf`)

A standalone Collect Plus phone ([Field Data Collection](field-data-collection.md)
"Path C") codes on the device with the offline DORIS engine. It must not
accept a code the server would refuse.

- **One coding process on every surface** (owner decision 2026-10-30,
  `digitva-9cll.22`). Web, Collect (online coding) and Collect Plus (online and
  offline) review the case the same way (categories, positive and negative
  history, symptom summary, narrative) and run the same certificate, DORIS and
  CoDEdit flow and checks. Offline is not a reduced mode. NQA and Social
  Autopsy follow the project setting online and for enrolled accounts; in
  standalone mode both are disabled.

- **Same rules from a versioned data pack.** The device applies the server's
  ICD-11 allowability rules from a **versioned data pack** and not from its
  own copy of the logic: chapter 22 and every non-selectable item are
  refused when the underlying cause is saved, as the server refuses an
  online DORIS final, `KD3B.Z` is allowed, the sex block refuses,
  the age restriction asks for the same confirmation (who, when, DORIS warning
  stored), the bucket stem of a `/` cluster is its primary stem, and the
  picker offers "Causing condition not known". Search is not filtered, online
  or offline: a certificate line may name a chapter 22 injury or another code
  that is not a selectable underlying cause. Search results carry the age mark
  (`age_restricted`, from the pack offline) as the server's terms search does
  (`digitva-2j57`, `digitva-o16a`).
- **The pack.** Generated server-side from the policy columns of
  `mas_icd11_mms` (`is_coding_selectable`, `age_group_selectable`,
  `sex_selectable`), with a content hash and the migration revision it came
  from, and shipped with the app. A pytest drift test asserts the committed pack equals the database at head, so a
  future policy migration cannot ship without a refreshed pack. Each saved
  offline result records the pack version and the engine and WHO file hashes.
  Phone and server DORIS versions move together.
- **Server re-check on import.** The server re-applies the same rules when the
  result is pushed and flags any disagreement; it does not re-run DORIS; the
  case lands coded with normal reviewer sampling
  ([Offline API Contract](offline-api-contract.md) section 17). Local digests
  are integrity markers, not WHO canonical digests, and are never used for
  server verification.
- **What is sent (owner 2026-11-12, `digitva-9cll.14`).** DORIS and CodeEdit
  are advisory: every code the coder saved is sent as their final, a DORIS
  reject or an engine that never answered included (no DORIS result then).
  A coding on older answers is sent marked stale with the new answers and
  held unapplied until the coder recodes; a recode replaces the coding the
  server holds (pending, applied or refused), keeping the older one in the
  audit history and superseding, never deleting, an earlier final.
- **SmartVA** runs on the device too; its result is offered as a quick
  pick in the final step (docs/policy/final-cod-quick-picks.md). This
  section covers DORIS coding.
- **One step on a standalone phone.** With no second reviewer, the offline
  DORIS editor saves the cause of death directly ("Save cause of death") and
  shows no Step 1 or Step 2 wording. A coded case reopens read-only; "Revise"
  reopens it pre-filled from the saved result.

### Offline coding workspace (owner 2026-10-30, `digitva-9cll.22.8`)

Offline coding on Collect Plus shows the same coding workspace as the web and
online Collect, not a reduced screen: the category navigation with counts, each
category's sub-categories, yes/no colouring, positive and negative history, the
"Symptoms on VA Interview" summary, the narrative and the interview's
attachments, then SmartVA, the DORIS certificate and the private note.

- **Same rendering, from a pack.** The phone builds the server's category
  payload from the draft's answers with a bundled **display pack**: the coder
  categories in server order, the field-to-sub-category mapping, choice labels,
  flip and info labels, sub-category labels and render modes, summary fields and
  the category-count rule. The pack is generated server-side from the mapping
  tables and the static coder mapping, carries a content hash and the migration
  revision, and ships with the app. A pytest drift test fails when the committed
  pack differs from the database at head, and a committed golden file of server
  renders for fixed answers must equal the phone's renders (Jest), so a mapping
  change cannot ship to one side only.
- **The answers the server would store.** The phone renders the answers the
  server keeps on submission (irrelevant answers left out, multi-select answers
  labelled whether they arrive as an array or a space-joined string). The
  server renders array answers the same way.
- **Prefill.** Offline, the certificate seed also prefills manner of death (with its injury date, place and description) like the server, with the same provenance; other sections stay unported.
- **Nothing leaves the phone.** The workspace makes no server call offline.
  Attachments are read from the encrypted store; temporary plain copies follow
  the existing attachment rules. The coder sees what they collected, so no PII
  redaction applies offline.
- **NQA and Social Autopsy** follow the rule of
  [Field Data Collection](field-data-collection.md): disabled in standalone mode;
  for an enrolled account they follow the project (owner reconfirmed
  2026-11-13, `digitva-9cll.22.4`; built `digitva-p8uj`). `/me/access` names
  the project's switches in `self_coding.offline_coding`
  (`narrative_qa_enabled`, `social_autopsy_enabled`). Where NQA is on, the
  phone shows the online NQA panel in the narrative category, which it blocks
  until the NQA is saved, and refuses the final without it, as online. The
  NQA is kept in the encrypted account store, bound to the answers it
  assessed, and sent inside the final's `offline_coding` object. The import
  saves it as the coder's NQA on the case and refuses a final whose required
  NQA or Social Autopsy is missing
  ([Offline API Contract](offline-api-contract.md) section 17); the refused
  coding stays on the phone until the coder completes it. Social Autopsy is
  enforced by the import the same way, but the phone does not ask it yet: the
  bundled display pack's `social_autopsy` category shows the social autopsy
  answers read-only, while the coder's Social Autopsy analysis is still not
  asked offline, so the phone sends no Social Autopsy and the import treats it
  as an older APK.
  An older APK sends neither key and is imported as before.
- **Private note** is kept in the encrypted account store with the case and
  is never synced.

## Public Help proof

The public Help proof uses six synthetic certificates and stores no clinical
record. Its Help page and APIs run on a dedicated same-origin service so
public WHO calls do not occupy clinical Flask request workers. Application
POSTs require CSRF; only the read-only WHO ECT proxy POST is exempt because
ECT cannot attach the token. Release validation must show five parallel
public Process submissions while clinical requests remain responsive.
Input, output, time and access-log limits apply before public release.
The anonymous ICD-11 Help browser links to the demo through public ingress;
only local debug requests on loopback port 8051 target the development ingress
on port 8052.
