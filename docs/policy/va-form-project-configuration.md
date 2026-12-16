---
title: VA Form Project Configuration Policy (extensions, languages, geography)
doc_type: policy
status: draft
owner: engineering
last_updated: 2026-12-16
---

# VA Form Project Configuration Policy

## Purpose

A DigitVA client does not render a questionnaire taken from a workbook. It
renders the **WHO VA 2022 base plus the extensions a project has switched on**,
with every option list supplied from project configuration. This policy fixes
what a project configures, where each option list comes from, and who may see
what.

The registry of WHO field overrides, existing logic adaptations and extension purposes is [DigitVA overrides and extensions](digitva-who-form-overrides.md). The always-on core also keeps typed narrative `Id10476` visible and required alongside optional audio or image.

It governs DigitVA's own clients. ODK Central collection is unaffected: those
forms carry their own choice lists, published with the form.

## Why configuration, not form content

Measured across the live deployment on 2026-09-18:

- The three ICMRVA forms (ND01, ML01, OD01) are **structurally identical** —
  538 questions, same names, same order — and differ *only* in the choice lists
  for `Site`, `survey_state` and the language questions.
- Each site's form offers just that site's languages: ND01 english + hindi,
  ML01 english + khasi, OD01 english + odia. Each form's `Site` has exactly one
  choice, because a site's form is locked to its site.
- The generic WHO workbook ships placeholder choices (`Language 2`,
  `Language 3`) which must never reach an interviewer.

So an option list describes a deployment, not a questionnaire. Baking one into
an instrument — or into the engine, as `DIGITVA_NARRATION_LANGUAGES` currently
is — is wrong for every deployment but one.

## What a project configures

### 1. Extensions

The WHO base is a subset; everything else is a layer on top. A project records
which layers it collects:

The column says **what the layer contributes**, which is not always a question
an interviewer answers. Two layers contribute no instrument questions at all,
and the table used to list ODK field names for them as though they did — which
invited someone to author server-injected context as questions and entangle app
identifiers with ODK ones. Corrected 2026-09-20 (`digitva-c48`).

| Extension | What it contributes |
|---|---|
| `digitva_core` (always on) | Questions: `unique_id`, `Site`, `comment`, `consent_mode`, `custom_medical_certificate_upload`, `interview_outcome` (last question, own section `digitva_outcome`; completed / partially_completed / refused / respondent_unavailable; the server sets `refused` when `Id10013` = no and `completed` when the form is valid, otherwise the interviewer's pick; `digitva-vzk.2`, see [Web Intake Policy](web-intake.md), "The `interview_outcome` question"; ODK forms have no equivalent yet; **web-only and server-side, not carried to the ODK form**, and likewise the visit note `visit_address` / `visit_date` / `visit_remarks`, see "The ODK form is a project output") |
| `social_autopsy` | Questions: the social-autopsy sections (`sa01`–`sa19`, `sa_tu13`–`sa_tu19`, `sas01`–`sas07`) — project setting `social_autopsy_collect_enabled` ("Collect Social Autopsy", 2026-11-26, `digitva-rglh`), not the coder's analysis switch `social_autopsy_enabled`; coder and reviewer analysis need it on (`docs/policy/social-autopsy-analysis.md`) |
| `intake_screen` | **No instrument questions.** A single admin-configured welcome card, from the project setting `web_intake_intake_note`, rendered client-side (`app/templates/va_frontpages/va_intake_form.html`). It deliberately *replaces* ND01's three-item `begin_screen` group (`introduction`, `instructions`, `confirm_inst`) rather than reproducing it (2026-09-19). |
| `geography` | **No instrument questions.** `survey_state`, `survey_district`, `survey_block` and `site_individual_id` are server-injected into the payload after validation (`app/services/web_intake_service.py`) from the death register and the interviewer's organization unit, per decision **O4** — they are never asked. The flag is derived and served but currently has no consumer (`digitva-ybt`). |
| `narration_language` | Questions: `narr_language`, `imagenarr` |
| `death_summary` | Questions: `ds_available`, `ds_count`, `ds_im1..5` — project setting `web_intake_death_summary_enabled`, on by default (2026-09-19) |
| `medical_records` | Questions: `md_available`, `md_count`, `md_im1..30` |
| `abha` | Questions: `abha_number`, `abha_address` (web intake only) |
| `doris_support_whova_2022` (always on) | Questions that fill the DORIS certificate fields the WHO form leaves open (`digitva-hln`), as Annex A of `docs/kb/DORIS/who-va-2022-doris-consistency-proposal.md`: `dob_precision`, `dob_month_year`, `dob_year`, `doris_hours_survived`, `doris_injury_date_known`, `doris_injury_date`, `doris_injury_month_year`, `doris_injury_place`, `doris_injury_legal_war`, `doris_mother_age`, `doris_pregnancy_weeks`, `doris_surgery_performed`, `doris_surgery_when`, `doris_surgery_when_unit`, `doris_surgery_type`, `doris_surgery_reason`, `doris_autopsy_requested`, `doris_autopsy_findings`, all optional (integers take 88 refused / 99 don't know); plus three changes to WHO questions: the birth-weight grams check (`Id10366` constraint 100-9999 g and the `Id10366_confirm` acknowledgement outside 500-6000 g), `Id10308` required, and `Id10340` asked only after a pregnancy event. On for every web project, like `digitva_core`, whatever the COD entry mode (2026-09-29); the certificate prefill still runs only where the DORIS editor is shown. The ODK rows are generated from this extension's own definition (`tooling/who-va-2022/build-odk-doris-rows.mjs`, then `build_odk_doris_rows.py`) into `docs/kb/WHO_VA_2022_Docs/odk-doris-support-rows.md` (and `.xlsx`): A1-A3 agreed for deployment, the rest proposed. |

A project picks layers; it does not pick a whole form. The deployed forms
decompose exactly this way — KEM_VAADU is the base plus `social_autopsy`; the
ICMRVA family adds `intake_screen`, `geography`, `death_summary` and
`medical_records`.

Medical records was folded into `digitva_core` when this table was first
written; the owner has since decided it is its own named extension
(`medical_records`), matching how ND01 actually structures it as a separate
"Medical Documents" group with its own availability gate. It is no longer
part of `digitva_core`.

### 2. Narration languages

The options for `narr_language`: **the language the narrative was recorded in**.
Per-project selection over the system language list (`mas_languages`).

This is case data, not presentation. It reaches the coder and the SmartVA
free-text path, and it is normalized through `map_language_aliases`.

### 3. Display translations

**The language the questionnaire is shown in** — the WHO base's own `language`
question. Bounded by the translations the system actually holds, and
standardized system-wide rather than chosen per project.

**These two are different axes and must never be merged.** An interviewer may
read the form in English while the family speaks Khasi; the case must record
Khasi. That every deployed form happens to offer the same short list for both
is a property of those deployments, not evidence that one field is redundant.

### 4. Geography codes

Standardized in project settings, derived from the project's organization
hierarchy, and linked to form routing. One set of codes serves attribution,
routing and reporting rather than two parallel mechanisms.

**The project's geography codes and the routing codes are the same values.**
`mas_org_unit.unit_code` is free-form and unique per project, so a census code
is stored as the unit code itself: a District unit coded `088` means
`org_district_code = 088` is what routing reads, what a choices sheet offers,
what the picker submits and what reporting groups by. There is no mapping
table, and deliberately no second coding column on the unit — one value, one
reader.

That carries a trap worth stating before someone hits it as a failed import:
**`unit_code` is unique per project, not per level, and census codes are not.**
State `06` and a block numbered `06` in the same project collide. Indian census
state (01–36) and district (1–640) codes do not collide with each other, so
`06` (Haryana) and `088` (Faridabad) are safe as they stand; village and
sub-district codes repeat across parents and will collide. Seeding rule: use a
census code bare where it is unique within the project, and below district
prefix it with the parent (`088_0123`), keeping the bare code out of the unit
code. Unit codes are `^[A-Z0-9_]{1,32}$` — underscore is the separator, hyphens
are rejected by the validator — so prefix with the parent, not the full path,
which would not fit. The authoritative statement of this rule lives in
[organization model policy](organization-model.md).

The legacy `survey_state` / `survey_district` / `survey_block` fields predate
the organization model and are not themselves routing inputs; routing reads
`org_<level_code>_code` (decision O4).

### 5. ICD classification (decided 2026-09-24; `selectable` retired 2026-09-27)

A project declares how its deaths are coded, in
`va_project_master.icd_classification`. Owner decision 8 in
[ICD-10 to ICD-11 Transition](icd10-to-icd11-transition.md); the
`selectable` classification was retired by the digitva-0n3 owner decision in
[DORIS COD Workflow Policy](doris-cod-workflow.md) ("Decided 2026-09-27").

| Value | Coding screen |
|---|---|
| `icd10` (default) | ICD-10 search only; an ICD-11 code is rejected on save. Always `cod_entry_mode='simple'`. |
| `icd11` | ICD-11 search only; an ICD-10 code is rejected on save. Always `cod_entry_mode='doris'`. |

`selectable` (the coder picking ICD-10 or ICD-11 per death with a switch
above the COD fields) is retired: a project is fixed to one classification.
A value saved while a project was still `selectable` keeps rendering in its
own catalogue, by its code shape (`icd_classification_of` /
`classification_of_value`); it is not reinterpreted.

- **The project setting is the only source.** It covers every submission of
  the project, ODK and web forms alike (a web form has no ODK mapping row, so
  before this it always fell back to ICD-10). The per-form column
  `map_project_site_odk.icd_classification` is deprecated: kept in the schema
  so the change can be rolled back, no longer read, written or shown.
- **ICD-11 means DORIS.** Choosing `icd_classification='icd11'` sets
  `cod_entry_mode='doris'`; ICD-10 always means simple entry. Admin derives
  `cod_entry_mode` from the classification and only rejects an explicit,
  contradicting value. See [DORIS COD Workflow Policy](doris-cod-workflow.md)
  ("Project modes").
- **A stored value records its own classification.** COD values are stored as
  `"<CODE> <title>"`, and ICD-10 (`A00.1`) and ICD-11 (`1A00`, `BA00.1`) code
  shapes do not overlap. Anything that reads an already-coded value (the VA
  definition panel, final COD and reviewer screens, recode) takes the
  classification from the code's shape, never from the project's current
  setting, so changing the setting never reinterprets past coding.
- **One classification per save.** A Step 1 save (coder or reviewer) whose
  immediate and antecedent causes are in different classifications is
  rejected.
- **Server-side checks.** Save validation dispatches on the project's fixed
  classification setting. The ICD-11 coding search refuses a project set to
  `icd10`, and the ICD-10 coding search a project set to `icd11`.
- **Changing the setting** is an admin edit on the project (Setup, Basics).
  It affects only new coding; existing values keep their shape.

### 6. Coder recode window (decided 2026-10-20)

`recode_window_minutes`, 1 to 10080, default 1440 (24 hours): how long after a
coder's final COD that coder may reopen it once, and when the case becomes
reviewer-eligible. An admin edit on the project (Setup, Basics); the admin API
refuses a value outside the range and the database CHECK enforces it. TRN01
uses 60. Rules: docs/policy/coding-workflow-state-machine.md ("Recode
Window").

## Exposure

Project configuration is served to clients by the project's own API, read once
at draft creation rather than assembled per request. The organization tree is
served by the organization API, which is the single reader of the tree, its
codes and its active rules.

## Who may fill, and for which unit

- Filling is an **explicit `interviewer` grant**, at project, project-site or
  organization-unit scope. Fillers who never log in are
  `mas_org_unit_worker` rows and are not covered here.
- A unit-scoped interviewer may attribute a case only to units inside their
  granted subtrees.
- A project- or site-scoped interviewer holds no unit of their own and must be
  able to choose any unit in the project. Serving them an empty list, or
  refusing them, is wrong.
- **A unit picker asks for units by role.** The organization API returns the
  union of everything a caller can see unless a role is named, which crosses
  purposes: a user who codes at one facility and interviews at another would
  otherwise be offered the facility they may not interview at. A filling screen
  requests interviewer scope explicitly.
- **When a project has an organization tree, a case must be attributed to a
  unit.** Since the routed unit decides who may code, an unattributed case is
  visible to no coder. A draft that cannot name a live unit must fail at
  submission, loudly, with the draft preserved — never file a death that
  nobody can see.
- A project with no organization tree attributes nothing; `org_unit_id` stays
  NULL by design.

## Translation sources

Owner update 2026-10-19: bootstrap and application startup automatically import
the documented sources below only for locales that have no imported source,
no edited strings and no approval or activation. A versioned code catalog
mirrors this provenance table; runtime code does not parse this document.
This initializes missing draft translations, never re-imports an established
locale, and never substitutes for human approval or activation. Repeated runs
leave protected locales and their versions unchanged; missing/corrupt sources
fail visibly. Imports are serialized across startup processes.

**Decided 2026-09-20: this table records provenance for a human reader; no
code reads it.** Earlier, `app/services/instrument_translation_service.py`
parsed this table and refused any workbook that was not the row named for a
locale. That rule is gone: importing a questionnaire source is a reviewed
one-time activity, not something the importer gates, and any readable
workbook may be imported for any locale (path containment against the
workbook directory and the repository still applies). The reason is that a
re-import was never the way to change a translation already in service — the
admin string editor is — so gating imports on this table bought no safety and
cost the ability to seed or cross-check a language from whatever workbook an
operator actually has in hand. This table still records, for each deployed
language, which one deployed ODK form definition its strings were reviewed
against. The workbooks live in `docs/kb/WHO_VA_2022_Docs/`, inventoried by
that folder's README.

| Language | Locale | Source workbook | Project | ODK form id | Download date | Assigned by |
| --- | --- | --- | --- | --- | --- | --- |
| Hindi | hi | ND01_ICMRVA_WHOVA2022.xlsx | ND01 ICMR VA (the most commonly deployed ICMR form) | ND01_ICMRVA_WHOVA2022 | 2026-09-19 | DigitVA Data Collection owner |
| Tamil | ta | JIPMER_DS_WHOVA2022.xlsx | JIPMER DS | JIPMER_DS_WHOVA2022 | 2026-09-19 | DigitVA Data Collection owner |
| Kannada | kn | KA01_DS_WHOVA2022.xlsx | KA01 DS | KA01_DS_WHOVA2022 | 2026-09-19 | DigitVA Data Collection owner |
| Marathi | mr | KEM_VAADU_WHOVA2022.xlsx | KEM VAADU | KEM_VAADU_WHOVA2022 | 2026-09-19 | DigitVA Data Collection owner |
| Malayalam | ml | KL01_DS_WHOVA2022.xlsx | KL01 DS | KL01_DS_WHOVA2022 | 2026-09-19 | DigitVA Data Collection owner |
| Khasi | kha | ML01_ICMRVA_WHOVA2022.xlsx | ML01 ICMR VA | ML01_ICMRVA_WHOVA2022 | 2026-09-19 | DigitVA Data Collection owner |
| Odia | or | OD01_ICMRVA_WHOVA2022.xlsx | OD01 ICMR VA | OD01_ICMRVA_WHOVA2022 | 2026-09-19 | DigitVA Data Collection owner |
| Bangla | bn | TR01_DS_WHOVA2022.xlsx | TR01 DS | TR01_DS_WHOVA2022 | 2026-09-19 | DigitVA Data Collection owner |
| French | fr | 2022whova_xls_form_for_odk_multilingual.xlsx | WHO multilingual form V2.0 | va_who_2022 | 2026-09-19 | DigitVA Data Collection owner |
| Portuguese | pt | 2022whova_xls_form_for_odk_multilingual.xlsx | WHO multilingual form V2.0 | va_who_2022 | 2026-09-19 | DigitVA Data Collection owner |
| Arabic | ar | 2022whova_xls_form_for_odk_multilingual.xlsx | WHO multilingual form V2.0 | va_who_2022 | 2026-09-19 | DigitVA Data Collection owner |
| Swahili | sw | 2022whova_xls_form_for_odk_multilingual.xlsx | WHO multilingual form V2.0 | va_who_2022 | 2026-09-19 | DigitVA Data Collection owner |
| Spanish | es | 2022whova_xls_form_for_odk_multilingual.xlsx | WHO multilingual form V2.0 | va_who_2022 | 2026-09-19 | DigitVA Data Collection owner |

Cross-check workbooks carry the same language but are *not* its source. By
convention they are read only with `--cross-check`, which reports differences
and writes nothing — a convention now, not an enforced rule: since 2026-09-20
the importer accepts any readable workbook for any locale, so importing one of
these as a source is possible and simply unwise. The pairs: Hindi against `RJ01_ICMRVA_WHOVA2022.xlsx` (structurally identical to ND01; one Hindi string differs), `KA01_DS_WHOVA2022.xlsx` and `KEM_VAADU_WHOVA2022.xlsx`,
Tamil against `PY01_ICMRVA_WHOVA2022.xlsx`, Marathi against
`KA01_DS_WHOVA2022.xlsx`. The curated reference form
`whova2022_xls_form_for_odk.xlsx` (V1.1) carries French on its choices sheet
only; the WHO multilingual form V2.0 (`2022whova_xls_form_for_odk_multilingual.xlsx`,
form version `2026081401`) carries the same 479 question names with full
French, Portuguese, Arabic, Swahili and Spanish labels and hints, and is the
source for those five. It is a translation source only; the reference form's
own move from V1.1 to V2.0 is decided separately, below. WHO's November 2026
release (`WHOVA2022_XLS_form_for_ODK_nov2026.xlsx`, `2026111301`) has
identical translations, so the five locales keep this source.

### The curated reference form moves to V2.0, English only

Decided 2026-09-20 by the owner (`digitva-13x`), and **final**: the two
deviations below are accepted platform behaviour, not a holding position
awaiting WHO. They are revisited only if WHO publishes a correction, and
`tooling/who-va-2022/check-id10304a-relevance.py` is what tells you a new
release changed either one. The reference form becomes
`2022whova_xls_form_for_odk_multilingual.xlsx` (V2.0, `2026081401`), rebuilt
through `app/services/xlsform_instrument_builder.py`, with three decisions
fixed here because each was a judgement call rather than a mechanical
consequence.

**The instrument carries English only. Every other language comes from the
translation engine.** A rebuild from V2.0 would otherwise write WHO's French,
Portuguese, Arabic, Swahili and Spanish into the instrument itself, a second
copy of text `map_instrument_translations` already serves — and serves better.
Those five locales were imported from this same workbook, are approved and
active, and `applyTranslations` (`app/static/js/intake/translations.js`)
writes the payload over the bundle, so the database copy already wins wherever
it has a key. Measured before deciding: the shipped instrument's inline French
covers 144 choice labels, the engine covers 260 of them plus 476 question
labels and 207 hints, and of the 142 keys in both, 53 differ — with the engine
holding the newer V2.0 text. The inline copy is therefore stale, narrower, and
shadowed. The two keys only it carries, `select_32/parent` ("Parent") and
`select_501/stridor` ("Stridor"), are spelled identically in English, which is
why the equal-to-English rule dropped them at import; falling back to English
shows the same word. One cost, accepted: if a translation request fails, a
French interviewer now sees English rather than French for those 144 choice
labels. Every other locale already behaves that way, so this makes French
consistent rather than adding a weakness.

**`Id10304_a` keeps V1.1's relevance**, `selected(${Id10304},'yes')`, as a
recorded `DEVIATION` (retired, see below). V2.0's rule is unsatisfiable and would silently drop the
question. See `docs/kb/WHO_VA_2022_Docs/id10304a-v2-relevance-defect.md` and
[SwissTPH/WHO-VA#94](https://github.com/SwissTPH/WHO-VA/issues/94).

**`Id10230` keeps `agegroup` `C_A`**, also as a `DEVIATION` (retired, see below). V2.0 narrows it to
`a` — adult-only, and the only lowercase value among 508. The restriction is
clinically arguable (the question's guidance names "the elderly and in
diabetics"), but it was applied to one cell and nowhere else: the question's
own relevance still reads `selected(${isChild}, '1') or selected(${isAdult},
'1')`, its five follow-up rows (`Id10231`, `Id10232_units`, `Id10232_a`,
`Id10232_b`, `Id10232`) are all still `C_A`, and the sibling `Id10227` is
`C_A` with identical relevance. The owner chose the wider value deliberately:
asking a child one more question costs a question, while not asking loses the
observation irrecoverably. Reported to WHO as
[SwissTPH/WHO-VA#95](https://github.com/SwissTPH/WHO-VA/issues/95). WHO
replied 2026-09-21 that `agegroup` is an internal marker that filters no
question and has no effect on the flow, confirming the value is inert on both
sides. The `C_A` deviation is therefore harmless either way; it is kept only
because it records the value the question's own relevance implies.

`Id10191`'s `agegroup` correction (`N` to `C_A`, resolving V1.1's own
contradiction with `${isNeonatal} != '1'`) is accepted, as are V2.0's fifteen
English label and hint changes — which include two more V1.1 self-corrections,
the `Id10167_units` hint naming the wrong symptom and the `age_group` hint
leaving twelve-year-olds in no age band.

### The reference form moves to WHO 2026111301 (`digitva-lakv`)

Decided 2026-12-09 by the owner. WHO's November 2026 release,
`WHOVA2022_XLS_form_for_ODK_nov2026.xlsx` (same form id `va_who_2022`, same
title, version `2026111301`), becomes the curated reference form. It is vendored as
`vendor/who-va-2022/WHOVA2022_XLS_form_for_ODK_nov2026.xlsx` and rebuilt the
same way, English only. Against `2026081401` it changes four survey rows and
nothing else (no choices, no translations):

- **`Id10304`** ("sharp abdominal pain in the first 3 months of pregnancy")
  now has the relevance `selected(${Id10334},'yes') or selected(${Id10305},'yes')`:
  asked when she was pregnant at death or had an abortion or miscarriage in
  the 6 weeks before. The old rule (on `Id10314`, `Id10306`, `Id10308`,
  `Id10310`, `Id10313`, and not `Id10077_a` = `less`) never asked it of a
  woman who died pregnant, the main ruptured-ectopic case. **Adopted as WHO
  wrote it**, with no DigitVA deviation.
- **`Id10304_a`** returns to `selected(${Id10304},'yes')`, WHO's fix for #94.
- **`Id10230`** returns to `agegroup` `C_A`, WHO's fix for #95.
- `Id10077_a`'s type loses a doubled space.

The two `digitva-13x` deviations above (`Id10304_a`, `Id10230`) are
therefore **retired**: WHO now ships the values DigitVA kept, and they leave
`resource/who_va_2022_deviations.json`. The rest of the 13x decision
(English only, the `Id10191` and English-text changes) stands.

Effect on data: answers are judged by the rules of the form version they
were filled on. A draft or submission on a `2026081401-*` composed version
keeps the old `Id10304` rule (the server strips and validates by that
version's stored rules), and the new rule applies from `2026111301-*`. So
`Id10304` is version-dependent in analysis: across the change it moves from
post-delivery deaths to deaths during pregnancy or after an abortion. ODK
site forms keep the old rule until each site's form is republished; that is
a separate owner decision.

### Packed cells: a workbook cell carrying English and the translation together

A source workbook sometimes puts the English reference text and the target
language in one cell rather than two columns. `split_packed` (in
`app/services/instrument_translation_service.py`) recognises three
conventions, all seen in the documented source workbooks above:

- **newline-separated** — `"VA interviewer\nवीए साक्षात्कारकर्ता"` (a label or
  hint column).
- **`" / "`-separated** — `"Minutes / मिनट"` (choice labels, e.g. `sa_tu` in
  ND01).
- **`English (Translation)` parenthetical** — `"Hindi (हिन्दी)"` (the
  narration `language` choice list).

An English half is dropped only when it matches the reference English
**exactly** (whitespace runs collapsed for that comparison only — a workbook's
stray double space does not defeat an otherwise-exact match, but the kept
text is never rewritten). A cell that does not match one of these three
shapes exactly is stored whole, not guessed at: a translation that happens to
start or end with an English word must never be truncated.

A cell that **interleaves** the two languages line by line — ND01's `sa05`
hint alternates an English bullet with its `*`-prefixed Hindi counterpart —
has no single boundary to cut at; it is not a prefix, a suffix, or a two-part
separator. When every line of the reference English shows up verbatim among
the cell's lines in this shape, it is treated as not splittable at all and
the item is left untranslated, rather than stored as a mixed English/Hindi
blob.

**A result equal to the reference English is not a translation.** Whether a
cell was never packed (some ND01 group labels, e.g. `socialautopsy`, are
simply left as English in both columns) or was packed but not cleanly
splittable (the `sa05` case above), if the text that would be stored is
identical to the reference English, the item is treated as untranslated so
English fallback applies — which renders the same thing — and so coverage
reports the truth instead of counting an unfinished translation as done.
This equality check lives in `import_translations`, the caller that already
holds the reference text and is deciding set membership for "translated";
`split_packed` only performs the mechanical unpacking and has no opinion on
what counts as a translation.

**Operator note: re-importing corrects this, but only on request.** Rows
already imported before this fix carry whatever `split_packed` produced at
the time — English text, English-plus-translation, or a mixed blob — with
`source = imported`. Re-running the import for that language rewrites every
`imported` row with the corrected split (an administrator's `edited` row is
never touched — see below). A language is only corrected when someone
re-imports it; this is not applied retroactively in the background.

### DigitVA layers in the ND01 form

The ICMR deployment form (`ND01_ICMRVA_WHOVA2022.xlsx`, the version used
most commonly, 2026-09-19) carries the WHO instrument plus every DigitVA
layer the option contract names, as deployed structure with English and
Hindi text, 96 names beyond the WHO reference:

| Layer (`enabled_extensions`) | ND01 structure |
| --- | --- |
| `intake_screen` | `begin_screen`: `introduction`, `instructions` (with Hindi variants), `confirm_inst` |
| `geography` | `Site`, `survey_state`, `survey_district`, `survey_block`, `unique_id`, `site_individual_id` |
| `narration_language` | `narr_language`; narration capture `Id10476_audio` (audio) and `imagenarr` (image) |
| `social_autopsy` | `socialautopsy` group: `socioeconomic` (`sa01` to `sa06_a`), `reachinghealthcare` (`sa07` to `sa12`), `eventchronology` (`sa13` to `sa19` with `sa_tu*` time units) |
| `death_summary` | `death_summary` "Death Certificate (Images)": `ds_available`, `ds_count`, `ds_im1` to `ds_im5` |
| `medical_records` | `md_records`: `md_available`, `md_count`, `md_im1` to `md_im30` |
| `equity` | not in ND01: DigitVA addition (owner 2026-10-27), `residence_type` after `Id10055`; project switch `web_intake_equity_enabled` |

These are the structural reference for those layers when they are built
(decisions E7 and E8: overlay from a deployed form, never invented). The
importer reports them as "unknown in workbook" against the WHO reference
today, which is expected. The `abha` layer is not in ND01.

Medical records was recorded above as "not yet a named extension"; the owner
has since decided it is one (`medical_records`), matching ND01's own
`md_records` group and gate question. The Extensions table reflects this.

#### ND01 comparison verdicts

Building the `ds_available`/`md_available` gates against ND01's deployed
`death_summary` and `md_records` groups surfaced structure this instrument
does not adopt wholesale. Decided, so as not to relitigate:

- **Adopt** ND01's `ds_available` and `md_available` gate questions and their
  relevance (`selected(${ds_available}, 'yes')` / `selected(${md_available},
  'yes')` gating `ds_count` / `md_count`) — this is exactly what WP-A2 builds.
- **Reject** ND01's `Id10002`/`Id10003` calculations: they hard-code one
  district, which is wrong for every deployment but ND01's own.
- ~~**Reject** ND01 dropping the `Id10365` constraint: it is a data-quality
  check, not deployment-specific noise, and stays enforced.~~ **Superseded
  2026-10-06:** the constraint is dropped everywhere; see "`Id10365`'s check
  stays dropped" in "The ODK form is a project output".
- **Reject** touching `Id10476`'s relevance: its reference expression is
  already effectively true until audio capture lands in the attachments
  phase 2 work; ND01's difference here is not a structural gap to close now.

#### Consent mode

Telephonic consent is recorded as a **separate field naming the mode of
consent**, not as a third value on `Id10013`. `Id10013` (`va_consent`) stays
the sole authoritative record that consent was taken, and the `consented`
group's relevance (`selected(${Id10013}, 'yes')`) is unchanged. The new
`consent_mode` question (`digitva_core`, always on) is optional and relevant
only once `Id10013` is `'yes'`. ND01 has no precedent for this field — it
folds the distinction into its own consent choice list instead — so the name
and shape here are DigitVA's own.

Instrument locale codes are a separate axis from `mas_languages` codes (`kha`
here is `khasi` there). Nothing maps between them, and adding a
`mas_languages` row does not add a display language.

### What a translation may change, and what it may not

Structure is pre-built from the curated reference form
`docs/kb/WHO_VA_2022_Docs/whova2022_xls_form_for_odk.xlsx` and is immutable
(decision O1). A translation supplies **only** the text an item is shown with:

| May change | May not change |
| --- | --- |
| A question's `label`, `hint`, `guidance_hint` and `constraint_message` | Which questions exist, their names, order or section |
| A section (group) label | Relevance, constraint or calculation expressions |
| A choice's `label` | Choice *values*, or which choices a list holds |
| | Data types, required flags, appearances |

The importer keys every string to an item the reference already has. A string
for an item the reference lacks is **reported and discarded**, never stored, so
a project workbook that has drifted structurally cannot add a question by the
back door. The strings a workbook lacks are reported the same way.

The editor offers only choice keys present in that same authoritative reference.
Runtime-generated locale options, such as `language/en`, are not new editable
translation keys. Canonical workbook and layer options remain editable under
their existing identifiers; the editor never creates aliases or relaxes the
write validator to accommodate a display-only runtime option.

### The reference also carries the DigitVA layers (decided 2026-09-19)

The DigitVA layer questions (`consent_mode`, `md_available`, `md_im1`..`30`,
`ds_*`, `narr_language`, `abha_*`, and later the social autopsy `sa01`..`sa19`)
exist only in the TypeScript instrument builder
(`vendor/who-va-2022/src/*`), not in the curated WHO workbook. They are still
things a translator must be able to translate, so
`app/services/instrument_translation_service.py` treats the reference as the
WHO workbook **plus** the DigitVA layer entries, read from the committed
`vendor/who-va-2022/src/generated/digitva-layers.reference.json` artifact
(built by `tooling/who-va-2022/build-layer-reference.mjs`). Python never
authors this file or duplicates the layer definitions; it only reads the
artifact's English strings and, per item, which extension(s) it belongs to
(an item may belong to more than one, e.g. `digitva_documents` names both
`death_summary` and `medical_records`).

The WHO base and the DigitVA layers are disjoint namespaces today. If a layer
entry's `(item_kind, item_key, field)` ever collided with a WHO base item, the
merge **raises** rather than letting one silently shadow the other — a
collision is a bug in one of the two sources, never something to paper over.
A layer item is translated, exported to XLIFF and edited exactly like a
workbook item, and round-trips through the same resource-id scheme
(`resource_id`/`parse_resource_id`).

The translation editor filters missing question labels, missing choice options,
missing notes (hints, guidance and constraint messages), or any missing string.
Absent, blank and unaccepted machine-draft text counts as missing.
The editor identifies blank fields separately from machine drafts awaiting
acceptance and names outstanding notes in the question popup. A populated
machine hint remains pending review until an administrator edits or accepts it.
Unsaved text is marked explicitly. Accept applies only to the stored machine
draft; edited text must be saved and cannot be silently discarded by Accept.
Search, missing-string and extension filters combine before pagination. Extension
matching includes nested choice provenance: narration-language options remain
reachable on their base WHO language question. Coverage badges link directly
to that extension's editor view. Filtering is read-only and never imports,
approves, activates or changes a locale's version or saved text.

Headline coverage (shown everywhere) is translated / all translatable
reference items — question labels, hints, guidance hints and choice labels
together, WHO base and DigitVA layers alike, computed live from the reference
rather than hardcoded. A label breakdown is reported alongside it: translated
/ all question labels, base and layer together (not base-only — layer
question labels count once an extension makes them translatable). Layer
coverage is reported the same two ways per extension
(`{extension: translated/total}` for items, `{extension: label_translated/
label_total}` for the label breakdown). Coverage decides nothing about
serving (see the next section); it is informational at every level.

**Constraint messages and guidance notes (digitva-8go.1).** `constraint_message`
(the text an interviewer sees when an answer fails its constraint) is a
translatable field. Its English comes from the *built instrument*, not the
workbook column, because the build overrides a few: `Id10007`, `Id10010`,
`Id10023_a` and `Id10023_b` carry a message the workbook lacks, and `Id10365`
has a workbook message the build drops (so it is not translatable -- the form
never shows it). That is 89 messages. Layer questions' own messages (for
example `md_count`'s "Enter a number from 0 to 30") are generated in the
TypeScript layers and are **not yet** in the reference; they are a follow-up.
The headline figure was kept stable: it excludes constraint messages (guidance
notes were already in it and stay), so adding them moved no locale's headline.
Guidance notes and constraint messages are reported together on a separate
**notes** line (`translated_notes / reference_notes`, `notes_coverage`), on the
panel, the import report, the CLI and `locale_status`. Guidance therefore
appears in both the headline and the notes line.

### Activation is explicit, not gated on coverage (decided 2026-09-19)

*"Whatever the translation in the tool is the translation; it may be a single
language or two languages."* The serving payload already falls back to
English **per string** (an item absent from the payload renders in English;
see "Where no translation exists the form shows English" in
[VA Web Form Options Contract](va-web-form-options.md)), so a whole-locale
coverage percentage was never a fact about whether the language could be
served safely — it only measured how much of it was done. A locale is served
once an administrator **approves and then activates** it (see "Approval
before activation" below — activation alone stopped being sufficient on
2026-09-20); there is still no coverage threshold to pass, and the `--force` flag/`force=`
parameter that existed only to bypass that threshold have been removed from
the importer, `set_locale_active`, the CLI, the admin API and the panel.
Coverage (base and per-extension) stays **computed and reported** everywhere
it was before — `locale_status`, `ImportReport`, the CLI `status` command, the
admin panel — it simply decides nothing.

The version on `mas_instrument_locales` is bumped by every import and every
edit; every submission records the locale and the version it was filled in
(`intake_locale`, `intake_translation_version`), so what the respondent saw
stays reconstructible.

Importing a source workbook for each language is an **operator step**, not
a migration: `flask instrument-translations import <instrument_code> <locale>
<workbook>` per language on a new install, or the Instrument Translations admin
panel. Migrations import no application code and must not read reference
workbooks.

### Choice-code convention (decided 2026-09-19)

A question **DigitVA authors itself** saves semantic choice codes — `yes`,
`no`, `ref`, `in_person`, `telephonic` and the like — because there is no
existing decode path to protect and a semantic code is what the next person
reading `map_instrument_translations` or an export expects. A question
**mirrored from a deployed form** (an overlay layer built from ND01 or another
project's workbook, decisions E7/E8) keeps that form's own codes verbatim,
because fidelity to a working instrument outranks our own naming consistency
— changing a mirrored code would fork the decode path a live deployment
already depends on.

ND01's `sas01`–`sas07` social-autopsy ordinals (`"1"`..`"8"`, not a semantic
code) are the deliberate outlier against *both* conventions above, kept under
the second clause: `mas_choice_mappings` already carries live ND01-ordinal
rows for `sa01` against form type `WHO_2022_VA_SOCIAL`, and
`submission_analytics_mv.py:371-374` projects `sa01`..`sa19` raw into the
COD-snapshot CSV export. Renumbering them to a semantic scheme would fork that
already-live decode path for no gain; when the social autopsy layer
(`sa01`..`sa19`) is built, its choice values follow ND01's ordinals, not
DigitVA's own convention.

### Interchange format (decided 2026-09-19)

**XLIFF 2.0 is the standard exchange for a language's strings.** A translator
works in a CAT tool, not in this application's editor and not in a spreadsheet,
so a language is handed out and taken back as an XLIFF 2.0 document
(`urn:oasis:names:tc:xliff:document:2.0`, `version="2.0"`, `srcLang="en"`,
`trgLang` the locale). The seeding path is unchanged in shape: a language still
*begins* with a workbook import, and XLIFF exchanges the strings of a language
that already exists. Which workbook is a human decision recorded in the table
above, not a rule the importer enforces (see "Translation sources").

**Resource ids.** One canonical id per stored string, used wherever XLIFF is
concerned and nowhere translated into something else:

| Stored item | `<unit id>` |
| --- | --- |
| A question's (or group's) label, hint, guidance note or constraint message | `question.<name>.label` / `.hint` / `.guidance_hint` / `.constraint_message` |
| A choice's label | `choice.<list_name>.<choice_name>.label` |

The id is parsed back by splitting on dots, so **no name may contain a dot**.
None in the curated reference form does (checked over all 1,292 reference
strings), and XLSForm names are conventionally `[A-Za-z0-9_-]`; a name that did
would raise rather than produce an id two items could share.

**What an export says.** One `<unit>` per *reference* item, not per stored
string, so a translator sees the work that is left. `<source>` is the English
reference text; `<target>` is the stored translation. The segment state records
where the string came from: `translated` for an `imported` row, `reviewed` for
an `edited` one, and `initial` with an empty `<target>` where nothing is
stored — which is the form falling back to English, said in the exchange
format. A `<note category="reference">` carries the enclosing section title, or
the choice's list name, so a translator knows what they are looking at.

**What an import may and may not do.** The same rule as the workbook importer:

| May | May not |
| --- | --- |
| Set the text of any item the reference form already has | Create an item, a question, a choice or a locale |
| Mark what it writes `imported` (a bulk hand-back) or `edited` (reviewed) | Change coverage or the version scheme, or activate/deactivate a locale |
| Leave an `edited` row standing when marked `imported` | Delete a string: an empty `<target>` leaves what is stored alone |

A unit whose id is not a reference item is **reported and skipped**, exactly as
an unknown workbook string is. A target longer than
`MAX_TRANSLATION_TEXT_CHARS` is reported and skipped rather than truncated, so
one bad segment does not cost a translator the rest of the file. The locale's
version is bumped once, and only if at least one row changed. A document with a
DOCTYPE is refused before it is parsed, and so is one whose `version`,
namespace, `srcLang` or `trgLang` is not the one asked for.

CLI: `flask instrument-translations export-xliff` / `import-xliff`. Admin:
`GET`/`POST /admin/api/instrument-translations/<instrument_code>/<locale>/xliff`,
admin-only, CSRF on the upload, 5 MB cap. The export (`GET`) is also open to a
translator for their own language ([Translator Access](translator-access.md)).

### Approval before activation (decided 2026-09-20)

**A locale must not be served to interviewers unless a human has approved it,
and that approval must be recorded.** `mas_instrument_locales.lifecycle_state`
moves through three states:

*Amended 2026-12-12:* a translator allocated the language may approve it, move
it between `draft`/`in_review`/`approved`, and activate it, with no separate admin
sign-off (deactivating an active locale remains admin only); the approval records
the translator in `approved_by_user_id`. See
[Translator Access](translator-access.md).

*Amended 2026-09-21 (`digitva-mxn`):* an `in_review` locale may be served in
the web form **only with its English shown beside every string**, and the
interviewer cannot hide that English. It is still never *active*, and the
invariants below are unchanged. See "English alongside the translation" in
[VA Web Form Options Contract](va-web-form-options.md).

| State | Meaning |
| --- | --- |
| `draft` | Every locale starts here, including a freshly imported one. |
| `in_review` | A human is looking at it. |
| `approved` | A human has reviewed it and it may be activated. |

Two invariants hold at every point, enforced in
`instrument_translation_service.set_locale_active` /
`set_locale_lifecycle_state` **and** by the database CHECK constraint
`ck_mas_instrument_locales_active_requires_approved` on
`mas_instrument_locales` (belt-and-suspenders, both deliberate — the service
gives a named, actionable error; the constraint is the backstop if some other
code path ever writes the row directly):

1. **Only an `approved` locale may be activated.** Activating a `draft` or
   `in_review` locale is refused, naming the locale and its current state.
2. **A locale may not leave `approved` while it is still active.** Moving an
   active, approved locale to `draft` or `in_review` is refused with a
   message to deactivate first — this keeps the CHECK constraint always
   satisfiable; there is never a moment where an active row could fail it.

Entering `approved` records who approved it and when
(`approved_by_user_id`, `approved_at`); leaving `approved` (to `draft` or
`in_review`) clears both back to `NULL` — an approval record must not survive
a locale being sent back for more work.

**Coverage still decides nothing** (2026-09-19 decision stands): a locale's
survey-label or per-extension coverage percentage is not consulted by either
the lifecycle transition or the activation check. This is a *human* approval
gate, not an automated quality gate — an administrator may approve a locale
at any coverage level, and the reverse (declining to approve a
high-coverage locale) is equally their call.

**Why now (2026-09-20):** importing a questionnaire source stopped requiring
a documented source workbook (see "Translation sources" above) the same day
this was decided — any readable workbook may now be imported for any locale.
That widened who can get a locale into the servable state; this narrows who
can put it in front of an interviewer, by requiring an explicit, recorded
human sign-off in between.

**Operator note:** this lifecycle was added by a migration that deactivates
every existing locale (`lifecycle_state` backfilled to `in_review`,
`is_active` forced to `false` — there is no history to infer an "approved"
state from). See "Instrument Translations Panel" in
[Admin & Setup](../current-state/admin-and-setup.md) for the operator
checklist and the estimated translation work remaining per locale.

### Machine-translated strings are not served (decided 2026-09-20)

`map_instrument_translations.source` carries a third value alongside
`imported` (workbook-sourced) and `edited` (an administrator's correction):
`machine` -- a string an LLM drafted, not a speaker, awaiting human review.
Migration `b6d2f4a9c1e7` seeded 214 such rows for twelve locales as
`imported`, the same value a workbook-sourced string carries, which meant
approving a locale (per-locale, not per-row) blessed both at once. Migration
`c1a4b6e8d3f2` relabels exactly those seeded rows `machine`, matching on
locale, item, field **and text** so a row an administrator already corrected
or that no longer matches the literal seeded is left untouched.

**Precedence, highest first: `edited` > `imported` (workbook) > `machine`.**
A re-import (`import_translations`) and a bulk XLIFF hand-back
(`import_xliff`) both overwrite `imported` and `machine` rows alike and never
touch an `edited` one -- a real workbook or a reviewed hand-back beats a
machine draft exactly as it beats a stale workbook import.

**In XLIFF a `machine` row is `initial`, not `translated`.** It exports with
`state="initial"` and `subState="digitva:machine"`, carrying its draft in
`<target>` so a translator corrects rather than retypes -- which is what
`initial` with a non-empty target means in XLIFF 2.0 and is ordinary
machine-pretranslation practice. Labelling it `translated`, as the export
briefly did, showed a CAT tool finished work and invited the reviewer to skip
the one thing that most needed looking at. A `source` value this module has no
mapping for exports as `initial` too: understating progress makes a reviewer
look, overstating it does the opposite.

**Known caveat.** A machine draft exported and handed back *untouched* with
`--as imported` becomes an `imported` row and is served, because the importer
judges the hand-back, not each segment's state. That is the same trust the
`--as` flag always carried -- the administrator asserts a translator handled
the file -- but with machine drafts in play it is now a way for unreviewed text
to become servable without anyone reading it. Use `--as edited` only for a file
a reviewer genuinely worked through, and prefer the panel's per-string
**Accept** for drafts.

A `machine` row stays visible and editable in the admin string editor (the
panel marks it distinctly) and is included in `list_strings`, but:

* `export_translations` -- the one delivery contract every frontend reads --
  **excludes** it. The served payload simply omits that item, the identical
  shape an untranslated string already has, so the client's existing
  per-string English fallback (see "Purpose" above) covers it with no new
  mechanism.
* Coverage (`locale_status`, and per-extension coverage on an import report)
  **does not count** a `machine` row as translated, so a locale is never
  reported complete on strings it is not actually serving.

An administrator reviews a `machine` string in the panel and either edits its
text (`update_string`, which sets `edited` as it always has) or, if it reads
correctly as-is, clicks **Accept** (`accept_machine_translation`), which
promotes `machine` straight to `edited` without retyping. Either action makes
the string servable on the locale's next version bump.

**Seeded on a fresh install too (decided 2026-09-20, digitva-dms).**
`b6d2f4a9c1e7` only inserts its 214 strings where a locale row already
exists, so a brand-new database got none of them (an operator creates locale
rows later, by importing a workbook). Migration `7134cb5dc7b6` creates the
twelve locale rows (`draft`, inactive) when absent and inserts the same 214
strings as `machine` from the start, reading them from the checked-in
`resource/digitva_layer_translations_2026_09_20.csv` rather than pasting the
literal a third time (`b6d2f4a9c1e7` and `c1a4b6e8d3f2` are applied and must
not be edited, so they keep their own copies).
`tests/migrations/test_seed_layer_translations_on_fresh_install.py` checks
the CSV against both byte-for-byte. A later operator workbook import still
finds and fills in the locale row this migration created, exactly as before.

**Hindi drafts of constraint messages and guidance (digitva-8go.1).** Migration
`e9h3k6p2s8v4` seeds a Hindi draft of all 89 constraint messages and 340
guidance notes (429 strings) as `machine`, from the checked-in
`resource/instrument_notes_hi_2026_10_06.csv`, by the same mechanism as
`7134cb5dc7b6`: none is served or counted until a speaker accepts or edits it.
No schema change was needed (`field` has no CHECK). **Only Hindi is drafted;
every other locale still falls back to English for these strings** and needs
its own drafts. The English-to-Hindi drafting was LLM work and is explicitly
unreviewed. `MAX_TRANSLATION_TEXT_CHARS` was raised from 4000 to 16000 because
the longest guidance note is about 6,400 characters in English.

### Azure machine drafts for missing questionnaire strings (decided 2026-10-24, `digitva-m2ve`)

The owner extended the UI-string machine drafting (`docs/policy/ui-strings.md`,
"Machine candidates") to the questionnaire. An administrator can ask for the
strings a language lacks to be drafted by Azure Translator, then review them.

- **What is drafted:** every reference item (question labels, hints, guidance
  notes, constraint messages, choice labels, DigitVA hints and messages --
  whatever `reference_items` covers) of a locale that has **no row at all** in
  `map_instrument_translations` and **no pending suggestion**
  (`map_instrument_translation_suggestions`) for that locale. A row of any
  source, an empty-English item, or a pending suggestion is left alone.
- **Where it is stored:** as `source='machine'` rows in
  `map_instrument_translations`, the storage the section above already defines
  (not served, not counted, shown as "Machine draft awaiting acceptance",
  promoted by Accept or Edit). A suggestion needs a project and a suggesting
  user, so the suggestion queue does not fit; no new table and no migration.
  Insert only (`ON CONFLICT DO NOTHING`): it never updates a row, and it does
  not bump the locale version because nothing it writes is served.
- **What is sent:** the English questionnaire text only, never case or user
  data. `${...}`, `{name}` and markup tags are shielded from translation.
- **Checks:** a draft is dropped, and counted as rejected, if it fails
  `validate_translation_text` or its `${...}` references, `{...}` placeholders
  or markup tags differ from the English.
- **Languages (revised 2026-10-24, `digitva-9lsd`):** the machine list is the
  *set-up locales that Azure Translator supports*, not the fixed UI-string set.
  Our locale code maps to Azure's through `AZURE_CODES` in
  `app/services/instrument_translation_machine_job.py` (`as bn gu hi kn ml mr
  ne or pa sd ta te ur`; a region suffix is ignored; Khasi `kha` is
  unsupported). The Machine drafts card and the editor's "Draft missing with
  Azure" button list only locales that are both set up and supported. A locale
  named explicitly that is not supported is refused.
- **Add a language:** an administrator enters a locale code (two or three
  lowercase letters, optionally `-XX` region, as the XLSForm/ODK language
  columns write it; `en` and existing codes refused) and a language name on the
  Instrument Translations page. It is created through `_get_or_create_locale`
  as `draft`, inactive, version 0 -- approval and activation stay manual
  (2026-09-20). Drafting is queued at once when Azure supports the language;
  otherwise the page says machine drafting is not available (translate by hand
  or XLIFF). Admin only, CSRF; the log line carries the actor id and locale code.
- **Who:** admin only, from a button on the Instrument Translations page or
  `flask instrument-translations machine-translate [--locale] [--dry-run] [--limit]`.
  One run at a time (Redis lock); the last run's per-language counts (created,
  rejected, skipped, errors) are shown on the page. `--dry-run` calls no
  provider. Without the Azure settings the page and command say so and refuse.
- **Caution shown in the UI:** "Machine drafts of medical terms must be checked
  by a clinician-translator before accepting."
- **Batching and pacing:** requests of at most 100 texts and 10,000 characters,
  paced to `AZURE_TRANSLATOR_CHARS_PER_MINUTE` (default 30,000, under the F0
  limit); 429/503 wait `Retry-After` (else 60 s), five retries (the shared client).
- **Resumable:** drafts are committed after each request, so a language that
  fails part-way keeps what it drafted (counts `created` plus `errors=1` and the
  message) and a rerun drafts only what is still missing.

### Machine providers for questionnaire drafts (decided 2026-12-12)

Drafting may use Google Vertex AI (`MACHINE_TRANSLATION_PROVIDER=vertex` or
`--provider vertex`) or Anthropic Claude (`MACHINE_TRANSLATION_PROVIDER=anthropic`
or `--provider anthropic`) instead of Azure Translator. Both context-capable
providers receive context with each string: the group, the question's own
English wording (plus existing human-translated parent question wording when
available), bounded glossary entries, and, for an answer option, the questions
that use its list and the sibling options, so a word is translated in its sense
(a household "head"). Azure stays the default and cannot use context. Same rules
for all three: English text and English context (plus static human-translated
parent labels) only, never user data; drafts are `source='machine'`, insert
only, never served until accepted; medical terms need a clinician-translator
check. See "Machine providers" in `docs/policy/ui-strings.md`.

### Carrying translations across servers (decided 2026-10-24, `digitva-3b65`)

Questionnaire translations made on staging (machine drafts included) must
survive the production cutover. `flask translations dump` writes every
`map_instrument_translations` row, with the `mas_instrument_locales` metadata
needed to load it, to a versioned JSON file (`"format": "digitva-translations"`,
`"version": 1`); `flask translations load <file> [--dry-run]` inserts it.

- **Insert only, idempotent.** A row is skipped when the target already has a
  row for that (instrument, locale, item kind, item key, field) of any source.
  Nothing is updated or deleted. An item the target's reference form lacks is
  skipped and counted.
- **Authors by email.** `updated_by` is dumped as the user's email and mapped
  back by email; an unknown email loads as no author and is counted.
- **Missing locale.** A locale the target lacks is created as the normal import
  does (`draft`, inactive, version 0). Approval and activation are never carried
  over: they stay explicit administrative actions on the target.
- **Served rows bump the version.** Loading any non-`machine` row into a locale
  raises that locale's `version` by one, once per run, as an accept or edit
  does, so web and phones refresh. A run that loads only machine drafts does not.
- **Not carried:** the suggestion queue (`map_instrument_translation_suggestions`)
  is project-scoped review workflow, not translation content.

### A bulk re-import demotes an approved locale, after warning (decided 2026-09-20)

**Re-importing into a locale an administrator already approved returns it to
`in_review` -- but never silently.** The approval gate above holds for a
locale nobody has approved yet; it did nothing to stop a re-import (a
workbook or an XLIFF hand-back) from silently rewriting every string of a
locale that is already approved and being served, with nobody re-reviewing
the new content (found by audit 2026-09-20, digitva-dqh).

When `import_translations` or `import_xliff` writes into a locale whose
`lifecycle_state` is `approved`:

* `lifecycle_state` returns to `in_review`;
* `approved_by_user_id` and `approved_at` are cleared;
* `is_active` is set `false` (the CHECK constraint requires it once
  `lifecycle_state` is no longer `approved`);
* the import still proceeds -- this is a demotion, not a refusal to import.

`update_string` and the per-string **Accept** action are **not affected**: an
administrator editing or accepting one string *is* the reviewer, the same way
entering `approved` always required a human in the first place.

**Never silently.** The caller must acknowledge the consequence before
anything is written, or the whole call is refused (nothing written, nothing
demoted) with a message naming the locale and what proceeding would do:

| Surface | How it warns |
| --- | --- |
| CLI (`instrument-translations import` / `import-xliff`) | Refused unless `--acknowledge-demotion` is passed. |
| Admin panel | A `confirm()` dialog states the consequence before the request is sent, and `acknowledge_demotion=1` is sent **only** if it was accepted. When the panel's cached locale list does not know the locale is approved (stale, or not yet loaded) no dialog fires and the field is deliberately omitted, so the route refuses and the operator is told -- acknowledging a warning nobody saw would defeat the rule. |
| Route (`POST .../import`, `POST .../xliff`) | Refused unless the multipart payload carries `acknowledge_demotion=1`. |

The demotion and the string writes happen in the same database transaction
the caller commits (or rolls back on any error), so they can never
half-apply: the refusal itself is raised before any row is written -- for the
XLIFF route, after the document is validated as well-formed XLIFF 2.0 for the
right locale, so a malformed or misdirected upload still fails with its own
error rather than the demotion refusal masking it. The import report names
the demotion (`"demoted": true`), so it shows up in CLI output and in the
logged `instrument locale demoted by import` line.

### District review and suggestions (decided 2026-10-06, `digitva-5op`)

**Anyone granted on a project can read its questionnaire translations and
suggest a wording; only an administrator or that project's PI changes one.**

| Who | May |
| --- | --- |
| Any user with an active grant in the project, any role, scope or level | Read, side by side with the English, the questionnaire strings of the locales **the project serves**, in form order, and suggest a wording for one string (proposed text and a reason) |
| An administrator | Accept or reject any pending suggestion |
| The project's `project_pi` | Accept or reject a pending suggestion **made in that project**, for a locale **that project still serves** |
| Everyone else | Nothing: no grant in the project is a 404, as for the people-and-roles page |

* **Read.** The reader sees English and the *served* translation only: a
  `machine` draft is shown as "not yet translated", exactly as it is absent
  from the served payload. A locale is readable when the project's
  `web_intake_available_locales` (NULL: every servable one) offers it and it
  is active or `in_review`; never `draft`, never `en`. Pages are bounded
  (page size clamped server-side).
* **No direct editing by district staff.** A suggestion changes nothing until
  it is accepted. Instrument strings only: the Android app's own interface
  strings (`hi.json`) are not covered.
* **A suggestion records what its author saw.** `seen_text` is the served
  translation (NULL for none) at the time of the suggestion, taken by the
  server, never from the client. One pending suggestion per user and string.
  Length caps: the proposed text `MAX_TRANSLATION_TEXT_CHARS`, the reason 1000
  characters. Rate-limited per user.
* **Accept writes through the one edit path**, `update_string`: the string
  becomes the proposed text with `source = 'edited'`, the key is re-checked
  against the reference form, and the locale's version moves, so the edit
  reaches interviewers like any other. **Accept is refused with 409 when the
  served translation is no longer what the suggester saw**; reject it, or ask
  for a fresh suggestion. Reject leaves the translation untouched. Either
  decision may carry a note (1000 characters) and is final.
* **Translations are instrument-level, not project-level.** A project PI who
  accepts a suggestion changes that string **for every project using that
  locale of the instrument**. The accept screen says so ("changes this
  language for all projects") and this is the reason a PI is limited to
  locales their project serves.
* **The text is checked, on every write through `update_string` and when a
  suggestion is made** (422 `invalid_translation`, naming the problem): every
  `${name}` must be a reference the English text of that string has; markup is
  limited to the tags written exactly as in that English (a guidance note's
  `<span style="color:blue">`); markdown links must be `http://` or
  `https://`; no NUL or other control character except tab, newline and
  carriage return. Workbook and XLIFF imports do not go through this check.
* **A PI cannot accept their own suggestion** (403 `own_suggestion`); an
  administrator can. Rejecting one's own is allowed. A user may hold at most
  50 pending suggestions (409 `too_many_pending`).
* **Audit.** The suggestion row keeps who suggested and when, who decided
  and when, the decision and the note; the accept also logs the usual
  `instrument translation edited` line with the accepting user, and the
  decision line names both users.
* **Pending count, no email.** The administrator's Instrument Translations
  panel and a PI's "Review suggestions" tab show the pending count; nothing
  is sent.

## The ODK form is a project output (decided 2026-10-06, `digitva-aek`)

The same configuration that drives the web form generates the project's ODK
XLSForm, so ODK and web collect the same field names and relevance. The
hand-maintained site workbooks in `docs/kb/WHO_VA_2022_Docs/` are no longer the
way to change a form; they stay as the record of what was deployed.

**Source of truth.** Three static inputs and the project, never the instrument
JSON:

- the WHO reference workbook in the repository,
  `vendor/who-va-2022/WHOVA2022_XLS_form_for_ODK_nov2026.xlsx` (WHO
  `2026111301`, the form the web instrument is rebuilt from, see "The
  reference form moves to WHO 2026111301" above; byte-identical to the copy in
  `docs/kb/WHO_VA_2022_Docs/`, which the Docker image does not ship), English
  columns only. Its other
  languages are ignored: translations come from the database. The two
  deviations are applied (below);
- one row spec per extension: `resource/xlsform_extensions/<extension>.json`,
  generated from the extension's own definition
  (`vendor/who-va-2022/src/digitva-extension.ts`) by
  `tooling/who-va-2022/build-odk-extension-rows.mjs`, so a field's name, type,
  relevance and constraint cannot drift from the web form. The DORIS rows are
  `vendor/who-va-2022/src/generated/odk-doris-support-rows.json`, written by
  `tooling/who-va-2022/build-odk-doris-rows.mjs`. A spec names where each block
  goes (after or before a WHO row, or after a WHO group closes), its rows and
  choices, and the WHO cells it changes (DORIS only). Not generated, because
  they come from the project: `geography` (one cascading
  `org_<level_code>_code` select per level, with the choices rows of the ODK
  choices CSV, `parent_code` filter included) and `intake_screen` (the project's
  welcome note as a note row);
- the project: its languages, narration languages, sites and organization units.

An extension enabled for a project with no spec is **refused** (422, naming
it); a non-WHO questionnaire is refused (409). A form is never emitted
partially. `interview_outcome` and the visit note (`digitva_visit_note`) are
web-only and are not carried to ODK: the outcome is set by the server on
submit, and the visit note is asked only of an identity-less refusal that the
death register prefills. `digitva_core` adds `consent_mode`,
`custom_medical_certificate_upload` (an ODK `file`), and the two rows ODK
sync reads that the web server injects instead: `Site` and `unique_id`
(`concat(${Site}, "_", format-date-time(${Id10011}, "%H%M%S%3"))`, without
ND01's legacy survey-state/district/block references, which `geography` replaces
with `org_<level_code>_code`). The legacy `survey_state`, `survey_district`,
`survey_block` and `site_individual_id` fields are not generated.

**Deviations from the WHO reference: one list, applied to web and ODK
(2026-10-06).** The web instrument departs from the WHO V2.0 workbook in a
handful of places: the `Id10365` constraint drop, the `Id10382` and `Id10023_a/b`
constraints and messages, the name regexes on `Id10007` and `Id10010`, the
curated `Id10477`-`Id10479` lists, the `nmh` move into `injuries_accidents`,
the `consented` relabel, and the English-only `language` list. They are
recorded once, with the reason for each, in
`resource/who_va_2022_deviations.json`. The instrument build
(`tooling/who-va-2022/build-instrument-from-xlsform.py`) and the ODK form
(`app/services/xlsform_service.py`) both read that file and nothing else, so a
new deviation is one entry there and reaches both; the generated instrument is
byte-identical to what it was before the file existed. In ODK the `language`
list is the project's approved and active display locales instead of English
only (which also meets the rule that the workbook's placeholder languages never
reach an interviewer), and `nmh` becomes the first row of its group. A test
compares every deviated question of the ODK form with the web definition
(constraint, message, relevance, age group, choices).

**ODK-only entries (`digitva-ctxt`, 2026-12-10).** Some web rules are not in
the instrument JSON at all: the web runtime composes them on top of it, always
on, in `vendor/who-va-2022/src/instrument.ts` (the death-before-birth checks on
`Id10023_b` and `Id10024`, and the registration-date check on `Id10071`). ODK
has no such runtime, so the deviations file carries their ODK cells under a
separate `odk_questions` map. `xlsform_service.py` applies it after
`questions`; the instrument build ignores it. Putting them under `questions`
would bake them into the base JSON, where the runtime would append its check a
second time. A test rebuilds the instrument from the reference workbook and
the deviations file and requires the result to equal the checked-in
`who-va-2022.instrument.json` byte for byte, so the JSON cannot drift from
its sources again.

ODK has one `constraint_message` per question where the web names each failing
reason separately (`constraintReasons`). So `Id10023_b` and `Id10024`, whose
single ODK constraint refuses both a future death and a death before the birth,
carry one message naming both reasons (`digitva-72ra`, owner 2026-12-10;
previously a death before the birth was reported as "in the future"). An
`odk_questions` message owns every language column of its row: it uses its own
per-language text where the entry gives one, otherwise the English, and never
a stored translation of different wording (nor pyxform's `-` for a missing
one). This also applies to `Id10071`'s registration-date message: a project
language with no translation of it, which showed `-` before, now shows the
English "Date of registration cannot be before the date of death." This changes newly generated ODK forms only; forms already on ODK
Central are untouched.

**`Id10365`'s check stays dropped; every other WHO check stays (owner decision
2026-10-06).** WHO's constraint on `Id10365` (`not(selected(${Id10363}, 'no')
and selected(${Id10365}, 'no'))`) is dropped in the web instrument and the ODK
form alike. It only fires on the no-health-card path with `Id10363` = No, and
then refuses `Id10365` = No: a normal 2.5-4.5 kg baby, the commonest true
answer. All ten deployed site workbooks already drop it, and the WHO field
interviewer manual describes no such rule. The write-up for WHO is
`docs/kb/WHO_VA_2022_Docs/id10365-birth-size-flow.md`. This supersedes the
ND01 verdict "Reject ND01 dropping the `Id10365` constraint" above. A deviation
may add or reword a check or change structure, but must not drop another WHO
constraint without a new owner decision recorded here. The file's `Id10365`
entry is unchanged by this decision, and its message stays untranslatable.

**Who downloads.** A global admin or the PI of that project
(`GET /admin/api/projects/<project_id>/odk-xlsform.xlsx`; the same
project-manage check as grant management). The Project Setup page (Data
collection, admin) and the Organization panel's Export tab (admin and PI) carry
the button.

**`form_id` and `version`.** `form_id` is the project's own and does not
change, so Central sync is unbroken: the one ODK form the project maps in
`map_project_site_odk`; a project with none (web-only) gets
`<PROJECT_ID>_WHOVA2022`; a project with several (one per site, such as
ICMR01) must name one with `?form_id=`, which is only ever matched against its
mappings, and the answer without it is 409 listing them. `version` is a new
UTC stamp (`YYYYMMDDHHMMSS`) on every download; nothing is stored. The
`Site` list is that form's own site (a deployed form offers just its site), or
the project's sites when the form is not mapped.

**Translations.** Approved **and** active locales only
(`mas_instrument_locales.lifecycle_state = 'approved'` and `is_active`), taken
from `export_translations` (accepted rows only, machine drafts never), limited
to the project's own languages when it sets `web_intake_available_locales`;
`in_review` and `draft` locales are never emitted. They become
`label::<Language> (<code>)`, `hint::`, `guidance_hint::` and
`constraint_message::` columns (choices: `label::`). The WHO `language` list
(the interview language) is the project's display locales; narration languages
are a separate `narr_language` list, so the two axes stay apart.

Owner decision 2026-11-18: the WHO Interview language question (`language`)
on the web, Collect and Collect Plus offers the project's Narration languages
setting (`en` kept for English). The ODK form still builds that question from
the questionnaire locales (`en`, `hi`); ODK is left as it is for now
(`digitva-te2a`).

**Site-local rows.** Rows in a deployed workbook that the generated form lacks
(and the reverse) are reported by `flask xlsform diff --workbook <path>
--project <id> [--form-id <id>]`. Nothing is merged: the owner decides what a
site-local row becomes. Translations and rows captured before a site switches
to the generated form are diffed this way first.

**Validation.** `pyxform` (a dev dependency) converts a generated form in the
tests and fails them on any error.

## One field mapping for every layer (decided 2026-11-26, `digitva-l2dg`)

**Layer switches decide the questions; the field mapping already covers them.**
A web or DigitVA Collect project gets the social autopsy, equity or DORIS
support questions by switching the layer on (`enabled_extensions`: Collect
Social Autopsy, Equity; the DORIS support questions are always on), never by choosing a different form
type. So the `mas_field_display_config` rows of `WHO_2022_VA` map every
DigitVA layer's fields, and `WHO_2022_VA_SOCIAL` carries the same rows.

1. **What the mapping holds.** The WHO questions; the 29 `sa*` questions in
   category `social_autopsy`; the 79 ODK helper rows (age-unit, duration-unit,
   trigger and metadata fields) with no category; the 11 `equity` questions;
   the 19 `doris_support_whova_2022` questions. The source is
   `resource/mapping/mapping_labels.xlsx`; the migration that brings an
   existing database to it is `f3c9d1a7b5e2`.
2. **Where the layer fields sit.** Equity: category `vademographicdetails`,
   subcategory `equity` (after `general` and `risk_factors`). DORIS support:
   next to the WHO question the engine places each after, in that question's
   category and subcategory (`dob_*` after `Id10021`; `Id10366_confirm` after
   `Id10366`; `doris_hours_survived` after `Id10114`; `doris_mother_age` after
   `Id10354` and `doris_pregnancy_weeks` after `Id10367`, both in neonatal
   period; the injury questions after `Id10077_a`; the autopsy questions after
   `Id10473` in narration and documents, medical certificates), except
   surgery, which sits under health service use, `treatment` (the engine asks
   it after the health-service group closes, so it does not belong to the
   mother-related subsection that `Id10446` closes).
3. **Personal data.** `social_group` and every `vulnerable_group*` field are
   personal data: flagged `is_pii` (type `identifier`) on both form types, by
   the workbook's `is_pii` column on a fresh install and by the migration on
   an existing database, so they are redacted for a viewer without PII access
   and sealed at rest like any flagged field (OD9). They are deliberately not
   in the global `PII_FIELDS`, which is also the offline app's
   `PII_FIELDS_FLOOR`. `residence_type`, `health_coverage` and the `refusal_*`
   profile are not. The date of death `Id10023` is **not** personal data on
   any form type: DORIS needs it for every coder, and it is never sealed
   (`NEVER_SEALED_FIELDS`). `Id10010c` (interviewer ID) is typed `staff_id`.
   The `dob_*` parts follow `Id10021`: not flagged, hidden from the coder
   mapping (`permission = pm` in the source).
4. **`WHO_2022_VA_SOCIAL` stays for existing forms only.** The Projects panel
   and the project API do not offer it as a new web questionnaire; a project
   that already stores it or resolves to it (through its existing web form)
   keeps it and the panel shows it truthfully. Existing `va_forms` are not
   migrated to another form type.
5. **Answer labels (owner 2026-11-26).** The select fields of the `sa*`,
   equity and DORIS-support layers carry answer labels on both form types,
   taken from the DigitVA engine's own choice lists (English, the values the
   web and Collect forms store), never copied from `WHO_2022_VA_SOCIAL`'s
   ODK-synced labels. An existing label is never overwritten, so a
   `WHO_2022_VA_SOCIAL` ODK label in use stays.

## Sign-off on a configuration change (P2, decided 2026-09-19)

**The admin who saves the setting is the sign-off.** There is no pending
state and no second approver: the save is recorded in the admin activity log
([Admin Activity Log](admin-activity-log.md)), which is the audit trail.

This is affordable because instruments are pre-built *per standard
instrument*, not per project: changing a project's configuration selects
layers and option lists, it never rebuilds a questionnaire. What a project
picks — the web form type (`web_intake_form_type_id`), the extensions, the
languages — is served as options by the project API, and a form type may only
be chosen once its PII set is confirmed
([New Form Type Onboarding](new-form-type-onboarding.md)), which is where the
second pair of eyes already sits.

## Project country (decided 2026-10-24, `digitva-rou1`)

SmartVA needs the country of the deaths it analyses. It was a per-form setting
(`va_forms.form_smartvacountry`); the country belongs to the project.

1. **Setting.** `va_project_master.project_country_iso3` is an ISO 3166-1
   alpha-3 code chosen from exactly SmartVA's own country list
   (`app/utils/va_smartva/va_smartva_06_smartvacountries.py`, a frozen copy of
   `vendor/smartva-analyze/.../countries.py`). SmartVA's `Unknown` is stored as
   null. An admin edits it in Project Setup; the server rejects a code outside
   the list.
2. **Stamp.** Every submission records the project's country at ingest in
   `va_submissions.va_country_iso3` (nullable): ODK sync, web intake, and
   device bundle ingest (which submits through web intake). A later revision of
   the same submission keeps the stamp it has. Changing the project country
   does **not** rewrite existing stamps: a stamp is the country in force when
   the case arrived. Re-stamping is a separate owner decision.
3. **SmartVA run.** The run uses the project's country; when the project has
   none it falls back to the form's `form_smartvacountry`, which is kept for
   compatibility. A new form defaults to the project's country when one is set.
4. **Backfill.** The migration sets a project's country from its forms when all
   of the project's forms agree, and leaves it null otherwise, then stamps
   existing submissions from their project. Counts are logged.
5. **Exposure.** The data-management CSV export carries `va_country_iso3`; the
   admin project API carries `project_country_iso3`.

## Open

*Nothing open.*

## References

- [VA Data Collection — Consolidated Plan](../planning/va-data-collection-plan.md) (decisions E1–E9)
- [Web Intake Policy](web-intake.md) · [Organization Model Policy](organization-model.md) · [Field Data Collection Policy](field-data-collection.md)
