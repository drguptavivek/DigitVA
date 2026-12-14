---
title: Translations - sources, process, tools and history
doc_type: current-state
status: active
owner: engineering
last_updated: 2026-12-14
---

# Translations: sources, process, tools and history

How the WHO 2022 VA questionnaire and the DigitVA app are translated, where
each language came from, how machine drafts are made and merged, and what has
been done on staging. Policy lives in `docs/policy/ui-strings.md`,
`docs/policy/va-form-project-configuration.md` ("Translation sources"),
`docs/policy/translator-access.md`, and
`docs/policy/linguistic-validation-methodology.md`; this page is the working guide.

## 1. Two translation systems

| | Questionnaire (instrument) | App UI strings |
| --- | --- | --- |
| What | Form labels, hints, guidance notes and constraint messages of the WHO VA 2022 form plus the DigitVA layer and extensions | Buttons, messages and help text of the Expo app (Collect, web) |
| Store | `map_instrument_translations` (one row per locale, item kind, item key, field), locales in `mas_instrument_locales` | Bundled files `mobile/digitva-collect/src/strings/<code>.json`, `theme-<code>.json`, `form-<code>.json`; admin corrections in `mas_ui_string_override`; published languages in `mas_ui_locale` |
| English | The curated reference form `whova2022_xls_form_for_odk.xlsx` and the DigitVA layer | `en.json` |
| Editing | Admin panel "Instrument Translations" (editor, XLIFF, suggestions, printable PDFs) and Translator Workbench (`/admin/translator-workbench`, 4 tracks) | Admin panel "UI Strings" and Translator Workbench Track 4 |
| Served | Only `approved` and active locales; machine rows never | Only languages an admin has published |

Row source (`source` column): `imported` (from a site workbook or a file),
`edited` (a person's edit through the editor, XLIFF or a correction run) and
`machine` (a draft from Azure, Vertex, or Anthropic). `imported` and `edited` are human
text; `machine` is never served until someone accepts or edits it. (Unvalidated single-item/batch AI proposals from Vertex Flash/Argon, Anthropic Sonnet, and OpenAI `gpt-6.2-sol` live separately in `map_translation_proposals`.)

Locale lifecycle: `draft` -> `in_review` -> `approved`, with `is_active` only
on an approved locale (a database CHECK). Approval is an explicit recorded
action. A bulk workbook or XLIFF import into an approved locale demotes it
(it must be acknowledged). A single string edit through the editor does not.

## 2. Where the first translations came from

The questionnaire translations were seeded from the deployed ODK form
definitions of the projects (downloaded by the owner on 2026-09-19; the
workbooks are in `docs/kb/WHO_VA_2022_Docs/`, inventoried in its README).
No respondent data; form definitions only. The importer reads the XLSForm
`label::Name (code)` columns, matches each string to the reference form's item
key and writes `imported` rows.

| Language | Locale | Source workbook | Project |
| --- | --- | --- | --- |
| Hindi | hi | `ND01_ICMRVA_WHOVA2022.xlsx` | ND01 ICMR VA |
| Tamil | ta | `JIPMER_DS_WHOVA2022.xlsx` | JIPMER DS |
| Kannada | kn | `KA01_DS_WHOVA2022.xlsx` | KA01 DS |
| Marathi | mr | `KEM_VAADU_WHOVA2022.xlsx` | KEM VAADU |
| Malayalam | ml | `KL01_DS_WHOVA2022.xlsx` | KL01 DS |
| Khasi | kha | `ML01_ICMRVA_WHOVA2022.xlsx` | ML01 ICMR VA |
| Odia | or | `OD01_ICMRVA_WHOVA2022.xlsx` | OD01 ICMR VA |
| Bangla | bn | `TR01_DS_WHOVA2022.xlsx` | TR01 DS |
| French, Portuguese, Arabic, Swahili, Spanish | fr pt ar sw es | `2022whova_xls_form_for_odk_multilingual.xlsx` | WHO multilingual form V2.0 |

Cross-check workbooks (same language, not the source): Hindi against RJ01, KA01
and KEM; Tamil against PY01; Marathi against KA01. They are read with
`--cross-check` and write nothing. Gujarati has no source workbook; it exists
only as machine drafts.

What the workbooks do not carry was added separately:
- **DigitVA layer and extension strings** (consent mode, interview outcome,
  visit fields, equity, social autopsy, medical records, death summary, DORIS
  support, narration language, ABHA): seeded 2026-09-20 from
  `resource/digitva_layer_translations_2026_09_20.csv`; Hindi drafts of the
  instrument notes on 2026-10-06 (`resource/instrument_notes_hi_2026_10_06.csv`);
  an edited Hindi XLIFF on 2026-10-19
  (`resource/instrument_translations_hi_edited_2026_10_19.xlf`).
- **Startup import** (decided 2026-10-19): bootstrap imports the documented
  sources only for locales that have no imported source, no edited strings and
  no approval; an established locale is never re-imported.
- **Cutover** (2026-10-24): `dump`/`load` of both translation stores is
  insert-only, so a rebuild keeps translations (`docs/policy/ui-strings.md`,
  "Keeping translations across a cutover").

Wording problems that are in the WHO form itself, not in a translation, go to
the WHO form session (`resource/who_va_2022_deviations.json` records the
platform's deliberate deviations and their translated messages).

## 3. Review, sign-off and who may do what

- **Owner rules (2026-12-10):** a translation received from a site counts as
  signed off and is applied as sent; if it changes the question's meaning the
  owner is shown the full question (ODK XLSForm and DigitVA wording) and
  decides row by row. Text we write ourselves (draft packs, machine rows, our
  own constraint messages) needs a site to confirm it.
- **Language consistency (owner):** one semantically correct, easily
  understood word per concept in a pack and across the form. Plain, everyday
  words for lay interviewers; where a technical term has no everyday word, the
  common term with a short explanation in brackets.
- **Hindi export (owner 2026-12-12):** "export" is written एक्सपोर्ट (निर्यात).
- **Translators** (2026-12-12, `docs/policy/translator-access.md`): an admin
  assigns users to languages (table `auth_translator_locales`, one list for
  questionnaire and UI strings). A translator edits strings, accepts drafts,
  exports XLIFF and JSON, and approves, activates and publishes their own
  languages; they cannot deactivate or unpublish, import, add a language or run
  machine drafts. Grants and revokes are stored as security events.
- **Medical terms in machine drafts** need a clinician-translator before
  anyone accepts them.

## 4. Tools

Admin panels & workbenches:
- **Translator Workbench** (`/admin/translator-workbench`, entry point from the
  Expo web app's **Translations** link, `digitva-gqp5t`; provenance badges
  added in `digitva-i8os1`): shows each translator their assigned languages with
  4-track progress (`WHO 2022 VA`, `Social Autopsy`, `DigitVA Layers`, `Home,
  Interview & Coding Screens`). The review page (2026-12-13, `digitva-3f97d`)
  gives each field (question prompt, hint, validation message, each option,
  guidance) its own section card: heading, English beside "Currently live
  (xx)", issue notes, proposals side by side in columns, then **Final
  submission**; the earlier 3-column strip is gone. Footer: **Previous** and
  **Next** browse in order without saving; the primary button (**Confirm & Next
  Unreviewed**, **Save Correction & Next Unreviewed**, **Accept & Next
  Unreviewed**) and **Flag & Next** save and jump to the next pending or stale
  item, wrapping to earlier ones; **Resume Review** on the hub opens the first
  unreviewed item. One **AI proposals (all fields)** menu in the item header
  (beside Preview) picks models, and **Regenerate Proposals** regenerates every
  field of the item in one job per model. Revalidation tracking is
  per-question/screen (`map_translation_reviews`: `confirmed` without
  overwriting unchanged strings, `corrected` on atomic multi-field save,
  `flagged` with notes, and automatic `stale` hash invalidation). Proposal
  provenance separates **4-stage blinded back-translation validated
  drafts/fixes** (`✓ PROPOSED`, `✓ 4-Stage Validated (Fixed)`, `✓ 4-Stage
  Validated (Passed)`; validated and machine cards keep their provenance line)
  from **raw machine drafts** (`⚠ Raw Machine Draft`) and **unvalidated AI
  model proposals**, whose badge reads e.g. `GPT · gpt-6.2-sol · Unvalidated`
  with the provider in the tooltip (models `Flash`, `Argon`, `Sonnet`, `GPT`;
  backed by `resource/linguistic_validation_2026_12_12/provenance.json`).
  Proposals are rate-limited per item (`map_translation_proposals` via the
  `generate_translation_proposals` worker task running Vertex `flash` +
  `argon`, Anthropic `sonnet`, and OpenAI `gpt` `gpt-6.2-sol` in parallel).
  The page polls the job's status (Redis, 10 minutes). A job not finished 360
  seconds after its last update (the task's 300 s hard limit plus a margin)
  reads as failed and the bar shows why: a `queued` job has not started (busy
  or down worker; it may still run, so reload before retrying), a `running`
  one stopped. The task runs on the default worker queue, behind sync jobs.
  Issue notes (workbench chips and review PDFs) use plain labels: Meaning
  error, Formatting error, Clinical wording, Word choice, Polish, Still in
  English, Wrong script, Broken formatting, Missing placeholder, Wrong
  question ID ("Shows (x), should be (y)"), Stray markup, Inconsistent wording
  ("N different translations across M uses"); audit notes on AI drafts are
  prefixed "AI draft · "; app-screen chips read "Not translated yet" or "AI
  draft: awaiting acceptance". Internal validation-prompt rule numbers are
  dropped. The workbench shows audit notes in full; the PDF truncates each
  issue line at 120 characters. The Admin Console sidebar link navigates
  straight to the workbench.
- **Instrument Translations** panel & per-question editor (coverage, filters
  for missing and machine drafts, XLIFF export/import, suggestions queue, add a
  language, machine drafting, Translators dialog, printable review PDFs).
- **UI Strings** panel (per-language editor, machine candidates, publish).

CLI (`docker compose exec -T minerva_app_service uv run --no-sync flask ...`;
all in `docs/current-state/cli-reference.md`):

| Command | Use |
| --- | --- |
| `instrument-translations status [--extensions]` | Coverage per locale |
| `instrument-translations import` / `import-xliff` / `export-xliff` / `export` / `export-pdf` | Workbook, XLIFF, JSON and printable compact review PDF exports (an import into an approved locale needs the demotion acknowledgement) |
| `instrument-translations batch-proposals-submit` / `batch-proposals-import` | Pre-populate workbench `map_translation_proposals` via OpenAI or Anthropic Batch APIs (`--provider openai` `gpt-6.2-sol`, or `--provider anthropic` `claude-sonnet-5-5` / `claude-opus-5-5`; 50% off Standard) |
| `instrument-translations cli-proposals-export` / `cli-proposals-import` | Export/import host-CLI proposal packs (run on host via `python3 scripts/run-cli-proposals.py` for `codex`, `claude`, or `agy`) |
| `instrument-translations machine-translate` | Draft missing strings (section 5) |
| `instrument-translations apply-corrections FILE [--apply --actor X]` | Replay a reviewed corrections file; writes a row only where the stored text still equals the recorded previous text |
| `instrument-translations merge-rows` / `export-rows` | Snapshot merge and export (section 6) |
| `instrument-translations lifecycle` / `activate` / `deactivate` | Locale state |
| `ui-strings machine-translate`, `ui-strings bake` | UI string drafts; bake accepted corrections into the bundled files |

## 5. Machine drafts

Rows are created only for strings with no text; they are `source=machine`,
unserved, and marked for review in the editor.

- **Providers.** Azure Translator is the default (panel button and CLI). Google
  Vertex AI (`app/services/vertex_translation_service.py`) and Anthropic Claude
  (`app/services/anthropic_translation_service.py`) are optional context-capable
  providers (`ACCEPTS_CONTEXT = True`): both translate each string with its
  question, group, option list, parent-question human context (already-reviewed
  `imported`/`edited` question wording plus answer options, never unreviewed
  machine labels), and an approved glossary, in plain everyday language
  (`machine_translation_context.py`). The shared prompt (`_PROMPT`) embeds the
  `Translate backtranslate` linguistic validation rules: resolve isolated
  homonyms from context (`Dry`/`Wet`, `Widowed`, smoking `Pipe`, `Naturalized
  citizen`, `Positive`/`Negative` test, `Cashless`/`Reimbursement`, `Amniotic
  liquor`, `Abdominal mass`, `Period overdue`), apply Say-It-Aloud clinical
  phrasing (`blunt force`, neutral `strangled`, `macerated`, `groin` = thigh
  crease, `forceps/vacuum` = assisted vaginal delivery, `blood transfusion` =
  received blood, `placenta`, `attempted to end pregnancy`), write `COVID-19`
  and `ORS` in native script, expand opaque acronyms (`TT`, `ART`, `COPD`, `HCF`,
  `CRVS`) and Indian programme terms (`Ayushman Bharat`, `PVTG`, `AAY`, `ESI`,
  `CGHS`), translate `"YES"`/`"NO"`/`"DK"`/`"Ref"` in guidance notes, preserve
  ASCII digits `0-9`, exact `<`/`<=`/`>=`/skip/negation directions, and
  untransliterated `(Id...)` prefixes, and never translate WHO English source
  typos literally. The glossary is `resource/machine_translation_glossary.json`,
  built by `scripts/build_machine_glossary.py` from the UI packs'
  `glossary-<code>.md` (core questionnaire terms only) merged with
  `resource/questionnaire_glossary.json` (curated site-grounded plain-language
  VA vocabulary per locale). `instrument_translation_machine_job.provider_code(locale, prov)`
  routes target codes per provider: context-capable providers (Vertex/Anthropic)
  support all `vertex.LANGUAGE_NAMES` locales including Vertex/Anthropic-only
  locales such as Cebuano (`ceb`, excluded from `AZURE_CODES`), while for
  Konkani (`kok`), `vertex.LANGUAGE_NAMES["kok"]` maps to `"Konkani (Devanagari
  script)"` and `_LOCALE_SCRIPT["kok"]` enforces Devanagari (`deva`), whereas
  `AZURE_CODES["kok"]` maps to `"gom"`.
- **Models & keys (owner 2026-12-12).** Questionnaire text on Vertex:
  `gemini-4-argon` on location `global` (better for tricky phrases, slower) or
  `gemini-3.7-flash` on `global`; UI strings and small gap fills:
  `gemini-3.7-flash`. Anthropic Claude defaults to `ANTHROPIC_TRANSLATION_MODEL`
  (falling back to `AI_ANALYTICS_MODEL_ANTHROPIC` / `claude-sonnet-5-5`) using
  `ANTHROPIC_API_KEY` (`--provider anthropic`, `--model` override supported;
  `--location` is refused as Vertex-only). Set overrides per run:
  `flask instrument-translations machine-translate --provider vertex --location global --model gemini-3.7-flash --locale ne`
  or `--provider anthropic --locale th` (the same options on
  `ui-strings machine-translate` and as optional fields of the admin POST).
  `.env` (`MACHINE_TRANSLATION_PROVIDER`, `VERTEX_PROJECT` /
  `GOOGLE_CLOUD_PROJECT`, `VERTEX_LOCATION`, `VERTEX_TRANSLATION_MODEL`,
  `ANTHROPIC_API_KEY`, `ANTHROPIC_TRANSLATION_MODEL`) holds only the defaults.
- **Credentials.** Vertex needs a service-account key in `private/gcp/`
  (mounted read-only at `/run/gcp` on the workers only; the web process masks
  the folder) and `GOOGLE_APPLICATION_CREDENTIALS=/run/gcp/<file>.json` in
  `.env`. Dedicated account with only `roles/aiplatform.user`; mode 700 on any
  host. Never stage `private/` or `.env`. Azure keys stay in `.env`.
- **Privacy.** Only English form and UI text (and English context) is sent;
  never submission data or personal data. Logs hold sizes and error classes,
  never text or keys.
- **One run per language** at a time (a Redis lock per language); different
  languages can run in parallel. A run saves per request, so an interrupted run
  keeps its drafts and a rerun fills only what is still missing.
- **Checks a draft must pass** (the jobs refuse it otherwise, and the
  Linguist re-checks after every run): not an English copy; tags, `${ref}`
  placeholders and question IDs equal the English; no letters of another
  guarded script (`_LOCALE_SCRIPT` covers Indic scripts plus `si` -> `sinh`,
  `th` -> `thai`, `lo` -> `laoo`, `my` -> `mymr`, preventing e.g. Odia/Bengali
  and Lao/Thai script bleed); a reply of the right length. Then a spread of
  drafts is read against its English and question.
- **Known behaviour.** Azure returned many guidance hints (the blue
  interviewer notes) unchanged in English; those rows were deleted and
  redrafted with Vertex. Vertex needs small requests (about 3,000 English
  characters) because Indic output is long; Argon takes minutes per request
  and Google returns 429 under load, so runs are retried with waits.

## 6. Snapshots and the re-runnable merge

So that dev (or any rebuilt database) can be brought back without losing work,
translations are kept as snapshot files in `resource/` and merged by a script.
**The script never contacts staging.** A snapshot of staging or dev is taken
once with `export-rows` (or a one-off read) and committed.

```bash
scripts/merge_instrument_translations.sh            # dry run
scripts/merge_instrument_translations.sh --apply --actor <email>
# human rows from a file also need --accept-human (see the rules below)
```

Snapshot files (`resource/instrument_translations_*.json`):

| File | Holds |
| --- | --- |
| `..._staging_human_extension_rows_2026_12_12.json` | 676 human (imported/edited) rows of the extension forms taken from staging (hi 153, kha 121, or 120, mr 116, kn 43, bn/ml/ta 41 each) |
| `..._staging_machine_drafts_2026_12_12.json` | 636 machine drafts of every language except Odia, from staging |
| `..._or_machine_azure_2026_12_12.json` | Odia Azure drafts from staging (564; 225 kept after removing 339 English copies) |
| `..._or_staging_human_edits_2026_12_13.json` | 133 Odia rows an Odia-speaking reviewer edited on staging on 2026-12-13 (labels 124, hints 8, guidance 1), loaded as live human (`edited`) text; the English-pasted `language` guidance hint is skipped as an English copy |
| `..._dev_machine_drafts_2026_12_12.json` | 38,018 machine drafts made on dev across 30 locales (`gt12_eng=0`): Afrikaans (`af`) 1,633, Assamese (`as`) 1,633, Bhojpuri (`bho`) 1,633, Bangla (`bn`) 643, Cebuano (`ceb`) 1,633, Spanish (`es`) 690, Filipino (`fil`) 1,633, French (`fr`) 690, Gujarati (`gu`) 1,633, Hindi (`hi`) 528, Indonesian (`id`) 1,633, Kannada (`kn`) 641, Konkani (`kok`) 1,633, Lao (`lo`) 1,633, Maithili (`mai`) 1,633, Malayalam (`ml`) 643, Marathi (`mr`) 568, Malay (`ms`) 1,633, Burmese (`my`) 1,633, Nepali (`ne`) 1,633, Odia (`or`) 577, Punjabi (`pa`) 1,633, Portuguese (`pt`) 686, Sinhala (`si`) 1,633, Swahili (`sw`) 682, Tamil (`ta`) 643, Telugu (`te`) 1,633, Thai (`th`) 1,633, Vietnamese (`vi`) 1,633, Zulu (`zu`) 1,633 |

Merge rules (`app/services/instrument_translation_merge.py`):
- Human text beats machine drafts. A stored human row is never overwritten. A
  different incoming human text is a listed conflict (the stored text is kept);
  an incoming machine draft against stored human text is simply "kept human".
- A machine draft only fills a missing row or replaces a blank one; it never
  replaces other machine text.
- An incoming human row whose text equals a stored machine draft marks that
  row human (`replaced_machine`, source and `updated_by` change, text does
  not): a human has vouched for it, so it is no longer an unreviewed draft.
- Skipped and counted: locale missing on dev, item not in the reference form,
  empty text, English copy, mixed script, placeholders or tags that do not
  match.
- Human-labelled rows are applied only when the file's header names where they
  came from (`taken_from`) and the operator passes `--accept-human`; otherwise
  they are counted as `skipped_human_unconfirmed`.
- `--apply` needs `--actor`; every written row records it in `updated_by`, and
  one log line per language gives counts and file names, never text.
- The merge is a dev re-sync tool: it writes into approved locales without
  demoting them (snapshot human text counts as already reviewed, and demoting
  dev's approved languages would be disruptive). Importing a workbook or XLIFF
  is the path that demotes.
- Re-running reports "already" for rows merged before.

`export-rows WHO_2022_VA FILE --source machine|human|all [--locale X]
[--extensions-only] [--taken-from dev]` writes the same format (the header carries
`taken_from`, so a human export can be merged back with `--accept-human`),
sorted for stable diffs.

## 7. Site corrections (the process, as run on 2026-12-08..11)

1. Sites send marked-up workbooks (a defect list per language); the owner
   receives them by email. The Linguist saves them, scrubs the file metadata
   (creator names removed; the unscrubbed originals stay in the gitignored
   `private/translation_review_2026_12_08_originals/`) and reads each row.
2. Each row is compared with the database (the current text, the English, and
   the site's suggestion), classified (apply, add, decide) and written to a
   dated file with the previous text of every row:
   `resource/translation_review_2026_12_08/site_translation_corrections_2026-12-08.json`
   and `.md`. A truncated site text is completed from the full English, not
   applied as received.
3. The owner rule applies: site text counts as signed off. Rows where the site
   text changed the question's meaning go to the owner with the full question
   text (`hindi_contested_rows_full_text.md`); the owner chose the reviewer
   wording for three Hindi rows (Id10334, Id10308, Id10182_units) and kept the
   sites' text for two more.
4. The 25 rows (hi 11, kn 7, mr 5, ta 2) were applied on dev with
   `update_string` (source `edited`, version bumped, old and new text logged).
5. On staging the same file was replayed with `flask instrument-translations
   apply-corrections WHO_2022_VA <file> --apply --actor <admin>` after a
   verified backup: staging deploy `009b29b91` on 2026-12-11; a re-run reports
   all 25 already applied. The guarded command writes a row only where the
   stored text still equals the recorded previous text, so a newer edit is
   never overwritten.

## 8. App UI string packs

Draft packs for Tamil, Malayalam, Kannada, Bangla, Odia, Gujarati, Telugu and
Marathi (`<code>.json`, `theme-<code>.json`, `form-<code>.json` for the WHO
form chrome) with a glossary and review notes each
(`glossary-<code>.md`, `review-<code>.md`). They follow the owner rules in
section 3, use the existing instrument translations as the source of terms, and
pass the editor's checks (keys exist in English, placeholders equal, no markup,
not empty). They are **not wired** into the app and nothing is published; the
owner decides visibility (hidden until a native reader signs off, published
now, or server drafts). Hindi UI strings are approved and in use.

## 9. Staging timeline

| Date | What |
| --- | --- |
| 2026-09-19..20 | Site workbooks downloaded; first imports; layer seeds; startup auto-import for empty locales |
| 2026-10 | Hindi notes and edited XLIFF; Azure drafting added (panel, then pacing); translation editor accepted on staging; cutover dump/load |
| 2026-12-08 | Four site defect workbooks received (Hindi, Kannada, Marathi, Tamil) |
| 2026-12-10 | Owner decisions on the contested Hindi rows; corrections applied on dev |
| 2026-12-11 | Staging deploy `009b29b91`; the 25 corrections applied on staging after a verified backup |
| 2026-12-12 | Odia Azure draft run from the staging panel (546 created); human extension rows and machine drafts read from staging and saved as snapshots; Tamil, Kannada, Gujarati, Hindi and Odia drafted on dev with Vertex; translator access, the Vertex provider and the merge tools built (not yet on staging) |

## 10. Chronological Translation & 4-Stage Validation Process Log (2026-12-12 – 2026-12-13)

This section is the living record of how questionnaire translations and AI
proposals evolved across providers, models, and QA waves.

### 10.1 Chronology & What Changed Between Phases

1. **2026-09-19..20 — Site XLSForm & Extension Seeding (`map_instrument_translations`):**
   Imported human site translations (`imported`) for `hi, ta, kn, mr, ml, kha,
   or, bn, ar, fr, pt, sw, es` plus DigitVA layers (`digitva_layer_translations_2026_09_20.csv`).
2. **2026-12-08..11 — Site Review Workbooks (`digitva-0l6o`):**
   Applied 25 owner/site-confirmed human edits (`hi` 11, `kn` 7, `mr` 5, `ta` 2,
   marked `edited`) on dev and staging (`009b29b91`).
3. **2026-12-12 18:24 – 2026-12-13 03:53 IST — Multi-Provider Initial Machine Drafting (`30` Locales at `1,633 / 1,633`):**
   - **Vertex AI Gemini (`23` locales):** `gemini-4-argon` / `gemini-3.5-flash`
     on `hi, ta, kn, gu`; `gemini-3.7-flash` (`global`) on `ml, bn, or` (plus 225
     legacy Azure rows kept), `mr, te, pa, as, kok, mai, bho, ne, si, id, vi,
     lo, sw, es, pt, fr`.
   - **Anthropic Claude (`7` locales):** `claude-sonnet-5-5` on `th, my` (100%
     Unicode Myanmar, 0 Zawgyi), `ms, fil, ceb, zu, af`.
   - Archived at `03:53 IST` into `resource/instrument_translations_dev_machine_drafts_2026_12_12.json`
     (`38,018` `source='machine'` rows across 30 locales).
4. **2026-12-12 — Wave 1: 4-Stage Blinded Back-Translation Validation of 8 Indian Locales (`digitva-2t20l`):**
   - Validated `ta -> or -> kn -> bn -> mr -> ml -> gu -> hi` (`13,064` items:
     `7,188` human + `5,876` machine) using the `/swarm` blinded pipeline
     defined in `docs/policy/linguistic-validation-methodology.md`.
   - **Process evolution during Wave 1:** During `ta` and `or`, established the
     living QA checklist (`Id10002/003` total-deaths denominator, lifetime chronic
     `"or earlier"`, Say-It-Aloud everyday register rejecting Sanskritized
     `सौम्य` for mild, native-script `COVID-19` / `ORS` + expanded `TT`/`ART`/
     `COPD`, exact `< 28` vs `>= 28` boundaries, and Rule #33 repeated option-set
     canonicalization). Upgraded Stage 3 Fixer from `Gemini 4 Carbon (Low)` to
     `Gemini 4 Hydrogen (High)` mid-`or` for higher clinical/idiomatic fidelity.
   - **Strict source separation:** Applied **2,010** `machine` fixes directly in
     dev DB (`*_machine_fixes.json`) while leaving all `7,188` human rows
     untouched and queueing **3,168** human fixes in `*_human_corrections.json`.
     Confirmed that **1,263 / 1,431 (88.3%)** of critical + clinical defects in
     the 7 mixed Indian locales originated in the imported human site XLSForms.
5. **2026-12-13 09:13 – 13:27 IST — OpenAI `gpt-6.2-sol` Batch Proposals (`map_translation_proposals`):**
   - Separate from the `/swarm` audit, ran `scripts/run-cli-proposals.py` via
     `codex` CLI (`gpt-6.2-sol`, artifacts in `output/cli_proposals/`) across
     **12 Indian locales** (`ta, or, kn, mr, bn, gu, hi, ml, te, kha, as, pa`:
     `2,673` rows/locale = `32,076` rows). These outputs sit in
     `map_translation_proposals` as **unvalidated** AI proposals alongside the
     validated drafts.
6. **2026-12-13 — Wave 2: 4-Stage Blinded Back-Translation Validation of 11 SEAR Locales (`digitva-pewni`):**
   - Validated `ne -> si -> id -> th -> my -> te -> pa -> as -> kok -> mai -> bho`
     (`17,963` items, `100%` `source='machine'`, `0` human rows; `MasInstrumentLocales`
     preserved untouched at `draft`, `is_active=False`, `version=0`).
   - **Process evolution during Wave 2:** Folded per-locale script, postposition,
     homonym, and register rules after every locale into
     `docs/policy/linguistic-validation-methodology.md` Section 6.1 (including
     Assamese `ৰ`/`ৱ`, Konkani Goan Devanagari & `खाणां`/`उकडूंक`, Maithili
     `धरि`/`पाछाँक`/`कतेको`/`खैनी`/`स्वर्गवासी`->`मृत व्यक्ति`, and Bhojpuri
     ASCII `'s'` avagraha `तs`, `सुरती`, `गेंड़`, `अंदेशा`, and gender-neutral
     `मृत व्यक्ति`/`बच्चा`). Used `Claude Opus 5.5 (High)` (`asfix-1..6`) as a
     Stage 3 fallback on `as` during a temporary Gemini quota dip, while Stage 4
     verification stayed blinded on `Gemini 4 Carbon (Low)`.
   - Applied **5,919** `machine` fixes in dev DB (`100.0%` post-fix blind BT
     verification; `1,207` `needs_native_clinician_check` flags; `0` human rows).
7. **2026-12-13 — Translator Workbench Model & Validation Provenance UI (`digitva-i8os1`):**
   - Added `resource/linguistic_validation_2026_12_12/provenance.json` and
     updated `app/services/instrument_translation_pdf.py`,
     `app/services/translation_proposal_service.py`,
     `app/services/translator_workbench_service.py`, and
     `app/templates/admin/translator_workbench.html` so Column 2 explicitly
     distinguishes `✓ PROPOSED` / `✓ 4-Stage Validated (Fixed/Passed)` from
     `⚠ Raw Machine Draft` and `✦ Flash / Argon / Sonnet / GPT · <model_id>`
     unvalidated AI proposals.

### 10.2 Locale Provenance & Audit Matrix (All 30 Drafted Locales + `kha`/`ar`)

Canonical per-locale defect counts live in `resource/linguistic_validation_2026_12_12/README.md` and machine-readable provenance in `resource/linguistic_validation_2026_12_12/provenance.json`.

| Cohort | Locale(s) | Initial Machine Draft Model | 4-Stage Validation Status & Models | `CRIT + CLIN` Pre-Fix Defects | Fixes Applied (`machine`) / Queued (`human`) | `gpt-6.2-sol` Proposals |
| --- | --- | --- | --- | ---: | ---: | ---: |
| **India Mixed** | `hi` | Vertex `gemini-4-argon` / `3.5-flash` | Validated (`2026-12-12`, Carbon + Hydrogen) | `215` (`179 H` / `36 M`) | `216` / `388` | `2,673` |
| **India Mixed** | `ta` | Vertex `gemini-4-argon` / `3.5-flash` | Validated (`2026-12-12`, Carbon) | `175` (`167 H` / `8 M`) | `100` / `299` | `2,673` |
| **India Mixed** | `ml` | Vertex `gemini-3.7-flash` | Validated (`2026-12-12`, Carbon + Hydrogen) | `155` (`129 H` / `26 M`) | `169` / `527` | `2,673` |
| **India Mixed** | `bn` | Vertex `gemini-3.7-flash` | Validated (`2026-12-12`, Carbon + Hydrogen) | `237` (`206 H` / `31 M`) | `257` / `466` | `2,673` |
| **India Mixed** | `or` | Vertex `gemini-3.7-flash` (+ Azure) | Validated (`2026-12-12`, Carbon -> Hydrogen) | `169` (`151 H` / `18 M`) | `173` / `415` | `2,673` |
| **India Mixed** | `kn` | Vertex `gemini-4-argon` / `3.5-flash` | Validated (`2026-12-12`, Carbon + Hydrogen) | `257` (`232 H` / `25 M`) | `142` / `482` | `2,673` |
| **India Mixed** | `mr` | Vertex `gemini-3.7-flash` | Validated (`2026-12-12`, Carbon + Hydrogen) | `223` (`199 H` / `24 M`) | `136` / `591` | `2,673` |
| **India Human** | `kha` | None (`1,070` human only) | Not in machine wave | — | `0` / `0` | `2,673` |
| **India Machine** | `gu` | Vertex `gemini-4-argon` / `3.5-flash` | Validated (`2026-12-12`, Carbon + Hydrogen) | `282` | `817` / `0` | `2,673` |
| **India Machine** | `te` | Vertex `gemini-3.7-flash` | Validated (`2026-12-13`, Carbon + Hydrogen) | `225` | `411` / `0` | `2,673` |
| **India Machine** | `pa` | Vertex `gemini-3.7-flash` | Validated (`2026-12-13`, Carbon + Hydrogen) | `241` | `384` / `0` | `2,673` |
| **India Machine** | `as` | Vertex `gemini-3.7-flash` | Validated (`2026-12-13`, Carbon + Hydrogen + **Opus 5.5** `asfix-1..6`) | `271` | `703` / `0` | `2,673` |
| **India Machine** | `kok` | Vertex `gemini-3.7-flash` | Validated (`2026-12-13`, Carbon + Hydrogen) | `241` | `722` / `0` | `0` |
| **India Machine** | `mai` | Vertex `gemini-3.7-flash` | Validated (`2026-12-13`, Carbon + Hydrogen) | `292` | `806` / `0` | `0` |
| **India Machine** | `bho` | Vertex `gemini-3.7-flash` | Validated (`2026-12-13`, Carbon + Hydrogen) | `304` | `777` / `0` | `0` |
| **Other SEAR** | `ne, si, id` | Vertex `gemini-3.7-flash` | Validated (`2026-12-13`, Carbon + Hydrogen) | `171` / `174` / `210` | `453` / `399` / `330` | `0` |
| **Other SEAR** | `th, my` | **Anthropic `claude-sonnet-5-5`** | Validated (`2026-12-13`, Carbon + Hydrogen) | `152` / `256` | `340` / `594` | `0` |
| **Held Non-SEAR** | `es, pt, fr, vi, lo, sw` | Vertex `gemini-3.7-flash` | Unvalidated (raw) | Pending | `0` / `0` | `0` |
| **Held Non-SEAR** | `ms, fil, ceb, zu, af` | **Anthropic `claude-sonnet-5-5`** | Unvalidated (raw) | Pending | `0` / `0` | `0` |
| **RTL Held** | `ar, ur, dv` | `ar`: 16 machine + 952 human; `ur, dv`: held | Held pending RTL/bidi check | — | `0` / `0` | `0` |

## 11. Current State (2026-12-13) and Open Items

Dev, 1,633 questionnaire strings per language — all **30** drafted locales now
stand at 1,633 / 1,633 (`missing=0`, `gt12_eng=0`, `script_ok=True`) on dev, and
**19 / 30** (`ta, or, kn, bn, mr, ml, gu, hi, ne, si, id, th, my, te, pa, as,
kok, mai, bho` — `31,027` items, **7,929** dev `machine` fixes applied +
**3,168** `human` fixes queued) have completed the 4-stage blinded validation:
- **Approved/active on dev:** `es` 943 human + 690 machine; `fr` 943 human + 690
  machine; `hi` 1,105 human (1,057 `imported` + 48 `edited`) + 528 machine;
  `ml` 990 human + 643 machine; `pt` 947 human + 686 machine; `sw` 951 human +
  682 machine; `ta` 990 human (988 `imported` + 2 `edited`) + 643 machine.
  (`ar` has 952 human + 16 machine and is held from further expansion pending RTL
  check.)
- **`in_review`/inactive on dev:** `bn` 990 human + 643 machine; `kn` 992 human
  (985 `imported` + 7 `edited`) + 641 machine; `mr` 1,065 human (1,060 `imported`
  + 5 `edited`) + 568 machine; `or` 1,056 human + 577 machine. (`kha` has 1,070
  human rows only, no machine coverage.)
- **`draft`/inactive on dev (0 human rows + 1,633 machine rows each):** `af`,
  `as`, `bho`, `ceb`, `fil`, `gu`, `id`, `kok`, `lo`, `mai`, `ms`, `my`, `ne`,
  `pa`, `si`, `te`, `th`, `vi`, `zu` (19 locales).
- **Initial draft provider split across the 30 drafted locales:**
  - **Vertex AI** (`gemini-3.7-flash` on `global`, plus earlier `gemini-4-argon`
    / `gemini-3.5-flash` on `ta`, `kn`, `gu`, `hi`): `or, mr, bn, ml, te, pa, as,
    kok, es, pt, fr, ne, si, id, vi, lo, mai, bho, sw` (and earlier `ta, kn, gu,
    hi`).
  - **Anthropic Claude** (`claude-sonnet-5-5`): `th, my, ms, fil, ceb, zu, af`.
- **Workbench proposals (`map_translation_proposals`):** `32,076` OpenAI
  `gpt-6.2-sol` rows populated across 12 Indian locales (`hi, ta, ml, bn, or, kn,
  mr, kha, gu, te, pa, as`).
- **Held:** Urdu (`ur`) and Dhivehi (`dv`) are held pending RTL layout / bidi
  check; 11 non-SEAR drafted locales (`es, pt, fr, ms, vi, lo, fil, ceb, zu, sw,
  af`) await owner go to queue for 4-stage validation.

Staging active locales when last read: `bn`, `hi`, `kha`, `kn`, `ml`, `mr`,
`or`, `ta` (`ar`, `es`, `fr`, `pt`, `sw` draft and inactive; no new draft
locales on staging yet). All machine drafts (`source=machine`) remain unserved
and await clinician-translator / native-speaker review (`digitva-4vvhi`) before
anyone accepts them.

Waiting on the owner or a go (each its own step, after a verified backup):
- Applying the 3,168 human corrections (`resource/linguistic_validation_2026_12_12/*_human_corrections.json`, owner/site review) and queueing the remaining 11 non-SEAR locales (`es, pt, fr, vi, lo, sw, ms, fil, ceb, zu, af`).
- Clinician-translator and native-speaker review of all machine drafts before
  anyone accepts them (`digitva-4vvhi`, including the 1,207 flagged SEAR items).
- Approval and activation of `kn` and `mr`, wiring and visibility of the UI packs.
- Translator approval of own languages (decided 2026-12-12) and migrations
  `c4e8a1f2b7d3` and `d7a4c2e9f1b8` at the next deploy.
- Vertex on staging only if the owner provides the key there.
- Known wording to confirm: Kannada "ಪ್ರತಿವಾದಿ" (means defendant) in existing
  human text for "respondent"; Khasi has no machine or Linguist coverage.

## Related

`docs/policy/ui-strings.md`, `docs/policy/va-form-project-configuration.md`,
`docs/policy/translator-access.md`, `docs/current-state/cli-reference.md`,
`docs/current-state/runtime-and-operations.md`,
`docs/kb/WHO_VA_2022_Docs/README.md`,
`docs/current-state/translation-semantic-defects.md`, `docs/current-state/translation-label-code-mismatches.md`.
