---
title: DigitVA overrides and extensions to the WHO VA form
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-12
---

# DigitVA overrides and extensions to the WHO VA form

DigitVA composes the WHO VA 2022 instrument with its own corrections and extension layers. An **override** changes an existing WHO field or group; an **extension** adds fields. A deployment choice list or translation is neither a clinical logic correction nor a new question. The original WHO XLSForm remains unchanged.

## Sources and scope

- WHO comparison baseline: `vendor/who-va-2022/WHOVA2022_XLS_form_for_ODK_nov2026.xlsx`, instrument V2.0, settings version `2026111301`, form ID `va_who_2022` (WHO's November 2026 release, adopted 2026-12-09 as `digitva-lakv`; see [VA form project configuration](va-form-project-configuration.md), "The reference form moves to WHO 2026111301"). The `2026081401` release (`2022whova_xls_form_for_odk_multilingual.xlsx`) remains the source of the five WHO translations. The older V1.1 workbook (`whova2022_xls_form_for_odk.xlsx`, version `2023072701`) is a historical reference only.
- ICMR comparison: `docs/kb/WHO_VA_2022_Docs/ND01_ICMRVA_WHOVA2022.xlsx`, settings version `ND01_ICMRVA_WHOVA2022_20251203`.
- UNSW sources: local `KA01_DS_WHOVA2022.xlsx` (20250726), `KL01_DS_WHOVA2022.xlsx` (20250625), `TR01_DS_WHOVA2022.xlsx` (20250526), under `docs/kb/WHO_VA_2022_Docs`. The local mapping confirms these belong to UNSW01. `NC01_DS_WHOVA2022` is also mapped but its workbook is unavailable locally; JIPMER is not treated as UNSW.
- Field matrix: `app/static/help/digitva-form-field-matrix.xlsx` (Field matrix, Read me, Sources, Rules and Choices sheets), displayed in Help → Data Collection. Source SHA256 values are recorded in the workbook.
- Runtime composition: `vendor/who-va-2022/src/instrument.ts` and `src/digitva-extension.ts`.
- Existing base adaptations: `vendor/who-va-2022/docs/xlsform-app-audit.md`, “Intentional runtime adaptations”.
- Layer configuration and deployment semantics: [VA form project configuration](va-form-project-configuration.md). DORIS proposal and generated ODK rows: `docs/kb/DORIS/who-va-2022-doris-consistency-proposal.md` and `docs/kb/WHO_VA_2022_Docs/odk-doris-support-rows.md`.

ND01 is the available ICMR workbook in this comparison; it must not be relabelled NC01. Workbook rows below are Excel row numbers. WHO and ND01 settings versions describe the source files, not a promise that either is the current ODK Central deployment.

## Overrides to existing WHO questions

| Field or group | WHO baseline | DigitVA behavior | Scope and reason |
|---|---|---|---|
| `Id10476` typed narrative | Required multiline text, relevant only when `string-length(${Id10476_audio})=0` (WHO survey row 88) | Required multiline text with no question-level relevance; visible with or without audio/image. Remove the audio hint that presents typing as a fallback | Always-on DigitVA core override in browser, server composition and generated project XLSForm. Matches ND01 row 109. The parent consent gate still applies. |
| `Id10365` birth weight above 4.5 kg | Constraint `not(selected(${Id10363}, 'no') and selected(${Id10365}, 'no'))` | Constraint omitted in the generated app base | Documented base adaptation; ND01 row 482 also omits it. Do not reintroduce the constraint by copying the WHO workbook. |
| `Id10382` duration in hours | `.>=0 and .<=99` | `(.>=0 and .<=98) or .=99` | Documented base adaptation makes the 99 code explicit; for integer inputs it accepts the same numeric set. |
| `Id10023_a`, `Id10023_b`, `Id10382` validation text | WHO messages | Clearer app English constraint messages | Documented interviewer-facing adaptation; date constraints remain unchanged. |
| `nmh` note placement | Direct child of `consented` | Inside `consented/injuries_accidents` | Documented runtime section adaptation. |
| `consented` label | WHO container label | `Interview completion` | Documented screen-label adaptation; consent relevance remains enforced. |
| `Id10366` recorded birth weight | WHO constraint | DORIS grams constraint 100–9999; acknowledgement `Id10366_confirm` outside 500–6000 | DORIS support browser override. Server re-derivation retains the looser WHO rule so valid browser answers survive. |
| `Id10308` pregnancy question | WHO requiredness | Required | DORIS A9; implemented browser behavior, proposal status remains `proposed` in the source block. |
| `Id10340` hysterectomy | WHO relevance | Asked only after a recorded pregnancy event, excluding the specified short injury interval | DORIS A10; implemented browser behavior, proposal status remains `proposed`. Exact expression is defined once in `DORIS_ID10340_RELEVANT`. Server retains WHO’s broader relevance. |

### Date of registration `Id10071` (owner decision 2026-10-24, `digitva-y5te`)

Always-on core override in `vendor/who-va-2022/src/instrument.ts` (`withRegistrationDateChecks`), so the server composition (`whoOverrides: false`) carries it too. WHO has no constraint on this field. The registration date cannot be in the future and cannot be before the date of death: the day (`Id10023`) when `Id10022` is yes, else only the year (`Id10024`, stored `YYYY-01-01`), so a same-year registration is never rejected. With no death date only the future check applies. Messages (en/hi): "Date of registration cannot be before the date of death." / "Date of registration cannot be in the future."

One constraint, two messages: the engine gained `constraintReasons` (question field; when `constraint` fails, the first reason whose own constraint fails supplies the message, else `constraintMessage`). The change alters the semantic signature, so the composed definition version moved from `2026081401-09bfef9a99` to `2026081401-0e105c1d52`. Drafts and submissions pinned to the older version keep it (the server's `_stored_rules(version)`, the phone's `translationsForDraft` pack fallback) and do not get the check. The server only records constraint disagreements (`derive_validation_errors`, `Id10071` / `constraint`); it never refuses a submission (digitva-cal.2).

### Death not before birth: `Id10024`, `Id10023_b` (owner decision 2026-10-24, `digitva-08bj`)

Always-on core overrides in `vendor/who-va-2022/src/instrument.ts` (`withDeathBirthChecks`), so the server composition (`whoOverrides: false`) carries them too; they use `constraintReasons`, so only the new check has its own message and every other failure keeps the field's existing one.

- **Year of death `Id10024`** (stored `YYYY-01-01`) cannot be before the year of birth. The compare is by year only and the same year is valid: infant and neonatal deaths fall in the birth year, so a strict "death after birth" would reject them. Birth is read from whichever source was recorded and is still on its branch: `Id10021` (when `Id10020` is yes), `dob_month_year` (stored `YYYY-MM-01`) or `dob_year` (`YYYY-01-01`), the last two when `Id10020` is no/ref and `dob_precision` names them. The WHO limits stay (`<= today`, `>= 1915`). The expression language has no year extraction, so the rule is "birth is before the next 1 January" (death year 1 January plus 365 days, 366 in a leap year; the leap pattern covers 1904-2099). With no birth recorded only the existing limits apply. Message (en/hi): "The year of death cannot be before the year of birth."
- **Exact date of death:** `Id10023_a` (asked when the full birth date is known) already has WHO's "on or after the date of birth" (`.>=${Id10021}`), same day valid; it is unchanged and keeps its combined WHO message. `Id10023_b` (asked when `Id10020` is no/ref) had only "not in the future", so it now also cannot be before `dob_month_year` or `dob_year` (the first of the month or year, so the same month or year is valid). Message (en/hi): "The date of death cannot be before the date of birth."; the future check keeps "Date of death cannot be in the future."

The change alters the semantic signature, so the composed definition version moved from `2026081401-5a091ba784` to `2026081401-7ee547b8e7`. Drafts and submissions pinned to the older version keep the old rules. The server only records constraint disagreements (`derive_validation_errors`); it never refuses a submission (digitva-cal.2).

### Duration cannot exceed the age at death (owner decisions 2026-12-10 and 2026-12-12, `digitva-x2qo`)

DigitVA's own capture only: Collect native, Collect web and web intake. The generated ODK XLSForm and the site forms keep WHO's rules. A site tester's 71-day-old (born 2026-10-01, died 2026-12-11) was accepted with fever 59 months, cough 22 months and chest pain 89 days; each of those now fails with "The duration is longer than the deceased lived (it exceeds the age at death)."

- **Mechanism.** Always-on core in `vendor/who-va-2022/src/instrument.ts` (`withDurationAgeCheck`), composed at runtime like `withDeathBirthChecks`; no entry in `resource/who_va_2022_deviations.json`, no instrument JSON rebuild, and no row in the ODK extension specs (`tooling/who-va-2022/build-odk-extension-rows.mjs` lists its `digitva_core` rows by hand). The calc `digitva_age_days_max` is the longest the deceased can have lived, in days:
  - exact dates known: WHO's `ageInDays` (death date minus birth date) plus one day, so a respondent who counts the day of birth is not refused (a 40-day-old reported ill for 41 days passes). This is one day of slack with exact dates (owner 2026-12-12);
  - otherwise the typed age, read only from the branch still selected (`age_group`, then `age_child_unit`), as the end of that unit: neonate days as typed, child days as typed, child months `(m + 1) × 30.4375 − 1`, child or adult years `(y + 1) × 365.25 − 1`;
  - empty when neither is known. Then the check is skipped.
- **Durations in days.** Days × 1, weeks × 7, months × 28, years × 365: the shortest each unit can be, so a duration that could be true is never refused. A 2-month answer (56 days) passes for a 71-day-old and 3 months (84) fails. Born 1 February and died 1 March (28 days), 1 month passes. Constraints only: no unit is hidden (no `choice_filter`).
- **Slack with a typed age.** A typed age is a floor (2 months typed means 2 to just under 3 months), so a duration up to about one unit more than the typed age passes. For example, 3 months passes for a typed 2-month-old, and 31 years of tobacco passes for a typed 30-year-old. Exact dates have only the one day of slack above. Accepted by the owner 2026-12-12.
- **The check** is added to each field's own constraint as `not(${digitva_age_days_max} >= 0) or <duration in days> <= ${digitva_age_days_max}`, with a `constraintReasons` entry so only this failure shows the new message. Every other failure keeps WHO's message. The messages carry English, Hindi (`hi`), Kannada (`kn`), Marathi (`mr`) and Tamil (`ta`), supplied by the Linguist. Bengali (`bn`), Malayalam (`ml`), Odia (`or`) and Khasi (`kha`) fall back to English until a native speaker checks them. The language packs (`vendor/who-va-2022/src/languages`) and the server's translation overlay carry only `constraintMessage`, not `constraintReasons`, so the translations are inline in `instrument.ts`, as the Hindi death and birth messages are.
- **Fields.** Unit given by the field:
  - days: `Id10120_1`, `Id10148_b`, `Id10154_a`, `Id10161_1`, `Id10167_b`, `Id10176`, `Id10182_a`, `Id10184_b`, `Id10197_a`, `Id10201_a`, `Id10205_a`, `Id10209_a`, `Id10216_b`, `Id10232_a`, `Id10234`, `Id10248_a`, `Id10250_a`, `Id10262_a`, `Id10266_a` and `Id10274_b`;
  - months: `Id10121`, `Id10148_c`, `Id10154_b`, `Id10162`, `Id10167_c`, `Id10182_b`, `Id10184_c`, `Id10198`, `Id10202`, `Id10206`, `Id10209_b`, `Id10232_b`, `Id10248_b`, `Id10250_b`, `Id10262_b`, `Id10266_b` and `Id10274_c`;
  - years: `Id10122` and `Id10163`.
  
  `Id10176` and `Id10234` keep their WHO codes 99 (don't know) and 88 (refused) exempt. `Id10216_b`'s 99 is a cap, not a code, so it is checked.
- **Fields where the unit comes from another answer.**
  - Tobacco `Id10413_d` and `Id10414_d`: months or years, from `Id10413_a` and `Id10414_a`.
  - The DORIS surgery unit `doris_surgery_when_unit`: the number comes first.
  - The social-autopsy steps `sa13`–`sa19`: days only. Their hours and minutes are not checked, although up to 999 hours (41 days) can be entered. Accepted by the owner 2026-12-12.
  - The unit questions `id10120_unit` and `id10161_unit` reject "years" when the deceased is under 1 year: "This is longer than the deceased has lived. For a child under 1 year, give the duration in days or months."
- **Not covered:**
  - neonate day fields (`Id10120_0`, `Id10148_a`, `Id10161_0`, `Id10167_a`, `Id10184_a`, `Id10274_a`, `Id10351`): WHO already bounds them by `ageInDaysNeonate`;
  - hours fields (`Id10179`, `Id10196`, `Id10216_a`, at most 23): child and adult only, so never more than the age;
  - `Id10179_1`: the owner's decision; it is bounded by `Id10176`;
  - adult-only fields whose limit is under 12 years (`Id10190_a/b`, `Id10213_a/b`, `Id10303`): they cannot exceed an adult's age;
  - pregnancy and labour lengths (`Id10309`, `Id10367`, `Id10332`, `Id10382`, `Id10106`): not part of the deceased's life after birth.
- **ODK and Collect records differ in data only.** ODK records never carry `digitva_age_days_max`, and may hold durations that Collect would refuse. Collect records carry the calc as one more calculated value. No field changes meaning.
- **Server.** The server composition (`whoOverrides: false`) carries the check. As with the other core checks, `derive_validation_errors` only records a disagreement (digitva-cal.2) and never refuses a submission. At submit (`app/services/web_intake/submission.py`, `build_final_payload`) a submission filled on a version the server served is judged by that version's stored rules (`_stored_rules(version)`). A submission from an unknown version, such as an older APK's bundled form, is judged by the current rules, so the server may record this check against it, but never refuses it. The composed definition version moves from `2026111301-7fb12ea9f6` to `2026111301-33f8055789`.
- **ODK parity tests.** `tests/services/test_xlsform_service.py` and `tests/test_odk_doris_rows.py` compare each extension row with the web rule after removing this check (`tests/web_only_rules.py`). The social-autopsy steps and the DORIS surgery unit are the only extension fields it touches.

### Free-text place questions: address hints (owner decision 2026-10-24, `digitva-xrqv`)

Interviewers wrote a category ("home", "hospital") into the address question `Id10057`. WHO question text stays unchanged; DigitVA adds a hint (en + hi) to each free-text place question, as an always-on core override in `vendor/who-va-2022/src/instrument.ts` (`PLACE_ADDRESS_HINTS`, `withPlaceAddressHint`). The new hint comes first; WHO's own English hint (if any) follows it. Labels, relevance, constraints and requiredness are untouched. Categorical place questions (`Id10058`, `doris_injury_place`) and "specify other" follow-ups (`sa06_a`) are not touched; `visit_address` already says an address is wanted.

| Question | English hint added | Hindi hint |
|---|---|---|
| `Id10054` place of birth | Write the name of the place of birth: village or town, and district. Do not write 'home' or 'hospital' here. | जन्म स्थान का नाम लिखें: गाँव या कस्बा और ज़िला। यहाँ 'घर' या 'अस्पताल' न लिखें। |
| `Id10055` usual residence | Write the address of the usual residence: village/ward or town, district, state. It is filled in from the registration; correct it if it is wrong. | सामान्य निवास का पता लिखें: गाँव/वार्ड या कस्बा, ज़िला, राज्य। यह पंजीकरण से भरा गया है; गलत हो तो सुधार दें। |
| `Id10057` place of death (address) | Write the address where the death happened: village/ward or town, district, state. Do not write 'home' or 'hospital' here — that is the next question. | मृत्यु जिस स्थान पर हुई उसका पता लिखें: गाँव/वार्ड या कस्बा, ज़िला, राज्य। यहाँ 'घर' या 'अस्पताल' न लिखें — वह अगला प्रश्न है। |
| `Id10072` place of registration | Write the name of the place or office where the death was registered (town and district), not a category. | जिस स्थान या कार्यालय में मृत्यु पंजीकृत हुई उसका नाम लिखें (कस्बा और ज़िला), कोई श्रेणी नहीं। |

Hints are part of the composed definition, so the version moved from `2026081401-0e105c1d52` to `2026081401-5a091ba784`; drafts pinned to the older version keep their old hints.

### Season of death: the interviewer answers it (owner decision 2026-11-05)

`Id10004` stays asked to the interviewer: interviewers are best placed to say whether the death happened in the wet or dry season. WHO's red hint ("Should be completed by the central office.") is removed in every language: an always-on core override in `vendor/who-va-2022/src/instrument.ts` sets `hint: {}`, and the Hindi and French pack entries (`vendor/who-va-2022/src/languages/hi.ts`, `fr.ts`) have no `hint` key. WHO's label, guidance, choices (Wet / Dry / Doesn't know), relevance, constraints and requiredness are kept verbatim in every language.

The composed definition version moved from `2026081401-65fa41ff53` to `2026081401-132dfd439e`; drafts pinned to the older version keep the old text.

### Defaults and prefill for new interviews (owner decision 2026-10-23)

Always-on core overrides in `vendor/who-va-2022/src/instrument.ts`, carried as `defaultValue` in the composed definition. The session applies a literal `defaultValue` only when the key is absent from the initial data, so prefill and saved answers win. They affect new interviews on the new definition version; drafts and saved answers pinned to an older version keep that version's definition and are untouched.

| Field | Behavior |
|---|---|
| `Id10051` | Default `yes`, so every question it gates stays asked |
| `Id10052` citizenship | Visible, no default |
| `Id10053` ethnicity | Default `-`, visible and editable |
| `Id10055` usual residence | Prefilled by the host (server `web_intake_service._prefill_from_death`, phone `cases.ts`): the case unit's code and name, then `; ` and the registration address, e.g. `PHC06 PHC name 2; <address>`; when the registration has no address, its Remarks text instead (sealed, opened like the address; owner decision 2026-10-24). Consent-covered: stripped under a refusal like the other covered fields |
| `Id10057` place of death | Never prefilled (empty), by the server, phone, or `createWhoVaInitialDataFromPrefill` |

### Interviewer's own details recalled (owner decision 2026-10-24)

In a new interview, `Id10010` (interviewer name), `Id10010a` (age), `Id10010b` (sex) and `Id10010c` (interviewer ID) are filled from the same signed-in interviewer's last interview, so they are not retyped. Only empty answers of a new draft are filled (never overwritten; never in a revision); the interviewer can edit them; nothing else is copied. The phone keeps the four answers in the signed-in user's own encrypted store each time a draft is saved; the browser keeps them in `localStorage` keyed by user id (no server storage; the details are the interviewer's own, not the respondent's). With no earlier interview, `Id10010` defaults to the account's display name and the rest stay empty. A prefill that already supplies one of these (a registered case's account name and id) wins. No "Filled from your last interview" hint is shown: the form engine has no hint for prefilled answers.

Owner decision 2026-11-14: the deceased's details (name, sex, age or dates of birth and death, and every other deceased answer) are filled only from the case's death report (the registration), never from an earlier interview of another death; a field the report lacks stays empty. Recall carries only the four interviewer answers above (`Id10010a` is the interviewer's age, `Id10010b` the interviewer's sex, not the deceased's). On the phone the interviewer's profile (name, age, sex) is applied first and the recall only fills what the profile lacks. The browser has no profile and keeps the recall.

The desktop station (`desktop/crates/digitva-db`) still prefills `Id10057` and `Id10051` from the organization path; it is not aligned (the station is paused and `cargo` is not available to test it).

`whoOverrides: false` in server composition disables the DORIS tightening, not the always-on typed-narrative correction. Requiredness is enforced by the form validator; server relevance processing must preserve `Id10476` alongside media.

Generated project XLSForms derive this narrative override from the composed web definition. Export retains required multiline text and clears the obsolete audio hint in every exported language. This applies to newly generated workbooks; existing ODK Central deployments need the updated form published. Web-only intake workflow and host-supplied identifiers still have their documented ODK equivalents rather than identical screen behavior.

### Equity extension: residence area type `residence_type` (owner decisions 2026-10-27)

WHO's `Id10055` records the place of usual residence as free text. Nothing in
the instrument says whether that place is rural or urban, and equity
reporting needs it. DigitVA adds it in a new project-enabled extension layer,
**`equity`**, placed right after `Id10055`. Other equity questions are added
to the same layer later. A project switches the layer on in its form options
like any other extension; it is off unless enabled.

- **Layer:** `equity` joins the `enabled_extensions` names.

- **Name and type:** `residence_type`, `select_one RESIDENCE_TYPE`, optional.
- **Question:** "Was the place where the deceased usually lived rural, urban
  or an urban slum?" Hindi: "मृतक जहाँ सामान्यतः रहते थे, वह स्थान ग्रामीण था,
  शहरी था या शहरी झुग्गी बस्ती?"
- **Choices:**
  - `rural`: Rural (village) / ग्रामीण (गाँव)
  - `urban`: Urban (town or city) / शहरी (कस्बा या शहर)
  - `urban_slum`: Urban slum or informal settlement / शहरी झुग्गी बस्ती
  - `dk`: Don't know / पता नहीं
- **Relevance:** the equity layer's own gate (see "Equity extension:
  placement and gate"). It is never required, so older drafts and revisions
  stay valid.
- **The answer is the household's own.** It is not the facility's.
  - The org unit's `area_type` (`docs/policy/organization-model.md`) is
    separate: the area a facility serves.
  - Reports prefer `residence_type` and fall back to the unit's area type
    only where the answer is blank or `dk`, labelled as such.
- **ODK projects:** DigitVA's own form gets the field. Projects that keep
  their own ODK XLSForm add the same name, list and choice values so their
  submissions report alike. A submission without it reads as not captured.
- **Earlier interviews** have no answer. Reports show them as not captured,
  never as a guess.

### Equity extension: equity questions for any country (owner decisions 2026-10-27)

The equity layer serves projects in any country.
- **Fixed codes:** question names and answer codes are the same everywhere,
  so data pools and compares across projects.
- **Configurable text:** wording that names a national programme or category
  is a project-level label override.
- **Country choice sets:** a question whose categories differ by country
  draws them from a country choice set chosen by the project's country.
- **The usual equity rules apply to every question:** optional, about the
  deceased only, with "Don't know" and "Prefer not to say" (shown as
  `dk` / `ref`), and no free text. The interviewer guide says to ask
  neutrally and never infer from name, surname or appearance. Reports are
  aggregate only, with cells under 5 shown as `<5`.

**Questions, after the residence questions:**

1. **`residence_type`:** rural, urban, urban slum or informal settlement,
   `dk`. The international term "informal settlement" sits beside "urban
   slum" in the label.
2. **`social_group`** (`select_one`): the population group used for equity
   statistics in that country.
   - **Country choice sets:**
     - India (NFHS categories): `sc` Scheduled Caste, `st` Scheduled Tribe
       (including PVTG), `obc` Other Backward Class, `general` none of these.
     - Default for other countries: `indigenous`, `ethnic_minority`,
       `majority`.
   - A project may define its own national set (for example from its census
     ethnicity list) in Project Setup. `dk` and `ref` are always added.
   - A project can switch the question off.
   - It does not replace WHO `Id10053` (ethnicity, free text), which stays
     as WHO has it.
   - **Personal data (owner 2026-11-12, `digitva-vii1`).** Among the equity
     answers only `social_group` (caste / ethnicity) is personal data. Every
     export that omits names and identifiers also omits `social_group`
     (`CSV_EXPORT_OMIT_PAYLOAD_FIELDS`), and a viewer without PII access does
     not see it; the other equity answers (`residence_type`,
     `vulnerable_group` and the rest) export normally. Equity reports stay
     aggregate as above.
3. **`vulnerable_group`** (`select_multiple`): did any of these apply to the
   deceased? The categories follow the UN "leave no one behind" groups:
   - `disability`: a person with a disability (physical, sensory,
     intellectual or psychosocial). One item, not the six-question
     Washington Group set.
   - `homeless`: homeless or destitute;
   - `migrant`: migrant worker, seasonal or from another region;
   - `displaced`: internally displaced person, refugee, asylum seeker or
     stateless;
   - `poverty_programme`: enrolled in the national poverty or food-security
     programme. The label names the programme per project: India "AAY or
     priority household ration card"; Mexico "Programa Bienestar"; and so on;
   - `elderly_alone`: older person living alone;
   - `female_head`: widow or woman heading the household alone;
   - `child_no_care`: child without parental care;
   - `gender_minority`: transgender or gender-diverse person;
   - `custody`: in prison or custody at the time of death;
   - `none`, `dk`, `ref`: each exclusive, so it cannot be ticked with others.
4. **`health_coverage`** (`select_multiple`, DHS-aligned): what health
   insurance did the deceased have? The codes follow the DHS Program
   health-insurance types (DHS indicators `AH_HINS_*`), so coverage among
   the deceased can be set against DHS population figures:
   - `social_security`: social security health insurance;
   - `government_scheme`: a tax-funded public scheme. The label names it per
     project: India "Ayushman Bharat PM-JAY or a state scheme", Mexico
     "IMSS-Bienestar". DHS folds these into "other" or a country-specific
     row; DigitVA keeps them separate because they matter most for equity;
   - `community_mutual`: mutual health organisation or community-based
     insurance (Tanzania iCHF);
   - `employer`: other employer-based insurance;
   - `private`: privately purchased commercial insurance;
   - `other`;
   - `none`, `dk`, `ref`: each exclusive.
5. **`religion`:** not included. It is very sensitive. A project that needs
   it asks for a policy change first.

Education (`Id10063`), marital status (`Id10059`) and occupation are
already in the WHO instrument and international. They feed equity reports
as they are.

**DHS Program alignment for comparison** (owner 2026-10-27). Reports group
answers into DHS's standard background characteristics, so VA deaths can be
compared with the population DHS describes for the same country and region:

- **Residence:** DHS urban/rural. `urban` and `urban_slum` count as urban,
  `rural` as rural. The slum split stays available inside "urban".
- **Education:** DHS levels. `Id10063` maps to no education, primary,
  secondary and higher.
- **Sex, age group and region** use the same bands as before.
- **Health insurance:** the DHS types above.
- **Wealth quintile:** not captured. DHS computes it from a household asset
  module, which the VA interview does not have. Wealth questions are
  answered "not captured", and `poverty_programme` is the closest proxy.
  Adding an asset module would be a separate decision.
- **Disability:** a single item, as above. DHS-8 uses the six-question
  Washington Group short set, and asking that about someone who has died, by
  proxy, is not validated. Comparisons with DHS disability figures are
  therefore indicative only.

**Using DHS figures:** an equity report can compare the share of deaths in
a group (rural, women, no insurance) with DHS's population share for that
country and region. A large gap points to under-reporting, or to excess
deaths, in that group. DHS figures come from the DHS Program API at report
time or from a cached copy. They are public, aggregate and need no consent.

### Equity extension: placement and gate (owner decision 2026-10-27)

**Placement.** The questions sit in WHO's additional demographic block of
"Information on the deceased" (`info_on_deceased`), each beside its nearest
WHO question:

- `social_group` after `Id10053` (ethnicity);
- `residence_type` after `Id10055` (place of usual residence);
- `vulnerable_group`, then `health_coverage`, after `Id10066` (occupation)
  and before `Id10061`/`Id10062` (parents' names).

The refusal profile is not here. It sits in the consent and outcome path,
after `Id10013` = no, beside the refusal visit note.

**Gate.**
- WHO asks this block only when `Id10051` ("Is there a need to collect
  additional demographic data?") is yes. The equity questions do not follow
  that gate. They are asked whenever the project has the `equity` layer on
  and consent was given, so enabling the layer always collects them.
- WHO's own questions keep their `Id10051` relevance unchanged.
- This supersedes "same relevance as `Id10055`" in the residence section
  above.

**Age and sex filters,** using WHO's `isNeonatal`, `isChild`, `isAdult` and
sex `Id10019`:
- `child_no_care`: neonates and children only;
- `female_head`: adult females only;
- `elderly_alone`: adults only;
- `custody` and `gender_minority`: children and adults.

If the form engine cannot filter single choices within a `select_multiple`,
each filtered choice becomes its own small yes/no question with that
relevance, under the same codes.

The engine has no per-choice relevance, so the five filtered codes are
separate yes/no/`dk`/`ref` questions named `vulnerable_group_<code>`
(`vulnerable_group_child_no_care`, `_female_head`, `_elderly_alone`,
`_gender_minority`, `_custody`) right after `vulnerable_group`, which keeps the
unfiltered codes. `none`, `dk` and `ref` are kept exclusive by a constraint on
`vulnerable_group` and `health_coverage`; `none` covers only the choices in
that question, not the split ones.

### Equity extension: refusal profile (owner decision 2026-10-27)

When WHO consent is refused (`Id10013` = no) or respondent data protection consent is refused, the equity layer records two fields only, so refusals
can be compared with completed interviews. Refusal bias is an equity
question in its own right: refusals that cluster in one group skew that
group's cause-of-death picture.

- **`refusal_age_group`** (`select_one`), using the analytics age bands so
  refusals and interviews line up in every report: `neonate` (under 28
  days), `child` (28 days to 14 years), `15_49y`, `50_64y`, `65_plus`,
  `unknown`.
- **`refusal_sex`** (`select_one`): `male`, `female`, `unknown`.
- **Where the values come from:**
  - For a registered death, both are prefilled from the death register
    (`deceased_sex`, age), and the interviewer only confirms.
  - Otherwise the interviewer records what is already known, or asks only
    these two things if the family is willing.
  - "Unknown" is always allowed. Nothing is required.
- **Nothing else is recorded:** no name, identifier, illness question or free
  text, visit note, attachment or coding. Essential consent and system audit metadata are retained; a data protection refusal does not fabricate `Id10013 = no`. An explicit later grant allows an unsent draft to resume with removed answers empty. Historic lawfully finalised submissions are not altered; withdrawal is separate.
- **Basis:** the respondent has refused consent, so this rests on minimal,
  non-identifying statistical recording of the deceased, not on the
  respondent's consent. It is flagged for the project's legal review
  (`digitva-athy`) and should be named in the study protocol.
- **Reporting:** aggregate only, with cells under 5 shown as `<5`. The
  analytics count table gains refusal age group and sex, so refusal-rate
  questions by gender, age and district become answerable.

## Interviewer assists (presentation only; owner decisions 2026-10-23, added 2026-10-24)

The form engine (`vendor/who-va-2022/src/ui/assists.ts`, wired in
`create-who-va-form.tsx`) suggests answers from other answers. These are **not**
changes to the WHO or DigitVA instrument: no question, choice, relevance or
constraint changes, WHO message text is unchanged, the definition hash is
unchanged, and nothing extra enters the payload (the form only calls
`setAnswer` on the question's own answer, and remembers in memory which ones
it filled). They act only on a question that is on screen, never on a locked
(read-only) one, and never over an answer the interviewer chose.

| Assist | Behavior | Beads |
|---|---|---|
| `age_group` from the dates | Unanswered: pre-select the group the dates give and show "Suggested from the dates". Exact dates (birth and death to the day): `ageInDays` with the WHO thresholds (27 days or fewer neonate, under 12 × 365.25 child, else adult). Year only (`dob_year`/`Id10024`, or a year with an exact date): the year difference, 13 or more adult, 1 to 11 child, 0 and 12 no suggestion. A month-precision birth: a group only when every day in the month range agrees. An answer that contradicts it asks "The dates suggest Child (about 4 years). Keep Adult?" with Keep / Use suggestion; Keep is remembered for that suggestion, a changed date asks again | `digitva-12ks` |
| Ages from exact dates | `age_neonate_days`, `age_child_unit` and its days/months/years number, `age_adult` are pre-filled when empty with "Calculated from the dates": child unit days up to 60 days, months under 24 months, else years; adult years floor(days / 365.25). Years only: unit Years and the year difference for child, `age_adult` for adult, hint "Estimate from the years"; never days or months. A number more than one unit away from the calculation asks to confirm like the group | `digitva-12ks` |
| Ages from a month of birth | Birth month and year with a death date (owner 2026-10-29): the shortest and longest possible age from the date bounds. When the whole range is one value in one unit (the child unit by the exact-date rule above), the unit and number are pre-filled with "Estimated from the dates" (born June 2022, died 6 October 2026: Child, 4 years). Otherwise nothing is filled and a non-blocking hint reads "The dates suggest about 1 year 2 months to 1 year 3 months". Never over a typed, chosen or locked answer | `digitva-7amd.11` |
| Boundary fixes | Shown under the WHO constraint message with a one-tap button: child days under 28 move to Neonate (`age_neonate_days`), child days over 60 switch to months (converted), child years 12 or more switch to Adult, neonate days over 27 switch to Child. The clearer wording is DigitVA's; the WHO message beside it is untouched | `digitva-12ks` |
| `narr_language` | Pre-selected from the typed narrative `Id10476`: Devanagari is Hindi (Marathi shares the script; change it by hand), Latin is English (Hinglish in Latin letters stays English), Bengali, Kannada and Malayalam scripts their language; an empty narrative takes the questionnaire language; only a language the question offers; only until the interviewer picks one | `digitva-v5zz` |
| Voice-typing tip | Under `Id10476`: "Tip: tap the microphone on your keyboard to dictate (Hindi or English)." The typed narrative stays a plain multiline input (never secure, no restricted keyboard) so the keyboard's microphone stays. An in-app Dictate button (on-device recognition only) is step 2 and needs its own policy first | `digitva-kkdb` |

Hindi strings for these are machine-drafted candidates (`src/languages/ui.ts`):
review before production.

## Extensions grouped by purpose

| Purpose | Fields or behavior | DigitVA layer | ND01 evidence and differences |
|---|---|---|---|
| Social autopsy | `sa01`–`sa19` and `sa_tu13`–`sa_tu19`, socioeconomic, reaching-care and event-chronology sections | `social_autopsy` | Added ND01 survey rows 115–152; absent from WHO base. |
| Narration language and handwritten narrative image | `narr_language`, `imagenarr` | `narration_language` | ND01 rows 106, 108. These are added fields, separate from the `Id10476` relevance override. Audio and image are optional; neither hides typed text. |
| Death summary capture | `ds_available`, `ds_count`, `ds_im1`–`ds_im5` | `death_summary` | ND01 rows 566–574; availability gate, required count 1–5, image slots gated by count. |
| Medical documents capture | `md_available`, `md_count`, `md_im1`–`md_im30` | `medical_records` | ND01 rows 578–610; availability gate, required count 1–30, image slots gated by count. |
| Medical certificate file | `custom_medical_certificate_upload` image/PDF attachment following `Id10473` | Always-on core | DigitVA addition; not a verbatim ND01 field. |
| DORIS certificate support | Date-of-birth precision, hours survived, injury date/place/context, maternal age/gestation, surgery and autopsy fields | `doris_support_whova_2022` | Additional DigitVA DORIS layer; these fields are not additions in the inspected ND01 workbook. See the DORIS proposal for A1–A10 decisions. |
| Intake instructions | Configured welcome card | `intake_screen` | Replaces ND01 `begin_screen`, introduction, instructions and confirmation trigger; does not reproduce these as survey questions. |
| Geography and collection identity | Organization/death-register supplied geography and identifiers | Core and geography host context | Replaces ND01 hardcoded choice lists and ID calculation with project configuration/server context. See project configuration policy. |
| Consent mode | `consent_mode` following WHO `Id10013` | Always-on core | Keeps WHO yes/no consent; records mode separately instead of ND01’s `telephonic_consent` answer value. |
| Equity | `residence_type` (rural, urban, urban slum, don't know) following WHO `Id10055` | `equity` | DigitVA addition (owner 2026-10-27) for equity reporting; WHO base and ND01 have no rural/urban question. Further equity questions join this layer. |
| Interview outcome and refusal visit note | `interview_outcome`, `visit_address`, `visit_date`, `visit_remarks` | Always-on core | Web workflow additions, not WHO or inspected ND01 questions. |
| ABHA identifiers | `abha_number`, `abha_address` | `abha` | DigitVA web extension, not inspected ND01 additions. |

Layers may be project-enabled or host supplied. The authoritative enablement rules are in the project configuration policy; this register does not make every optional extension mandatory.

## Organization and project identifier hierarchy

Organization projects add project-scoped unit attribution to the form payload. Each configured level contributes `org_<level_code>_code`, derived from the selected unit’s ancestors. These values support routing, reporting and access scope; they are supplied from the organization model, not re-entered as questionnaire answers. See [Organization model](organization-model.md) and [Project configuration](va-form-project-configuration.md), “Geography codes”.

`unit_code` is unique within a project, not merely within a level. Lower-level codes that repeat across parents use a parent prefix (for example `088_0123`); this is separate from the materialized organization path and from the case identifier. The human-readable death ID is `<unit_code or site_id>-<6 digits>`, assigned by a PostgreSQL sequence. Drafts and submissions retain internal UUIDs. Project, site, organization-unit, case and ODK identifiers must not be collapsed into one identifier.

DigitVA injects `Site`, `unique_id`, geography, hierarchy codes and submitter context at submission. ND01’s `unique_id` instead concatenates site, state, district, block and start-time components. Organization attribution is a DigitVA context extension, not an alteration of a WHO clinical response or a copy of ND01’s identifier calculation. The `geography` flag itself is currently documented as having no consumer; the injection follows host context and must not be described as newly enabled by that flag.

## Other WHO versus ND01 differences

These are observed source-file differences, not automatically approved DigitVA overrides.

| Difference | Exact ND01 behavior | DigitVA disposition |
|---|---|---|
| Presets `Id10002`, `Id10003` (rows 26–27) | Read-only, calculated `if(${survey_state}='21' and ${survey_district}='412','high','veryl')`, triggered by district | DigitVA supplies area presets from organization context; do not copy the hardcoded state/district formula. ND01 choices actually contain Haryana `06` and Faridabad `088`, so the source formula’s `high` branch is unreachable through those choices. |
| Consent (rows 37, 40) | Expanded consent statement, `select_one consent`; group accepts `yes` or `telephonic_consent` | DigitVA uses WHO yes/no plus separate consent mode. ND01 wording and answer value are not adopted wholesale. |
| Age metadata `Id10191` (row 301) | ND01 and WHO2026 both use `C_A`; older WHO2023 used `N` | Already corrected in WHO2026; not an ND01 override against the active baseline. |
| Read-only serialization | WHO `=TRUE()` versus ND01 Boolean true for `Id10120`, `Id10161`, `Id10197`, `Id10201`, `Id10205` | Equivalent intended read-only behavior, not five distinct clinical overrides. |
| Validation-message column | WHO `constraint_message::English (en)` becomes ND01 unqualified `constraint_message` | 85 messages move unchanged; `Id10365` loses its message along with its constraint. This is not mass removal of validation rules. |
| Site and geography choices | ND01, Haryana `06`, Faridabad `088`, blocks 1–3; district filter `state=${survey_state}` | Deployment configuration, not a WHO clinical-rule override. |
| Languages | WHO placeholders 1/2/3 replaced by `english` and `hindi`; Hindi survey/choice labels added | Project language configuration and translations. WHO choices’ French column is absent from ND01. |
| Collection metadata | Added `start`, `end`, `today`, `deviceid`; `unique_id`, display note and `site_individual_id`; `finalAgeInYears` | ODK metadata/identity additions. Do not impose ND01’s concatenated site/geography/time ID scheme on DigitVA identifiers. |
| Settings | Site-specific title/ID/version; instance name `concat(${unique_id},"_WHOVA2022")`; WHO `style=pages` absent | ODK packaging and display configuration, not clinical semantics. |

## Differences against WHO 2026 in the project workbooks

The matrix compares every named field/group across WHO2026, the all-on DigitVA Web composed artifact, ICMR ND01 and mapped UNSW KA01/KL01/TR01. The NC01 column is explicitly unverified. It records source presence, type, requiredness and exact question relevance; Rules and Choices retain the detailed expressions and source row numbers. Source files describe their own versions, not necessarily the currently published Central revision.

The summary below applies to **DigitVA Web and DigitVA-generated XLSForms**. Both keep typed narrative required and visible, support optional audio or a narrative image, apply shared WHO logic corrections, and include social autopsy, DORIS support and document-capture layers according to the same project configuration. Web navigation, draft storage and host-supplied identifier presentation have separate ODK implementations. The downloadable field matrix currently measures the Web composed artifact; it is not a full generated-XLSForm conformance comparison.

| Field or feature | WHO2026 | ND01 ICMR | UNSW KA01/KL01/TR01 | DigitVA Web and DigitVA-generated XLSForms |
|---|---|---|---|---|
| `Id10476` | Text shown only with empty audio | Always relevant | Always relevant | Always relevant under parent consent gate; required multiline |
| `Id10304` (WHO row 385) | `selected(${Id10334},'yes') or selected(${Id10305},'yes')` (new in `2026111301`) | Older rule on `Id10314`/`Id10306`/`Id10308`/`Id10310`/`Id10313`, row 444 | Same older rule, row 405 | WHO `2026111301` rule, adopted unchanged (`digitva-lakv`); ODK site forms keep the older rule until republished |
| `Id10304_a` (WHO row 386) | `selected(${Id10304},'yes')` (WHO's `2026111301` fix for #94) | Same, row 445 | Same, row 406 | Same; the `digitva-13x` deviation is retired |
| `Id10073` (WHO row 490) | `selected(${Id10069_a}, 'yes')` | Retains WHO rule | `false()`, row 510 | Retains WHO2026 rule; project suppression not copied |
| `Id10365` | Source constraint present | Omitted | Omitted | Omitted as documented base adaptation |
| Social autopsy | Absent | Present | Absent from these three source workbooks | Optional `social_autopsy` layer |
| Narrative image/language | Absent | Present | Present | Optional `narration_language` layer |
| Death summary and medical records | Absent | Present | Present | Separate optional layers |
| English guidance | WHO2026 populated guidance | Retained | 340 populated WHO guidance cells blank | Retained from WHO2026 |
| Consent | WHO yes/no statement | Expanded consent label and extra audio-consent value | Expanded site statement; WHO yes/no codes | WHO yes/no plus separate consent mode |

WHO2026 and older project versions also differ in seven English hints (`age_group`, `Id10167_units`, `Id10323`, `Id10324`, `Id10327`, `Id10462`, `Id10484`), and wording for `Id10262_a`, `Id10262_b`, `Id10370`, `deceased_CRVS`, `noteend`, `presets`. In particular WHO2026 says adult **12 years and above**, while the older project hint says **above 12**; pregnancy hints clarify applicability after at least six months and the period during/after delivery. These are source-version differences, not automatically approved overrides. Full literal wording is in Rules. Choice-label differences for `select_2/undetermined` and `select_533/singleton`, `twins`, `triplets` are in Choices; KA01 also differs on `select_534/more`.

Requiredness and appearance of matched question rows are unchanged across these project workbooks. ND01’s consent is a changed type/list, not a missing consent question. Clinical expressions are compared separately from translation columns, whitespace and equivalent read-only serialization.

## Known WHO logic issues retained

The existing audit identifies four constraints that reference values outside their actual choice lists: `Id10260`, `Id10414`, `Id10414_a`, `Id10414_b`. They remain preserved and evaluable but cannot fire for valid runtime choices. These are **documented unresolved source issues**, not completed DigitVA corrections. No correction is authorized merely by including an issue in this register.

## Maintenance and verification

Regenerate the comparison with `tooling/who-va-2022/build-form-comparison-matrix.py` using the document Python environment after rebuilding the composed instrument. It reads the XLSForms and composed artifact, emits the Help table and XLSX, and checks the saved workbook.

Change the composition/source definition, never patch generated artifacts by hand. Regenerate browser, server, composed-instrument and related reference artifacts through their build scripts. For every override, test the changed field with the trigger condition present and absent, check preservation of submitted answers, and record any deliberately looser server rule. Preserve the original WHO workbook and canonical WHO base when adding a DigitVA-only override.

The typed-narrative regression must cover two alternatives separately: typed text with saved audio, and typed text with a narrative image. Source-conformance tests continue to check the WHO base independently of DigitVA composition. See [Web intake policy](web-intake.md) for recording lifecycle and data preservation.

## Form colour theme (2026-10-24, digitva-klzc)

The engine UI is not an override of WHO content, but its look is host-controlled. `WhoVaForm` takes an optional `theme: FormTheme` (`vendor/who-va-2022/src/ui/theme.ts`: primary, onPrimary, primarySoft, accent, surface, surfaceAlt, border, borderStrong, text, textMuted, danger, dangerSoft, success, focus, scrim). Without it the engine renders as before: its own green palette on native and the `--who-2022-web-*` custom properties on web. With it, selected options, the answered check badge, Next/Complete, progress dots and lines, headings, banners, the native select and the section drawer take the host colours; pass a new object per light or dark mode.

- `theme.ts` is the only engine UI file allowed a colour literal (`vendor/who-va-2022/tests/form-theme.test.tsx` fails otherwise). Styles keep their default colours from it and name the theme colour in `withWebTheme(style, webTokens, themeColours?)`; the native and web primitives resolve those names against the context theme.
- Native defaults merged near-identical greens (four dark inks became `text`); web defaults are unchanged.
- DigitVA passes its `ui` tokens through `whoFormTheme` (`mobile/digitva-collect/src/whoWebTheme.ts`) on native (form, revision) and web (interview). Selected option and Next/Complete use the app primary, the answered check uses `success`; state is carried by the check glyph, the selected radio dot and the border, not hue alone. `mobile/digitva-collect/__tests__/who-form-theme-contrast.test.ts` holds every text pair at 4.5:1 and control edges at 3:1, light and dark.
