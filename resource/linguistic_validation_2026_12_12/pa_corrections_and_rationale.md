# Punjabi (`pa`) WHO 2022 VA Linguistic Validation — Corrections & Rationale

- **Instrument:** `WHO_2022_VA`
- **Locale:** `pa` (Punjabi) — SEAR Wave 7 / 11
- **Validation Date:** `2026-12-13`
- **Scope:** Complete row-by-row audit record of all **384** modified items out of **1,633** reference items (**377** modified pre-fix discrepancies + **7** sibling/Say-It-Aloud/Round-2 alignment rows: `Id10018|guidance_hint`, `Id10165|guidance_hint`, `Id10167_a|hint`, `Id10277|label`, `Id10319|hint`, `Id10464|label`, `vulnerable_group|hint`; note `4` `discrepancies.json` Rule #33 canonical constraint anchors — `Id10201_a`, `Id10232_a`, `Id10250_a`, `Id10262_a` `constraint_message` — already matched the unified string in dev DB with `0` edits required; **384 / 384** modified items passed post-fix blind back-translation in `verified_after_bt.json`; **0** missing items).
- **Source Separation & DB State:**
  - **Part 1 — Machine Draft Fixes Applied (`source = machine`):** **384** items (**377** modified discrepancies + **7** alignment/Round-2 rows) updated directly in dev DB `MapInstrumentTranslations` (backed up in `db_backup_pa.json`; `MasInstrumentLocales` remains `draft`, `is_active=False`, `version=0`; verified 1,633/1,633 machine rows pass `validate_translation_text`, `script_ok('pa')`, `0` unassigned `Cn` codepoints or CJK stops, `0` Gurmukhi digits `੦-੯`, `0` literal `\\n` escapes, `0` stray Latin outside whitelisted identifiers `(comment)`, `(mother_deliv)`, `(neonatal_childB)`, `name@abdm`, `"NA"`, `JPEG`/`PNG`/`PDF`, `0` banned bookish/calque/oblique-grammar hits, `${...}` and HTML tag parity, `(ਲਾਈਨ 1a)-(ਲਾਈਨ 1d)` parity, and `distinct_variants == 1` except intentional `Child`, `Id10208` vs `Id10209_units|guidance_hint`, and `Id10161|label` splits; source manifest: [`pa_machine_fixes.json`](./pa_machine_fixes.json)).
  - **Part 2 — Queued Human/Site Corrections (`source = imported / edited`):** **0** items (all `1,633` Punjabi rows in dev DB are `machine`-drafted; [`pa_human_corrections.json`](./pa_human_corrections.json) is empty `[]`, and `apply-corrections WHO_2022_VA` dry-run passes: `would apply 0, already 0, skipped (changed since) 0, failed 0`).
- **Post-Fix Verification:** **384 / 384** items verified `PASS` in blinded post-fix back-translation (**97** clinical/obstetric/tobacco/MCCOD/social-group/Say-It-Aloud `machine` items flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off prior to promotion out of `draft`).

## Summary Counts

| Group | Total Items | Pass (Pre-Fix) | Pre-Fix Defects | `CRITICAL_SEMANTIC` | `CLINICAL_VA_CONTEXT` | `MECHANICAL_DEFECT` | `GLOSSARY_REGISTER` | Total Fixes (incl. Alignments) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Machine (`machine`) — Applied in Dev DB | 1,633 | 1,252 (76.67%) | 381* | 94 | 147 | 74 | 66 | **384** *(377 modified + 7 alignments)* |
| Human (`imported` / `edited`) — Queued | 0 | — | 0 | 0 | 0 | 0 | 0 | **0** (`[]`) |
| **Total (`pa`)** | **1,633** | **1,252 (76.67%)** | **381*** | **94** | **147** | **74** | **66** | **384** *(384/384 verified)* |

> *\*`Id10201_a`, `Id10232_a`, `Id10250_a`, and `Id10262_a` `constraint_message` (`machine`) were flagged in `discrepancies.json` as Rule #33 canonical anchors already matching the unified string in dev DB (`0` edits required). Meanwhile, `7` sibling/Say-It-Aloud/Round-2 alignment rows (`Id10018|guidance_hint`, `Id10165|guidance_hint`, `Id10167_a|hint`, `Id10277|label`, `Id10319|hint`, `Id10464|label`, `vulnerable_group|hint`) were updated alongside the `377` modified discrepancies for **384** total fixes (`93` `CRITICAL_SEMANTIC`, `152` `CLINICAL_VA_CONTEXT`, `72` `MECHANICAL_DEFECT`, `67` `GLOSSARY_REGISTER`), all **384 / 384** verified `PASS` in `verified_after_bt.json`.*

## Part 1: Machine Draft Fixes Applied (`source = machine`, 384 items)

### M1. `choice / select_100/dk / label`
- **Item:** `choice / select_100/dk / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `ਪਤਾ ਨਹੀਂ ਹੈ`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `ਪਤਾ ਨਹੀਂ`
- **Verified Back-Translation (After):** `Don't know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice|label unification for "Doesn't know" -> 'ਪਤਾ ਨਹੀਂ'. (BT note: ਪਤਾ ਨਹੀਂ ਹੈ (Rule #33 variant: adds ਹੈ vs ਪਤਾ ਨਹੀਂ elsewhere!).)

### M2. `choice / units_3/DK / label`
- **Item:** `choice / units_3/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `ਪਤਾ ਨਹੀਂ ਹੈ`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `ਪਤਾ ਨਹੀਂ`
- **Verified Back-Translation (After):** `Don't know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice|label unification for "Doesn't know" -> 'ਪਤਾ ਨਹੀਂ'. (BT note: ਪਤਾ ਨਹੀਂ ਹੈ (Rule #33 variant: adds ਹੈ vs ਪਤਾ ਨਹੀਂ).)

### M3. `choice / units_4/DK / label`
- **Item:** `choice / units_4/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `ਪਤਾ ਨਹੀਂ ਹੈ`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `ਪਤਾ ਨਹੀਂ`
- **Verified Back-Translation (After):** `Don't know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice|label unification for "Doesn't know" -> 'ਪਤਾ ਨਹੀਂ'. (BT note: ਪਤਾ ਨਹੀਂ ਹੈ (Rule #33 variant: adds ਹੈ vs ਪਤਾ ਨਹੀਂ).)

### M4. `choice / units_5/DK / label`
- **Item:** `choice / units_5/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `ਪਤਾ ਨਹੀਂ ਹੈ`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `ਪਤਾ ਨਹੀਂ`
- **Verified Back-Translation (After):** `Don't know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice|label unification for "Doesn't know" -> 'ਪਤਾ ਨਹੀਂ'. (BT note: ਪਤਾ ਨਹੀਂ ਹੈ (Rule #33 variant: adds ਹੈ vs ਪਤਾ ਨਹੀਂ).)

### M5. `choice / select_502/wheezing / label`
- **Item:** `choice / select_502/wheezing / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Wheezing`
- **Previous Text:** `ਘਰਘਰਾਹਟ (ਸਾਹ ਲੈਣ ਵੇਲੇ ਸੀਟੀ ਦੀ ਆਵਾਜ਼)`
- **Blind Back-Translation (Before):** `Rattling/wheezing (whistling sound while breathing)`
- **Corrected Text:** `ਸਾਹ ਵਿੱਚੋਂ ਸਾਂ-ਸਾਂ ਜਾਂ ਸੀਟੀ ਦੀ ਆਵਾਜ਼ (ਵੀਜ਼ਿੰਗ)`
- **Verified Back-Translation (After):** `Whistling or wheezing sound in the breath (wheezing)`
- **Clinical / Verbal Autopsy Rationale:** Align 'Wheezing' choice label with select_501/wheezing ('ਸਾਹ ਵਿੱਚੋਂ ਸਾਂ-ਸਾਂ ਜਾਂ ਸੀਟੀ ਦੀ ਆਵਾਜ਼ (ਵੀਜ਼ਿੰਗ)'). (BT note: ਘਰਘਰਾਹਟ (ਸਾਹ ਲੈਣ ਵੇਲੇ ਸੀਟੀ ਦੀ ਆਵਾਜ਼) — Rule #33 drift vs select_501/wheezing ਸਾਹ ਵਿੱਚੋਂ ਸਾਂ-ਸਾਂ ਜਾਂ ਸੀਟੀ ਦੀ ਆਵਾਜ਼ (ਵੀਜ਼ਿੰਗ).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M6. `question / Id10023 / label`
- **Item:** `question / Id10023 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10023) When did (s)he die?`
- **Previous Text:** `(Id10023) ਉਹਨਾਂ ਦੀ ਮੌਤ ਕਦੋਂ ਹੋਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10023) When did he/she (respectful they) die?`
- **Corrected Text:** `(Id10023) ਉਨ੍ਹਾਂ ਦੀ ਮੌਤ ਕਦੋਂ ਹੋਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10023) When did they die?`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification with Id10023_a/Id10023_b. (BT note: Spelled ਉਹਨਾਂ (vs ਉਨ੍ਹਾਂ in Id10023_a/b).)

### M7. `question / Id10476_audio / label`
- **Item:** `question / Id10476_audio / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10476_audio) Thank you for your information. Now can you please tell me in your own words about the events that led to the death?`
- **Previous Text:** `(Id10476_audio) ਤੁਹਾਡੀ ਜਾਣਕਾਰੀ ਲਈ ਧੰਨਵਾਦ। ਕੀ ਹੁਣ ਤੁਸੀਂ ਕਿਰਪਾ ਕਰਕੇ ਆਪਣੇ ਸ਼ਬਦਾਂ ਵਿੱਚ ਉਹਨਾਂ ਘਟਨਾਵਾਂ ਬਾਰੇ ਦੱਸ ਸਕਦੇ ਹੋ ਜਿਨ੍ਹਾਂ ਕਾਰਨ ਮੌਤ ਹੋਈ?`
- **Blind Back-Translation (Before):** `(Id10476_audio) Thank you for your information. Could you now please tell in your own words about those events due to which death occurred?`
- **Corrected Text:** `(Id10476_audio) ਜਾਣਕਾਰੀ ਦੇਣ ਲਈ ਤੁਹਾਡਾ ਧੰਨਵਾਦ। ਕੀ ਹੁਣ ਤੁਸੀਂ ਕਿਰਪਾ ਕਰਕੇ ਆਪਣੇ ਸ਼ਬਦਾਂ ਵਿੱਚ ਉਹਨਾਂ ਘਟਨਾਵਾਂ ਬਾਰੇ ਦੱਸ ਸਕਦੇ ਹੋ ਜਿਨ੍ਹਾਂ ਕਰਕੇ ਉਹਨਾਂ ਦੀ ਮੌਤ ਹੋਈ?`
- **Verified Back-Translation (After):** `(Id10476_audio) Thank you for providing the information. Could you now please tell in your own words about the events that led to their [his/her] death?`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification with Id10476|label. (BT note: Slight wording drift vs Id10476.)

### M8. `question / Id10479 / label`
- **Item:** `question / Id10479 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10479) [Select any of the following words that were mentioned as present in the narrative.]`
- **Previous Text:** `(Id10479) [ਹੇਠਾਂ ਦਿੱਤੇ ਸ਼ਬਦਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਚੁਣੋ ਜਿਨ੍ਹਾਂ ਦਾ ਵੇਰਵੇ ਵਿੱਚ ਮੌਜੂਦ ਹੋਣ ਵਜੋਂ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਸੀ।]`
- **Blind Back-Translation (Before):** `(Id10479) [Select any of the words below that were mentioned as being present in the narrative.]`
- **Corrected Text:** `(Id10479) [ਹੇਠਾਂ ਦਿੱਤੇ ਸ਼ਬਦਾਂ ਵਿੱਚੋਂ ਉਹਨਾਂ ਨੂੰ ਚੁਣੋ ਜਿਨ੍ਹਾਂ ਦਾ ਜ਼ਿਕਰ ਵੇਰਵੇ ਵਿੱਚ ਕੀਤਾ ਗਿਆ ਸੀ।]`
- **Verified Back-Translation (After):** `(Id10479) [From the words given below, select those that were mentioned in the narrative/description.]`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification with Id10477/Id10478|label. (BT note: Slightly different wording from Id10477/10478.)

### M9. `question / Id10167 / label`
- **Item:** `question / Id10167 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10167) How long did the fast breathing last?`
- **Previous Text:** `(Id10167) ਤੇਜ਼ ਸਾਹ ਕਿੰਨੇ ਸਮੇਂ ਤੱਕ ਰਿਹਾ?`
- **Blind Back-Translation (Before):** `(Id10167) For how long did fast breathing last?`
- **Corrected Text:** `(Id10167) ਤੇਜ਼ ਸਾਹ ਚੱਲਣਾ ਕਿੰਨੇ ਸਮੇਂ ਤੱਕ ਰਿਹਾ?`
- **Verified Back-Translation (After):** `(Id10167) For how long did the fast breathing last?`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification with Id10167_units|label. (BT note: Says ਕਿੰਨੇ ਸਮੇਂ ਤੱਕ ('for how long') rather than 'how many days'.)

### M10. `question / Id10274 / label`
- **Item:** `question / Id10274 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10274) How many days after birth did the baby stop suckling?`
- **Previous Text:** `(Id10274) ਜਨਮ ਤੋਂ ਕਿੰਨੇ ਦਿਨਾਂ ਬਾਅਦ ਬੱਚੇ ਨੇ ਦੁੱਧ ਚੁੰਘਣਾ ਬੰਦ ਕੀਤਾ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10274) How many days after birth did the baby stop suckling milk?`
- **Corrected Text:** `(Id10274) ਜਨਮ ਤੋਂ ਕਿੰਨੇ ਦਿਨਾਂ ਬਾਅਦ ਬੱਚੇ ਨੇ ਦੁੱਧ ਚੁੰਘਣਾ ਬੰਦ ਕਰ ਦਿੱਤਾ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10274) How many days after birth did the baby stop suckling milk?`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification with Id10274_a|label.

### M11. `question / Id10389 / label`
- **Item:** `question / Id10389 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10389) Was the delivery a Caesarean section?`
- **Previous Text:** `(Id10389) ਕੀ ਜਣੇਪਾ ਸਿਜ਼ੇਰੀਅਨ (ਅਪਰੇਸ਼ਨ ਰਾਹੀਂ) ਹੋਇਆ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10389) Did the delivery take place by Caesarean (through operation)?`
- **Corrected Text:** `(Id10389) ਕੀ ਜਣੇਪਾ ਸਿਜ਼ੇਰੀਅਨ ਸੈਕਸ਼ਨ (ਅਪਰੇਸ਼ਨ ਰਾਹੀਂ) ਹੋਇਆ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10389) Did the delivery take place by Caesarean section (through operation)?`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification with Id10344|label.

### M12. `question / Id10342 / label`
- **Item:** `question / Id10342 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10342) Was the delivery normal vaginal, without forceps or vacuum?`
- **Previous Text:** `(Id10342) ਕੀ ਜਣੇਪਾ ਫੋਰਸੈਪਸ (ਚਿਮਟੇ) ਜਾਂ ਵੈਕਿਊਮ ਤੋਂ ਬਿਨਾਂ, ਸਧਾਰਨ ਕੁਦਰਤੀ (ਯੋਨੀ ਰਾਹੀਂ) ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10342) Was the delivery normal natural (vaginal), without forceps (tongs) or vacuum?`
- **Corrected Text:** `(Id10342) ਕੀ ਜਣੇਪਾ ਫੋਰਸੈਪਸ (ਚਿਮਟੇ) ਜਾਂ ਵੈਕਿਊਮ (ਖਿੱਚਣ ਵਾਲੇ ਕੱਪ) ਤੋਂ ਬਿਨਾਂ, ਸਧਾਰਨ ਕੁਦਰਤੀ (ਯੋਨੀ ਰਾਹੀਂ) ਸੀ?`
- **Verified Back-Translation (After):** `(Id10342) Was the delivery a normal natural (vaginal) one, without forceps (tongs) or vacuum (suction/pulling cup)?`
- **Clinical / Verbal Autopsy Rationale:** Gloss vacuum + align Id10342/Id10387. (BT note: ਵੈਕਿਊਮ transliterated without native gloss (ਫੋਰਸੈਪਸ is glossed as ਚਿਮਟੇ).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M13. `question / Id10387 / label`
- **Item:** `question / Id10387 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10387) Was the delivery normal vaginal, without forceps or vacuum?`
- **Previous Text:** `(Id10387) ਕੀ ਜਣੇਪਾ ਬਿਨਾਂ ਕਿਸੇ ਚਿਮਟੀ (ਫੋਰਸੇਪਸ) ਜਾਂ ਵੈਕਿਊਮ ਦੀ ਵਰਤੋਂ ਦੇ ਸਧਾਰਨ ਕੁਦਰਤੀ ਤਰੀਕੇ ਨਾਲ ਹੋਇਆ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10387) Did the delivery take place in a normal natural way without using any tongs/forceps (forceps) or vacuum?`
- **Corrected Text:** `(Id10387) ਕੀ ਜਣੇਪਾ ਫੋਰਸੈਪਸ (ਚਿਮਟੇ) ਜਾਂ ਵੈਕਿਊਮ (ਖਿੱਚਣ ਵਾਲੇ ਕੱਪ) ਤੋਂ ਬਿਨਾਂ, ਸਧਾਰਨ ਕੁਦਰਤੀ (ਯੋਨੀ ਰਾਹੀਂ) ਸੀ?`
- **Verified Back-Translation (After):** `(Id10387) Was the delivery a normal natural (vaginal) one, without forceps (tongs) or vacuum (suction/pulling cup)?`
- **Clinical / Verbal Autopsy Rationale:** Gloss vacuum, restore vaginal phrasing, and align Id10342/Id10387. (BT note: ਕੁਦਰਤੀ ਤਰੀਕੇ ਨਾਲ ('in a natural way' — omits explicit 'vaginal' ਰਸਤੇ vs Id10388 which says ਕੁਦਰਤੀ ਰਸਤੇ ਰਾਹੀਂ; also ਵੈਕਿਊਮ unglossed).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M14. `question / Id10343 / label`
- **Item:** `question / Id10343 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10343) Was the delivery vaginal, with forceps or vacuum?`
- **Previous Text:** `(Id10343) ਕੀ ਜਣੇਪਾ ਫੋਰਸੈਪਸ (ਚਿਮਟੇ) ਜਾਂ ਵੈਕਿਊਮ ਦੀ ਮਦਦ ਨਾਲ, ਯੋਨੀ ਰਾਹੀਂ ਹੋਇਆ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10343) Did the delivery take place vaginally, with the help of forceps (tongs) or vacuum?`
- **Corrected Text:** `(Id10343) ਕੀ ਜਣੇਪਾ ਫੋਰਸੈਪਸ (ਚਿਮਟੇ) ਜਾਂ ਵੈਕਿਊਮ (ਖਿੱਚਣ ਵਾਲੇ ਕੱਪ) ਦੀ ਮਦਦ ਨਾਲ, ਯੋਨੀ (ਜਨਮ ਨਲੀ) ਰਾਹੀਂ ਹੋਇਆ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10343) Did the delivery take place through the vagina (birth canal), with the help of forceps (tongs) or vacuum (suction/pulling cup)?`
- **Clinical / Verbal Autopsy Rationale:** Gloss vacuum + align Id10343/Id10388. [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M15. `question / Id10388 / label`
- **Item:** `question / Id10388 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10388) Was the delivery vaginal, with forceps or vacuum?`
- **Previous Text:** `(Id10388) ਕੀ ਜਣੇਪਾ ਚਿਮਟੀ (ਫੋਰਸੇਪਸ) ਜਾਂ ਵੈਕਿਊਮ ਦੀ ਮਦਦ ਨਾਲ ਕੁਦਰਤੀ ਰਸਤੇ ਰਾਹੀਂ ਹੋਇਆ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10388) Did the delivery take place through the natural passage (vaginal) with the help of tongs/forceps (forceps) or vacuum?`
- **Corrected Text:** `(Id10388) ਕੀ ਜਣੇਪਾ ਫੋਰਸੈਪਸ (ਚਿਮਟੇ) ਜਾਂ ਵੈਕਿਊਮ (ਖਿੱਚਣ ਵਾਲੇ ਕੱਪ) ਦੀ ਮਦਦ ਨਾਲ, ਯੋਨੀ (ਜਨਮ ਨਲੀ) ਰਾਹੀਂ ਹੋਇਆ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10388) Did the delivery take place through the vagina (birth canal), with the help of forceps (tongs) or vacuum (suction/pulling cup)?`
- **Clinical / Verbal Autopsy Rationale:** Gloss vacuum, fix 'ਕੁਦਰਤੀ ਰਸਤੇ', and align Id10343/Id10388. [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M16. `question / md_im3 / label`
- **Item:** `question / md_im3 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 03`
- **Previous Text:** `ਡਾਕਟਰੀ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 03`
- **Blind Back-Translation (Before):** `Medical (daktari) document image 03`
- **Corrected Text:** `ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 03`
- **Verified Back-Translation (After):** `Image/photo of medical document 03`
- **Clinical / Verbal Autopsy Rationale:** Align md_im1..30 series to 'ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ'. (BT note: Uses ਡਾਕਟਰੀ instead of ਮੈਡੀਕਲ.)

### M17. `question / md_im4 / label`
- **Item:** `question / md_im4 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 04`
- **Previous Text:** `ਡਾਕਟਰੀ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 04`
- **Blind Back-Translation (Before):** `Medical (daktari) document image 04`
- **Corrected Text:** `ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 04`
- **Verified Back-Translation (After):** `Image/photo of medical document 04`
- **Clinical / Verbal Autopsy Rationale:** Align md_im1..30 series to 'ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ'.

### M18. `question / md_im5 / label`
- **Item:** `question / md_im5 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 05`
- **Previous Text:** `ਡਾਕਟਰੀ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 05`
- **Blind Back-Translation (Before):** `Medical (daktari) document image 05`
- **Corrected Text:** `ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 05`
- **Verified Back-Translation (After):** `Image/photo of medical document 05`
- **Clinical / Verbal Autopsy Rationale:** Align md_im1..30 series to 'ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ'.

### M19. `question / md_im6 / label`
- **Item:** `question / md_im6 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 06`
- **Previous Text:** `ਡਾਕਟਰੀ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 06`
- **Blind Back-Translation (Before):** `Medical (daktari) document image 06`
- **Corrected Text:** `ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 06`
- **Verified Back-Translation (After):** `Image/photo of medical document 06`
- **Clinical / Verbal Autopsy Rationale:** Align md_im1..30 series to 'ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ'.

### M20. `question / md_im7 / label`
- **Item:** `question / md_im7 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 07`
- **Previous Text:** `ਡਾਕਟਰੀ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 07`
- **Blind Back-Translation (Before):** `Medical (daktari) document image 07`
- **Corrected Text:** `ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 07`
- **Verified Back-Translation (After):** `Image/photo of medical document 07`
- **Clinical / Verbal Autopsy Rationale:** Align md_im1..30 series to 'ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ'.

### M21. `question / md_im8 / label`
- **Item:** `question / md_im8 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 08`
- **Previous Text:** `ਡਾਕਟਰੀ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 08`
- **Blind Back-Translation (Before):** `Medical (daktari) document image 08`
- **Corrected Text:** `ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 08`
- **Verified Back-Translation (After):** `Image/photo of medical document 08`
- **Clinical / Verbal Autopsy Rationale:** Align md_im1..30 series to 'ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ'.

### M22. `question / md_im9 / label`
- **Item:** `question / md_im9 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 09`
- **Previous Text:** `ਡਾਕਟਰੀ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 09`
- **Blind Back-Translation (Before):** `Medical (daktari) document image 09`
- **Corrected Text:** `ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 09`
- **Verified Back-Translation (After):** `Image/photo of medical document 09`
- **Clinical / Verbal Autopsy Rationale:** Align md_im1..30 series to 'ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ'.

### M23. `question / md_im28 / label`
- **Item:** `question / md_im28 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 28`
- **Previous Text:** `ਡਾਕਟਰੀ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 28`
- **Blind Back-Translation (Before):** `Medical (daktari) document image 28`
- **Corrected Text:** `ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 28`
- **Verified Back-Translation (After):** `Image/photo of medical document 28`
- **Clinical / Verbal Autopsy Rationale:** Align md_im1..30 series to 'ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ'. (BT note: Uses ਡਾਕਟਰੀ instead of ਮੈਡੀਕਲ.)

### M24. `question / md_im29 / label`
- **Item:** `question / md_im29 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 29`
- **Previous Text:** `ਡਾਕਟਰੀ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 29`
- **Blind Back-Translation (Before):** `Medical (daktari) document image 29`
- **Corrected Text:** `ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 29`
- **Verified Back-Translation (After):** `Image/photo of medical document 29`
- **Clinical / Verbal Autopsy Rationale:** Align md_im1..30 series to 'ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ'.

### M25. `question / md_im30 / label`
- **Item:** `question / md_im30 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 30`
- **Previous Text:** `ਡਾਕਟਰੀ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 30`
- **Blind Back-Translation (Before):** `Medical (daktari) document image 30`
- **Corrected Text:** `ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ 30`
- **Verified Back-Translation (After):** `Image/photo of medical document 30`
- **Clinical / Verbal Autopsy Rationale:** Align md_im1..30 series to 'ਮੈਡੀਕਲ ਦਸਤਾਵੇਜ਼ ਦੀ ਤਸਵੀਰ'.

### M26. `question / Id10464 / label`
- **Item:** `question / Id10464 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10464) [Record the immediate cause of death from the certificate (line 1a)]`
- **Previous Text:** `(Id10464) [ਸਰਟੀਫਿਕੇਟ ਤੋਂ ਮੌਤ ਦਾ ਤੁਰੰਤ ਕਾਰਨ ਦਰਜ ਕਰੋ (ਲਾਈਨ 1a)]`
- **Blind Back-Translation (Before):** `(Id10464) [Record the immediate cause of death from the certificate (line 1a)]`
- **Corrected Text:** `(Id10464) [ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਤੋਂ ਮੌਤ ਦਾ ਤੁਰੰਤ ਕਾਰਨ ਦਰਜ ਕਰੋ (ਲਾਈਨ 1a)]`
- **Verified Back-Translation (After):** `(Id10464) [Record the immediate cause of death from the death certificate (line 1a)]`
- **Clinical / Verbal Autopsy Rationale:** Align certificate phrasing across MCCOD line labels 1a-1d.

### M27. `question / Id10125 / hint`
- **Item:** `question / Id10125 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis (ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ)) made by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Says 'ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ' ('during the final illness', omitting 'or earlier'!). Also multiple wording variants across Id10125..Id10144.)

### M28. `question / Id10126 / hint`
- **Item:** `question / Id10126 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about an examination/diagnosis made by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Omits 'or earlier' ('ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'); omits '(ਡਾਇਗਨੋਸਿਸ)'.)

### M29. `question / Id10127 / hint`
- **Item:** `question / Id10127 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about an examination/diagnosis made by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10126|hint; omits 'or earlier'.)

### M30. `question / Id10128 / hint`
- **Item:** `question / Id10128 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about an examination/diagnosis made by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10126|hint; omits 'or earlier'.)

### M31. `question / Id10129 / hint`
- **Item:** `question / Id10129 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about an examination/diagnosis made by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10126|hint; omits 'or earlier'.)

### M32. `question / Id10482 / hint`
- **Item:** `question / Id10482 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਿਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about an examination/diagnosis made by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/diagnosis (diagnosis) made by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Variant using 'ਯਾਦ ਦਿਵਾਓ' and 'ਮਾਹਿਰ'; omits 'or earlier'.)

### M33. `question / Id10483 / hint`
- **Item:** `question / Id10483 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਿਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about an examination/diagnosis made by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/diagnosis (diagnosis) made by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10482|hint; omits 'or earlier'.)

### M34. `question / Id10130 / hint`
- **Item:** `question / Id10130 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about an examination/diagnosis made by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10126|hint; omits 'or earlier'.)

### M35. `question / Id10131 / hint`
- **Item:** `question / Id10131 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about an examination/diagnosis made by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Variant with 'ਆਖਰੀ' (without nukta); omits 'or earlier'.)

### M36. `question / Id10132 / hint`
- **Item:** `question / Id10132 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about an examination/diagnosis made by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10131|hint; omits 'or earlier'.)

### M37. `question / Id10133 / hint`
- **Item:** `question / Id10133 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about an examination/diagnosis made by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10131|hint; omits 'or earlier'.)

### M38. `question / Id10134 / hint`
- **Item:** `question / Id10134 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਪੁਸ਼ਟੀ (ਜਾਂਚ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a confirmation (examination/diagnosis) made by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Variant using 'ਸਿਹਤ ਪੇਸ਼ੇਵਰ' and 'ਪੁਸ਼ਟੀ (ਜਾਂਚ)'; omits 'or earlier'.)

### M39. `question / Id10135 / hint`
- **Item:** `question / Id10135 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਪੁਸ਼ਟੀ (ਜਾਂਚ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a confirmation (examination/diagnosis) made by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10134|hint; omits 'or earlier'.)

### M40. `question / Id10136 / hint`
- **Item:** `question / Id10136 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਪੁਸ਼ਟੀ (ਜਾਂਚ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a confirmation (examination/diagnosis) made by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10134|hint; omits 'or earlier'.)

### M41. `question / Id10137 / hint`
- **Item:** `question / Id10137 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਪੁਸ਼ਟੀ (ਜਾਂਚ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a confirmation (examination/diagnosis) made by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10134|hint; omits 'or earlier'.)

### M42. `question / Id10138 / hint`
- **Item:** `question / Id10138 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਜਾਂਚ ਕੀਤੀ ਗਈ ਬਿਮਾਰੀ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a disease diagnosed by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Variant using 'ਯਾਦ ਕਰਵਾਓ' and 'ਜਾਂਚ ਕੀਤੀ ਗਈ ਬਿਮਾਰੀ'; omits 'or earlier'.)

### M43. `question / Id10139 / hint`
- **Item:** `question / Id10139 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਜਾਂਚ ਕੀਤੀ ਗਈ ਬਿਮਾਰੀ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a disease diagnosed by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10138|hint; omits 'or earlier'.)

### M44. `question / Id10140 / hint`
- **Item:** `question / Id10140 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਜਾਂਚ ਕੀਤੀ ਗਈ ਬਿਮਾਰੀ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a disease diagnosed by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10138|hint; omits 'or earlier'.)

### M45. `question / Id10141 / hint`
- **Item:** `question / Id10141 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮੀ ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਪਛਾਣੀ ਗਈ ਬਿਮਾਰੀ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a disease identified/diagnosed by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Variant using 'ਸਿਹਤ ਕਰਮੀ' and 'ਵੱਲੋਂ ਪਛਾਣੀ ਗਈ ਬਿਮਾਰੀ'; omits 'or earlier'.)

### M46. `question / Id10142 / hint`
- **Item:** `question / Id10142 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮੀ ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਪਛਾਣੀ ਗਈ ਬਿਮਾਰੀ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a disease identified/diagnosed by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/diagnosis (diagnosis) done by a doctor, health worker, or other health professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10141|hint; omits 'or earlier'.)

### M47. `question / Id10143 / hint`
- **Item:** `question / Id10143 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮੀ ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਪਛਾਣੀ ਗਈ ਬਿਮਾਰੀ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a disease identified/diagnosed by a doctor, health worker, or other health expert during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/diagnosis (diagnosis) done by a doctor, health worker, or other health professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Same variant as Id10141|hint; omits 'or earlier'.)

### M48. `question / Id10144 / hint`
- **Item:** `question / Id10144 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about an examination/diagnosis made by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about an examination/diagnosis (diagnosis) done by a doctor, health worker, or other health professional during or before the final illness.`
- **Clinical / Verbal Autopsy Rationale:** Add lifetime 'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ' ('or earlier') + Rule #33 unification across all 22 chronic diagnosis hints. (BT note: Variant using 'ਸਿਹਤ ਪੇਸ਼ੇਵਰ' and 'ਕੀਤੀ ਗਈ ਜਾਂਚ'; omits 'or earlier'.)

### M49. `question / Id10053 / hint`
- **Item:** `question / Id10053 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਤਾਂ “-“ ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `If this information is not available, enter “-“.`
- **Corrected Text:** `ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-” ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `If this information is not available, enter “-”.`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed quote pair '“-“' -> '“-”' and unify hint phrasing.

### M50. `question / Id10070 / hint`
- **Item:** `question / Id10070 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-“ ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `If this information is not available, enter “-“.`
- **Corrected Text:** `ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-” ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `If this information is not available, enter “-”.`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed quote pair '“-“' -> '“-”' and unify hint phrasing. (BT note: Has a comma ('ਹੈ, ਤਾਂ') vs Id10053|hint without comma ('ਹੈ ਤਾਂ').)

### M51. `question / Id10072 / hint`
- **Item:** `question / Id10072 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-“ ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `If this information is not available, enter “-“.`
- **Corrected Text:** `ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-” ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `If this information is not available, enter “-”.`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed quote pair '“-“' -> '“-”' and unify hint phrasing.

### M52. `question / Id10054 / hint`
- **Item:** `question / Id10054 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Specify here village and district. A question on the facility and circumstances will be asked later. Enter a “-“ if this information is not available.`
- **Previous Text:** `ਇੱਥੇ ਪਿੰਡ ਅਤੇ ਜ਼ਿਲ੍ਹਾ ਦੱਸੋ। ਸਿਹਤ ਕੇਂਦਰ ਅਤੇ ਹਾਲਾਤਾਂ ਬਾਰੇ ਸਵਾਲ ਬਾਅਦ ਵਿੱਚ ਪੁੱਛਿਆ ਜਾਵੇਗਾ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਤਾਂ “-“ ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `State the village and district here. The question about the health facility and circumstances will be asked later. If this information is not available, enter “-“.`
- **Corrected Text:** `ਇੱਥੇ ਪਿੰਡ ਅਤੇ ਜ਼ਿਲ੍ਹਾ ਦੱਸੋ। ਸਿਹਤ ਕੇਂਦਰ ਅਤੇ ਹਾਲਾਤਾਂ ਬਾਰੇ ਸਵਾਲ ਬਾਅਦ ਵਿੱਚ ਪੁੱਛਿਆ ਜਾਵੇਗਾ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-” ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `State the village and district here. The question about the health facility/centre and circumstances will be asked later. If this information is not available, enter “-”.`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed quote pair '“-“' -> '“-”'.

### M53. `question / Id10073 / hint`
- **Item:** `question / Id10073 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Record the National Identification Number. For newborns that have no ID number, use the mother’s ID. If the mother’s ID is not available, use the father’s ID. If this information is unknown or not available, enter “-“. Note whose ID was entered in the blank after the ID has been recorded.`
- **Previous Text:** `ਰਾਸ਼ਟਰੀ ਪਛਾਣ ਨੰਬਰ ਦਰਜ ਕਰੋ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ ਜਿਨ੍ਹਾਂ ਕੋਲ ਕੋਈ ਆਈ.ਡੀ. ਨੰਬਰ ਨਹੀਂ ਹੈ, ਮਾਂ ਦੀ ਆਈ.ਡੀ. ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ ਮਾਂ ਦੀ ਆਈ.ਡੀ. ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ ਪਿਤਾ ਦੀ ਆਈ.ਡੀ. ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਅਣਜਾਣ ਹੈ ਜਾਂ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-“ ਦਰਜ ਕਰੋ। ਆਈ.ਡੀ. ਦਰਜ ਕਰਨ ਤੋਂ ਬਾਅਦ ਖਾਲੀ ਥਾਂ ਵਿੱਚ ਨੋਟ ਕਰੋ ਕਿ ਕਿਸ ਦੀ ਆਈ.ਡੀ. ਦਰਜ ਕੀਤੀ ਗਈ ਸੀ।`
- **Blind Back-Translation (Before):** `Enter the national identification number. For newborn babies who do not have an ID number, use the mother's ID. If the mother's ID is not available, use the father's ID. If this information is unknown or not available, enter “-“. After entering the ID, note in the blank space whose ID was entered.`
- **Corrected Text:** `ਰਾਸ਼ਟਰੀ ਪਛਾਣ ਨੰਬਰ ਦਰਜ ਕਰੋ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ ਜਿਨ੍ਹਾਂ ਕੋਲ ਕੋਈ ਆਈ.ਡੀ. ਨੰਬਰ ਨਹੀਂ ਹੈ, ਮਾਂ ਦੀ ਆਈ.ਡੀ. ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ ਮਾਂ ਦੀ ਆਈ.ਡੀ. ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ ਪਿਤਾ ਦੀ ਆਈ.ਡੀ. ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਅਣਜਾਣ ਹੈ ਜਾਂ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-” ਦਰਜ ਕਰੋ। ਆਈ.ਡੀ. ਦਰਜ ਕਰਨ ਤੋਂ ਬਾਅਦ ਖਾਲੀ ਥਾਂ ਵਿੱਚ ਨੋਟ ਕਰੋ ਕਿ ਕਿਸ ਦੀ ਆਈ.ਡੀ. ਦਰਜ ਕੀਤੀ ਗਈ ਸੀ।`
- **Verified Back-Translation (After):** `Enter the national identification number. For newborn babies who do not have any ID number, use the mother's ID. If the mother's ID is not available, use the father's ID. If this information is unknown or not available, enter “-”. After entering the ID, note in the blank space whose ID was entered.`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed quote pair '“-“' -> '“-”'. (BT note: Transliterates ID as 'ਆਈ.ਡੀ.'.)

### M54. `question / Id10083 / hint`
- **Item:** `question / Id10083 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `ਇਸ ਵਿੱਚ ਹਾਦਸੇ ਅਤੇ ਉਹ ਮਾਮਲੇ ਸ਼ਾਮਲ ਹਨ ਜਿੱਥੇ ਇਹ ਅਣਜਾਣ ਹੈ ਕਿ ਕੀ ਇਹ ਇੱਕ ਹਾਦਸਾ ਸੀ ਜਾਂ ਜਾਣਬੁੱਝ ਕੇ ਕੀਤੀ ਗਈ ਹਿੰਸਾ ਸੀ।`
- **Blind Back-Translation (Before):** `This includes accidents and cases where it is unknown whether it was an accident or intentional violence.`
- **Corrected Text:** `ਇਸ ਵਿੱਚ ਹਾਦਸੇ ਅਤੇ ਉਹ ਮਾਮਲੇ ਸ਼ਾਮਲ ਹਨ ਜਿੱਥੇ ਇਹ ਪਤਾ ਨਹੀਂ ਹੈ ਕਿ ਇਹ ਇੱਕ ਹਾਦਸਾ ਸੀ ਜਾਂ ਜਾਣਬੁੱਝ ਕੇ ਕੀਤੀ ਗਈ ਹਿੰਸਾ ਸੀ।`
- **Verified Back-Translation (After):** `This includes accidents and those cases where it is not known whether it was an accident or intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification with Id10084/85/86/96|hint. (BT note: Slight wording variant ('ਇਹ ਅਣਜਾਣ ਹੈ ਕਿ ਕੀ') vs Id10084-Id10086/Id10096 ('ਇਹ ਪਤਾ ਨਹੀਂ ਹੈ ਕਿ').)

### M55. `question / Id10161_0 / hint`
- **Item:** `question / Id10161_0 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `ਜੇਕਰ 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੈ, ਤਾਂ 0 ਦਿਨ ਦਰਜ ਕਰੋ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਤੈਅ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। 'ਪਤਾ ਨਹੀਂ' ਲਈ, "99" ਦਰਜ ਕਰੋ। 'ਇਨਕਾਰ' ਲਈ, "88" ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. For 'Don't know', enter "99". For 'Refused' ('ਇਨਕਾਰ'), enter "88".`
- **Corrected Text:** `ਜੇਕਰ 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੈ, ਤਾਂ 0 ਦਿਨ ਦਰਜ ਕਰੋ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਪਤਾ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to find the number of days. For "Don't know", enter "99". For "Refused to answer", enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Canonicalize 'Refused' option quote and unify Id10161_0/Id10167_a|hint. (BT note: Quotes 'ਇਨਕਾਰ' — check choice label parity for refused.)

### M56. `question / Id10167_a / hint`
- **Item:** `question / Id10167_a / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `ਜੇਕਰ 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੈ, ਤਾਂ 0 ਦਿਨ ਦਰਜ ਕਰੋ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਨਿਰਧਾਰਤ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਜੇਕਰ ਪਤਾ ਨਹੀਂ ਹੈ, ਤਾਂ "99" ਦਰਜ ਕਰੋ। ਇਨਕਾਰ ਕਰਨ 'ਤੇ, "88" ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. If unknown, enter "99". Upon refusing, enter "88".`
- **Corrected Text:** `ਜੇਕਰ 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੈ, ਤਾਂ 0 ਦਿਨ ਦਰਜ ਕਰੋ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਪਤਾ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to find the number of days. For "Don't know", enter "99". For "Refused to answer", enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Canonicalize 'Refused' option quote and unify Id10161_0/Id10167_a|hint.

### M57. `question / Id10183 / hint`
- **Item:** `question / Id10183 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `ਪਤਾ ਨਹੀਂ ਲਈ, "99" ਦਰਜ ਕਰੋ। ਇਨਕਾਰ ਕਰਨ ਲਈ, "88" ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `For don't know, enter "99". For refusing, enter "88".`
- **Corrected Text:** `"ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `For "Don't know", enter "99". For "Refused to answer", enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Canonicalize 'Refused' option quote and unify Id10183/Id10319|hint.

### M58. `question / Id10319 / hint`
- **Item:** `question / Id10319 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `ਪਤਾ ਨਹੀਂ ਲਈ, "99" ਦਰਜ ਕਰੋ। ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਲਈ, "88" ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `For don't know, enter "99". For refusing to answer, enter "88".`
- **Corrected Text:** `"ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `For "Don't know" record "99". For "Refused to answer" record "88".`
- **Clinical / Verbal Autopsy Rationale:** Canonicalize 'Refused' option quote and unify Id10183/Id10319|hint.

### M59. `question / Id10277 / hint`
- **Item:** `question / Id10277 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਤਾਂ ਹੀ ਪੁੱਛਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ ਜੇਕਰ ਬੱਚੇ ਦੇ ਗੁਜ਼ਰਨ ਵੇਲੇ ਉਸ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ ਸੀ।`
- **Blind Back-Translation (Before):** `This question should be asked only if the baby's age at the time of passing away was less than 1 year.`
- **Corrected Text:** `ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਉਦੋਂ ਹੀ ਪੁੱਛਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ ਜੇਕਰ ਮੌਤ ਦੇ ਸਮੇਂ ਬੱਚੇ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ ਸੀ।`
- **Verified Back-Translation (After):** `This question should be asked only if the child's age at the time of death was less than 1 year.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification across 7x '< 1 year old' hints. (BT note: Slight wording variant ('ਗੁਜ਼ਰਨ ਵੇਲੇ' vs 'ਮੌਤ ਦੇ ਸਮੇਂ' in Id10271-Id10273/Id10281-Id10282 and 'ਮੌਤ ਵੇਲੇ' in Id10283).)

### M60. `question / Id10283 / hint`
- **Item:** `question / Id10283 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਤਾਂ ਹੀ ਪੁੱਛਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ ਜੇਕਰ ਬੱਚੇ ਦੀ ਮੌਤ ਵੇਲੇ ਉਸ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ ਸੀ।`
- **Blind Back-Translation (Before):** `This question should be asked only if the baby's age at the time of death was less than 1 year.`
- **Corrected Text:** `ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਉਦੋਂ ਹੀ ਪੁੱਛਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ ਜੇਕਰ ਮੌਤ ਦੇ ਸਮੇਂ ਬੱਚੇ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ ਸੀ।`
- **Verified Back-Translation (After):** `This question should be asked only if the child's age at the time of death was less than 1 year.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification across 7x '< 1 year old' hints. (BT note: Slight wording variant ('ਤਾਂ ਹੀ... ਬੱਚੇ ਦੀ ਮੌਤ ਵੇਲੇ ਉਸ ਦੀ ਉਮਰ' vs 'ਉਦੋਂ ਹੀ... ਮੌਤ ਦੇ ਸਮੇਂ ਬੱਚੇ ਦੀ ਉਮਰ').)

### M61. `question / Id10323 / hint`
- **Item:** `question / Id10323 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The last 3 months of pregnancy refers to the 7th-9th months of a full term pregnancy.`
- **Previous Text:** `ਗਰਭ ਅਵਸਥਾ ਦੇ ਆਖਰੀ 3 ਮਹੀਨਿਆਂ ਦਾ ਮਤਲਬ ਪੂਰੇ ਸਮੇਂ ਦੀ ਗਰਭ ਅਵਸਥਾ ਦੇ 7ਵੇਂ ਤੋਂ 9ਵੇਂ ਮਹੀਨੇ ਹਨ।`
- **Blind Back-Translation (Before):** `The last 3 months of pregnancy means the 7th to 9th months of a full-term pregnancy.`
- **Corrected Text:** `ਗਰਭ ਅਵਸਥਾ ਦੇ ਆਖ਼ਰੀ 3 ਮਹੀਨਿਆਂ ਦਾ ਮਤਲਬ ਪੂਰੇ ਸਮੇਂ ਦੀ ਗਰਭ ਅਵਸਥਾ ਦੇ 7ਵੇਂ-9ਵੇਂ ਮਹੀਨੇ ਤੋਂ ਹੈ।`
- **Verified Back-Translation (After):** `The last 3 months of pregnancy refers to the 7th–9th month of a full-term pregnancy.`
- **Clinical / Verbal Autopsy Rationale:** Remove spurious '(Id10324)' prefix and unify 3x last-3-months hints. (BT note: Slight wording variant from Id10327|hint.)

### M62. `question / Id10324 / hint`
- **Item:** `question / Id10324 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The last 3 months of pregnancy refers to the 7th-9th months of a full term pregnancy.`
- **Previous Text:** `(Id10324) ਗਰਭ ਅਵਸਥਾ ਦੇ ਆਖ਼ਰੀ 3 ਮਹੀਨਿਆਂ ਦਾ ਮਤਲਬ ਪੂਰੇ ਸਮੇਂ ਦੀ ਗਰਭ ਅਵਸਥਾ ਦੇ 7ਵੇਂ-9ਵੇਂ ਮਹੀਨੇ ਤੋਂ ਹੈ।`
- **Blind Back-Translation (Before):** `(Id10324) The last 3 months of pregnancy means the 7th-9th month of a full-term pregnancy.`
- **Corrected Text:** `ਗਰਭ ਅਵਸਥਾ ਦੇ ਆਖ਼ਰੀ 3 ਮਹੀਨਿਆਂ ਦਾ ਮਤਲਬ ਪੂਰੇ ਸਮੇਂ ਦੀ ਗਰਭ ਅਵਸਥਾ ਦੇ 7ਵੇਂ-9ਵੇਂ ਮਹੀਨੇ ਤੋਂ ਹੈ।`
- **Verified Back-Translation (After):** `The last 3 months of pregnancy refers to the 7th–9th month of a full-term pregnancy.`
- **Clinical / Verbal Autopsy Rationale:** Remove spurious '(Id10324)' prefix and unify 3x last-3-months hints. (BT note: DEFECT: Includes stray leading '(Id10324) ' prefix inside the hint text (not present in Id10327|hint or Id10323|hint)!)

### M63. `question / Id10413 / hint`
- **Item:** `question / Id10413 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `To clarify, the series inquires about tobacco consumption about any period during life (i.e. not only the current status before death).`
- **Previous Text:** `ਸਪੱਸ਼ਟ ਕਰਨ ਲਈ, ਇਹ ਪ੍ਰਸ਼ਨ-ਲੜੀ ਜੀਵਨ ਦੇ ਕਿਸੇ ਵੀ ਸਮੇਂ ਦੌਰਾਨ ਤੰਬਾਕੂ ਦੀ ਵਰਤੋਂ ਬਾਰੇ ਪੁੱਛਦੀ ਹੈ (ਭਾਵ ਸਿਰਫ਼ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਸਥਿਤੀ ਹੀ ਨਹੀਂ)।`
- **Blind Back-Translation (Before):** `To clarify, this series of questions asks about tobacco use during any time of life (meaning not only the status prior to death).`
- **Corrected Text:** `ਸਪੱਸ਼ਟ ਕਰਨ ਲਈ, ਸਵਾਲਾਂ ਦੀ ਇਹ ਲੜੀ ਜ਼ਿੰਦਗੀ ਦੇ ਕਿਸੇ ਵੀ ਦੌਰ ਦੌਰਾਨ ਤੰਬਾਕੂ ਦੇ ਸੇਵਨ ਬਾਰੇ ਪੁੱਛਦੀ ਹੈ (ਯਾਨੀ ਸਿਰਫ਼ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਮੌਜੂਦਾ ਸਥਿਤੀ ਬਾਰੇ ਹੀ ਨਹੀਂ)।`
- **Verified Back-Translation (After):** `To clarify, this series of questions asks about tobacco consumption/use during any period of life (i.e., not just about the current status prior to death).`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification with Id10414|hint. (BT note: Slight wording variant from Id10414|hint.)

### M64. `question / social_group / hint`
- **Item:** `question / social_group / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Ask neutrally. Never infer the answer from name, surname or appearance.`
- **Previous Text:** `ਨਿਰਪੱਖ ਹੋ ਕੇ ਪੁੱਛੋ। ਨਾਮ, ਜਾਤ ਜਾਂ ਦਿੱਖ ਤੋਂ ਕਦੇ ਵੀ ਖ਼ੁਦ ਅੰਦਾਜ਼ਾ ਨਾ ਲਗਾਓ।`
- **Blind Back-Translation (Before):** `Ask neutrally/impartially. Never guess by yourself from name, caste, or appearance.`
- **Corrected Text:** `ਨਿਰਪੱਖ ਹੋ ਕੇ ਪੁੱਛੋ। ਨਾਮ, ਉਪਨਾਮ (ਸਰਨੇਮ) ਜਾਂ ਦਿੱਖ ਤੋਂ ਕਦੇ ਵੀ ਖ਼ੁਦ ਅੰਦਾਜ਼ਾ ਨਾ ਲਗਾਓ।`
- **Verified Back-Translation (After):** `Ask neutrally/impartially. Never guess/assume on your own from name, surname (surname), or appearance.`
- **Clinical / Verbal Autopsy Rationale:** Fix 'ਜਾਤ' (caste) -> 'ਉਪਨਾਮ (ਸਰਨੇਮ)' (surname) and unify social_group/vulnerable_group|hint. (BT note: Note 'ਜਾਤ' translates 'surname' as 'caste/clan' (compare vulnerable_group|hint which uses 'ਉਪਨਾਮ' = surname).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M65. `question / vulnerable_group / hint`
- **Item:** `question / vulnerable_group / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Ask neutrally. Never infer the answer from name, surname or appearance.`
- **Previous Text:** `ਨਿਰਪੱਖ ਹੋ ਕੇ ਪੁੱਛੋ। ਨਾਮ, ਉਪਨਾਮ ਜਾਂ ਦਿੱਖ ਤੋਂ ਕਦੇ ਵੀ ਖ਼ੁਦ ਅੰਦਾਜ਼ਾ ਨਾ ਲਗਾਓ।`
- **Blind Back-Translation (Before):** `Ask neutrally/impartially. Never guess by yourself from name, surname, or appearance.`
- **Corrected Text:** `ਨਿਰਪੱਖ ਹੋ ਕੇ ਪੁੱਛੋ। ਨਾਮ, ਉਪਨਾਮ (ਸਰਨੇਮ) ਜਾਂ ਦਿੱਖ ਤੋਂ ਕਦੇ ਵੀ ਖ਼ੁਦ ਅੰਦਾਜ਼ਾ ਨਾ ਲਗਾਓ।`
- **Verified Back-Translation (After):** `Ask neutrally/impartially. Never guess/assume on your own from name, surname (surname), or appearance.`
- **Clinical / Verbal Autopsy Rationale:** Fix 'ਜਾਤ' (caste) -> 'ਉਪਨਾਮ (ਸਰਨੇਮ)' (surname) and unify social_group/vulnerable_group|hint.

### M66. `question / age_adult / hint`
- **Item:** `question / age_adult / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `A response is required for this question. If the exact age is unknown, enter the best estimate.`
- **Previous Text:** `ਇਸ ਸਵਾਲ ਲਈ ਜਵਾਬ ਦੇਣਾ ਲਾਜ਼ਮੀ ਹੈ। ਜੇਕਰ ਸਹੀ ਉਮਰ ਦਾ ਪਤਾ ਨਹੀਂ ਹੈ, ਤਾਂ ਸਭ ਤੋਂ ਵਧੀਆ ਅੰਦਾਜ਼ਾ ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `Answering is mandatory for this question. If the exact age is not known, enter the best estimate.`
- **Corrected Text:** `ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦੇਣਾ ਲਾਜ਼ਮੀ ਹੈ। ਜੇਕਰ ਸਹੀ ਉਮਰ ਦਾ ਪਤਾ ਨਹੀਂ ਹੈ, ਤਾਂ ਸਭ ਤੋਂ ਵਧੀਆ ਅੰਦਾਜ਼ਾ ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `Answering this question is mandatory. If the exact age is not known, record the best estimate.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification with age_neonate_days/age_child_unit|hint. (BT note: Slight wording variant ('ਇਸ ਸਵਾਲ ਲਈ' vs 'ਇਸ ਸਵਾਲ ਦਾ' in age_neonate_days/age_child_unit).)

### M67. `question / Id10148_a / constraint_message`
- **Item:** `question / Id10148_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `ਕਿਰਪਾ ਕਰਕੇ ਮੌਤ ਸਮੇਂ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਦਿਨਾਂ ਵਿੱਚ ਉਮਰ ਨਾਲੋਂ ਘੱਟ ਮੁੱਲ ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `Please enter a value less than the newborn baby's age in days at the time of death.`
- **Corrected Text:** `ਕਿਰਪਾ ਕਰਕੇ ਮੌਤ ਸਮੇਂ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਦਿਨਾਂ ਵਿੱਚ ਉਮਰ ਤੋਂ ਘੱਟ ਮੁੱਲ ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `Please enter a value less than the newborn baby's age in days at the time of death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (6x) for neonatal age constraint. (BT note: Strict '<' ('ਨਾਲੋਂ ਘੱਟ ਮੁੱਲ' = less than); slight postposition variant ('ਨਾਲੋਂ' vs 'ਤੋਂ' in Id10120_0).)

### M68. `question / Id10148_b / constraint_message`
- **Item:** `question / Id10148_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਮਹੀਨਿਆਂ ਵਿੱਚ ਸਮਾਂ ਦੱਸਣ ਲਈ ਕਹੋ।`
- **Blind Back-Translation (Before):** `If the answer was more than 30 days, ask the respondent to state the time in months.`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਾਂ ਮਹੀਨਿਆਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ।`
- **Verified Back-Translation (After):** `If the answer was more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (6x) for >30 days months constraint (with period).

### M69. `question / Id10154_a / constraint_message`
- **Item:** `question / Id10154_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਮਹੀਨਿਆਂ ਵਿੱਚ ਸਮਾਂ ਦੱਸਣ ਲਈ ਕਹੋ।`
- **Blind Back-Translation (Before):** `If the answer was more than 30 days, ask the respondent to state the time in months.`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਾਂ ਮਹੀਨਿਆਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ।`
- **Verified Back-Translation (After):** `If the answer was more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (6x) for >30 days months constraint (with period).

### M70. `question / Id10167_a / constraint_message`
- **Item:** `question / Id10167_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `ਕਿਰਪਾ ਕਰਕੇ ਮੌਤ ਵੇਲੇ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਦਿਨਾਂ ਵਿੱਚ ਉਮਰ ਤੋਂ ਘੱਟ ਮੁੱਲ ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `Please enter a value less than the newborn baby's age in days at the time of death.`
- **Corrected Text:** `ਕਿਰਪਾ ਕਰਕੇ ਮੌਤ ਸਮੇਂ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਦਿਨਾਂ ਵਿੱਚ ਉਮਰ ਤੋਂ ਘੱਟ ਮੁੱਲ ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `Please enter a value less than the newborn baby's age in days at the time of death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (6x) for neonatal age constraint. (BT note: Strict '<' ('ਤੋਂ ਘੱਟ ਮੁੱਲ' = less than); uses 'ਵੇਲੇ' instead of 'ਸਮੇਂ'.)

### M71. `question / Id10167_b / constraint_message`
- **Item:** `question / Id10167_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨੂੰ ਮਹੀਨਿਆਂ ਵਿੱਚ ਸਮਾਂ ਦੱਸਣ ਲਈ ਕਹੋ।`
- **Blind Back-Translation (Before):** `If the answer was more than 30 days, ask the respondent to state the time in months.`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਾਂ ਮਹੀਨਿਆਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ।`
- **Verified Back-Translation (After):** `If the answer was more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (6x) for >30 days months constraint (with period). (BT note: Minor grammatical error in Punjabi: 'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨੂੰ' (direct case 'ਵਾਲਾ' before oblique postposition 'ਨੂੰ'; should be 'ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ').)

### M72. `question / Id10176 / constraint_message`
- **Item:** `question / Id10176 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value between 0 and 99.  If response was greater than 98 days, confirm the response and enter 98.`
- **Previous Text:** `ਕਿਰਪਾ ਕਰਕੇ 0 ਤੋਂ 99 ਦੇ ਵਿਚਕਾਰ ਮੁੱਲ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ 98 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ 98 ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `Please enter a value between 0 and 99. If the answer was more than 98 days, confirm the answer and enter 98.`
- **Corrected Text:** `ਕਿਰਪਾ ਕਰਕੇ 0 ਅਤੇ 99 ਵਿਚਕਾਰ ਕੋਈ ਮੁੱਲ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ 98 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ 98 ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `Please enter a value between 0 and 99. If the answer was more than 98 days, confirm the answer and enter 98.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (2x) for 0-99 / >98 days constraint.

### M73. `question / Id10184_a / constraint_message`
- **Item:** `question / Id10184_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `ਕਿਰਪਾ ਕਰਕੇ ਮੌਤ ਵੇਲੇ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਉਮਰ (ਦਿਨਾਂ ਵਿੱਚ) ਤੋਂ ਘੱਟ ਮੁੱਲ ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `Please enter a value less than the newborn baby's age (in days) at the time of death.`
- **Corrected Text:** `ਕਿਰਪਾ ਕਰਕੇ ਮੌਤ ਸਮੇਂ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਦਿਨਾਂ ਵਿੱਚ ਉਮਰ ਤੋਂ ਘੱਟ ਮੁੱਲ ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `Please enter a value less than the newborn baby's age in days at the time of death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (6x) for neonatal age constraint. (BT note: Strict '<' ('ਤੋਂ ਘੱਟ ਮੁੱਲ' = less than).)

### M74. `question / Id10184_c / constraint_message`
- **Item:** `question / Id10184_c / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `ਸੰਭਾਵੀ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ 60 ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `The likely answer is less than 60 months. If the answer was more than 60 months, confirm the answer and enter 60.`
- **Corrected Text:** `ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ 60 ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `The expected/plausible answer is less than 60 months. If the answer was more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (6x) for >60 months confirm-and-enter-60 constraint. (BT note: Spelling variant 'ਸੰਭਾਵੀ' vs 'ਸੰਭਾਵਿਤ'.)

### M75. `question / Id10197_a / constraint_message`
- **Item:** `question / Id10197_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਮਹੀਨਿਆਂ ਵਿੱਚ ਸਮਾਂ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Blind Back-Translation (Before):** `If the answer was more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਾਂ ਮਹੀਨਿਆਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Verified Back-Translation (After):** `If the answer was more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (11x) for >30 days months constraint (no period).

### M76. `question / Id10198 / constraint_message`
- **Item:** `question / Id10198 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `ਸੰਭਾਵੀ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਜਵਾਬ 60 ਤੋਂ ਵੱਧ ਹੈ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ 60 ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `The likely answer is less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਜਵਾਬ 60 ਤੋਂ ਵੱਧ ਹੈ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ 60 ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `The expected/plausible answer is less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (5x) for >60 confirm-and-enter-60 constraint.

### M77. `question / Id10205_a / constraint_message`
- **Item:** `question / Id10205_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਮਹੀਨਿਆਂ ਵਿੱਚ ਸਮਾਂ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Blind Back-Translation (Before):** `If the answer was more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਾਂ ਮਹੀਨਿਆਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Verified Back-Translation (After):** `If the answer was more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (11x) for >30 days months constraint (no period).

### M78. `question / Id10209_a / constraint_message`
- **Item:** `question / Id10209_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਮਹੀਨਿਆਂ ਵਿੱਚ ਸਮਾਂ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Blind Back-Translation (Before):** `If the answer was more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਾਂ ਮਹੀਨਿਆਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Verified Back-Translation (After):** `If the answer was more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (11x) for >30 days months constraint (no period).

### M79. `question / Id10213_a / constraint_message`
- **Item:** `question / Id10213_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨੂੰ ਮਹੀਨਿਆਂ ਵਿੱਚ ਸਮਾਂ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Blind Back-Translation (Before):** `If the answer was more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਾਂ ਮਹੀਨਿਆਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Verified Back-Translation (After):** `If the answer was more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (11x) for >30 days months constraint (no period). (BT note: Minor grammatical error in Punjabi: 'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨੂੰ' (should be 'ਵਾਲੇ ਨੂੰ').)

### M80. `question / Id10216_a / constraint_message`
- **Item:** `question / Id10216_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 23 hours, ask respondent to report time in days.`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ 23 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਦਿਨਾਂ ਵਿੱਚ ਸਮਾਂ ਦੱਸਣ ਲਈ ਕਹੋ।`
- **Blind Back-Translation (Before):** `If the answer was more than 23 hours, ask the respondent to state the time in days.`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ 23 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਾਂ ਦਿਨਾਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ।`
- **Verified Back-Translation (After):** `If the answer was more than 23 hours, ask the respondent to state the duration in days.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (2x) for >23 hours days constraint.

### M81. `question / Id10248_a / constraint_message`
- **Item:** `question / Id10248_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਮਹੀਨਿਆਂ ਵਿੱਚ ਸਮਾਂ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Blind Back-Translation (Before):** `If the answer was more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਾਂ ਮਹੀਨਿਆਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Verified Back-Translation (After):** `If the answer was more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (11x) for >30 days months constraint (no period).

### M82. `question / Id10248_b / constraint_message`
- **Item:** `question / Id10248_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `ਸੰਭਾਵੀ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਜਵਾਬ 60 ਤੋਂ ਵੱਧ ਹੈ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ 60 ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `The likely answer is less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਜਵਾਬ 60 ਤੋਂ ਵੱਧ ਹੈ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ 60 ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `The expected/plausible answer is less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (5x) for >60 confirm-and-enter-60 constraint.

### M83. `question / Id10250_b / constraint_message`
- **Item:** `question / Id10250_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `ਸੰਭਾਵੀ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਜਵਾਬ 60 ਤੋਂ ਵੱਧ ਹੈ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ 60 ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `The likely answer is less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਜਵਾਬ 60 ਤੋਂ ਵੱਧ ਹੈ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ 60 ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `The expected/plausible answer is less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (5x) for >60 confirm-and-enter-60 constraint.

### M84. `question / Id10266_a / constraint_message`
- **Item:** `question / Id10266_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਮਹੀਨਿਆਂ ਵਿੱਚ ਸਮਾਂ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Blind Back-Translation (Before):** `If the answer was more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਾਂ ਮਹੀਨਿਆਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Verified Back-Translation (After):** `If the answer was more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (11x) for >30 days months constraint (no period).

### M85. `question / Id10274_b / constraint_message`
- **Item:** `question / Id10274_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਮਹੀਨਿਆਂ ਵਿੱਚ ਸਮਾਂ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Blind Back-Translation (Before):** `If the answer was more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਾਂ ਮਹੀਨਿਆਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ`
- **Verified Back-Translation (After):** `If the answer was more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification (11x) for >30 days months constraint (no period).

### M86. `question / Id10017 / guidance_hint`
- **Item:** `question / Id10017 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Verify the name(s) of the deceased in the paperwork/electronic list on the assigned verbal autopsy case with what is reported by the respondent. If it is inconsistent, report this to the supervisor. If the name is consistent, record the name (if using paper form ensure it is legible). In Id10017 you are asked for the first or given name(s) of the deceased. In Id10018 you are asked for the surname(s) (or family name(s)) (i.e., multiple names can be added) of the deceased. </span>`
- **Previous Text:** `<span style="color:blue">ਸੌਂਪੇ ਗਏ ਵਰਬਲ ਆਟੋਪਸੀ ਕੇਸ ਦੇ ਕਾਗਜ਼ੀ ਕਾਰਵਾਈ/ਇਲੈਕਟ੍ਰਾਨਿਕ ਸੂਚੀ ਵਿੱਚ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਨਾਮ ਦੀ ਪੁਸ਼ਟੀ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦੁਆਰਾ ਦੱਸੇ ਗਏ ਨਾਮ ਨਾਲ ਕਰੋ। ਜੇਕਰ ਇਹ ਮੇਲ ਨਹੀਂ ਖਾਂਦਾ, ਤਾਂ ਇਸਦੀ ਰਿਪੋਰਟ ਸੁਪਰਵਾਈਜ਼ਰ ਨੂੰ ਕਰੋ। ਜੇਕਰ ਨਾਮ ਮੇਲ ਖਾਂਦਾ ਹੈ, ਤਾਂ ਨਾਮ ਦਰਜ ਕਰੋ (ਜੇਕਰ ਕਾਗਜ਼ੀ ਫਾਰਮ ਵਰਤ ਰਹੇ ਹੋ ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਹ ਪੜ੍ਹਨਯੋਗ ਹੈ)। Id10017 ਵਿੱਚ ਤੁਹਾਨੂੰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਪਹਿਲਾ ਨਾਮ ਪੁੱਛਿਆ ਜਾਂਦਾ ਹੈ। Id10018 ਵਿੱਚ ਤੁਹਾਨੂੰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਉਪਨਾਮ (ਜਾਂ ਪਰਿਵਾਰਕ ਨਾਮ) (ਭਾਵ, ਇੱਕ ਤੋਂ ਵੱਧ ਨਾਮ ਜੋੜੇ ਜਾ ਸਕਦੇ ਹਨ) ਪੁੱਛਿਆ ਜਾਂਦਾ ਹੈ। </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Verify the deceased person's name in the paperwork/electronic list of the assigned Verbal Autopsy case against the name stated by the respondent. If it does not match, report this to the supervisor. If the name matches, enter the name (if using a paper form ensure it is legible). In Id10017 you are asked for the deceased person's first name. In Id10018 you are asked for the deceased person's surname (or family name) (i.e., more than one name may be added). </span>`
- **Corrected Text:** `<span style="color:blue">ਸੌਂਪੇ ਗਏ ਵਰਬਲ ਆਟੋਪਸੀ ਕੇਸ ਦੇ ਕਾਗਜ਼ੀ ਦਸਤਾਵੇਜ਼ਾਂ/ਇਲੈਕਟ੍ਰਾਨਿਕ ਸੂਚੀ ਵਿੱਚ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਨਾਮ ਦੀ ਪੁਸ਼ਟੀ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵੱਲੋਂ ਦੱਸੇ ਗਏ ਨਾਮ ਨਾਲ ਕਰੋ। ਜੇਕਰ ਇਸ ਵਿੱਚ ਕੋਈ ਫ਼ਰਕ ਹੈ, ਤਾਂ ਇਸਦੀ ਰਿਪੋਰਟ ਸੁਪਰਵਾਈਜ਼ਰ ਨੂੰ ਕਰੋ। ਜੇਕਰ ਨਾਮ ਮਿਲਦਾ ਹੈ, ਤਾਂ ਨਾਮ ਦਰਜ ਕਰੋ (ਜੇਕਰ ਕਾਗਜ਼ੀ ਫਾਰਮ ਵਰਤ ਰਹੇ ਹੋ ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਹ ਪੜ੍ਹਨਯੋਗ ਹੋਵੇ)। Id10017 ਵਿੱਚ ਤੁਹਾਨੂੰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਪਹਿਲਾ ਜਾਂ ਦਿੱਤਾ ਗਿਆ ਨਾਮ ਪੁੱਛਿਆ ਗਿਆ ਹੈ। Id10018 ਵਿੱਚ ਤੁਹਾਨੂੰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਉਪਨਾਮ (ਜਾਂ ਪਰਿਵਾਰਕ ਨਾਮ) (ਭਾਵ, ਇੱਕ ਤੋਂ ਵੱਧ ਨਾਮ ਸ਼ਾਮਲ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ) ਪੁੱਛਿਆ ਗਿਆ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Verify the name of the deceased person in the paper documents/electronic list of the assigned verbal autopsy case with the name stated by the respondent. If there is any difference in this, report it to the supervisor. If the name matches, enter the name (if using a paper form, ensure that it is legible). In Id10017 you are asked for the first or given name of the deceased person. In Id10018 you are asked for the surname (or family name) (meaning, more than one name may be included) of the deceased person.</span>`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification of Id10017/Id10018|guidance_hint + restore 'ਜਾਂ ਦਿੱਤਾ ਗਿਆ ਨਾਮ'.

### M87. `question / Id10018 / guidance_hint`
- **Item:** `question / Id10018 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Verify the name(s) of the deceased in the paperwork/electronic list on the assigned verbal autopsy case with what is reported by the respondent. If it is inconsistent, report this to the supervisor. If the name is consistent, record the name (if using paper form ensure it is legible). In Id10017 you are asked for the first or given name(s) of the deceased. In Id10018 you are asked for the surname(s) (or family name(s)) (i.e., multiple names can be added) of the deceased. </span>`
- **Previous Text:** `<span style="color:blue">ਸੌਂਪੇ ਗਏ ਵਰਬਲ ਆਟੋਪਸੀ ਕੇਸ ਦੇ ਕਾਗਜ਼ੀ ਦਸਤਾਵੇਜ਼ਾਂ/ਇਲੈਕਟ੍ਰਾਨਿਕ ਸੂਚੀ ਵਿੱਚ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਨਾਮ ਦੀ ਪੁਸ਼ਟੀ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵੱਲੋਂ ਦੱਸੇ ਗਏ ਨਾਮ ਨਾਲ ਕਰੋ। ਜੇਕਰ ਇਸ ਵਿੱਚ ਕੋਈ ਫ਼ਰਕ ਹੈ, ਤਾਂ ਇਸਦੀ ਰਿਪੋਰਟ ਸੁਪਰਵਾਈਜ਼ਰ ਨੂੰ ਕਰੋ। ਜੇਕਰ ਨਾਮ ਮਿਲਦਾ ਹੈ, ਤਾਂ ਨਾਮ ਦਰਜ ਕਰੋ (ਜੇਕਰ ਕਾਗਜ਼ੀ ਫਾਰਮ ਵਰਤ ਰਹੇ ਹੋ ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਹ ਪੜ੍ਹਨਯੋਗ ਹੋਵੇ)। Id10017 ਵਿੱਚ ਤੁਹਾਨੂੰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਪਹਿਲਾ ਨਾਮ ਪੁੱਛਿਆ ਗਿਆ ਹੈ। Id10018 ਵਿੱਚ ਤੁਹਾਨੂੰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਉਪਨਾਮ (ਜਾਂ ਪਰਿਵਾਰਕ ਨਾਮ) (ਭਾਵ, ਇੱਕ ਤੋਂ ਵੱਧ ਨਾਮ ਸ਼ਾਮਲ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ) ਪੁੱਛਿਆ ਗਿਆ ਹੈ। </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Verify the deceased person's name in the paper documents/electronic list of the assigned Verbal Autopsy case against the name stated by the respondent. If there is any discrepancy, report this to the supervisor. If the name matches, enter the name (if using a paper form ensure it is legible). In Id10017 you are asked for the deceased person's first name. In Id10018 you are asked for the deceased person's surname (or family name) (i.e., more than one name may be included). </span>`
- **Corrected Text:** `<span style="color:blue">ਸੌਂਪੇ ਗਏ ਵਰਬਲ ਆਟੋਪਸੀ ਕੇਸ ਦੇ ਕਾਗਜ਼ੀ ਦਸਤਾਵੇਜ਼ਾਂ/ਇਲੈਕਟ੍ਰਾਨਿਕ ਸੂਚੀ ਵਿੱਚ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਨਾਮ ਦੀ ਪੁਸ਼ਟੀ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵੱਲੋਂ ਦੱਸੇ ਗਏ ਨਾਮ ਨਾਲ ਕਰੋ। ਜੇਕਰ ਇਸ ਵਿੱਚ ਕੋਈ ਫ਼ਰਕ ਹੈ, ਤਾਂ ਇਸਦੀ ਰਿਪੋਰਟ ਸੁਪਰਵਾਈਜ਼ਰ ਨੂੰ ਕਰੋ। ਜੇਕਰ ਨਾਮ ਮਿਲਦਾ ਹੈ, ਤਾਂ ਨਾਮ ਦਰਜ ਕਰੋ (ਜੇਕਰ ਕਾਗਜ਼ੀ ਫਾਰਮ ਵਰਤ ਰਹੇ ਹੋ ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਹ ਪੜ੍ਹਨਯੋਗ ਹੋਵੇ)। Id10017 ਵਿੱਚ ਤੁਹਾਨੂੰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਪਹਿਲਾ ਜਾਂ ਦਿੱਤਾ ਗਿਆ ਨਾਮ ਪੁੱਛਿਆ ਗਿਆ ਹੈ। Id10018 ਵਿੱਚ ਤੁਹਾਨੂੰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਉਪਨਾਮ (ਜਾਂ ਪਰਿਵਾਰਕ ਨਾਮ) (ਭਾਵ, ਇੱਕ ਤੋਂ ਵੱਧ ਨਾਮ ਸ਼ਾਮਲ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ) ਪੁੱਛਿਆ ਗਿਆ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Verify the name of the deceased person in the paper documents/electronic list of the assigned verbal autopsy case with the name stated by the respondent. If there is any difference in this, report it to the supervisor. If the name matches, enter the name (if using a paper form, ensure that it is legible). In Id10017 you are asked for the first or given name of the deceased person. In Id10018 you are asked for the surname (or family name) (meaning, more than one name may be included) of the deceased person.</span>`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 unification of Id10017/Id10018|guidance_hint + restore 'ਜਾਂ ਦਿੱਤਾ ਗਿਆ ਨਾਮ'.

### M88. `question / Id10466 / guidance_hint`
- **Item:** `question / Id10466 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Copy the cause from the second line of the death certificate if there is one listed as well as its duration.</span>`
- **Previous Text:** `<span style="color:blue">ਜੇਕਰ ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਦੀ ਦੂਜੀ ਲਾਈਨ ਵਿੱਚ ਕੋਈ ਕਾਰਨ ਦਰਜ ਹੈ, ਤਾਂ ਉਸ ਕਾਰਨ ਅਤੇ ਉਸਦੀ ਮਿਆਦ ਨੂੰ ਨਕਲ ਕਰਕੇ ਲਿਖੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If any cause is recorded on the second line of the death certificate, copy and write that cause and its duration.</span>`
- **Corrected Text:** `<span style="color:blue">ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਦੀ ਦੂਜੀ ਲਾਈਨ ਤੋਂ ਕਾਰਨ ਅਤੇ ਨਾਲ ਹੀ ਇਸਦਾ ਸਮਾਂ/ਮਿਆਦ ਦਰਜ ਕਰੋ, ਜੇਕਰ ਕੋਈ ਲਿਖਿਆ ਹੋਇਆ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record the cause from the second line of the death certificate along with its time/duration, if any is written.</span>`
- **Clinical / Verbal Autopsy Rationale:** Fix oblique grammar 'ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ' -> 'ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ' and unify Id10466/Id10467|guidance_hint. (BT note: Minor grammar 'ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਦੀ' -> 'ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਦੀ'.)

### M89. `question / Id10472 / guidance_hint`
- **Item:** `question / Id10472 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">List any contributing causes recorded in Part II of the death certificate.</span>`
- **Previous Text:** `<span style="color:blue">ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਦੇ ਭਾਗ II ਵਿੱਚ ਦਰਜ ਕੋਈ ਵੀ ਸਹਾਇਕ ਕਾਰਨ ਲਿਖੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Write any contributing causes recorded in Part II of the death certificate.</span>`
- **Corrected Text:** `<span style="color:blue">ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਦੇ ਭਾਗ 2 ਵਿੱਚ ਦਰਜ ਕੋਈ ਵੀ ਸਹਾਇਕ ਕਾਰਨ ਲਿਖੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Write any contributing/auxiliary cause recorded in Part 2 of the death certificate.</span>`
- **Clinical / Verbal Autopsy Rationale:** Replace Roman 'II' with 'ਭਾਗ 2' matching label.

### M90. `question / Id10473 / guidance_hint`
- **Item:** `question / Id10473 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">List any contributing causes recorded in Part II of the death certificate.</span>`
- **Previous Text:** `<span style="color:blue">ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਦੇ ਭਾਗ II ਵਿੱਚ ਦਰਜ ਕੋਈ ਵੀ ਸਹਾਇਕ ਕਾਰਨ ਲਿਖੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Write any contributing causes recorded in Part II of the death certificate.</span>`
- **Corrected Text:** `<span style="color:blue">ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਦੇ ਭਾਗ 2 ਵਿੱਚ ਦਰਜ ਕੋਈ ਵੀ ਸਹਾਇਕ ਕਾਰਨ ਲਿਖੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Write any contributing/auxiliary cause recorded in Part 2 of the death certificate.</span>`
- **Clinical / Verbal Autopsy Rationale:** Replace Roman 'II' with 'ਭਾਗ 2' matching label.

### M91. `choice / HEALTH_COVERAGE/government_scheme / label`
- **Item:** `choice / HEALTH_COVERAGE/government_scheme / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `A government health scheme (Ayushman Bharat PM-JAY or a state scheme)`
- **Previous Text:** `ਇੱਕ ਸਰਕਾਰੀ ਸਿਹਤ ਸਕੀਮ (ਆਯੁਸ਼ਮਾਨ ਭਾਰਤ PM-JAY ਜਾਂ ਕੋਈ ਰਾਜ ਸਕੀਮ)`
- **Blind Back-Translation (Before):** `A government health scheme (Ayushman Bharat PM-JAY or a state scheme)`
- **Corrected Text:** `ਇੱਕ ਸਰਕਾਰੀ ਸਿਹਤ ਸਕੀਮ (ਆਯੁਸ਼ਮਾਨ ਭਾਰਤ ਪੀ.ਐੱਮ.-ਜੇ.ਏ.ਵਾਈ. ਜਾਂ ਕੋਈ ਰਾਜ ਸਕੀਮ)`
- **Verified Back-Translation (After):** `A government health scheme (Ayushman Bharat PM-JAY or any state scheme)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `PM-JAY` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin 'PM-JAY'.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M92. `choice / SOCIAL_GROUP/st / label`
- **Item:** `choice / SOCIAL_GROUP/st / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Scheduled Tribe (ST), including PVTG`
- **Previous Text:** `ਅਨੁਸੂਚਿਤ ਜਨਜਾਤੀ (ਐੱਸ.ਟੀ.), ਜਿਸ ਵਿੱਚ ਪੀ.ਵੀ.ਟੀ.ਜੀ. (PVTG) ਸ਼ਾਮਲ ਹੈ`
- **Blind Back-Translation (Before):** `Scheduled Tribe (S.T.), including P.V.T.G. (PVTG)`
- **Corrected Text:** `ਅਨੁਸੂਚਿਤ ਜਨਜਾਤੀ (ਐੱਸ.ਟੀ.), ਜਿਸ ਵਿੱਚ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਕਮਜ਼ੋਰ ਕਬਾਇਲੀ ਸਮੂਹ (ਪੀ.ਵੀ.ਟੀ.ਜੀ.) ਸ਼ਾਮਲ ਹਨ`
- **Verified Back-Translation (After):** `Scheduled Tribe (ST), which includes Particularly Vulnerable Tribal Groups (PVTG)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `PVTG` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(PVTG)'.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M93. `choice / VULNERABLE_GROUP/disability / label`
- **Item:** `choice / VULNERABLE_GROUP/disability / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `A person with a disability (physical, sensory, intellectual or psychosocial)`
- **Previous Text:** `ਕੋਈ ਦਿਵਿਆਂਗ ਵਿਅਕਤੀ (ਸਰੀਰਕ, ਸੰਵੇਦੀ, ਬੌਧਿਕ ਜਾਂ ਮਾਨਸਿਕ-ਸਮਾਜਿਕ)`
- **Blind Back-Translation (Before):** `A person with disability (physical, sensory, intellectual, or psychosocial)`
- **Corrected Text:** `ਅਪਾਹਜ ਜਾਂ ਸਰੀਰਕ, ਸੰਵੇਦੀ, ਬੌਧਿਕ ਜਾਂ ਮਾਨਸਿਕ-ਸਮਾਜਿਕ ਅਸਮਰੱਥਾ ਵਾਲਾ ਵਿਅਕਤੀ (ਦਿਵਿਆਂਗ)`
- **Verified Back-Translation (After):** `Disabled person or a person with physical, sensory, intellectual, or psychosocial disability (Divyang)`
- **Clinical / Verbal Autopsy Rationale:** Administrative Sanskritism `'ਦਿਵਿਆਂਗ ਵਿਅਕਤੀ'` without everyday Punjabi `'ਅਪਾਹਜ / ਸਰੀਰਕ ਜਾਂ ਮਾਨਸਿਕ ਅਸਮਰੱਥਾ ਵਾਲਾ ਵਿਅਕਤੀ'` gloss. (BT note: Uses Sanskritised administrative term ਦਿਵਿਆਂਗ ('divyang').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M94. `choice / VULNERABLE_GROUP/poverty_programme / label`
- **Item:** `choice / VULNERABLE_GROUP/poverty_programme / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Enrolled in the national poverty or food-security programme (AAY or priority household ration card)`
- **Previous Text:** `ਰਾਸ਼ਟਰੀ ਗਰੀਬੀ ਜਾਂ ਖੁਰਾਕ ਸੁਰੱਖਿਆ ਪ੍ਰੋਗਰਾਮ ਵਿੱਚ ਦਰਜ (ਏ.ਏ.ਵਾਈ. ਜਾਂ ਤਰਜੀਹੀ ਪਰਿਵਾਰ ਰਾਸ਼ਨ ਕਾਰਡ)`
- **Blind Back-Translation (Before):** `Enrolled in national poverty or food security program (A.A.Y. or priority household ration card)`
- **Corrected Text:** `ਰਾਸ਼ਟਰੀ ਗਰੀਬੀ ਜਾਂ ਖੁਰਾਕ ਸੁਰੱਖਿਆ ਪ੍ਰੋਗਰਾਮ ਵਿੱਚ ਦਰਜ (ਅੰਤਿਓਦਿਆ ਅੰਨ ਯੋਜਨਾ / ਏ.ਏ.ਵਾਈ. ਜਾਂ ਤਰਜੀਹੀ ਪਰਿਵਾਰ ਰਾਸ਼ਨ ਕਾਰਡ)`
- **Verified Back-Translation (After):** `Enrolled in a national poverty or food security programme (Antyodaya Anna Yojana / AAY or Priority Household ration card)`
- **Clinical / Verbal Autopsy Rationale:** Unexpanded Gurmukhi acronym `'ਏ.ਏ.ਵਾਈ.'` for `AAY` without plain programme name (`'ਅੰਤਿਓਦਿਆ ਅੰਨ ਯੋਜਨਾ'`). [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M95. `choice / sas01/5 / label`
- **Item:** `choice / sas01/5 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Employee based(ESI/CGHS/Others)`
- **Previous Text:** `ਕਰਮਚਾਰੀ ਆਧਾਰਿਤ (ESI/CGHS/ਹੋਰ)`
- **Blind Back-Translation (Before):** `Employee-based (ESI/CGHS/other)`
- **Corrected Text:** `ਕਰਮਚਾਰੀ ਆਧਾਰਿਤ (ਈ.ਐੱਸ.ਆਈ./ਸੀ.ਜੀ.ਐੱਚ.ਐੱਸ./ਹੋਰ)`
- **Verified Back-Translation (After):** `Employee-based (ESI/CGHS/other)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ESI/CGHS/` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin 'ESI/CGHS'.)

### M96. `choice / sas04/2 / label`
- **Item:** `choice / sas04/2 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `HCF`
- **Previous Text:** `ਸਿਹਤ ਕੇਂਦਰ (HCF)`
- **Blind Back-Translation (Before):** `Health center (HCF)`
- **Corrected Text:** `ਸਿਹਤ ਕੇਂਦਰ (ਐੱਚ.ਸੀ.ਐੱਫ.)`
- **Verified Back-Translation (After):** `Health centre (HCF)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HCF` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains raw Latin '(HCF)'.)

### M97. `choice / sas07/1 / label`
- **Item:** `choice / sas07/1 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Lack of facility`
- **Previous Text:** `ਸਿਹਤ ਕੇਂਦਰ ਦੀ ਘਾਟ`
- **Blind Back-Translation (Before):** `Lack of a health center`
- **Corrected Text:** `ਇਲਾਜ ਦੀਆਂ ਸਹੂਲਤਾਂ/ਸਾਜ਼ੋ-ਸਾਮਾਨ ਦੀ ਘਾਟ`
- **Verified Back-Translation (After):** `Lack of treatment facilities/equipment`
- **Clinical / Verbal Autopsy Rationale:** Semantic mistranslation of `'Lack of facility'` on referral reason (`sa11`): `'ਸਿਹਤ ਕੇਂਦਰ ਦੀ ਘਾਟ'` means 'lack/shortage of a health center' instead of lack of treatment facilities/equipment at the referring hospital (`'ਇਲਾਜ ਦੀਆਂ ਸਹੂਲਤਾਂ/ਸਾਜ਼ੋ-ਸਾਮਾਨ ਦੀ ਘਾਟ'`). (BT note: CRITICAL mistranslation: ਸਿਹਤ ਕੇਂਦਰ ਦੀ ਘਾਟ means 'lack/shortage of a health center' rather than 'lack of treatment facilities/equipment [at that hospital]' (ਇਲਾਜ ਦੀਆਂ ਸਹੂਲਤਾਂ/ਸਾਜ਼ੋ-ਸਾਮਾਨ ਦੀ ਘਾਟ)!) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M98. `choice / select_2/undetermined / label`
- **Item:** `choice / select_2/undetermined / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Ambiguous/Intersex`
- **Previous Text:** `ਅਸਪਸ਼ਟ/ਇੰਟਰਸੈਕਸ`
- **Blind Back-Translation (Before):** `Ambiguous/Intersex`
- **Corrected Text:** `ਅਸਪਸ਼ਟ ਲਿੰਗ (ਜਨਮ ਤੋਂ ਲਿੰਗ ਭੇਦ ਸਪੱਸ਼ਟ ਨਹੀਂ)`
- **Verified Back-Translation (After):** `Unclear/undetermined sex (sex distinction not clear from birth)`
- **Clinical / Verbal Autopsy Rationale:** Opaque bare phonetic transliteration `'ਅਸਪਸ਼ਟ/ਇੰਟਰਸੈਕਸ'` for `'Ambiguous/Intersex'` without plain Punjabi biological-sex phrasing (align with `Id10010b`/`Id10007a`/`Id10019|guidance_hint`). (BT note: Transliterates 'Intersex' as ਇੰਟਰਸੈਕਸ without plain Punjabi gloss.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M99. `choice / select_306/pipe / label`
- **Item:** `choice / select_306/pipe / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Pipe`
- **Previous Text:** `ਪਾਈਪ`
- **Blind Back-Translation (Before):** `Pipe`
- **Corrected Text:** `ਤੰਬਾਕੂ ਵਾਲਾ ਪਾਈਪ`
- **Verified Back-Translation (After):** `Tobacco pipe (pipe with tobacco)`
- **Clinical / Verbal Autopsy Rationale:** Ambiguous bare `'ਪਾਈਪ'` for tobacco `'Pipe'` (commonly understood as a water/plumbing pipe); disambiguate as `'ਤੰਬਾਕੂ ਵਾਲਾ ਪਾਈਪ'`. [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M100. `choice / select_531/negative / label`
- **Item:** `choice / select_531/negative / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Negative`
- **Previous Text:** `ਨੈਗੇਟਿਵ`
- **Blind Back-Translation (Before):** `Negative`
- **Corrected Text:** `ਨੈਗੇਟਿਵ (ਬਿਮਾਰੀ ਨਹੀਂ ਨਿਕਲੀ)`
- **Verified Back-Translation (After):** `Negative (disease was not found)`
- **Clinical / Verbal Autopsy Rationale:** Bare English loanword `'ਨੈਗੇਟਿਵ'` without plain villager gloss (e.g., `'ਨੈਗੇਟਿਵ (ਬਿਮਾਰੀ ਨਹੀਂ ਨਿਕਲੀ)'`). [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M101. `choice / select_531/positive / label`
- **Item:** `choice / select_531/positive / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Positive`
- **Previous Text:** `ਪਾਜ਼ੀਟਿਵ`
- **Blind Back-Translation (Before):** `Positive`
- **Corrected Text:** `ਪਾਜ਼ੀਟਿਵ (ਬਿਮਾਰੀ ਦੀ ਪੁਸ਼ਟੀ)`
- **Verified Back-Translation (After):** `Positive (confirmation of disease)`
- **Clinical / Verbal Autopsy Rationale:** Bare English loanword `'ਪਾਜ਼ੀਟਿਵ'` without plain villager gloss (e.g., `'ਪਾਜ਼ੀਟਿਵ (ਬਿਮਾਰੀ ਦੀ ਪੁਸ਼ਟੀ)'`). [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M102. `question / Id10002 / label`
- **Item:** `question / Id10002 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10002) [Is this a region of high HIV/AIDS mortality?]`
- **Previous Text:** `(Id10002) [ਕੀ ਇਹ ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ (HIV/AIDS) ਦੀ ਉੱਚ ਮੌਤ ਦਰ ਵਾਲਾ ਖੇਤਰ ਹੈ?]`
- **Blind Back-Translation (Before):** `(Id10002) [Is this an area with high HIV/AIDS (HIV/AIDS) mortality rate?]`
- **Corrected Text:** `(Id10002) [ਇਸ ਖੇਤਰ ਵਿੱਚ ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ ਕਾਰਨ ਮੌਤ ਦਰ ਦਾ ਪੱਧਰ ਕੀ ਹੈ?]`
- **Verified Back-Translation (After):** `(Id10002) [What is the level of mortality rate due to HIV/AIDS in this area/region?]`
- **Clinical / Verbal Autopsy Rationale:** Yes/No polar question framing paired with categorical `High / Low / Very low` options + raw Latin: `'ਕੀ ਇਹ ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ (HIV/AIDS) ਦੀ ਉੱਚ ਮੌਤ ਦਰ ਵਾਲਾ ਖੇਤਰ ਹੈ?'` asks a Yes/No question instead of a level question (`'...ਮੌਤ ਦਰ ਦਾ ਪੱਧਰ ਕੀ ਹੈ?'`), and retains raw `'(HIV/AIDS)'`. Retains raw English/Latin token(s) `HIV/AIDS` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Polar Yes/No framing ('ਕੀ ਇਹ ... ਖੇਤਰ ਹੈ?') paired with High/Low/Very low choices! Contains Latin '(HIV/AIDS)'.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M103. `question / Id10003 / label`
- **Item:** `question / Id10003 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10003) [Is this a region of high malaria mortality?]`
- **Previous Text:** `(Id10003) [ਕੀ ਇਹ ਮਲੇਰੀਆ ਦੀ ਉੱਚ ਮੌਤ ਦਰ ਵਾਲਾ ਖੇਤਰ ਹੈ?]`
- **Blind Back-Translation (Before):** `(Id10003) [Is this an area with high malaria mortality rate?]`
- **Corrected Text:** `(Id10003) [ਇਸ ਖੇਤਰ ਵਿੱਚ ਮਲੇਰੀਆ ਕਾਰਨ ਮੌਤ ਦਰ ਦਾ ਪੱਧਰ ਕੀ ਹੈ?]`
- **Verified Back-Translation (After):** `(Id10003) [What is the level of mortality rate due to malaria in this area/region?]`
- **Clinical / Verbal Autopsy Rationale:** Yes/No polar question framing paired with categorical `High / Low / Very low` options: `'ਕੀ ਇਹ ਮਲੇਰੀਆ ਦੀ ਉੱਚ ਮੌਤ ਦਰ ਵਾਲਾ ਖੇਤਰ ਹੈ?'` asks a Yes/No question instead of a level question (`'...ਮੌਤ ਦਰ ਦਾ ਪੱਧਰ ਕੀ ਹੈ?'`). (BT note: Polar Yes/No framing ('ਕੀ ਇਹ ... ਖੇਤਰ ਹੈ?') paired with High/Low/Very low choices.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M104. `question / Id10007a / label`
- **Item:** `question / Id10007a / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10007a) [What is the sex of VA respondent?]`
- **Previous Text:** `(Id10007a) [ਵੀਏ (VA) ਦੇ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦਾ ਲਿੰਗ ਕੀ ਹੈ?]`
- **Blind Back-Translation (Before):** `(Id10007a) [What is the sex/gender of the VA (VA) respondent?]`
- **Corrected Text:** `(Id10007a) [ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਦੇ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦਾ ਲਿੰਗ ਕੀ ਹੈ?]`
- **Verified Back-Translation (After):** `(Id10007a) [What is the sex of the verbal autopsy (VA) respondent?]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(VA)'.)

### M105. `question / Id10007b / label`
- **Item:** `question / Id10007b / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10007b) What is the age of VA respondent?`
- **Previous Text:** `(Id10007b) ਵੀਏ (VA) ਦੇ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦੀ ਉਮਰ ਕਿੰਨੀ ਹੈ?`
- **Blind Back-Translation (Before):** `(Id10007b) What is the age of the VA (VA) respondent?`
- **Corrected Text:** `(Id10007b) ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਦੇ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦੀ ਉਮਰ ਕਿੰਨੀ ਹੈ?`
- **Verified Back-Translation (After):** `(Id10007b) What is the age of the verbal autopsy (VA) respondent?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(VA)'.)

### M106. `question / Id10007 / label`
- **Item:** `question / Id10007 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10007) What is the full name of VA respondent?`
- **Previous Text:** `(Id10007) ਵੀਏ (VA) ਦੇ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦਾ ਪੂਰਾ ਨਾਮ ਕੀ ਹੈ?`
- **Blind Back-Translation (Before):** `(Id10007) What is the full name of the VA (VA) respondent?`
- **Corrected Text:** `(Id10007) ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਦੇ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦਾ ਪੂਰਾ ਨਾਮ ਕੀ ਹੈ?`
- **Verified Back-Translation (After):** `(Id10007) What is the full name of the verbal autopsy (VA) respondent?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(VA)'.)

### M107. `question / Id10010 / label`
- **Item:** `question / Id10010 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10010) [Name of VA interviewer]`
- **Previous Text:** `(Id10010) [ਵੀਏ (VA) ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਦਾ ਨਾਮ]`
- **Blind Back-Translation (Before):** `(Id10010) [Name of VA (VA) interviewer]`
- **Corrected Text:** `(Id10010) [ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਦਾ ਨਾਮ]`
- **Verified Back-Translation (After):** `(Id10010) [Name of the verbal autopsy (VA) interviewer]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(VA)'.)

### M108. `question / Id10017 / label`
- **Item:** `question / Id10017 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10017) What was the first or given name(s) of the deceased?`
- **Previous Text:** `(Id10017) ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਪਹਿਲਾ ਨਾਮ ਕੀ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10017) What was the deceased person's first name?`
- **Corrected Text:** `(Id10017) ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਪਹਿਲਾ ਜਾਂ ਦਿੱਤਾ ਗਿਆ ਨਾਮ ਕੀ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10017) What was the first or given name of the deceased person?`
- **Clinical / Verbal Autopsy Rationale:** Omitted `'or given name(s)'`: `'ਪਹਿਲਾ ਨਾਮ'` omits `'ਜਾਂ ਦਿੱਤਾ ਗਿਆ ਨਾਮ'` (compare `Id10007|guidance_hint`). (BT note: Says only ਪਹਿਲਾ ਨਾਮ ('first name', omitting 'or given name(s)' if source had both).)

### M109. `question / Id10077_b / label`
- **Item:** `question / Id10077_b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10077_b) [Interviewer click "OK" to confirm the answer: She/died less than or equal to 7 days after the accident]`
- **Previous Text:** `(Id10077_b) [ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ "ਠੀਕ ਹੈ" (OK) 'ਤੇ ਕਲਿੱਕ ਕਰੇ: ਉਨ੍ਹਾਂ ਦੀ ਮੌਤ ਹਾਦਸੇ ਤੋਂ 7 ਦਿਨ ਜਾਂ ਇਸ ਤੋਂ ਘੱਟ ਸਮੇਂ ਅੰਦਰ ਹੋਈ ਸੀ]`
- **Blind Back-Translation (Before):** `(Id10077_b) [Interviewer click on "Okay" (OK) to confirm the answer: his/her death occurred within 7 days or less of the accident]`
- **Corrected Text:** `(Id10077_b) [ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ "ਠੀਕ ਹੈ" 'ਤੇ ਕਲਿੱਕ ਕਰੇ: ਉਨ੍ਹਾਂ ਦੀ ਮੌਤ ਸੱਟ ਜਾਂ ਹਾਦਸੇ ਤੋਂ 7 ਦਿਨ ਜਾਂ ਇਸ ਤੋਂ ਘੱਟ ਸਮੇਂ ਅੰਦਰ ਹੋਈ ਸੀ]`
- **Verified Back-Translation (After):** `(Id10077_b) [Interviewer click on "OK" to confirm the answer: Their death occurred within 7 days or less of the injury or accident]`
- **Clinical / Verbal Autopsy Rationale:** Omitted `'injury'` + raw Latin: mentions only `'ਹਾਦਸੇ'` ('accident'), omitting `'ਸੱਟ ਜਾਂ'` ('injury or'), and retains raw `'(OK)'`. Retains raw English/Latin token(s) `OK` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(OK)'; mentions only ਹਾਦਸੇ ('accident'), omitting ਸੱਟ ('injury').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M110. `question / Id10091 / label`
- **Item:** `question / Id10091 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10091) Was (s)he injured by a firearm?`
- **Previous Text:** `(Id10091) ਕੀ ਉਹਨਾਂ ਨੂੰ ਕਿਸੇ ਬੰਦੂਕ ਜਾਂ ਹਥਿਆਰ ਨਾਲ ਸੱਟ ਲੱਗੀ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10091) Was he/she injured by a gun or weapon?`
- **Corrected Text:** `(Id10091) ਕੀ ਉਹਨਾਂ ਨੂੰ ਕਿਸੇ ਬੰਦੂਕ ਜਾਂ ਗੋਲੀ ਚੱਲਣ ਵਾਲੇ ਹਥਿਆਰ ਨਾਲ ਸੱਟ ਲੱਗੀ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10091) Were they injured by a gun or bullet-firing weapon (firearm)?`
- **Clinical / Verbal Autopsy Rationale:** Broadened weapon scope: `'ਕਿਸੇ ਬੰਦੂਕ ਜਾਂ ਹਥਿਆਰ ਨਾਲ'` ('by a gun OR WEAPON') broadens firearm injury to knives, clubs, or any weapon; restrict to firearms (`'ਬੰਦੂਕ ਜਾਂ ਗੋਲੀ ਚੱਲਣ ਵਾਲੇ ਹਥਿਆਰ ਨਾਲ'`). (BT note: Adds 'ਜਾਂ ਹਥਿਆਰ' ('or weapon', broadening firearm to any weapon!).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M111. `question / Id10107 / label`
- **Item:** `question / Id10107 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10107) Did the baby stop being able to cry?`
- **Previous Text:** `(Id10107) ਕੀ ਬੱਚੇ ਨੇ ਰੋਣਾ ਬੰਦ ਕਰ ਦਿੱਤਾ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10107) Did the baby stop crying?`
- **Corrected Text:** `(Id10107) ਕੀ ਬੱਚਾ ਰੋਣ ਦੇ ਯੋਗ ਨਹੀਂ ਰਿਹਾ ਸੀ (ਰੋਣੋਂ ਰੁਕ ਗਿਆ ਸੀ)?`
- **Verified Back-Translation (After):** `(Id10107) Did the baby become unable to cry (stopped crying)?`
- **Clinical / Verbal Autopsy Rationale:** Omitted modal `'being able to'`: `'ਕੀ ਬੱਚੇ ਨੇ ਰੋਣਾ ਬੰਦ ਕਰ ਦਿੱਤਾ ਸੀ?'` asks 'Did the baby stop crying?' (which healthy babies do) instead of `'ਕੀ ਬੱਚਾ ਰੋਣ ਦੇ ਯੋਗ ਨਹੀਂ ਰਿਹਾ ਸੀ / ਰੋਣੋਂ ਰੁਕ ਗਿਆ ਸੀ?'` ('stop being able to cry'). (BT note: ਰੋਣਾ ਬੰਦ ਕਰ ਦਿੱਤਾ ਸੀ ('stop crying' — omits 'being able to' ਰੋਣ ਦੇ ਯੋਗ ਨਾ ਰਹਿਣਾ!).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M112. `question / Id10116 / label`
- **Item:** `question / Id10116 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10116)  Was the baby's body soft, discoloured and the skin peeling away?`
- **Previous Text:** `(Id10116)  ਕੀ ਬੱਚੇ ਦਾ ਸਰੀਰ ਨਰਮ, ਬਦਰੰਗ ਸੀ ਅਤੇ ਚਮੜੀ ਉੱਤਰ ਰਹੀ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10116)  Was the baby's body soft, discolored, and skin peeling off?`
- **Corrected Text:** `(Id10116) ਕੀ ਬੱਚੇ ਦਾ ਸਰੀਰ ਨਰਮ, ਬਦਰੰਗ ਸੀ ਅਤੇ ਚਮੜੀ ਉੱਤਰ ਰਹੀ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10116) Was the baby's body soft, discoloured, and was the skin peeling off?`
- **Clinical / Verbal Autopsy Rationale:** Double space after `(Id...)` prefix; normalize to single space. (BT note: Double space after (Id10116).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M113. `question / Id10125 / label`
- **Item:** `question / Id10125 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10125) Was there any diagnosis by a health professional of tuberculosis?`
- **Previous Text:** `(Id10125) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਟੀਬੀ (ਤਪਦਿਕ) ਦੀ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10125) Was a diagnosis (diagnosis) of TB (tuberculosis) made by any health expert?`
- **Corrected Text:** `(Id10125) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਟੀ.ਬੀ. (ਤਪਦਿਕ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ (ਡਾਇਗਨੋਸਿਸ) ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10125) Were they ever confirmed (diagnosed) by a health specialist/professional as having TB (tuberculosis)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent ('for the deceased') and 'ever' (ਕਦੇ).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M114. `question / Id10126 / label`
- **Item:** `question / Id10126 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10126) Was an HIV test ever positive?`
- **Previous Text:** `(Id10126) ਕੀ ਐਚ.ਆਈ.ਵੀ. (HIV) ਦਾ ਟੈਸਟ ਕਦੇ ਪਾਜ਼ੀਟਿਵ ਆਇਆ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10126) Did an H.I.V. (HIV) test ever come back positive?`
- **Corrected Text:** `(Id10126) ਕੀ ਉਹਨਾਂ ਦਾ ਐੱਚ.ਆਈ.ਵੀ. ਦਾ ਟੈਸਟ ਕਦੇ ਪਾਜ਼ੀਟਿਵ ਆਇਆ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10126) Did their HIV test ever come back positive?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`). Retains raw English/Latin token(s) `HIV` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(HIV)'; omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M115. `question / Id10127 / label`
- **Item:** `question / Id10127 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10127) Was there any diagnosis by a health professional of AIDS?`
- **Previous Text:** `(Id10127) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਏਡਜ਼ (AIDS) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10127) Was having AIDS (AIDS) confirmed/diagnosed by any health expert?`
- **Corrected Text:** `(Id10127) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਏਡਜ਼ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10127) Were they ever confirmed (diagnosed) by a health specialist/professional as having AIDS?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). Retains raw English/Latin token(s) `AIDS` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(AIDS)'; omits explicit deceased referent and 'ever'.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M116. `question / Id10130 / label`
- **Item:** `question / Id10130 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10130) Was there any diagnosis by a health professional of dengue fever?`
- **Previous Text:** `(Id10130) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਡੇਂਗੂ ਬੁਖ਼ਾਰ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10130) Was dengue fever confirmed/diagnosed by any health expert?`
- **Corrected Text:** `(Id10130) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਡੇਂਗੂ ਬੁਖ਼ਾਰ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10130) Were they ever confirmed (diagnosed) by a health specialist/professional as having dengue fever?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M117. `question / Id10131 / label`
- **Item:** `question / Id10131 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10131) Was there any diagnosis by a health professional of measles?`
- **Previous Text:** `(Id10131) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਖਸਰਾ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10131) Was having measles confirmed/diagnosed by any health expert?`
- **Corrected Text:** `(Id10131) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਖਸਰਾ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10131) Were they ever confirmed (diagnosed) by a health specialist/professional as having measles?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M118. `question / Id10132 / label`
- **Item:** `question / Id10132 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10132) Was there any diagnosis by a health professional of high blood pressure?`
- **Previous Text:** `(Id10132) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਹਾਈ ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ (ਬੀਪੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10132) Was having high blood pressure (BP) confirmed/diagnosed by any health expert?`
- **Corrected Text:** `(Id10132) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਹਾਈ ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ (ਬੀ.ਪੀ.) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10132) Were they ever confirmed (diagnosed) by a health specialist/professional as having high blood pressure (BP)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M119. `question / Id10133 / label`
- **Item:** `question / Id10133 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10133) Was there any diagnosis by a health professional of heart disease?`
- **Previous Text:** `(Id10133) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਦਿਲ ਦੀ ਬਿਮਾਰੀ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10133) Was having heart disease confirmed/diagnosed by any health expert?`
- **Corrected Text:** `(Id10133) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਦਿਲ ਦੀ ਬਿਮਾਰੀ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10133) Were they ever confirmed (diagnosed) by a health specialist/professional as having heart disease?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M120. `question / Id10134 / label`
- **Item:** `question / Id10134 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10134) Was there any diagnosis by a health professional of diabetes?`
- **Previous Text:** `(Id10134) ਕੀ ਕਿਸੇ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਦੀ ਕੋਈ ਪੁਸ਼ਟੀ (ਜਾਂਚ) ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10134) Was any confirmation (diagnosis) of sugar (diabetes) made by any health professional?`
- **Corrected Text:** `(Id10134) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10134) Were they ever confirmed (diagnosed) by a health specialist/professional as having sugar/diabetes (madhumeh)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M121. `question / Id10135 / label`
- **Item:** `question / Id10135 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10135) Was there any diagnosis by a health professional of asthma?`
- **Previous Text:** `(Id10135) ਕੀ ਕਿਸੇ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਦਮੇ (ਅਸਥਮਾ) ਦੀ ਕੋਈ ਪੁਸ਼ਟੀ (ਜਾਂਚ) ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10135) Was any confirmation (diagnosis) of asthma (asthma) made by any health professional?`
- **Corrected Text:** `(Id10135) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਦਮਾ (ਅਸਥਮਾ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10135) Were they ever confirmed (diagnosed) by a health specialist/professional as having asthma (dama / asthma)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M122. `question / Id10136 / label`
- **Item:** `question / Id10136 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10136) Was there any diagnosis by a health professional of epilepsy?`
- **Previous Text:** `(Id10136) ਕੀ ਕਿਸੇ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਮਿਰਗੀ (ਦੌਰੇ ਪੈਣ) ਦੀ ਕੋਈ ਪੁਸ਼ਟੀ (ਜਾਂਚ) ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10136) Was any confirmation (diagnosis) of epilepsy (having seizures/fits) made by any health professional?`
- **Corrected Text:** `(Id10136) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਮਿਰਗੀ (ਦੌਰੇ ਪੈਣ ਦੀ ਬਿਮਾਰੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10136) Were they ever confirmed (diagnosed) by a health specialist/professional as having epilepsy (illness of having seizures/fits)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M123. `question / Id10137 / label`
- **Item:** `question / Id10137 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10137) Was there any diagnosis by a health professional of cancer?`
- **Previous Text:** `(Id10137) ਕੀ ਕਿਸੇ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਕੈਂਸਰ ਦੀ ਕੋਈ ਪੁਸ਼ਟੀ (ਜਾਂਚ) ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10137) Was any confirmation (diagnosis) of cancer made by any health professional?`
- **Corrected Text:** `(Id10137) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਕੈਂਸਰ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10137) Were they ever confirmed (diagnosed) by a health specialist/professional as having cancer?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M124. `question / Id10138 / label`
- **Item:** `question / Id10138 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10138) Was there any diagnosis by a health professional of Chronic Obstructive Pulmonary Disease (COPD)?`
- **Previous Text:** `(Id10138) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕ੍ਰੋਨਿਕ ਔਬਸਟਰਕਟਿਵ ਪਲਮਨਰੀ ਡਿਜ਼ੀਜ਼ (COPD - ਫੇਫੜਿਆਂ ਦੀ ਪੁਰਾਣੀ ਬਿਮਾਰੀ) ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10138) Was Chronic Obstructive Pulmonary Disease (COPD - chronic lung disease) confirmed/diagnosed by any health expert?`
- **Corrected Text:** `(Id10138) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਫੇਫੜਿਆਂ ਦੀ ਪੁਰਾਣੀ ਬਿਮਾਰੀ (ਸੀ.ਓ.ਪੀ.ਡੀ. — ਕ੍ਰੋਨਿਕ ਔਬਸਟਰਕਟਿਵ ਪਲਮਨਰੀ ਡਿਜ਼ੀਜ਼) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10138) Were they ever confirmed (diagnosed) by a health specialist/professional as having chronic lung disease (COPD — Chronic Obstructive Pulmonary Disease)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). Retains raw English/Latin token(s) `COPD` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin 'COPD'; omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M125. `question / Id10139 / label`
- **Item:** `question / Id10139 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10139) Was there any diagnosis by a health professional of dementia?`
- **Previous Text:** `(Id10139) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਡਿਮੈਂਸ਼ੀਆ (ਭੁੱਲਣ ਦੀ ਬਿਮਾਰੀ) ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10139) Was dementia (disease of forgetting) confirmed/diagnosed by any health expert?`
- **Corrected Text:** `(Id10139) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਡਿਮੈਂਸ਼ੀਆ (ਭੁੱਲਣ ਦੀ ਬਿਮਾਰੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10139) Were they ever confirmed (diagnosed) by a health specialist/professional as having dementia (illness of forgetting)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M126. `question / Id10140 / label`
- **Item:** `question / Id10140 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10140) Was there any diagnosis by a health professional of depression?`
- **Previous Text:** `(Id10140) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਡਿਪਰੈਸ਼ਨ (ਮਾਨਸਿਕ ਤਣਾਅ ਜਾਂ ਉਦਾਸੀ) ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10140) Was depression (mental stress or sadness) confirmed/diagnosed by any health expert?`
- **Corrected Text:** `(Id10140) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਡਿਪਰੈਸ਼ਨ (ਮਾਨਸਿਕ ਤਣਾਅ ਜਾਂ ਉਦਾਸੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10140) Were they ever confirmed (diagnosed) by a health specialist/professional as having depression (mental stress or sadness)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M127. `question / Id10141 / label`
- **Item:** `question / Id10141 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10141) Was there any diagnosis by a health professional of stroke?`
- **Previous Text:** `(Id10141) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਲਕਵਾ (ਸਟ੍ਰੋਕ) ਦੀ ਕੋਈ ਪਛਾਣ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10141) Was any identification/diagnosis of paralysis (stroke) made by any health expert?`
- **Corrected Text:** `(Id10141) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਲਕਵਾ (ਸਟ੍ਰੋਕ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10141) Were they ever confirmed (diagnosed) by a health specialist/professional as having paralysis/stroke (lakva / stroke)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent (even though Id10141..143 usually say 'for the deceased'!).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M128. `question / Id10142 / label`
- **Item:** `question / Id10142 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10142) Was there any diagnosis by a health professional of sickle cell disease?`
- **Previous Text:** `(Id10142) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਸਿਕਲ ਸੈੱਲ ਬਿਮਾਰੀ (ਖ਼ੂਨ ਦੀ ਬਿਮਾਰੀ) ਦੀ ਕੋਈ ਪਛਾਣ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10142) Was any identification/diagnosis of sickle cell disease (blood disease) made by any health expert?`
- **Corrected Text:** `(Id10142) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਸਿਕਲ ਸੈੱਲ ਬਿਮਾਰੀ (ਖ਼ੂਨ ਦੀ ਕਮੀ ਨਾਲ ਜੁੜੀ ਬਿਮਾਰੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10142) Were they ever confirmed by any health professional to have sickle cell disease (a disease related to lack of blood / anaemia)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M129. `question / Id10143 / label`
- **Item:** `question / Id10143 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10143) Was there any diagnosis by a health professional of kidney disease?`
- **Previous Text:** `(Id10143) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਗੁਰਦੇ ਦੀ ਬਿਮਾਰੀ ਦੀ ਕੋਈ ਪਛਾਣ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10143) Was any identification/diagnosis of kidney disease made by any health expert?`
- **Corrected Text:** `(Id10143) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਗੁਰਦੇ ਦੀ ਬਿਮਾਰੀ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10143) Were they ever confirmed by any health professional to have kidney disease?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M130. `question / Id10144 / label`
- **Item:** `question / Id10144 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10144) Was there any diagnosis by a health professional of liver disease?`
- **Previous Text:** `(Id10144) ਕੀ ਕਿਸੇ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਜਿਗਰ (ਲੀਵਰ) ਦੀ ਬਿਮਾਰੀ ਦੀ ਜਾਂਚ/ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10144) Was a diagnosis/confirmation of liver (liver) disease made by any health professional?`
- **Corrected Text:** `(Id10144) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਜਿਗਰ (ਲੀਵਰ) ਦੀ ਬਿਮਾਰੀ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10144) Were they ever confirmed by any health professional to have liver (liver) disease?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M131. `question / Id10161 / label`
- **Item:** `question / Id10161 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10161) Calculated number of Days with illness`
- **Previous Text:** `(Id10161) ਬਿਮਾਰੀ ਦੇ ਦਿਨਾਂ ਦੀ ਗਿਣੀ ਗਈ ਗਿਣਤੀ`
- **Blind Back-Translation (Before):** `(Id10161) Calculated number of days of illness`
- **Corrected Text:** `(Id10161) ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਵਾਲੇ ਦਿਨਾਂ ਦੀ ਗਿਣੀ ਗਈ ਗਿਣਤੀ`
- **Verified Back-Translation (After):** `(Id10161) Calculated/counted number of days with difficulty in breathing`
- **Clinical / Verbal Autopsy Rationale:** Wrong clinical referent on calculated field (copied EN template error): `'ਬਿਮਾਰੀ ਦੇ ਦਿਨਾਂ ਦੀ ਗਿਣੀ ਗਈ ਗਿਣਤੀ'` says 'calculated number of days of illness' instead of days with difficulty breathing (`'ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਵਾਲੇ ਦਿਨਾਂ ਦੀ ਗਿਣੀ ਗਈ ਗਿਣਤੀ'`). (BT note: Says 'Calculated number of days of illness' (ਬਿਮਾਰੀ ਦੇ ਦਿਨਾਂ ਦੀ ਗਿਣੀ ਗਈ ਗਿਣਤੀ).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M132. `question / Id10173_a / label`
- **Item:** `question / Id10173_a / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10173_a) Did (s)he have wheezing?`
- **Previous Text:** `(Id10173_a) ਕੀ ਉਹਨਾਂ ਦੇ ਸਾਹ ਵਿੱਚੋਂ ਘਰਘਰਾਹਟ ਆਉਂਦੀ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10173_a) Did a rattling/wheezing sound (ghargharahat) come from his/her breath?`
- **Corrected Text:** `(Id10173_a) ਕੀ ਉਹਨਾਂ ਦੇ ਸਾਹ ਵਿੱਚੋਂ ਸਾਂ-ਸਾਂ ਜਾਂ ਸੀਟੀ ਦੀ ਆਵਾਜ਼ (ਵੀਜ਼ਿੰਗ) ਆਉਂਦੀ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10173_a) Did a hissing or whistling sound (wheezing) come from their breath?`
- **Clinical / Verbal Autopsy Rationale:** Say-It-Aloud respiratory defect: translates `'wheezing'` solely as `'ਘਰਘਰਾਹਟ'` (rattling/rasping) without whistling breath sound (`'ਸਾਂ-ਸਾਂ ਜਾਂ ਸੀਟੀ ਦੀ ਆਵਾਜ਼'`). (BT note: ਘਰਘਰਾਹਟ usually means 'rattling/gurgling/rasping' rather than whistling 'wheezing' (ਸਾਂ-ਸਾਂ ਦੀ ਆਵਾਜ਼).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M133. `question / Id10190_a / label`
- **Item:** `question / Id10190_a / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10190_a) [Enter how long before death(s)he vomited in days]:`
- **Previous Text:** `(Id10190_a) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਦਿਨ ਪਹਿਲਾਂ ਉਹਨਾਂ ਨੂੰ ਉਲਟੀ ਆਈ ਸੀ]:`
- **Blind Back-Translation (Before):** `(Id10190_a) [Enter how many days before death he/she had vomiting]:`
- **Corrected Text:** `(Id10190_a) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਦਿਨਾਂ ਤੱਕ ਉਹਨਾਂ ਨੂੰ ਉਲਟੀ ਆਈ ਸੀ]:`
- **Verified Back-Translation (After):** `(Id10190_a) [Enter for how many days before death they had vomiting]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ / ਕਿੰਨੇ ਦਿਨ / ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ'` asks 'how long / how many days/months BEFORE death' (point of onset) rather than duration before death (`'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ / ਦਿਨਾਂ / ਮਹੀਨਿਆਂ ਤੱਕ'`).

### M134. `question / Id10190_b / label`
- **Item:** `question / Id10190_b / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10190_b) [Enter how long before death(s)he vomited in months]:`
- **Previous Text:** `(Id10190_b) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ ਉਹਨਾਂ ਨੂੰ ਉਲਟੀ ਆਈ ਸੀ]:`
- **Blind Back-Translation (Before):** `(Id10190_b) [Enter how many months before death he/she had vomiting]:`
- **Corrected Text:** `(Id10190_b) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਮਹੀਨਿਆਂ ਤੱਕ ਉਹਨਾਂ ਨੂੰ ਉਲਟੀ ਆਈ ਸੀ]:`
- **Verified Back-Translation (After):** `(Id10190_b) [Enter for how many months before death they had vomiting]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ / ਕਿੰਨੇ ਦਿਨ / ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ'` asks 'how long / how many days/months BEFORE death' (point of onset) rather than duration before death (`'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ / ਦਿਨਾਂ / ਮਹੀਨਿਆਂ ਤੱਕ'`).

### M135. `question / Id10200 / label`
- **Item:** `question / Id10200 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10200)  Did (s)he have a more than usually protruding abdomen?`
- **Previous Text:** `(Id10200)  ਕੀ ਉਹਨਾਂ ਦਾ ਪੇਟ ਆਮ ਨਾਲੋਂ ਵੱਧ ਬਾਹਰ ਨਿਕਲਿਆ ਹੋਇਆ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10200)  Did his/her abdomen protrude more than normal?`
- **Corrected Text:** `(Id10200) ਕੀ ਉਹਨਾਂ ਦਾ ਪੇਟ ਆਮ ਨਾਲੋਂ ਵੱਧ ਬਾਹਰ ਨਿਕਲਿਆ ਹੋਇਆ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10200) Did they have a more than usually protruding abdomen?`
- **Clinical / Verbal Autopsy Rationale:** Double space after `(Id...)` prefix; normalize to single space. (BT note: Double space after (Id10200).)

### M136. `question / Id10201_a / label`
- **Item:** `question / Id10201_a / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10201_a) [Enter how long before death (s)he had a more than usually protruding abdomen in days]:`
- **Previous Text:** `(Id10201_a) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਦਿਨ ਪਹਿਲਾਂ ਉਹਨਾਂ ਦਾ ਪੇਟ ਆਮ ਨਾਲੋਂ ਵੱਧ ਬਾਹਰ ਨਿਕਲਿਆ ਹੋਇਆ ਸੀ]:`
- **Blind Back-Translation (Before):** `(Id10201_a) [Enter how many days before death his/her abdomen was protruding more than normal]:`
- **Corrected Text:** `(Id10201_a) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਦਿਨਾਂ ਤੱਕ ਉਹਨਾਂ ਦਾ ਪੇਟ ਆਮ ਨਾਲੋਂ ਵੱਧ ਬਾਹਰ ਨਿਕਲਿਆ ਹੋਇਆ ਸੀ]:`
- **Verified Back-Translation (After):** `(Id10201_a) [Enter for how many days before death their abdomen was protruding more than usual]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ / ਕਿੰਨੇ ਦਿਨ / ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ'` asks 'how long / how many days/months BEFORE death' (point of onset) rather than duration before death (`'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ / ਦਿਨਾਂ / ਮਹੀਨਿਆਂ ਤੱਕ'`). (BT note: ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਦਿਨ ਪਹਿਲਾਂ ('how many days before death' = onset vs duration).)

### M137. `question / Id10201_unit / label`
- **Item:** `question / Id10201_unit / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10201_unit) For how long before death did (s)he have a more than usually protruding abdomen?`
- **Previous Text:** `(Id10201_unit) ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ ਪਹਿਲਾਂ ਉਹਨਾਂ ਦਾ ਪੇਟ ਆਮ ਨਾਲੋਂ ਵੱਧ ਬਾਹਰ ਨਿਕਲਿਆ ਹੋਇਆ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10201_unit) How long before death was his/her abdomen protruding more than normal?`
- **Corrected Text:** `(Id10201_unit) ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ ਤੱਕ ਉਹਨਾਂ ਦਾ ਪੇਟ ਆਮ ਨਾਲੋਂ ਵੱਧ ਬਾਹਰ ਨਿਕਲਿਆ ਹੋਇਆ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10201_unit) For how long before death was their abdomen protruding more than usual?`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ / ਕਿੰਨੇ ਦਿਨ / ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ'` asks 'how long / how many days/months BEFORE death' (point of onset) rather than duration before death (`'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ / ਦਿਨਾਂ / ਮਹੀਨਿਆਂ ਤੱਕ'`). (BT note: ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ ਪਹਿਲਾਂ ('how long before death' = onset rather than duration).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M138. `question / Id10202 / label`
- **Item:** `question / Id10202 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10202) [Enter how long before death (s)he had a more than usually protruding abdomen in months]:`
- **Previous Text:** `(Id10202) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ ਉਸ ਦਾ ਪੇਟ ਆਮ ਨਾਲੋਂ ਜ਼ਿਆਦਾ ਬਾਹਰ ਨਿਕਲਿਆ ਹੋਇਆ ਸੀ]:`
- **Blind Back-Translation (Before):** `(Id10202) [Enter how many months before death his/her abdomen was protruding more than normal]:`
- **Corrected Text:** `(Id10202) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਮਹੀਨਿਆਂ ਤੱਕ ਉਹਨਾਂ ਦਾ ਪੇਟ ਆਮ ਨਾਲੋਂ ਜ਼ਿਆਦਾ ਬਾਹਰ ਨਿਕਲਿਆ ਹੋਇਆ ਸੀ]:`
- **Verified Back-Translation (After):** `(Id10202) [Enter for how many months before death their abdomen was protruding more than usual]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ / ਕਿੰਨੇ ਦਿਨ / ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ'` asks 'how long / how many days/months BEFORE death' (point of onset) rather than duration before death (`'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ / ਦਿਨਾਂ / ਮਹੀਨਿਆਂ ਤੱਕ'`). (BT note: ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ ('how many months before death' = onset vs duration).)

### M139. `question / Id10209_a / label`
- **Item:** `question / Id10209_a / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10209_a) [Enter how long before death did (s)he have stiff or painful neck in days]:`
- **Previous Text:** `(Id10209_a) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਦਿਨ ਪਹਿਲਾਂ ਉਹਨਾਂ ਦੀ ਗਰਦਨ ਅਕੜੀ ਹੋਈ ਸੀ ਜਾਂ ਗਰਦਨ ਵਿੱਚ ਦਰਦ ਸੀ]:`
- **Blind Back-Translation (Before):** `(Id10209_a) [Enter how many days before death his/her neck was stiff or had pain in the neck]:`
- **Corrected Text:** `(Id10209_a) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਦਿਨਾਂ ਤੱਕ ਉਹਨਾਂ ਦੀ ਗਰਦਨ ਅਕੜੀ ਹੋਈ ਸੀ ਜਾਂ ਗਰਦਨ ਵਿੱਚ ਦਰਦ ਸੀ]:`
- **Verified Back-Translation (After):** `(Id10209_a) [Enter for how many days before death they had a stiff neck or pain in the neck]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ / ਕਿੰਨੇ ਦਿਨ / ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ'` asks 'how long / how many days/months BEFORE death' (point of onset) rather than duration before death (`'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ / ਦਿਨਾਂ / ਮਹੀਨਿਆਂ ਤੱਕ'`). (BT note: ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਦਿਨ ਪਹਿਲਾਂ ('how many days before death' = onset rather than 'for how many days before death').)

### M140. `question / Id10209_b / label`
- **Item:** `question / Id10209_b / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10209_b) [Enter how long before death did (s)he have stiff or painful neck in months]:`
- **Previous Text:** `(Id10209_b) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ ਉਹਨਾਂ ਦੀ ਗਰਦਨ ਅਕੜੀ ਹੋਈ ਸੀ ਜਾਂ ਗਰਦਨ ਵਿੱਚ ਦਰਦ ਸੀ]:`
- **Blind Back-Translation (Before):** `(Id10209_b) [Enter how many months before death his/her neck was stiff or had pain in the neck]:`
- **Corrected Text:** `(Id10209_b) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਮਹੀਨਿਆਂ ਤੱਕ ਉਹਨਾਂ ਦੀ ਗਰਦਨ ਅਕੜੀ ਹੋਈ ਸੀ ਜਾਂ ਗਰਦਨ ਵਿੱਚ ਦਰਦ ਸੀ]:`
- **Verified Back-Translation (After):** `(Id10209_b) [Enter for how many months before death they had a stiff neck or pain in the neck]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ / ਕਿੰਨੇ ਦਿਨ / ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ'` asks 'how long / how many days/months BEFORE death' (point of onset) rather than duration before death (`'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ / ਦਿਨਾਂ / ਮਹੀਨਿਆਂ ਤੱਕ'`). (BT note: ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ ('how many months before death').)

### M141. `question / Id10209_units / label`
- **Item:** `question / Id10209_units / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10209_units) How long before death did s/he have a stiff or painful neck?`
- **Previous Text:** `(Id10209_units) ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ ਪਹਿਲਾਂ ਉਨ੍ਹਾਂ ਦੀ ਗਰਦਨ ਅਕੜੀ ਹੋਈ ਜਾਂ ਦਰਦ ਕਰ ਰਹੀ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10209_units) How long before death was his/her neck stiff or hurting?`
- **Corrected Text:** `(Id10209_units) ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ ਤੱਕ ਉਨ੍ਹਾਂ ਦੀ ਗਰਦਨ ਅਕੜੀ ਹੋਈ ਜਾਂ ਦਰਦ ਕਰ ਰਹੀ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10209_units) For how long before death was their neck stiff or hurting?`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ / ਕਿੰਨੇ ਦਿਨ / ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ'` asks 'how long / how many days/months BEFORE death' (point of onset) rather than duration before death (`'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ / ਦਿਨਾਂ / ਮਹੀਨਿਆਂ ਤੱਕ'`). (BT note: ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ ਪਹਿਲਾਂ ('how long before death' = onset rather than duration).)

### M142. `question / Id10209 / label`
- **Item:** `question / Id10209 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10209) For how many days before death did (s)he have stiff or painful neck?`
- **Previous Text:** `(Id10209) ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਦਿਨ ਪਹਿਲਾਂ ਉਹਨਾਂ ਦੀ ਗਰਦਨ ਅਕੜੀ ਹੋਈ ਸੀ ਜਾਂ ਗਰਦਨ ਵਿੱਚ ਦਰਦ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10209) How many days before death was his/her neck stiff or had pain in the neck?`
- **Corrected Text:** `(Id10209) ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਦਿਨਾਂ ਤੱਕ ਉਹਨਾਂ ਦੀ ਗਰਦਨ ਅਕੜੀ ਹੋਈ ਸੀ ਜਾਂ ਗਰਦਨ ਵਿੱਚ ਦਰਦ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10209) For how many days before death did they have a stiff neck or pain in the neck?`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ / ਕਿੰਨੇ ਦਿਨ / ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ'` asks 'how long / how many days/months BEFORE death' (point of onset) rather than duration before death (`'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ / ਦਿਨਾਂ / ਮਹੀਨਿਆਂ ਤੱਕ'`).

### M143. `question / Id10217 / label`
- **Item:** `question / Id10217 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10217) Did the unconsciousness start suddenly, quickly (at least within a single day)?`
- **Previous Text:** `(Id10217) ਕੀ ਬੇਹੋਸ਼ੀ ਅਚਾਨਕ, ਤੇਜ਼ੀ ਨਾਲ (ਘੱਟੋ-ਘੱਟ ਇੱਕ ਦਿਨ ਦੇ ਅੰਦਰ) ਸ਼ੁਰੂ ਹੋਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10217) Did unconsciousness start suddenly, rapidly (at least within one day)?`
- **Corrected Text:** `(Id10217) ਕੀ ਬੇਹੋਸ਼ੀ ਅਚਾਨਕ, ਤੇਜ਼ੀ ਨਾਲ (ਇੱਕ ਦਿਨ ਦੇ ਅੰਦਰ-ਅੰਦਰ) ਸ਼ੁਰੂ ਹੋਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10217) Did the unconsciousness start suddenly, rapidly (within one day)?`
- **Clinical / Verbal Autopsy Rationale:** Contradictory temporal bound (copied EN typo): `'ਘੱਟੋ-ਘੱਟ ਇੱਕ ਦਿਨ ਦੇ ਅੰਦਰ'` ('at least within one day') is contradictory for rapid-onset unconsciousness within at most one day (`'ਇੱਕ ਦਿਨ ਦੇ ਅੰਦਰ-ਅੰਦਰ'`). (BT note: ਘੱਟੋ-ਘੱਟ ਇੱਕ ਦਿਨ ਦੇ ਅੰਦਰ means 'at least within one day' (mistranslation of 'within a single day / at most one day')!) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M144. `question / Id10262_a / label`
- **Item:** `question / Id10262_a / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262_a) [Enter how long before death (s)he had difficulty or pain in swallowing in days]:`
- **Previous Text:** `(Id10262_a) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਦਿਨ ਪਹਿਲਾਂ ਉਹਨਾਂ ਨੂੰ ਨਿਗਲਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਜਾਂ ਦਰਦ ਸੀ]:`
- **Blind Back-Translation (Before):** `(Id10262_a) [Enter how many days before death he/she had difficulty or pain in swallowing]:`
- **Corrected Text:** `(Id10262_a) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਦਿਨਾਂ ਤੱਕ ਉਹਨਾਂ ਨੂੰ ਨਿਗਲਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਜਾਂ ਦਰਦ ਸੀ]:`
- **Verified Back-Translation (After):** `(Id10262_a) [Enter for how many days before death they had difficulty or pain in swallowing]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ / ਕਿੰਨੇ ਦਿਨ / ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ'` asks 'how long / how many days/months BEFORE death' (point of onset) rather than duration before death (`'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ / ਦਿਨਾਂ / ਮਹੀਨਿਆਂ ਤੱਕ'`). (BT note: ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਦਿਨ ਪਹਿਲਾਂ ('how many days before death' = onset rather than duration).)

### M145. `question / Id10262_b / label`
- **Item:** `question / Id10262_b / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262_b) [Enter how long before death (s)he had difficulty or pain in swallowing in months]:`
- **Previous Text:** `(Id10262_b) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ ਉਹਨਾਂ ਨੂੰ ਨਿਗਲਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਜਾਂ ਦਰਦ ਸੀ]:`
- **Blind Back-Translation (Before):** `(Id10262_b) [Enter how many months before death he/she had difficulty or pain in swallowing]:`
- **Corrected Text:** `(Id10262_b) [ਦਰਜ ਕਰੋ ਕਿ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਮਹੀਨਿਆਂ ਤੱਕ ਉਹਨਾਂ ਨੂੰ ਨਿਗਲਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਜਾਂ ਦਰਦ ਸੀ]:`
- **Verified Back-Translation (After):** `(Id10262_b) [Enter for how many months before death they had difficulty or pain in swallowing]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ / ਕਿੰਨੇ ਦਿਨ / ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ'` asks 'how long / how many days/months BEFORE death' (point of onset) rather than duration before death (`'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ / ਦਿਨਾਂ / ਮਹੀਨਿਆਂ ਤੱਕ'`).

### M146. `question / Id10262 / label`
- **Item:** `question / Id10262 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262) For how many days before death did (s)he have difficulty swallowing?`
- **Previous Text:** `(Id10262) ਮੌਤ ਤੋਂ ਕਿੰਨੇ ਦਿਨ ਪਹਿਲਾਂ ਉਹਨਾਂ ਨੂੰ ਨਿਗਲਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਹੋ ਰਹੀ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10262) How many days before death did he/she have difficulty in swallowing?`
- **Corrected Text:** `(Id10262) ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਦਿਨਾਂ ਤੱਕ ਉਹਨਾਂ ਨੂੰ ਨਿਗਲਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਹੋ ਰਹੀ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10262) For how many days before death were they having difficulty in swallowing?`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'ਮੌਤ ਤੋਂ ਕਿੰਨਾ ਸਮਾਂ / ਕਿੰਨੇ ਦਿਨ / ਕਿੰਨੇ ਮਹੀਨੇ ਪਹਿਲਾਂ'` asks 'how long / how many days/months BEFORE death' (point of onset) rather than duration before death (`'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਕਿੰਨੇ ਸਮੇਂ / ਦਿਨਾਂ / ਮਹੀਨਿਆਂ ਤੱਕ'`).

### M147. `question / Id10268 / label`
- **Item:** `question / Id10268 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10268)  Did (s)he look pale or have pale palms, eyes or nail beds?`
- **Previous Text:** `(Id10268) ਕੀ ਉਹ ਪੀਲੇ ਦਿਖਾਈ ਦਿੰਦੇ ਸਨ ਜਾਂ ਉਨ੍ਹਾਂ ਦੀਆਂ ਹਥੇਲੀਆਂ, ਅੱਖਾਂ ਜਾਂ ਨਹੁੰ ਪੀਲੇ ਸਨ?`
- **Blind Back-Translation (Before):** `(Id10268) Did he/she look yellow/pale, or were his/her palms, eyes, or nails yellow/pale?`
- **Corrected Text:** `(Id10268) ਕੀ ਉਹ ਫਿੱਕੇ / ਸਫ਼ੈਦ (ਖ਼ੂਨ ਦੀ ਕਮੀ ਵਾਲੇ) ਦਿਖਾਈ ਦਿੰਦੇ ਸਨ ਜਾਂ ਉਨ੍ਹਾਂ ਦੀਆਂ ਹਥੇਲੀਆਂ, ਅੱਖਾਂ ਜਾਂ ਨਹੁੰਆਂ ਹੇਠਲੀ ਚਮੜੀ ਫਿੱਕੀ/ਸਫ਼ੈਦ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10268) Did they appear pale / white (having lack of blood / anaemic) or did their palms, eyes, or skin under the nails appear pale/white?`
- **Clinical / Verbal Autopsy Rationale:** Jaundice-vs-pallor clinical collision: `'ਕੀ ਉਹ ਪੀਲੇ ਦਿਖਾਈ ਦਿੰਦੇ ਸਨ ਜਾਂ ਉਨ੍ਹਾਂ ਦੀਆਂ ਹਥੇਲੀਆਂ, ਅੱਖਾਂ ਜਾਂ ਨਹੁੰ ਪੀਲੇ ਸਨ?'` uses `'ਪੀਲੇ'` ('yellow', identical to jaundice in `Id10265`/`Id10289`) instead of `'ਫਿੱਕੇ / ਸਫ਼ੈਦ (ਖ਼ੂਨ ਦੀ ਕਮੀ ਵਾਲੇ)'` ('pale/whitish') and `'ਨਹੁੰਆਂ ਹੇਠਲੀ ਚਮੜੀ'` ('nail beds'). (BT note: CRITICAL clinical confusion: uses ਪੀਲੇ ('yellow' — same word used for jaundice in Id10265/Id10289!) instead of ਫਿੱਕੇ/ਸਫ਼ੈਦ ('pale/bloodless') for pallor/anemia!) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M148. `question / Id10282 / label`
- **Item:** `question / Id10282 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id0282) Did the baby become unresponsive or unconscious within 24 hours after birth?`
- **Previous Text:** `(Id0282) ਕੀ ਬੱਚਾ ਜਨਮ ਤੋਂ ਬਾਅਦ 24 ਘੰਟਿਆਂ ਦੇ ਅੰਦਰ ਕੋਈ ਹੁੰਗਾਰਾ ਨਾ ਦੇਣ ਵਾਲਾ ਜਾਂ ਬੇਹੋਸ਼ ਹੋ ਗਿਆ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id0282) Within 24 hours after birth, did the baby become unresponsive or unconscious?`
- **Corrected Text:** `(Id10282) ਕੀ ਬੱਚਾ ਜਨਮ ਤੋਂ ਬਾਅਦ 24 ਘੰਟਿਆਂ ਦੇ ਅੰਦਰ ਕੋਈ ਹੁੰਗਾਰਾ ਨਾ ਦੇਣ ਵਾਲਾ ਜਾਂ ਬੇਹੋਸ਼ ਹੋ ਗਿਆ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10282) Did the baby become unresponsive or unconscious within 24 hours after birth?`
- **Clinical / Verbal Autopsy Rationale:** ID code typo (copied WHO EN source typo): prefix writes `'(Id0282)'` missing digit `'1'` instead of `'(Id10282)'`. (BT note: ID prefix corrupted: '(Id0282)' missing digit '1'!) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M149. `question / Id10304_a / label`
- **Item:** `question / Id10304_a / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10304_a)  Did she faint when she had the sharp abdominal pain?`
- **Previous Text:** `(Id10304_a)  ਕੀ ਪੇਟ ਵਿੱਚ ਤੇਜ਼ ਦਰਦ ਹੋਣ 'ਤੇ ਉਹ ਬੇਹੋਸ਼ ਹੋ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10304_a)  Upon having severe pain in the abdomen, did she faint/become unconscious?`
- **Corrected Text:** `(Id10304_a) ਕੀ ਪੇਟ ਵਿੱਚ ਤੇਜ਼ ਦਰਦ ਹੋਣ 'ਤੇ ਉਹ ਬੇਹੋਸ਼ ਹੋ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10304_a) Did she faint/become unconscious when she had severe pain in the abdomen/stomach?`
- **Clinical / Verbal Autopsy Rationale:** Double space after `(Id...)` prefix; normalize to single space. (BT note: Double space after (Id10304_a).)

### M150. `question / Id10305 / label`
- **Item:** `question / Id10305 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10305) Was she pregnant  and not yet in labour at the time of death?`
- **Previous Text:** `(Id10305) ਕੀ ਉਹ ਮੌਤ ਦੇ ਸਮੇਂ ਗਰਭਵਤੀ ਸੀ ਅਤੇ ਉਸ ਨੂੰ ਅਜੇ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਸ਼ੁਰੂ ਨਹੀਂ ਹੋਈਆਂ ਸਨ?`
- **Blind Back-Translation (Before):** `(Id10305) At the time of death, was she pregnant and labor pains had not yet started for her?`
- **Corrected Text:** `(Id10305) ਕੀ ਮੌਤ ਦੇ ਸਮੇਂ ਉਹ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਵਾਲੀ ਗਰਭਵਤੀ ਅਵਸਥਾ ਵਿੱਚ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10305) At the time of death, was she in a pregnant state prior to the start of labor pains?`
- **Clinical / Verbal Autopsy Rationale:** Negative-polar trailing clause (`'ਅਤੇ ਉਸ ਨੂੰ ਅਜੇ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਸ਼ੁਰੂ ਨਹੀਂ ਹੋਈਆਂ ਸਨ?'`) on `YES_NO_DK_REF` question; frame clearly (`'ਕੀ ਮੌਤ ਦੇ ਸਮੇਂ ਉਹ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਵਾਲੀ ਗਰਭਵਤੀ ਅਵਸਥਾ ਵਿੱਚ ਸੀ?'`) to avoid Yes/No ambiguity. (BT note: Negative clause ਅਜੇ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਸ਼ੁਰੂ ਨਹੀਂ ਹੋਈਆਂ ਸਨ — verify against source Id10305!) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M151. `question / Id10334 / label`
- **Item:** `question / Id10334 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10334) Did she have a pregnancy that ended in an abortion or miscarriage within 6 weeks before her death?`
- **Previous Text:** `(Id10334) ਕੀ ਉਸਦੀ ਮੌਤ ਤੋਂ 6 ਹਫ਼ਤੇ ਪਹਿਲਾਂ ਉਸਦੀ ਕੋਈ ਗਰਭ ਅਵਸਥਾ ਗਰਭਪਾਤ ਜਾਂ ਗਰਭ ਡਿੱਗਣ ਨਾਲ ਖ਼ਤਮ ਹੋਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10334) 6 weeks before her death, did any pregnancy of hers end in induced abortion or miscarriage?`
- **Corrected Text:** `(Id10334) ਕੀ ਉਸਦੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ 6 ਹਫ਼ਤਿਆਂ ਦੇ ਅੰਦਰ ਉਸਦੀ ਕੋਈ ਗਰਭ ਅਵਸਥਾ ਗਰਭਪਾਤ ਜਾਂ ਗਰਭ ਡਿੱਗਣ ਨਾਲ ਖ਼ਤਮ ਹੋਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10334) Within 6 weeks before her death, did any pregnancy of hers end in an abortion or miscarriage?`
- **Clinical / Verbal Autopsy Rationale:** Omitted `'within'` time-window bound: `'ਉਸਦੀ ਮੌਤ ਤੋਂ 6 ਹਫ਼ਤੇ ਪਹਿਲਾਂ'` means '6 weeks before her death' (point in time) instead of `'ਉਸਦੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ 6 ਹਫ਼ਤਿਆਂ ਦੇ ਅੰਦਰ'` ('within 6 weeks before her death'). (BT note: Says 'ਉਸਦੀ ਮੌਤ ਤੋਂ 6 ਹਫ਼ਤੇ ਪਹਿਲਾਂ' ('6 weeks before her death' rather than 'within 6 weeks before her death' 6 ਹਫ਼ਤਿਆਂ ਦੇ ਅੰਦਰ)!) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M152. `question / Id10393 / label`
- **Item:** `question / Id10393 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10393) Did you/the baby's mother receive tetanus toxoid (TT) vaccine?`
- **Previous Text:** `(Id10393) ਕੀ ਤੁਹਾਨੂੰ/ਬੱਚੇ ਦੀ ਮਾਂ ਨੂੰ ਟੈਟਨਸ (TT) ਦਾ ਟੀਕਾ ਲੱਗਿਆ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10393) Did you/the baby's mother receive the tetanus (TT) vaccine?`
- **Corrected Text:** `(Id10393) ਕੀ ਤੁਹਾਨੂੰ/ਬੱਚੇ ਦੀ ਮਾਂ ਨੂੰ ਟੈਟਨਸ / ਧਨੁਖਵਾ (ਟੀ.ਟੀ.) ਦਾ ਟੀਕਾ ਲੱਗਿਆ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10393) Did you/the baby's mother receive a tetanus / lockjaw-tetanus (T.T.) injection/vaccine?`
- **Clinical / Verbal Autopsy Rationale:** Say-It-Aloud TT defect: retains raw Latin `'(TT)'` and bare transliteration `'ਟੈਟਨਸ'` without local Punjabi disease gloss (`'ਟੈਟਨਸ / ਧਨੁਖਵਾ (ਟੀ.ਟੀ.) ਦਾ ਟੀਕਾ'`). Retains raw English/Latin token(s) `TT` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(TT)' and transliterated ਟੈਟਨਸ without local Punjabi gloss.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M153. `question / Id10419 / label`
- **Item:** `question / Id10419 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10419) Did (s)he receive oral rehydration salts?`
- **Previous Text:** `(Id10419) ਕੀ ਉਹਨਾਂ ਨੂੰ ਓਰਲ ਰੀਹਾਈਡ੍ਰੇਸ਼ਨ ਸਾਲਟਸ (ORS - ਓ.ਆਰ.ਐੱਸ. ਦਾ ਘੋਲ) ਮਿਲਿਆ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10419) Did he/she receive Oral Rehydration Salts (ORS - O.R.S. solution)?`
- **Corrected Text:** `(Id10419) ਕੀ ਉਹਨਾਂ ਨੂੰ ਓ.ਆਰ.ਐੱਸ. (ਲੂਣ-ਖੰਡ ਵਾਲਾ ਪਾਣੀ ਦਾ ਘੋਲ) ਮਿਲਿਆ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10419) Did they [honorific: he/she] receive O.R.S. (salt-sugar water solution)?`
- **Clinical / Verbal Autopsy Rationale:** Say-It-Aloud ORS defect: retains raw Latin `'ORS'` and stiff `'ਓਰਲ ਰੀਹਾਈਡ੍ਰੇਸ਼ਨ ਸਾਲਟਸ'` without everyday village gloss (`'ਓ.ਆਰ.ਐੱਸ. (ਲੂਣ-ਖੰਡ ਵਾਲਾ ਪਾਣੀ ਦਾ ਘੋਲ)'`). Retains raw English/Latin token(s) `ORS` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin 'ORS' and transliterates 'ਓਰਲ ਰੀਹਾਈਡ੍ਰੇਸ਼ਨ ਸਾਲਟਸ' + '(ORS - ਓ.ਆਰ.ਐੱਸ. ਦਾ ਘੋਲ)' without everyday Punjabi salt-sugar solution gloss (ਲੂਣ-ਖੰਡ/ਜੀਵਨ ਰੱਖਿਅਕ ਘੋਲ -> ਲੂਣ-ਚੀਨੀ ਦਾ ਘੋਲ)!) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M154. `question / Id10424 / label`
- **Item:** `question / Id10424 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10424) Did (s)he receive (or need) antiretroviral therapy (ART)?`
- **Previous Text:** `(Id10424) ਕੀ ਉਹਨਾਂ ਨੂੰ ਐਂਟੀਰੈਟਰੋਵਾਇਰਲ ਥੈਰੇਪੀ (ART) ਮਿਲੀ ਸੀ (ਜਾਂ ਕੀ ਉਹਨਾਂ ਨੂੰ ਇਸਦੀ ਲੋੜ ਸੀ)?`
- **Blind Back-Translation (Before):** `(Id10424) Did he/she receive (or need) Antiretroviral Therapy (ART)?`
- **Corrected Text:** `(Id10424) ਕੀ ਉਹਨਾਂ ਨੂੰ ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ ਦੀ ਦਵਾਈ (ਏ.ਆਰ.ਟੀ. / ਐਂਟੀਰੈਟਰੋਵਾਇਰਲ ਥੈਰੇਪੀ) ਮਿਲੀ ਸੀ (ਜਾਂ ਕੀ ਉਹਨਾਂ ਨੂੰ ਇਸਦੀ ਲੋੜ ਸੀ)?`
- **Verified Back-Translation (After):** `(Id10424) Did they [honorific: he/she] receive H.I.V./AIDS medicine (A.R.T. / Antiretroviral Therapy) (or did they need it)?`
- **Clinical / Verbal Autopsy Rationale:** Say-It-Aloud ART defect: retains raw Latin `'(ART)'` and opaque `'ਐਂਟੀਰੈਟਰੋਵਾਇਰਲ ਥੈਰੇਪੀ'` without plain `'ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ ਦੀ ਦਵਾਈ (ਏ.ਆਰ.ਟੀ.)'` gloss. Retains raw English/Latin token(s) `ART` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(ART)' and transliterates ਐਂਟੀਰੈਟਰੋਵਾਇਰਲ ਥੈਰੇਪੀ without HIV/AIDS medicine gloss!) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M155. `question / Id10446 / label`
- **Item:** `question / Id10446 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10446) Has the deceased’s (biological) mother ever been told she had HIV/AIDS by a health worker?`
- **Previous Text:** `(Id10446) ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ (ਜਨਮ ਦੇਣ ਵਾਲੀ) ਮਾਂ ਨੂੰ ਕਦੇ ਕਿਸੇ ਸਿਹਤ ਕਰਮਚਾਰੀ ਨੇ ਦੱਸਿਆ ਸੀ ਕਿ ਉਹਨਾਂ ਨੂੰ ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ (HIV/AIDS) ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10446) Did any health worker ever tell the deceased person's (birth-giving / biological) mother that she had H.I.V./AIDS (HIV/AIDS)?`
- **Corrected Text:** `(Id10446) ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ (ਜਨਮ ਦੇਣ ਵਾਲੀ) ਮਾਂ ਨੂੰ ਕਦੇ ਕਿਸੇ ਸਿਹਤ ਕਰਮਚਾਰੀ ਨੇ ਦੱਸਿਆ ਸੀ ਕਿ ਉਹਨਾਂ ਨੂੰ ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10446) Was the deceased person's (birth-giving / biological) mother ever told by a health worker that she [they] had H.I.V./AIDS?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIV/AIDS` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(HIV/AIDS)'.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M156. `question / Id10465 / label`
- **Item:** `question / Id10465 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10465) [Duration of the immediate cause of death (Ia):]`
- **Previous Text:** `(Id10465) [ਮੌਤ ਦੇ ਤੁਰੰਤ ਕਾਰਨ ਦਾ ਸਮਾਂ/ਮਿਆਦ (Ia):]`
- **Blind Back-Translation (Before):** `(Id10465) [Time/duration of the immediate cause of death (Ia):]`
- **Corrected Text:** `(Id10465) [ਮੌਤ ਦੇ ਤੁਰੰਤ ਕਾਰਨ ਦਾ ਸਮਾਂ/ਮਿਆਦ (ਲਾਈਨ 1a):]`
- **Verified Back-Translation (After):** `(Id10465) [Time/duration of the immediate cause of death (line 1a):]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Ia` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. MCCOD line-label inconsistency: uses Roman `'(Ia)'` whereas `Id10464/66/68/70` use `'(ਲਾਈਨ 1a)'`..`'(ਲਾਈਨ 1d)'`; standardize to `'(ਲਾਈਨ 1a)'`. (BT note: Uses '(Ia)' instead of '(1a)'.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M157. `question / Id10467 / label`
- **Item:** `question / Id10467 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10467) [Duration of  the first antecedent cause of death (Ib):]`
- **Previous Text:** `(Id10467) [ਮੌਤ ਦੇ ਪਹਿਲੇ ਪੂਰਵਵਰਤੀ ਕਾਰਨ ਦਾ ਸਮਾਂ/ਮਿਆਦ (Ib):]`
- **Blind Back-Translation (Before):** `(Id10467) [Time/duration of the first antecedent cause of death (Ib):]`
- **Corrected Text:** `(Id10467) [ਮੌਤ ਦੇ ਪਹਿਲੇ ਪੂਰਵਵਰਤੀ ਕਾਰਨ ਦਾ ਸਮਾਂ/ਮਿਆਦ (ਲਾਈਨ 1b):]`
- **Verified Back-Translation (After):** `(Id10467) [Time/duration of the first antecedent cause of death (line 1b):]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Ib` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. MCCOD line-label inconsistency: uses Roman `'(Ib)'` whereas `Id10464/66/68/70` use `'(ਲਾਈਨ 1a)'`..`'(ਲਾਈਨ 1d)'`; standardize to `'(ਲਾਈਨ 1b)'`. (BT note: Uses '(Ib)' instead of '(1b)'.)

### M158. `question / Id10469 / label`
- **Item:** `question / Id10469 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10469) [Duration of second antecedent cause of death (Ic):]`
- **Previous Text:** `(Id10469) [ਮੌਤ ਦੇ ਦੂਜੇ ਪੂਰਵਵਰਤੀ ਕਾਰਨ ਦਾ ਸਮਾਂ/ਮਿਆਦ (Ic):]`
- **Blind Back-Translation (Before):** `(Id10469) [Time/duration of the second antecedent cause of death (Ic):]`
- **Corrected Text:** `(Id10469) [ਮੌਤ ਦੇ ਦੂਜੇ ਪੂਰਵਵਰਤੀ ਕਾਰਨ ਦਾ ਸਮਾਂ/ਮਿਆਦ (ਲਾਈਨ 1c):]`
- **Verified Back-Translation (After):** `(Id10469) [Time/duration of the second antecedent cause of death (line 1c):]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Ic` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. MCCOD line-label inconsistency: uses Roman `'(Ic)'` whereas `Id10464/66/68/70` use `'(ਲਾਈਨ 1a)'`..`'(ਲਾਈਨ 1d)'`; standardize to `'(ਲਾਈਨ 1c)'`. (BT note: Uses '(Ic)' instead of '(1c)'.)

### M159. `question / Id10471 / label`
- **Item:** `question / Id10471 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10471) [Duration of  third antecedent cause of death (Id):]`
- **Previous Text:** `(Id10471) [ਮੌਤ ਦੇ ਤੀਜੇ ਪੂਰਵਵਰਤੀ ਕਾਰਨ ਦਾ ਸਮਾਂ/ਮਿਆਦ (Id):]`
- **Blind Back-Translation (Before):** `(Id10471) [Time/duration of the third antecedent cause of death (Id):]`
- **Corrected Text:** `(Id10471) [ਮੌਤ ਦੇ ਤੀਜੇ ਪੂਰਵਵਰਤੀ ਕਾਰਨ ਦਾ ਸਮਾਂ/ਮਿਆਦ (ਲਾਈਨ 1d):]`
- **Verified Back-Translation (After):** `(Id10471) [Time/duration of the third antecedent cause of death (line 1d):]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Id` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. MCCOD line-label inconsistency: uses Roman `'(Id)'` whereas `Id10464/66/68/70` use `'(ਲਾਈਨ 1a)'`..`'(ਲਾਈਨ 1d)'`; standardize to `'(ਲਾਈਨ 1d)'`. (BT note: Uses '(Id)' instead of '(1d)'.)

### M160. `question / Id10482 / label`
- **Item:** `question / Id10482 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10482) Was there any diagnosis by a health professional of COVID-19?`
- **Previous Text:** `(Id10482) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਿਰ ਵੱਲੋਂ ਕੋਵਿਡ-19 (COVID-19) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10482) Was having COVID-19 (COVID-19) confirmed/diagnosed by any health expert?`
- **Corrected Text:** `(Id10482) ਕੀ ਕਿਸੇ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕਦੇ ਉਹਨਾਂ ਨੂੰ ਕੋਵਿਡ-19 ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10482) Was it ever confirmed by a health specialist/professional that they [he/she] had COVID-19?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`ਉਹਨਾਂ ਨੂੰ / ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ`); omits lifetime `'ਕਦੇ'` ('ever'). Retains raw English/Latin token(s) `COVID-19` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(COVID-19)'; omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M161. `question / Id10483 / label`
- **Item:** `question / Id10483 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10483) Did s(h)e have a recent test for COVID-19?`
- **Previous Text:** `(Id10483) ਕੀ ਉਨ੍ਹਾਂ ਦਾ ਹਾਲ ਹੀ ਵਿੱਚ ਕੋਵਿਡ-19 (COVID-19) ਲਈ ਟੈਸਟ ਹੋਇਆ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10483) Did he/she recently have a test for COVID-19 (COVID-19)?`
- **Corrected Text:** `(Id10483) ਕੀ ਉਨ੍ਹਾਂ ਦਾ ਹਾਲ ਹੀ ਵਿੱਚ ਕੋਵਿਡ-19 ਲਈ ਟੈਸਟ ਹੋਇਆ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10483) Did they [he/she] recently have a test for COVID-19?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COVID-19` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(COVID-19)'.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M162. `question / Id10487 / label`
- **Item:** `question / Id10487 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10487) In the two weeks before death, did (s)he live with, visit, or care for someone who had any COVID-19 symptoms or a positive COVID-19 test?`
- **Previous Text:** `(Id10487) ਮੌਤ ਤੋਂ ਦੋ ਹਫ਼ਤੇ ਪਹਿਲਾਂ, ਕੀ ਉਹ ਕਿਸੇ ਅਜਿਹੇ ਵਿਅਕਤੀ ਨਾਲ ਰਹਿੰਦੇ ਸਨ, ਉਸ ਕੋਲ ਫੇਰੀ ਪਾਈ ਸੀ, ਜਾਂ ਉਸਦੀ ਦੇਖਭਾਲ ਕੀਤੀ ਸੀ ਜਿਸ ਵਿੱਚ ਕੋਵਿਡ-19 ਦਾ ਕੋਈ ਲੱਛਣ ਸੀ ਜਾਂ ਜਿਸਦਾ ਕੋਵਿਡ-19 ਟੈਸਟ ਪਾਜ਼ੀਟਿਵ ਆਇਆ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10487) Two weeks before death, did he/she live with, visit, or care for any person who had any symptom of COVID-19 or whose COVID-19 test came back positive?`
- **Corrected Text:** `(Id10487) ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਦੋ ਹਫ਼ਤਿਆਂ ਦੌਰਾਨ, ਕੀ ਉਹ ਕਿਸੇ ਅਜਿਹੇ ਵਿਅਕਤੀ ਨਾਲ ਰਹਿੰਦੇ ਸਨ, ਉਸ ਕੋਲ ਫੇਰੀ ਪਾਈ ਸੀ, ਜਾਂ ਉਸਦੀ ਦੇਖਭਾਲ ਕੀਤੀ ਸੀ ਜਿਸ ਵਿੱਚ ਕੋਵਿਡ-19 ਦਾ ਕੋਈ ਲੱਛਣ ਸੀ ਜਾਂ ਜਿਸਦਾ ਕੋਵਿਡ-19 ਟੈਸਟ ਪਾਜ਼ੀਟਿਵ ਆਇਆ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10487) During the two weeks before death, did they [he/she] live with, visit, or care for any person who had any symptom of COVID-19 or whose COVID-19 test came back positive?`
- **Clinical / Verbal Autopsy Rationale:** Time-window imprecision: `'ਮੌਤ ਤੋਂ ਦੋ ਹਫ਼ਤੇ ਪਹਿਲਾਂ'` sounds like 'two weeks prior to death' rather than `'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਦੋ ਹਫ਼ਤਿਆਂ ਦੌਰਾਨ'` ('in the two weeks before death'). (BT note: Says 'ਮੌਤ ਤੋਂ ਦੋ ਹਫ਼ਤੇ ਪਹਿਲਾਂ' ('two weeks before death' rather than 'in the two weeks before death' ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਦੋ ਹਫ਼ਤਿਆਂ ਵਿੱਚ); uses native script ਕੋਵਿਡ-19.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M163. `question / Interviewer / label`
- **Item:** `question / Interviewer / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `VA interviewer`
- **Previous Text:** `VA ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ`
- **Blind Back-Translation (Before):** `VA Interviewer`
- **Corrected Text:** `ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ`
- **Verified Back-Translation (After):** `Verbal Autopsy (V.A.) interviewer`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains raw Latin 'VA'.)

### M164. `question / abha_address / label`
- **Item:** `question / abha_address / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `ABHA address of the deceased, if known`
- **Previous Text:** `ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਆਭਾ (ABHA) ਪਤਾ, ਜੇਕਰ ਪਤਾ ਹੋਵੇ`
- **Blind Back-Translation (Before):** `The deceased person's ABHA (ABHA) address, if known`
- **Corrected Text:** `ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਆਭਾ (ਵਿਅਕਤੀਗਤ ਸਿਹਤ ਖਾਤਾ) ਪਤਾ, ਜੇਕਰ ਪਤਾ ਹੋਵੇ`
- **Verified Back-Translation (After):** `Deceased person's ABHA (Personal/Individual Health Account) address, if known`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ABHA` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(ABHA)'.)

### M165. `question / abha_number / label`
- **Item:** `question / abha_number / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `ABHA number of the deceased (14 digits), if known`
- **Previous Text:** `ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਆਭਾ (ABHA) ਨੰਬਰ (14 ਅੰਕਾਂ ਦਾ), ਜੇਕਰ ਪਤਾ ਹੋਵੇ`
- **Blind Back-Translation (Before):** `The deceased person's ABHA (ABHA) number (14 digits), if known`
- **Corrected Text:** `ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਆਭਾ (ਵਿਅਕਤੀਗਤ ਸਿਹਤ ਖਾਤਾ) ਨੰਬਰ (14 ਅੰਕਾਂ ਦਾ), ਜੇਕਰ ਪਤਾ ਹੋਵੇ`
- **Verified Back-Translation (After):** `Deceased person's ABHA (Personal/Individual Health Account) number (14-digit), if known`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ABHA` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(ABHA)'.)

### M166. `question / comment / label`
- **Item:** `question / comment / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(comment) Comment`
- **Previous Text:** `(ਟਿੱਪਣੀ) ਟਿੱਪਣੀ`
- **Blind Back-Translation (Before):** `(Comment) Comment`
- **Corrected Text:** `(comment) ਟਿੱਪਣੀ`
- **Verified Back-Translation (After):** `(comment) Comment`
- **Clinical / Verbal Autopsy Rationale:** Translated identifier prefix: converts `(comment)` to `'(ਟਿੱਪਣੀ) ਟਿੱਪਣੀ'` duplicating the Punjabi word instead of preserving `'(comment) ਟਿੱਪਣੀ'`. (BT note: Translated '(comment)' prefix into Punjabi '(ਟਿੱਪਣੀ) ਟਿੱਪਣੀ'!)

### M167. `question / neonatal_childA / label`
- **Item:** `question / neonatal_childA / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Neonatal child questions part A`
- **Previous Text:** `ਨਵਜੰਮੇ ਬੱਚੇ ਸੰਬੰਧੀ ਸਵਾਲ ਭਾਗ ਏ`
- **Blind Back-Translation (Before):** `Questions regarding newborn baby Part A`
- **Corrected Text:** `ਨਵਜੰਮੇ ਅਤੇ ਬੱਚਿਆਂ ਸੰਬੰਧੀ ਸਵਾਲ ਭਾਗ ਏ`
- **Verified Back-Translation (After):** `Newborn and child-related questions Section A`
- **Clinical / Verbal Autopsy Rationale:** Collapsed population header: `'ਨਵਜੰਮੇ ਬੱਚੇ ਸੰਬੰਧੀ ਸਵਾਲ'` mentions only newborn babies, omitting older children (`'ਨਵਜੰਮੇ ਅਤੇ ਬੱਚਿਆਂ ਸੰਬੰਧੀ ਸਵਾਲ'`, compare `neonatal_child|label`). (BT note: Collapses 'neonatal and child' into 'newborn baby' (ਨਵਜੰਮੇ ਬੱਚੇ) only, omitting older children!)

### M168. `question / neonatal_childB / label`
- **Item:** `question / neonatal_childB / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(neonatal_childB) Neonatal child questions part B`
- **Previous Text:** `(neonatal_childB) ਨਵਜੰਮੇ ਬੱਚੇ ਸੰਬੰਧੀ ਸਵਾਲ ਭਾਗ ਬੀ`
- **Blind Back-Translation (Before):** `(neonatal_childB) Questions regarding newborn baby Part B`
- **Corrected Text:** `(neonatal_childB) ਨਵਜੰਮੇ ਅਤੇ ਬੱਚਿਆਂ ਸੰਬੰਧੀ ਸਵਾਲ ਭਾਗ ਬੀ`
- **Verified Back-Translation (After):** `(neonatal_childB) Newborn and child-related questions Section B`
- **Clinical / Verbal Autopsy Rationale:** Collapsed population header: `'ਨਵਜੰਮੇ ਬੱਚੇ ਸੰਬੰਧੀ ਸਵਾਲ'` mentions only newborn babies, omitting older children (`'ਨਵਜੰਮੇ ਅਤੇ ਬੱਚਿਆਂ ਸੰਬੰਧੀ ਸਵਾਲ'`, compare `neonatal_child|label`). (BT note: Retains (neonatal_childB); collapses 'neonatal and child' into 'newborn baby' only!)

### M169. `question / neonatal_childC / label`
- **Item:** `question / neonatal_childC / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Neonatal child questions part C`
- **Previous Text:** `ਨਵਜੰਮੇ ਬੱਚੇ ਸੰਬੰਧੀ ਸਵਾਲ ਭਾਗ ਸੀ`
- **Blind Back-Translation (Before):** `Questions regarding newborn baby Part C`
- **Corrected Text:** `ਨਵਜੰਮੇ ਅਤੇ ਬੱਚਿਆਂ ਸੰਬੰਧੀ ਸਵਾਲ ਭਾਗ ਸੀ`
- **Verified Back-Translation (After):** `Newborn and child-related questions Section C`
- **Clinical / Verbal Autopsy Rationale:** Collapsed population header: `'ਨਵਜੰਮੇ ਬੱਚੇ ਸੰਬੰਧੀ ਸਵਾਲ'` mentions only newborn babies, omitting older children (`'ਨਵਜੰਮੇ ਅਤੇ ਬੱਚਿਆਂ ਸੰਬੰਧੀ ਸਵਾਲ'`, compare `neonatal_child|label`). (BT note: ਨਵਜੰਮੇ ਬੱਚੇ ਸੰਬੰਧੀ ਸਵਾਲ ('Questions regarding newborn baby' — collapses 'neonatal and child' into 'newborn baby' only, omitting older children!).)

### M170. `question / noteend / label`
- **Item:** `question / noteend / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `[ Inform the respondent that the VA interview has come to an end. Thank the respondent for their time and answers, and ask if the respondent has any question(s) or comment(s) to make. Use this section to record any additional details you and/or the respondent have about the interview. ]`
- **Previous Text:** `[ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਦੱਸੋ ਕਿ VA ਇੰਟਰਵਿਊ ਖ਼ਤਮ ਹੋ ਗਈ ਹੈ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦਾ ਉਹਨਾਂ ਦੇ ਸਮੇਂ ਅਤੇ ਜਵਾਬਾਂ ਲਈ ਧੰਨਵਾਦ ਕਰੋ, ਅਤੇ ਪੁੱਛੋ ਕਿ ਕੀ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦਾ ਕੋਈ ਸਵਾਲ ਜਾਂ ਟਿੱਪਣੀ ਹੈ। ਇੰਟਰਵਿਊ ਬਾਰੇ ਤੁਹਾਡੇ ਅਤੇ/ਜਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਕੋਲ ਕੋਈ ਵੀ ਵਾਧੂ ਵੇਰਵਾ ਹੋਵੇ ਤਾਂ ਉਸਨੂੰ ਦਰਜ ਕਰਨ ਲਈ ਇਸ ਭਾਗ ਦੀ ਵਰਤੋਂ ਕਰੋ। ]`
- **Blind Back-Translation (Before):** `[ Tell the respondent that the VA interview has ended. Thank the respondent for their time and answers, and ask if the respondent has any question or comment. Use this section to record any additional details you and/or the respondent have about the interview. ]`
- **Corrected Text:** `[ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਦੱਸੋ ਕਿ ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਇੰਟਰਵਿਊ ਖ਼ਤਮ ਹੋ ਗਈ ਹੈ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦਾ ਉਹਨਾਂ ਦੇ ਸਮੇਂ ਅਤੇ ਜਵਾਬਾਂ ਲਈ ਧੰਨਵਾਦ ਕਰੋ, ਅਤੇ ਪੁੱਛੋ ਕਿ ਕੀ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦਾ ਕੋਈ ਸਵਾਲ ਜਾਂ ਟਿੱਪਣੀ ਹੈ। ਇੰਟਰਵਿਊ ਬਾਰੇ ਤੁਹਾਡੇ ਅਤੇ/ਜਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਕੋਲ ਕੋਈ ਵੀ ਵਾਧੂ ਵੇਰਵਾ ਹੋਵੇ ਤਾਂ ਉਸਨੂੰ ਦਰਜ ਕਰਨ ਲਈ ਇਸ ਭਾਗ ਦੀ ਵਰਤੋਂ ਕਰੋ। ]`
- **Verified Back-Translation (After):** `[ Tell the respondent that the Verbal Autopsy (V.A.) interview has ended. Thank the respondent for their time and answers, and ask whether the respondent has any question or comment. Use this section to record any additional detail that you and/or the respondent have about the interview. ]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains raw Latin 'VA'.)

### M171. `question / notenarr / label`
- **Item:** `question / notenarr / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Some of the following questions may be repetetive or irrelevant to the respondent but they are very important in the COD assignment process.`
- **Previous Text:** `ਹੇਠਾਂ ਦਿੱਤੇ ਕੁਝ ਸਵਾਲ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਦੁਹਰਾਅ ਵਾਲੇ ਜਾਂ ਗੈਰ-ਜ਼ਰੂਰੀ ਲੱਗ ਸਕਦੇ ਹਨ, ਪਰ ਇਹ ਮੌਤ ਦਾ ਕਾਰਨ (COD) ਤੈਅ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਬਹੁਤ ਜ਼ਰੂਰੀ ਹਨ।`
- **Blind Back-Translation (Before):** `Some of the following questions may seem repetitive or unnecessary to the respondent, but these are very important in the process of determining the cause of death (COD).`
- **Corrected Text:** `ਹੇਠਾਂ ਦਿੱਤੇ ਕੁਝ ਸਵਾਲ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਦੁਹਰਾਅ ਵਾਲੇ ਜਾਂ ਗੈਰ-ਜ਼ਰੂਰੀ ਲੱਗ ਸਕਦੇ ਹਨ, ਪਰ ਇਹ ਮੌਤ ਦਾ ਕਾਰਨ (ਸੀ.ਓ.ਡੀ.) ਤੈਅ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਬਹੁਤ ਜ਼ਰੂਰੀ ਹਨ।`
- **Verified Back-Translation (After):** `Some of the questions below may seem repetitive or unnecessary to the respondent, but they are essential in the process of determining the cause of death (C.O.D.).`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COD` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(COD)'.)

### M172. `question / noteon / label`
- **Item:** `question / noteon / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Record detailed notes of response or audio record the response if the option is available. If needed, probe the respondent for additional details on when the deceased recognized symptoms, abnormalities, care sought, etc. Ask the respondent if any medical records from the time preceding death are available and record any relevant information. Some of the following questions may be repetetive or irrelevant to the respondent but they are very important in the COD assignment process.`
- **Previous Text:** `ਜਵਾਬ ਦੇ ਵਿਸਤ੍ਰਿਤ ਨੋਟ ਦਰਜ ਕਰੋ ਜਾਂ ਜੇਕਰ ਵਿਕਲਪ ਉਪਲਬਧ ਹੋਵੇ ਤਾਂ ਜਵਾਬ ਨੂੰ ਆਡੀਓ ਰਿਕਾਰਡ ਕਰੋ। ਜੇਕਰ ਲੋੜ ਹੋਵੇ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਤੋਂ ਇਸ ਬਾਰੇ ਹੋਰ ਵੇਰਵੇ ਪੁੱਛੋ ਕਿ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੇ ਲੱਛਣਾਂ, ਅਸਧਾਰਨਤਾਵਾਂ, ਲਏ ਗਏ ਇਲਾਜ/ਦੇਖਭਾਲ ਆਦਿ ਦੀ ਪਛਾਣ ਕਦੋਂ ਕੀਤੀ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਪੁੱਛੋ ਕਿ ਕੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਸਮੇਂ ਦਾ ਕੋਈ ਡਾਕਟਰੀ ਰਿਕਾਰਡ ਉਪਲਬਧ ਹੈ ਅਤੇ ਕੋਈ ਵੀ ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਦਰਜ ਕਰੋ। ਹੇਠਾਂ ਦਿੱਤੇ ਕੁਝ ਸਵਾਲ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਦੁਹਰਾਏ ਗਏ ਜਾਂ ਗੈਰ-ਜ਼ਰੂਰੀ ਲੱਗ ਸਕਦੇ ਹਨ ਪਰ ਉਹ ਮੌਤ ਦਾ ਕਾਰਨ (COD) ਨਿਰਧਾਰਤ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਬਹੁਤ ਮਹੱਤਵਪੂਰਨ ਹਨ।`
- **Blind Back-Translation (Before):** `Record detailed notes of the response or audio-record the response if the option is available. If needed, ask the respondent for further details about when the deceased person identified symptoms, abnormalities, treatment/care taken, etc. Ask the respondent whether any medical record from the period before death is available and record any relevant information. Some of the following questions may seem repetitive or unnecessary to the respondent, but they are very important in the process of determining the cause of death (COD).`
- **Corrected Text:** `ਜਵਾਬ ਦੇ ਵਿਸਤ੍ਰਿਤ ਨੋਟ ਦਰਜ ਕਰੋ ਜਾਂ ਜੇਕਰ ਵਿਕਲਪ ਉਪਲਬਧ ਹੋਵੇ ਤਾਂ ਜਵਾਬ ਨੂੰ ਆਡੀਓ ਰਿਕਾਰਡ ਕਰੋ। ਜੇਕਰ ਲੋੜ ਹੋਵੇ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਤੋਂ ਇਸ ਬਾਰੇ ਹੋਰ ਵੇਰਵੇ ਪੁੱਛੋ ਕਿ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੇ ਲੱਛਣਾਂ, ਅਸਧਾਰਨਤਾਵਾਂ, ਲਏ ਗਏ ਇਲਾਜ/ਦੇਖਭਾਲ ਆਦਿ ਦੀ ਪਛਾਣ ਕਦੋਂ ਕੀਤੀ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਪੁੱਛੋ ਕਿ ਕੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਸਮੇਂ ਦਾ ਕੋਈ ਡਾਕਟਰੀ ਰਿਕਾਰਡ ਉਪਲਬਧ ਹੈ ਅਤੇ ਕੋਈ ਵੀ ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਦਰਜ ਕਰੋ। ਹੇਠਾਂ ਦਿੱਤੇ ਕੁਝ ਸਵਾਲ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਦੁਹਰਾਏ ਗਏ ਜਾਂ ਗੈਰ-ਜ਼ਰੂਰੀ ਲੱਗ ਸਕਦੇ ਹਨ ਪਰ ਉਹ ਮੌਤ ਦਾ ਕਾਰਨ (ਸੀ.ਓ.ਡੀ.) ਨਿਰਧਾਰਤ ਕਰਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਬਹੁਤ ਮਹੱਤਵਪੂਰਨ ਹਨ।`
- **Verified Back-Translation (After):** `Record detailed notes of the response or audio-record the response if the option is available. If needed, ask the respondent for further details about when the deceased person recognized symptoms, abnormalities, treatment/care taken, etc. Ask the respondent whether any medical record from the period before death is available and record any relevant information. Some of the questions below may seem repeated or unnecessary to the respondent, but they are very important in the process of determining the cause of death (C.O.D.).`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COD` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains Latin '(COD)'.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M173. `question / reachinghealthcare / label`
- **Item:** `question / reachinghealthcare / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Reaching health care facility (HCF)`
- **Previous Text:** `ਸਿਹਤ ਕੇਂਦਰ (HCF) ਪਹੁੰਚਣਾ`
- **Blind Back-Translation (Before):** `Reaching a health center (HCF)`
- **Corrected Text:** `ਸਿਹਤ ਕੇਂਦਰ (ਐੱਚ.ਸੀ.ਐੱਫ.) ਪਹੁੰਚਣਾ`
- **Verified Back-Translation (After):** `Reaching a health center/facility (H.C.F.)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HCF` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains raw Latin '(HCF)'.)

### M174. `question / sa02 / label`
- **Item:** `question / sa02 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `3. Was any health care sought for the illness that led to death?`
- **Previous Text:** `3. ਕੀ ਜਿਸ ਬਿਮਾਰੀ ਕਰਕੇ ਮੌਤ ਹੋਈ, ਉਸ ਲਈ ਕੋਈ ਸਿਹਤ ਸੰਭਾਲ/ਇਲਾਜ ਕਰਵਾਇਆ ਗਿਆ ਸੀ?`
- **Blind Back-Translation (Before):** `3. Was any healthcare/treatment obtained/done for the illness due to which death occurred?`
- **Corrected Text:** `3. ਕੀ ਜਿਸ ਬਿਮਾਰੀ ਕਰਕੇ ਮੌਤ ਹੋਈ, ਉਸ ਲਈ ਇਲਾਜ/ਸਿਹਤ ਸੰਭਾਲ ਲੈਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `3. Was an attempt made to seek treatment/health care for the illness because of which death occurred?`
- **Clinical / Verbal Autopsy Rationale:** Meaning shift (`received` vs `sought`): `'ਕੋਈ ਸਿਹਤ ਸੰਭਾਲ/ਇਲਾਜ ਕਰਵਾਇਆ ਗਿਆ ਸੀ?'` means 'was treatment obtained/done?' instead of `'ਇਲਾਜ/ਸਿਹਤ ਸੰਭਾਲ ਲੈਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਗਈ ਸੀ?'` ('sought'). (BT note: ਕਰਵਾਇਆ ਗਿਆ ਸੀ ('had done/received' vs 'sought').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M175. `question / sa07_a / label`
- **Item:** `question / sa07_a / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `6.1 Please specify the other transport used to reach HCF from home`
- **Previous Text:** `6.1 ਕਿਰਪਾ ਕਰਕੇ ਘਰ ਤੋਂ ਸਿਹਤ ਕੇਂਦਰ (HCF) ਪਹੁੰਚਣ ਲਈ ਵਰਤਿਆ ਗਿਆ ਆਵਾਜਾਈ ਦਾ ਹੋਰ ਸਾਧਨ ਦੱਸੋ`
- **Blind Back-Translation (Before):** `6.1 Please specify other means of transport used to reach the health center (HCF) from home`
- **Corrected Text:** `6.1 ਕਿਰਪਾ ਕਰਕੇ ਘਰ ਤੋਂ ਸਿਹਤ ਕੇਂਦਰ (ਐੱਚ.ਸੀ.ਐੱਫ.) ਪਹੁੰਚਣ ਲਈ ਵਰਤਿਆ ਗਿਆ ਆਵਾਜਾਈ ਦਾ ਹੋਰ ਸਾਧਨ ਦੱਸੋ`
- **Verified Back-Translation (After):** `6.1 Please state the other mode/means of transport used to reach the health center/facility (H.C.F.) from home`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HCF` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains raw Latin '(HCF)'.)

### M176. `question / sa07 / label`
- **Item:** `question / sa07 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `6. What transport was used to reach HCF from home`
- **Previous Text:** `6. ਘਰ ਤੋਂ ਸਿਹਤ ਕੇਂਦਰ (HCF) ਪਹੁੰਚਣ ਲਈ ਆਵਾਜਾਈ ਦੇ ਕਿਹੜੇ ਸਾਧਨ ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `6. Which means of transport was used to reach the health center (HCF) from home?`
- **Corrected Text:** `6. ਘਰ ਤੋਂ ਸਿਹਤ ਕੇਂਦਰ (ਐੱਚ.ਸੀ.ਐੱਫ.) ਪਹੁੰਚਣ ਲਈ ਆਵਾਜਾਈ ਦੇ ਕਿਹੜੇ ਸਾਧਨ ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `6. Which mode/means of transport was used to reach the health center/facility (H.C.F.) from home?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HCF` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains raw Latin '(HCF)'.)

### M177. `question / sa09 / label`
- **Item:** `question / sa09 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `7. How many HCF did you take the patient`
- **Previous Text:** `7. ਤੁਸੀਂ ਮਰੀਜ਼ ਨੂੰ ਕਿੰਨੇ ਸਿਹਤ ਕੇਂਦਰਾਂ (HCF) ਵਿੱਚ ਲੈ ਕੇ ਗਏ ਸੀ?`
- **Blind Back-Translation (Before):** `7. To how many health centers (HCF) did you take the patient?`
- **Corrected Text:** `7. ਤੁਸੀਂ ਮਰੀਜ਼ ਨੂੰ ਕਿੰਨੇ ਸਿਹਤ ਕੇਂਦਰਾਂ (ਐੱਚ.ਸੀ.ਐੱਫ.) ਵਿੱਚ ਲੈ ਕੇ ਗਏ ਸੀ?`
- **Verified Back-Translation (After):** `7. To how many health centers/facilities (H.C.F.) did you take the patient?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HCF` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Contains raw Latin '(HCF)'.)

### M178. `question / Id10002 / hint`
- **Item:** `question / Id10002 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:red">Should be completed by the central office.HIGH corresponds to more than 1% of deaths due to HIV/AIDS, LOW around 0.1%, VERY LOW  less than 0.01%. Filling in during the interview is not mandatory. Usually the value is predetermined for the region.</span>`
- **Previous Text:** `<span style="color:red">ਕੇਂਦਰੀ ਦਫ਼ਤਰ ਦੁਆਰਾ ਭਰਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। 'ਉੱਚ' (HIGH) ਦਾ ਮਤਲਬ ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ (HIV/AIDS) ਕਾਰਨ ਹੋਣ ਵਾਲੀਆਂ 1% ਤੋਂ ਵੱਧ ਮੌਤਾਂ ਹਨ, 'ਘੱਟ' (LOW) ਦਾ ਮਤਲਬ ਲਗਭਗ 0.1%, 'ਬਹੁਤ ਘੱਟ' (VERY LOW) ਦਾ ਮਤਲਬ 0.01% ਤੋਂ ਘੱਟ ਹੈ। ਇੰਟਰਵਿਊ ਦੌਰਾਨ ਇਸਨੂੰ ਭਰਨਾ ਲਾਜ਼ਮੀ ਨਹੀਂ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ ਇਸ ਖੇਤਰ ਲਈ ਇਹ ਮੁੱਲ ਪਹਿਲਾਂ ਤੋਂ ਨਿਰਧਾਰਤ ਹੁੰਦਾ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:red">Must be filled by the central office. 'High' (HIGH) means more than 1% deaths caused by HIV/AIDS (ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ (HIV/AIDS)), 'Low' (LOW) means approximately 0.1%, 'Very low' (VERY LOW) means less than 0.01%. It is not mandatory to fill this during the interview. Usually this value is predetermined for this area.</span>`
- **Corrected Text:** `<span style="color:red">ਕੇਂਦਰੀ ਦਫ਼ਤਰ ਦੁਆਰਾ ਭਰਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। 'ਜ਼ਿਆਦਾ' ਦਾ ਮਤਲਬ ਕੁੱਲ ਮੌਤਾਂ ਵਿੱਚੋਂ 1% ਤੋਂ ਵੱਧ ਮੌਤਾਂ ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ ਕਾਰਨ ਹੋਣੀਆਂ ਹਨ, 'ਘੱਟ' ਦਾ ਮਤਲਬ ਲਗਭਗ 0.1%, 'ਬਹੁਤ ਘੱਟ' ਦਾ ਮਤਲਬ 0.01% ਤੋਂ ਘੱਟ ਹੈ। ਇੰਟਰਵਿਊ ਦੌਰਾਨ ਇਸਨੂੰ ਭਰਨਾ ਲਾਜ਼ਮੀ ਨਹੀਂ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ ਇਸ ਖੇਤਰ ਲਈ ਇਹ ਮੁੱਲ ਪਹਿਲਾਂ ਤੋਂ ਨਿਰਧਾਰਤ ਹੁੰਦਾ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:red">Should be filled by the central office. 'High' means more than 1% of total deaths being due to HIV/AIDS, 'Low' means approximately 0.1%, 'Very low' means less than 0.01%. It is not mandatory to fill this during the interview. Usually this value is pre-determined for this region.</span>`
- **Clinical / Verbal Autopsy Rationale:** Denominator ambiguity (`>1%` of total deaths) + quoted choice mismatch + raw Latin: `'ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ ਕਾਰਨ ਹੋਣ ਵਾਲੀਆਂ 1% ਤੋਂ ਵੱਧ ਮੌਤਾਂ'` can be read as '>1% of ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ deaths' instead of `>1%` of ALL deaths (`'ਕੁੱਲ ਮੌਤਾਂ ਵਿੱਚੋਂ 1% ਤੋਂ ਵੱਧ ਮੌਤਾਂ ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ ਕਾਰਨ'`), quotes `'ਉੱਚ'` instead of `HIGH_LOW_VERY/high` label `'ਜ਼ਿਆਦਾ'`, and retains raw `'HIGH'`, `'LOW'`, `'VERY LOW'`. Retains raw English/Latin token(s) `HIGH, HIV/AIDS, LOW, VERY` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Retains English tokens (HIGH), (LOW), (VERY LOW), (HIV/AIDS). Check denominator ambiguity in 'ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ ਕਾਰਨ ਹੋਣ ਵਾਲੀਆਂ 1% ਤੋਂ ਵੱਧ ਮੌਤਾਂ' ('more than 1% deaths occurring due to HIV/AIDS' vs '>1% of all deaths are due to HIV/AIDS').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M179. `question / Id10003 / hint`
- **Item:** `question / Id10003 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:red">Should be completed by the central office.HIGH corresponds to more than 1% of deaths due to malaria, LOW around 0.1%, VERY LOW less than 0.01%. Filling in during the interview is not mandatory. Usually the value is predetermined for the region.</span>`
- **Previous Text:** `<span style="color:red">ਕੇਂਦਰੀ ਦਫ਼ਤਰ ਦੁਆਰਾ ਭਰਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। 'ਉੱਚ' (HIGH) ਦਾ ਮਤਲਬ ਮਲੇਰੀਆ ਕਾਰਨ ਹੋਣ ਵਾਲੀਆਂ 1% ਤੋਂ ਵੱਧ ਮੌਤਾਂ ਹਨ, 'ਘੱਟ' (LOW) ਦਾ ਮਤਲਬ ਲਗਭਗ 0.1%, 'ਬਹੁਤ ਘੱਟ' (VERY LOW) ਦਾ ਮਤਲਬ 0.01% ਤੋਂ ਘੱਟ ਹੈ। ਇੰਟਰਵਿਊ ਦੌਰਾਨ ਇਸਨੂੰ ਭਰਨਾ ਲਾਜ਼ਮੀ ਨਹੀਂ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ ਇਸ ਖੇਤਰ ਲਈ ਇਹ ਮੁੱਲ ਪਹਿਲਾਂ ਤੋਂ ਨਿਰਧਾਰਤ ਹੁੰਦਾ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:red">Must be filled by the central office. 'High' (HIGH) means more than 1% deaths caused by malaria, 'Low' (LOW) means approximately 0.1%, 'Very low' (VERY LOW) means less than 0.01%. It is not mandatory to fill this during the interview. Usually this value is predetermined for this area.</span>`
- **Corrected Text:** `<span style="color:red">ਕੇਂਦਰੀ ਦਫ਼ਤਰ ਦੁਆਰਾ ਭਰਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। 'ਜ਼ਿਆਦਾ' ਦਾ ਮਤਲਬ ਕੁੱਲ ਮੌਤਾਂ ਵਿੱਚੋਂ 1% ਤੋਂ ਵੱਧ ਮੌਤਾਂ ਮਲੇਰੀਆ ਕਾਰਨ ਹੋਣੀਆਂ ਹਨ, 'ਘੱਟ' ਦਾ ਮਤਲਬ ਲਗਭਗ 0.1%, 'ਬਹੁਤ ਘੱਟ' ਦਾ ਮਤਲਬ 0.01% ਤੋਂ ਘੱਟ ਹੈ। ਇੰਟਰਵਿਊ ਦੌਰਾਨ ਇਸਨੂੰ ਭਰਨਾ ਲਾਜ਼ਮੀ ਨਹੀਂ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ ਇਸ ਖੇਤਰ ਲਈ ਇਹ ਮੁੱਲ ਪਹਿਲਾਂ ਤੋਂ ਨਿਰਧਾਰਤ ਹੁੰਦਾ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:red">Should be filled by the central office. 'High' means more than 1% of total deaths being due to malaria, 'Low' means approximately 0.1%, 'Very low' means less than 0.01%. It is not mandatory to fill this during the interview. Usually this value is pre-determined for this region.</span>`
- **Clinical / Verbal Autopsy Rationale:** Denominator ambiguity (`>1%` of total deaths) + quoted choice mismatch + raw Latin: `'ਮਲੇਰੀਆ ਕਾਰਨ ਹੋਣ ਵਾਲੀਆਂ 1% ਤੋਂ ਵੱਧ ਮੌਤਾਂ'` can be read as '>1% of ਮਲੇਰੀਆ deaths' instead of `>1%` of ALL deaths (`'ਕੁੱਲ ਮੌਤਾਂ ਵਿੱਚੋਂ 1% ਤੋਂ ਵੱਧ ਮੌਤਾਂ ਮਲੇਰੀਆ ਕਾਰਨ'`), quotes `'ਉੱਚ'` instead of `HIGH_LOW_VERY/high` label `'ਜ਼ਿਆਦਾ'`, and retains raw `'HIGH'`, `'LOW'`, `'VERY LOW'`. Retains raw English/Latin token(s) `HIGH, LOW, VERY` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Retains English tokens (HIGH), (LOW), (VERY LOW). Same '>1%' phrasing as Id10002|hint.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M180. `question / Id10077_a / hint`
- **Item:** `question / Id10077_a / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Establish whether the deceased died within 7 days or more of the accident or injury that led to death. This is important as it will determine the length of the VA interview. If within 7 days then the deceased likely died from the accident or injury and only maternal questions will be asked in addition to the injury section. If more than 7 days, the full VA interview will be conducted.`
- **Previous Text:** `ਇਹ ਪਤਾ ਲਗਾਓ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮੌਤ ਉਸ ਹਾਦਸੇ ਜਾਂ ਸੱਟ ਤੋਂ 7 ਦਿਨਾਂ ਦੇ ਅੰਦਰ ਹੋਈ ਸੀ ਜਾਂ ਵੱਧ ਸਮੇਂ ਬਾਅਦ, ਜਿਸ ਕਾਰਨ ਮੌਤ ਹੋਈ ਸੀ। ਇਹ ਮਹੱਤਵਪੂਰਨ ਹੈ ਕਿਉਂਕਿ ਇਹ VA ਇੰਟਰਵਿਊ ਦੀ ਲੰਬਾਈ ਤੈਅ ਕਰੇਗਾ। ਜੇਕਰ 7 ਦਿਨਾਂ ਦੇ ਅੰਦਰ ਹੋਈ ਹੈ, ਤਾਂ ਸੰਭਾਵਨਾ ਹੈ ਕਿ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮੌਤ ਹਾਦਸੇ ਜਾਂ ਸੱਟ ਕਾਰਨ ਹੋਈ ਸੀ ਅਤੇ ਸੱਟ ਵਾਲੇ ਭਾਗ ਤੋਂ ਇਲਾਵਾ ਸਿਰਫ਼ ਮਾਵਾਂ ਨਾਲ ਸਬੰਧਤ ਸਵਾਲ ਹੀ ਪੁੱਛੇ ਜਾਣਗੇ। ਜੇਕਰ 7 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮਾਂ ਹੈ, ਤਾਂ ਪੂਰੀ VA ਇੰਟਰਵਿਊ ਲਈ ਜਾਵੇਗੀ।`
- **Blind Back-Translation (Before):** `Find out whether the deceased person died within 7 days or after more time from the accident or injury that caused death. This is important because it will determine the length of the VA interview. If it occurred within 7 days, it is likely that the deceased person died due to the accident or injury and apart from the injury section only maternal-related questions will be asked. If more than 7 days, a full VA interview will be conducted.`
- **Corrected Text:** `ਇਹ ਪਤਾ ਲਗਾਓ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮੌਤ ਉਸ ਹਾਦਸੇ ਜਾਂ ਸੱਟ ਤੋਂ 7 ਦਿਨਾਂ ਦੇ ਅੰਦਰ ਹੋਈ ਸੀ ਜਾਂ ਵੱਧ ਸਮੇਂ ਬਾਅਦ, ਜਿਸ ਕਾਰਨ ਮੌਤ ਹੋਈ ਸੀ। ਇਹ ਮਹੱਤਵਪੂਰਨ ਹੈ ਕਿਉਂਕਿ ਇਹ ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਇੰਟਰਵਿਊ ਦੀ ਲੰਬਾਈ ਤੈਅ ਕਰੇਗਾ। ਜੇਕਰ 7 ਦਿਨਾਂ ਦੇ ਅੰਦਰ ਹੋਈ ਹੈ, ਤਾਂ ਸੰਭਾਵਨਾ ਹੈ ਕਿ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮੌਤ ਹਾਦਸੇ ਜਾਂ ਸੱਟ ਕਾਰਨ ਹੋਈ ਸੀ ਅਤੇ ਸੱਟ ਵਾਲੇ ਭਾਗ ਤੋਂ ਇਲਾਵਾ ਸਿਰਫ਼ ਮਾਵਾਂ ਨਾਲ ਸਬੰਧਤ ਸਵਾਲ ਹੀ ਪੁੱਛੇ ਜਾਣਗੇ। ਜੇਕਰ 7 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮਾਂ ਹੈ, ਤਾਂ ਪੂਰੀ ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਇੰਟਰਵਿਊ ਲਈ ਜਾਵੇਗੀ।`
- **Verified Back-Translation (After):** `Find out whether the deceased person's death occurred within 7 days of, or more time after, that accident or injury which caused the death. This is important because it will determine the length of the verbal autopsy (VA) interview. If it occurred within 7 days, it is likely that the deceased person died due to the accident or injury, and apart from the injury section, only questions related to mothers (maternal questions) will be asked. If it is more than 7 days, the full verbal autopsy (VA) interview will be conducted.`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Retains Latin abbreviation 'VA' twice.)

### M181. `question / Id10106 / hint`
- **Item:** `question / Id10106 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the baby first cry within 5 minutes (interviewer to enter 4 minutes) or after more than 5 minutes (interviewer to enter 6 minutes)? For don't know, enter "99." For refused, enter "88." If the respondent says the baby never cried, go back and enter "No" to Id10104, "Did the baby ever cry?"`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਬੱਚਾ ਪਹਿਲੀ ਵਾਰ 5 ਮਿੰਟਾਂ ਦੇ ਅੰਦਰ ਰੋਇਆ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਮਿੰਟ ਦਰਜ ਕਰੇ) ਜਾਂ 5 ਮਿੰਟ ਤੋਂ ਬਾਅਦ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 6 ਮਿੰਟ ਦਰਜ ਕਰੇ)? 'ਪਤਾ ਨਹੀਂ' ਲਈ "99" ਦਰਜ ਕਰੋ। 'ਇਨਕਾਰ ਕੀਤਾ' ਲਈ "88" ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਕਹਿੰਦਾ ਹੈ ਕਿ ਬੱਚਾ ਕਦੇ ਨਹੀਂ ਰੋਇਆ, ਤਾਂ ਵਾਪਸ ਜਾਓ ਅਤੇ Id10104 "ਕੀ ਬੱਚਾ ਕਦੇ ਰੋਇਆ ਸੀ?" ਲਈ "ਨਹੀਂ" ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `If the respondent is unable to answer, ask: Did the baby cry for the first time within 5 minutes (interviewer should enter 4 minutes) or after 5 minutes (interviewer should enter 6 minutes)? Enter "99" for 'Don't know'. Enter "88" for 'Refused'. If the respondent says the baby never cried, go back and enter "No" ("ਨਹੀਂ") for Id10104 "Did the baby ever cry?".`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਬੱਚਾ ਪਹਿਲੀ ਵਾਰ 5 ਮਿੰਟਾਂ ਦੇ ਅੰਦਰ ਰੋਇਆ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਮਿੰਟ ਦਰਜ ਕਰੇ) ਜਾਂ 5 ਮਿੰਟ ਤੋਂ ਬਾਅਦ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 6 ਮਿੰਟ ਦਰਜ ਕਰੇ)? "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਕਹਿੰਦਾ ਹੈ ਕਿ ਬੱਚਾ ਕਦੇ ਨਹੀਂ ਰੋਇਆ, ਤਾਂ ਵਾਪਸ ਜਾਓ ਅਤੇ Id10104 "ਕੀ ਬੱਚਾ ਕਦੇ ਰੋਇਆ ਸੀ?" ਲਈ "ਨਹੀਂ" ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `If the respondent is unable to answer, ask: Did the baby cry for the first time within 5 minutes (interviewer should enter 4 minutes) or after 5 minutes (interviewer should enter 6 minutes)? For "Don't know" enter "99". For "Refused to answer" enter "88". If the respondent says that the baby never cried, go back and enter "No" for Id10104 "Did the baby ever cry?".`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: quotes non-canonical `'Refused'` string instead of exact `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M182. `question / Id10116 / hint`
- **Item:** `question / Id10116 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Macerated means the body was pulpy. This indicates that the baby has been dead inside the mother for some time.`
- **Previous Text:** `ਮੈਸੇਰੇਟਿਡ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਸਰੀਰ ਪੋਲਾ ਜਾਂ ਗਿੱਲਗਿੱਲਾ ਸੀ। ਇਹ ਦਰਸਾਉਂਦਾ ਹੈ ਕਿ ਬੱਚਾ ਮਾਂ ਦੇ ਅੰਦਰ ਕੁਝ ਸਮੇਂ ਤੋਂ ਮਰਿਆ ਹੋਇਆ ਸੀ।`
- **Blind Back-Translation (Before):** `Macerated (ਮੈਸੇਰੇਟਿਡ) means the body was soft/spongy or soggy/pulpy. This indicates that the baby had been dead inside the mother for some time.`
- **Corrected Text:** `ਸਰੀਰ ਪੋਲਾ, ਗਿੱਲਗਿੱਲਾ ਅਤੇ ਚਮੜੀ ਉੱਤਰਨਾ (ਮੈਸੇਰੇਟਿਡ) ਦਰਸਾਉਂਦਾ ਹੈ ਕਿ ਬੱਚਾ ਮਾਂ ਦੇ ਅੰਦਰ ਕੁਝ ਸਮੇਂ ਤੋਂ ਮਰਿਆ ਹੋਇਆ ਸੀ।`
- **Verified Back-Translation (After):** `A soft, soggy/pulpy body and skin peeling off (macerated) indicates that the baby had been dead inside the mother for some time.`
- **Clinical / Verbal Autopsy Rationale:** Say-It-Aloud macerated defect: leads with opaque phonetic transliteration `'ਮੈਸੇਰੇਟਿਡ ਦਾ ਮਤਲਬ ਹੈ...'` without framing the Punjabi skin/body condition first. (BT note: Starts with transliterated English medical term 'ਮੈਸੇਰੇਟਿਡ' followed by plain Punjabi explanation.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M183. `question / Id10148_a / hint`
- **Item:** `question / Id10148_a / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine number of days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `ਜੇਕਰ 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੋਵੇ, ਤਾਂ 0 ਦਿਨ ਦਰਜ ਕਰੋ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਪਤਾ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। 'ਪਤਾ ਨਹੀਂ' ਲਈ "99" ਦਰਜ ਕਰੋ। 'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕਰਨ' 'ਤੇ "88" ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to find the number of days. Enter "99" for 'Don't know'. Enter "88" upon 'Refusing to answer'.`
- **Corrected Text:** `ਜੇਕਰ 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੋਵੇ, ਤਾਂ 0 ਦਿਨ ਦਰਜ ਕਰੋ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਪਤਾ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to find the number of days. For "Don't know", enter "99". For "Refused to answer", enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: quotes non-canonical `'Refused'` string instead of exact `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M184. `question / Id10148_units / hint`
- **Item:** `question / Id10148_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the fever last less than 1 week (interviewer to enter 6 days); less than two weeks (interviewer to enter 13 days); or more than 2 weeks( interviewer to enter 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਬੁਖ਼ਾਰ 1 ਹਫ਼ਤੇ ਤੋਂ ਘੱਟ ਰਿਹਾ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 6 ਦਿਨ ਦਰਜ ਕਰੇ); ਦੋ ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 13 ਦਿਨ ਦਰਜ ਕਰੇ); ਜਾਂ 2 ਹਫ਼ਤਿਆਂ ਤੋਂ ਵੱਧ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 15 ਦਿਨ ਦਰਜ ਕਰੇ)? ਸਿਰਫ਼ 1 ਇਕਾਈ ਦਰਜ ਕਰੋ: 0-30 ਦਿਨ ਜਾਂ 1-60 ਮਹੀਨੇ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ; 1 ਹਫ਼ਤਾ = 7 ਦਿਨ।`
- **Blind Back-Translation (Before):** `If the respondent is unable to answer, ask: Did the fever last less than 1 week (interviewer should enter 6 days); less than two weeks (interviewer should enter 13 days); or more than 2 weeks (interviewer should enter 15 days)? Enter only 1 unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਬੁਖ਼ਾਰ 1 ਹਫ਼ਤੇ ਤੋਂ ਘੱਟ ਰਿਹਾ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 6 ਦਿਨ ਦਰਜ ਕਰੇ); ਦੋ ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 13 ਦਿਨ ਦਰਜ ਕਰੇ); ਜਾਂ ਘੱਟੋ-ਘੱਟ 2 ਹਫ਼ਤੇ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 15 ਦਿਨ ਦਰਜ ਕਰੇ)? ਸਿਰਫ਼ 1 ਇਕਾਈ ਦਰਜ ਕਰੋ: 0-30 ਦਿਨ ਜਾਂ 1-60 ਮਹੀਨੇ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ; 1 ਹਫ਼ਤਾ = 7 ਦਿਨ।`
- **Verified Back-Translation (After):** `If the respondent is unable to answer, ask: did the fever last less than 1 week (interviewer enter 6 days); less than two weeks (interviewer enter 13 days); or at least 2 weeks (interviewer enter 15 days)? Enter only 1 unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'ਦੋ ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ'` (<2 weeks) vs `'2 ਹਫ਼ਤਿਆਂ ਤੋਂ ਵੱਧ'` (>2 weeks), leaving exact 2 weeks orphaned; align upper branch to `'ਘੱਟੋ-ਘੱਟ 2 ਹਫ਼ਤੇ'` (>=2 weeks). (BT note: Note '2 ਹਫ਼ਤਿਆਂ ਤੋਂ ਵੱਧ' ('more than 2 weeks').)

### M185. `question / Id10167_units / hint`
- **Item:** `question / Id10167_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the difficulty breathing last for less than 2 weeks (interviewer to enter 13 days), or for at least 2 weeks (interviewer to enter 15 days)?`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ 2 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਰਹੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 13 ਦਿਨ ਦਰਜ ਕਰੇ), ਜਾਂ ਘੱਟੋ-ਘੱਟ 2 ਹਫ਼ਤੇ ਰਹੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 15 ਦਿਨ ਦਰਜ ਕਰੇ)?`
- **Blind Back-Translation (Before):** `If the respondent is unable to answer, ask: Did difficulty breathing last less than 2 weeks (interviewer should enter 13 days), or at least 2 weeks (interviewer should enter 15 days)?`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਤੇਜ਼ ਸਾਹ ਚੱਲਣਾ 2 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਰਿਹਾ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 13 ਦਿਨ ਦਰਜ ਕਰੇ), ਜਾਂ ਘੱਟੋ-ਘੱਟ 2 ਹਫ਼ਤੇ ਰਿਹਾ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 15 ਦਿਨ ਦਰਜ ਕਰੇ)?`
- **Verified Back-Translation (After):** `If the respondent is unable to answer, ask: did the fast breathing last less than 2 weeks (interviewer enter 13 days), or last at least 2 weeks (interviewer enter 15 days)?`
- **Clinical / Verbal Autopsy Rationale:** Wrong clinical symptom in fallback prompt (copied EN error): prompts `'ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼'` ('difficulty breathing') instead of fast breathing (`'ਤੇਜ਼ ਸਾਹ ਚੱਲਣਾ'`). (BT note: DEFECT: Target says 'ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼' ('difficulty breathing') instead of 'ਤੇਜ਼ ਸਾਹ ਚੱਲਣਾ' ('fast breathing', which is the question in CTX Id10167_units)!) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M186. `question / Id10176 / hint`
- **Item:** `question / Id10176 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `If the respondent is unable to answer, prompt: Did s(h)e have chest paint for less than 3 days before death (interviewer to enter 2 days), or for at least more than 3 days before death (interviewer to enter 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਉਹਨਾਂ ਨੂੰ ਮੌਤ ਤੋਂ 3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਸਮਾਂ ਪਹਿਲਾਂ ਛਾਤੀ ਵਿੱਚ ਦਰਦ ਹੋਇਆ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ), ਜਾਂ ਮੌਤ ਤੋਂ ਘੱਟੋ-ਘੱਟ 3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮਾਂ ਪਹਿਲਾਂ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ)? 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ; 1 ਹਫ਼ਤਾ = 7 ਦਿਨ। ਪਤਾ ਨਹੀਂ ਲਈ "99" ਦਰਜ ਕਰੋ। ਇਨਕਾਰ ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `If the respondent is unable to answer, ask: Did they have chest pain less than 3 days before death (interviewer should enter 2 days), or at least more than 3 days before death (interviewer should enter 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. Enter "99" for don't know. Enter "88" for refused.`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਉਹਨਾਂ ਨੂੰ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ 3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਛਾਤੀ ਵਿੱਚ ਦਰਦ ਰਿਹਾ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ), ਜਾਂ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ ਲਈ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ)? 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ; 1 ਹਫ਼ਤਾ = 7 ਦਿਨ। "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `If the respondent is unable to answer, ask: Did they have chest pain for less than 3 days before death (interviewer should record 2 days), or for at least 3 days before death (interviewer should record 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. Enter "99" for "Do not know". Enter "88" for "Refused to answer".`
- **Clinical / Verbal Autopsy Rationale:** Conflated comparator `'ਘੱਟੋ-ਘੱਟ 3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ'` ('at least more than 3 days') leaving exact 3 days ambiguous/excluded; use `'ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ ਪਹਿਲਾਂ'` (>=3 days).; Round 2: align duration phrasing 'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ 3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ'. (BT note: Conflated comparator 'ਘੱਟੋ-ਘੱਟ 3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮਾਂ ਪਹਿਲਾਂ' ('at least more than 3 days before').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M187. `question / Id10190_units / hint`
- **Item:** `question / Id10190_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did s(h)e vomit for less than 3 days (interviewer to enter 2 days), or for more than 3 days (interviewer to enter 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਉਹਨਾਂ ਨੂੰ 3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਉਲਟੀ ਆਈ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ), ਜਾਂ 3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ)? ਸਿਰਫ਼ 1 ਇਕਾਈ ਦਰਜ ਕਰੋ: 0-30 ਦਿਨ ਜਾਂ 1-60 ਮਹੀਨੇ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ; 1 ਹਫ਼ਤਾ = 7 ਦਿਨ।`
- **Blind Back-Translation (Before):** `If the respondent is unable to answer, ask: Did they vomit for less than 3 days (interviewer should enter 2 days), or for more than 3 days (interviewer should enter 4 days)? Enter only 1 unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਉਹਨਾਂ ਨੂੰ 3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਉਲਟੀ ਆਈ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ), ਜਾਂ ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ ਦੇ ਸਮੇਂ ਲਈ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ)? ਸਿਰਫ਼ 1 ਇਕਾਈ ਦਰਜ ਕਰੋ: 0-30 ਦਿਨ ਜਾਂ 1-60 ਮਹੀਨੇ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ; 1 ਹਫ਼ਤਾ = 7 ਦਿਨ।`
- **Verified Back-Translation (After):** `If the respondent is unable to answer, ask: did they have vomiting for less than 3 days (interviewer enter 2 days), or for a period of at least 3 days (interviewer enter 4 days)? Enter only 1 unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ'` (<3 days) vs `'3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ'` (>3 days), leaving exact 3 days orphaned; align upper branch to `'ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ'` (>=3 days). (BT note: Comparator '3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ' ('for more than 3 days').)

### M188. `question / Id10192 / hint`
- **Item:** `question / Id10192 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `In some instances, there could be minor bleeding into the stomach that accumulates over some time before triggering vomiting. In these cases, the content of the vomit does not appear as bright red - as the blood gets mixed with other stomach contents, it changes colour to a blackish, semisolid substance - that may look like coffee grounds.`
- **Previous Text:** `ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਉਲਟੀ ਆਉਣ ਤੋਂ ਪਹਿਲਾਂ ਕੁਝ ਸਮੇਂ ਦੌਰਾਨ ਪੇਟ ਵਿੱਚ ਥੋੜ੍ਹਾ-ਥੋੜ੍ਹਾ ਖ਼ੂਨ ਵਗਣਾ ਹੋ ਸਕਦਾ ਹੈ ਜੋ ਇਕੱਠਾ ਹੋ ਜਾਂਦਾ ਹੈ। ਅਜਿਹੇ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਉਲਟੀ ਦਾ ਮਵਾਦ ਚਮਕਦਾਰ ਲਾਲ ਨਹੀਂ ਦਿਖਾਈ ਦਿੰਦਾ - ਕਿਉਂਕਿ ਖ਼ੂਨ ਪੇਟ ਦੇ ਹੋਰ ਮਵਾਦ ਨਾਲ ਮਿਲ ਜਾਂਦਾ ਹੈ, ਇਸਦਾ ਰੰਗ ਬਦਲ ਕੇ ਕਾਲੇ ਰੰਗ ਦੇ, ਅੱਧ-ਠੋਸ ਪਦਾਰਥ ਵਰਗਾ ਹੋ ਜਾਂਦਾ ਹੈ - ਜੋ ਕੌਫ਼ੀ ਦੇ ਪਾਊਡਰ (ਦਾਣਿਆਂ) ਵਰਗਾ ਲੱਗ ਸਕਦਾ ਹੈ।`
- **Blind Back-Translation (Before):** `In some cases, over some time before vomiting occurs, there may be slight bleeding into the stomach that accumulates. In such cases, the contents (ਮਵਾਦ) of the vomit do not appear bright red - because the blood mixes with other stomach contents (ਮਵਾਦ), its color changes to become like a black-colored, semi-solid substance - which may look like coffee powder (grounds).`
- **Corrected Text:** `ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਉਲਟੀ ਆਉਣ ਤੋਂ ਪਹਿਲਾਂ ਕੁਝ ਸਮੇਂ ਦੌਰਾਨ ਪੇਟ ਵਿੱਚ ਥੋੜ੍ਹਾ-ਥੋੜ੍ਹਾ ਖ਼ੂਨ ਵਗਣਾ ਹੋ ਸਕਦਾ ਹੈ ਜੋ ਇਕੱਠਾ ਹੋ ਜਾਂਦਾ ਹੈ। ਅਜਿਹੇ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਉਲਟੀ ਵਿਚਲਾ ਪਦਾਰਥ ਚਮਕਦਾਰ ਲਾਲ ਨਹੀਂ ਦਿਖਾਈ ਦਿੰਦਾ - ਕਿਉਂਕਿ ਖ਼ੂਨ ਪੇਟ ਦੇ ਹੋਰ ਪਦਾਰਥਾਂ ਨਾਲ ਮਿਲ ਜਾਂਦਾ ਹੈ, ਇਸਦਾ ਰੰਗ ਬਦਲ ਕੇ ਕਾਲੇ ਰੰਗ ਦੇ, ਅੱਧ-ਠੋਸ ਪਦਾਰਥ ਵਰਗਾ ਹੋ ਜਾਂਦਾ ਹੈ - ਜੋ ਕੌਫ਼ੀ ਦੇ ਪਾਊਡਰ (ਦਾਣਿਆਂ) ਵਰਗਾ ਲੱਗ ਸਕਦਾ ਹੈ।`
- **Verified Back-Translation (After):** `In some cases, slow bleeding may occur in the stomach over some time before vomiting and accumulate. In such cases, the material in the vomit does not appear bright red - because the blood mixes with other stomach contents, its color changes to look like a black-colored, semi-solid substance - which may look like coffee powder (grounds/granules).`
- **Clinical / Verbal Autopsy Rationale:** Lexical homonym hazard: uses `'ਉਲਟੀ ਦਾ ਮਵਾਦ'` / `'ਪੇਟ ਦੇ ਹੋਰ ਮਵਾਦ'` ('pus' homonym in Punjabi) for `'contents of vomit / stomach contents'`; use `'ਉਲਟੀ ਵਿਚਲਾ ਪਦਾਰਥ'` / `'ਪੇਟ ਦੇ ਹੋਰ ਪਦਾਰਥ'`. (BT note: Note lexical hazard: 'ਮਵਾਦ' in everyday Punjabi means 'pus' (from Arabic mawadd = matter/pus), so 'ਉਲਟੀ ਦਾ ਮਵਾਦ' / 'ਪੇਟ ਦੇ ਹੋਰ ਮਵਾਦ' sounds like 'pus of the vomit / other pus of the stomach' instead of 'stomach contents'!) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M189. `question / Id10220 / hint`
- **Item:** `question / Id10220 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Convulsions are rapid twitching or jerking movements of the whole body (i.e. both arms and both legs), which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements.`
- **Previous Text:** `ਦੌਰੇ (ਫਿੱਟਸ) ਪੂਰੇ ਸਰੀਰ (ਯਾਨੀ ਦੋਵੇਂ ਬਾਹਾਂ ਅਤੇ ਦੋਵੇਂ ਲੱਤਾਂ) ਵਿੱਚ ਤੇਜ਼ੀ ਨਾਲ ਫੜਕਣ ਜਾਂ ਝਟਕੇ ਲੱਗਣ ਦੀਆਂ ਹਰਕਤਾਂ ਹੁੰਦੀਆਂ ਹਨ, ਜੋ ਅਕਸਰ ਬੇਹੋਸ਼ੀ ਨਾਲ ਸ਼ਾਂਤ ਹੁੰਦੀਆਂ ਹਨ। ਦੌਰਿਆਂ ਲਈ ਆਮ ਸ਼ਬਦ ਫਿੱਟਸ ਹੈ, ਅਤੇ ਅਜਿਹੀਆਂ ਹਰਕਤਾਂ ਲਈ ਅਕਸਰ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਵੀ ਹੁੰਦਾ ਹੈ।`
- **Blind Back-Translation (Before):** `Convulsions (fits) are movements of rapid twitching or jerking throughout the entire body (i.e. both arms and both legs), which often subside/calm down with unconsciousness. The common word for convulsions is fits (ਫਿੱਟਸ), and there is often a local word for such movements as well.`
- **Corrected Text:** `ਦੌਰੇ (ਫਿੱਟਸ) ਪੂਰੇ ਸਰੀਰ (ਯਾਨੀ ਦੋਵੇਂ ਬਾਹਾਂ ਅਤੇ ਦੋਵੇਂ ਲੱਤਾਂ) ਵਿੱਚ ਤੇਜ਼ੀ ਨਾਲ ਫੜਕਣ ਜਾਂ ਝਟਕੇ ਲੱਗਣ ਦੀਆਂ ਹਰਕਤਾਂ ਹੁੰਦੀਆਂ ਹਨ, ਜੋ ਅਕਸਰ ਵਿਅਕਤੀ ਦੇ ਬੇਹੋਸ਼ ਹੋਣ 'ਤੇ ਰੁਕ ਜਾਂਦੀਆਂ ਹਨ। ਦੌਰਿਆਂ ਲਈ ਆਮ ਸ਼ਬਦ ਫਿੱਟਸ ਹੈ, ਅਤੇ ਅਜਿਹੀਆਂ ਹਰਕਤਾਂ ਲਈ ਅਕਸਰ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਵੀ ਹੁੰਦਾ ਹੈ।`
- **Verified Back-Translation (After):** `Seizures (fits) are rapid twitching or jerking movements in the whole body (i.e., both arms and both legs), which often stop when the person becomes unconscious. The common word for seizures is fits, and there is often a local term for such movements as well.`
- **Clinical / Verbal Autopsy Rationale:** Clinically ambiguous seizure progression (literal `'subside with'`): `'ਜੋ ਅਕਸਰ ਬੇਹੋਸ਼ੀ ਨਾਲ ਸ਼ਾਂਤ ਹੁੰਦੀਆਂ ਹਨ'` sounds like unconsciousness calms/cures seizures rather than seizures stopping as the person falls unconscious (`'ਜੋ ਅਕਸਰ ਵਿਅਕਤੀ ਦੇ ਬੇਹੋਸ਼ ਹੋਣ \'ਤੇ ਰੁਕ ਜਾਂਦੀਆਂ ਹਨ'`, compare `Id10399|guidance_hint`). (BT note: Note 'ਜੋ ਅਕਸਰ ਬੇਹੋਸ਼ੀ ਨਾਲ ਸ਼ਾਂਤ ਹੁੰਦੀਆਂ ਹਨ' literally says 'which often calm down / subside with unconsciousness' (likely mistranslating 'often accompanied by loss of consciousness'!).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M190. `question / Id10234 / hint`
- **Item:** `question / Id10234 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the skin rash last for less than 1 week (interviewer to enter 6 days), or for at least 1 week (interviewer to enter 8 days)? . Less than 1 day or 24 hours = 0 days; 1 week=7 days; 1 month=30 days. Enter "99" for "don't know." Enter "88" for "refuse."`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਚਮੜੀ ਦੇ ਦਾਣੇ (ਧੱਫੜ) 1 ਹਫ਼ਤੇ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਰਹੇ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 6 ਦਿਨ ਦਰਜ ਕਰੇ), ਜਾਂ ਘੱਟੋ-ਘੱਟ 1 ਹਫ਼ਤੇ ਲਈ ਰਹੇ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 8 ਦਿਨ ਦਰਜ ਕਰੇ)?। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ; 1 ਹਫ਼ਤਾ = 7 ਦਿਨ; 1 ਮਹੀਨਾ = 30 ਦਿਨ। "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਇਨਕਾਰ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `If the respondent is unable to answer, ask: Did the skin rash last for less than 1 week (interviewer should enter 6 days), or last for at least 1 week (interviewer should enter 8 days)?. Less than 1 day or 24 hours = 0 days; 1 week = 7 days; 1 month = 30 days. Enter "99" for "Don't know". Enter "88" for "Refused".`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਚਮੜੀ ਦੇ ਦਾਣੇ (ਧੱਫੜ) 1 ਹਫ਼ਤੇ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਰਹੇ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 6 ਦਿਨ ਦਰਜ ਕਰੇ), ਜਾਂ ਘੱਟੋ-ਘੱਟ 1 ਹਫ਼ਤੇ ਲਈ ਰਹੇ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 8 ਦਿਨ ਦਰਜ ਕਰੇ)? 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ; 1 ਹਫ਼ਤਾ = 7 ਦਿਨ; 1 ਮਹੀਨਾ = 30 ਦਿਨ। "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `If the respondent is unable to answer, ask: did the skin spots (rash) last for less than 1 week (interviewer enter 6 days), or last for at least 1 week (interviewer enter 8 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days; 1 month = 30 days. For "Don't know", enter "99". For "Refused to answer", enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: quotes non-canonical `'Refused'` string instead of exact `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. Double terminal punctuation `'?।'` after question mark. (BT note: Double punctuation '?।')

### M191. `question / Id10250_units / hint`
- **Item:** `question / Id10250_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the swelling last for less than 3 days (interviewer to enter 2 days), or for more than 3 days (interviewer to enter 4 days)?  Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਸੋਜ 3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਰਹੀ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ), ਜਾਂ 3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ)? ਸਿਰਫ਼ 1 ਇਕਾਈ ਦਰਜ ਕਰੋ: 0-30 ਦਿਨ ਜਾਂ 1-60 ਮਹੀਨੇ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ; 1 ਹਫ਼ਤਾ = 7 ਦਿਨ।`
- **Blind Back-Translation (Before):** `If the respondent is unable to answer, ask: Did the swelling last for less than 3 days (interviewer should enter 2 days), or for more than 3 days (interviewer should enter 4 days)? Enter only 1 unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਸੋਜ 3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਰਹੀ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ), ਜਾਂ ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ ਦੇ ਸਮੇਂ ਲਈ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ)? ਸਿਰਫ਼ 1 ਇਕਾਈ ਦਰਜ ਕਰੋ: 0-30 ਦਿਨ ਜਾਂ 1-60 ਮਹੀਨੇ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ; 1 ਹਫ਼ਤਾ = 7 ਦਿਨ।`
- **Verified Back-Translation (After):** `If the respondent is unable to answer, ask: did the swelling last for less than 3 days (interviewer enter 2 days), or for a period of at least 3 days (interviewer enter 4 days)? Enter only 1 unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ'` (<3 days) vs `'3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ'` (>3 days), leaving exact 3 days orphaned; align upper branch to `'ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ'` (>=3 days). (BT note: Comparator '3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ' ('for more than 3 days').)

### M192. `question / Id10268 / hint`
- **Item:** `question / Id10268 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Long term deficiency of the blood results in a pale, whitish appearance of the lips, tongue, and eye sac. Sometime it is referred to as thinning or lack of blood, or pallor.`
- **Previous Text:** `ਲੰਬੇ ਸਮੇਂ ਤੋਂ ਖ਼ੂਨ ਦੀ ਕਮੀ ਹੋਣ ਨਾਲ ਬੁੱਲ੍ਹ, ਜੀਭ ਅਤੇ ਅੱਖਾਂ ਦਾ ਅੰਦਰਲਾ ਹਿੱਸਾ ਪੀਲਾ ਜਾਂ ਚਿੱਟਾ ਦਿਖਾਈ ਦੇਣ ਲੱਗਦਾ ਹੈ। ਕਈ ਵਾਰ ਇਸ ਨੂੰ ਖ਼ੂਨ ਦਾ ਪਤਲਾ ਹੋਣਾ, ਖ਼ੂਨ ਦੀ ਕਮੀ ਜਾਂ ਪੀਲਾਪਨ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।`
- **Blind Back-Translation (Before):** `Due to prolonged lack of blood, the lips, tongue, and inside of the eyes begin to appear yellow/pale (ਪੀਲਾ) or white. Sometimes this is called thinning of blood, lack of blood (anemia), or paleness/yellowness (ਪੀਲਾਪਨ).`
- **Corrected Text:** `ਲੰਬੇ ਸਮੇਂ ਤੋਂ ਖ਼ੂਨ ਦੀ ਕਮੀ ਹੋਣ ਨਾਲ ਬੁੱਲ੍ਹ, ਜੀਭ ਅਤੇ ਅੱਖਾਂ ਦੇ ਹੇਠਲੇ ਛੱਪਰ ਦਾ ਅੰਦਰਲਾ ਹਿੱਸਾ ਫਿੱਕਾ ਜਾਂ ਚਿੱਟਾ ਦਿਖਾਈ ਦੇਣ ਲੱਗਦਾ ਹੈ। ਕਈ ਵਾਰ ਇਸ ਨੂੰ ਖ਼ੂਨ ਦਾ ਪਤਲਾ ਹੋਣਾ, ਖ਼ੂਨ ਦੀ ਕਮੀ ਜਾਂ ਫਿੱਕਾਪਣ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।`
- **Verified Back-Translation (After):** `Due to a long-standing lack of blood (anaemia), the lips, tongue, and the inner side of the lower eyelid begin to appear pale or white. Sometimes this is called thinning of the blood, lack of blood, or paleness.`
- **Clinical / Verbal Autopsy Rationale:** Jaundice-vs-pallor overlap + anatomy precision: uses `'ਪੀਲਾ'` / `'ਪੀਲਾਪਨ'` (colliding with jaundice `'ਪੀਲਾਪਣ'`) instead of `'ਫਿੱਕਾ'` / `'ਫਿੱਕਾਪਣ'` and `'ਅੱਖਾਂ ਦਾ ਅੰਦਰਲਾ ਹਿੱਸਾ'` instead of inner lower eyelid (`'ਅੱਖਾਂ ਦੇ ਹੇਠਲੇ ਛੱਪਰ ਦਾ ਅੰਦਰਲਾ ਹਿੱਸਾ'`). (BT note: Note Punjabi 'ਪੀਲਾ'/'ਪੀਲਾਪਨ' means both 'yellow' and 'pale/sallow', overlapping with jaundice ('ਪੀਲਾਪਣ' in Id10266).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M193. `question / Id10303 / hint`
- **Item:** `question / Id10303 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was the period overdue for less than 4 weeks (interviewer to enter 3 weeks) or for at least 4 weeks (interviewer to enter 5 weeks)?. Less than 1 week=0. 7 days=1 week. Enter "99" for "don't know." Enter "88" for "refuse."`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਮਾਹਵਾਰੀ (ਪੀਰੀਅਡ) 4 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਚੜ੍ਹੀ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 3 ਹਫ਼ਤੇ ਦਰਜ ਕਰੇ) ਜਾਂ ਘੱਟੋ-ਘੱਟ 4 ਹਫ਼ਤਿਆਂ ਲਈ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 5 ਹਫ਼ਤੇ ਦਰਜ ਕਰੇ)?। 1 ਹਫ਼ਤੇ ਤੋਂ ਘੱਟ=0। 7 ਦਿਨ=1 ਹਫ਼ਤਾ। "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `If the respondent is unable to answer, ask: Was her menstrual period (ਪੀਰੀਅਡ) overdue by less than 4 weeks (interviewer should enter 3 weeks) or for at least 4 weeks (interviewer should enter 5 weeks)?. Less than 1 week=0. 7 days=1 week. Enter "99" for "Don't know". Enter "88" for "Refused" ("ਇਨਕਾਰ ਕੀਤਾ").`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਮਾਹਵਾਰੀ (ਪੀਰੀਅਡ) 4 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਚੜ੍ਹੀ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 3 ਹਫ਼ਤੇ ਦਰਜ ਕਰੇ) ਜਾਂ ਘੱਟੋ-ਘੱਟ 4 ਹਫ਼ਤਿਆਂ ਲਈ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 5 ਹਫ਼ਤੇ ਦਰਜ ਕਰੇ)? 1 ਹਫ਼ਤੇ ਤੋਂ ਘੱਟ=0। 7 ਦਿਨ=1 ਹਫ਼ਤਾ। "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `If the respondent is unable to answer, ask: Was menstruation (period) overdue/missed for less than 4 weeks (the interviewer should record 3 weeks) or for at least 4 weeks (the interviewer should record 5 weeks)? Less than 1 week=0. 7 days=1 week. For "Don't know" record "99". For "Refused to answer" record "88".`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: quotes non-canonical `'Refused'` string instead of exact `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. Double terminal punctuation `'?।'` after question mark. (BT note: Double punctuation '?।'.)

### M194. `question / Id10309 / hint`
- **Item:** `question / Id10309 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was she pregnant for less than 6 months (interviewer to enter 5 months) or for more than 6 months (interviewer to enter 7 months)?.  For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਉਹ 6 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਗਰਭਵਤੀ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 5 ਮਹੀਨੇ ਦਰਜ ਕਰੇ) ਜਾਂ 6 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 7 ਮਹੀਨੇ ਦਰਜ ਕਰੇ)?। ਜੇਕਰ ਪਤਾ ਨਹੀਂ ਹੈ, ਤਾਂ "99" ਦਰਜ ਕਰੋ। ਜੇਕਰ ਇਨਕਾਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਤਾਂ "88" ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `If the respondent is unable to answer, ask: Was she pregnant for less than 6 months (interviewer should enter 5 months) or for more than 6 months (interviewer should enter 7 months)?. If unknown, enter "99". If refused, enter "88".`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਉਹ 6 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਗਰਭਵਤੀ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 5 ਮਹੀਨੇ ਦਰਜ ਕਰੇ) ਜਾਂ ਘੱਟੋ-ਘੱਟ 6 ਮਹੀਨੇ ਦੇ ਸਮੇਂ ਲਈ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 7 ਮਹੀਨੇ ਦਰਜ ਕਰੇ)? "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `If the respondent is unable to answer, ask: Was she pregnant for less than 6 months (the interviewer should record 5 months) or for at least 6 months (the interviewer should record 7 months)? For "Don't know" record "99". For "Refused to answer" record "88".`
- **Clinical / Verbal Autopsy Rationale:** Pregnancy duration boundary gap: contrasts `'6 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ'` (<6 months) vs `'6 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ'` (>6 months), leaving exact 6 months orphaned; align upper branch to `'ਘੱਟੋ-ਘੱਟ 6 ਮਹੀਨੇ'` (>=6 months). Double terminal punctuation `'?।'` after question mark. (BT note: Comparator '6 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ' ('for more than 6 months'); double punctuation '?।'.)

### M195. `question / Id10328 / hint`
- **Item:** `question / Id10328 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Here the excessive quantity of blood DURING birth is what we ask for.`
- **Previous Text:** `ਇੱਥੇ ਜਨਮ ਦੇ ਦੌਰਾਨ ਬਹੁਤ ਜ਼ਿਆਦਾ ਮਾਤਰਾ ਵਿੱਚ ਖ਼ੂਨ ਬਾਰੇ ਪੁੱਛਿਆ ਗਿਆ ਹੈ।`
- **Blind Back-Translation (Before):** `Here excessive amount of blood during birth is asked about.`
- **Corrected Text:** `ਇੱਥੇ ਅਸੀਂ ਜਨਮ ਦੇ ਦੌਰਾਨ ਬਹੁਤ ਜ਼ਿਆਦਾ ਮਾਤਰਾ ਵਿੱਚ ਖ਼ੂਨ ਵਗਣ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।`
- **Verified Back-Translation (After):** `Here we are asking about bleeding in an excessive amount during birth.`
- **Clinical / Verbal Autopsy Rationale:** Register drift vs sibling `Id10329_a|hint`: uses passive `'ਪੁੱਛਿਆ ਗਿਆ ਹੈ'` instead of active `'ਅਸੀਂ ... ਪੁੱਛ ਰਹੇ ਹਾਂ'`. (BT note: Passive construction ('ਪੁੱਛਿਆ ਗਿਆ ਹੈ') vs active 'ਅਸੀਂ ... ਪੁੱਛ ਰਹੇ ਹਾਂ' in Id10329_a/b.)

### M196. `question / Id10332 / hint`
- **Item:** `question / Id10332 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was she in labour for less than 24 hours (interviewer to enter 23 hours), or for more than 24 hours (interviewer to enter 25 hours). Less than 60 minutes = 0 hours. 1 day=24 hours. Enter "99" for "don't know." Enter "88" for "refuse."`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਉਨ੍ਹਾਂ ਨੂੰ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਲੱਗੀਆਂ ਸਨ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 23 ਘੰਟੇ ਦਰਜ ਕਰੇ), ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 25 ਘੰਟੇ ਦਰਜ ਕਰੇ)। 60 ਮਿੰਟਾਂ ਤੋਂ ਘੱਟ = 0 ਘੰਟੇ। 1 ਦਿਨ=24 ਘੰਟੇ। "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਇਨਕਾਰ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `If the respondent is unable to answer, ask: Did they have labor pains for less than 24 hours (interviewer should enter 23 hours), or for more than 24 hours (interviewer should enter 25 hours). Less than 60 minutes = 0 hours. 1 day=24 hours. Enter "99" for "Don't know". Enter "88" for "Refused" ("ਇਨਕਾਰ").`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਉਨ੍ਹਾਂ ਨੂੰ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਲੱਗੀਆਂ ਸਨ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 23 ਘੰਟੇ ਦਰਜ ਕਰੇ), ਜਾਂ ਘੱਟੋ-ਘੱਟ 24 ਘੰਟੇ ਦੇ ਸਮੇਂ ਲਈ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 25 ਘੰਟੇ ਦਰਜ ਕਰੇ)? 60 ਮਿੰਟਾਂ ਤੋਂ ਘੱਟ = 0 ਘੰਟੇ। 1 ਦਿਨ=24 ਘੰਟੇ। "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `If the respondent is unable to answer, ask: Did she have labor pains for less than 24 hours (the interviewer should record 23 hours), or for at least 24 hours (the interviewer should record 25 hours)? Less than 60 minutes = 0 hours. 1 day=24 hours. For "Don't know" record "99". For "Refused to answer" record "88".`
- **Clinical / Verbal Autopsy Rationale:** Labour duration boundary gap: contrasts `'24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ'` (<24h) vs `'24 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ'` (>24h), leaving exact 24 hours orphaned; align upper branch to `'ਘੱਟੋ-ਘੱਟ 24 ਘੰਟੇ'` (>=24h). Option-quote / skip-clause mismatch: quotes non-canonical `'Refused'` string instead of exact `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M197. `question / Id10340 / hint`
- **Item:** `question / Id10340 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Question is relevant for cases of obstructured labour and ruptured uterus.`
- **Previous Text:** `ਇਹ ਸਵਾਲ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਵਿੱਚ ਰੁਕਾਵਟ (obstructed labour) ਅਤੇ ਬੱਚੇਦਾਨੀ ਫਟਣ ਦੇ ਮਾਮਲਿਆਂ ਲਈ ਢੁਕਵਾਂ ਹੈ।`
- **Blind Back-Translation (Before):** `This question is relevant for cases of obstructed labor (obstructed labour) and ruptured uterus.`
- **Corrected Text:** `ਇਹ ਸਵਾਲ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਵਿੱਚ ਰੁਕਾਵਟ ਅਤੇ ਬੱਚੇਦਾਨੀ ਫਟਣ ਦੇ ਮਾਮਲਿਆਂ ਲਈ ਢੁਕਵਾਂ ਹੈ।`
- **Verified Back-Translation (After):** `This question is relevant for cases of obstruction in labor pains [obstructed labor] and uterine rupture.`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `obstructed, labour` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Retains Latin parenthetical '(obstructed labour)'!)

### M198. `question / Id10351 / hint`
- **Item:** `question / Id10351 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Maximum number of days for neonates is 27 days. The answer could be given in another unit, but for data entry use days. Less than 24 hours=0 days; 1 week=7 days. Enter "99" for "don't know." Enter "88" for "refuse."`
- **Previous Text:** `ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ ਦਿਨਾਂ ਦੀ ਵੱਧ ਤੋਂ ਵੱਧ ਗਿਣਤੀ 27 ਦਿਨ ਹੈ। ਜਵਾਬ ਕਿਸੇ ਹੋਰ ਇਕਾਈ ਵਿੱਚ ਦਿੱਤਾ ਜਾ ਸਕਦਾ ਹੈ, ਪਰ ਡਾਟਾ ਦਰਜ ਕਰਨ ਲਈ ਦਿਨਾਂ ਦੀ ਵਰਤੋਂ ਕਰੋ। 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ; 1 ਹਫ਼ਤਾ = 7 ਦਿਨ। "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਇਨਕਾਰ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `The maximum number of days for newborn babies is 27 days. The answer may be given in another unit, but use days for entering data. Less than 24 hours = 0 days; 1 week = 7 days. Enter "99" for "Don't know". Enter "88" for "Refused".`
- **Corrected Text:** `ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ ਦਿਨਾਂ ਦੀ ਵੱਧ ਤੋਂ ਵੱਧ ਗਿਣਤੀ 27 ਦਿਨ ਹੈ। ਜਵਾਬ ਕਿਸੇ ਹੋਰ ਇਕਾਈ ਵਿੱਚ ਦਿੱਤਾ ਜਾ ਸਕਦਾ ਹੈ, ਪਰ ਡਾਟਾ ਦਰਜ ਕਰਨ ਲਈ ਦਿਨਾਂ ਦੀ ਵਰਤੋਂ ਕਰੋ। 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ; 1 ਹਫ਼ਤਾ = 7 ਦਿਨ। "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `The maximum number of days for newborns is 27 days. The answer may be given in another unit, but use days for entering data. Less than 24 hours = 0 days; 1 week = 7 days. For "Don't know" record "99". For "Refused to answer" record "88".`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: quotes non-canonical `'Refused'` string instead of exact `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M199. `question / Id10382 / hint`
- **Item:** `question / Id10382 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the labour last for less than 24 hours (interviewer to enter 23 hours), or for more than 24 hours (interviewer to enter 25 hours)? If less than one hour enter 0. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮਾਂ ਰਹੀਆਂ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 23 ਘੰਟੇ ਦਰਜ ਕਰੇ), ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ ਸਮਾਂ ਰਹੀਆਂ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 25 ਘੰਟੇ ਦਰਜ ਕਰੇ)? ਜੇਕਰ ਇੱਕ ਘੰਟੇ ਤੋਂ ਘੱਟ ਸਮਾਂ ਲੱਗਿਆ ਹੋਵੇ ਤਾਂ 0 ਦਰਜ ਕਰੋ। ਪਤਾ ਨਾ ਹੋਣ 'ਤੇ, "99" ਦਰਜ ਕਰੋ। ਇਨਕਾਰ ਕਰਨ 'ਤੇ, "88" ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `If the respondent is unable to answer, ask: Did labor pains last less than 24 hours (interviewer should enter 23 hours), or last more than 24 hours (interviewer should enter 25 hours)? If it took less than one hour, enter 0. If unknown, enter "99". Upon refusing, enter "88".`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮਾਂ ਰਹੀਆਂ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 23 ਘੰਟੇ ਦਰਜ ਕਰੇ), ਜਾਂ ਘੱਟੋ-ਘੱਟ 24 ਘੰਟੇ ਸਮਾਂ ਰਹੀਆਂ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 25 ਘੰਟੇ ਦਰਜ ਕਰੇ)? ਜੇਕਰ ਇੱਕ ਘੰਟੇ ਤੋਂ ਘੱਟ ਸਮਾਂ ਲੱਗਿਆ ਹੋਵੇ ਤਾਂ 0 ਦਰਜ ਕਰੋ। "ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `If the respondent is unable to answer, ask: Did the labor pains last less than 24 hours (the interviewer should record 23 hours), or last at least 24 hours (the interviewer should record 25 hours)? If it took less than one hour, record 0. For "Don't know" record "99". For "Refused to answer" record "88".`
- **Clinical / Verbal Autopsy Rationale:** Labour duration boundary gap: contrasts `'24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ'` (<24h) vs `'24 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ'` (>24h), leaving exact 24 hours orphaned; align upper branch to `'ਘੱਟੋ-ਘੱਟ 24 ਘੰਟੇ'` (>=24h).

### M200. `question / Id10413_a / hint`
- **Item:** `question / Id10413_a / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `[ If deceased smoked for less than 1 month, enter 1 month as duration for the VA interview. ]`
- **Previous Text:** `[ ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੇ 1 ਮਹੀਨੇ ਤੋਂ ਘੱਟ ਸਮਾਂ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ, ਤਾਂ VA ਇੰਟਰਵਿਊ ਲਈ ਸਮੇਂ ਵਜੋਂ 1 ਮਹੀਨਾ ਦਰਜ ਕਰੋ। ]`
- **Blind Back-Translation (Before):** `[ If the deceased person smoked tobacco for less than 1 month, enter 1 month as the duration for the VA interview. ]`
- **Corrected Text:** `[ ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੇ 1 ਮਹੀਨੇ ਤੋਂ ਘੱਟ ਸਮਾਂ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ, ਤਾਂ ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਇੰਟਰਵਿਊ ਲਈ ਸਮੇਂ ਵਜੋਂ 1 ਮਹੀਨਾ ਦਰਜ ਕਰੋ। ]`
- **Verified Back-Translation (After):** `[ If the deceased person smoked tobacco for less than 1 month, record 1 month as the duration for the Verbal Autopsy (V.A.) interview. ]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Retains Latin abbreviation 'VA'.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M201. `question / Id10462 / hint`
- **Item:** `question / Id10462 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The following information serves only to complete cause of death information in some environments. In routine CRVS this information could be skipped in the interview, and information be collected from other sources, if available.`
- **Previous Text:** `ਹੇਠਾਂ ਦਿੱਤੀ ਜਾਣਕਾਰੀ ਕੁਝ ਸਥਿਤੀਆਂ ਵਿੱਚ ਸਿਰਫ਼ ਮੌਤ ਦੇ ਕਾਰਨ ਦੀ ਜਾਣਕਾਰੀ ਨੂੰ ਪੂਰਾ ਕਰਨ ਲਈ ਵਰਤੀ ਜਾਂਦੀ ਹੈ। ਆਮ ਸੀ.ਆਰ.ਵੀ.ਐੱਸ. (CRVS) ਵਿੱਚ ਇਸ ਜਾਣਕਾਰੀ ਨੂੰ ਇੰਟਰਵਿਊ ਵਿੱਚ ਛੱਡਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਅਤੇ ਜੇਕਰ ਉਪਲਬਧ ਹੋਵੇ, ਤਾਂ ਜਾਣਕਾਰੀ ਦੂਜੇ ਸਰੋਤਾਂ ਤੋਂ ਇਕੱਠੀ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ।`
- **Blind Back-Translation (Before):** `The information below is used in some situations only to supplement/complete cause-of-death information. In routine CRVS (ਸੀ.ਆਰ.ਵੀ.ਐੱਸ. (CRVS)) this information may be skipped in the interview, and if available, the information may be collected from other sources.`
- **Corrected Text:** `ਹੇਠਾਂ ਦਿੱਤੀ ਜਾਣਕਾਰੀ ਕੁਝ ਸਥਿਤੀਆਂ ਵਿੱਚ ਸਿਰਫ਼ ਮੌਤ ਦੇ ਕਾਰਨ ਦੀ ਜਾਣਕਾਰੀ ਨੂੰ ਪੂਰਾ ਕਰਨ ਲਈ ਵਰਤੀ ਜਾਂਦੀ ਹੈ। ਆਮ ਜੀਵਨ-ਮੌਤ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਪ੍ਰਣਾਲੀ (ਸੀ.ਆਰ.ਵੀ.ਐੱਸ.) ਵਿੱਚ ਇਸ ਜਾਣਕਾਰੀ ਨੂੰ ਇੰਟਰਵਿਊ ਵਿੱਚ ਛੱਡਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਅਤੇ ਜੇਕਰ ਉਪਲਬਧ ਹੋਵੇ, ਤਾਂ ਜਾਣਕਾਰੀ ਦੂਜੇ ਸਰੋਤਾਂ ਤੋਂ ਇਕੱਠੀ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ।`
- **Verified Back-Translation (After):** `The information below is used in certain situations only to supplement/complete cause-of-death information. In a routine birth-death [vital] registration system (C.R.V.S.), this information may be skipped in the interview, and if available, the information may be collected from other sources.`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `CRVS` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Retains unexpanded '(CRVS)' alongside Gurmukhi transliteration 'ਸੀ.ਆਰ.ਵੀ.ਐੱਸ.'.)

### M202. `question / Id10463 / hint`
- **Item:** `question / Id10463 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This section aims to collect information from the international standard medical certificate of cause of death. This level of detail may or may not be present in the death certificate issued to the family. Record "no" if medical information about the cause of death is not available. The medical certificate of cause of death is commonly obtained from a physician at a hospital and should be distinguished from the Death Certificate which is issued by the civil registration organisation.`
- **Previous Text:** `ਇਸ ਭਾਗ ਦਾ ਉਦੇਸ਼ ਮੌਤ ਦਾ ਕਾਰਨ ਦੱਸਣ ਵਾਲੇ ਅੰਤਰਰਾਸ਼ਟਰੀ ਮਿਆਰੀ ਮੈਡੀਕਲ ਸਰਟੀਫਿਕੇਟ ਤੋਂ ਜਾਣਕਾਰੀ ਇਕੱਠੀ ਕਰਨਾ ਹੈ। ਇਹ ਵੇਰਵਾ ਪਰਿਵਾਰ ਨੂੰ ਜਾਰੀ ਕੀਤੇ ਗਏ ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ ਮੌਜੂਦ ਹੋ ਵੀ ਸਕਦਾ ਹੈ ਅਤੇ ਨਹੀਂ ਵੀ। ਜੇਕਰ ਮੌਤ ਦਾ ਕਾਰਨ ਬਾਰੇ ਡਾਕਟਰੀ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਤਾਂ "ਨਹੀਂ" ਦਰਜ ਕਰੋ। ਮੌਤ ਦਾ ਕਾਰਨ ਦੱਸਣ ਵਾਲਾ ਮੈਡੀਕਲ ਸਰਟੀਫਿਕੇਟ ਆਮ ਤੌਰ 'ਤੇ ਹਸਪਤਾਲ ਦੇ ਡਾਕਟਰ ਤੋਂ ਪ੍ਰਾਪਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਇਸਨੂੰ ਸਿਵਲ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਸੰਸਥਾ ਦੁਆਰਾ ਜਾਰੀ ਕੀਤੇ ਜਾਣ ਵਾਲੇ ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਤੋਂ ਵੱਖਰਾ ਸਮਝਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ।`
- **Blind Back-Translation (Before):** `The purpose of this section is to collect information from the International Standard Medical Certificate of Cause of Death. This detail may or may not be present in the death certificate issued to the family. If medical information about the cause of death is not available, enter "No" ("ਨਹੀਂ"). A Medical Certificate of Cause of Death is usually obtained from a hospital doctor and should be distinguished from a death certificate issued by a civil registration agency.`
- **Corrected Text:** `ਇਸ ਭਾਗ ਦਾ ਉਦੇਸ਼ ਮੌਤ ਦੇ ਕਾਰਨ ਦੱਸਣ ਵਾਲੇ ਅੰਤਰਰਾਸ਼ਟਰੀ ਮਿਆਰੀ ਮੈਡੀਕਲ ਸਰਟੀਫਿਕੇਟ ਤੋਂ ਜਾਣਕਾਰੀ ਇਕੱਠੀ ਕਰਨਾ ਹੈ। ਇਹ ਵੇਰਵਾ ਪਰਿਵਾਰ ਨੂੰ ਜਾਰੀ ਕੀਤੇ ਗਏ ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ ਮੌਜੂਦ ਹੋ ਵੀ ਸਕਦਾ ਹੈ ਅਤੇ ਨਹੀਂ ਵੀ। ਜੇਕਰ ਮੌਤ ਦੇ ਕਾਰਨ ਬਾਰੇ ਡਾਕਟਰੀ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਤਾਂ "ਨਹੀਂ" ਦਰਜ ਕਰੋ। ਮੌਤ ਦੇ ਕਾਰਨ ਦੱਸਣ ਵਾਲਾ ਮੈਡੀਕਲ ਸਰਟੀਫਿਕੇਟ ਆਮ ਤੌਰ 'ਤੇ ਹਸਪਤਾਲ ਦੇ ਡਾਕਟਰ ਤੋਂ ਪ੍ਰਾਪਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ ਅਤੇ ਇਸਨੂੰ ਸਿਵਲ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਸੰਸਥਾ ਦੁਆਰਾ ਜਾਰੀ ਕੀਤੇ ਜਾਣ ਵਾਲੇ ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਤੋਂ ਵੱਖਰਾ ਸਮਝਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ।`
- **Verified Back-Translation (After):** `The purpose of this section is to collect information from the international standard medical certificate of cause of death. This detail may or may not be present in the death certificate issued to the family. If medical information about the cause of death is not available, record "No". The medical certificate of cause of death is usually obtained from a hospital doctor and should be distinguished from the death certificate issued by the civil registration organization/authority.`
- **Clinical / Verbal Autopsy Rationale:** Punjabi oblique-case grammar error before postposition: `'ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ/ਤੋਂ'` and `'ਮੌਤ ਦਾ ਕਾਰਨ ਬਾਰੇ'` -> oblique `'ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ'` and `'ਮੌਤ ਦੇ ਕਾਰਨ ਬਾਰੇ'`. (BT note: Minor grammatical errors: 'ਕੀਤੇ ਗਏ ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ' and 'ਮੌਤ ਦਾ ਕਾਰਨ ਬਾਰੇ' and 'ਜਾਰੀ ਕੀਤੇ ਜਾਣ ਵਾਲੇ ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਤੋਂ' (direct 'ਦਾ' instead of oblique 'ਦੇ' before postposition).)

### M203. `question / age_group / hint`
- **Item:** `question / age_group / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(1) Neonatal 0-27 completed days; (2) Child 28 days - through 11 years; (3) Adult - above 12 years.`
- **Previous Text:** `(1) ਨਵਜੰਮਿਆ ਬੱਚਾ 0-27 ਪੂਰੇ ਹੋਏ ਦਿਨ; (2) ਬੱਚਾ 28 ਦਿਨ - 11 ਸਾਲ ਤੱਕ; (3) ਬਾਲਗ - 12 ਸਾਲ ਤੋਂ ਵੱਧ।`
- **Blind Back-Translation (Before):** `(1) Newborn baby 0-27 completed days; (2) Child 28 days - up to 11 years; (3) Adult - more than 12 years.`
- **Corrected Text:** `(1) ਨਵਜੰਮਿਆ ਬੱਚਾ 0-27 ਪੂਰੇ ਹੋਏ ਦਿਨ; (2) ਬੱਚਾ 28 ਦਿਨ - 11 ਸਾਲ ਤੱਕ; (3) ਬਾਲਗ - 12 ਸਾਲ ਜਾਂ ਇਸ ਤੋਂ ਵੱਧ।`
- **Verified Back-Translation (After):** `(1) Newborn baby 0-27 completed days; (2) Child 28 days - up to 11 years; (3) Adult - 12 years or more.`
- **Clinical / Verbal Autopsy Rationale:** Adult age boundary gap: `'ਬਾਲਗ - 12 ਸਾਲ ਤੋਂ ਵੱਧ'` literally means 'more than 12 years' (`> 12`), leaving exact 12-year-olds orphaned (`'12 ਸਾਲ ਜਾਂ ਇਸ ਤੋਂ ਵੱਧ'`). (BT note: Note boundary: '12 ਸਾਲ ਤੋਂ ਵੱਧ' literally means 'more than 12 years' (excluding exact age 12, vs '12 years and older').)

### M204. `question / id10120_unit / hint`
- **Item:** `question / id10120_unit / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was s(h)e ill for less than 3 weeks (interviewer enter 14 days); or more that three weeks (interviewer to enter 1 month) before death?`
- **Previous Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਉਹ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ 3 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਬਿਮਾਰ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 14 ਦਿਨ ਦਰਜ ਕਰੇ); ਜਾਂ ਤਿੰਨ ਹਫ਼ਤਿਆਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 1 ਮਹੀਨਾ ਦਰਜ ਕਰੇ)?`
- **Blind Back-Translation (Before):** `If the respondent is unable to answer, ask: Was he/she ill for less than 3 weeks before death (interviewer should enter 14 days); or for more than three weeks (interviewer should enter 1 month)?`
- **Corrected Text:** `ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਵਾਬ ਦੇਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੈ, ਤਾਂ ਪੁੱਛੋ: ਕੀ ਉਹ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ 3 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਬਿਮਾਰ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 14 ਦਿਨ ਦਰਜ ਕਰੇ); ਜਾਂ ਘੱਟੋ-ਘੱਟ 3 ਹਫ਼ਤਿਆਂ ਦੇ ਸਮੇਂ ਲਈ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 1 ਮਹੀਨਾ ਦਰਜ ਕਰੇ)?`
- **Verified Back-Translation (After):** `If the respondent is unable to answer, ask: Were they [was he/she] ill for less than 3 weeks before death (the interviewer should record 14 days); or for a duration of at least 3 weeks (the interviewer should record 1 month)?`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'3 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ'` (<3 weeks) vs `'ਤਿੰਨ/3 ਹਫ਼ਤਿਆਂ ਤੋਂ ਵੱਧ'` (>3 weeks), leaving exact 3 weeks orphaned; align upper branch to `'ਘੱਟੋ-ਘੱਟ 3 ਹਫ਼ਤੇ'` (>=3 weeks). (BT note: Note comparator 'ਤਿੰਨ ਹਫ਼ਤਿਆਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ' ('for more than three weeks').)

### M205. `question / interview_outcome / hint`
- **Item:** `question / interview_outcome / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Set on submit: Refused when consent was not given, Completed when every required question is answered. Otherwise choose Partially completed or Respondent unavailable.`
- **Previous Text:** `ਜਮ੍ਹਾਂ ਕਰਨ 'ਤੇ ਸੈੱਟ ਕਰੋ: ਇਨਕਾਰ ਕੀਤਾ ਜਦੋਂ ਸਹਿਮਤੀ ਨਹੀਂ ਦਿੱਤੀ ਗਈ ਸੀ, ਪੂਰਾ ਹੋਇਆ ਜਦੋਂ ਹਰ ਲੋੜੀਂਦੇ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦਿੱਤਾ ਗਿਆ ਹੋਵੇ। ਨਹੀਂ ਤਾਂ ਅਧੂਰਾ ਜਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਉਪਲਬਧ ਨਹੀਂ ਚੁਣੋ।`
- **Blind Back-Translation (Before):** `Set upon submission: Refused (ਇਨਕਾਰ ਕੀਤਾ) when consent was not given, Completed (ਪੂਰਾ ਹੋਇਆ) when every required question has been answered. Otherwise select Incomplete (ਅਧੂਰਾ) or Respondent unavailable (ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਉਪਲਬਧ ਨਹੀਂ).`
- **Corrected Text:** `ਜਮ੍ਹਾਂ ਕਰਨ 'ਤੇ ਆਪਣੇ ਆਪ ਸੈੱਟ ਹੁੰਦਾ ਹੈ: 'ਇਨਕਾਰ ਕੀਤਾ' ਜਦੋਂ ਸਹਿਮਤੀ ਨਹੀਂ ਦਿੱਤੀ ਗਈ ਸੀ, 'ਪੂਰਾ ਹੋਇਆ' ਜਦੋਂ ਹਰ ਲੋੜੀਂਦੇ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦਿੱਤਾ ਗਿਆ ਹੋਵੇ। ਨਹੀਂ ਤਾਂ 'ਅੰਸ਼ਕ ਤੌਰ 'ਤੇ ਪੂਰਾ ਹੋਇਆ' ਜਾਂ 'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਉਪਲਬਧ ਨਹੀਂ ਹੈ' ਚੁਣੋ।`
- **Verified Back-Translation (After):** `Automatically set upon submitting: 'Refused' when consent was not given, 'Completed' when every required question has been answered. Otherwise select 'Partially completed' or 'Respondent is not available'.`
- **Clinical / Verbal Autopsy Rationale:** Choice-label mismatch + manual-select framing: writes `'ਅਧੂਰਾ'` instead of exact `INTERVIEW_OUTCOME/partially_completed` label `'ਅੰਸ਼ਕ ਤੌਰ \'ਤੇ ਪੂਰਾ ਹੋਇਆ'`, omits `'ਹੈ'` on `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਉਪਲਬਧ ਨਹੀਂ ਹੈ'`, and says `'ਜਮ੍ਹਾਂ ਕਰਨ \'ਤੇ ਸੈੱਟ ਕਰੋ'` ('Set on submit' imperative) on an auto-set field (`'ਜਮ੍ਹਾਂ ਕਰਨ \'ਤੇ ਆਪਣੇ ਆਪ ਸੈੱਟ ਹੁੰਦਾ ਹੈ'`).; Round 2: quote exact INTERVIEW_OUTCOME/refused label 'ਇਨਕਾਰ ਕੀਤਾ' alone. (BT note: Unquoted outcome names in Punjabi; check exact choice label parity for interview_outcome options.)

### M206. `question / Id10173_nc / constraint_message`
- **Item:** `question / Id10173_nc / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select "Don't know" or "refuse" or "no" together with other options. Please go back and correct the selection.`
- **Previous Text:** `ਹੋਰ ਵਿਕਲਪਾਂ ਦੇ ਨਾਲ "ਪਤਾ ਨਹੀਂ" ਜਾਂ "ਇਨਕਾਰ" ਜਾਂ "ਨਹੀਂ" ਚੁਣਨਾ ਸੰਭਵ ਨਹੀਂ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਪਿੱਛੇ ਜਾਓ ਅਤੇ ਚੋਣ ਨੂੰ ਠੀਕ ਕਰੋ।`
- **Blind Back-Translation (Before):** `It is not possible to select "Don't know" ("ਪਤਾ ਨਹੀਂ") or "Refused" ("ਇਨਕਾਰ") or "No" ("ਨਹੀਂ") along with other options. Please go back and correct the selection.`
- **Corrected Text:** `ਹੋਰ ਵਿਕਲਪਾਂ ਦੇ ਨਾਲ "ਪਤਾ ਨਹੀਂ" ਜਾਂ "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਜਾਂ "ਉਪਰੋਕਤ ਵਿੱਚੋਂ ਕੋਈ ਨਹੀਂ" ਚੁਣਨਾ ਸੰਭਵ ਨਹੀਂ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਪਿੱਛੇ ਜਾਓ ਅਤੇ ਚੋਣ ਨੂੰ ਠੀਕ ਕਰੋ।`
- **Verified Back-Translation (After):** `It is not possible to select "Don't know" or "Refused to answer" or "None of the above" along with other options. Please go back and correct the selection.`
- **Clinical / Verbal Autopsy Rationale:** Quoted choice mismatches: quotes `'"ਇਨਕਾਰ"'` instead of `'"ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ"'` AND quotes `'"ਨਹੀਂ"'` instead of exact `select_501/no` label `'"ਉਪਰੋਕਤ ਵਿੱਚੋਂ ਕੋਈ ਨਹੀਂ"'` ('None of the above'). (BT note: Check exact choice label parity for "ਇਨਕਾਰ" vs "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ".)

### M207. `question / Id10179_1 / constraint_message`
- **Item:** `question / Id10179_1 / constraint_message`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Response should be less than the response for ID10176.`
- **Previous Text:** `ਜਵਾਬ ID10176 ਦੇ ਜਵਾਬ ਨਾਲੋਂ ਘੱਟ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।`
- **Blind Back-Translation (Before):** `The answer must be less than the answer to ID10176.`
- **Corrected Text:** `ਜਵਾਬ Id10176 ਦੇ ਜਵਾਬ ਨਾਲੋਂ ਘੱਟ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ।`
- **Verified Back-Translation (After):** `The answer must be less than the answer to Id10176.`
- **Clinical / Verbal Autopsy Rationale:** ID code casing mismatch (copied WHO EN): uses uppercase `'ID10176'` instead of exact ASCII `'Id10176'`. (BT note: Uppercase 'ID10176' and strict '<' ('ਨਾਲੋਂ ਘੱਟ' = less than).)

### M208. `question / Id10199 / constraint_message`
- **Item:** `question / Id10199 / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Not possible to choose "All over" together with other choices`
- **Previous Text:** `ਹੋਰ ਵਿਕਲਪਾਂ ਦੇ ਨਾਲ "ਸਾਰੇ ਪਾਸੇ" ਚੁਣਨਾ ਸੰਭਵ ਨਹੀਂ ਹੈ`
- **Blind Back-Translation (Before):** `It is not possible to select "All over" ("ਸਾਰੇ ਪਾਸੇ") along with other options`
- **Corrected Text:** `ਹੋਰ ਵਿਕਲਪਾਂ ਦੇ ਨਾਲ "ਪੂਰੇ ਪੇਟ ਵਿੱਚ" ਚੁਣਨਾ ਸੰਭਵ ਨਹੀਂ ਹੈ`
- **Verified Back-Translation (After):** `It is not possible to select "All over the abdomen" along with other options`
- **Clinical / Verbal Autopsy Rationale:** Quoted choice mismatch: quotes `'"ਸਾਰੇ ਪਾਸੇ"'` ('on all sides') instead of exact `select_100/all_over` label `'"ਪੂਰੇ ਪੇਟ ਵਿੱਚ"'` ('All over the abdomen'). (BT note: Check exact choice label parity for "ਸਾਰੇ ਪਾਸੇ".)

### M209. `question / Id10260 / constraint_message`
- **Item:** `question / Id10260 / constraint_message`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `It is not possible to select "Doesn't Know" or "Refused to answer" together with other options or to select "only one side paralysed" and "left and right side" or  "whole body" together. . Please go back and correct the selection.`
- **Previous Text:** `"ਪਤਾ ਨਹੀਂ" ਜਾਂ "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਨੂੰ ਹੋਰ ਵਿਕਲਪਾਂ ਦੇ ਨਾਲ ਇਕੱਠਿਆਂ ਚੁਣਨਾ ਜਾਂ "ਸਿਰਫ਼ ਇੱਕ ਪਾਸੇ ਲਕਵਾ" ਅਤੇ "ਖੱਬਾ ਅਤੇ ਸੱਜਾ ਪਾਸਾ" ਜਾਂ "ਪੂਰਾ ਸਰੀਰ" ਨੂੰ ਇਕੱਠਿਆਂ ਚੁਣਨਾ ਸੰਭਵ ਨਹੀਂ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਪਿੱਛੇ ਜਾਓ ਅਤੇ ਆਪਣੀ ਚੋਣ ਨੂੰ ਠੀਕ ਕਰੋ।`
- **Blind Back-Translation (Before):** `It is not possible to select "Don't know" ("ਪਤਾ ਨਹੀਂ") or "Refused to answer" ("ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ") together with other options, or to select "Paralysis on one side only" ("ਸਿਰਫ਼ ਇੱਕ ਪਾਸੇ ਲਕਵਾ") and "Left and right side" ("ਖੱਬਾ ਅਤੇ ਸੱਜਾ ਪਾਸਾ") or "Whole body" ("ਪੂਰਾ ਸਰੀਰ") together. Please go back and correct your selection.`
- **Corrected Text:** `"ਪਤਾ ਨਹੀਂ" ਜਾਂ "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਨੂੰ ਹੋਰ ਵਿਕਲਪਾਂ ਦੇ ਨਾਲ ਇਕੱਠਿਆਂ ਚੁਣਨਾ ਸੰਭਵ ਨਹੀਂ ਹੈ (ਦੋਵੇਂ ਲੱਤਾਂ ਦੇ ਲਕਵੇ ਸੰਬੰਧੀ "ਹਾਂ", "ਨਹੀਂ", "ਪਤਾ ਨਹੀਂ" ਜਾਂ "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਵਿੱਚੋਂ ਇੱਕ ਢੁਕਵਾਂ ਵਿਕਲਪ ਚੁਣੋ — ਸਿਰਫ਼ ਇੱਕ ਪਾਸੇ ਲਕਵਾ, ਖੱਬਾ ਅਤੇ ਸੱਜਾ ਪਾਸਾ, ਜਾਂ ਪੂਰਾ ਸਰੀਰ ਨਹੀਂ)। ਕਿਰਪਾ ਕਰਕੇ ਪਿੱਛੇ ਜਾਓ ਅਤੇ ਆਪਣੀ ਚੋਣ ਨੂੰ ਠੀਕ ਕਰੋ।`
- **Verified Back-Translation (After):** `It is not possible to select "Don't know" or "Refused to answer" together along with other options (select one appropriate option from "Yes", "No", "Don't know" or "Refused to answer" regarding paralysis of both legs — not paralysis on one side only, left and right side, or whole body). Please go back and correct your selection.`
- **Clinical / Verbal Autopsy Rationale:** Legacy multi-select paralysis constraint retained on `YES_NO_DK_REF` single-select question (`Id10260`), quoting non-existent choices `'ਸਿਰਫ਼ ਇੱਕ ਪਾਸੇ ਲਕਵਾ'`, `'ਖੱਬਾ ਅਤੇ ਸੱਜਾ ਪਾਸਾ'`, `'ਪੂਰਾ ਸਰੀਰ'`. (BT note: Check exact choice label parity for Id10260 options.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M210. `question / Id10414_a / constraint_message`
- **Item:** `question / Id10414_a / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `ਸਿਗਰਟ ਜਾਂ ਪਾਈਪ ਚੁਣਨਾ ਅਤੇ ਨਾਲ ਹੀ "ਕੀ ਉਹਨਾਂ ਨੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?" ਦੇ ਜਵਾਬ ਵਿੱਚ "ਨਹੀਂ" ਚੁਣਨਾ ਸੰਭਵ ਨਹੀਂ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਪਿੱਛੇ ਜਾਓ ਅਤੇ ਚੋਣਾਂ ਨੂੰ ਠੀਕ ਕਰੋ।`
- **Blind Back-Translation (Before):** `It is not possible to select cigarettes or pipe and at the same time select "No" ("ਨਹੀਂ") in answer to "Did they smoke tobacco?" ("ਕੀ ਉਹਨਾਂ ਨੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?"). Please go back and correct the selections.`
- **Corrected Text:** `ਸਿਗਰਟ ਜਾਂ ਪਾਈਪ ਚੁਣਨਾ ਅਤੇ ਨਾਲ ਹੀ "ਕੀ ਉਹਨਾਂ ਨੇ ਕਦੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?" ਦੇ ਜਵਾਬ ਵਿੱਚ "ਨਹੀਂ" ਚੁਣਨਾ ਸੰਭਵ ਨਹੀਂ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਪਿੱਛੇ ਜਾਓ ਅਤੇ ਚੋਣਾਂ ਨੂੰ ਠੀਕ ਕਰੋ।`
- **Verified Back-Translation (After):** `It is not possible to select cigarette or pipe and at the same time select "No" in answer to "Did they ever smoke tobacco?". Please go back and correct the selections.`
- **Clinical / Verbal Autopsy Rationale:** Quoted question mismatch (omitted `'ever'`): quotes `'"ਕੀ ਉਹਨਾਂ ਨੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?"'` omitting `'ਕਦੇ'` ('ever'), mismatching `Id10413|label` `'ਕੀ ਉਹਨਾਂ ਨੇ ਕਦੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?'`.

### M211. `question / Id10414_b / constraint_message`
- **Item:** `question / Id10414_b / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `ਸਿਗਰਟ ਜਾਂ ਪਾਈਪ ਚੁਣਨਾ ਅਤੇ ਨਾਲ ਹੀ "ਕੀ ਉਹਨਾਂ ਨੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?" ਦੇ ਜਵਾਬ ਵਿੱਚ "ਨਹੀਂ" ਚੁਣਨਾ ਸੰਭਵ ਨਹੀਂ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਪਿੱਛੇ ਜਾਓ ਅਤੇ ਚੋਣਾਂ ਨੂੰ ਠੀਕ ਕਰੋ।`
- **Blind Back-Translation (Before):** `It is not possible to select cigarettes or pipe and at the same time select "No" ("ਨਹੀਂ") in answer to "Did they smoke tobacco?" ("ਕੀ ਉਹਨਾਂ ਨੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?"). Please go back and correct the selections.`
- **Corrected Text:** `ਸਿਗਰਟ ਜਾਂ ਪਾਈਪ ਚੁਣਨਾ ਅਤੇ ਨਾਲ ਹੀ "ਕੀ ਉਹਨਾਂ ਨੇ ਕਦੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?" ਦੇ ਜਵਾਬ ਵਿੱਚ "ਨਹੀਂ" ਚੁਣਨਾ ਸੰਭਵ ਨਹੀਂ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਪਿੱਛੇ ਜਾਓ ਅਤੇ ਚੋਣਾਂ ਨੂੰ ਠੀਕ ਕਰੋ।`
- **Verified Back-Translation (After):** `It is not possible to select cigarette or pipe and at the same time select "No" in answer to "Did they ever smoke tobacco?". Please go back and correct the selections.`
- **Clinical / Verbal Autopsy Rationale:** Quoted question mismatch (omitted `'ever'`): quotes `'"ਕੀ ਉਹਨਾਂ ਨੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?"'` omitting `'ਕਦੇ'` ('ever'), mismatching `Id10413|label` `'ਕੀ ਉਹਨਾਂ ਨੇ ਕਦੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?'`.

### M212. `question / Id10414 / constraint_message`
- **Item:** `question / Id10414 / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `ਸਿਗਰਟ ਜਾਂ ਪਾਈਪ ਚੁਣਨਾ ਅਤੇ ਨਾਲ ਹੀ "ਕੀ ਉਹਨਾਂ ਨੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?" ਦੇ ਜਵਾਬ ਵਿੱਚ "ਨਹੀਂ" ਚੁਣਨਾ ਸੰਭਵ ਨਹੀਂ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਪਿੱਛੇ ਜਾਓ ਅਤੇ ਚੋਣਾਂ ਨੂੰ ਠੀਕ ਕਰੋ।`
- **Blind Back-Translation (Before):** `It is not possible to select cigarettes or pipe and at the same time select "No" ("ਨਹੀਂ") in answer to "Did they smoke tobacco?" ("ਕੀ ਉਹਨਾਂ ਨੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?"). Please go back and correct the selections.`
- **Corrected Text:** `ਸਿਗਰਟ ਜਾਂ ਪਾਈਪ ਚੁਣਨਾ ਅਤੇ ਨਾਲ ਹੀ "ਕੀ ਉਹਨਾਂ ਨੇ ਕਦੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?" ਦੇ ਜਵਾਬ ਵਿੱਚ "ਨਹੀਂ" ਚੁਣਨਾ ਸੰਭਵ ਨਹੀਂ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਪਿੱਛੇ ਜਾਓ ਅਤੇ ਚੋਣਾਂ ਨੂੰ ਠੀਕ ਕਰੋ।`
- **Verified Back-Translation (After):** `It is not possible to select cigarette or pipe and at the same time select "No" in answer to "Did they ever smoke tobacco?". Please go back and correct the selections.`
- **Clinical / Verbal Autopsy Rationale:** Quoted question mismatch (omitted `'ever'`): quotes `'"ਕੀ ਉਹਨਾਂ ਨੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?"'` omitting `'ਕਦੇ'` ('ever'), mismatching `Id10413|label` `'ਕੀ ਉਹਨਾਂ ਨੇ ਕਦੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?'`. (BT note: Check exact question label parity with Id10413 ('ਕੀ ਉਹਨਾਂ ਨੇ ਕਦੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?' vs 'ਕੀ ਉਹਨਾਂ ਨੇ ਤੰਬਾਕੂ ਪੀਤਾ ਸੀ?').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M213. `question / age_child_days / constraint_message`
- **Item:** `question / age_child_days / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Child's age is above 28 days; If response was greater than 60 days, ask respondent to report time in another unit.`
- **Previous Text:** `ਬੱਚੇ ਦੀ ਉਮਰ 28 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਹੈ; ਜੇਕਰ ਜਵਾਬ 60 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਾਂ ਕਿਸੇ ਹੋਰ ਇਕਾਈ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ।`
- **Blind Back-Translation (Before):** `A child's age is more than 28 days; if the answer was more than 60 days, ask the respondent to state the time in another unit.`
- **Corrected Text:** `ਬੱਚੇ ਦੀ ਉਮਰ 28 ਦਿਨ ਜਾਂ ਇਸ ਤੋਂ ਵੱਧ ਹੈ; ਜੇਕਰ ਜਵਾਬ 60 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਾਂ ਕਿਸੇ ਹੋਰ ਇਕਾਈ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ।`
- **Verified Back-Translation (After):** `The child's age is 28 days or more; if the answer was more than 60 days, ask the respondent to state the duration/time in another unit.`
- **Clinical / Verbal Autopsy Rationale:** Age boundary gap (`> 28` instead of `>= 28`): `'ਬੱਚੇ ਦੀ ਉਮਰ 28 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਹੈ'` excludes exact day 28; change to `'28 ਦਿਨ ਜਾਂ ਇਸ ਤੋਂ ਵੱਧ'`. (BT note: Note strict '>' ('28 ਦਿਨਾਂ ਤੋਂ ਵੱਧ' = more than 28 days, whereas 28 days is valid for a child).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M214. `question / Id10002 / guidance_hint`
- **Item:** `question / Id10002 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">The answer to this question should be decided by the project office prior to the VA interview. The high mortality of HIV/AIDS is not based on a specific mortality of HIV in the study population, but on the regional mortality where the population is located. Typically, all countries in East and Southern Africa are classified as high mortality and the rest of the regions in AFRO, SEARO, WPRO and PAHO as low or very low mortality. HIGH corresponds to >1% of deaths, LOW around 0.1% and VERY LOW <0.01%. Filling in during the interview is not mandatory; the project office may make this question hidden to the interviewers.</span>`
- **Previous Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ VA ਇੰਟਰਵਿਊ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਦੁਆਰਾ ਤੈਅ ਕੀਤਾ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ (HIV/AIDS) ਦੀ ਉੱਚ ਮੌਤ ਦਰ ਅਧਿਐਨ ਆਬਾਦੀ ਵਿੱਚ ਐੱਚ.ਆਈ.ਵੀ. ਦੀ ਕਿਸੇ ਖ਼ਾਸ ਮੌਤ ਦਰ 'ਤੇ ਆਧਾਰਿਤ ਨਹੀਂ ਹੈ, ਸਗੋਂ ਉਸ ਖੇਤਰੀ ਮੌਤ ਦਰ 'ਤੇ ਆਧਾਰਿਤ ਹੈ ਜਿੱਥੇ ਆਬਾਦੀ ਸਥਿਤ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ, ਪੂਰਬੀ ਅਤੇ ਦੱਖਣੀ ਅਫ਼ਰੀਕਾ ਦੇ ਸਾਰੇ ਦੇਸ਼ਾਂ ਨੂੰ ਉੱਚ ਮੌਤ ਦਰ ਵਜੋਂ ਸ਼੍ਰੇਣੀਬੱਧ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ AFRO, SEARO, WPRO ਅਤੇ PAHO ਦੇ ਬਾਕੀ ਖੇਤਰਾਂ ਨੂੰ ਘੱਟ ਜਾਂ ਬਹੁਤ ਘੱਟ ਮੌਤ ਦਰ ਵਜੋਂ ਸ਼੍ਰੇਣੀਬੱਧ ਕੀਤਾ ਗਿਆ ਹੈ। 'ਉੱਚ' (HIGH) ਦਾ ਮਤਲਬ ਮੌਤਾਂ ਦਾ >1%, 'ਘੱਟ' (LOW) ਦਾ ਮਤਲਬ ਲਗਭਗ 0.1% ਅਤੇ 'ਬਹੁਤ ਘੱਟ' (VERY LOW) ਦਾ ਮਤਲਬ <0.01% ਹੈ। ਇੰਟਰਵਿਊ ਦੌਰਾਨ ਇਸਨੂੰ ਭਰਨਾ ਲਾਜ਼ਮੀ ਨਹੀਂ ਹੈ; ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਇੰਟਰਵਿਊ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਇਸ ਸਵਾਲ ਨੂੰ ਲੁਕਾ ਸਕਦਾ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The answer to this question must be determined by the project office prior to the VA interview. A high mortality rate of HIV/AIDS (HIV/AIDS) is not based on any specific HIV mortality rate in the study population, rather it is based on the regional mortality rate where the population is located. Generally, all countries in Eastern and Southern Africa are classified as high mortality rate and the remaining regions of AFRO, SEARO, WPRO, and PAHO are classified as low or very low mortality rate. 'High' (HIGH) means >1% of deaths, 'Low' (LOW) means approximately 0.1%, and 'Very low' (VERY LOW) means <0.01%. Filling this during the interview is not mandatory; the project office can hide this question from interviewers.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਇੰਟਰਵਿਊ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਦੁਆਰਾ ਤੈਅ ਕੀਤਾ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ ਦੀ ਉੱਚ ਮੌਤ ਦਰ ਅਧਿਐਨ ਆਬਾਦੀ ਵਿੱਚ ਐੱਚ.ਆਈ.ਵੀ. ਦੀ ਕਿਸੇ ਖ਼ਾਸ ਮੌਤ ਦਰ 'ਤੇ ਆਧਾਰਿਤ ਨਹੀਂ ਹੈ, ਸਗੋਂ ਉਸ ਖੇਤਰੀ ਮੌਤ ਦਰ 'ਤੇ ਆਧਾਰਿਤ ਹੈ ਜਿੱਥੇ ਆਬਾਦੀ ਸਥਿਤ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ, ਪੂਰਬੀ ਅਤੇ ਦੱਖਣੀ ਅਫ਼ਰੀਕਾ ਦੇ ਸਾਰੇ ਦੇਸ਼ਾਂ ਨੂੰ ਉੱਚ ਮੌਤ ਦਰ ਵਜੋਂ ਸ਼੍ਰੇਣੀਬੱਧ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ ਅਫ਼ਰੀਕਾ (ਏ.ਐੱਫ.ਆਰ.ਓ.), ਦੱਖਣ-ਪੂਰਬੀ ਏਸ਼ੀਆ (ਐੱਸ.ਈ.ਏ.ਆਰ.ਓ.), ਪੱਛਮੀ ਪ੍ਰਸ਼ਾਂਤ (ਡਬਲਯੂ.ਪੀ.ਆਰ.ਓ.) ਅਤੇ ਅਮਰੀਕਾ (ਪੀ.ਏ.ਐੱਚ.ਓ.) ਦੇ ਬਾਕੀ ਖੇਤਰਾਂ ਨੂੰ ਘੱਟ ਜਾਂ ਬਹੁਤ ਘੱਟ ਮੌਤ ਦਰ ਵਜੋਂ ਸ਼੍ਰੇਣੀਬੱਧ ਕੀਤਾ ਗਿਆ ਹੈ। 'ਜ਼ਿਆਦਾ' ਦਾ ਮਤਲਬ ਕੁੱਲ ਮੌਤਾਂ ਵਿੱਚੋਂ >1% ਮੌਤਾਂ, 'ਘੱਟ' ਦਾ ਮਤਲਬ ਲਗਭਗ 0.1% ਅਤੇ 'ਬਹੁਤ ਘੱਟ' ਦਾ ਮਤਲਬ <0.01% ਹੈ। ਇੰਟਰਵਿਊ ਦੌਰਾਨ ਇਸਨੂੰ ਭਰਨਾ ਲਾਜ਼ਮੀ ਨਹੀਂ ਹੈ; ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਇੰਟਰਵਿਊ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਇਸ ਸਵਾਲ ਨੂੰ ਲੁਕਾ ਸਕਦਾ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The answer to this question should be decided by the project office before the Verbal Autopsy (VA) interview. High mortality rate of HIV/AIDS is not based on any specific mortality rate of HIV in the study population, rather it is based on the regional mortality rate where the population is located. Generally, all countries of Eastern and Southern Africa have been classified as high mortality rate, and the remaining regions of Africa (AFRO), South-East Asia (SEARO), Western Pacific (WPRO) and the Americas (PAHO) have been classified as low or very low mortality rate. 'High' (zyada = more/high) means >1% deaths out of total deaths, 'low' means approximately 0.1%, and 'very low' means <0.01%. It is not mandatory to fill this during the interview; the project office can hide this question for interviewers.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA, HIV/AIDS, AFRO, SEARO, WPRO, PAHO, HIGH, LOW, VERY` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script.; Round 2: fix WHO SEARO transliteration (ਸੀ.ਆਰ.ਓ.) -> (ਐੱਸ.ਈ.ਏ.ਆਰ.ਓ.). (BT note: Latin 'VA', '(HIV/AIDS)', '(HIGH)', '(LOW)', '(VERY LOW)' retained.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M215. `question / Id10003 / guidance_hint`
- **Item:** `question / Id10003 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">The answer to this question should be decided by the project office prior to the VA interview. The high mortality of malaria is not based on a specific mortality of malaria in the study population, but on the regional prevalence where the population is located. Typically, all countries in East and Southern Africa are classified as high mortality and the rest of the regions in AFRO, SEARO, WPRO and PAHO as low or very low mortality. HIGH corresponds to more than 1% of deaths, LOW around 0.1% and VERY LOW <0.01%. Filling in during the interview is not mandatory; the project office may make this question hidden to the interviewers.</span>`
- **Previous Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ VA ਇੰਟਰਵਿਊ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਦੁਆਰਾ ਤੈਅ ਕੀਤਾ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਮਲੇਰੀਆ ਦੀ ਉੱਚ ਮੌਤ ਦਰ ਅਧਿਐਨ ਆਬਾਦੀ ਵਿੱਚ ਮਲੇਰੀਆ ਦੀ ਕਿਸੇ ਖ਼ਾਸ ਮੌਤ ਦਰ 'ਤੇ ਆਧਾਰਿਤ ਨਹੀਂ ਹੈ, ਸਗੋਂ ਉਸ ਖੇਤਰੀ ਫੈਲਾਅ 'ਤੇ ਆਧਾਰਿਤ ਹੈ ਜਿੱਥੇ ਆਬਾਦੀ ਸਥਿਤ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ, ਪੂਰਬੀ ਅਤੇ ਦੱਖਣੀ ਅਫ਼ਰੀਕਾ ਦੇ ਸਾਰੇ ਦੇਸ਼ਾਂ ਨੂੰ ਉੱਚ ਮੌਤ ਦਰ ਵਜੋਂ ਸ਼੍ਰੇਣੀਬੱਧ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ AFRO, SEARO, WPRO ਅਤੇ PAHO ਦੇ ਬਾਕੀ ਖੇਤਰਾਂ ਨੂੰ ਘੱਟ ਜਾਂ ਬਹੁਤ ਘੱਟ ਮੌਤ ਦਰ ਵਜੋਂ ਸ਼੍ਰੇਣੀਬੱਧ ਕੀਤਾ ਗਿਆ ਹੈ। 'ਉੱਚ' (HIGH) ਦਾ ਮਤਲਬ 1% ਤੋਂ ਵੱਧ ਮੌਤਾਂ, 'ਘੱਟ' (LOW) ਦਾ ਮਤਲਬ ਲਗਭਗ 0.1% ਅਤੇ 'ਬਹੁਤ ਘੱਟ' (VERY LOW) ਦਾ ਮਤਲਬ <0.01% ਹੈ। ਇੰਟਰਵਿਊ ਦੌਰਾਨ ਇਸਨੂੰ ਭਰਨਾ ਲਾਜ਼ਮੀ ਨਹੀਂ ਹੈ; ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਇੰਟਰਵਿਊ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਇਸ ਸਵਾਲ ਨੂੰ ਲੁਕਾ ਸਕਦਾ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The answer to this question must be determined by the project office prior to the VA interview. A high mortality rate of malaria is not based on any specific malaria mortality rate in the study population, rather it is based on the regional prevalence/spread where the population is located. Generally, all countries in Eastern and Southern Africa are classified as high mortality rate and the remaining regions of AFRO, SEARO, WPRO, and PAHO are classified as low or very low mortality rate. 'High' (HIGH) means more than 1% deaths, 'Low' (LOW) means approximately 0.1%, and 'Very low' (VERY LOW) means <0.01%. Filling this during the interview is not mandatory; the project office can hide this question from interviewers.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਇੰਟਰਵਿਊ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਦੁਆਰਾ ਤੈਅ ਕੀਤਾ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਮਲੇਰੀਆ ਦੀ ਉੱਚ ਮੌਤ ਦਰ ਅਧਿਐਨ ਆਬਾਦੀ ਵਿੱਚ ਮਲੇਰੀਆ ਦੀ ਕਿਸੇ ਖ਼ਾਸ ਮੌਤ ਦਰ 'ਤੇ ਆਧਾਰਿਤ ਨਹੀਂ ਹੈ, ਸਗੋਂ ਉਸ ਖੇਤਰੀ ਫੈਲਾਅ 'ਤੇ ਆਧਾਰਿਤ ਹੈ ਜਿੱਥੇ ਆਬਾਦੀ ਸਥਿਤ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ, ਪੂਰਬੀ ਅਤੇ ਦੱਖਣੀ ਅਫ਼ਰੀਕਾ ਦੇ ਸਾਰੇ ਦੇਸ਼ਾਂ ਨੂੰ ਉੱਚ ਮੌਤ ਦਰ ਵਜੋਂ ਸ਼੍ਰੇਣੀਬੱਧ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ ਅਫ਼ਰੀਕਾ (ਏ.ਐੱਫ.ਆਰ.ਓ.), ਦੱਖਣ-ਪੂਰਬੀ ਏਸ਼ੀਆ (ਐੱਸ.ਈ.ਏ.ਆਰ.ਓ.), ਪੱਛਮੀ ਪ੍ਰਸ਼ਾਂਤ (ਡਬਲਯੂ.ਪੀ.ਆਰ.ਓ.) ਅਤੇ ਅਮਰੀਕਾ (ਪੀ.ਏ.ਐੱਚ.ਓ.) ਦੇ ਬਾਕੀ ਖੇਤਰਾਂ ਨੂੰ ਘੱਟ ਜਾਂ ਬਹੁਤ ਘੱਟ ਮੌਤ ਦਰ ਵਜੋਂ ਸ਼੍ਰੇਣੀਬੱਧ ਕੀਤਾ ਗਿਆ ਹੈ। 'ਜ਼ਿਆਦਾ' ਦਾ ਮਤਲਬ ਕੁੱਲ ਮੌਤਾਂ ਵਿੱਚੋਂ 1% ਤੋਂ ਵੱਧ ਮੌਤਾਂ, 'ਘੱਟ' ਦਾ ਮਤਲਬ ਲਗਭਗ 0.1% ਅਤੇ 'ਬਹੁਤ ਘੱਟ' ਦਾ ਮਤਲਬ <0.01% ਹੈ। ਇੰਟਰਵਿਊ ਦੌਰਾਨ ਇਸਨੂੰ ਭਰਨਾ ਲਾਜ਼ਮੀ ਨਹੀਂ ਹੈ; ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਇੰਟਰਵਿਊ ਕਰਨ ਵਾਲਿਆਂ ਲਈ ਇਸ ਸਵਾਲ ਨੂੰ ਲੁਕਾ ਸਕਦਾ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The answer to this question should be decided by the project office before the Verbal Autopsy (VA) interview. High mortality rate of malaria is not based on any specific mortality rate of malaria in the study population, rather it is based on the regional spread/prevalence where the population is located. Generally, all countries of Eastern and Southern Africa have been classified as high mortality rate, and the remaining regions of Africa (AFRO), South-East Asia (SEARO), Western Pacific (WPRO) and the Americas (PAHO) have been classified as low or very low mortality rate. 'High' (zyada = more/high) means more than 1% deaths out of total deaths, 'low' means approximately 0.1%, and 'very low' means <0.01%. It is not mandatory to fill this during the interview; the project office can hide this question for interviewers.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA, AFRO, SEARO, WPRO, PAHO, HIGH, LOW, VERY` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script.; Round 2: fix WHO SEARO transliteration (ਸੀ.ਆਰ.ਓ.) -> (ਐੱਸ.ਈ.ਏ.ਆਰ.ਓ.). (BT note: Latin 'VA', '(HIGH)', '(LOW)', '(VERY LOW)' retained.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M216. `question / Id10007a / guidance_hint`
- **Item:** `question / Id10007a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the sex of the respondent as female, male or ambiguous/intersex.</span>`
- **Previous Text:** `<span style="color:blue">ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦਾ ਲਿੰਗ ਔਰਤ, ਮਰਦ ਜਾਂ ਅਸਪਸ਼ਟ/ਇੰਟਰਸੈਕਸ ਵਜੋਂ ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record the respondent's sex as female, male, or ambiguous/intersex.</span>`
- **Corrected Text:** `<span style="color:blue">ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦਾ ਲਿੰਗ ਔਰਤ, ਮਰਦ ਜਾਂ ਅਸਪਸ਼ਟ ਲਿੰਗ (ਜਨਮ ਤੋਂ ਲਿੰਗ ਭੇਦ ਸਪੱਸ਼ਟ ਨਹੀਂ) ਵਜੋਂ ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record the sex of the respondent as female, male, or unclear/undetermined sex (sex distinction not clear from birth).</span>`
- **Clinical / Verbal Autopsy Rationale:** Opaque bare phonetic transliteration `'ਅਸਪਸ਼ਟ/ਇੰਟਰਸੈਕਸ'` without plain Punjabi biological-sex phrasing. (BT note: Transliterated 'ਇੰਟਰਸੈਕਸ' used.)

### M217. `question / Id10009 / guidance_hint`
- **Item:** `question / Id10009 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Select the appropriate response. In the case of stillbirths or neonatal deaths, additional clarification may be needed from the respondent before directly selecting a response.</span>
<span style="color:blue">● If the respondent is the mother and it was a stillbirth, record "YES".</span>
<span style="color:blue">● If the respondent is the mother and it was a neonatal death, the response is likely "YES", BUT may be "NO" if the respondent indicates a circumstance where they were not with their neonate.</span>
<span style="color:blue">● If the respondent is not the mother and it was a stillbirth, record "YES" if the respondent indicates that (s)he lived with the mother of the deceased. </span>
<span style="color:blue">● If the respondent is not the mother and it was a neonate, if the respondent lived with the mother, the response is likely "YES". However, this depends on the circumstances (e.g. the respondent and mother were not with the neonate). So further explanation from the respondent may be needed. </span>
<span style="color:blue">NOTE: Unless a specific timescale is specified, the questions refer generally to the time period “during the illness leading to death”. Some conditions (e.g. breathing difficulties in COPD) may be experienced consistently for a long time, eventually leading to death. Other conditions or illnesses may have shown symptoms in the past, but if the person recovered from these symptoms prior to the death, they are not likely related to the death.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਢੁਕਵਾਂ ਜਵਾਬ ਚੁਣੋ। ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣ ਜਾਂ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਮੌਤ ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਸਿੱਧਾ ਜਵਾਬ ਚੁਣਨ ਤੋਂ ਪਹਿਲਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਤੋਂ ਹੋਰ ਸਪੱਸ਼ਟੀਕਰਨ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ।</span>
<span style="color:blue">● ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਮਾਂ ਹੈ ਅਤੇ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਿਆ ਸੀ, ਤਾਂ "ਹਾਂ" ਦਰਜ ਕਰੋ।</span>
<span style="color:blue">● ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਮਾਂ ਹੈ ਅਤੇ ਇਹ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਮੌਤ ਸੀ, ਤਾਂ ਜਵਾਬ ਸੰਭਾਵਤ ਤੌਰ 'ਤੇ "ਹਾਂ" ਹੋਵੇਗਾ, ਪਰ ਇਹ "ਨਹੀਂ" ਵੀ ਹੋ ਸਕਦਾ ਹੈ ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਅਜਿਹੀ ਸਥਿਤੀ ਦੱਸਦਾ ਹੈ ਜਿੱਥੇ ਉਹ ਆਪਣੇ ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਨਾਲ ਨਹੀਂ ਸੀ।</span>
<span style="color:blue">● ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਮਾਂ ਨਹੀਂ ਹੈ ਅਤੇ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਿਆ ਸੀ, ਤਾਂ "ਹਾਂ" ਦਰਜ ਕਰੋ ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦੱਸਦਾ ਹੈ ਕਿ ਉਹ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮਾਂ ਨਾਲ ਰਹਿੰਦਾ/ਰਹਿੰਦੀ ਸੀ। </span>
<span style="color:blue">● ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਮਾਂ ਨਹੀਂ ਹੈ ਅਤੇ ਬੱਚਾ ਨਵਜੰਮਿਆ ਸੀ, ਅਤੇ ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਮਾਂ ਦੇ ਨਾਲ ਰਹਿੰਦਾ ਸੀ, ਤਾਂ ਜਵਾਬ ਸੰਭਾਵਤ ਤੌਰ 'ਤੇ "ਹਾਂ" ਹੋਵੇਗਾ। ਹਾਲਾਂਕਿ, ਇਹ ਹਾਲਾਤਾਂ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ (ਉਦਾਹਰਣ ਵਜੋਂ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਅਤੇ ਮਾਂ ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਨਾਲ ਨਹੀਂ ਸਨ)। ਇਸ ਲਈ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਤੋਂ ਹੋਰ ਸਪੱਸ਼ਟੀਕਰਨ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ। </span>
<span style="color:blue">ਨੋਟ: ਜਦੋਂ ਤੱਕ ਕੋਈ ਖਾਸ ਸਮਾਂ ਸੀਮਾ ਨਾ ਦਿੱਤੀ ਗਈ ਹੋਵੇ, ਸਵਾਲ ਆਮ ਤੌਰ 'ਤੇ "ਮੌਤ ਦਾ ਕਾਰਨ ਬਣਨ ਵਾਲੀ ਬਿਮਾਰੀ ਦੌਰਾਨ" ਦੇ ਸਮੇਂ ਨਾਲ ਸਬੰਧਤ ਹੁੰਦੇ ਹਨ। ਕੁਝ ਸਥਿਤੀਆਂ (ਜਿਵੇਂ ਕਿ ਸੀਓਪੀਡੀ ਵਿੱਚ ਸਾਹ ਲੈਣ ਵਿੱਚ ਮੁਸ਼ਕਲ) ਲੰਬੇ ਸਮੇਂ ਲਈ ਲਗਾਤਾਰ ਮਹਿਸੂਸ ਹੋ ਸਕਦੀਆਂ ਹਨ, ਜੋ ਆਖਰਕਾਰ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣਦੀਆਂ ਹਨ। ਹੋਰ ਸਥਿਤੀਆਂ ਜਾਂ ਬਿਮਾਰੀਆਂ ਦੇ ਲੱਛਣ ਅਤੀਤ ਵਿੱਚ ਦਿਖਾਈ ਦਿੱਤੇ ਹੋ ਸਕਦੇ ਹਨ, ਪਰ ਜੇਕਰ ਵਿਅਕਤੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਇਹਨਾਂ ਲੱਛਣਾਂ ਤੋਂ ਠੀਕ ਹੋ ਗਿਆ ਸੀ, ਤਾਂ ਸੰਭਾਵਨਾ ਹੈ ਕਿ ਉਹ ਮੌਤ ਨਾਲ ਸਬੰਧਤ ਨਹੀਂ ਹਨ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the appropriate answer. In the case of a stillbirth or neonatal death, further clarification from the respondent may be needed before directly selecting an answer.</span>
<span style="color:blue">● If the respondent is the mother and a stillborn baby was born, record "Yes".</span>
<span style="color:blue">● If the respondent is the mother and it was a neonatal death, the answer will likely be "Yes", however it could also be "No" if the respondent reports a situation where she was not together with her newborn.</span>
<span style="color:blue">● If the respondent is not the mother and a stillborn baby was born, record "Yes" if the respondent states that they lived with the deceased person's mother. </span>
<span style="color:blue">● If the respondent is not the mother and the baby was a newborn, and if the respondent lived with the mother, the answer will likely be "Yes". However, this depends on circumstances (for example the respondent and mother were not together with the newborn). Therefore further clarification from the respondent may be needed. </span>
<span style="color:blue">Note: Unless a specific time frame is given, questions generally pertain to the period "during the illness that caused death". Some conditions (such as difficulty breathing in COPD) may be experienced continuously over a long period, eventually leading to death. Symptoms of other conditions or diseases might have appeared in the past, however if the person had recovered from these symptoms prior to death, it is likely they are not related to the death.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਢੁਕਵਾਂ ਜਵਾਬ ਚੁਣੋ। ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣ ਜਾਂ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਮੌਤ ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਸਿੱਧਾ ਜਵਾਬ ਚੁਣਨ ਤੋਂ ਪਹਿਲਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਤੋਂ ਹੋਰ ਸਪੱਸ਼ਟੀਕਰਨ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ।</span>
<span style="color:blue">● ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਮਾਂ ਹੈ ਅਤੇ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਿਆ ਸੀ, ਤਾਂ "ਹਾਂ" ਦਰਜ ਕਰੋ।</span>
<span style="color:blue">● ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਮਾਂ ਹੈ ਅਤੇ ਇਹ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਮੌਤ ਸੀ, ਤਾਂ ਜਵਾਬ ਸੰਭਾਵਤ ਤੌਰ 'ਤੇ "ਹਾਂ" ਹੋਵੇਗਾ, ਪਰ ਇਹ "ਨਹੀਂ" ਵੀ ਹੋ ਸਕਦਾ ਹੈ ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਅਜਿਹੀ ਸਥਿਤੀ ਦੱਸਦਾ ਹੈ ਜਿੱਥੇ ਉਹ ਆਪਣੇ ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਨਾਲ ਨਹੀਂ ਸੀ।</span>
<span style="color:blue">● ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਮਾਂ ਨਹੀਂ ਹੈ ਅਤੇ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਿਆ ਸੀ, ਤਾਂ "ਹਾਂ" ਦਰਜ ਕਰੋ ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦੱਸਦਾ ਹੈ ਕਿ ਉਹ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮਾਂ ਨਾਲ ਰਹਿੰਦਾ/ਰਹਿੰਦੀ ਸੀ। </span>
<span style="color:blue">● ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਮਾਂ ਨਹੀਂ ਹੈ ਅਤੇ ਬੱਚਾ ਨਵਜੰਮਿਆ ਸੀ, ਅਤੇ ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਮਾਂ ਦੇ ਨਾਲ ਰਹਿੰਦਾ ਸੀ, ਤਾਂ ਜਵਾਬ ਸੰਭਾਵਤ ਤੌਰ 'ਤੇ "ਹਾਂ" ਹੋਵੇਗਾ। ਹਾਲਾਂਕਿ, ਇਹ ਹਾਲਾਤਾਂ 'ਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ (ਉਦਾਹਰਣ ਵਜੋਂ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਅਤੇ ਮਾਂ ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਨਾਲ ਨਹੀਂ ਸਨ)। ਇਸ ਲਈ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਤੋਂ ਹੋਰ ਸਪੱਸ਼ਟੀਕਰਨ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ। </span>
<span style="color:blue">ਨੋਟ: ਜਦੋਂ ਤੱਕ ਕੋਈ ਖਾਸ ਸਮਾਂ ਸੀਮਾ ਨਾ ਦਿੱਤੀ ਗਈ ਹੋਵੇ, ਸਵਾਲ ਆਮ ਤੌਰ 'ਤੇ "ਮੌਤ ਦਾ ਕਾਰਨ ਬਣਨ ਵਾਲੀ ਬਿਮਾਰੀ ਦੌਰਾਨ" ਦੇ ਸਮੇਂ ਨਾਲ ਸਬੰਧਤ ਹੁੰਦੇ ਹਨ। ਕੁਝ ਸਥਿਤੀਆਂ (ਜਿਵੇਂ ਕਿ ਫੇਫੜਿਆਂ ਦੀ ਪੁਰਾਣੀ ਬਿਮਾਰੀ (ਸੀ.ਓ.ਪੀ.ਡੀ.) ਵਿੱਚ ਸਾਹ ਲੈਣ ਵਿੱਚ ਮੁਸ਼ਕਲ) ਲੰਬੇ ਸਮੇਂ ਲਈ ਲਗਾਤਾਰ ਮਹਿਸੂਸ ਹੋ ਸਕਦੀਆਂ ਹਨ, ਜੋ ਆਖਰਕਾਰ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣਦੀਆਂ ਹਨ। ਹੋਰ ਸਥਿਤੀਆਂ ਜਾਂ ਬਿਮਾਰੀਆਂ ਦੇ ਲੱਛਣ ਅਤੀਤ ਵਿੱਚ ਦਿਖਾਈ ਦਿੱਤੇ ਹੋ ਸਕਦੇ ਹਨ, ਪਰ ਜੇਕਰ ਵਿਅਕਤੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਇਹਨਾਂ ਲੱਛਣਾਂ ਤੋਂ ਠੀਕ ਹੋ ਗਿਆ ਸੀ, ਤਾਂ ਸੰਭਾਵਨਾ ਹੈ ਕਿ ਉਹ ਮੌਤ ਨਾਲ ਸਬੰਧਤ ਨਹੀਂ ਹਨ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the appropriate answer. In the case of a stillbirth or a newborn child's death, further clarification from the respondent may be needed before selecting a direct answer.</span>
<span style="color:blue">● If the respondent is the mother and a dead baby was born (stillbirth), record "Yes".</span>
<span style="color:blue">● If the respondent is the mother and this was a newborn child's death, the answer will likely be "Yes", but it could also be "No" if the respondent describes a situation where she was not with her newborn child.</span>
<span style="color:blue">● If the respondent is not the mother and a dead baby was born (stillbirth), record "Yes" if the respondent states that he/she lived with the mother of the deceased person. </span>
<span style="color:blue">● If the respondent is not the mother and the child was a newborn, and if the respondent lived with the mother, the answer will likely be "Yes". However, this depends on the circumstances (for example, the respondent and the mother were not with the newborn child). Therefore, further clarification from the respondent may be needed. </span>
<span style="color:blue">Note: Unless a specific time frame is given, questions generally relate to the time "during the illness that led to death". Some conditions (such as difficulty breathing in chronic lung disease (COPD)) may be felt continuously for a long time, which ultimately cause death. Symptoms of other conditions or diseases may have appeared in the past, but if the person had recovered from these symptoms before death, it is likely that they are not related to the death.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Opaque Gurmukhi acronym `'ਸੀਓਪੀਡੀ'` without plain lung-disease explanation (`'ਫੇਫੜਿਆਂ ਦੀ ਪੁਰਾਣੀ ਬਿਮਾਰੀ'`). (BT note: Note 'ਸੀਓਪੀਡੀ' (COPD) is transliterated in Gurmukhi without plain-language expansion here.)

### M218. `question / Id10010a / guidance_hint`
- **Item:** `question / Id10010a / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the age in years of the main VA interviewer here. Once filled in ODK Collect, the answer to the field becomes pre-filled. The field is not associated with cause of death assignment; however, it is useful information to see how the VA system is working. If interviewers do not wish to answer, enter “99”.</span>`
- **Previous Text:** `<span style="color:blue">ਇੱਥੇ ਮੁੱਖ ਵਰਬਲ ਆਟੋਪਸੀ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਦੀ ਉਮਰ ਸਾਲਾਂ ਵਿੱਚ ਦਰਜ ਕਰੋ। ਇੱਕ ਵਾਰ ODK Collect ਵਿੱਚ ਭਰੇ ਜਾਣ ਤੋਂ ਬਾਅਦ, ਇਸ ਖਾਨੇ ਦਾ ਜਵਾਬ ਆਪਣੇ ਆਪ ਪਹਿਲਾਂ ਤੋਂ ਭਰਿਆ ਹੋਇਆ ਆ ਜਾਵੇਗਾ। ਇਹ ਖਾਨਾ ਮੌਤ ਦਾ ਕਾਰਨ ਨਿਰਧਾਰਤ ਕਰਨ ਨਾਲ ਸਬੰਧਤ ਨਹੀਂ ਹੈ; ਪਰ ਇਹ ਦੇਖਣ ਲਈ ਲਾਭਦਾਇਕ ਜਾਣਕਾਰੀ ਹੈ ਕਿ ਵਰਬਲ ਆਟੋਪਸੀ ਸਿਸਟਮ ਕਿਵੇਂ ਕੰਮ ਕਰ ਰਿਹਾ ਹੈ। ਜੇਕਰ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ ਜਵਾਬ ਨਹੀਂ ਦੇਣਾ ਚਾਹੁੰਦਾ, ਤਾਂ “99” ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the age in years of the main Verbal Autopsy interviewer here. Once filled in ODK Collect, the answer for this box will automatically come pre-filled. This box is not related to determining the cause of death; however it is useful information to see how the Verbal Autopsy system is working. If the interviewer does not wish to answer, enter “99”.</span>`
- **Corrected Text:** `<span style="color:blue">ਇੱਥੇ ਮੁੱਖ ਵਰਬਲ ਆਟੋਪਸੀ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਦੀ ਉਮਰ ਸਾਲਾਂ ਵਿੱਚ ਦਰਜ ਕਰੋ। ਇੱਕ ਵਾਰ ਓ.ਡੀ.ਕੇ. ਕਲੈਕਟ ਵਿੱਚ ਭਰੇ ਜਾਣ ਤੋਂ ਬਾਅਦ, ਇਸ ਖਾਨੇ ਦਾ ਜਵਾਬ ਆਪਣੇ ਆਪ ਪਹਿਲਾਂ ਤੋਂ ਭਰਿਆ ਹੋਇਆ ਆ ਜਾਵੇਗਾ। ਇਹ ਖਾਨਾ ਮੌਤ ਦਾ ਕਾਰਨ ਨਿਰਧਾਰਤ ਕਰਨ ਨਾਲ ਸਬੰਧਤ ਨਹੀਂ ਹੈ; ਪਰ ਇਹ ਦੇਖਣ ਲਈ ਲਾਭਦਾਇਕ ਜਾਣਕਾਰੀ ਹੈ ਕਿ ਵਰਬਲ ਆਟੋਪਸੀ ਸਿਸਟਮ ਕਿਵੇਂ ਕੰਮ ਕਰ ਰਿਹਾ ਹੈ। ਜੇਕਰ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ ਜਵਾਬ ਨਹੀਂ ਦੇਣਾ ਚਾਹੁੰਦਾ, ਤਾਂ “99” ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the age of the main verbal autopsy interviewer here in years. Once filled in ODK Collect, the answer in this field/box will automatically come pre-filled. This field/box is not related to determining the cause of death; however, it is useful information to see how the verbal autopsy system is working. If the interviewer does not wish to answer, enter “99”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ODK, Collect` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script.

### M219. `question / Id10010b / guidance_hint`
- **Item:** `question / Id10010b / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the sex of the main VA interviewer as female, male or ambiguous/intersex. Once filled in ODK Collect, the answer to the field becomes pre-filled.</span>`
- **Previous Text:** `<span style="color:blue">ਮੁੱਖ ਵਰਬਲ ਆਟੋਪਸੀ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਦਾ ਲਿੰਗ ਔਰਤ, ਮਰਦ ਜਾਂ ਅਸਪਸ਼ਟ/ਇੰਟਰਸੈਕਸ ਵਜੋਂ ਦਰਜ ਕਰੋ। ਇੱਕ ਵਾਰ ODK Collect ਵਿੱਚ ਭਰੇ ਜਾਣ ਤੋਂ ਬਾਅਦ, ਇਸ ਖਾਨੇ ਦਾ ਜਵਾਬ ਆਪਣੇ ਆਪ ਪਹਿਲਾਂ ਤੋਂ ਭਰਿਆ ਹੋਇਆ ਆ ਜਾਵੇਗਾ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record the sex of the main Verbal Autopsy interviewer as female, male, or ambiguous/intersex. Once filled in ODK Collect, the answer for this box will automatically come pre-filled.</span>`
- **Corrected Text:** `<span style="color:blue">ਮੁੱਖ ਵਰਬਲ ਆਟੋਪਸੀ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਦਾ ਲਿੰਗ ਔਰਤ, ਮਰਦ ਜਾਂ ਅਸਪਸ਼ਟ ਲਿੰਗ (ਜਨਮ ਤੋਂ ਲਿੰਗ ਭੇਦ ਸਪੱਸ਼ਟ ਨਹੀਂ) ਵਜੋਂ ਦਰਜ ਕਰੋ। ਇੱਕ ਵਾਰ ਓ.ਡੀ.ਕੇ. ਕਲੈਕਟ ਵਿੱਚ ਭਰੇ ਜਾਣ ਤੋਂ ਬਾਅਦ, ਇਸ ਖਾਨੇ ਦਾ ਜਵਾਬ ਆਪਣੇ ਆਪ ਪਹਿਲਾਂ ਤੋਂ ਭਰਿਆ ਹੋਇਆ ਆ ਜਾਵੇਗਾ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record the sex of the main verbal autopsy interviewer as female, male, or unclear/undetermined sex (sex distinction not clear from birth). Once filled in ODK Collect, the answer in this field/box will automatically come pre-filled.</span>`
- **Clinical / Verbal Autopsy Rationale:** Opaque bare phonetic transliteration `'ਅਸਪਸ਼ਟ/ਇੰਟਰਸੈਕਸ'` without plain Punjabi biological-sex phrasing. Retains raw English/Latin token(s) `ODK, Collect` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Transliterated 'ਇੰਟਰਸੈਕਸ' (intersex) used.)

### M220. `question / Id10010c / guidance_hint`
- **Item:** `question / Id10010c / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record a unique identifier code for the main VA interviewer. The interviewer ID can have numbers and letters. The kinds of IDs used for VA interviewers varies by sites. The project office should maintain a listing of the interviewer names and unique identifier codes.Once filled in ODK Collect, the answer to the field becomes pre-filled. Enter “NA” if ID of interviewer is not available.</span>`
- **Previous Text:** `<span style="color:blue">ਮੁੱਖ ਵਰਬਲ ਆਟੋਪਸੀ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਲਈ ਇੱਕ ਵਿਲੱਖਣ ਪਛਾਣ ਕੋਡ (ਆਈਡੀ) ਦਰਜ ਕਰੋ। ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਦੀ ਆਈਡੀ ਵਿੱਚ ਨੰਬਰ ਅਤੇ ਅੱਖਰ ਹੋ ਸਕਦੇ ਹਨ। ਵਰਬਲ ਆਟੋਪਸੀ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਿਆਂ ਲਈ ਵਰਤੀਆਂ ਜਾਣ ਵਾਲੀਆਂ ਆਈਡੀਆਂ ਦੀਆਂ ਕਿਸਮਾਂ ਵੱਖ-ਵੱਖ ਥਾਵਾਂ 'ਤੇ ਵੱਖ-ਵੱਖ ਹੁੰਦੀਆਂ ਹਨ। ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਨੂੰ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਿਆਂ ਦੇ ਨਾਵਾਂ ਅਤੇ ਵਿਲੱਖਣ ਪਛਾਣ ਕੋਡਾਂ ਦੀ ਸੂਚੀ ਬਣਾ ਕੇ ਰੱਖਣੀ ਚਾਹੀਦੀ ਹੈ। ਇੱਕ ਵਾਰ ODK Collect ਵਿੱਚ ਭਰੇ ਜਾਣ ਤੋਂ ਬਾਅਦ, ਇਸ ਖਾਨੇ ਦਾ ਜਵਾਬ ਆਪਣੇ ਆਪ ਪਹਿਲਾਂ ਤੋਂ ਭਰਿਆ ਹੋਇਆ ਆ ਜਾਵੇਗਾ। ਜੇਕਰ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਦੀ ਆਈਡੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਤਾਂ “NA” ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter a unique identification code (ID) for the main Verbal Autopsy interviewer. The interviewer's ID may contain numbers and letters. The types of IDs used for Verbal Autopsy interviewers vary across different sites. The project office should maintain a list of interviewers' names and unique identification codes. Once filled in ODK Collect, the answer for this box will automatically come pre-filled. If the interviewer's ID is not available enter “NA”.</span>`
- **Corrected Text:** `<span style="color:blue">ਮੁੱਖ ਵਰਬਲ ਆਟੋਪਸੀ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਲਈ ਇੱਕ ਵਿਲੱਖਣ ਪਛਾਣ ਕੋਡ (ਆਈਡੀ) ਦਰਜ ਕਰੋ। ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਦੀ ਆਈਡੀ ਵਿੱਚ ਨੰਬਰ ਅਤੇ ਅੱਖਰ ਹੋ ਸਕਦੇ ਹਨ। ਵਰਬਲ ਆਟੋਪਸੀ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਿਆਂ ਲਈ ਵਰਤੀਆਂ ਜਾਣ ਵਾਲੀਆਂ ਆਈਡੀਆਂ ਦੀਆਂ ਕਿਸਮਾਂ ਵੱਖ-ਵੱਖ ਥਾਵਾਂ 'ਤੇ ਵੱਖ-ਵੱਖ ਹੁੰਦੀਆਂ ਹਨ। ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਨੂੰ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਿਆਂ ਦੇ ਨਾਵਾਂ ਅਤੇ ਵਿਲੱਖਣ ਪਛਾਣ ਕੋਡਾਂ ਦੀ ਸੂਚੀ ਬਣਾ ਕੇ ਰੱਖਣੀ ਚਾਹੀਦੀ ਹੈ। ਇੱਕ ਵਾਰ ਓ.ਡੀ.ਕੇ. ਕਲੈਕਟ ਵਿੱਚ ਭਰੇ ਜਾਣ ਤੋਂ ਬਾਅਦ, ਇਸ ਖਾਨੇ ਦਾ ਜਵਾਬ ਆਪਣੇ ਆਪ ਪਹਿਲਾਂ ਤੋਂ ਭਰਿਆ ਹੋਇਆ ਆ ਜਾਵੇਗਾ। ਜੇਕਰ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਦੀ ਆਈਡੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਤਾਂ “NA” ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter a unique identification code (ID) for the main verbal autopsy interviewer. The interviewer's ID may contain numbers and letters. The types of IDs used for verbal autopsy interviewers vary across different places. The project office should maintain a list of interviewers' names and unique identification codes. Once filled in ODK Collect, the answer in this field/box will automatically come pre-filled. If the interviewer's ID is not available, enter “NA”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ODK, Collect` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script.

### M221. `question / Id10010 / guidance_hint`
- **Item:** `question / Id10010 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the name of the main VA interviewer here. The project office may add a list of interviewer names or recommend a standard format for reporting names (e.g. first name,surname).</span>`
- **Previous Text:** `<span style="color:blue">ਇੱਥੇ ਮੁੱਖ ਵੀਏ (VA) ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਦਾ ਨਾਮ ਦਰਜ ਕਰੋ। ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਿਆਂ ਦੇ ਨਾਵਾਂ ਦੀ ਸੂਚੀ ਜੋੜ ਸਕਦਾ ਹੈ ਜਾਂ ਨਾਮ ਦਰਜ ਕਰਨ ਲਈ ਇੱਕ ਮਿਆਰੀ ਫਾਰਮੈਟ (ਜਿਵੇਂ ਕਿ ਪਹਿਲਾ ਨਾਮ, ਉਪਨਾਮ) ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰ ਸਕਦਾ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the name of the main VA (VA) interviewer here. The project office may add a list of interviewers' names or recommend a standard format for entering names (such as first name, surname).</span>`
- **Corrected Text:** `<span style="color:blue">ਇੱਥੇ ਮੁੱਖ ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਦਾ ਨਾਮ ਦਰਜ ਕਰੋ। ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਿਆਂ ਦੇ ਨਾਵਾਂ ਦੀ ਸੂਚੀ ਜੋੜ ਸਕਦਾ ਹੈ ਜਾਂ ਨਾਮ ਦਰਜ ਕਰਨ ਲਈ ਇੱਕ ਮਿਆਰੀ ਫਾਰਮੈਟ (ਜਿਵੇਂ ਕਿ ਪਹਿਲਾ ਨਾਮ, ਉਪਨਾਮ) ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕਰ ਸਕਦਾ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the name of the main verbal autopsy (VA) interviewer here. The project office may attach/add a list of interviewers' names or recommend a standard format for entering the name (such as first name, surname).</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Parenthetical Latin '(VA)' retained.)

### M222. `question / Id10019 / guidance_hint`
- **Item:** `question / Id10019 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Verify the biological sex of the deceased in the paperwork/electronic list on the assigned verbal autopsy case with what is reported by the respondent. If it is inconsistent, report this to the supervisor. Make sure you select the correct response box. If you select the wrong box, the cause of death could be incorrect. If the biological sex is not typically male or female, select “ambiguous genitalia/intersex”. This selection may be the appropriate choice if the baby had a rare condition in which an infant's external genitals do not appear to be clearly either male or female. In such cases, the genitals may not be well-formed, or the baby may have characteristics of both sexes.</span>`
- **Previous Text:** `<span style="color:blue">ਸੌਂਪੇ ਗਏ ਵਰਬਲ ਆਟੋਪਸੀ ਕੇਸ ਦੇ ਕਾਗਜ਼ੀ ਦਸਤਾਵੇਜ਼ਾਂ/ਇਲੈਕਟ੍ਰਾਨਿਕ ਸੂਚੀ ਵਿੱਚ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਜੈਵਿਕ ਲਿੰਗ ਦੀ ਪੁਸ਼ਟੀ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵੱਲੋਂ ਦੱਸੇ ਗਏ ਲਿੰਗ ਨਾਲ ਕਰੋ। ਜੇਕਰ ਇਸ ਵਿੱਚ ਕੋਈ ਫ਼ਰਕ ਹੈ, ਤਾਂ ਇਸਦੀ ਰਿਪੋਰਟ ਸੁਪਰਵਾਈਜ਼ਰ ਨੂੰ ਕਰੋ। ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਸੀਂ ਸਹੀ ਜਵਾਬ ਵਾਲਾ ਬਾਕਸ ਚੁਣਦੇ ਹੋ। ਜੇਕਰ ਤੁਸੀਂ ਗ਼ਲਤ ਬਾਕਸ ਚੁਣਦੇ ਹੋ, ਤਾਂ ਮੌਤ ਦਾ ਕਾਰਨ ਗ਼ਲਤ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਜੈਵਿਕ ਲਿੰਗ ਆਮ ਤੌਰ 'ਤੇ ਮਰਦ ਜਾਂ ਔਰਤ ਵਾਲਾ ਨਹੀਂ ਹੈ, ਤਾਂ “ਅਸਪਸ਼ਟ ਗੁਪਤ ਅੰਗ/ਇੰਟਰਸੈਕਸ (ambiguous genitalia/intersex)” ਚੁਣੋ। ਇਹ ਚੋਣ ਉਦੋਂ ਢੁਕਵੀਂ ਹੋ ਸਕਦੀ ਹੈ ਜੇਕਰ ਬੱਚੇ ਨੂੰ ਕੋਈ ਦੁਰਲੱਭ ਸਥਿਤੀ ਸੀ ਜਿਸ ਵਿੱਚ ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਬਾਹਰੀ ਗੁਪਤ ਅੰਗ ਸਪੱਸ਼ਟ ਤੌਰ 'ਤੇ ਮਰਦ ਜਾਂ ਔਰਤ ਦੇ ਨਹੀਂ ਜਾਪਦੇ। ਅਜਿਹੇ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਗੁਪਤ ਅੰਗ ਪੂਰੀ ਤਰ੍ਹਾਂ ਵਿਕਸਿਤ ਨਹੀਂ ਹੋ ਸਕਦੇ, ਜਾਂ ਬੱਚੇ ਵਿੱਚ ਦੋਵਾਂ ਲਿੰਗਾਂ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Verify the deceased person's biological sex in the paper documents/electronic list of the assigned Verbal Autopsy case against the sex stated by the respondent. If there is any discrepancy, report this to the supervisor. Ensure you select the right answer box. If you select the wrong box, the cause of death may be wrong. If biological sex is not normally male or female, select “Ambiguous genitalia/intersex (ambiguous genitalia/intersex)”. This choice may be appropriate if the child had a rare condition in which the newborn's external genitalia do not clearly appear male or female. In such cases, the genitalia might not be fully developed, or the child might have characteristics of both sexes.</span>`
- **Corrected Text:** `<span style="color:blue">ਸੌਂਪੇ ਗਏ ਵਰਬਲ ਆਟੋਪਸੀ ਕੇਸ ਦੇ ਕਾਗਜ਼ੀ ਦਸਤਾਵੇਜ਼ਾਂ/ਇਲੈਕਟ੍ਰਾਨਿਕ ਸੂਚੀ ਵਿੱਚ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਜੈਵਿਕ ਲਿੰਗ ਦੀ ਪੁਸ਼ਟੀ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵੱਲੋਂ ਦੱਸੇ ਗਏ ਲਿੰਗ ਨਾਲ ਕਰੋ। ਜੇਕਰ ਇਸ ਵਿੱਚ ਕੋਈ ਫ਼ਰਕ ਹੈ, ਤਾਂ ਇਸਦੀ ਰਿਪੋਰਟ ਸੁਪਰਵਾਈਜ਼ਰ ਨੂੰ ਕਰੋ। ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਤੁਸੀਂ ਸਹੀ ਜਵਾਬ ਵਾਲਾ ਬਾਕਸ ਚੁਣਦੇ ਹੋ। ਜੇਕਰ ਤੁਸੀਂ ਗ਼ਲਤ ਬਾਕਸ ਚੁਣਦੇ ਹੋ, ਤਾਂ ਮੌਤ ਦਾ ਕਾਰਨ ਗ਼ਲਤ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਜੈਵਿਕ ਲਿੰਗ ਆਮ ਤੌਰ 'ਤੇ ਮਰਦ ਜਾਂ ਔਰਤ ਵਾਲਾ ਨਹੀਂ ਹੈ, ਤਾਂ “ਅਸਪਸ਼ਟ ਲਿੰਗ (ਜਨਮ ਤੋਂ ਲਿੰਗ ਭੇਦ ਸਪੱਸ਼ਟ ਨਹੀਂ)” ਚੁਣੋ। ਇਹ ਚੋਣ ਉਦੋਂ ਢੁਕਵੀਂ ਹੋ ਸਕਦੀ ਹੈ ਜੇਕਰ ਬੱਚੇ ਨੂੰ ਕੋਈ ਦੁਰਲੱਭ ਸਥਿਤੀ ਸੀ ਜਿਸ ਵਿੱਚ ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਬਾਹਰੀ ਗੁਪਤ ਅੰਗ ਸਪੱਸ਼ਟ ਤੌਰ 'ਤੇ ਮਰਦ ਜਾਂ ਔਰਤ ਦੇ ਨਹੀਂ ਜਾਪਦੇ। ਅਜਿਹੇ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਗੁਪਤ ਅੰਗ ਪੂਰੀ ਤਰ੍ਹਾਂ ਵਿਕਸਿਤ ਨਹੀਂ ਹੋ ਸਕਦੇ, ਜਾਂ ਬੱਚੇ ਵਿੱਚ ਦੋਵਾਂ ਲਿੰਗਾਂ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Verify the biological sex of the deceased person in the paper documents/electronic list of the assigned verbal autopsy case with the sex stated by the respondent. If there is any difference in this, report it to the supervisor. Make sure that you select the box with the correct answer. If you select the wrong box, the cause of death could be wrong. If the biological sex is not typically male or female, select “Unclear/undetermined sex (sex distinction not clear from birth)”. This choice may be appropriate if the child had a rare condition in which the newborn baby's external private parts (genitalia) do not clearly appear to be male or female. In such cases, the private parts may not be fully developed, or the child may have characteristics of both sexes.</span>`
- **Clinical / Verbal Autopsy Rationale:** Opaque transliteration `'ਇੰਟਰਸੈਕਸ'` + raw English `'(ambiguous genitalia/intersex)'` + mismatch with `select_2/undetermined` label. Retains raw English/Latin token(s) `ambiguous, genitalia/intersex` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Parenthetical English '(ambiguous genitalia/intersex)' and transliterated 'ਇੰਟਰਸੈਕਸ' retained.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M223. `question / Id10020 / guidance_hint`
- **Item:** `question / Id10020 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If you do not know the full date of birth, select the option “NO”; you will then skip the next question on date of birth (Id10021) to specify the date – and jump to the question on knowing the date of death (Id10022). This happens automatically in ODK. In some cases, particularly for elderly adults, the use of community calendars of significant historical events may facilitate the approximation of a year of birth.If the response is “YES”, complete the date of birth</span>`
- **Previous Text:** `<span style="color:blue">ਜੇਕਰ ਤੁਹਾਨੂੰ ਜਨਮ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਨਹੀਂ ਪਤਾ ਹੈ, ਤਾਂ “ਨਹੀਂ” ਵਿਕਲਪ ਚੁਣੋ; ਫਿਰ ਤੁਸੀਂ ਤਾਰੀਖ਼ ਦਰਜ ਕਰਨ ਵਾਲੇ ਜਨਮ ਦੀ ਤਾਰੀਖ਼ ਦੇ ਅਗਲੇ ਸਵਾਲ (Id10021) ਨੂੰ ਛੱਡ ਦੇਵੋਗੇ – ਅਤੇ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਜਾਣਨ ਵਾਲੇ ਸਵਾਲ (Id10022) 'ਤੇ ਚਲੇ ਜਾਓਗੇ। ODK ਵਿੱਚ ਇਹ ਆਪਣੇ ਆਪ ਹੁੰਦਾ ਹੈ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਖ਼ਾਸ ਕਰਕੇ ਬਜ਼ੁਰਗਾਂ ਲਈ, ਮਹੱਤਵਪੂਰਨ ਇਤਿਹਾਸਕ ਘਟਨਾਵਾਂ ਦੇ ਭਾਈਚਾਰਕ ਕੈਲੰਡਰ ਦੀ ਵਰਤੋਂ ਨਾਲ ਜਨਮ ਦੇ ਸਾਲ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਉਣ ਵਿੱਚ ਮਦਦ ਮਿਲ ਸਕਦੀ ਹੈ। ਜੇਕਰ ਜਵਾਬ “ਹਾਂ” ਹੈ, ਤਾਂ ਜਨਮ ਦੀ ਤਾਰੀਖ਼ ਪੂਰੀ ਕਰੋ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If you do not know the complete date of birth, select the “No” option; then you will skip the next date of birth question where the date is entered (Id10021) – and move to the question about knowing the date of death (Id10022). In ODK this happens automatically. In some cases, especially for elderly people, using a community calendar of important historical events may help estimate the year of birth. If the answer is “Yes”, complete the date of birth</span>`
- **Corrected Text:** `<span style="color:blue">ਜੇਕਰ ਤੁਹਾਨੂੰ ਜਨਮ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਨਹੀਂ ਪਤਾ ਹੈ, ਤਾਂ “ਨਹੀਂ” ਵਿਕਲਪ ਚੁਣੋ; ਫਿਰ ਤੁਸੀਂ ਤਾਰੀਖ਼ ਦਰਜ ਕਰਨ ਵਾਲੇ ਜਨਮ ਦੀ ਤਾਰੀਖ਼ ਦੇ ਅਗਲੇ ਸਵਾਲ (Id10021) ਨੂੰ ਛੱਡ ਦੇਵੋਗੇ – ਅਤੇ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਜਾਣਨ ਵਾਲੇ ਸਵਾਲ (Id10022) 'ਤੇ ਚਲੇ ਜਾਓਗੇ। ਓ.ਡੀ.ਕੇ. ਵਿੱਚ ਇਹ ਆਪਣੇ ਆਪ ਹੁੰਦਾ ਹੈ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਖ਼ਾਸ ਕਰਕੇ ਬਜ਼ੁਰਗਾਂ ਲਈ, ਮਹੱਤਵਪੂਰਨ ਇਤਿਹਾਸਕ ਘਟਨਾਵਾਂ ਦੇ ਭਾਈਚਾਰਕ ਕੈਲੰਡਰ ਦੀ ਵਰਤੋਂ ਨਾਲ ਜਨਮ ਦੇ ਸਾਲ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਉਣ ਵਿੱਚ ਮਦਦ ਮਿਲ ਸਕਦੀ ਹੈ। ਜੇਕਰ ਜਵਾਬ “ਹਾਂ” ਹੈ, ਤਾਂ ਜਨਮ ਦੀ ਤਾਰੀਖ਼ ਪੂਰੀ ਕਰੋ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If you do not know the full date of birth, select the “No” option; then you will skip the next date-of-birth question for entering the date (Id10021) – and move on to the question asking whether the date of death is known (Id10022). In ODK this happens automatically. In some cases, especially for elderly people, using a community calendar of important historical events can help in estimating the year of birth. If the answer is “Yes”, complete the date of birth</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ODK` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script.

### M224. `question / Id10021 / guidance_hint`
- **Item:** `question / Id10021 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the date of birth. The format for date is in day, month, year (dd/mm/yyyy). This will be a calendar format for ODK.</span>`
- **Previous Text:** `<span style="color:blue">ਜਨਮ ਦੀ ਤਾਰੀਖ਼ ਦਰਜ ਕਰੋ। ਤਾਰੀਖ਼ ਦਾ ਫਾਰਮੈਟ ਦਿਨ, ਮਹੀਨਾ, ਸਾਲ (dd/mm/yyyy) ਵਿੱਚ ਹੈ। ODK ਲਈ ਇਹ ਇੱਕ ਕੈਲੰਡਰ ਫਾਰਮੈਟ ਹੋਵੇਗਾ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the date of birth. The date format is in day, month, year (dd/mm/yyyy). For ODK this will be a calendar format.</span>`
- **Corrected Text:** `<span style="color:blue">ਜਨਮ ਦੀ ਤਾਰੀਖ਼ ਦਰਜ ਕਰੋ। ਤਾਰੀਖ਼ ਦਾ ਫਾਰਮੈਟ ਦਿਨ, ਮਹੀਨਾ, ਸਾਲ (ਦਿਨ/ਮਹੀਨਾ/ਸਾਲ) ਵਿੱਚ ਹੈ। ਓ.ਡੀ.ਕੇ. ਲਈ ਇਹ ਇੱਕ ਕੈਲੰਡਰ ਫਾਰਮੈਟ ਹੋਵੇਗਾ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the date of birth. The date format is in day, month, year (day/month/year). For ODK this will be a calendar format.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `dd/mm/yyyy, ODK` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script.

### M225. `question / Id10022 / guidance_hint`
- **Item:** `question / Id10022 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The list of deaths in the paperwork on the assigned verbal autopsy case should have this information, but the question should also be asked of respondents. NOTE: For ODK you will need to have the full date of death to enter it. If you do not have the full date of death you should select “NO”. Then in ODK, you will be asked an additional question about the year of death. Fill in the year of death in four digits. For the paper version of the questionnaire, if they are unsure of the date enter the year of death if known. </span>`
- **Previous Text:** `<span style="color:blue">ਸੌਂਪੇ ਗਏ ਵਰਬਲ ਆਟੋਪਸੀ ਕੇਸ ਦੇ ਕਾਗਜ਼ੀ ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਮੌਤਾਂ ਦੀ ਸੂਚੀ ਵਿੱਚ ਇਹ ਜਾਣਕਾਰੀ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ, ਪਰ ਇਹ ਸਵਾਲ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਵੀ ਪੁੱਛਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਨੋਟ: ODK ਵਿੱਚ ਦਰਜ ਕਰਨ ਲਈ ਤੁਹਾਡੇ ਕੋਲ ਮੌਤ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ। ਜੇਕਰ ਤੁਹਾਡੇ ਕੋਲ ਮੌਤ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਨਹੀਂ ਹੈ ਤਾਂ ਤੁਹਾਨੂੰ “ਨਹੀਂ” ਚੁਣਨਾ ਚਾਹੀਦਾ ਹੈ। ਫਿਰ ODK ਵਿੱਚ, ਤੁਹਾਨੂੰ ਮੌਤ ਦੇ ਸਾਲ ਬਾਰੇ ਇੱਕ ਵਾਧੂ ਸਵਾਲ ਪੁੱਛਿਆ ਜਾਵੇਗਾ। ਮੌਤ ਦਾ ਸਾਲ ਚਾਰ ਅੰਕਾਂ ਵਿੱਚ ਭਰੋ। ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਕਾਗਜ਼ੀ ਰੂਪ ਲਈ, ਜੇਕਰ ਉਨ੍ਹਾਂ ਨੂੰ ਤਾਰੀਖ਼ ਬਾਰੇ ਪੱਕਾ ਪਤਾ ਨਹੀਂ ਹੈ ਪਰ ਸਾਲ ਪਤਾ ਹੈ ਤਾਂ ਮੌਤ ਦਾ ਸਾਲ ਦਰਜ ਕਰੋ। </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This information should be in the list of deaths in the paper documents of the assigned Verbal Autopsy case, however this question must also be asked to the respondent. Note: To enter in ODK you must have the complete date of death. If you do not have the complete date of death you must select “No”. Then in ODK, you will be asked an additional question about the year of death. Fill in the year of death in four digits. For the paper version of the questionnaire, if they are not sure of the exact date but know the year, enter the year of death. </span>`
- **Corrected Text:** `<span style="color:blue">ਸੌਂਪੇ ਗਏ ਵਰਬਲ ਆਟੋਪਸੀ ਕੇਸ ਦੇ ਕਾਗਜ਼ੀ ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਮੌਤਾਂ ਦੀ ਸੂਚੀ ਵਿੱਚ ਇਹ ਜਾਣਕਾਰੀ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ, ਪਰ ਇਹ ਸਵਾਲ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਵੀ ਪੁੱਛਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਨੋਟ: ਓ.ਡੀ.ਕੇ. ਵਿੱਚ ਦਰਜ ਕਰਨ ਲਈ ਤੁਹਾਡੇ ਕੋਲ ਮੌਤ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ। ਜੇਕਰ ਤੁਹਾਡੇ ਕੋਲ ਮੌਤ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਨਹੀਂ ਹੈ ਤਾਂ ਤੁਹਾਨੂੰ “ਨਹੀਂ” ਚੁਣਨਾ ਚਾਹੀਦਾ ਹੈ। ਫਿਰ ਓ.ਡੀ.ਕੇ. ਵਿੱਚ, ਤੁਹਾਨੂੰ ਮੌਤ ਦੇ ਸਾਲ ਬਾਰੇ ਇੱਕ ਵਾਧੂ ਸਵਾਲ ਪੁੱਛਿਆ ਜਾਵੇਗਾ। ਮੌਤ ਦਾ ਸਾਲ ਚਾਰ ਅੰਕਾਂ ਵਿੱਚ ਭਰੋ। ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਕਾਗਜ਼ੀ ਰੂਪ ਲਈ, ਜੇਕਰ ਉਨ੍ਹਾਂ ਨੂੰ ਤਾਰੀਖ਼ ਬਾਰੇ ਪੱਕਾ ਪਤਾ ਨਹੀਂ ਹੈ ਪਰ ਸਾਲ ਪਤਾ ਹੈ ਤਾਂ ਮੌਤ ਦਾ ਸਾਲ ਦਰਜ ਕਰੋ। </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This information should be in the list of deaths in the paper documents of the assigned verbal autopsy case, but this question should also be asked to the respondent. Note: To enter in ODK you must have the full date of death. If you do not have the full date of death then you should select “No”. Then in ODK, you will be asked an additional question about the year of death. Fill in the year of death in four digits. For the paper version of the questionnaire, if they are not sure about the date but know the year, enter the year of death. </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ODK` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script.

### M226. `question / Id10023_a / guidance_hint`
- **Item:** `question / Id10023_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The death information from the paperwork on the assigned verbal autopsy should have this information. You should still ask the respondent and then record their response for the date of death using the day/month/year (dd/mm/yyyy) format. This will be a calendar format for ODK, so you will need to put in the full date. For the paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, record the year of death. If the deceased was a stillborn baby, enter the date of delivery as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate, child or adult. Therefore, be very careful in completing the date of birth and date of death. If you make a mistake in the date of birth or death you will fill in a wrong questionnaire. </span>`
- **Previous Text:** `<span style="color:blue">ਸੌਂਪੀ ਗਈ ਵਰਬਲ ਆਟੋਪਸੀ ਦੇ ਕਾਗ਼ਜ਼ੀ ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਮੌਤ ਦੀ ਜਾਣਕਾਰੀ ਵਿੱਚ ਇਹ ਵੇਰਵਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਫਿਰ ਵੀ ਤੁਹਾਨੂੰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਪੁੱਛਣਾ ਚਾਹੀਦਾ ਹੈ ਅਤੇ ਦਿਨ/ਮਹੀਨਾ/ਸਾਲ (dd/mm/yyyy) ਫਾਰਮੈਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਲਈ ਉਨ੍ਹਾਂ ਦਾ ਜਵਾਬ ਦਰਜ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ। ODK ਲਈ ਇਹ ਕੈਲੰਡਰ ਫਾਰਮੈਟ ਹੋਵੇਗਾ, ਇਸ ਲਈ ਤੁਹਾਨੂੰ ਪੂਰੀ ਤਾਰੀਖ਼ ਦਰਜ ਕਰਨੀ ਪਵੇਗੀ। ਕਾਗ਼ਜ਼ੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਲਈ, ਤੁਸੀਂ ਦਿੱਤੇ ਗਏ ਖਾਨਿਆਂ ਨੂੰ ਭਰੋਗੇ। ਜੇਕਰ ਉਹ ਪੱਕੀ ਤਾਰੀਖ਼ ਬਾਰੇ ਯਕੀਨੀ ਨਹੀਂ ਹਨ, ਤਾਂ ਮੌਤ ਦਾ ਸਾਲ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਮ੍ਰਿਤਕ ਜੰਮਿਆ ਬੱਚਾ (ਸਟਿਲਬੌਰਨ) ਸੀ, ਤਾਂ ਜਣੇਪੇ ਦੀ ਤਾਰੀਖ਼ ਨੂੰ ਹੀ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਵਜੋਂ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਤੁਸੀਂ ਜਨਮ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਅਤੇ ਮੌਤ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਦਰਜ ਕੀਤੀ ਹੈ, ਤਾਂ ਇਲੈਕਟ੍ਰਾਨਿਕ ਡਿਵਾਈਸ ਤਿੰਨ ਉਮਰ ਸਮੂਹਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਇੱਕ ਦੇ ਅਨੁਸਾਰ ਆਪਣੇ ਆਪ ਪ੍ਰਸ਼ਨਾਵਲੀ ਚੁਣ ਲਵੇਗੀ: ਨਵਜੰਮਿਆ ਬੱਚਾ, ਬੱਚਾ ਜਾਂ ਬਾਲਗ। ਇਸ ਲਈ, ਜਨਮ ਦੀ ਤਾਰੀਖ਼ ਅਤੇ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਭਰਨ ਵਿੱਚ ਬਹੁਤ ਸਾਵਧਾਨ ਰਹੋ। ਜੇਕਰ ਤੁਸੀਂ ਜਨਮ ਜਾਂ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਵਿੱਚ ਕੋਈ ਗਲਤੀ ਕਰਦੇ ਹੋ ਤਾਂ ਤੁਸੀਂ ਗਲਤ ਪ੍ਰਸ਼ਨਾਵਲੀ ਭਰੋਗੇ। </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This detail should be in the death information in the paper documents of the assigned Verbal Autopsy. Even so, you must ask the respondent and record their answer for date of death using the day/month/year (dd/mm/yyyy) format. For ODK this will be a calendar format, so you will have to enter the full date. For a paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, enter the year of death. If the deceased person was a stillborn baby (stillborn), enter the date of delivery itself as the date of death. If you have entered the complete date of birth and complete date of death, the electronic device will automatically select the questionnaire according to one of the three age groups: neonate, child, or adult. Therefore, be very careful in filling the date of birth and date of death. If you make any mistake in the date of birth or death you will fill out the wrong questionnaire. </span>`
- **Corrected Text:** `<span style="color:blue">ਸੌਂਪੀ ਗਈ ਵਰਬਲ ਆਟੋਪਸੀ ਦੇ ਕਾਗ਼ਜ਼ੀ ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਮੌਤ ਦੀ ਜਾਣਕਾਰੀ ਵਿੱਚ ਇਹ ਵੇਰਵਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਫਿਰ ਵੀ ਤੁਹਾਨੂੰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਪੁੱਛਣਾ ਚਾਹੀਦਾ ਹੈ ਅਤੇ ਦਿਨ/ਮਹੀਨਾ/ਸਾਲ (ਦਿਨ/ਮਹੀਨਾ/ਸਾਲ) ਫਾਰਮੈਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਲਈ ਉਨ੍ਹਾਂ ਦਾ ਜਵਾਬ ਦਰਜ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ। ਓ.ਡੀ.ਕੇ. ਲਈ ਇਹ ਕੈਲੰਡਰ ਫਾਰਮੈਟ ਹੋਵੇਗਾ, ਇਸ ਲਈ ਤੁਹਾਨੂੰ ਪੂਰੀ ਤਾਰੀਖ਼ ਦਰਜ ਕਰਨੀ ਪਵੇਗੀ। ਕਾਗ਼ਜ਼ੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਲਈ, ਤੁਸੀਂ ਦਿੱਤੇ ਗਏ ਖਾਨਿਆਂ ਨੂੰ ਭਰੋਗੇ। ਜੇਕਰ ਉਹ ਪੱਕੀ ਤਾਰੀਖ਼ ਬਾਰੇ ਯਕੀਨੀ ਨਹੀਂ ਹਨ, ਤਾਂ ਮੌਤ ਦਾ ਸਾਲ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਮ੍ਰਿਤਕ ਜੰਮਿਆ ਬੱਚਾ (ਸਟਿਲਬੌਰਨ) ਸੀ, ਤਾਂ ਜਣੇਪੇ ਦੀ ਤਾਰੀਖ਼ ਨੂੰ ਹੀ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਵਜੋਂ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਤੁਸੀਂ ਜਨਮ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਅਤੇ ਮੌਤ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਦਰਜ ਕੀਤੀ ਹੈ, ਤਾਂ ਇਲੈਕਟ੍ਰਾਨਿਕ ਡਿਵਾਈਸ ਤਿੰਨ ਉਮਰ ਸਮੂਹਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਇੱਕ ਦੇ ਅਨੁਸਾਰ ਆਪਣੇ ਆਪ ਪ੍ਰਸ਼ਨਾਵਲੀ ਚੁਣ ਲਵੇਗੀ: ਨਵਜੰਮਿਆ ਬੱਚਾ, ਬੱਚਾ ਜਾਂ ਬਾਲਗ। ਇਸ ਲਈ, ਜਨਮ ਦੀ ਤਾਰੀਖ਼ ਅਤੇ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਭਰਨ ਵਿੱਚ ਬਹੁਤ ਸਾਵਧਾਨ ਰਹੋ। ਜੇਕਰ ਤੁਸੀਂ ਜਨਮ ਜਾਂ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਵਿੱਚ ਕੋਈ ਗਲਤੀ ਕਰਦੇ ਹੋ ਤਾਂ ਤੁਸੀਂ ਗਲਤ ਪ੍ਰਸ਼ਨਾਵਲੀ ਭਰੋਗੇ। </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This detail should be in the death information in the paper documents of the assigned verbal autopsy. Still, you should ask the respondent and record their answer for the date of death using the day/month/year (day/month/year) format. For ODK this will be a calendar format, so you will have to enter the full date. For the paper questionnaire, you will fill in the given boxes. If they are not sure about the exact date, enter the year of death. If the deceased person was a stillborn child (stillborn), enter the date of delivery itself as the date of death. If you have entered the full date of birth and the full date of death, the electronic device will automatically select the questionnaire according to one of the three age groups: newborn child, child, or adult. Therefore, be very careful in filling in the date of birth and the date of death. If you make any mistake in the date of birth or death, you will fill out the wrong questionnaire. </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `dd/mm/yyyy, ODK` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script.

### M227. `question / Id10023_b / guidance_hint`
- **Item:** `question / Id10023_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The death information from the paperwork on the assigned verbal autopsy should have this information. You should still ask the respondent and then record their response for the date of death using the day/month/year (dd/mm/yyyy) format. This will be a calendar format for ODK, so you will need to put in the full date. For the paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, record the year of death. If the deceased was a stillborn baby, enter the date of delivery as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate, child or adult. Therefore, be very careful in completing the date of birth and date of death. If you make a mistake in the date of birth or death you will fill in a wrong questionnaire. </span>`
- **Previous Text:** `<span style="color:blue">ਸੌਂਪੀ ਗਈ ਵਰਬਲ ਆਟੋਪਸੀ ਦੇ ਕਾਗ਼ਜ਼ੀ ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਮੌਤ ਦੀ ਜਾਣਕਾਰੀ ਵਿੱਚ ਇਹ ਵੇਰਵਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਫਿਰ ਵੀ ਤੁਹਾਨੂੰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਪੁੱਛਣਾ ਚਾਹੀਦਾ ਹੈ ਅਤੇ ਦਿਨ/ਮਹੀਨਾ/ਸਾਲ (dd/mm/yyyy) ਫਾਰਮੈਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਲਈ ਉਨ੍ਹਾਂ ਦਾ ਜਵਾਬ ਦਰਜ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ। ODK ਲਈ ਇਹ ਕੈਲੰਡਰ ਫਾਰਮੈਟ ਹੋਵੇਗਾ, ਇਸ ਲਈ ਤੁਹਾਨੂੰ ਪੂਰੀ ਤਾਰੀਖ਼ ਦਰਜ ਕਰਨੀ ਪਵੇਗੀ। ਕਾਗ਼ਜ਼ੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਲਈ, ਤੁਸੀਂ ਦਿੱਤੇ ਗਏ ਖਾਨਿਆਂ ਨੂੰ ਭਰੋਗੇ। ਜੇਕਰ ਉਹ ਪੱਕੀ ਤਾਰੀਖ਼ ਬਾਰੇ ਯਕੀਨੀ ਨਹੀਂ ਹਨ, ਤਾਂ ਮੌਤ ਦਾ ਸਾਲ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਮ੍ਰਿਤਕ ਜੰਮਿਆ ਬੱਚਾ (ਸਟਿਲਬੌਰਨ) ਸੀ, ਤਾਂ ਜਣੇਪੇ ਦੀ ਤਾਰੀਖ਼ ਨੂੰ ਹੀ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਵਜੋਂ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਤੁਸੀਂ ਜਨਮ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਅਤੇ ਮੌਤ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਦਰਜ ਕੀਤੀ ਹੈ, ਤਾਂ ਇਲੈਕਟ੍ਰਾਨਿਕ ਡਿਵਾਈਸ ਤਿੰਨ ਉਮਰ ਸਮੂਹਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਇੱਕ ਦੇ ਅਨੁਸਾਰ ਆਪਣੇ ਆਪ ਪ੍ਰਸ਼ਨਾਵਲੀ ਚੁਣ ਲਵੇਗੀ: ਨਵਜੰਮਿਆ ਬੱਚਾ, ਬੱਚਾ ਜਾਂ ਬਾਲਗ। ਇਸ ਲਈ, ਜਨਮ ਦੀ ਤਾਰੀਖ਼ ਅਤੇ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਭਰਨ ਵਿੱਚ ਬਹੁਤ ਸਾਵਧਾਨ ਰਹੋ। ਜੇਕਰ ਤੁਸੀਂ ਜਨਮ ਜਾਂ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਵਿੱਚ ਕੋਈ ਗਲਤੀ ਕਰਦੇ ਹੋ ਤਾਂ ਤੁਸੀਂ ਗਲਤ ਪ੍ਰਸ਼ਨਾਵਲੀ ਭਰੋਗੇ। </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This detail should be in the death information in the paper documents of the assigned Verbal Autopsy. Even so, you must ask the respondent and record their answer for date of death using the day/month/year (dd/mm/yyyy) format. For ODK this will be a calendar format, so you will have to enter the full date. For a paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, enter the year of death. If the deceased person was a stillborn baby (stillborn), enter the date of delivery itself as the date of death. If you have entered the complete date of birth and complete date of death, the electronic device will automatically select the questionnaire according to one of the three age groups: neonate, child, or adult. Therefore, be very careful in filling the date of birth and date of death. If you make any mistake in the date of birth or death you will fill out the wrong questionnaire. </span>`
- **Corrected Text:** `<span style="color:blue">ਸੌਂਪੀ ਗਈ ਵਰਬਲ ਆਟੋਪਸੀ ਦੇ ਕਾਗ਼ਜ਼ੀ ਦਸਤਾਵੇਜ਼ਾਂ ਵਿੱਚ ਮੌਤ ਦੀ ਜਾਣਕਾਰੀ ਵਿੱਚ ਇਹ ਵੇਰਵਾ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਫਿਰ ਵੀ ਤੁਹਾਨੂੰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਪੁੱਛਣਾ ਚਾਹੀਦਾ ਹੈ ਅਤੇ ਦਿਨ/ਮਹੀਨਾ/ਸਾਲ (ਦਿਨ/ਮਹੀਨਾ/ਸਾਲ) ਫਾਰਮੈਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਲਈ ਉਨ੍ਹਾਂ ਦਾ ਜਵਾਬ ਦਰਜ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ। ਓ.ਡੀ.ਕੇ. ਲਈ ਇਹ ਕੈਲੰਡਰ ਫਾਰਮੈਟ ਹੋਵੇਗਾ, ਇਸ ਲਈ ਤੁਹਾਨੂੰ ਪੂਰੀ ਤਾਰੀਖ਼ ਦਰਜ ਕਰਨੀ ਪਵੇਗੀ। ਕਾਗ਼ਜ਼ੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਲਈ, ਤੁਸੀਂ ਦਿੱਤੇ ਗਏ ਖਾਨਿਆਂ ਨੂੰ ਭਰੋਗੇ। ਜੇਕਰ ਉਹ ਪੱਕੀ ਤਾਰੀਖ਼ ਬਾਰੇ ਯਕੀਨੀ ਨਹੀਂ ਹਨ, ਤਾਂ ਮੌਤ ਦਾ ਸਾਲ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਮ੍ਰਿਤਕ ਜੰਮਿਆ ਬੱਚਾ (ਸਟਿਲਬੌਰਨ) ਸੀ, ਤਾਂ ਜਣੇਪੇ ਦੀ ਤਾਰੀਖ਼ ਨੂੰ ਹੀ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਵਜੋਂ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਤੁਸੀਂ ਜਨਮ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਅਤੇ ਮੌਤ ਦੀ ਪੂਰੀ ਤਾਰੀਖ਼ ਦਰਜ ਕੀਤੀ ਹੈ, ਤਾਂ ਇਲੈਕਟ੍ਰਾਨਿਕ ਡਿਵਾਈਸ ਤਿੰਨ ਉਮਰ ਸਮੂਹਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਇੱਕ ਦੇ ਅਨੁਸਾਰ ਆਪਣੇ ਆਪ ਪ੍ਰਸ਼ਨਾਵਲੀ ਚੁਣ ਲਵੇਗੀ: ਨਵਜੰਮਿਆ ਬੱਚਾ, ਬੱਚਾ ਜਾਂ ਬਾਲਗ। ਇਸ ਲਈ, ਜਨਮ ਦੀ ਤਾਰੀਖ਼ ਅਤੇ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਭਰਨ ਵਿੱਚ ਬਹੁਤ ਸਾਵਧਾਨ ਰਹੋ। ਜੇਕਰ ਤੁਸੀਂ ਜਨਮ ਜਾਂ ਮੌਤ ਦੀ ਤਾਰੀਖ਼ ਵਿੱਚ ਕੋਈ ਗਲਤੀ ਕਰਦੇ ਹੋ ਤਾਂ ਤੁਸੀਂ ਗਲਤ ਪ੍ਰਸ਼ਨਾਵਲੀ ਭਰੋਗੇ। </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This detail should be in the death information in the paper documents of the assigned verbal autopsy. Still, you should ask the respondent and record their answer for the date of death using the day/month/year (day/month/year) format. For ODK this will be a calendar format, so you will have to enter the full date. For the paper questionnaire, you will fill in the given boxes. If they are not sure about the exact date, enter the year of death. If the deceased person was a stillborn child (stillborn), enter the date of delivery itself as the date of death. If you have entered the full date of birth and the full date of death, the electronic device will automatically select the questionnaire according to one of the three age groups: newborn child, child, or adult. Therefore, be very careful in filling in the date of birth and the date of death. If you make any mistake in the date of birth or death, you will fill out the wrong questionnaire. </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `dd/mm/yyyy, ODK` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script.

### M228. `question / Id10053 / guidance_hint`
- **Item:** `question / Id10053 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the reported ethnicity. Do not probe too much if the respondent is uncomfortable. Enter “-“, if this information is not available or if the respondent is not happy to report the ethnicity. </span>`
- **Previous Text:** `<span style="color:blue">ਦੱਸੀ ਗਈ ਨਸਲ/ਜਾਤੀ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਅਸਹਿਜ ਮਹਿਸੂਸ ਕਰ ਰਿਹਾ ਹੋਵੇ ਤਾਂ ਜ਼ਿਆਦਾ ਪੁੱਛਗਿੱਛ ਨਾ ਕਰੋ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਜਾਂ ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨਸਲ/ਜਾਤੀ ਦੱਸਣ ਵਿੱਚ ਖੁਸ਼ ਨਹੀਂ ਹੈ, ਤਾਂ “-“ ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the stated ethnicity/caste. Do not probe excessively if the respondent feels uncomfortable. If this information is unavailable or if the respondent is not comfortable stating ethnicity/caste, enter “-“.</span>`
- **Corrected Text:** `<span style="color:blue">ਦੱਸੀ ਗਈ ਨਸਲ/ਜਾਤੀ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਅਸਹਿਜ ਮਹਿਸੂਸ ਕਰ ਰਿਹਾ ਹੋਵੇ ਤਾਂ ਜ਼ਿਆਦਾ ਪੁੱਛਗਿੱਛ ਨਾ ਕਰੋ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਜਾਂ ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨਸਲ/ਜਾਤੀ ਦੱਸਣ ਵਿੱਚ ਖੁਸ਼ ਨਹੀਂ ਹੈ, ਤਾਂ “-” ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the stated ethnicity/caste (race/caste). Do not probe too much if the respondent is feeling uncomfortable. If this information is not available or if the respondent is not happy/willing to state ethnicity/caste, enter “-”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote pair `'“-“'` (two opening curly quotes around hyphen); normalize to `'"-"'` or `'“-”'`.

### M229. `question / Id10054 / guidance_hint`
- **Item:** `question / Id10054 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the reported place of birth. Specify here village and district. A question on the facility and circumstances will be asked later. Enter a “-“ if this information is not available or unknown. </span>`
- **Previous Text:** `<span style="color:blue">ਦੱਸੀ ਗਈ ਜਨਮ ਦੀ ਥਾਂ ਦਰਜ ਕਰੋ। ਇੱਥੇ ਪਿੰਡ ਅਤੇ ਜ਼ਿਲ੍ਹਾ ਦੱਸੋ। ਸਿਹਤ ਕੇਂਦਰ ਅਤੇ ਹਾਲਾਤਾਂ ਬਾਰੇ ਸਵਾਲ ਬਾਅਦ ਵਿੱਚ ਪੁੱਛਿਆ ਜਾਵੇਗਾ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਜਾਂ ਅਣਜਾਣ ਹੈ ਤਾਂ “-“ ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the stated place of birth. Specify the village and district here. The question about health facility and circumstances will be asked later. If this information is unavailable or unknown enter “-“.</span>`
- **Corrected Text:** `<span style="color:blue">ਦੱਸੀ ਗਈ ਜਨਮ ਦੀ ਥਾਂ ਦਰਜ ਕਰੋ। ਇੱਥੇ ਪਿੰਡ ਅਤੇ ਜ਼ਿਲ੍ਹਾ ਦੱਸੋ। ਸਿਹਤ ਕੇਂਦਰ ਅਤੇ ਹਾਲਾਤਾਂ ਬਾਰੇ ਸਵਾਲ ਬਾਅਦ ਵਿੱਚ ਪੁੱਛਿਆ ਜਾਵੇਗਾ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਜਾਂ ਅਣਜਾਣ ਹੈ ਤਾਂ “-” ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the stated place of birth. State the village and district here. The question about the health facility/centre and circumstances will be asked later. If this information is not available or is unknown, enter “-”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote pair `'“-“'` (two opening curly quotes around hyphen); normalize to `'"-"'` or `'“-”'`.

### M230. `question / Id10070 / guidance_hint`
- **Item:** `question / Id10070 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the registration or certificate number. Note that respondents may have a “death notification” with a “notification” number or a “death certificate” with a “certificate”,  “registration”, “serial,” or other number type. The project office should ensure all interviewers are clear on what number is to be recorded. The project office may adapt this item to the local numbering customs. Enter “-“, if this information is not available. </span>`
- **Previous Text:** `<span style="color:blue">ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਜਾਂ ਸਰਟੀਫਿਕੇਟ ਨੰਬਰ ਦਰਜ ਕਰੋ। ਧਿਆਨ ਦਿਓ ਕਿ ਉੱਤਰਦਾਤਾ ਕੋਲ "ਨੋਟੀਫਿਕੇਸ਼ਨ" ਨੰਬਰ ਵਾਲੀ “ਮੌਤ ਦੀ ਸੂਚਨਾ” ਜਾਂ “ਸਰਟੀਫਿਕੇਟ”, “ਰਜਿਸਟ੍ਰੇਸ਼ਨ”, “ਸੀਰੀਅਲ” ਜਾਂ ਕਿਸੇ ਹੋਰ ਕਿਸਮ ਦੇ ਨੰਬਰ ਵਾਲਾ “ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ” ਹੋ ਸਕਦਾ ਹੈ। ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਨੂੰ ਇਹ ਯਕੀਨੀ ਬਣਾਉਣਾ ਚਾਹੀਦਾ ਹੈ ਕਿ ਸਾਰੇ ਇੰਟਰਵਿਊਅਰਾਂ ਨੂੰ ਸਪੱਸ਼ਟ ਹੋਵੇ ਕਿ ਕਿਹੜਾ ਨੰਬਰ ਦਰਜ ਕਰਨਾ ਹੈ। ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਇਸ ਆਈਟਮ ਨੂੰ ਸਥਾਨਕ ਨੰਬਰਿੰਗ ਰਿਵਾਜਾਂ ਅਨੁਸਾਰ ਢਾਲ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-“ ਦਰਜ ਕਰੋ। </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the registration or certificate number. Note that the respondent may have a “Death Notification” with a "notification" number or a “Death Certificate” with a “certificate”, “registration”, “serial”, or some other type of number. The project office must ensure that all interviewers are clear on which number to enter. The project office may adapt this item according to local numbering practices. If this information is unavailable, enter “-“. </span>`
- **Corrected Text:** `<span style="color:blue">ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਜਾਂ ਸਰਟੀਫਿਕੇਟ ਨੰਬਰ ਦਰਜ ਕਰੋ। ਧਿਆਨ ਦਿਓ ਕਿ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਕੋਲ "ਨੋਟੀਫਿਕੇਸ਼ਨ" ਨੰਬਰ ਵਾਲੀ “ਮੌਤ ਦੀ ਸੂਚਨਾ” ਜਾਂ “ਸਰਟੀਫਿਕੇਟ”, “ਰਜਿਸਟ੍ਰੇਸ਼ਨ”, “ਸੀਰੀਅਲ” ਜਾਂ ਕਿਸੇ ਹੋਰ ਕਿਸਮ ਦੇ ਨੰਬਰ ਵਾਲਾ “ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ” ਹੋ ਸਕਦਾ ਹੈ। ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਨੂੰ ਇਹ ਯਕੀਨੀ ਬਣਾਉਣਾ ਚਾਹੀਦਾ ਹੈ ਕਿ ਸਾਰੇ ਇੰਟਰਵਿਊਅਰਾਂ ਨੂੰ ਸਪੱਸ਼ਟ ਹੋਵੇ ਕਿ ਕਿਹੜਾ ਨੰਬਰ ਦਰਜ ਕਰਨਾ ਹੈ। ਪ੍ਰੋਜੈਕਟ ਦਫ਼ਤਰ ਇਸ ਆਈਟਮ ਨੂੰ ਸਥਾਨਕ ਨੰਬਰਿੰਗ ਰਿਵਾਜਾਂ ਅਨੁਸਾਰ ਢਾਲ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-” ਦਰਜ ਕਰੋ। </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the registration or certificate number. Note that the respondent may have a “death notification” with a "notification" number or a “death certificate” with a “certificate”, “registration”, “serial”, or some other type of number. The project office should ensure that it is clear to all interviewers which number to enter. The project office may adapt this item according to local numbering customs. If this information is not available, enter “-”. </span>`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote pair `'“-“'` (two opening curly quotes around hyphen); normalize to `'"-"'` or `'“-”'`. Register/glossary drift on `'respondent'`: uses formal Sanskritized `'ਉੱਤਰਦਾਤਾ'`/`'ਉੱਤਰਦਾਤਾਵਾਂ'` instead of form-wide plain Punjabi `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ'`/`'ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ'`. (BT note: Formal 'ਉੱਤਰਦਾਤਾ' used.)

### M231. `question / Id10072 / guidance_hint`
- **Item:** `question / Id10072 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the full details of place of registration. This may include the name of the village/town/municipality where the death was registered. Enter “-“, if this information is not available. The project site may add a drop-down list of location options.</span>`
- **Previous Text:** `<span style="color:blue">ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਵਾਲੀ ਥਾਂ ਦਾ ਪੂਰਾ ਵੇਰਵਾ ਦਰਜ ਕਰੋ। ਇਸ ਵਿੱਚ ਉਸ ਪਿੰਡ/ਕਸਬੇ/ਨਗਰਪਾਲਿਕਾ ਦਾ ਨਾਮ ਸ਼ਾਮਲ ਹੋ ਸਕਦਾ ਹੈ ਜਿੱਥੇ ਮੌਤ ਦਰਜ ਕੀਤੀ ਗਈ ਸੀ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-“ ਦਰਜ ਕਰੋ। ਪ੍ਰੋਜੈਕਟ ਸਾਈਟ ਸਥਾਨ ਦੇ ਵਿਕਲਪਾਂ ਦੀ ਇੱਕ ਡ੍ਰੌਪ-ਡਾਊਨ ਸੂਚੀ ਸ਼ਾਮਲ ਕਰ ਸਕਦੀ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter complete details of the place of registration. This may include the name of the village/town/municipality where the death was registered. If this information is unavailable, enter “-“. The project site may include a drop-down list of location options.</span>`
- **Corrected Text:** `<span style="color:blue">ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਵਾਲੀ ਥਾਂ ਦਾ ਪੂਰਾ ਵੇਰਵਾ ਦਰਜ ਕਰੋ। ਇਸ ਵਿੱਚ ਉਸ ਪਿੰਡ/ਕਸਬੇ/ਨਗਰਪਾਲਿਕਾ ਦਾ ਨਾਮ ਸ਼ਾਮਲ ਹੋ ਸਕਦਾ ਹੈ ਜਿੱਥੇ ਮੌਤ ਦਰਜ ਕੀਤੀ ਗਈ ਸੀ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-” ਦਰਜ ਕਰੋ। ਪ੍ਰੋਜੈਕਟ ਸਾਈਟ ਸਥਾਨ ਦੇ ਵਿਕਲਪਾਂ ਦੀ ਇੱਕ ਡ੍ਰੌਪ-ਡਾਊਨ ਸੂਚੀ ਸ਼ਾਮਲ ਕਰ ਸਕਦੀ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the full details of the place of registration. This may include the name of the village/town/municipality where the death was registered. If this information is not available, enter “-”. The project site may include a drop-down list of location options.</span>`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote pair `'“-“'` (two opening curly quotes around hyphen); normalize to `'"-"'` or `'“-”'`.

### M232. `question / Id10073 / guidance_hint`
- **Item:** `question / Id10073 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the National Identification Number. For new-borns that have no ID number, use the mother’s ID. If the mother’s ID is not available, use the father’s ID. If this information is unknown or not available, enter “-“. Note whose ID was entered in the blank after the ID has been recorded.</span>`
- **Previous Text:** `<span style="color:blue">ਰਾਸ਼ਟਰੀ ਪਛਾਣ ਨੰਬਰ ਦਰਜ ਕਰੋ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ ਜਿਨ੍ਹਾਂ ਕੋਲ ਕੋਈ ਆਈ.ਡੀ. ਨੰਬਰ ਨਹੀਂ ਹੈ, ਮਾਂ ਦੀ ਆਈ.ਡੀ. ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ ਮਾਂ ਦੀ ਆਈ.ਡੀ. ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ ਪਿਤਾ ਦੀ ਆਈ.ਡੀ. ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਅਣਜਾਣ ਹੈ ਜਾਂ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-“ ਦਰਜ ਕਰੋ। ਆਈ.ਡੀ. ਦਰਜ ਕਰਨ ਤੋਂ ਬਾਅਦ ਖਾਲੀ ਥਾਂ ਵਿੱਚ ਨੋਟ ਕਰੋ ਕਿ ਕਿਸ ਦੀ ਆਈ.ਡੀ. ਦਰਜ ਕੀਤੀ ਗਈ ਸੀ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the national identification number. For neonates who have no ID number, use the mother's ID. If the mother's ID is unavailable, use the father's ID. If this information is unknown or unavailable, enter “-“. After entering the ID, note in the blank space whose ID was entered.</span>`
- **Corrected Text:** `<span style="color:blue">ਰਾਸ਼ਟਰੀ ਪਛਾਣ ਨੰਬਰ ਦਰਜ ਕਰੋ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ ਜਿਨ੍ਹਾਂ ਕੋਲ ਕੋਈ ਆਈ.ਡੀ. ਨੰਬਰ ਨਹੀਂ ਹੈ, ਮਾਂ ਦੀ ਆਈ.ਡੀ. ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ ਮਾਂ ਦੀ ਆਈ.ਡੀ. ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ ਪਿਤਾ ਦੀ ਆਈ.ਡੀ. ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ ਇਹ ਜਾਣਕਾਰੀ ਅਣਜਾਣ ਹੈ ਜਾਂ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ “-” ਦਰਜ ਕਰੋ। ਆਈ.ਡੀ. ਦਰਜ ਕਰਨ ਤੋਂ ਬਾਅਦ ਖਾਲੀ ਥਾਂ ਵਿੱਚ ਨੋਟ ਕਰੋ ਕਿ ਕਿਸ ਦੀ ਆਈ.ਡੀ. ਦਰਜ ਕੀਤੀ ਗਈ ਸੀ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the national identification number. For newborn babies who do not have any ID number, use the mother's ID. If the mother's ID is not available, use the father's ID. If this information is unknown or not available, enter “-”. After entering the ID, note in the blank space whose ID was entered.</span>`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote pair `'“-“'` (two opening curly quotes around hyphen); normalize to `'"-"'` or `'“-”'`.

### M233. `question / Id10077_b / guidance_hint`
- **Item:** `question / Id10077_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Establish if the deceased died within 7 days or more of the accident or injury that led to death. This is important as it will determine the length of the VA interview. If within 7 days, then the deceased likely died from the accident or injury and only some maternal questions will be asked in addition to the injury section. If more than 7 days, the full VA interview will be conducted.</span>`
- **Previous Text:** `<span style="color:blue">ਪਤਾ ਕਰੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮੌਤ ਉਸ ਹਾਦਸੇ ਜਾਂ ਸੱਟ ਤੋਂ 7 ਦਿਨਾਂ ਦੇ ਅੰਦਰ-ਅੰਦਰ ਹੋਈ ਸੀ ਜਾਂ 7 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਬਾਅਦ, ਜਿਸ ਕਾਰਨ ਮੌਤ ਹੋਈ ਸੀ। ਇਹ ਜ਼ਰੂਰੀ ਹੈ ਕਿਉਂਕਿ ਇਸ ਨਾਲ VA ਇੰਟਰਵਿਊ ਦੀ ਲੰਬਾਈ ਤੈਅ ਹੋਵੇਗੀ। ਜੇਕਰ 7 ਦਿਨਾਂ ਦੇ ਅੰਦਰ ਹੋਈ ਸੀ, ਤਾਂ ਸੰਭਾਵਨਾ ਹੈ ਕਿ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮੌਤ ਹਾਦਸੇ ਜਾਂ ਸੱਟ ਕਾਰਨ ਹੀ ਹੋਈ ਸੀ ਅਤੇ ਸੱਟ ਵਾਲੇ ਭਾਗ ਤੋਂ ਇਲਾਵਾ ਸਿਰਫ਼ ਕੁਝ ਜਣੇਪੇ ਸੰਬੰਧੀ ਸਵਾਲ ਹੀ ਪੁੱਛੇ ਜਾਣਗੇ। ਜੇਕਰ 7 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮਾਂ ਹੋਇਆ ਸੀ, ਤਾਂ ਪੂਰੀ VA ਇੰਟਰਵਿਊ ਲਈ ਜਾਵੇਗੀ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Find out whether the deceased person died within 7 days or more than 7 days after that accident or injury that caused death. This is important because it will determine the length of the VA interview. If it occurred within 7 days, it is likely that the deceased person died due to the accident or injury itself and only a few maternity-related questions will be asked in addition to the injury section. If it was more than 7 days, the full VA interview will be conducted.</span>`
- **Corrected Text:** `<span style="color:blue">ਪਤਾ ਕਰੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮੌਤ ਉਸ ਹਾਦਸੇ ਜਾਂ ਸੱਟ ਤੋਂ 7 ਦਿਨਾਂ ਦੇ ਅੰਦਰ-ਅੰਦਰ ਹੋਈ ਸੀ ਜਾਂ 7 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਬਾਅਦ, ਜਿਸ ਕਾਰਨ ਮੌਤ ਹੋਈ ਸੀ। ਇਹ ਜ਼ਰੂਰੀ ਹੈ ਕਿਉਂਕਿ ਇਸ ਨਾਲ ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਇੰਟਰਵਿਊ ਦੀ ਲੰਬਾਈ ਤੈਅ ਹੋਵੇਗੀ। ਜੇਕਰ 7 ਦਿਨਾਂ ਦੇ ਅੰਦਰ ਹੋਈ ਸੀ, ਤਾਂ ਸੰਭਾਵਨਾ ਹੈ ਕਿ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮੌਤ ਹਾਦਸੇ ਜਾਂ ਸੱਟ ਕਾਰਨ ਹੀ ਹੋਈ ਸੀ ਅਤੇ ਸੱਟ ਵਾਲੇ ਭਾਗ ਤੋਂ ਇਲਾਵਾ ਸਿਰਫ਼ ਕੁਝ ਜਣੇਪੇ ਸੰਬੰਧੀ ਸਵਾਲ ਹੀ ਪੁੱਛੇ ਜਾਣਗੇ। ਜੇਕਰ 7 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮਾਂ ਹੋਇਆ ਸੀ, ਤਾਂ ਪੂਰੀ ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਇੰਟਰਵਿਊ ਲਈ ਜਾਵੇਗੀ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Find out whether the deceased person's death occurred within 7 days of, or more than 7 days after, that accident or injury which caused the death. This is necessary because this will determine the length of the verbal autopsy (VA) interview. If it occurred within 7 days, it is likely that the deceased person died due to the accident or injury itself, and apart from the injury section, only a few childbirth/delivery-related (maternal) questions will be asked. If it had been more than 7 days, the full verbal autopsy (VA) interview will be conducted.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Latin 'VA' retained twice.)

### M234. `question / Id10077 / guidance_hint`
- **Item:** `question / Id10077 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This is an opening question to check whether the death was associated with any injury or accident. If the response is “YES”, proceed with the following questions. These questions are generally straightforward and readily understood, with little potential for error in the response, except in the case of stigma or apprehension of involvement with police or other administration. Neonate: If the answer is "NO", then skip to Id10351. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. Children: If the answer is "NO", then skip to Id10408. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. Adult: If the answer is "NO", then skip to Id10120_unit. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions to Id10079.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਇੱਕ ਸ਼ੁਰੂਆਤੀ ਸਵਾਲ ਹੈ ਕਿ ਕੀ ਮੌਤ ਕਿਸੇ ਸੱਟ ਜਾਂ ਹਾਦਸੇ ਨਾਲ ਜੁੜੀ ਹੋਈ ਸੀ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲਾਂ ਨਾਲ ਅੱਗੇ ਵਧੋ। ਇਹ ਸਵਾਲ ਆਮ ਤੌਰ 'ਤੇ ਸਿੱਧੇ ਅਤੇ ਆਸਾਨੀ ਨਾਲ ਸਮਝ ਆਉਣ ਵਾਲੇ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਜਵਾਬ ਵਿੱਚ ਗਲਤੀ ਦੀ ਬਹੁਤ ਘੱਟ ਸੰਭਾਵਨਾ ਹੁੰਦੀ ਹੈ, ਸਿਵਾਏ ਕਿਸੇ ਬਦਨਾਮੀ ਦੇ ਡਰ ਜਾਂ ਪੁਲਿਸ ਜਾਂ ਹੋਰ ਪ੍ਰਸ਼ਾਸਨ ਨਾਲ ਉਲਝਣ ਦੇ ਸ਼ੱਕ ਦੇ ਮਾਮਲੇ ਵਿੱਚ। ਨਵਜੰਮੇ ਬੱਚੇ: ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ Id10351 'ਤੇ ਜਾਓ। ਹਾਲਾਂਕਿ, ਜੇਕਰ ਜਵਾਬ "ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਨੂੰ ਹੋਰ ਪੁੱਛਗਿੱਛ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ ਅਤੇ ਬਾਅਦ ਦੇ ਸਵਾਲਾਂ ਨੂੰ ਜਾਰੀ ਰੱਖਣਾ ਚਾਹੀਦਾ ਹੈ। ਬੱਚੇ: ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ Id10408 'ਤੇ ਜਾਓ। ਹਾਲਾਂਕਿ, ਜੇਕਰ ਜਵਾਬ "ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਨੂੰ ਹੋਰ ਪੁੱਛਗਿੱਛ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ ਅਤੇ ਬਾਅਦ ਦੇ ਸਵਾਲਾਂ ਨੂੰ ਜਾਰੀ ਰੱਖਣਾ ਚਾਹੀਦਾ ਹੈ। ਬਾਲਗ: ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ Id10120_unit 'ਤੇ ਜਾਓ। ਹਾਲਾਂਕਿ, ਜੇਕਰ ਜਵਾਬ "ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਨੂੰ ਹੋਰ ਪੁੱਛਗਿੱਛ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ ਅਤੇ Id10079 ਤੱਕ ਅਗਲੇ ਸਵਾਲ ਜਾਰੀ ਰੱਖਣੇ ਚਾਹੀਦੇ ਹਨ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This is an initial question to find out whether the death was associated with any injury or accident. If the answer is "Yes", proceed with the subsequent questions. These questions are generally straightforward and easily understood, and there is very little chance of error in the answer, except in cases of fear of stigma or apprehension of entanglement with police or other administration/authorities. Neonates: If the answer is "No", go to Id10351. However, if the answer is "Don't know/Refused to answer", the interviewer should probe further and continue the subsequent questions. Children: If the answer is "No", go to Id10408. However, if the answer is "Don't know/Refused to answer", the interviewer should probe further and continue the subsequent questions. Adults: If the answer is "No", go to Id10120_unit. However, if the answer is "Don't know/Refused to answer", the interviewer should probe further and continue the subsequent questions up to Id10079.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਇੱਕ ਸ਼ੁਰੂਆਤੀ ਸਵਾਲ ਹੈ ਕਿ ਕੀ ਮੌਤ ਕਿਸੇ ਸੱਟ ਜਾਂ ਹਾਦਸੇ ਨਾਲ ਜੁੜੀ ਹੋਈ ਸੀ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲਾਂ ਨਾਲ ਅੱਗੇ ਵਧੋ। ਇਹ ਸਵਾਲ ਆਮ ਤੌਰ 'ਤੇ ਸਿੱਧੇ ਅਤੇ ਆਸਾਨੀ ਨਾਲ ਸਮਝ ਆਉਣ ਵਾਲੇ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਜਵਾਬ ਵਿੱਚ ਗਲਤੀ ਦੀ ਬਹੁਤ ਘੱਟ ਸੰਭਾਵਨਾ ਹੁੰਦੀ ਹੈ, ਸਿਵਾਏ ਕਿਸੇ ਬਦਨਾਮੀ ਦੇ ਡਰ ਜਾਂ ਪੁਲਿਸ ਜਾਂ ਹੋਰ ਪ੍ਰਸ਼ਾਸਨ ਨਾਲ ਉਲਝਣ ਦੇ ਸ਼ੱਕ ਦੇ ਮਾਮਲੇ ਵਿੱਚ। ਨਵਜੰਮੇ ਬੱਚੇ: ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ Id10351 'ਤੇ ਜਾਓ। ਹਾਲਾਂਕਿ, ਜੇਕਰ ਜਵਾਬ "ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਨੂੰ ਹੋਰ ਪੁੱਛਗਿੱਛ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ ਅਤੇ ਬਾਅਦ ਦੇ ਸਵਾਲਾਂ ਨੂੰ ਜਾਰੀ ਰੱਖਣਾ ਚਾਹੀਦਾ ਹੈ। ਬੱਚੇ: ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ Id10408 'ਤੇ ਜਾਓ। ਹਾਲਾਂਕਿ, ਜੇਕਰ ਜਵਾਬ "ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਨੂੰ ਹੋਰ ਪੁੱਛਗਿੱਛ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ ਅਤੇ ਬਾਅਦ ਦੇ ਸਵਾਲਾਂ ਨੂੰ ਜਾਰੀ ਰੱਖਣਾ ਚਾਹੀਦਾ ਹੈ। ਬਾਲਗ: ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ Id10120_unit 'ਤੇ ਜਾਓ। ਹਾਲਾਂਕਿ, ਜੇਕਰ ਜਵਾਬ "ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਨੂੰ ਹੋਰ ਪੁੱਛਗਿੱਛ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ ਅਤੇ Id10079 ਤੋਂ ਅੱਗੇ ਦੇ ਸਵਾਲ ਜਾਰੀ ਰੱਖਣੇ ਚਾਹੀਦੇ ਹਨ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This is an initial question to find out whether the death was linked to any injury or accident. If the answer is "Yes", proceed with the next questions. These questions are generally straightforward and easy to understand, and there is very little chance of error in the answer, except in the case of fear of stigma/disrepute or suspicion of entanglement with the police or other administration/authorities. Newborns: If the answer is "No", go to Id10351. However, if the answer is "Don't know/Refused to answer", the interviewer should probe further and continue with the subsequent questions. Children: If the answer is "No", go to Id10408. However, if the answer is "Don't know/Refused to answer", the interviewer should probe further and continue with the subsequent questions. Adults: If the answer is "No", go to Id10120_unit. However, if the answer is "Don't know/Refused to answer", the interviewer should probe further and continue the questions from Id10079 onwards.</span>`
- **Clinical / Verbal Autopsy Rationale:** Inverted skip target direction on adult `DK/Ref` + truncated `'Refused'` quote: `'Id10079 ਤੱਕ ਅਗਲੇ ਸਵਾਲ ਜਾਰੀ ਰੱਖਣੇ ਚਾਹੀਦੇ ਹਨ'` says 'continue the next questions UP TO Id10079' instead of 'proceed from Id10079 onward' (`'Id10079 ਤੋਂ ਅੱਗੇ ਦੇ ਸਵਾਲ ਜਾਰੀ ਰੱਖਣੇ ਚਾਹੀਦੇ ਹਨ'`), and truncates `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'` to `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ'`. Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. (BT note: Check adult last clause: 'Id10079 ਤੱਕ ਅਗਲੇ ਸਵਾਲ ਜਾਰੀ ਰੱਖਣੇ ਚਾਹੀਦੇ ਹਨ' says 'continue the next questions UP TO Id10079' (instead of 'starting from Id10079').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M235. `question / Id10079 / guidance_hint`
- **Item:** `question / Id10079 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Road transport injuries are the most common causes of deaths from injuries in developing countries. You do not need to have been in a vehicle to have suffered a road transport injury, for example for deaths of pedestrians. If the response to Id10079 is "YES", questions Id10082–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10082.</span>`
- **Previous Text:** `<span style="color:blue">ਸੜਕੀ ਆਵਾਜਾਈ ਦੌਰਾਨ ਲੱਗੀਆਂ ਸੱਟਾਂ ਵਿਕਾਸਸ਼ੀਲ ਦੇਸ਼ਾਂ ਵਿੱਚ ਸੱਟਾਂ ਕਾਰਨ ਹੋਣ ਵਾਲੀਆਂ ਮੌਤਾਂ ਦਾ ਸਭ ਤੋਂ ਆਮ ਕਾਰਨ ਹਨ। ਸੜਕੀ ਆਵਾਜਾਈ ਦੀ ਸੱਟ ਲੱਗਣ ਲਈ ਇਹ ਜ਼ਰੂਰੀ ਨਹੀਂ ਕਿ ਵਿਅਕਤੀ ਵਾਹਨ ਦੇ ਅੰਦਰ ਹੀ ਹੋਵੇ, ਉਦਾਹਰਣ ਵਜੋਂ ਪੈਦਲ ਚੱਲਣ ਵਾਲਿਆਂ ਦੀਆਂ ਮੌਤਾਂ। ਜੇਕਰ Id10079 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10082–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10082 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Injuries sustained during road traffic are the most common cause of deaths from injuries in developing countries. To sustain a road traffic injury it is not necessary for the person to be inside a vehicle, for example deaths of pedestrians. If the answer to Id10079 is "Yes", questions Id10082–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10082.</span>`
- **Corrected Text:** `<span style="color:blue">ਸੜਕੀ ਆਵਾਜਾਈ ਦੌਰਾਨ ਲੱਗੀਆਂ ਸੱਟਾਂ ਵਿਕਾਸਸ਼ੀਲ ਦੇਸ਼ਾਂ ਵਿੱਚ ਸੱਟਾਂ ਕਾਰਨ ਹੋਣ ਵਾਲੀਆਂ ਮੌਤਾਂ ਦਾ ਸਭ ਤੋਂ ਆਮ ਕਾਰਨ ਹਨ। ਸੜਕੀ ਆਵਾਜਾਈ ਦੀ ਸੱਟ ਲੱਗਣ ਲਈ ਇਹ ਜ਼ਰੂਰੀ ਨਹੀਂ ਕਿ ਵਿਅਕਤੀ ਵਾਹਨ ਦੇ ਅੰਦਰ ਹੀ ਹੋਵੇ, ਉਦਾਹਰਣ ਵਜੋਂ ਪੈਦਲ ਚੱਲਣ ਵਾਲਿਆਂ ਦੀਆਂ ਮੌਤਾਂ। ਜੇਕਰ Id10079 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10082–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10082 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Injuries sustained during road traffic are the most common cause of deaths due to injuries in developing countries. To sustain a road traffic injury, it is not necessary for the person to be inside a vehicle, for example deaths of pedestrians. If the answer to Id10079 is "Yes", questions Id10082–Id10097 should be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10082.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M236. `question / Id10082 / guidance_hint`
- **Item:** `question / Id10082 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Enquire and record if the death was due to an injury in transport other than on the road. These include fatal injuries involving air (e.g. plane), rail (e.g. train), sea or river (e.g. boat, canoe) transportation. If "YES", record the nature of the accident and the injuries sustained in the free text section of the questionnaire. If the response to Id10082 is "YES", questions Id10083–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10083.</span>`
- **Previous Text:** `<span style="color:blue">ਪਤਾ ਕਰੋ ਅਤੇ ਦਰਜ ਕਰੋ ਕਿ ਕੀ ਮੌਤ ਸੜਕ ਤੋਂ ਇਲਾਵਾ ਕਿਸੇ ਹੋਰ ਆਵਾਜਾਈ ਸਾਧਨ ਵਿੱਚ ਲੱਗੀ ਸੱਟ ਕਾਰਨ ਹੋਈ ਸੀ। ਇਹਨਾਂ ਵਿੱਚ ਹਵਾਈ (ਜਿਵੇਂ ਕਿ ਜਹਾਜ਼), ਰੇਲ (ਜਿਵੇਂ ਕਿ ਰੇਲਗੱਡੀ), ਸਮੁੰਦਰ ਜਾਂ ਦਰਿਆਈ (ਜਿਵੇਂ ਕਿ ਕਿਸ਼ਤੀ, ਬੇੜੀ) ਆਵਾਜਾਈ ਸ਼ਾਮਲ ਹਨ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਘਾਤਕ ਸੱਟਾਂ ਲੱਗੀਆਂ ਹੋਣ। ਜੇਕਰ "ਹਾਂ" ਹੈ, ਤਾਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਖੁੱਲ੍ਹੇ ਲਿਖਤੀ ਭਾਗ ਵਿੱਚ ਹਾਦਸੇ ਦਾ ਸੁਭਾਅ ਅਤੇ ਲੱਗੀਆਂ ਸੱਟਾਂ ਦਰਜ ਕਰੋ। ਜੇਕਰ Id10082 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10083–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10083 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Find out and record whether death occurred due to an injury sustained in a mode of transport other than road. These include air (such as airplane), rail (such as train), sea or river (such as boat, ferry/small boat) transport in which fatal injuries were sustained. If "Yes", record the nature of the accident and injuries sustained in the open narrative section of the questionnaire. If the answer to Id10082 is "Yes", questions Id10083–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10083.</span>`
- **Corrected Text:** `<span style="color:blue">ਪਤਾ ਕਰੋ ਅਤੇ ਦਰਜ ਕਰੋ ਕਿ ਕੀ ਮੌਤ ਸੜਕ ਤੋਂ ਇਲਾਵਾ ਕਿਸੇ ਹੋਰ ਆਵਾਜਾਈ ਸਾਧਨ ਵਿੱਚ ਲੱਗੀ ਸੱਟ ਕਾਰਨ ਹੋਈ ਸੀ। ਇਹਨਾਂ ਵਿੱਚ ਹਵਾਈ (ਜਿਵੇਂ ਕਿ ਜਹਾਜ਼), ਰੇਲ (ਜਿਵੇਂ ਕਿ ਰੇਲਗੱਡੀ), ਸਮੁੰਦਰ ਜਾਂ ਦਰਿਆਈ (ਜਿਵੇਂ ਕਿ ਕਿਸ਼ਤੀ, ਬੇੜੀ) ਆਵਾਜਾਈ ਸ਼ਾਮਲ ਹਨ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਘਾਤਕ ਸੱਟਾਂ ਲੱਗੀਆਂ ਹੋਣ। ਜੇਕਰ "ਹਾਂ" ਹੈ, ਤਾਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਖੁੱਲ੍ਹੇ ਲਿਖਤੀ ਭਾਗ ਵਿੱਚ ਹਾਦਸੇ ਦਾ ਸੁਭਾਅ ਅਤੇ ਲੱਗੀਆਂ ਸੱਟਾਂ ਦਰਜ ਕਰੋ। ਜੇਕਰ Id10082 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10083–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10083 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Find out and record whether the death was due to an injury sustained in a mode of transport other than road. These include air (such as an airplane), rail (such as a train), sea or river (such as a boat, ferry/raft) transport in which fatal injuries were sustained. If "Yes", record the nature of the accident and the injuries sustained in the open written (narrative) section of the questionnaire. If the answer to Id10082 is "Yes", questions Id10083–Id10097 should be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10083.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M237. `question / Id10083 / guidance_hint`
- **Item:** `question / Id10083 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If the response is "YES", then record the body parts that were injured in the narrative section of the questionnaire. This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.If the response to Id10083 is "YES", questions Id10084–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10084.</span>`
- **Previous Text:** `<span style="color:blue">ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਵੇਰਵਾ ਭਾਗ ਵਿੱਚ ਸਰੀਰ ਦੇ ਉਨ੍ਹਾਂ ਅੰਗਾਂ ਨੂੰ ਦਰਜ ਕਰੋ ਜਿੱਥੇ ਸੱਟ ਲੱਗੀ ਸੀ। ਇਸ ਵਿੱਚ ਹਾਦਸੇ ਅਤੇ ਉਹ ਮਾਮਲੇ ਸ਼ਾਮਲ ਹਨ ਜਿੱਥੇ ਇਹ ਅਣਜਾਣ ਹੈ ਕਿ ਕੀ ਇਹ ਹਾਦਸਾ ਸੀ ਜਾਂ ਜਾਣਬੁੱਝ ਕੇ ਕੀਤੀ ਗਈ ਹਿੰਸਾ ਸੀ। ਜੇਕਰ Id10083 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10084–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10084 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If the answer is "Yes", record in the narrative section of the questionnaire the body parts where injury occurred. This includes accidents and cases where it is unknown whether it was an accident or intentional violence. If the answer to Id10083 is "Yes", questions Id10084–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10084.</span>`
- **Corrected Text:** `<span style="color:blue">ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਵੇਰਵਾ ਭਾਗ ਵਿੱਚ ਸਰੀਰ ਦੇ ਉਨ੍ਹਾਂ ਅੰਗਾਂ ਨੂੰ ਦਰਜ ਕਰੋ ਜਿੱਥੇ ਸੱਟ ਲੱਗੀ ਸੀ। ਇਸ ਵਿੱਚ ਹਾਦਸੇ ਅਤੇ ਉਹ ਮਾਮਲੇ ਸ਼ਾਮਲ ਹਨ ਜਿੱਥੇ ਇਹ ਅਣਜਾਣ ਹੈ ਕਿ ਕੀ ਇਹ ਹਾਦਸਾ ਸੀ ਜਾਂ ਜਾਣਬੁੱਝ ਕੇ ਕੀਤੀ ਗਈ ਹਿੰਸਾ ਸੀ। ਜੇਕਰ Id10083 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10084–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10084 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If the answer is "Yes", record in the description/narrative section of the questionnaire the parts of the body where the injury occurred. This includes accidents and those cases where it is unknown whether it was an accident or intentional violence. If the answer to Id10083 is "Yes", questions Id10084–Id10097 should be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10084.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M238. `question / Id10084 / guidance_hint`
- **Item:** `question / Id10084 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If the death was due to poisoning from pesticides, kerosene, or any other chemicals, record "YES" here, and note the nature of the poison in the narrative section. This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence. Poisoning from snakebite or animal sting etc. is not to be included here. If the response to Id10084 is "YES", questions Id10085–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10085.</span>`
- **Previous Text:** `<span style="color:blue">ਜੇਕਰ ਮੌਤ ਕੀਟਨਾਸ਼ਕਾਂ, ਮਿੱਟੀ ਦੇ ਤੇਲ, ਜਾਂ ਕਿਸੇ ਹੋਰ ਰਸਾਇਣ ਦੇ ਜ਼ਹਿਰ ਕਾਰਨ ਹੋਈ ਸੀ, ਤਾਂ ਇੱਥੇ "ਹਾਂ" ਦਰਜ ਕਰੋ, ਅਤੇ ਵੇਰਵਾ ਵਾਲੇ ਹਿੱਸੇ ਵਿੱਚ ਜ਼ਹਿਰ ਦੀ ਕਿਸਮ ਬਾਰੇ ਲਿਖੋ। ਇਸ ਵਿੱਚ ਹਾਦਸੇ ਅਤੇ ਉਹ ਮਾਮਲੇ ਸ਼ਾਮਲ ਹਨ ਜਿੱਥੇ ਇਹ ਪਤਾ ਨਹੀਂ ਹੈ ਕਿ ਇਹ ਇੱਕ ਹਾਦਸਾ ਸੀ ਜਾਂ ਜਾਣਬੁੱਝ ਕੇ ਕੀਤੀ ਗਈ ਹਿੰਸਾ ਸੀ। ਸੱਪ ਦੇ ਕੱਟਣ ਜਾਂ ਜਾਨਵਰ ਦੇ ਡੰਗ ਆਦਿ ਤੋਂ ਹੋਣ ਵਾਲੇ ਜ਼ਹਿਰ ਨੂੰ ਇੱਥੇ ਸ਼ਾਮਲ ਨਹੀਂ ਕੀਤਾ ਜਾਣਾ ਹੈ। ਜੇਕਰ Id10084 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10085–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10085 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If death occurred due to poisoning from pesticides, kerosene, or any other chemical, record "Yes" here, and write about the type of poison in the narrative section. This includes accidents and cases where it is not known whether it was an accident or intentional violence. Poisoning from snakebite or animal sting etc. is not to be included here. If the answer to Id10084 is "Yes", questions Id10085–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10085.</span>`
- **Corrected Text:** `<span style="color:blue">ਜੇਕਰ ਮੌਤ ਕੀਟਨਾਸ਼ਕਾਂ, ਮਿੱਟੀ ਦੇ ਤੇਲ, ਜਾਂ ਕਿਸੇ ਹੋਰ ਰਸਾਇਣ ਦੇ ਜ਼ਹਿਰ ਕਾਰਨ ਹੋਈ ਸੀ, ਤਾਂ ਇੱਥੇ "ਹਾਂ" ਦਰਜ ਕਰੋ, ਅਤੇ ਵੇਰਵਾ ਵਾਲੇ ਹਿੱਸੇ ਵਿੱਚ ਜ਼ਹਿਰ ਦੀ ਕਿਸਮ ਬਾਰੇ ਲਿਖੋ। ਇਸ ਵਿੱਚ ਹਾਦਸੇ ਅਤੇ ਉਹ ਮਾਮਲੇ ਸ਼ਾਮਲ ਹਨ ਜਿੱਥੇ ਇਹ ਪਤਾ ਨਹੀਂ ਹੈ ਕਿ ਇਹ ਇੱਕ ਹਾਦਸਾ ਸੀ ਜਾਂ ਜਾਣਬੁੱਝ ਕੇ ਕੀਤੀ ਗਈ ਹਿੰਸਾ ਸੀ। ਸੱਪ ਦੇ ਕੱਟਣ ਜਾਂ ਜਾਨਵਰ ਦੇ ਡੰਗ ਆਦਿ ਤੋਂ ਹੋਣ ਵਾਲੇ ਜ਼ਹਿਰ ਨੂੰ ਇੱਥੇ ਸ਼ਾਮਲ ਨਹੀਂ ਕੀਤਾ ਜਾਣਾ ਹੈ। ਜੇਕਰ Id10084 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10085–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10085 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If the death occurred due to poisoning from pesticides, kerosene, or any other chemical, record "Yes" here, and write about the type of poison in the description/narrative section. This includes accidents and those cases where it is not known whether it was an accident or intentional violence. Poisoning/envenomation from a snake bite or animal sting etc. is not to be included here. If the answer to Id10084 is "Yes", questions Id10085–Id10097 should be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10085.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M239. `question / Id10085 / guidance_hint`
- **Item:** `question / Id10085 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If the response is "YES", record the location where the drowning occurred –river/lake/sea/swimming pool – in the narrative section of the questionnaire. This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.If the response to Id10085 is "YES", questions Id10086–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10086.</span>`
- **Previous Text:** `<span style="color:blue">ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਵੇਰਵਾ ਵਾਲੇ ਹਿੱਸੇ ਵਿੱਚ ਉਹ ਥਾਂ ਦਰਜ ਕਰੋ ਜਿੱਥੇ ਡੁੱਬਣਾ ਹੋਇਆ ਸੀ - ਨਦੀ/ਝੀਲ/ਸਮੁੰਦਰ/ਸਵੀਮਿੰਗ ਪੂਲ। ਇਸ ਵਿੱਚ ਹਾਦਸੇ ਅਤੇ ਉਹ ਮਾਮਲੇ ਸ਼ਾਮਲ ਹਨ ਜਿੱਥੇ ਇਹ ਪਤਾ ਨਹੀਂ ਹੈ ਕਿ ਇਹ ਇੱਕ ਹਾਦਸਾ ਸੀ ਜਾਂ ਜਾਣਬੁੱਝ ਕੇ ਕੀਤੀ ਗਈ ਹਿੰਸਾ ਸੀ। ਜੇਕਰ Id10085 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10086–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10086 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If the answer is "Yes", record in the narrative section of the questionnaire the place where drowning occurred - river/lake/sea/swimming pool. This includes accidents and cases where it is not known whether it was an accident or intentional violence. If the answer to Id10085 is "Yes", questions Id10086–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10086.</span>`
- **Corrected Text:** `<span style="color:blue">ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਵੇਰਵਾ ਵਾਲੇ ਹਿੱਸੇ ਵਿੱਚ ਉਹ ਥਾਂ ਦਰਜ ਕਰੋ ਜਿੱਥੇ ਡੁੱਬਣਾ ਹੋਇਆ ਸੀ - ਨਦੀ/ਝੀਲ/ਸਮੁੰਦਰ/ਸਵੀਮਿੰਗ ਪੂਲ। ਇਸ ਵਿੱਚ ਹਾਦਸੇ ਅਤੇ ਉਹ ਮਾਮਲੇ ਸ਼ਾਮਲ ਹਨ ਜਿੱਥੇ ਇਹ ਪਤਾ ਨਹੀਂ ਹੈ ਕਿ ਇਹ ਇੱਕ ਹਾਦਸਾ ਸੀ ਜਾਂ ਜਾਣਬੁੱਝ ਕੇ ਕੀਤੀ ਗਈ ਹਿੰਸਾ ਸੀ। ਜੇਕਰ Id10085 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10086–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10086 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If the answer is "Yes", record in the description/narrative section of the questionnaire the place where the drowning occurred - river/lake/sea/swimming pool. This includes accidents and those cases where it is not known whether it was an accident or intentional violence. If the answer to Id10085 is "Yes", questions Id10086–Id10097 should be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10086.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M240. `question / Id10087 / guidance_hint`
- **Item:** `question / Id10087 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record "YES" in the case of dog bite, or injuries from an attack by another animal, and record the detail in the response to the next question. If "NO/DK/Ref", skip to Id10089.</span>`
- **Previous Text:** `<span style="color:blue">ਕੁੱਤੇ ਦੇ ਕੱਟਣ ਜਾਂ ਕਿਸੇ ਹੋਰ ਜਾਨਵਰ ਦੇ ਹਮਲੇ ਤੋਂ ਲੱਗੀਆਂ ਸੱਟਾਂ ਦੇ ਮਾਮਲੇ ਵਿੱਚ "ਹਾਂ" ਦਰਜ ਕਰੋ, ਅਤੇ ਅਗਲੇ ਸਵਾਲ ਦੇ ਜਵਾਬ ਵਿੱਚ ਵੇਰਵਾ ਦਰਜ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10089 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record "Yes" in the case of injuries from a dog bite or attack by another animal, and record the detail in the answer to the next question. If "No/Don't know/Refused to answer", go to Id10089.</span>`
- **Corrected Text:** `<span style="color:blue">ਕੁੱਤੇ ਦੇ ਕੱਟਣ ਜਾਂ ਕਿਸੇ ਹੋਰ ਜਾਨਵਰ ਦੇ ਹਮਲੇ ਤੋਂ ਲੱਗੀਆਂ ਸੱਟਾਂ ਦੇ ਮਾਮਲੇ ਵਿੱਚ "ਹਾਂ" ਦਰਜ ਕਰੋ, ਅਤੇ ਅਗਲੇ ਸਵਾਲ ਦੇ ਜਵਾਬ ਵਿੱਚ ਵੇਰਵਾ ਦਰਜ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10089 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In the case of injuries sustained from a dog bite or an attack by any other animal, record "Yes", and record the details in the answer to the next question. If "No/Don't know/Refused to answer", go to Id10089.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M241. `question / Id10089 / guidance_hint`
- **Item:** `question / Id10089 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Burn injuries resulting in death usually cover extensive parts of the body. If the response is "YES", then record the parts of the body affected by burns in the narrative section of the questionnaire.If the response to Id10089 is "YES", questions Id10091–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10091.</span>`
- **Previous Text:** `<span style="color:blue">ਸੜਨ ਕਾਰਨ ਹੋਣ ਵਾਲੀਆਂ ਸੱਟਾਂ, ਜਿਨ੍ਹਾਂ ਨਾਲ ਮੌਤ ਹੁੰਦੀ ਹੈ, ਉਹ ਅਕਸਰ ਸਰੀਰ ਦੇ ਵੱਡੇ ਹਿੱਸੇ 'ਤੇ ਫੈਲੀਆਂ ਹੁੰਦੀਆਂ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਵੇਰਵਾ ਵਾਲੇ ਹਿੱਸੇ ਵਿੱਚ ਸੜਨ ਨਾਲ ਪ੍ਰਭਾਵਿਤ ਸਰੀਰ ਦੇ ਅੰਗਾਂ ਨੂੰ ਦਰਜ ਕਰੋ। ਜੇਕਰ Id10089 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10091–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10091 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Injuries from burns that cause death are often spread over a large part of the body. If the answer is "Yes", record the body parts affected by burns in the narrative section of the questionnaire. If the answer to Id10089 is "Yes", questions Id10091–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10091.</span>`
- **Corrected Text:** `<span style="color:blue">ਸੜਨ ਕਾਰਨ ਹੋਣ ਵਾਲੀਆਂ ਸੱਟਾਂ, ਜਿਨ੍ਹਾਂ ਨਾਲ ਮੌਤ ਹੁੰਦੀ ਹੈ, ਉਹ ਅਕਸਰ ਸਰੀਰ ਦੇ ਵੱਡੇ ਹਿੱਸੇ 'ਤੇ ਫੈਲੀਆਂ ਹੁੰਦੀਆਂ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਵੇਰਵਾ ਵਾਲੇ ਹਿੱਸੇ ਵਿੱਚ ਸੜਨ ਨਾਲ ਪ੍ਰਭਾਵਿਤ ਸਰੀਰ ਦੇ ਅੰਗਾਂ ਨੂੰ ਦਰਜ ਕਰੋ। ਜੇਕਰ Id10089 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10091–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10091 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Injuries caused by burning, which lead to death, are often spread over a large part of the body. If the answer is "Yes", record the body parts affected by burns in the description/narrative section of the questionnaire. If the answer to Id10089 is "Yes", questions Id10091–Id10097 should be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10091.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M242. `question / Id10091 / guidance_hint`
- **Item:** `question / Id10091 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Use the local term for firearms, and record the response. If the response to Id10091 is "YES", questions Id10092–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10092.</span>`
- **Previous Text:** `<span style="color:blue">ਬੰਦੂਕ/ਅਸਲੇ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ, ਅਤੇ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ Id10091 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10092–Id10097 ਸਵਾਲ ਛੱਡ ਦਿਓ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10092 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Use the local term for gun/firearms, and record the answer. If the answer to Id10091 is "Yes", skip questions Id10092–Id10097. If the answer is "No/Don't know/Refused", go to Id10092.</span>`
- **Corrected Text:** `<span style="color:blue">ਬੰਦੂਕ/ਅਸਲੇ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ, ਅਤੇ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ Id10091 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10092–Id10097 ਸਵਾਲ ਛੱਡ ਦਿਓ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10092 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Use the local word for gun/ammunition (firearms), and record the answer. If the answer to Id10091 is "Yes", skip questions Id10092–Id10097. If the answer is "No/Don't know/Refused to answer", go to Id10092.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M243. `question / Id10092 / guidance_hint`
- **Item:** `question / Id10092 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The use of sharp instruments such as knife or sword should be recorded here. If the response to Id10092 is "YES", questions Id10093–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10093.</span>`
- **Previous Text:** `<span style="color:blue">ਚਾਕੂ ਜਾਂ ਤਲਵਾਰ ਵਰਗੇ ਤਿੱਖੇ ਹਥਿਆਰਾਂ ਦੀ ਵਰਤੋਂ ਇੱਥੇ ਦਰਜ ਕੀਤੀ ਜਾਣੀ ਚਾਹੀਦੀ ਹੈ। ਜੇਕਰ Id10092 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10093–Id10097 ਸਵਾਲ ਛੱਡ ਦਿਓ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10093 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Use of sharp weapons such as a knife or sword should be recorded here. If the answer to Id10092 is "Yes", skip questions Id10093–Id10097. If the answer is "No/Don't know/Refused", go to Id10093.</span>`
- **Corrected Text:** `<span style="color:blue">ਚਾਕੂ ਜਾਂ ਤਲਵਾਰ ਵਰਗੇ ਤਿੱਖੇ ਹਥਿਆਰਾਂ ਦੀ ਵਰਤੋਂ ਇੱਥੇ ਦਰਜ ਕੀਤੀ ਜਾਣੀ ਚਾਹੀਦੀ ਹੈ। ਜੇਕਰ Id10092 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10093–Id10097 ਸਵਾਲ ਛੱਡ ਦਿਓ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10093 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The use of sharp weapons such as a knife or sword should be recorded here. If the answer to Id10092 is "Yes", skip questions Id10093–Id10097. If the answer is "No/Don't know/Refused to answer", go to Id10093.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M244. `question / Id10093 / guidance_hint`
- **Item:** `question / Id10093 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Use the local term for choking of the neck by force, whether by hand, rope or other object. If the response to Id10093 is "YES", questions Id10094–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10096.</span>`
- **Previous Text:** `<span style="color:blue">ਜ਼ਬਰਦਸਤੀ ਗਲਾ ਘੁੱਟਣ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਵਰਤੋ, ਚਾਹੇ ਹੱਥ ਨਾਲ, ਰੱਸੀ ਨਾਲ ਜਾਂ ਕਿਸੇ ਹੋਰ ਚੀਜ਼ ਨਾਲ। ਜੇਕਰ Id10093 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10094–Id10097 ਸਵਾਲ ਛੱਡ ਦਿਓ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10096 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Use the local term for forceful strangulation, whether by hand, rope, or some other object. If the answer to Id10093 is "Yes", skip questions Id10094–Id10097. If the answer is "No/Don't know/Refused", go to Id10096.</span>`
- **Corrected Text:** `<span style="color:blue">ਜ਼ਬਰਦਸਤੀ ਗਲਾ ਘੁੱਟਣ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਵਰਤੋ, ਚਾਹੇ ਹੱਥ ਨਾਲ, ਰੱਸੀ ਨਾਲ ਜਾਂ ਕਿਸੇ ਹੋਰ ਚੀਜ਼ ਨਾਲ। ਜੇਕਰ Id10093 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10094–Id10097 ਸਵਾਲ ਛੱਡ ਦਿਓ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10096 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Use the local word for forcible strangulation/throttling, whether by hand, with a rope, or with any other object. If the answer to Id10093 is "Yes", skip questions Id10094–Id10097. If the answer is "No/Don't know/Refused to answer", go to Id10096.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M245. `question / Id10096 / guidance_hint`
- **Item:** `question / Id10096 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If the death was due to electric shock, record "YES" here. This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence. If the response to Id10096 is "YES", questions Id10094–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10094.</span>`
- **Previous Text:** `<span style="color:blue">ਜੇਕਰ ਮੌਤ ਬਿਜਲੀ ਦੇ ਝਟਕੇ (ਕਰੰਟ) ਕਾਰਨ ਹੋਈ ਸੀ, ਤਾਂ ਇੱਥੇ "ਹਾਂ" ਦਰਜ ਕਰੋ। ਇਸ ਵਿੱਚ ਹਾਦਸੇ ਅਤੇ ਉਹ ਮਾਮਲੇ ਸ਼ਾਮਲ ਹਨ ਜਿੱਥੇ ਇਹ ਪਤਾ ਨਹੀਂ ਹੈ ਕਿ ਇਹ ਇੱਕ ਹਾਦਸਾ ਸੀ ਜਾਂ ਜਾਣਬੁੱਝ ਕੇ ਕੀਤੀ ਗਈ ਹਿੰਸਾ ਸੀ। ਜੇਕਰ Id10096 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10094–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10094 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If death occurred due to electric shock (current), record "Yes" here. This includes accidents and cases where it is not known whether it was an accident or intentional violence. If the answer to Id10096 is "Yes", questions Id10094–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10094.</span>`
- **Corrected Text:** `<span style="color:blue">ਜੇਕਰ ਮੌਤ ਬਿਜਲੀ ਦੇ ਝਟਕੇ (ਕਰੰਟ) ਕਾਰਨ ਹੋਈ ਸੀ, ਤਾਂ ਇੱਥੇ "ਹਾਂ" ਦਰਜ ਕਰੋ। ਇਸ ਵਿੱਚ ਹਾਦਸੇ ਅਤੇ ਉਹ ਮਾਮਲੇ ਸ਼ਾਮਲ ਹਨ ਜਿੱਥੇ ਇਹ ਪਤਾ ਨਹੀਂ ਹੈ ਕਿ ਇਹ ਇੱਕ ਹਾਦਸਾ ਸੀ ਜਾਂ ਜਾਣਬੁੱਝ ਕੇ ਕੀਤੀ ਗਈ ਹਿੰਸਾ ਸੀ। ਜੇਕਰ Id10096 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10094–Id10097 ਛੱਡ ਦਿੱਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10094 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If the death occurred due to an electric shock (current), record "Yes" here. This includes accidents and those cases where it is not known whether it was an accident or intentional violence. If the answer to Id10096 is "Yes", questions Id10094–Id10097 should be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10094.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M246. `question / Id10104 / guidance_hint`
- **Item:** `question / Id10104 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Crying is a sign of breathing. If a baby cried at birth, it indicates that the baby was alive at birth. In some instances, the baby may not cry but still there may be a visible breathing effort, but this may be difficult to observe. Hence the reliance on the cry at birth, to signify breathing, and therefore life. There is a separate question on breathing later on in this section. This question only pertains to crying. This is an important filter question, as a negative response will point towards a stillbirth. Stillbirth refers to babies born with no signs of life at or after 28 weeks of gestation. Fetal death before 28 weeks is regarded as abortion or miscarriage. If "NO/DK/Ref", skip to Id10377. If "YES", proceed with the next question.</span>`
- **Previous Text:** `<span style="color:blue">ਰੋਣਾ ਸਾਹ ਦੀ ਨਿਸ਼ਾਨੀ ਹੈ। ਜੇਕਰ ਬੱਚਾ ਜਨਮ ਵੇਲੇ ਰੋਇਆ ਸੀ, ਤਾਂ ਇਸ ਤੋਂ ਪਤਾ ਲੱਗਦਾ ਹੈ ਕਿ ਬੱਚਾ ਜਨਮ ਵੇਲੇ ਜਿਊਂਦਾ ਸੀ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਬੱਚਾ ਨਾ ਰੋਵੇ ਪਰ ਫਿਰ ਵੀ ਸਾਹ ਲੈਣ ਦਾ ਜਤਨ ਦਿਖਾਈ ਦੇਵੇ, ਪਰ ਇਸਨੂੰ ਦੇਖਣਾ ਔਖਾ ਹੋ ਸਕਦਾ ਹੈ। ਇਸ ਲਈ ਸਾਹ, ਅਤੇ ਇਸ ਕਰਕੇ ਜ਼ਿੰਦਗੀ ਨੂੰ ਦਰਸਾਉਣ ਲਈ ਜਨਮ ਵੇਲੇ ਰੋਣ 'ਤੇ ਭਰੋਸਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। ਇਸ ਭਾਗ ਵਿੱਚ ਅੱਗੇ ਜਾ ਕੇ ਸਾਹ ਬਾਰੇ ਇੱਕ ਵੱਖਰਾ ਸਵਾਲ ਹੈ। ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਰੋਣ ਨਾਲ ਸੰਬੰਧਿਤ ਹੈ। ਇਹ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਫਿਲਟਰ ਸਵਾਲ ਹੈ, ਕਿਉਂਕਿ ਨਾਂਹ-ਪੱਖੀ ਜਵਾਬ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰੇਗਾ। ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ ਤੋਂ ਭਾਵ ਹੈ ਗਰਭ ਅਵਸਥਾ ਦੇ 28 ਹਫ਼ਤਿਆਂ ਵਿੱਚ ਜਾਂ ਉਸ ਤੋਂ ਬਾਅਦ ਜੀਵਨ ਦੇ ਕੋਈ ਲੱਛਣ ਨਾ ਹੋਣ ਦੇ ਨਾਲ ਪੈਦਾ ਹੋਏ ਬੱਚੇ। 28 ਹਫ਼ਤਿਆਂ ਤੋਂ ਪਹਿਲਾਂ ਗਰਭ ਵਿੱਚ ਮੌਤ ਨੂੰ ਗਰਭਪਾਤ ਜਾਂ ਗਰਭ ਡਿੱਗਣਾ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ", ਤਾਂ Id10377 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਹਾਂ", ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Crying is a sign of breathing. If the baby cried at birth, this shows the baby was alive at birth. In some cases, the baby might not cry yet still show an effort to breathe, however this can be difficult to observe. Therefore crying at birth is relied upon to indicate breathing, and hence life. Later in this section there is a separate question about breathing. This question relates solely to crying. This is an important filter question, because a negative answer will point toward a stillbirth. Stillbirth means babies born at or after 28 weeks of pregnancy without any signs of life. Death in the womb before 28 weeks is considered abortion or miscarriage. If "No/Don't know/Refused", go to Id10377. If "Yes", proceed to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">ਰੋਣਾ ਸਾਹ ਦੀ ਨਿਸ਼ਾਨੀ ਹੈ। ਜੇਕਰ ਬੱਚਾ ਜਨਮ ਵੇਲੇ ਰੋਇਆ ਸੀ, ਤਾਂ ਇਸ ਤੋਂ ਪਤਾ ਲੱਗਦਾ ਹੈ ਕਿ ਬੱਚਾ ਜਨਮ ਵੇਲੇ ਜਿਊਂਦਾ ਸੀ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਬੱਚਾ ਨਾ ਰੋਵੇ ਪਰ ਫਿਰ ਵੀ ਸਾਹ ਲੈਣ ਦਾ ਜਤਨ ਦਿਖਾਈ ਦੇਵੇ, ਪਰ ਇਸਨੂੰ ਦੇਖਣਾ ਔਖਾ ਹੋ ਸਕਦਾ ਹੈ। ਇਸ ਲਈ ਸਾਹ, ਅਤੇ ਇਸ ਕਰਕੇ ਜ਼ਿੰਦਗੀ ਨੂੰ ਦਰਸਾਉਣ ਲਈ ਜਨਮ ਵੇਲੇ ਰੋਣ 'ਤੇ ਭਰੋਸਾ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। ਇਸ ਭਾਗ ਵਿੱਚ ਅੱਗੇ ਜਾ ਕੇ ਸਾਹ ਬਾਰੇ ਇੱਕ ਵੱਖਰਾ ਸਵਾਲ ਹੈ। ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਰੋਣ ਨਾਲ ਸੰਬੰਧਿਤ ਹੈ। ਇਹ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਫਿਲਟਰ ਸਵਾਲ ਹੈ, ਕਿਉਂਕਿ ਨਾਂਹ-ਪੱਖੀ ਜਵਾਬ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰੇਗਾ। ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ ਤੋਂ ਭਾਵ ਹੈ ਗਰਭ ਅਵਸਥਾ ਦੇ 28 ਹਫ਼ਤਿਆਂ ਵਿੱਚ ਜਾਂ ਉਸ ਤੋਂ ਬਾਅਦ ਜੀਵਨ ਦੇ ਕੋਈ ਲੱਛਣ ਨਾ ਹੋਣ ਦੇ ਨਾਲ ਪੈਦਾ ਹੋਏ ਬੱਚੇ। 28 ਹਫ਼ਤਿਆਂ ਤੋਂ ਪਹਿਲਾਂ ਗਰਭ ਵਿੱਚ ਮੌਤ ਨੂੰ ਗਰਭਪਾਤ ਜਾਂ ਗਰਭ ਡਿੱਗਣਾ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ", ਤਾਂ Id10377 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਹਾਂ", ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Crying is a sign of breathing. If the baby cried at birth, this indicates that the baby was alive at birth. In some cases, it is possible that the baby does not cry yet breathing effort is still visible, but this can be difficult to observe. Therefore, crying at birth is relied upon to indicate breathing, and consequently life. Further ahead in this section there is a separate question about breathing. This question relates only to crying. This is an important filter question, because a negative answer will point towards a stillbirth (a baby being born dead). Stillbirth means babies born at or after 28 weeks of pregnancy with no signs of life. Death in the womb before 28 weeks is considered an abortion or miscarriage. If "No/Don't know/Refused to answer", go to Id10377. If "Yes", go to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M247. `question / Id10106 / guidance_hint`
- **Item:** `question / Id10106 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is relevant for both potential responses to the previous question. If the answer to Id10105 was "YES", then this question aims to confirm the timing. If the baby cried immediately, record as “0” (zero) minutes. However, if the cry was delayed, then the time it took between birth and the first cry is a helpful indicator to assess whether the baby died from events that occurred during labour or delivery. Probe carefully to find out the time and record in minutes. A valid response is between 0–60 minutes. If the respondent can’t recall the exact time interval between the birth and the first cry, prompt and record according to what is medically relevant to capture: if baby cried approximately within 5 minutes (interviewer to enter 4 minutes); or if baby cried approximately after more than 5 minutes (interviewer to enter 6 minutes). For “don’t know”, enter “99”. For “refused to answer”, enter “88”. If the respondent states that the baby never cried, revert back to Id10104 and enter the correct response.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਪਿਛਲੇ ਸਵਾਲ ਦੇ ਦੋਵਾਂ ਸੰਭਾਵਿਤ ਜਵਾਬਾਂ ਲਈ ਢੁਕਵਾਂ ਹੈ। ਜੇਕਰ Id10105 ਦਾ ਜਵਾਬ "ਹਾਂ" ਸੀ, ਤਾਂ ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਸਮੇਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨਾ ਹੈ। ਜੇਕਰ ਬੱਚਾ ਤੁਰੰਤ ਰੋਇਆ ਸੀ, ਤਾਂ “0” (ਸਿਫ਼ਰ) ਮਿੰਟ ਦਰਜ ਕਰੋ। ਪਰ, ਜੇਕਰ ਰੋਣ ਵਿੱਚ ਦੇਰੀ ਹੋਈ ਸੀ, ਤਾਂ ਜਨਮ ਅਤੇ ਪਹਿਲੀ ਵਾਰ ਰੋਣ ਵਿਚਕਾਰ ਲੱਗਿਆ ਸਮਾਂ ਇਹ ਸਮਝਣ ਲਈ ਮਦਦਗਾਰ ਸੰਕੇਤ ਹੈ ਕਿ ਕੀ ਬੱਚੇ ਦੀ ਮੌਤ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਜਾਂ ਜਣੇਪਾ ਦੌਰਾਨ ਹੋਈਆਂ ਘਟਨਾਵਾਂ ਕਾਰਨ ਹੋਈ ਸੀ। ਸਮਾਂ ਪਤਾ ਕਰਨ ਲਈ ਧਿਆਨ ਨਾਲ ਪੁੱਛੋ ਅਤੇ ਮਿੰਟਾਂ ਵਿੱਚ ਦਰਜ ਕਰੋ। ਸਹੀ ਜਵਾਬ 0–60 ਮਿੰਟ ਦੇ ਵਿਚਕਾਰ ਹੈ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਨਮ ਅਤੇ ਪਹਿਲੀ ਵਾਰ ਰੋਣ ਵਿਚਕਾਰਲਾ ਠੀਕ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾਉਂਦਾ, ਤਾਂ ਪੁੱਛੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਜੋ ਜਾਣਕਾਰੀ ਦਰਜ ਕਰਨੀ ਜ਼ਰੂਰੀ ਹੈ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ: ਜੇਕਰ ਬੱਚਾ ਲਗਭਗ 5 ਮਿੰਟ ਦੇ ਅੰਦਰ ਰੋਇਆ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਮਿੰਟ ਦਰਜ ਕਰੇ); ਜਾਂ ਜੇਕਰ ਬੱਚਾ ਲਗਭਗ 5 ਮਿੰਟ ਤੋਂ ਬਾਅਦ ਰੋਇਆ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 6 ਮਿੰਟ ਦਰਜ ਕਰੇ)। "ਪਤਾ ਨਹੀਂ" ਲਈ, “99” ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਲਈ, “88” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦੱਸਦਾ ਹੈ ਕਿ ਬੱਚਾ ਕਦੇ ਨਹੀਂ ਰੋਇਆ ਸੀ, ਤਾਂ ਵਾਪਸ Id10104 'ਤੇ ਜਾਓ ਅਤੇ ਸਹੀ ਜਵਾਬ ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is relevant to both possible answers to the previous question. If the answer to Id10105 was "Yes", the purpose of this question is to confirm the timing. If the baby cried immediately, enter “0” (zero) minutes. However, if crying was delayed, the time elapsed between birth and the first cry is a helpful indicator for understanding whether the baby's death was caused by events occurring during labour pains or delivery. Probe carefully to find out the time and enter in minutes. A valid answer is between 0–60 minutes. If the respondent cannot recall the exact time between birth and first cry, probe and enter according to the information medically required to be recorded: if the baby cried within approximately 5 minutes (interviewer should enter 4 minutes); or if the baby cried after approximately 5 minutes (interviewer should enter 6 minutes). For "Don't know", enter “99”. For "Refused to answer", enter “88”. If the respondent states the baby never cried, go back to Id10104 and enter the right answer.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਪਿਛਲੇ ਸਵਾਲ ਦੇ ਦੋਵਾਂ ਸੰਭਾਵਿਤ ਜਵਾਬਾਂ ਲਈ ਢੁਕਵਾਂ ਹੈ। ਜੇਕਰ Id10105 ਦਾ ਜਵਾਬ "ਹਾਂ" ਸੀ, ਤਾਂ ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਸਮੇਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨਾ ਹੈ। ਜੇਕਰ ਬੱਚਾ ਤੁਰੰਤ ਰੋਇਆ ਸੀ, ਤਾਂ “0” (ਸਿਫ਼ਰ) ਮਿੰਟ ਦਰਜ ਕਰੋ। ਪਰ, ਜੇਕਰ ਰੋਣ ਵਿੱਚ ਦੇਰੀ ਹੋਈ ਸੀ, ਤਾਂ ਜਨਮ ਅਤੇ ਪਹਿਲੀ ਵਾਰ ਰੋਣ ਵਿਚਕਾਰ ਲੱਗਿਆ ਸਮਾਂ ਇਹ ਸਮਝਣ ਲਈ ਮਦਦਗਾਰ ਸੰਕੇਤ ਹੈ ਕਿ ਕੀ ਬੱਚੇ ਦੀ ਮੌਤ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਜਾਂ ਜਣੇਪੇ ਦੌਰਾਨ ਹੋਈਆਂ ਘਟਨਾਵਾਂ ਕਾਰਨ ਹੋਈ ਸੀ। ਸਮਾਂ ਪਤਾ ਕਰਨ ਲਈ ਧਿਆਨ ਨਾਲ ਪੁੱਛੋ ਅਤੇ ਮਿੰਟਾਂ ਵਿੱਚ ਦਰਜ ਕਰੋ। ਸਹੀ ਜਵਾਬ 0–60 ਮਿੰਟ ਦੇ ਵਿਚਕਾਰ ਹੈ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਜਨਮ ਅਤੇ ਪਹਿਲੀ ਵਾਰ ਰੋਣ ਵਿਚਕਾਰਲਾ ਠੀਕ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾਉਂਦਾ, ਤਾਂ ਪੁੱਛੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਜੋ ਜਾਣਕਾਰੀ ਦਰਜ ਕਰਨੀ ਜ਼ਰੂਰੀ ਹੈ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ: ਜੇਕਰ ਬੱਚਾ ਲਗਭਗ 5 ਮਿੰਟ ਦੇ ਅੰਦਰ ਰੋਇਆ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਮਿੰਟ ਦਰਜ ਕਰੇ); ਜਾਂ ਜੇਕਰ ਬੱਚਾ ਲਗਭਗ 5 ਮਿੰਟ ਤੋਂ ਬਾਅਦ ਰੋਇਆ ਸੀ (ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 6 ਮਿੰਟ ਦਰਜ ਕਰੇ)। "ਪਤਾ ਨਹੀਂ" ਲਈ, “99” ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ, “88” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦੱਸਦਾ ਹੈ ਕਿ ਬੱਚਾ ਕਦੇ ਨਹੀਂ ਰੋਇਆ ਸੀ, ਤਾਂ ਵਾਪਸ Id10104 'ਤੇ ਜਾਓ ਅਤੇ ਸਹੀ ਜਵਾਬ ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is relevant for both possible answers to the previous question. If the answer to Id10105 was "Yes", the purpose of this question is to confirm the time. If the baby cried immediately, enter “0” (zero) minutes. However, if there was a delay in crying, the time elapsed between birth and crying for the first time is a helpful indication to understand whether the baby's death was caused by labour pains or events occurring during childbirth/delivery. Ask carefully to find out the time and record it in minutes. A valid/correct answer is between 0–60 minutes. If the respondent cannot recall the exact time between birth and crying for the first time, ask and record according to what information is medically necessary to record: if the baby cried within approximately 5 minutes (interviewer should enter 4 minutes); or if the baby cried after approximately 5 minutes (interviewer should enter 6 minutes). For "Don't know", enter “99”. For "Refused to answer", enter “88”. If the respondent states that the baby never cried, go back to Id10104 and record the correct answer.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: quotes non-canonical `'Refused'` string instead of exact `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M248. `question / Id10110 / guidance_hint`
- **Item:** `question / Id10110 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If the response to this question is "YES", it confirms that this was a live birth. As mentioned earlier, although the baby may not have cried at birth, the birth attendant or mother may have noticed a breathing effort. This question helps to understand if the infant was stillborn or alive at the time of birth. In some instances, there may be some hesitation or confusion on the part of the respondent, in the response to the previous question. This question helps also to confirm the presence of an effort at breathing, which may have been observed in the form of movement of the chest wall, or neck muscles or nostrils. These are subtle signs. A slight effort at breathing is a sign of life, and it distinguishes between live and stillbirth. If the answer is "NO", it is an important negative response, which could lead to the diagnosis of stillbirth. Hence, any negative, "DK/Ref" response should be clarified and confirmed. If "NO/DK/Ref" skip to Id10114.</span>`
- **Previous Text:** `<span style="color:blue">ਜੇਕਰ ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਇਹ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ ਕਿ ਇਹ ਜਿਊਂਦਾ ਜਨਮ ਸੀ। ਜਿਵੇਂ ਕਿ ਪਹਿਲਾਂ ਦੱਸਿਆ ਗਿਆ ਹੈ, ਭਾਵੇਂ ਬੱਚਾ ਜਨਮ ਵੇਲੇ ਨਾ ਰੋਇਆ ਹੋਵੇ, ਪਰ ਜਣੇਪਾ ਕਰਾਉਣ ਵਾਲੇ ਜਾਂ ਮਾਂ ਨੇ ਸਾਹ ਲੈਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਦੇਖੀ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਸਵਾਲ ਇਹ ਸਮਝਣ ਵਿੱਚ ਮਦਦ ਕਰਦਾ ਹੈ ਕਿ ਕੀ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਿਆ ਸੀ ਜਾਂ ਜਨਮ ਸਮੇਂ ਜਿਊਂਦਾ ਸੀ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਪਿਛਲੇ ਸਵਾਲ ਦੇ ਜਵਾਬ ਵਿੱਚ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵੱਲੋਂ ਕੁਝ ਝਿਜਕ ਜਾਂ ਉਲਝਣ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਸਵਾਲ ਸਾਹ ਲੈਣ ਦੇ ਜਤਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਵਿੱਚ ਵੀ ਮਦਦ ਕਰਦਾ ਹੈ, ਜੋ ਕਿ ਛਾਤੀ ਦੀ ਹਿਲਜੁਲ, ਜਾਂ ਗਰਦਨ ਦੀਆਂ ਮਾਸਪੇਸ਼ੀਆਂ ਜਾਂ ਨਾਸਾਂ ਦੇ ਫਰਕਣ ਦੇ ਰੂਪ ਵਿੱਚ ਦੇਖਿਆ ਗਿਆ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਬਰੀਕ ਸੰਕੇਤ ਹਨ। ਸਾਹ ਲੈਣ ਦੀ ਮਾੜੀ ਜਿਹੀ ਕੋਸ਼ਿਸ਼ ਵੀ ਜੀਵਨ ਦਾ ਸੰਕੇਤ ਹੈ, ਅਤੇ ਇਹ ਜਿਊਂਦੇ ਜਨਮ ਅਤੇ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣ ਵਿੱਚ ਫ਼ਰਕ ਕਰਦੀ ਹੈ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ ਇਹ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਨਾਂਹ-ਪੱਖੀ ਜਵਾਬ ਹੈ, ਜੋ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣ ਦੇ ਨਤੀਜੇ ਵੱਲ ਲੈ ਜਾ ਸਕਦਾ ਹੈ। ਇਸ ਲਈ, ਕਿਸੇ ਵੀ ਨਾਂਹ-ਪੱਖੀ, "ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਵਾਲੇ ਜਵਾਬ ਨੂੰ ਸਪੱਸ਼ਟ ਅਤੇ ਪੁਸ਼ਟ ਕੀਤਾ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੋਵੇ ਤਾਂ Id10114 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If the answer to this question is "Yes", it confirms that it was a live birth. As mentioned earlier, even if the baby did not cry at birth, the birth attendant or mother might have observed an attempt to breathe. This question helps understand whether a stillborn baby was born or whether the baby was alive at birth. In some cases, there may be some hesitation or confusion from the respondent in answering the previous question. This question also helps confirm an effort to breathe, which might have been observed in the form of chest movement, or movement of neck muscles or flaring of nostrils. These are subtle signs. Even a slight attempt to breathe is a sign of life, and distinguishes between a live birth and a stillbirth. If the answer is "No", this is an important negative answer, which may lead to a stillbirth conclusion. Therefore, any negative, "Don't know/Refused" answer must be clarified and confirmed. If "No/Don't know/Refused" go to Id10114.</span>`
- **Corrected Text:** `<span style="color:blue">ਜੇਕਰ ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਇਹ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ ਕਿ ਇਹ ਜਿਊਂਦਾ ਜਨਮ ਸੀ। ਜਿਵੇਂ ਕਿ ਪਹਿਲਾਂ ਦੱਸਿਆ ਗਿਆ ਹੈ, ਭਾਵੇਂ ਬੱਚਾ ਜਨਮ ਵੇਲੇ ਨਾ ਰੋਇਆ ਹੋਵੇ, ਪਰ ਜਣੇਪਾ ਕਰਾਉਣ ਵਾਲੇ ਜਾਂ ਮਾਂ ਨੇ ਸਾਹ ਲੈਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਦੇਖੀ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਸਵਾਲ ਇਹ ਸਮਝਣ ਵਿੱਚ ਮਦਦ ਕਰਦਾ ਹੈ ਕਿ ਕੀ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਿਆ ਸੀ ਜਾਂ ਜਨਮ ਸਮੇਂ ਜਿਊਂਦਾ ਸੀ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਪਿਛਲੇ ਸਵਾਲ ਦੇ ਜਵਾਬ ਵਿੱਚ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵੱਲੋਂ ਕੁਝ ਝਿਜਕ ਜਾਂ ਉਲਝਣ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਸਵਾਲ ਸਾਹ ਲੈਣ ਦੇ ਜਤਨ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਵਿੱਚ ਵੀ ਮਦਦ ਕਰਦਾ ਹੈ, ਜੋ ਕਿ ਛਾਤੀ ਦੀ ਹਿਲਜੁਲ, ਜਾਂ ਗਰਦਨ ਦੀਆਂ ਮਾਸਪੇਸ਼ੀਆਂ ਜਾਂ ਨਾਸਾਂ ਦੇ ਫਰਕਣ ਦੇ ਰੂਪ ਵਿੱਚ ਦੇਖਿਆ ਗਿਆ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਬਰੀਕ ਸੰਕੇਤ ਹਨ। ਸਾਹ ਲੈਣ ਦੀ ਮਾੜੀ ਜਿਹੀ ਕੋਸ਼ਿਸ਼ ਵੀ ਜੀਵਨ ਦਾ ਸੰਕੇਤ ਹੈ, ਅਤੇ ਇਹ ਜਿਊਂਦੇ ਜਨਮ ਅਤੇ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣ ਵਿੱਚ ਫ਼ਰਕ ਕਰਦੀ ਹੈ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ ਇਹ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਨਾਂਹ-ਪੱਖੀ ਜਵਾਬ ਹੈ, ਜੋ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣ ਦੇ ਨਤੀਜੇ ਵੱਲ ਲੈ ਜਾ ਸਕਦਾ ਹੈ। ਇਸ ਲਈ, ਕਿਸੇ ਵੀ ਨਾਂਹ-ਪੱਖੀ, "ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਵਾਲੇ ਜਵਾਬ ਨੂੰ ਸਪੱਸ਼ਟ ਅਤੇ ਪੁਸ਼ਟ ਕੀਤਾ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੋਵੇ ਤਾਂ Id10114 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If the answer to this question is "Yes", it confirms that this was a live birth. As mentioned earlier, even if the baby did not cry at birth, the birth attendant or the mother may have observed an attempt to breathe. This question helps in understanding whether a dead baby was born (stillbirth) or was alive at the time of birth. In some cases, there may be some hesitation or confusion from the respondent in answering the previous question. This question also helps to confirm breathing effort, which may have been observed in the form of chest movement, or neck muscles or flaring/twitching of the nostrils. These are subtle signs. Even a slight attempt to breathe is a sign of life, and it distinguishes between a live birth and a stillbirth. If the answer is "No", this is an important negative answer, which can lead to an outcome of stillbirth. Therefore, any negative, "Don't know/Refused to answer" response should be clarified and confirmed. If it is "No/Don't know/Refused to answer", go to Id10114.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M249. `question / Id10113 / guidance_hint`
- **Item:** `question / Id10113 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">The provision of special attention to assist with breathing at birth is indicative of there being a serious problem with the health of the newborn. Assistance could be in the form of stimulation/rubbing of the back/buttocks, chest compression, or oral resuscitation. This would be readily recalled by the respondent, and should be confirmed in there is a positive response. Assistance to breathe could have been provided for both stillbirths as well as live births with delayed/difficult breathing, so the response needs to be taken in conjunction with the responses to previous questions.</span>`
- **Previous Text:** `<span style="color:blue">ਜਨਮ ਵੇਲੇ ਸਾਹ ਲੈਣ ਵਿੱਚ ਮਦਦ ਲਈ ਵਿਸ਼ੇਸ਼ ਧਿਆਨ ਦੇਣਾ ਇਸ ਗੱਲ ਦਾ ਸੰਕੇਤ ਹੈ ਕਿ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਸਿਹਤ ਵਿੱਚ ਕੋਈ ਗੰਭੀਰ ਸਮੱਸਿਆ ਸੀ। ਮਦਦ ਪਿੱਠ/ਚੂਲ੍ਹਿਆਂ ਨੂੰ ਹਲਕਾ ਥਪਥਪਾਉਣ/ਮਲਣ, ਛਾਤੀ ਦਬਾਉਣ (chest compression), ਜਾਂ ਮੂੰਹ ਰਾਹੀਂ ਸਾਹ ਦੇਣ ਦੇ ਰੂਪ ਵਿੱਚ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਆਸਾਨੀ ਨਾਲ ਯਾਦ ਆ ਜਾਵੇਗਾ, ਅਤੇ ਹਾਂ-ਪੱਖੀ ਜਵਾਬ ਮਿਲਣ 'ਤੇ ਇਸ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਜਾਣੀ ਚਾਹੀਦੀ ਹੈ। ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ ਅਤੇ ਦੇਰੀ ਨਾਲ/ਮੁਸ਼ਕਲ ਨਾਲ ਸਾਹ ਲੈਣ ਵਾਲੇ ਜਿਊਂਦੇ ਜਨਮੇ ਬੱਚਿਆਂ ਦੋਵਾਂ ਲਈ ਸਾਹ ਲੈਣ ਵਿੱਚ ਮਦਦ ਦਿੱਤੀ ਗਈ ਹੋ ਸਕਦੀ ਹੈ, ਇਸ ਲਈ ਇਸ ਜਵਾਬ ਨੂੰ ਪਿਛਲੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬਾਂ ਨਾਲ ਮਿਲਾ ਕੇ ਦੇਖਣ ਦੀ ਲੋੜ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Giving special attention to assist breathing at birth is an indication that there was a serious problem in the newborn's health. Assistance may be in the form of gently patting/rubbing the back/buttocks, pressing the chest (chest compression), or giving mouth-to-mouth breathing. This will be easily recalled by the respondent, and if a positive answer is obtained it should be confirmed. Breathing assistance might have been given for both stillbirth and live-born babies with delayed/difficult breathing, so this answer needs to be viewed together with answers to the preceding questions.</span>`
- **Corrected Text:** `<span style="color:blue">ਜਨਮ ਵੇਲੇ ਸਾਹ ਲੈਣ ਵਿੱਚ ਮਦਦ ਲਈ ਵਿਸ਼ੇਸ਼ ਧਿਆਨ ਦੇਣਾ ਇਸ ਗੱਲ ਦਾ ਸੰਕੇਤ ਹੈ ਕਿ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਸਿਹਤ ਵਿੱਚ ਕੋਈ ਗੰਭੀਰ ਸਮੱਸਿਆ ਸੀ। ਮਦਦ ਪਿੱਠ/ਚਿੱਤੜਾਂ ਨੂੰ ਹਲਕਾ ਥਪਥਪਾਉਣ/ਮਲਣ, ਛਾਤੀ ਦਬਾਉਣ, ਜਾਂ ਮੂੰਹ ਰਾਹੀਂ ਸਾਹ ਦੇਣ ਦੇ ਰੂਪ ਵਿੱਚ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਆਸਾਨੀ ਨਾਲ ਯਾਦ ਆ ਜਾਵੇਗਾ, ਅਤੇ ਹਾਂ-ਪੱਖੀ ਜਵਾਬ ਮਿਲਣ 'ਤੇ ਇਸ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਜਾਣੀ ਚਾਹੀਦੀ ਹੈ। ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ ਅਤੇ ਦੇਰੀ ਨਾਲ/ਮੁਸ਼ਕਲ ਨਾਲ ਸਾਹ ਲੈਣ ਵਾਲੇ ਜਿਊਂਦੇ ਜਨਮੇ ਬੱਚਿਆਂ ਦੋਵਾਂ ਲਈ ਸਾਹ ਲੈਣ ਵਿੱਚ ਮਦਦ ਦਿੱਤੀ ਗਈ ਹੋ ਸਕਦੀ ਹੈ, ਇਸ ਲਈ ਇਸ ਜਵਾਬ ਨੂੰ ਪਿਛਲੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬਾਂ ਨਾਲ ਮਿਲਾ ਕੇ ਦੇਖਣ ਦੀ ਲੋੜ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Giving special attention to help with breathing at the time of birth is an indication that there was a serious problem in the newborn baby's health. Help may be in the form of light patting/rubbing of the back/buttocks, pressing the chest, or giving breath through the mouth. The respondent will easily remember this, and upon receiving an affirmative answer it should be confirmed/probed. Help in breathing may have been given for both a stillborn delivery (giving birth to a dead baby) and live-born babies breathing late/with difficulty, therefore this answer needs to be viewed in combination with the answers to previous questions.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `chest, compression` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script.; Round 2: replace homograph 'ਪਿੱਠ/ਚੂਲ੍ਹਿਆਂ' with 'ਪਿੱਠ/ਚਿੱਤੜਾਂ'. (BT note: Parenthetical English '(chest compression)' retained.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M250. `question / Id10114 / guidance_hint`
- **Item:** `question / Id10114 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question serves to finally determine if the baby was born alive or dead. This question is to be asked only if the responses to Id10104; Id10109; and Id10110 are any combination of "NO/DK/Ref". A "YES" response to this question would indicate that the baby was born dead. In which case, the "YES" response would need to be followed up with questions Id10115 and Id10116; and subsequent instructions after Id10116.On the other hand, there may be a possibility that despite the nature of answers to previous questions, the respondent may say "NO", (i.e. the baby was not born dead), in this case, proceed to the next question i.e. Id10115.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਅੰਤ ਵਿੱਚ ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਹੈ ਕਿ ਬੱਚਾ ਜਿਊਂਦਾ ਜੰਮਿਆ ਸੀ ਜਾਂ ਮਰਿਆ ਹੋਇਆ। ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਉਦੋਂ ਹੀ ਪੁੱਛਿਆ ਜਾਣਾ ਹੈ ਜੇਕਰ Id10104; Id10109; ਅਤੇ Id10110 ਦੇ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਦਾ ਕੋਈ ਮੇਲ ਹੋਣ। ਇਸ ਸਵਾਲ ਦਾ "ਹਾਂ" ਜਵਾਬ ਇਹ ਦਰਸਾਏਗਾ ਕਿ ਬੱਚਾ ਮਰਿਆ ਹੋਇਆ ਜੰਮਿਆ ਸੀ। ਅਜਿਹੀ ਸਥਿਤੀ ਵਿੱਚ, "ਹਾਂ" ਜਵਾਬ ਤੋਂ ਬਾਅਦ ਸਵਾਲ Id10115 ਅਤੇ Id10116; ਅਤੇ Id10116 ਤੋਂ ਬਾਅਦ ਦੀਆਂ ਅਗਲੀਆਂ ਹਦਾਇਤਾਂ ਵੱਲ ਵਧਣ ਦੀ ਲੋੜ ਹੋਵੇਗੀ। ਦੂਜੇ ਪਾਸੇ, ਇਹ ਸੰਭਾਵਨਾ ਹੋ ਸਕਦੀ ਹੈ ਕਿ ਪਿਛਲੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬਾਂ ਦੇ ਬਾਵਜੂਦ, ਜਵਾਬ ਦੇਣ ਵਾਲਾ "ਨਹੀਂ" ਕਹਿ ਸਕਦਾ ਹੈ (ਭਾਵ ਬੱਚਾ ਮਰਿਆ ਹੋਇਆ ਨਹੀਂ ਜੰਮਿਆ ਸੀ), ਇਸ ਸਥਿਤੀ ਵਿੱਚ, ਅਗਲੇ ਸਵਾਲ ਯਾਨੀ Id10115 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is finally to find out whether the baby was born alive or dead (stillborn). This question is to be asked only if the answers to Id10104; Id10109; and Id10110 are any combination of "No/Don't know/Refused". A "Yes" answer to this question will indicate that the baby was stillborn. In such a case, after a "Yes" answer one will need to proceed to questions Id10115 and Id10116; and the subsequent instructions following Id10116. On the other hand, it is possible that despite the answers to the previous questions, the respondent might say "No" (meaning the baby was not stillborn), in which case go to the next question, i.e. Id10115.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਅੰਤ ਵਿੱਚ ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਹੈ ਕਿ ਬੱਚਾ ਜਿਊਂਦਾ ਜੰਮਿਆ ਸੀ ਜਾਂ ਮਰਿਆ ਹੋਇਆ। ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਉਦੋਂ ਹੀ ਪੁੱਛਿਆ ਜਾਣਾ ਹੈ ਜੇਕਰ Id10104; Id10109; ਅਤੇ Id10110 ਦੇ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਦਾ ਕੋਈ ਮੇਲ ਹੋਣ। ਇਸ ਸਵਾਲ ਦਾ "ਹਾਂ" ਜਵਾਬ ਇਹ ਦਰਸਾਏਗਾ ਕਿ ਬੱਚਾ ਮਰਿਆ ਹੋਇਆ ਜੰਮਿਆ ਸੀ। ਅਜਿਹੀ ਸਥਿਤੀ ਵਿੱਚ, "ਹਾਂ" ਜਵਾਬ ਤੋਂ ਬਾਅਦ ਸਵਾਲ Id10115 ਅਤੇ Id10116; ਅਤੇ Id10116 ਤੋਂ ਬਾਅਦ ਦੀਆਂ ਅਗਲੀਆਂ ਹਦਾਇਤਾਂ ਵੱਲ ਵਧਣ ਦੀ ਲੋੜ ਹੋਵੇਗੀ। ਦੂਜੇ ਪਾਸੇ, ਇਹ ਸੰਭਾਵਨਾ ਹੋ ਸਕਦੀ ਹੈ ਕਿ ਪਿਛਲੇ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬਾਂ ਦੇ ਬਾਵਜੂਦ, ਜਵਾਬ ਦੇਣ ਵਾਲਾ "ਨਹੀਂ" ਕਹਿ ਸਕਦਾ ਹੈ (ਭਾਵ ਬੱਚਾ ਮਰਿਆ ਹੋਇਆ ਨਹੀਂ ਜੰਮਿਆ ਸੀ), ਇਸ ਸਥਿਤੀ ਵਿੱਚ, ਅਗਲੇ ਸਵਾਲ ਯਾਨੀ Id10115 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is ultimately to find out whether the baby was born alive or dead. This question is only to be asked if the answers to Id10104; Id10109; and Id10110 are any combination of "No/Don't know/Refused to answer". A "Yes" answer to this question will indicate that the baby was born dead (stillborn). In such a situation, after a "Yes" answer one will need to proceed to questions Id10115 and Id10116; and the subsequent instructions after Id10116. On the other hand, it is possible that despite the answers to the previous questions, the respondent might say "No" (meaning the baby was not born dead), in which case, go to the next question, i.e., Id10115.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M251. `question / Id10115 / guidance_hint`
- **Item:** `question / Id10115 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Birth injury means an injury that occurred during birth, such as a large bruise, swelling on the head, or broken bone which may lead to death of the child. After asking and recording the response to Id10115, apply the following instructions,  which are based on the response to Id10114. If the response to Id10114 was "YES" (i.e. stillborn child); then proceed to Id10116. If the response to Id10114 was "NO/DK/Ref" (i.e. live born); then proceed to Id10077</span>`
- **Previous Text:** `<span style="color:blue">ਜਨਮ ਸਮੇਂ ਦੀ ਸੱਟ ਦਾ ਮਤਲਬ ਹੈ ਉਹ ਸੱਟ ਜੋ ਜਨਮ ਦੌਰਾਨ ਲੱਗੀ ਹੋਵੇ, ਜਿਵੇਂ ਕਿ ਕੋਈ ਵੱਡਾ ਨੀਲ, ਸਿਰ 'ਤੇ ਸੋਜ, ਜਾਂ ਹੱਡੀ ਟੁੱਟਣਾ ਜਿਸ ਕਾਰਨ ਬੱਚੇ ਦੀ ਮੌਤ ਹੋ ਸਕਦੀ ਹੈ। Id10115 ਪੁੱਛਣ ਅਤੇ ਜਵਾਬ ਦਰਜ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ, ਜੋ ਕਿ Id10114 ਦੇ ਜਵਾਬ 'ਤੇ ਆਧਾਰਿਤ ਹਨ। ਜੇਕਰ Id10114 ਦਾ ਜਵਾਬ "ਹਾਂ" ਸੀ (ਭਾਵ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ); ਤਾਂ Id10116 'ਤੇ ਜਾਓ। ਜੇਕਰ Id10114 ਦਾ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਸੀ (ਭਾਵ ਜਿਊਂਦਾ ਜੰਮਿਆ); ਤਾਂ Id10077 'ਤੇ ਜਾਓ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Birth injury means an injury sustained during birth, such as a large bruise, swelling on the head, or a broken bone that could cause the baby's death. After asking Id10115 and recording the answer, follow the instructions below, which are based on the answer to Id10114. If the answer to Id10114 was "Yes" (i.e. stillbirth); go to Id10116. If the answer to Id10114 was "No/Don't know/Refused to answer" (i.e. live-born); go to Id10077</span>`
- **Corrected Text:** `<span style="color:blue">ਜਨਮ ਸਮੇਂ ਦੀ ਸੱਟ ਦਾ ਮਤਲਬ ਹੈ ਉਹ ਸੱਟ ਜੋ ਜਨਮ ਦੌਰਾਨ ਲੱਗੀ ਹੋਵੇ, ਜਿਵੇਂ ਕਿ ਕੋਈ ਵੱਡਾ ਨੀਲ, ਸਿਰ 'ਤੇ ਸੋਜ, ਜਾਂ ਹੱਡੀ ਟੁੱਟਣਾ ਜਿਸ ਕਾਰਨ ਬੱਚੇ ਦੀ ਮੌਤ ਹੋ ਸਕਦੀ ਹੈ। Id10115 ਪੁੱਛਣ ਅਤੇ ਜਵਾਬ ਦਰਜ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਹਦਾਇਤਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ, ਜੋ ਕਿ Id10114 ਦੇ ਜਵਾਬ 'ਤੇ ਆਧਾਰਿਤ ਹਨ। ਜੇਕਰ Id10114 ਦਾ ਜਵਾਬ "ਹਾਂ" ਸੀ (ਭਾਵ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ); ਤਾਂ Id10116 'ਤੇ ਜਾਓ। ਜੇਕਰ Id10114 ਦਾ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਸੀ (ਭਾਵ ਜਿਊਂਦਾ ਜੰਮਿਆ); ਤਾਂ Id10077 'ਤੇ ਜਾਓ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Birth injury means an injury that occurred during birth, such as a large bruise, swelling on the head, or a bone fracture because of which the baby could die. After asking Id10115 and recording the answer, follow the instructions given below, which are based on the answer to Id10114. If the answer to Id10114 was "Yes" (i.e., stillbirth); go to Id10116. If the answer to Id10114 was "No/Don't know/Refused to answer" (i.e., born alive); go to Id10077</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M252. `question / Id10116 / guidance_hint`
- **Item:** `question / Id10116 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Ask this question only if the response to Id10114 was "YES", i.e. it was a stillbirth. In this question we are looking to assess the integrity of the skin of a stillborn baby. Sometimes the term “macerated” is used to describe the skin of stillborn babies. When macerated is used to describe skin, it means that the skin, sometimes discoloured, has peeled or is peeling. Macerated means the body was pulpy. This indicates that the baby has been dead inside the mother or some time. If the term macerated is not used then listen for a similar description of skin integrity – peeling, pulpy, discoloured, etc.After Id10116, if this was a stillbirth, skip to Id10354.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਤਾਂ ਹੀ ਪੁੱਛੋ ਜੇਕਰ Id10114 ਦਾ ਜਵਾਬ "ਹਾਂ" ਸੀ, ਭਾਵ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ ਸੀ। ਇਸ ਸਵਾਲ ਵਿੱਚ ਅਸੀਂ ਮਰੇ ਹੋਏ ਜੰਮੇ ਬੱਚੇ ਦੀ ਚਮੜੀ ਦੀ ਹਾਲਤ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹਾਂ। ਕਈ ਵਾਰ ਮਰੇ ਜੰਮੇ ਬੱਚਿਆਂ ਦੀ ਚਮੜੀ ਨੂੰ ਬਿਆਨ ਕਰਨ ਲਈ "ਮੈਸੇਰੇਟਿਡ" (ਗਲੀ-ਸੜੀ/ਨਰਮ) ਸ਼ਬਦ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਜਦੋਂ ਚਮੜੀ ਲਈ ਮੈਸੇਰੇਟਿਡ ਸ਼ਬਦ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਇਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਚਮੜੀ, ਜਿਸਦਾ ਕਈ ਵਾਰ ਰੰਗ ਉੱਡਿਆ ਹੁੰਦਾ ਹੈ, ਉੱਤਰ ਚੁੱਕੀ ਹੈ ਜਾਂ ਉੱਤਰ ਰਹੀ ਹੈ। ਮੈਸੇਰੇਟਿਡ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਸਰੀਰ ਗਿੱਲਗਿੱਲਾ ਜਾਂ ਪੋਲਾ ਸੀ। ਇਹ ਦਰਸਾਉਂਦਾ ਹੈ ਕਿ ਬੱਚਾ ਮਾਂ ਦੇ ਅੰਦਰ ਕੁਝ ਸਮੇਂ ਤੋਂ ਮਰਿਆ ਹੋਇਆ ਸੀ। ਜੇਕਰ ਮੈਸੇਰੇਟਿਡ ਸ਼ਬਦ ਨਹੀਂ ਵਰਤਿਆ ਜਾਂਦਾ, ਤਾਂ ਚਮੜੀ ਦੀ ਹਾਲਤ ਬਾਰੇ ਇਸੇ ਤਰ੍ਹਾਂ ਦੇ ਵੇਰਵੇ ਧਿਆਨ ਨਾਲ ਸੁਣੋ - ਚਮੜੀ ਉੱਤਰਨਾ, ਪੋਲੀ ਹੋਣੀ, ਰੰਗ ਬਦਲਣਾ, ਆਦਿ। Id10116 ਤੋਂ ਬਾਅਦ, ਜੇਕਰ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਿਆ ਸੀ, ਤਾਂ Id10354 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask this question only if the answer to Id10114 was "Yes", i.e. it was a stillbirth. In this question we want to assess the skin condition of the stillborn baby. Sometimes the word "macerated" (ਗਲੀ-ਸੜੀ/ਨਰਮ = decomposed/rotten / soft) is used to describe the skin of stillborn babies. When the word macerated is used for skin, it means that the skin, whose colour has sometimes faded/changed, has peeled off or is peeling off. Macerated means that the body was mushy/soggy or soft. This indicates that the baby had been dead inside the mother for some time. If the word macerated is not used, listen carefully for similar descriptions about the condition of the skin - skin peeling, becoming soft/spongy, discolouration, etc. After Id10116, if a stillborn baby was born, go to Id10354.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਤਾਂ ਹੀ ਪੁੱਛੋ ਜੇਕਰ Id10114 ਦਾ ਜਵਾਬ "ਹਾਂ" ਸੀ, ਭਾਵ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ ਸੀ। ਇਸ ਸਵਾਲ ਵਿੱਚ ਅਸੀਂ ਮਰੇ ਹੋਏ ਜੰਮੇ ਬੱਚੇ ਦੀ ਚਮੜੀ ਦੀ ਹਾਲਤ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨਾ ਚਾਹੁੰਦੇ ਹਾਂ। ਕਈ ਵਾਰ ਮਰੇ ਜੰਮੇ ਬੱਚਿਆਂ ਦੀ ਚਮੜੀ ਨੂੰ ਬਿਆਨ ਕਰਨ ਲਈ "ਮੈਸੇਰੇਟਿਡ" (ਪੋਲੀ/ਗਿੱਲਗਿੱਲੀ ਤੇ ਚਮੜੀ ਉੱਤਰੀ ਹੋਈ) ਸ਼ਬਦ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਜਦੋਂ ਚਮੜੀ ਲਈ ਮੈਸੇਰੇਟਿਡ ਸ਼ਬਦ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ, ਤਾਂ ਇਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਚਮੜੀ, ਜਿਸਦਾ ਕਈ ਵਾਰ ਰੰਗ ਉੱਡਿਆ ਹੁੰਦਾ ਹੈ, ਉੱਤਰ ਚੁੱਕੀ ਹੈ ਜਾਂ ਉੱਤਰ ਰਹੀ ਹੈ। ਮੈਸੇਰੇਟਿਡ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਸਰੀਰ ਗਿੱਲਗਿੱਲਾ ਜਾਂ ਪੋਲਾ ਸੀ। ਇਹ ਦਰਸਾਉਂਦਾ ਹੈ ਕਿ ਬੱਚਾ ਮਾਂ ਦੇ ਅੰਦਰ ਕੁਝ ਸਮੇਂ ਤੋਂ ਮਰਿਆ ਹੋਇਆ ਸੀ। ਜੇਕਰ ਮੈਸੇਰੇਟਿਡ ਸ਼ਬਦ ਨਹੀਂ ਵਰਤਿਆ ਜਾਂਦਾ, ਤਾਂ ਚਮੜੀ ਦੀ ਹਾਲਤ ਬਾਰੇ ਇਸੇ ਤਰ੍ਹਾਂ ਦੇ ਵੇਰਵੇ ਧਿਆਨ ਨਾਲ ਸੁਣੋ - ਚਮੜੀ ਉੱਤਰਨਾ, ਪੋਲੀ ਹੋਣੀ, ਰੰਗ ਬਦਲਣਾ, ਆਦਿ। Id10116 ਤੋਂ ਬਾਅਦ, ਜੇਕਰ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਿਆ ਸੀ, ਤਾਂ Id10354 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask this question only if the answer to Id10114 was "Yes", i.e., it was a stillbirth. In this question we want to assess the skin condition of the stillborn baby. Sometimes the word "macerated" (soft/soggy and peeling skin) is used to describe the skin of stillborn babies. When the word macerated is used for the skin, it means that the skin, which is sometimes faded/discoloured, has peeled off or is peeling off. Macerated means that the body was soggy/pulpy or soft. This indicates that the baby had been dead inside the mother for some time. If the word macerated is not used, listen carefully for similar details about the condition of the skin - skin peeling off, becoming soft, changing colour, etc. After Id10116, if a dead baby was born (stillbirth), go to Id10354.</span>`
- **Clinical / Verbal Autopsy Rationale:** Harsh/distressing bereavement gloss on stillborn baby: glosses `'macerated'` as `'(ਗਲੀ-ਸੜੀ/ਨਰਮ)'` ('rotten/decomposed'); replace `'ਗਲੀ-ਸੜੀ'` with respectful clinical `'ਪੋਲੀ/ਗਿੱਲਗਿੱਲੀ ਤੇ ਚਮੜੀ ਉੱਤਰੀ ਹੋਈ'`. (BT note: Note Say-It-Aloud sensitivity: parenthetical gloss '(ਗਲੀ-ਸੜੀ/ਨਰਮ)' uses 'ਗਲੀ-ਸੜੀ' ('rotten/decomposed') for a stillborn baby's skin alongside 'ਮੈਸੇਰੇਟਿਡ'.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M253. `question / Id10125 / guidance_hint`
- **Item:** `question / Id10125 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Remind the respondent that we are asking about diagnosis (diagnosis) made by a doctor, health worker, or other health specialist during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). (BT note: Restricts diagnosis reminder to 'ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ' ('during the final illness') without 'or earlier'.)

### M254. `question / Id10126 / guidance_hint`
- **Item:** `question / Id10126 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask if the deceased had ever been tested for HIV, and if so, whether the test was ever positive.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਕਦੇ ਐਚ.ਆਈ.ਵੀ. (HIV) ਦਾ ਟੈਸਟ ਹੋਇਆ ਸੀ, ਅਤੇ ਜੇ ਹਾਂ, ਤਾਂ ਕੀ ਉਹ ਟੈਸਟ ਕਦੇ ਪਾਜ਼ੀਟਿਵ ਆਇਆ ਸੀ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person ever had an HIV (HIV) test, and if yes, whether that test ever came back positive.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਕਦੇ ਐੱਚ.ਆਈ.ਵੀ. ਦਾ ਟੈਸਟ ਹੋਇਆ ਸੀ, ਅਤੇ ਜੇ ਹਾਂ, ਤਾਂ ਕੀ ਉਹ ਟੈਸਟ ਕਦੇ ਪਾਜ਼ੀਟਿਵ ਆਇਆ ਸੀ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person ever had an HIV test, and if yes, whether that test ever came back positive.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIV` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script.

### M255. `question / Id10127 / guidance_hint`
- **Item:** `question / Id10127 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have AIDS, the final illness in HIV that leads to death. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਏਡਜ਼ (AIDS) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ ਸੀ, ਜੋ ਕਿ ਐਚ.ਆਈ.ਵੀ. ਦੀ ਅੰਤਿਮ ਬਿਮਾਰੀ ਹੈ ਜਿਸ ਨਾਲ ਮੌਤ ਹੁੰਦੀ ਹੈ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever confirmed to have AIDS (AIDS), which is the terminal illness of HIV leading to death. Remind the respondent that we are asking about diagnosis made by a doctor, health worker, or other health specialist during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਏਡਜ਼ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ ਸੀ, ਜੋ ਕਿ ਐਚ.ਆਈ.ਵੀ. ਦੀ ਅੰਤਿਮ ਬਿਮਾਰੀ ਹੈ ਜਿਸ ਨਾਲ ਮੌਤ ਹੁੰਦੀ ਹੈ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever confirmed/diagnosed to have AIDS, which is the final/terminal illness of HIV that leads to death. Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). Retains raw English/Latin token(s) `AIDS` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Restricts diagnosis reminder to 'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ' ('during the final illness') without 'or earlier'.)

### M256. `question / Id10128 / guidance_hint`
- **Item:** `question / Id10128 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was done during the illness that led to death, and if “yes” whether the test was positive. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. If the response to this question is "YES", skip to Id10482.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਮਲੇਰੀਆ ਦਾ ਟੈਸਟ (ਡਿਪਸਟਿੱਕ ਜਾਂ ਖ਼ੂਨ ਦੀ ਸਲਾਈਡ) ਕੀਤਾ ਗਿਆ ਸੀ, ਅਤੇ ਜੇ "ਹਾਂ" ਤਾਂ ਕੀ ਟੈਸਟ ਪਾਜ਼ੀਟਿਵ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਜੇਕਰ ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10482 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was performed during the illness that caused death, and if "Yes" whether the test was positive. Remind the respondent that we are asking about diagnosis made by a doctor, health worker, or other health specialist during the final illness. If the answer to this question is "Yes", go to Id10482.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਮਲੇਰੀਆ ਦਾ ਟੈਸਟ (ਡਿਪਸਟਿੱਕ ਜਾਂ ਖ਼ੂਨ ਦੀ ਸਲਾਈਡ) ਕੀਤਾ ਗਿਆ ਸੀ, ਅਤੇ ਜੇ "ਹਾਂ" ਤਾਂ ਕੀ ਟੈਸਟ ਪਾਜ਼ੀਟਿਵ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਜੇਕਰ ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10482 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was done during the illness that caused death, and if "Yes" whether the test was positive. Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness. If the answer to this question is "Yes", go to Id10482.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier').

### M257. `question / Id10129 / guidance_hint`
- **Item:** `question / Id10129 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was done during the illness that led to death and if “yes” was it negative. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਮਲੇਰੀਆ ਦਾ ਟੈਸਟ (ਡਿਪਸਟਿੱਕ ਜਾਂ ਖ਼ੂਨ ਦੀ ਸਲਾਈਡ) ਕੀਤਾ ਗਿਆ ਸੀ ਅਤੇ ਜੇ "ਹਾਂ" ਤਾਂ ਕੀ ਇਹ ਨੈਗੇਟਿਵ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was performed during the illness that caused death and if "Yes" whether it was negative. Remind the respondent that we are asking about diagnosis made by a doctor, health worker, or other health specialist during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਮਲੇਰੀਆ ਦਾ ਟੈਸਟ (ਡਿਪਸਟਿੱਕ ਜਾਂ ਖ਼ੂਨ ਦੀ ਸਲਾਈਡ) ਕੀਤਾ ਗਿਆ ਸੀ ਅਤੇ ਜੇ "ਹਾਂ" ਤਾਂ ਕੀ ਇਹ ਨੈਗੇਟਿਵ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was done during the illness that caused death and if "Yes" whether it was negative. Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier').

### M258. `question / Id10130 / guidance_hint`
- **Item:** `question / Id10130 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a diagnosis of dengue was done during the illness that led to death. There may be a local term for dengue fever. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to ask about dengue fever. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਡੇਂਗੂ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ ਸੀ। ਡੇਂਗੂ ਬੁਖ਼ਾਰ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਅਜਿਹਾ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਹੋਵੇ, ਅਤੇ ਡੇਂਗੂ ਬੁਖ਼ਾਰ ਬਾਰੇ ਪੁੱਛਣ ਲਈ ਉਸ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether dengue was confirmed during the illness that caused death. There may be a local term for dengue fever. If so, ensure it is mentioned in the translated questionnaire, and use that term to ask about dengue fever. Remind the respondent that we are asking about diagnosis made by a doctor, health worker, or other health specialist during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਦੇ ਡੇਂਗੂ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ ਸੀ। ਡੇਂਗੂ ਬੁਖ਼ਾਰ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਅਜਿਹਾ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਹੋਵੇ, ਅਤੇ ਡੇਂਗੂ ਬੁਖ਼ਾਰ ਬਾਰੇ ਪੁੱਛਣ ਲਈ ਉਸ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether dengue was ever confirmed/diagnosed. There may be a local word for dengue fever. If so, ensure that it is mentioned in the translated questionnaire, and use that word to ask about dengue fever. Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). Sentence 1 also restricts diagnosis check to `'ਮੌਤ ਦਾ ਕਾਰਨ ਬਣੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` instead of lifetime `'ਕਦੇ ਵੀ'` ('ever'). (BT note: Restricts to 'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ' without 'or earlier'.)

### M259. `question / Id10131 / guidance_hint`
- **Item:** `question / Id10131 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a diagnosis of measles was done during the illness that led to death. There may be a local term for measles. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to ask about measles. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਖਸਰਾ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ ਸੀ। ਖਸਰੇ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਸਦਾ ਜ਼ਿਕਰ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਖਸਰੇ ਬਾਰੇ ਪੁੱਛਣ ਲਈ ਉਸ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether measles was confirmed during the illness that caused death. There may be a local term for measles. If there is any, ensure it is mentioned in the translated questionnaire, and use that term to ask about measles. Remind the respondent that we are asking about diagnosis made by a doctor, health worker, or other health specialist during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਦੇ ਖਸਰਾ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ ਸੀ। ਖਸਰੇ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਸਦਾ ਜ਼ਿਕਰ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਖਸਰੇ ਬਾਰੇ ਪੁੱਛਣ ਲਈ ਉਸ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether having measles was ever confirmed/diagnosed. There may be a local word for measles. If there is one, ensure that it is mentioned in the translated questionnaire, and use that word to ask about measles. Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). Sentence 1 also restricts diagnosis check to `'ਮੌਤ ਦਾ ਕਾਰਨ ਬਣੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` instead of lifetime `'ਕਦੇ ਵੀ'` ('ever'). (BT note: Restricts to 'ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ' without 'or earlier'.)

### M260. `question / Id10132 / guidance_hint`
- **Item:** `question / Id10132 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have high blood pressure by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for hypertension. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਹਾਈ ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ (ਬੀਪੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਹਾਈ ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ (ਬੀਪੀ) ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਸਦਾ ਜ਼ਿਕਰ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਉਸ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever confirmed to have high blood pressure (BP) by a doctor or any other health worker. Remind the respondent that we are asking about diagnosis made by a doctor, health worker, or other health specialist during the final illness. There may be a local term for high blood pressure (BP). If there is any, ensure it is mentioned in the translated questionnaire, and use that term for probing.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਹਾਈ ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ (ਬੀਪੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਹਾਈ ਬਲੱਡ ਪ੍ਰੈਸ਼ਰ (ਬੀਪੀ) ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਸਦਾ ਜ਼ਿਕਰ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਉਸ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever confirmed/diagnosed by a doctor or any other health worker as having high blood pressure (BP). Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness. There may be a local word for high blood pressure (BP). If there is one, ensure that it is mentioned in the translated questionnaire, and use that word to inquire.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). (BT note: Reminder restricts to 'ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ' without 'or earlier'.)

### M261. `question / Id10133 / guidance_hint`
- **Item:** `question / Id10133 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have heart disease by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਦਿਲ ਦੀ ਬਿਮਾਰੀ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਚੇਤੇ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever confirmed to have heart disease by a doctor or any other health worker. Remind the respondent that we are asking about diagnosis made by a doctor, health worker, or other health specialist during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਦਿਲ ਦੀ ਬਿਮਾਰੀ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever confirmed/diagnosed by a doctor or any other health worker as having heart disease. Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). (BT note: Reminder restricts to 'ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ' without 'or earlier'.)

### M262. `question / Id10134 / guidance_hint`
- **Item:** `question / Id10134 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have diabetes by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for diabetes. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਪੁਸ਼ਟੀ (ਜਾਂਚ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਹੋਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was confirmed to have sugar (diabetes) by a doctor or any other health worker. Remind the respondent that we are asking about confirmation (diagnosis) made by a doctor, health worker, or other health professional during the final illness. There may be a local term for sugar (diabetes). If there is any, ensure it is mentioned in the translated questionnaire, and use the local term for further probing.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਦੇ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਹੋਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever confirmed/diagnosed by a doctor or any other health worker as having sugar/diabetes (madhumeh). Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness. There may be a local word for sugar/diabetes (madhumeh). If there is one, ensure that it is mentioned in the translated questionnaire, and use the local word for further probing.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). Sentence 1 also omits `'ਕਦੇ'` ('ever'). (BT note: Omitted 'ever' in S1 and 'or earlier' in S2 ('ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ').)

### M263. `question / Id10135 / guidance_hint`
- **Item:** `question / Id10135 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have asthma by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for asthma. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe. You may have to demonstrate how a patient with asthma will struggle to breath.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਦਮਾ (ਅਸਥਮਾ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਪੁਸ਼ਟੀ (ਜਾਂਚ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਦਮੇ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਹੋਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਤੁਹਾਨੂੰ ਇਹ ਕਰਕੇ ਦਿਖਾਉਣਾ ਪੈ ਸਕਦਾ ਹੈ ਕਿ ਦਮੇ ਦਾ ਮਰੀਜ਼ ਸਾਹ ਲੈਣ ਲਈ ਕਿਵੇਂ ਤਕਲੀਫ਼ ਝੱਲਦਾ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was confirmed to have asthma (asthma) by a doctor or any other health worker. Remind the respondent that we are asking about confirmation (diagnosis) made by a doctor, health worker, or other health professional during the final illness. There may be a local term for asthma. If there is any, ensure it is mentioned in the translated questionnaire, and use the local term for further probing. You may have to demonstrate how an asthma patient struggles to breathe.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਦੇ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਦਮਾ (ਅਸਥਮਾ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਦਮੇ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਹੋਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਤੁਹਾਨੂੰ ਇਹ ਕਰਕੇ ਦਿਖਾਉਣਾ ਪੈ ਸਕਦਾ ਹੈ ਕਿ ਦਮੇ ਦਾ ਮਰੀਜ਼ ਸਾਹ ਲੈਣ ਲਈ ਕਿਵੇਂ ਤਕਲੀਫ਼ ਝੱਲਦਾ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever confirmed/diagnosed by a doctor or any other health worker as having asthma (dama / asthma). Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness. There may be a local word for asthma. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local word for further probing. You may have to demonstrate how an asthma patient struggles to breathe.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). Sentence 1 also omits `'ਕਦੇ'` ('ever'). (BT note: Omitted 'ever' in S1 and 'or earlier' in S2 ('ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ').)

### M264. `question / Id10136 / guidance_hint`
- **Item:** `question / Id10136 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have epilepsy by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for epilepsy. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe. You may have to demonstrate an episode of epilepsy.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਮਿਰਗੀ (ਦੌਰੇ ਪੈਣ ਦੀ ਬਿਮਾਰੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਪੁਸ਼ਟੀ (ਜਾਂਚ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਮਿਰਗੀ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਹੋਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਤੁਹਾਨੂੰ ਮਿਰਗੀ ਦੇ ਦੌਰੇ ਦਾ ਲੱਛਣ ਕਰਕੇ ਦਿਖਾਉਣਾ ਪੈ ਸਕਦਾ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was confirmed to have epilepsy (disease of having fits) by a doctor or any other health worker. Remind the respondent that we are asking about confirmation (diagnosis) made by a doctor, health worker, or other health professional during the final illness. There may be a local term for epilepsy. If there is any, ensure it is mentioned in the translated questionnaire, and use the local term for further probing. You may have to demonstrate the symptom of an epileptic seizure.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਦੇ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਮਿਰਗੀ (ਦੌਰੇ ਪੈਣ ਦੀ ਬਿਮਾਰੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਮਿਰਗੀ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਹੋਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਤੁਹਾਨੂੰ ਮਿਰਗੀ ਦੇ ਦੌਰੇ ਦਾ ਲੱਛਣ ਕਰਕੇ ਦਿਖਾਉਣਾ ਪੈ ਸਕਦਾ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever confirmed/diagnosed by a doctor or any other health worker as having epilepsy (illness of having seizures/fits). Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness. There may be a local word for epilepsy. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local word for further probing. You may have to demonstrate the symptom/sign of an epileptic seizure/fit.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). Sentence 1 also omits `'ਕਦੇ'` ('ever'). (BT note: Omitted 'ever' in S1 and 'or earlier' in S2 ('ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M265. `question / Id10137 / guidance_hint`
- **Item:** `question / Id10137 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have cancer by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for cancer. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਦੇ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕੈਂਸਰ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਪੁਸ਼ਟੀ (ਜਾਂਚ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਕੈਂਸਰ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਹੋਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever confirmed to have cancer by a doctor or any other health worker. Remind the respondent that we are asking about confirmation (diagnosis) made by a doctor, health worker, or other health professional during the final illness. There may be a local term for cancer. If there is any, ensure it is mentioned in the translated questionnaire, and use the local term for further probing.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਦੇ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕੈਂਸਰ ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਕੈਂਸਰ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਹੋਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever confirmed/diagnosed by a doctor or any other health worker as having cancer. Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness. There may be a local word for cancer. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local word for further probing.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). (BT note: Omitted 'or earlier' in S2 ('ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ').)

### M266. `question / Id10138 / guidance_hint`
- **Item:** `question / Id10138 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have COPD by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. Persons with COPD have frequent spells of breathlessness along with bouts of cough and sputum, often requiring medical attention for relief and treatment.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਸੀਓਪੀਡੀ (COPD - ਫੇਫੜਿਆਂ ਦੀ ਪੁਰਾਣੀ ਬਿਮਾਰੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਜਾਂਚ ਕੀਤੀ ਗਈ ਬਿਮਾਰੀ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਸੀਓਪੀਡੀ (COPD) ਵਾਲੇ ਵਿਅਕਤੀਆਂ ਨੂੰ ਖੰਘ ਅਤੇ ਬਲਗ਼ਮ ਦੇ ਦੌਰਿਆਂ ਦੇ ਨਾਲ-ਨਾਲ ਵਾਰ-ਵਾਰ ਸਾਹ ਚੜ੍ਹਨ ਦੀ ਤਕਲੀਫ਼ ਹੁੰਦੀ ਹੈ, ਜਿਸ ਵਿੱਚ ਅਕਸਰ ਆਰਾਮ ਅਤੇ ਇਲਾਜ ਲਈ ਡਾਕਟਰੀ ਦੇਖਭਾਲ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was confirmed to have COPD (COPD - chronic lung disease) by a doctor or any other health worker. Remind the respondent that we are asking about a disease diagnosed by a doctor, health worker, or other health specialist during the final illness. Individuals with COPD (COPD) have frequent difficulty with breathlessness along with episodes of cough and phlegm, which often requires medical care for relief and treatment.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਦੇ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਫੇਫੜਿਆਂ ਦੀ ਪੁਰਾਣੀ ਬਿਮਾਰੀ (ਸੀ.ਓ.ਪੀ.ਡੀ.) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਫੇਫੜਿਆਂ ਦੀ ਪੁਰਾਣੀ ਬਿਮਾਰੀ (ਸੀ.ਓ.ਪੀ.ਡੀ.) ਵਾਲੇ ਵਿਅਕਤੀਆਂ ਨੂੰ ਖੰਘ ਅਤੇ ਬਲਗ਼ਮ ਦੇ ਦੌਰਿਆਂ ਦੇ ਨਾਲ-ਨਾਲ ਵਾਰ-ਵਾਰ ਸਾਹ ਚੜ੍ਹਨ ਦੀ ਤਕਲੀਫ਼ ਹੁੰਦੀ ਹੈ, ਜਿਸ ਵਿੱਚ ਅਕਸਰ ਆਰਾਮ ਅਤੇ ਇਲਾਜ ਲਈ ਡਾਕਟਰੀ ਦੇਖਭਾਲ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever confirmed/diagnosed by a doctor or any other health worker as having chronic lung disease (COPD). Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness. Persons with chronic lung disease (COPD) have bouts/episodes of cough and phlegm along with recurrent shortness of breath, in which medical care is often needed for relief and treatment.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). Sentence 1 also omits `'ਕਦੇ'` ('ever'). Retains raw English/Latin token(s) `COPD` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Latin '(COPD)' retained twice; omitted 'or earlier' in S2 ('ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M267. `question / Id10139 / guidance_hint`
- **Item:** `question / Id10139 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have dementia by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for dementia. This is a condition where the person becomes more forgetful usually this happens for old people. If there is a local term, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਡਿਮੈਂਸ਼ੀਆ (ਭੁੱਲਣ ਦੀ ਬਿਮਾਰੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਜਾਂਚ ਕੀਤੀ ਗਈ ਬਿਮਾਰੀ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਤੁਹਾਨੂੰ ਡਿਮੈਂਸ਼ੀਆ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਜਾਣਨ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਅਜਿਹੀ ਹਾਲਤ ਹੈ ਜਿੱਥੇ ਵਿਅਕਤੀ ਬਹੁਤ ਜ਼ਿਆਦਾ ਭੁੱਲਣਹਾਰ ਹੋ ਜਾਂਦਾ ਹੈ, ਆਮ ਤੌਰ 'ਤੇ ਇਹ ਬਜ਼ੁਰਗ ਲੋਕਾਂ ਨਾਲ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਸਦਾ ਅਨੁਵਾਦ ਕੀਤੀ ਗਈ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਹੋਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever confirmed to have dementia (disease of forgetfulness) by a doctor or any other health worker. Remind the respondent that we are asking about a disease diagnosed by a doctor, health worker, or other health specialist during the final illness. You may need to know the local term for dementia. This is a condition where a person becomes extremely forgetful, usually happening with elderly people. If there is any local term, ensure it is mentioned in the translated questionnaire, and use the local term for further probing.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਡਿਮੈਂਸ਼ੀਆ (ਭੁੱਲਣ ਦੀ ਬਿਮਾਰੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਤੁਹਾਨੂੰ ਡਿਮੈਂਸ਼ੀਆ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਜਾਣਨ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਅਜਿਹੀ ਹਾਲਤ ਹੈ ਜਿੱਥੇ ਵਿਅਕਤੀ ਬਹੁਤ ਜ਼ਿਆਦਾ ਭੁੱਲਣਹਾਰ ਹੋ ਜਾਂਦਾ ਹੈ, ਆਮ ਤੌਰ 'ਤੇ ਇਹ ਬਜ਼ੁਰਗ ਲੋਕਾਂ ਨਾਲ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਸਦਾ ਅਨੁਵਾਦ ਕੀਤੀ ਗਈ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਹੋਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever confirmed/diagnosed by a doctor or any other health worker as having dementia (illness of forgetting). Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness. You may need to know the local word for dementia. This is a condition where a person becomes extremely forgetful, usually this happens with elderly people. If there is a local word, ensure that it is mentioned in the translated questionnaire, and use the local word for further probing.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). (BT note: Omitted 'or earlier' in S2 ('ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ').)

### M268. `question / Id10140 / guidance_hint`
- **Item:** `question / Id10140 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have depression by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for depression. This is a condition where the person becomes more withdrawn from the family and community, isolated, less communicative and unhappy. If there is a local term for depression, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਡਿਪਰੈਸ਼ਨ (ਮਾਨਸਿਕ ਤਣਾਅ ਜਾਂ ਉਦਾਸੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਕਰਵਾਓ ਕਿ ਅਸੀਂ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਦੁਆਰਾ ਜਾਂਚ ਕੀਤੀ ਗਈ ਬਿਮਾਰੀ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਤੁਹਾਨੂੰ ਡਿਪਰੈਸ਼ਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਜਾਣਨ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਅਜਿਹੀ ਹਾਲਤ ਹੈ ਜਿੱਥੇ ਵਿਅਕਤੀ ਪਰਿਵਾਰ ਅਤੇ ਭਾਈਚਾਰੇ ਤੋਂ ਦੂਰ ਹੋ ਜਾਂਦਾ ਹੈ, ਇਕੱਲਾ ਰਹਿਣ ਲੱਗਦਾ ਹੈ, ਘੱਟ ਗੱਲਬਾਤ ਕਰਦਾ ਹੈ ਅਤੇ ਉਦਾਸ ਰਹਿੰਦਾ ਹੈ। ਜੇਕਰ ਡਿਪਰੈਸ਼ਨ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਸਦਾ ਅਨੁਵਾਦ ਕੀਤੀ ਗਈ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਹੋਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever confirmed to have depression (mental stress or sadness) by a doctor or any other health worker. Remind the respondent that we are asking about a disease diagnosed by a doctor, health worker, or other health specialist during the final illness. You may need to know the local term for depression. This is a condition where a person withdraws from family and community, starts staying alone, talks less, and remains sad. If there is any local term for depression, ensure it is mentioned in the translated questionnaire, and use the local term for further probing.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਡਿਪਰੈਸ਼ਨ (ਮਾਨਸਿਕ ਤਣਾਅ ਜਾਂ ਉਦਾਸੀ) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਤੁਹਾਨੂੰ ਡਿਪਰੈਸ਼ਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਜਾਣਨ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਅਜਿਹੀ ਹਾਲਤ ਹੈ ਜਿੱਥੇ ਵਿਅਕਤੀ ਪਰਿਵਾਰ ਅਤੇ ਭਾਈਚਾਰੇ ਤੋਂ ਦੂਰ ਹੋ ਜਾਂਦਾ ਹੈ, ਇਕੱਲਾ ਰਹਿਣ ਲੱਗਦਾ ਹੈ, ਘੱਟ ਗੱਲਬਾਤ ਕਰਦਾ ਹੈ ਅਤੇ ਉਦਾਸ ਰਹਿੰਦਾ ਹੈ। ਜੇਕਰ ਡਿਪਰੈਸ਼ਨ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਸਦਾ ਅਨੁਵਾਦ ਕੀਤੀ ਗਈ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਹੋਰ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever confirmed/diagnosed by a doctor or any other health worker as having depression (mental stress or sadness). Remind the respondent that we are asking about an examination/testing (diagnosis) done by a doctor, health worker, or other health specialist/professional during or before the final illness. You may need to know the local word for depression. This is a condition where a person withdraws/distances themselves from family and community, starts living/staying alone, talks less, and remains sad. If there is a local word for depression, ensure that it is mentioned in the translated questionnaire, and use the local word for further probing.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). (BT note: Omitted 'or earlier' in S2 ('ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ').)

### M269. `question / Id10141 / guidance_hint`
- **Item:** `question / Id10141 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have a stroke by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for stroke. This is a condition where the person suddenly becomes unconscious and/or has paralysis of one side of the body. If there is a local term for stroke, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮੀ ਵੱਲੋਂ ਲਕਵਾ (ਸਟ੍ਰੋਕ) ਹੋਣ ਦਾ ਪਤਾ ਲਗਾਇਆ ਗਿਆ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮੀ ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਪਛਾਣੀ ਗਈ ਬਿਮਾਰੀ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਲਕਵਾ (ਸਟ੍ਰੋਕ) ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਇੱਕ ਅਜਿਹੀ ਹਾਲਤ ਹੈ ਜਿਸ ਵਿੱਚ ਵਿਅਕਤੀ ਅਚਾਨਕ ਬੇਹੋਸ਼ ਹੋ ਜਾਂਦਾ ਹੈ ਅਤੇ/ਜਾਂ ਸਰੀਰ ਦੇ ਇੱਕ ਪਾਸੇ ਲਕਵਾ ਹੋ ਜਾਂਦਾ ਹੈ। ਜੇਕਰ ਲਕਵਾ (ਸਟ੍ਰੋਕ) ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੇ ਗਏ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਡੂੰਘਾਈ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was diagnosed as having paralysis (stroke) by a doctor or any other health worker. Remind the respondent that we are asking about a disease diagnosed by a doctor, health worker, or other health specialist during the final illness. There may be a local term for paralysis (stroke). This is a condition in which a person suddenly becomes unconscious and/or develops paralysis on one side of the body. If there is any local term for paralysis (stroke), ensure it is mentioned in the translated questionnaire, and use the local term to probe in depth.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਵੱਲੋਂ ਲਕਵਾ (ਸਟ੍ਰੋਕ) ਹੋਣ ਦਾ ਪਤਾ ਲਗਾਇਆ ਗਿਆ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਲਕਵਾ (ਸਟ੍ਰੋਕ) ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਇੱਕ ਅਜਿਹੀ ਹਾਲਤ ਹੈ ਜਿਸ ਵਿੱਚ ਵਿਅਕਤੀ ਅਚਾਨਕ ਬੇਹੋਸ਼ ਹੋ ਜਾਂਦਾ ਹੈ ਅਤੇ/ਜਾਂ ਸਰੀਰ ਦੇ ਇੱਕ ਪਾਸੇ ਲਕਵਾ ਹੋ ਜਾਂਦਾ ਹੈ। ਜੇਕਰ ਲਕਵਾ (ਸਟ੍ਰੋਕ) ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਗਈ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਡੂੰਘਾਈ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever found/diagnosed to have paralysis/stroke (lakva (stroke)) by a doctor or any other health worker. Remind the respondent that we are asking about an examination/diagnosis (jaanch (diagnosis)) made by a doctor, health worker, or other health specialist/expert during or before the final illness. There may be a local word for paralysis/stroke (lakva (stroke)). This is a condition in which a person suddenly becomes unconscious and/or one side of the body becomes paralyzed. If there is a local word for paralysis/stroke (lakva (stroke)), make sure that it is mentioned in the translated questionnaire, and use the local word to inquire/probe in depth.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). Sentence 1 also omits `'ਕਦੇ'` ('ever').; Round 2: fix gender agreement 'ਅਨੁਵਾਦ ਕੀਤੀ ਗਈ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ' and 'ਸਿਹਤ ਕਰਮਚਾਰੀ'. (BT note: Omitted 'or earlier' in S2 ('ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M270. `question / Id10142 / guidance_hint`
- **Item:** `question / Id10142 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have sickle cell disease by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for sickle disease. This is a condition where the person has thinning of blood and becomes ill repeatedly and diagnosed by examining the blood. If there is a local term, ensure that it is mentioned in the translated questionnaire and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮੀ ਵੱਲੋਂ ਸਿਕਲ ਸੈੱਲ ਬਿਮਾਰੀ (ਖ਼ੂਨ ਦੀ ਕਮੀ ਨਾਲ ਜੁੜੀ ਬਿਮਾਰੀ) ਹੋਣ ਦਾ ਪਤਾ ਲਗਾਇਆ ਗਿਆ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮੀ ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਪਛਾਣੀ ਗਈ ਬਿਮਾਰੀ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਸਿਕਲ ਸੈੱਲ ਬਿਮਾਰੀ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਇੱਕ ਅਜਿਹੀ ਹਾਲਤ ਹੈ ਜਿਸ ਵਿੱਚ ਵਿਅਕਤੀ ਵਿੱਚ ਖ਼ੂਨ ਦੀ ਕਮੀ ਹੋ ਜਾਂਦੀ ਹੈ ਅਤੇ ਉਹ ਵਾਰ-ਵਾਰ ਬਿਮਾਰ ਹੁੰਦਾ ਹੈ ਅਤੇ ਇਸਦੀ ਪਛਾਣ ਖ਼ੂਨ ਦੀ ਜਾਂਚ ਕਰਕੇ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਜੇਕਰ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਗਈ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ ਡੂੰਘਾਈ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed as having sickle cell disease (disease linked to blood deficiency) by a doctor or any other health worker. Remind the respondent that we are asking about a disease diagnosed by a doctor, health worker, or other health specialist during the final illness. There may be a local term for sickle cell disease. This is a condition in which a person develops anaemia/blood deficiency and repeatedly falls ill, and it is diagnosed by testing the blood. If there is any local term, ensure it is mentioned in the translated questionnaire and use the local term to probe in depth.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮੀ ਵੱਲੋਂ ਸਿਕਲ ਸੈੱਲ ਬਿਮਾਰੀ (ਖ਼ੂਨ ਦੀ ਕਮੀ ਨਾਲ ਜੁੜੀ ਬਿਮਾਰੀ) ਹੋਣ ਦਾ ਪਤਾ ਲਗਾਇਆ ਗਿਆ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਸਿਕਲ ਸੈੱਲ ਬਿਮਾਰੀ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਇੱਕ ਅਜਿਹੀ ਹਾਲਤ ਹੈ ਜਿਸ ਵਿੱਚ ਵਿਅਕਤੀ ਵਿੱਚ ਖ਼ੂਨ ਦੀ ਕਮੀ ਹੋ ਜਾਂਦੀ ਹੈ ਅਤੇ ਉਹ ਵਾਰ-ਵਾਰ ਬਿਮਾਰ ਹੁੰਦਾ ਹੈ ਅਤੇ ਇਸਦੀ ਪਛਾਣ ਖ਼ੂਨ ਦੀ ਜਾਂਚ ਕਰਕੇ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਜੇਕਰ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਗਈ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ ਡੂੰਘਾਈ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever found/diagnosed by a doctor or any other health worker to have sickle cell disease (a disease related to lack of blood / anaemia). Remind the respondent that we are asking about an examination/diagnosis (diagnosis) done by a doctor, health worker, or other health professional during or before the final illness. There may be a local term for sickle cell disease. This is a condition in which a person develops lack of blood (anaemia) and falls sick repeatedly, and it is identified by testing the blood. If there is a local term, ensure that it is mentioned in the translated questionnaire and use the local term to probe in depth.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). (BT note: Omitted 'or earlier' in S2 ('ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ').)

### M271. `question / Id10143 / guidance_hint`
- **Item:** `question / Id10143 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have kidney disease by a physician or any other health worker recently or during the final illness. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for kidney disease. If there is one, ensure that it is mentioned in the translated questionnaire and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਹਾਲ ਹੀ ਵਿੱਚ ਜਾਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮੀ ਵੱਲੋਂ ਗੁਰਦੇ ਦੀ ਬਿਮਾਰੀ ਹੋਣ ਦਾ ਪਤਾ ਲਗਾਇਆ ਗਿਆ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮੀ ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਪਛਾਣੀ ਗਈ ਬਿਮਾਰੀ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਗੁਰਦੇ ਦੀ ਬਿਮਾਰੀ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਗਈ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ ਡੂੰਘਾਈ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was diagnosed recently or during the final illness as having kidney disease by a doctor or any other health worker. Remind the respondent that we are asking about a disease diagnosed by a doctor, health worker, or other health specialist during the final illness. There may be a local term for kidney disease. If there is any, ensure it is mentioned in the translated questionnaire and use the local term to probe in depth.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਹਾਲ ਹੀ ਵਿੱਚ ਜਾਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮੀ ਵੱਲੋਂ ਗੁਰਦੇ ਦੀ ਬਿਮਾਰੀ ਹੋਣ ਦਾ ਪਤਾ ਲਗਾਇਆ ਗਿਆ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਗੁਰਦੇ ਦੀ ਬਿਮਾਰੀ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕੋਈ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਅਨੁਵਾਦ ਕੀਤੀ ਗਈ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਇਸਦਾ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ ਅਤੇ ਡੂੰਘਾਈ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was found/diagnosed by a doctor or any other health worker recently or during the final illness to have kidney disease. Remind the respondent that we are asking about an examination/diagnosis (diagnosis) done by a doctor, health worker, or other health professional during or before the final illness. There may be a local term for kidney disease. If there is any, ensure that it is mentioned in the translated questionnaire and use the local term to probe in depth.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). (BT note: Omitted 'or earlier' in S2 ('ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ').)

### M272. `question / Id10144 / guidance_hint`
- **Item:** `question / Id10144 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have liver disease by a physician or any other health worker recently or during the final illness. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for liver disease. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਹਾਲ ਹੀ ਵਿੱਚ ਜਾਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਜਿਗਰ (ਲੀਵਰ) ਦੀ ਬਿਮਾਰੀ ਹੋਣ ਦੀ ਜਾਂਚ/ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਪੇਸ਼ੇਵਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਜਿਗਰ (ਲੀਵਰ) ਦੀ ਬਿਮਾਰੀ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਅਜਿਹਾ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਸਦਾ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was diagnosed/confirmed recently or during the final illness as having liver (liver) disease by a doctor or any other health worker. Remind the respondent that we are asking about diagnosis made by a doctor, health worker, or other health professional during the final illness. There may be a local term for liver (liver) disease. If so, ensure it is mentioned in the translated questionnaire, and use the local term for probing.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਹਾਲ ਹੀ ਵਿੱਚ ਜਾਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ ਜਾਂ ਕਿਸੇ ਹੋਰ ਸਿਹਤ ਕਰਮਚਾਰੀ ਦੁਆਰਾ ਜਿਗਰ (ਲੀਵਰ) ਦੀ ਬਿਮਾਰੀ ਹੋਣ ਦੀ ਜਾਂਚ/ਪੁਸ਼ਟੀ ਕੀਤੀ ਗਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ। ਜਿਗਰ (ਲੀਵਰ) ਦੀ ਬਿਮਾਰੀ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਅਜਿਹਾ ਹੈ, ਤਾਂ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਇਸਦਾ ਅਨੁਵਾਦ ਕੀਤੀ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਜ਼ਿਕਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was examined/confirmed by a doctor or any other health worker recently or during the final illness to have liver (liver) disease. Remind the respondent that we are asking about an examination/diagnosis (diagnosis) done by a doctor, health worker, or other health professional during or before the final illness. There may be a local term for liver (liver) disease. If so, ensure that it is mentioned in the translated questionnaire, and use the local term to inquire/probe.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). (BT note: Omitted 'or earlier' in S2 ('ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ').)

### M273. `question / Id10147 / guidance_hint`
- **Item:** `question / Id10147 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Fever is a term used when the body feels abnormally warm or hot to touch, and/or when a thermometer records an abnormally high temperature. Fever is a common symptom of infections, and is often present in combination with other symptoms. Fever is a subtle sign in newborn infants, and may not be noticed by the mother or relatives. Most communities / languages have a local term for fever, which should be included in the local language translated version of the questionnaire.If the response is "NO/DK/Ref", skip to Id10153.</span>`
- **Previous Text:** `<span style="color:blue">ਬੁਖ਼ਾਰ ਇੱਕ ਅਜਿਹਾ ਸ਼ਬਦ ਹੈ ਜਿਸਦੀ ਵਰਤੋਂ ਉਦੋਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ ਜਦੋਂ ਸਰੀਰ ਛੂਹਣ 'ਤੇ ਆਮ ਨਾਲੋਂ ਜ਼ਿਆਦਾ ਗਰਮ ਮਹਿਸੂਸ ਹੁੰਦਾ ਹੈ, ਅਤੇ/ਜਾਂ ਜਦੋਂ ਥਰਮਾਮੀਟਰ ਆਮ ਨਾਲੋਂ ਵੱਧ ਤਾਪਮਾਨ ਦਰਜ ਕਰਦਾ ਹੈ। ਬੁਖ਼ਾਰ ਇਨਫੈਕਸ਼ਨਾਂ ਦਾ ਇੱਕ ਆਮ ਲੱਛਣ ਹੈ, ਅਤੇ ਅਕਸਰ ਦੂਜੇ ਲੱਛਣਾਂ ਦੇ ਨਾਲ ਹੁੰਦਾ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਵਿੱਚ ਬੁਖ਼ਾਰ ਇੱਕ ਬਹੁਤ ਬਾਰੀਕ ਲੱਛਣ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਮਾਂ ਜਾਂ ਰਿਸ਼ਤੇਦਾਰਾਂ ਦੁਆਰਾ ਇਸ 'ਤੇ ਧਿਆਨ ਨਾ ਦਿੱਤਾ ਗਿਆ ਹੋਵੇ। ਜ਼ਿਆਦਾਤਰ ਭਾਈਚਾਰਿਆਂ/ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਬੁਖ਼ਾਰ ਲਈ ਇੱਕ ਸਥਾਨਕ ਸ਼ਬਦ ਹੁੰਦਾ ਹੈ, ਜਿਸਨੂੰ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਸਥਾਨਕ ਭਾਸ਼ਾ ਅਨੁਵਾਦ ਵਿੱਚ ਸ਼ਾਮਲ ਕੀਤਾ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ "NO/DK/Ref" ਹੈ, ਤਾਂ Id10153 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Fever is a term used when the body feels hotter than normal to touch, and/or when a thermometer records a higher-than-normal temperature. Fever is a common symptom of infections, and often accompanies other symptoms. In neonates fever is a very subtle sign, and might not have been noticed by the mother or relatives. Most communities/languages have a local term for fever, which should be included in the local language translation of the questionnaire. If the answer is "NO/DK/Ref", go to Id10153.</span>`
- **Corrected Text:** `<span style="color:blue">ਬੁਖ਼ਾਰ ਇੱਕ ਅਜਿਹਾ ਸ਼ਬਦ ਹੈ ਜਿਸਦੀ ਵਰਤੋਂ ਉਦੋਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ ਜਦੋਂ ਸਰੀਰ ਛੂਹਣ 'ਤੇ ਆਮ ਨਾਲੋਂ ਜ਼ਿਆਦਾ ਗਰਮ ਮਹਿਸੂਸ ਹੁੰਦਾ ਹੈ, ਅਤੇ/ਜਾਂ ਜਦੋਂ ਥਰਮਾਮੀਟਰ ਆਮ ਨਾਲੋਂ ਵੱਧ ਤਾਪਮਾਨ ਦਰਜ ਕਰਦਾ ਹੈ। ਬੁਖ਼ਾਰ ਇਨਫੈਕਸ਼ਨਾਂ ਦਾ ਇੱਕ ਆਮ ਲੱਛਣ ਹੈ, ਅਤੇ ਅਕਸਰ ਦੂਜੇ ਲੱਛਣਾਂ ਦੇ ਨਾਲ ਹੁੰਦਾ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਵਿੱਚ ਬੁਖ਼ਾਰ ਇੱਕ ਬਹੁਤ ਬਾਰੀਕ ਲੱਛਣ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਮਾਂ ਜਾਂ ਰਿਸ਼ਤੇਦਾਰਾਂ ਦੁਆਰਾ ਇਸ 'ਤੇ ਧਿਆਨ ਨਾ ਦਿੱਤਾ ਗਿਆ ਹੋਵੇ। ਜ਼ਿਆਦਾਤਰ ਭਾਈਚਾਰਿਆਂ/ਭਾਸ਼ਾਵਾਂ ਵਿੱਚ ਬੁਖ਼ਾਰ ਲਈ ਇੱਕ ਸਥਾਨਕ ਸ਼ਬਦ ਹੁੰਦਾ ਹੈ, ਜਿਸਨੂੰ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਸਥਾਨਕ ਭਾਸ਼ਾ ਅਨੁਵਾਦ ਵਿੱਚ ਸ਼ਾਮਲ ਕੀਤਾ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10153 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Fever is a term used when the body feels warmer than normal to the touch, and/or when a thermometer records a higher than normal temperature. Fever is a common symptom of infections, and often occurs along with other symptoms. In newborns, fever is a very subtle symptom, and may not have been noticed by the mother or relatives. Most communities/languages have a local term for fever, which should be included in the local language translation of the questionnaire. If the answer is "No/Don't know/Refused to answer", go to Id10153.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `NO/DK/Ref` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: English '"NO/DK/Ref"' retained.)

### M274. `question / Id10148_a / guidance_hint`
- **Item:** `question / Id10148_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">In most acute infections, fever is present for at least 1–2 days during the period leading to death. In some chronic infections, fever can be present for a longer duration. Obtaining the approximate duration is helpful in making the diagnosis of the specific infection. If less than 1 day or 24 hours, enter “0”. Use 1 week = 7 days to determine the number of days. For don’t know, enter “99”. For refused, enter “88”.</span>`
- **Previous Text:** `<span style="color:blue">ਜ਼ਿਆਦਾਤਰ ਤੇਜ਼ ਇਨਫੈਕਸ਼ਨਾਂ ਵਿੱਚ, ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਸਮੇਂ ਦੌਰਾਨ ਘੱਟੋ-ਘੱਟ 1–2 ਦਿਨ ਬੁਖ਼ਾਰ ਰਹਿੰਦਾ ਹੈ। ਕੁਝ ਲੰਬੇ ਸਮੇਂ ਦੀਆਂ ਇਨਫੈਕਸ਼ਨਾਂ ਵਿੱਚ, ਬੁਖ਼ਾਰ ਜ਼ਿਆਦਾ ਸਮੇਂ ਲਈ ਰਹਿ ਸਕਦਾ ਹੈ। ਅੰਦਾਜ਼ਨ ਸਮਾਂ ਪਤਾ ਲੱਗਣ ਨਾਲ ਖ਼ਾਸ ਇਨਫੈਕਸ਼ਨ ਦੀ ਪਛਾਣ ਕਰਨ ਵਿੱਚ ਮਦਦ ਮਿਲਦੀ ਹੈ। ਜੇਕਰ 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੋਵੇ, ਤਾਂ “0” ਦਰਜ ਕਰੋ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਪਤਾ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। 'ਪਤਾ ਨਹੀਂ' ਲਈ “99” ਦਰਜ ਕਰੋ। 'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕਰਨ' 'ਤੇ “88” ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In most acute infections, fever lasts at least 1–2 days during the period prior to death. In some long-term infections, fever may last longer. Knowing the approximate duration helps identify the specific infection. If less than 1 day or 24 hours, enter “0”. Use 1 week = 7 days to find the number of days. For 'Don't know' enter “99”. On 'Refused to answer' enter “88”.</span>`
- **Corrected Text:** `<span style="color:blue">ਜ਼ਿਆਦਾਤਰ ਤੇਜ਼ ਇਨਫੈਕਸ਼ਨਾਂ ਵਿੱਚ, ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਸਮੇਂ ਦੌਰਾਨ ਘੱਟੋ-ਘੱਟ 1–2 ਦਿਨ ਬੁਖ਼ਾਰ ਰਹਿੰਦਾ ਹੈ। ਕੁਝ ਲੰਬੇ ਸਮੇਂ ਦੀਆਂ ਇਨਫੈਕਸ਼ਨਾਂ ਵਿੱਚ, ਬੁਖ਼ਾਰ ਜ਼ਿਆਦਾ ਸਮੇਂ ਲਈ ਰਹਿ ਸਕਦਾ ਹੈ। ਅੰਦਾਜ਼ਨ ਸਮਾਂ ਪਤਾ ਲੱਗਣ ਨਾਲ ਖ਼ਾਸ ਇਨਫੈਕਸ਼ਨ ਦੀ ਪਛਾਣ ਕਰਨ ਵਿੱਚ ਮਦਦ ਮਿਲਦੀ ਹੈ। ਜੇਕਰ 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੋਵੇ, ਤਾਂ “0” ਦਰਜ ਕਰੋ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਪਤਾ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। "ਪਤਾ ਨਹੀਂ" ਲਈ “99” ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ “88” ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In most acute/fast infections, fever lasts for at least 1–2 days during the period before death. In some long-term (chronic) infections, fever can last for a longer time. Knowing the approximate duration helps in identifying the specific infection. If less than 1 day or 24 hours, enter “0”. Use 1 week = 7 days to find the number of days. For "Don't know", enter “99”. For "Refused to answer", enter “88”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: quotes non-canonical `'Refused'` string instead of exact `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M275. `question / Id10153 / guidance_hint`
- **Item:** `question / Id10153 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Cough is a common symptom and very important sign of infections and other conditions of the respiratory system. Respiratory conditions such as pneumonia are sometimes present during terminal stages of other illnesses especially in the elderly, hence a positive response to this question can be found. Ask this question with care and double check a negative response, as this will lead to a skip of all other questions on cough. If there is a positive response for cough, care should be taken in following up closely with the subsequent questions characterising the cough.for Nenonates:this is asked because cough can be a sign of a lung infection or other health problem related to the throat or chest. Although cough may not be a prominent sign of disease in newborn infants, it can be recalled by the mother, and is a useful diagnostic sign.  If "NO/DK/Ref", skip to Id10159.</span>`
- **Previous Text:** `<span style="color:blue">ਖੰਘ ਸਾਹ ਪ੍ਰਣਾਲੀ ਦੇ ਇਨਫੈਕਸ਼ਨਾਂ ਅਤੇ ਹੋਰ ਸਮੱਸਿਆਵਾਂ ਦਾ ਇੱਕ ਆਮ ਲੱਛਣ ਅਤੇ ਬਹੁਤ ਮਹੱਤਵਪੂਰਨ ਸੰਕੇਤ ਹੈ। ਸਾਹ ਸੰਬੰਧੀ ਬਿਮਾਰੀਆਂ ਜਿਵੇਂ ਕਿ ਨਿਮੋਨੀਆ ਕਈ ਵਾਰ ਹੋਰ ਬਿਮਾਰੀਆਂ ਦੇ ਅੰਤਿਮ ਪੜਾਵਾਂ ਦੌਰਾਨ, ਖਾਸ ਕਰਕੇ ਬਜ਼ੁਰਗਾਂ ਵਿੱਚ, ਮੌਜੂਦ ਹੁੰਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਇਸ ਸਵਾਲ ਦਾ ਹਾਂ-ਪੱਖੀ ਜਵਾਬ ਮਿਲ ਸਕਦਾ ਹੈ। ਇਹ ਸਵਾਲ ਧਿਆਨ ਨਾਲ ਪੁੱਛੋ ਅਤੇ ਨਾਂਹ-ਪੱਖੀ ਜਵਾਬ ਦੀ ਦੁਬਾਰਾ ਪੁਸ਼ਟੀ ਕਰੋ, ਕਿਉਂਕਿ ਇਸ ਨਾਲ ਖੰਘ ਬਾਰੇ ਹੋਰ ਸਾਰੇ ਸਵਾਲ ਛੁੱਟ ਜਾਣਗੇ। ਜੇਕਰ ਖੰਘ ਲਈ ਹਾਂ-ਪੱਖੀ ਜਵਾਬ ਮਿਲਦਾ ਹੈ, ਤਾਂ ਖੰਘ ਦੇ ਲੱਛਣਾਂ ਨੂੰ ਦਰਸਾਉਣ ਵਾਲੇ ਅਗਲੇ ਸਵਾਲਾਂ ਨੂੰ ਧਿਆਨ ਨਾਲ ਪੁੱਛਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ: ਇਹ ਇਸ ਲਈ ਪੁੱਛਿਆ ਜਾਂਦਾ ਹੈ ਕਿਉਂਕਿ ਖੰਘ ਫੇਫੜਿਆਂ ਦੀ ਇਨਫੈਕਸ਼ਨ ਜਾਂ ਗਲੇ ਜਾਂ ਛਾਤੀ ਨਾਲ ਸਬੰਧਤ ਹੋਰ ਸਿਹਤ ਸਮੱਸਿਆ ਦਾ ਸੰਕੇਤ ਹੋ ਸਕਦੀ ਹੈ। ਹਾਲਾਂਕਿ ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਵਿੱਚ ਖੰਘ ਬਿਮਾਰੀ ਦਾ ਕੋਈ ਮੁੱਖ ਲੱਛਣ ਨਹੀਂ ਹੋ ਸਕਦੀ, ਪਰ ਮਾਂ ਨੂੰ ਇਹ ਯਾਦ ਹੋ ਸਕਦਾ ਹੈ, ਅਤੇ ਇਹ ਜਾਂਚ ਲਈ ਇੱਕ ਲਾਭਦਾਇਕ ਸੰਕੇਤ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੋਵੇ, ਤਾਂ Id10159 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Cough is a common symptom and a very important sign of respiratory system infections and other problems. Respiratory diseases such as pneumonia are sometimes present during the terminal stages of other illnesses, especially in elderly people, so a positive answer may be obtained for this question. Ask this question carefully and re-confirm a negative answer, because doing so will skip all other questions about cough. If a positive answer is obtained for cough, the follow-up questions describing the characteristics of the cough must be asked carefully. For neonates: This is asked because cough may be a sign of lung infection or another health problem related to the throat or chest. Although cough might not be a major sign of illness in neonates, the mother might remember it, and it is a useful sign for diagnosis. If "No/Don't know/Refused to answer", go to Id10159.</span>`
- **Corrected Text:** `<span style="color:blue">ਖੰਘ ਸਾਹ ਪ੍ਰਣਾਲੀ ਦੇ ਇਨਫੈਕਸ਼ਨਾਂ ਅਤੇ ਹੋਰ ਸਮੱਸਿਆਵਾਂ ਦਾ ਇੱਕ ਆਮ ਲੱਛਣ ਅਤੇ ਬਹੁਤ ਮਹੱਤਵਪੂਰਨ ਸੰਕੇਤ ਹੈ। ਸਾਹ ਸੰਬੰਧੀ ਬਿਮਾਰੀਆਂ ਜਿਵੇਂ ਕਿ ਨਿਮੋਨੀਆ ਕਈ ਵਾਰ ਹੋਰ ਬਿਮਾਰੀਆਂ ਦੇ ਅੰਤਿਮ ਪੜਾਵਾਂ ਦੌਰਾਨ, ਖਾਸ ਕਰਕੇ ਬਜ਼ੁਰਗਾਂ ਵਿੱਚ, ਮੌਜੂਦ ਹੁੰਦੀਆਂ ਹਨ, ਇਸ ਲਈ ਇਸ ਸਵਾਲ ਦਾ ਹਾਂ-ਪੱਖੀ ਜਵਾਬ ਮਿਲ ਸਕਦਾ ਹੈ। ਇਹ ਸਵਾਲ ਧਿਆਨ ਨਾਲ ਪੁੱਛੋ ਅਤੇ ਨਾਂਹ-ਪੱਖੀ ਜਵਾਬ ਦੀ ਦੁਬਾਰਾ ਪੁਸ਼ਟੀ ਕਰੋ, ਕਿਉਂਕਿ ਇਸ ਨਾਲ ਖੰਘ ਬਾਰੇ ਹੋਰ ਸਾਰੇ ਸਵਾਲ ਛੁੱਟ ਜਾਣਗੇ। ਜੇਕਰ ਖੰਘ ਲਈ ਹਾਂ-ਪੱਖੀ ਜਵਾਬ ਮਿਲਦਾ ਹੈ, ਤਾਂ ਖੰਘ ਦੇ ਲੱਛਣਾਂ ਨੂੰ ਦਰਸਾਉਣ ਵਾਲੇ ਅਗਲੇ ਸਵਾਲਾਂ ਨੂੰ ਧਿਆਨ ਨਾਲ ਪੁੱਛਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ: ਇਹ ਇਸ ਲਈ ਪੁੱਛਿਆ ਜਾਂਦਾ ਹੈ ਕਿਉਂਕਿ ਖੰਘ ਫੇਫੜਿਆਂ ਦੀ ਇਨਫੈਕਸ਼ਨ ਜਾਂ ਗਲੇ ਜਾਂ ਛਾਤੀ ਨਾਲ ਸਬੰਧਤ ਹੋਰ ਸਿਹਤ ਸਮੱਸਿਆ ਦਾ ਸੰਕੇਤ ਹੋ ਸਕਦੀ ਹੈ। ਹਾਲਾਂਕਿ ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਵਿੱਚ ਖੰਘ ਬਿਮਾਰੀ ਦਾ ਕੋਈ ਮੁੱਖ ਲੱਛਣ ਨਹੀਂ ਹੋ ਸਕਦੀ, ਪਰ ਮਾਂ ਨੂੰ ਇਹ ਯਾਦ ਹੋ ਸਕਦਾ ਹੈ, ਅਤੇ ਇਹ ਜਾਂਚ ਲਈ ਇੱਕ ਲਾਭਦਾਇਕ ਸੰਕੇਤ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੋਵੇ, ਤਾਂ Id10159 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Cough is a common symptom and a very important sign of respiratory system infections and other problems. Respiratory illnesses such as pneumonia are sometimes present during the final stages of other diseases, especially in the elderly, so an affirmative answer to this question may be obtained. Ask this question carefully and re-confirm a negative answer, because this will skip all further questions about cough. If an affirmative answer is obtained for cough, the subsequent questions describing the characteristics/symptoms of the cough should be asked carefully. For newborns: this is asked because cough can be a sign of a lung infection or another health problem related to the throat or chest. Although cough may not be a main symptom of illness in newborns, the mother may remember it, and it is a useful clue/sign for investigation. If "No/Don't know/Refused to answer", go to Id10159.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M276. `question / Id10159 / guidance_hint`
- **Item:** `question / Id10159 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Breathing difficulties are an important feature that aid identification of the cause of death, and can be observed in the form of abnormally noisy breathing, as if created by some sort of obstruction in the airways (windpipe).Breathlessness is defined as taking deep breaths, or having a feeling of or observed to be making an excessive or extra effort to breathe. A short period of breathlessness can occur in association with pneumonia as part of the terminal illness in neonates.If the deceased was reported to have difficulty breathing and/or breathlessness, record “Yes”. If the response is "NO/DK/Ref", skip to Id10166.</span>`
- **Previous Text:** `<span style="color:blue">ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ ਜੋ ਮੌਤ ਦਾ ਕਾਰਨ ਪਛਾਣਨ ਵਿੱਚ ਮਦਦ ਕਰਦਾ ਹੈ, ਅਤੇ ਇਸਨੂੰ ਅਸਾਧਾਰਨ ਤੌਰ 'ਤੇ ਆਵਾਜ਼ ਵਾਲੇ ਸਾਹ ਦੇ ਰੂਪ ਵਿੱਚ ਦੇਖਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ ਸਾਹ ਦੀ ਨਾਲੀ ਵਿੱਚ ਕਿਸੇ ਰੁਕਾਵਟ ਕਾਰਨ ਹੋ ਰਿਹਾ ਹੋਵੇ। ਸਾਹ ਫੁੱਲਣ ਨੂੰ ਡੂੰਘੇ ਸਾਹ ਲੈਣ, ਜਾਂ ਸਾਹ ਲੈਣ ਲਈ ਬਹੁਤ ਜ਼ਿਆਦਾ ਜਾਂ ਵਾਧੂ ਜ਼ੋਰ ਲਗਾਉਣ ਦੇ ਅਹਿਸਾਸ ਜਾਂ ਦੇਖਣ ਵਜੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤਾ ਗਿਆ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਵਿੱਚ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੇ ਹਿੱਸੇ ਵਜੋਂ ਨਿਮੋਨੀਆ ਦੇ ਨਾਲ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਸਾਹ ਫੁੱਲਣ ਦੀ ਸਮੱਸਿਆ ਹੋ ਸਕਦੀ ਹੈ। ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਅਤੇ/ਜਾਂ ਸਾਹ ਫੁੱਲਣ ਦੀ ਰਿਪੋਰਟ ਕੀਤੀ ਗਈ ਸੀ, ਤਾਂ “ਹਾਂ” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10166 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Difficulty breathing is an important symptom that helps identify the cause of death, and may be observed in the form of unusually noisy breathing, as if caused by some obstruction in the airway. Breathlessness is defined as taking deep breaths, or feeling or observing excessive or extra effort to breathe. Neonates may have breathlessness for a short period along with pneumonia as part of the final illness. If difficulty breathing and/or breathlessness was reported in the deceased person, enter “Yes”. If the answer is "No/Don't know/Refused", go to Id10166.</span>`
- **Corrected Text:** `<span style="color:blue">ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ ਜੋ ਮੌਤ ਦਾ ਕਾਰਨ ਪਛਾਣਨ ਵਿੱਚ ਮਦਦ ਕਰਦਾ ਹੈ, ਅਤੇ ਇਸਨੂੰ ਅਸਾਧਾਰਨ ਤੌਰ 'ਤੇ ਆਵਾਜ਼ ਵਾਲੇ ਸਾਹ ਦੇ ਰੂਪ ਵਿੱਚ ਦੇਖਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ ਸਾਹ ਦੀ ਨਾਲੀ ਵਿੱਚ ਕਿਸੇ ਰੁਕਾਵਟ ਕਾਰਨ ਹੋ ਰਿਹਾ ਹੋਵੇ। ਸਾਹ ਫੁੱਲਣ ਨੂੰ ਡੂੰਘੇ ਸਾਹ ਲੈਣ, ਜਾਂ ਸਾਹ ਲੈਣ ਲਈ ਬਹੁਤ ਜ਼ਿਆਦਾ ਜਾਂ ਵਾਧੂ ਜ਼ੋਰ ਲਗਾਉਣ ਦੇ ਅਹਿਸਾਸ ਜਾਂ ਦੇਖਣ ਵਜੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤਾ ਗਿਆ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਵਿੱਚ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੇ ਹਿੱਸੇ ਵਜੋਂ ਨਿਮੋਨੀਆ ਦੇ ਨਾਲ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਸਾਹ ਫੁੱਲਣ ਦੀ ਸਮੱਸਿਆ ਹੋ ਸਕਦੀ ਹੈ। ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਅਤੇ/ਜਾਂ ਸਾਹ ਫੁੱਲਣ ਦੀ ਰਿਪੋਰਟ ਕੀਤੀ ਗਈ ਸੀ, ਤਾਂ “ਹਾਂ” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10166 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Difficulty in breathing is an important symptom that helps identify the cause of death, and it may be observed as unusually noisy breathing, as if happening due to some obstruction in the airway. Breathlessness (shortness of breath) is defined as the sensation or observation of taking deep breaths, or exerting excessive or extra effort to breathe. Newborns may have a problem of breathlessness for a short duration with pneumonia as part of the final illness. If the deceased person was reported to have difficulty in breathing and/or breathlessness, enter “Yes”. If the answer is "No/Don't know/Refused to answer", go to Id10166.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M277. `question / Id10161_0 / guidance_hint`
- **Item:** `question / Id10161_0 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Duration of the difficult breathing or breathlessness can help understand the severity of the illness and its relationship to the cause of death. Record the number of days for which the child was observed to be having difficulty breathing or being breathless. If it was observed only less than 1 day = 0 days. A response to the duration of difficulty breathing can go from 0–30 days. Use 1 week = 7 days to determine the number of days. For don’t know, enter “99”. For refused, enter “88”.</span>`
- **Previous Text:** `<span style="color:blue">ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਜਾਂ ਸਾਹ ਫੁੱਲਣ ਦਾ ਸਮਾਂ ਬਿਮਾਰੀ ਦੀ ਗੰਭੀਰਤਾ ਅਤੇ ਮੌਤ ਦਾ ਕਾਰਨ ਨਾਲ ਇਸਦੇ ਸਬੰਧ ਨੂੰ ਸਮਝਣ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦਾ ਹੈ। ਉਹਨਾਂ ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਦਰਜ ਕਰੋ ਜਿੰਨੇ ਦਿਨ ਬੱਚੇ ਨੂੰ ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਜਾਂ ਸਾਹ ਫੁੱਲਣ ਦੀ ਸਮੱਸਿਆ ਦੇਖੀ ਗਈ ਸੀ। ਜੇਕਰ ਇਹ ਸਿਰਫ਼ 1 ਦਿਨ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਦੇਖਿਆ ਗਿਆ ਸੀ = 0 ਦਿਨ। ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਦੇ ਸਮੇਂ ਦਾ ਜਵਾਬ 0–30 ਦਿਨਾਂ ਤੱਕ ਹੋ ਸਕਦਾ ਹੈ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਤੈਅ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। 'ਪਤਾ ਨਹੀਂ' ਲਈ, “99” ਦਰਜ ਕਰੋ। 'ਇਨਕਾਰ' ਲਈ, “88” ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The duration of difficulty breathing or breathlessness can help understand the severity of the illness and its relationship with the cause of death. Enter the number of days for which difficulty breathing or breathlessness was observed in the baby. If it was observed for less than 1 day only = 0 days. The answer for duration of difficulty breathing may be 0–30 days. Use 1 week = 7 days to determine the number of days. For 'Don't know', enter “99”. For 'Refused', enter “88”.</span>`
- **Corrected Text:** `<span style="color:blue">ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਜਾਂ ਸਾਹ ਫੁੱਲਣ ਦਾ ਸਮਾਂ ਬਿਮਾਰੀ ਦੀ ਗੰਭੀਰਤਾ ਅਤੇ ਮੌਤ ਦੇ ਕਾਰਨ ਨਾਲ ਇਸਦੇ ਸਬੰਧ ਨੂੰ ਸਮਝਣ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦਾ ਹੈ। ਉਹਨਾਂ ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਦਰਜ ਕਰੋ ਜਿੰਨੇ ਦਿਨ ਬੱਚੇ ਨੂੰ ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਜਾਂ ਸਾਹ ਫੁੱਲਣ ਦੀ ਸਮੱਸਿਆ ਦੇਖੀ ਗਈ ਸੀ। ਜੇਕਰ ਇਹ ਸਿਰਫ਼ 1 ਦਿਨ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਦੇਖਿਆ ਗਿਆ ਸੀ = 0 ਦਿਨ। ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਦੇ ਸਮੇਂ ਦਾ ਜਵਾਬ 0–30 ਦਿਨਾਂ ਤੱਕ ਹੋ ਸਕਦਾ ਹੈ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਤੈਅ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। "ਪਤਾ ਨਹੀਂ" ਲਈ, “99” ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ, “88” ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The duration of difficulty in breathing or breathlessness can help in understanding the severity of the illness and its connection to the cause of death. Enter the number of days for which difficulty in breathing or breathlessness was observed in the child. If it was observed for less than 1 day only = 0 days. The answer for the duration of difficulty in breathing can be from 0–30 days. Use 1 week = 7 days to determine the number of days. For "Don't know", enter “99”. For "Refused to answer", enter “88”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: quotes non-canonical `'Refused'` string instead of exact `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. Punjabi oblique-case grammar error before postposition: `'ਮੌਤ ਦਾ ਕਾਰਨ ਨਾਲ'` -> `'ਮੌਤ ਦੇ ਕਾਰਨ ਨਾਲ'`.

### M278. `question / Id10165 / guidance_hint`
- **Item:** `question / Id10165 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">As described above, the breathing difficulty causing wheezing in asthma is on and off, over months and years, and is an important feature. Noisy difficult breathing associated with childhood pneumonia can be continuous during the illness. In neonatal and infant pneumonia, noisy breathing occurs only continuously with each breath, during the terminal illness, for only several hours up to 2–3 days prior to death. Clarify whether the difficulty in breathing during the final illness was continuous or on and off.</span>`
- **Previous Text:** `<span style="color:blue">ਜਿਵੇਂ ਕਿ ਉੱਪਰ ਦੱਸਿਆ ਗਿਆ ਹੈ, ਦਮੇ ਵਿੱਚ ਘਰਘਰਾਹਟ ਪੈਦਾ ਕਰਨ ਵਾਲੀ ਸਾਹ ਦੀ ਤਕਲੀਫ਼ ਮਹੀਨਿਆਂ ਅਤੇ ਸਾਲਾਂ ਦੌਰਾਨ ਰੁਕ-ਰੁਕ ਕੇ ਹੁੰਦੀ ਹੈ, ਅਤੇ ਇਹ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ। ਬਚਪਨ ਦੇ ਨਿਮੋਨੀਆ ਨਾਲ ਜੁੜਿਆ ਆਵਾਜ਼ ਵਾਲਾ ਔਖਾ ਸਾਹ ਬਿਮਾਰੀ ਦੌਰਾਨ ਲਗਾਤਾਰ ਹੋ ਸਕਦਾ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਅਤੇ ਸ਼ਿਸ਼ੂਆਂ ਦੇ ਨਿਮੋਨੀਆ ਵਿੱਚ, ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ, ਮੌਤ ਤੋਂ ਕੁਝ ਘੰਟੇ ਪਹਿਲਾਂ ਤੋਂ ਲੈ ਕੇ 2-3 ਦਿਨ ਪਹਿਲਾਂ ਤੱਕ ਹਰ ਸਾਹ ਦੇ ਨਾਲ ਲਗਾਤਾਰ ਆਵਾਜ਼ ਵਾਲਾ ਸਾਹ ਆਉਂਦਾ ਹੈ। ਸਪੱਸ਼ਟ ਕਰੋ ਕਿ ਕੀ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਲਗਾਤਾਰ ਸੀ ਜਾਂ ਰੁਕ-ਰੁਕ ਕੇ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">As described above, breathing difficulty causing wheezing in asthma occurs intermittently (on and off) over months and years, and this is an important characteristic. Noisy laboured breathing associated with childhood pneumonia may be continuous during the illness. In pneumonia of neonates and infants, noisy breathing comes continuously with every breath during the final illness, from a few hours before death up to 2-3 days before death. Clarify whether difficulty breathing during the final illness was continuous or intermittent (on and off).</span>`
- **Corrected Text:** `<span style="color:blue">ਜਿਵੇਂ ਕਿ ਉੱਪਰ ਦੱਸਿਆ ਗਿਆ ਹੈ, ਦਮੇ ਵਿੱਚ ਸਾਹ ਵਿੱਚੋਂ ਸਾਂ-ਸਾਂ ਜਾਂ ਸੀਟੀ ਦੀ ਆਵਾਜ਼ (ਵੀਜ਼ਿੰਗ) ਪੈਦਾ ਕਰਨ ਵਾਲੀ ਸਾਹ ਦੀ ਤਕਲੀਫ਼ ਮਹੀਨਿਆਂ ਅਤੇ ਸਾਲਾਂ ਦੌਰਾਨ ਰੁਕ-ਰੁਕ ਕੇ ਹੁੰਦੀ ਹੈ, ਅਤੇ ਇਹ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ। ਬਚਪਨ ਦੇ ਨਿਮੋਨੀਆ ਨਾਲ ਜੁੜਿਆ ਆਵਾਜ਼ ਵਾਲਾ ਔਖਾ ਸਾਹ ਬਿਮਾਰੀ ਦੌਰਾਨ ਲਗਾਤਾਰ ਹੋ ਸਕਦਾ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਅਤੇ ਸ਼ਿਸ਼ੂਆਂ ਦੇ ਨਿਮੋਨੀਆ ਵਿੱਚ, ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ, ਮੌਤ ਤੋਂ ਕੁਝ ਘੰਟੇ ਪਹਿਲਾਂ ਤੋਂ ਲੈ ਕੇ 2-3 ਦਿਨ ਪਹਿਲਾਂ ਤੱਕ ਹਰ ਸਾਹ ਦੇ ਨਾਲ ਲਗਾਤਾਰ ਆਵਾਜ਼ ਵਾਲਾ ਸਾਹ ਆਉਂਦਾ ਹੈ। ਸਪੱਸ਼ਟ ਕਰੋ ਕਿ ਕੀ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਲਗਾਤਾਰ ਸੀ ਜਾਂ ਰੁਕ-ਰੁਕ ਕੇ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">As mentioned above, in asthma, breathing difficulty producing a whistling or wheezing sound (wheezing) in the breath occurs intermittently over months and years, and this is an important symptom. Noisy difficult breathing associated with childhood pneumonia may be continuous during the illness. In pneumonia of newborns and infants, during the final illness, continuous noisy breathing occurs with every breath from a few hours before death up to 2-3 days before. Clarify whether the difficulty in breathing during the final illness was continuous or intermittent.</span>`
- **Clinical / Verbal Autopsy Rationale:** Align 'wheezing' term ('ਘਰਘਰਾਹਟ' -> 'ਸਾਹ ਵਿੱਚੋਂ ਸਾਂ-ਸਾਂ ਜਾਂ ਸੀਟੀ ਦੀ ਆਵਾਜ਼ (ਵੀਜ਼ਿੰਗ)') across respiratory guidance.

### M279. `question / Id10166 / guidance_hint`
- **Item:** `question / Id10166 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Fast breathing usually accompanies fever, and is one of the signs of pneumonia in neonates and children. This is a subtle sign, and may not be noticed to be independent of breathlessness or noisy breathing. This is usually a subjective observation of the respondent, so record the response as told, without further probing. Neonates and children if the response is "NO/DK/Ref", skip to Id10172. For ADULTS ONLY - if "NO/DK/Ref" skips to Id10173_a</span>`
- **Previous Text:** `<span style="color:blue">ਤੇਜ਼ ਸਾਹ ਆਮ ਤੌਰ 'ਤੇ ਬੁਖ਼ਾਰ ਦੇ ਨਾਲ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਇਹ ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਅਤੇ ਬੱਚਿਆਂ ਵਿੱਚ ਨਿਮੋਨੀਆ ਦੇ ਲੱਛਣਾਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ। ਇਹ ਇੱਕ ਬਾਰੀਕ ਲੱਛਣ ਹੈ, ਅਤੇ ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਸਾਹ ਚੜ੍ਹਨ ਜਾਂ ਆਵਾਜ਼ ਵਾਲੇ ਸਾਹ ਤੋਂ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਧਿਆਨ ਵਿੱਚ ਨਾ ਆਇਆ ਹੋਵੇ। ਇਹ ਆਮ ਤੌਰ 'ਤੇ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦਾ ਆਪਣਾ ਅੰਦਾਜ਼ਾ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਬਿਨਾਂ ਹੋਰ ਪੁੱਛਗਿੱਛ ਕੀਤੇ ਜਿਵੇਂ ਦੱਸਿਆ ਗਿਆ ਹੈ ਉਸੇ ਤਰ੍ਹਾਂ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਅਤੇ ਬੱਚਿਆਂ ਲਈ ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10172 'ਤੇ ਜਾਓ। ਸਿਰਫ਼ ਬਾਲਗਾਂ ਲਈ - ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ ਤਾਂ Id10173_a 'ਤੇ ਜਾਓ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Fast breathing usually accompanies fever, and is one of the signs of pneumonia in neonates and children. It is a subtle sign, and might not have been noticed separately from breathlessness or noisy breathing. This is usually the respondent's own impression, so without further probing record the answer just as stated. For neonates and children if the answer is "No/Don't know/Refused", go to Id10172. For adults only - if "No/Don't know/Refused" go to Id10173_a</span>`
- **Corrected Text:** `<span style="color:blue">ਤੇਜ਼ ਸਾਹ ਆਮ ਤੌਰ 'ਤੇ ਬੁਖ਼ਾਰ ਦੇ ਨਾਲ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਇਹ ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਅਤੇ ਬੱਚਿਆਂ ਵਿੱਚ ਨਿਮੋਨੀਆ ਦੇ ਲੱਛਣਾਂ ਵਿੱਚੋਂ ਇੱਕ ਹੈ। ਇਹ ਇੱਕ ਬਾਰੀਕ ਲੱਛਣ ਹੈ, ਅਤੇ ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਸਾਹ ਚੜ੍ਹਨ ਜਾਂ ਆਵਾਜ਼ ਵਾਲੇ ਸਾਹ ਤੋਂ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਧਿਆਨ ਵਿੱਚ ਨਾ ਆਇਆ ਹੋਵੇ। ਇਹ ਆਮ ਤੌਰ 'ਤੇ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦਾ ਆਪਣਾ ਅੰਦਾਜ਼ਾ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਬਿਨਾਂ ਹੋਰ ਪੁੱਛਗਿੱਛ ਕੀਤੇ ਜਿਵੇਂ ਦੱਸਿਆ ਗਿਆ ਹੈ ਉਸੇ ਤਰ੍ਹਾਂ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਅਤੇ ਬੱਚਿਆਂ ਲਈ ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10172 'ਤੇ ਜਾਓ। ਸਿਰਫ਼ ਬਾਲਗਾਂ ਲਈ - ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ ਤਾਂ Id10173_a 'ਤੇ ਜਾਓ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Fast breathing usually occurs along with fever, and it is one of the symptoms of pneumonia in newborns and children. It is a subtle symptom, and may not have been noticed separately from breathlessness or noisy breathing. This is usually the respondent's own impression/estimate, so record the answer as reported without probing further. For newborns and children, if the answer is "No/Don't know/Refused to answer", go to Id10172. For adults only - if "No/Don't know/Refused to answer" go to Id10173_a</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. Punjabi oblique-case grammar error before postposition: `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦਾ'` -> `'ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦਾ'`. (BT note: Minor grammar: 'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦਾ' -> 'ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦਾ'.)

### M280. `question / Id10167_units / guidance_hint`
- **Item:** `question / Id10167_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:**
~~~text
<span style="color:blue">Usually the duration of fast breathing in the case of pneumonia will be similar to the duration of the final illness. If the respondent reports a longer duration of fast breathing 2022 WHO VA questionnaire for the death of a child aged under 4 weeks to 11 years than final illness clarify that you are asking about the fast breathing during the final illness. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 60 months. If the response given was greater than 60 months, confirm the response, and enter "60". If the respondent can’t recall exactly the duration of the fast breathing, prompt and record according to what is medically relevant to capture. If the fast breathing lasted:</span>
<span style="color:blue">● less than 2 weeks - interviewer to enter 13 days;</span>
<span style="color:blue">● at least weeks – interviewer to enter 15 days.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਆਮ ਤੌਰ 'ਤੇ ਨਿਮੋਨੀਆ ਦੇ ਮਾਮਲੇ ਵਿੱਚ ਤੇਜ਼ ਸਾਹ ਚੱਲਣ ਦਾ ਸਮਾਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੇ ਸਮੇਂ ਜਿੰਨਾ ਹੀ ਹੋਵੇਗਾ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ 4 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਤੋਂ ਲੈ ਕੇ 11 ਸਾਲ ਤੱਕ ਦੀ ਉਮਰ ਦੇ ਬੱਚੇ ਦੀ ਮੌਤ ਲਈ 2022 WHO VA ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਨਾਲੋਂ ਤੇਜ਼ ਸਾਹ ਦਾ ਲੰਬਾ ਸਮਾਂ ਦੱਸਦਾ ਹੈ, ਤਾਂ ਸਪੱਸ਼ਟ ਕਰੋ ਕਿ ਤੁਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਤੇਜ਼ ਸਾਹ ਚੱਲਣ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹੋ। ਜਵਾਬ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਇਕਾਈ ਚੁਣੋ – ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਸਹੀ ਜਵਾਬ 0–30 ਦਿਨ ਜਾਂ 1–60 ਮਹੀਨਿਆਂ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਇੱਕ ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ "60" ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਤੇਜ਼ ਸਾਹ ਚੱਲਣ ਦਾ ਸਹੀ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਆਉਂਦਾ, ਤਾਂ ਅੰਦਾਜ਼ਾ ਲਗਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਜੋ ਢੁਕਵਾਂ ਹੈ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਤੇਜ਼ ਸਾਹ ਚੱਲਣਾ:</span>
<span style="color:blue">● 2 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਰਿਹਾ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 13 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ 2 ਹਫ਼ਤੇ ਰਿਹਾ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 15 ਦਿਨ ਦਰਜ ਕਰੇ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Usually in the case of pneumonia the duration of fast breathing will be equal to the duration of the final illness. If the respondent reports a longer duration of fast breathing than the final illness in the 2022 WHO VA questionnaire for death of a child aged from under 4 weeks up to 11 years, clarify that you are asking about fast breathing during the final illness. Select the most appropriate unit according to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A plausible answer is less than 60 months. If the given answer was more than 60 months, confirm the answer, and enter "60". If the respondent cannot recall the exact duration of fast breathing, help estimate and record according to what is medically appropriate. If fast breathing:</span>
<span style="color:blue">● Lasted less than 2 weeks - interviewer should enter 13 days;</span>
<span style="color:blue">● Lasted at least 2 weeks – interviewer should enter 15 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਆਮ ਤੌਰ 'ਤੇ ਨਿਮੋਨੀਆ ਦੇ ਮਾਮਲੇ ਵਿੱਚ ਤੇਜ਼ ਸਾਹ ਚੱਲਣ ਦਾ ਸਮਾਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੇ ਸਮੇਂ ਜਿੰਨਾ ਹੀ ਹੋਵੇਗਾ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ 4 ਹਫ਼ਤਿਆਂ ਤੋਂ ਲੈ ਕੇ 11 ਸਾਲ ਤੱਕ ਦੀ ਉਮਰ ਦੇ ਬੱਚੇ ਦੀ ਮੌਤ ਲਈ 2022 ਡਬਲਯੂ.ਐੱਚ.ਓ. ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਨਾਲੋਂ ਤੇਜ਼ ਸਾਹ ਦਾ ਲੰਬਾ ਸਮਾਂ ਦੱਸਦਾ ਹੈ, ਤਾਂ ਸਪੱਸ਼ਟ ਕਰੋ ਕਿ ਤੁਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਤੇਜ਼ ਸਾਹ ਚੱਲਣ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹੋ। ਜਵਾਬ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਇਕਾਈ ਚੁਣੋ – ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਸਹੀ ਜਵਾਬ 0–30 ਦਿਨ ਜਾਂ 1–60 ਮਹੀਨਿਆਂ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਇੱਕ ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ "60" ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਤੇਜ਼ ਸਾਹ ਚੱਲਣ ਦਾ ਸਹੀ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਆਉਂਦਾ, ਤਾਂ ਅੰਦਾਜ਼ਾ ਲਗਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਜੋ ਢੁਕਵਾਂ ਹੈ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਤੇਜ਼ ਸਾਹ ਚੱਲਣਾ:</span>
<span style="color:blue">● 2 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਰਿਹਾ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 13 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ 2 ਹਫ਼ਤੇ ਰਿਹਾ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 15 ਦਿਨ ਦਰਜ ਕਰੇ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Usually in a case of pneumonia, the duration of fast breathing will be equal to the duration of the final illness. If the respondent reports a duration of fast breathing longer than the final illness in the 2022 WHO Verbal Autopsy (VA) questionnaire for the death of a child aged from 4 weeks to 11 years, clarify that you are asking about fast breathing during the final illness. Choose the most appropriate unit according to the answer – days or months. A valid/correct answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A plausible/expected answer is less than 60 months. If the given answer was more than 60 months, confirm the answer, and enter "60". If the respondent does not remember the exact duration of fast breathing, help them estimate and record according to what is medically appropriate. If fast breathing:</span>
<span style="color:blue">● lasted less than 2 weeks - interviewer enter 13 days;</span>
<span style="color:blue">● lasted at least 2 weeks – interviewer enter 15 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Inverted child lower age bound in WHO boilerplate + raw Latin: `'4 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਤੋਂ ਲੈ ਕੇ 11 ਸਾਲ ਤੱਕ'` literally says 'from LESS THAN 4 weeks up to 11 years' instead of `'4 ਹਫ਼ਤਿਆਂ ਤੋਂ ਲੈ ਕੇ 11 ਸਾਲ ਤੱਕ'`, and retains raw `'WHO VA'`. Retains raw English/Latin token(s) `WHO, VA` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: WARNING: Age-bound inversion! '4 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਤੋਂ ਲੈ ਕੇ 11 ਸਾਲ ਤੱਕ' says 'from LESS THAN 4 weeks up to 11 years' (child module is 4 weeks to 11 years!). Also Latin 'WHO VA' retained.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M281. `question / Id10173_a / guidance_hint`
- **Item:** `question / Id10173_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Wheezing is a whistling sound that comes from the chest while breathing out. The VA interviewer should be trained to demonstrate wheezing to the respondent. Play audio file if available. </span>`
- **Previous Text:** `<span style="color:blue">ਘਰਘਰਾਹਟ (ਵ੍ਹੀਜ਼ਿੰਗ) ਸਾਹ ਬਾਹਰ ਕੱਢਣ ਵੇਲੇ ਛਾਤੀ ਵਿੱਚੋਂ ਆਉਣ ਵਾਲੀ ਸੀਟੀ ਵਰਗੀ ਆਵਾਜ਼ ਹੁੰਦੀ ਹੈ। ਵੀ.ਏ. ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਨੂੰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਘਰਘਰਾਹਟ ਦੀ ਆਵਾਜ਼ ਕੱਢ ਕੇ ਦਿਖਾਉਣ ਲਈ ਸਿਖਲਾਈ ਦਿੱਤੀ ਜਾਣੀ ਚਾਹੀਦੀ ਹੈ। ਜੇਕਰ ਆਡੀਓ ਫ਼ਾਈਲ ਉਪਲਬਧ ਹੋਵੇ ਤਾਂ ਚਲਾਓ। </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Wheezing (wheezing) is a whistling-like sound coming from the chest when breathing out. The VA interviewer must be trained to demonstrate the wheezing sound to the respondent. Play the audio file if available. </span>`
- **Corrected Text:** `<span style="color:blue">ਸਾਹ ਵਿੱਚੋਂ ਸਾਂ-ਸਾਂ ਜਾਂ ਸੀਟੀ ਵਰਗੀ ਆਵਾਜ਼ (ਵੀਜ਼ਿੰਗ) ਸਾਹ ਬਾਹਰ ਕੱਢਣ ਵੇਲੇ ਛਾਤੀ ਵਿੱਚੋਂ ਆਉਣ ਵਾਲੀ ਸੀਟੀ ਵਰਗੀ ਆਵਾਜ਼ ਹੁੰਦੀ ਹੈ। ਵੀ.ਏ. ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਨੂੰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਾਂ-ਸਾਂ ਜਾਂ ਸੀਟੀ ਦੀ ਆਵਾਜ਼ ਕੱਢ ਕੇ ਦਿਖਾਉਣ ਲਈ ਸਿਖਲਾਈ ਦਿੱਤੀ ਜਾਣੀ ਚਾਹੀਦੀ ਹੈ। ਜੇਕਰ ਆਡੀਓ ਫ਼ਾਈਲ ਉਪਲਬਧ ਹੋਵੇ ਤਾਂ ਚਲਾਓ। </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A hissing or whistling-like sound in the breath (wheezing) is a whistling-like sound coming from the chest when breathing out. The VA interviewer should be trained to demonstrate the hissing or whistling sound to the respondent. If an audio file is available, play it. </span>`
- **Clinical / Verbal Autopsy Rationale:** Uses `'ਘਰਘਰਾਹਟ'` as primary term for wheezing instead of `'ਸਾਂ-ਸਾਂ ਜਾਂ ਸੀਟੀ ਵਰਗੀ ਆਵਾਜ਼'`.

### M282. `question / Id10173_nc / guidance_hint`
- **Item:** `question / Id10173_nc / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">VA interviewers should be aware of and be able to describe and/or demonstrate these examples of difficulty in breathing which produce abnormal sounds, and record the response accordingly. These include a whistling sound (commonly called wheezing). Other abnormal sounds produced during difficult breathing in neonates with respiratory illness are stridor (noisy while breathing in) and grunting (noisy while breathing out). Use audio files if available. Demonstrate the three different types of breathing and ask whether (s)he had any of them. Select the relevant box.</span>`
- **Previous Text:** `<span style="color:blue">ਵੀ.ਏ. ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਿਆਂ ਨੂੰ ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਦੀਆਂ ਇਹਨਾਂ ਮਿਸਾਲਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਅਸਾਧਾਰਨ ਆਵਾਜ਼ਾਂ ਨਿਕਲਦੀਆਂ ਹਨ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਇਹ ਬੋਲ ਕੇ/ਕਰ ਕੇ ਦਿਖਾਉਣ ਦੇ ਯੋਗ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ। ਇਸ ਵਿੱਚ ਸੀਟੀ ਵਰਗੀ ਆਵਾਜ਼ (ਜਿਸਨੂੰ ਆਮ ਤੌਰ 'ਤੇ ਘਰਘਰਾਹਟ/ਵ੍ਹੀਜ਼ਿੰਗ ਕਿਹਾ ਜਾਂਦਾ ਹੈ) ਸ਼ਾਮਲ ਹੈ। ਸਾਹ ਦੀ ਬਿਮਾਰੀ ਵਾਲੇ ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਵਿੱਚ ਸਾਹ ਲੈਣ ਦੀ ਤਕਲੀਫ਼ ਦੌਰਾਨ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਹੋਰ ਅਸਾਧਾਰਨ ਆਵਾਜ਼ਾਂ ਵਿੱਚ ਸਟ੍ਰਾਈਡਰ (ਸਾਹ ਅੰਦਰ ਖਿੱਚਣ ਵੇਲੇ ਆਵਾਜ਼ ਆਉਣਾ) ਅਤੇ ਗ੍ਰੰਟਿੰਗ (ਸਾਹ ਬਾਹਰ ਕੱਢਣ ਵੇਲੇ ਆਵਾਜ਼ ਆਉਣਾ) ਸ਼ਾਮਲ ਹਨ। ਜੇਕਰ ਆਡੀਓ ਫ਼ਾਈਲਾਂ ਉਪਲਬਧ ਹੋਣ ਤਾਂ ਵਰਤੋਂ ਕਰੋ। ਤਿੰਨ ਵੱਖ-ਵੱਖ ਕਿਸਮਾਂ ਦੇ ਸਾਹ ਦੀਆਂ ਆਵਾਜ਼ਾਂ ਕੱਢ ਕੇ ਦਿਖਾਓ ਅਤੇ ਪੁੱਛੋ ਕਿ ਕੀ ਉਹਨਾਂ ਨੂੰ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਸਮੱਸਿਆ ਸੀ। ਸੰਬੰਧਿਤ ਖ਼ਾਨਾ ਚੁਣੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">VA interviewers should be familiar with these examples of difficulty breathing in which abnormal sounds are produced and should be able to vocalize/demonstrate them, and record the answer accordingly. This includes a whistling-like sound (commonly called wheezing / 'ਘਰਘਰਾਹਟ/ਵ੍ਹੀਜ਼ਿੰਗ'). Other abnormal sounds produced during difficulty breathing in neonates with respiratory illness include stridor (sound coming when breathing in) and grunting (sound coming when breathing out). Use audio files if available. Demonstrate the three different types of breathing sounds and ask whether they had any of these problems. Select the relevant box.</span>`
- **Corrected Text:** `<span style="color:blue">ਵੀ.ਏ. ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਿਆਂ ਨੂੰ ਸਾਹ ਲੈਣ ਵਿੱਚ ਤਕਲੀਫ਼ ਦੀਆਂ ਇਹਨਾਂ ਮਿਸਾਲਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਅਸਾਧਾਰਨ ਆਵਾਜ਼ਾਂ ਨਿਕਲਦੀਆਂ ਹਨ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਇਹ ਬੋਲ ਕੇ/ਕਰ ਕੇ ਦਿਖਾਉਣ ਦੇ ਯੋਗ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ। ਇਸ ਵਿੱਚ ਸੀਟੀ ਵਰਗੀ ਆਵਾਜ਼ (ਜਿਸਨੂੰ ਆਮ ਤੌਰ 'ਤੇ ਸਾਹ ਵਿੱਚੋਂ ਸਾਂ-ਸਾਂ ਜਾਂ ਸੀਟੀ ਦੀ ਆਵਾਜ਼/ਵੀਜ਼ਿੰਗ ਕਿਹਾ ਜਾਂਦਾ ਹੈ) ਸ਼ਾਮਲ ਹੈ। ਸਾਹ ਦੀ ਬਿਮਾਰੀ ਵਾਲੇ ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਵਿੱਚ ਸਾਹ ਲੈਣ ਦੀ ਤਕਲੀਫ਼ ਦੌਰਾਨ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਹੋਰ ਅਸਾਧਾਰਨ ਆਵਾਜ਼ਾਂ ਵਿੱਚ ਸਾਹ ਅੰਦਰ ਖਿੱਚਣ ਵੇਲੇ ਆਵਾਜ਼ ਆਉਣਾ (ਸਟ੍ਰਾਈਡਰ) ਅਤੇ ਕਰਾਹੁਣ ਜਾਂ ਹੂੰਗਣ ਦੀ ਆਵਾਜ਼ (ਗ੍ਰੰਟਿੰਗ — ਸਾਹ ਬਾਹਰ ਕੱਢਣ ਵੇਲੇ) ਸ਼ਾਮਲ ਹਨ। ਜੇਕਰ ਆਡੀਓ ਫ਼ਾਈਲਾਂ ਉਪਲਬਧ ਹੋਣ ਤਾਂ ਵਰਤੋਂ ਕਰੋ। ਤਿੰਨ ਵੱਖ-ਵੱਖ ਕਿਸਮਾਂ ਦੇ ਸਾਹ ਦੀਆਂ ਆਵਾਜ਼ਾਂ ਕੱਢ ਕੇ ਦਿਖਾਓ ਅਤੇ ਪੁੱਛੋ ਕਿ ਕੀ ਉਹਨਾਂ ਨੂੰ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਵੀ ਸਮੱਸਿਆ ਸੀ। ਸੰਬੰਧਿਤ ਖ਼ਾਨਾ ਚੁਣੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">VA interviewers should have knowledge about these examples of difficulty in breathing in which unusual sounds are produced and should be able to demonstrate them by speaking/acting them out, and record the answer accordingly. This includes a whistling-like sound (commonly called a hissing or whistling sound in the breath/wheezing). Other unusual sounds produced during breathing difficulty in newborns with respiratory illness include a sound coming when drawing breath inward (stridor) and a groaning or grunting sound (grunting — when breathing out). Use audio files if available. Demonstrate the three different types of breathing sounds and ask whether they had any of these problems. Select the relevant box.</span>`
- **Clinical / Verbal Autopsy Rationale:** Uses `'ਘਰਘਰਾਹਟ/ਵ੍ਹੀਜ਼ਿੰਗ'` and unglossed `'ਸਟ੍ਰਾਈਡਰ'`/`'ਗ੍ਰੰਟਿੰਗ'`; align respiratory sound terms with `select_501` choices (`ਸਾਂ-ਸਾਂ ਜਾਂ ਸੀਟੀ ਦੀ ਆਵਾਜ਼`, `ਕਰਾਹੁਣ ਜਾਂ ਹੂੰਗਣ ਦੀ ਆਵਾਜ਼`). [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M283. `question / Id10174 / guidance_hint`
- **Item:** `question / Id10174 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Chest pain has many possible causes that fall into two major categories: cardiac and non-cardiac causes. This question aims to identify whether chest pain occurred during the illness preceding death, and to identify cardiac chest pain related to heart attack. Cardiac chest pain starts suddenly, is often very severe, lasts for about 30 minutes to an hour, and usually subsides only with medical attention. On the other hand, non-cardiac chest pain is less severe, is usually aggravated by breathing or coughing; and lasts several days. If necessary, clarify what is meant by chest pain according to the types above, and record the response accordingly. If "NO/DK/Ref", skip to Id10181.</span>`
- **Previous Text:** `<span style="color:blue">ਛਾਤੀ ਵਿੱਚ ਦਰਦ ਦੇ ਕਈ ਸੰਭਾਵੀ ਕਾਰਨ ਹੋ ਸਕਦੇ ਹਨ ਜੋ ਦੋ ਮੁੱਖ ਸ਼੍ਰੇਣੀਆਂ ਵਿੱਚ ਆਉਂਦੇ ਹਨ: ਦਿਲ ਨਾਲ ਸੰਬੰਧਿਤ ਅਤੇ ਬਿਨਾਂ ਦਿਲ ਵਾਲੇ ਕਾਰਨ। ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਇਹ ਪਤਾ ਲਗਾਉਣਾ ਹੈ ਕਿ ਕੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਵਾਲੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਛਾਤੀ ਵਿੱਚ ਦਰਦ ਹੋਇਆ ਸੀ, ਅਤੇ ਦਿਲ ਦੇ ਦੌਰੇ ਨਾਲ ਸੰਬੰਧਿਤ ਛਾਤੀ ਦੇ ਦਰਦ ਦੀ ਪਛਾਣ ਕਰਨਾ ਹੈ। ਦਿਲ ਨਾਲ ਸੰਬੰਧਿਤ ਛਾਤੀ ਦਾ ਦਰਦ ਅਚਾਨਕ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ, ਅਕਸਰ ਬਹੁਤ ਤੇਜ਼ ਹੁੰਦਾ ਹੈ, ਲਗਭਗ 30 ਮਿੰਟਾਂ ਤੋਂ ਇੱਕ ਘੰਟੇ ਤੱਕ ਰਹਿੰਦਾ ਹੈ, ਅਤੇ ਆਮ ਤੌਰ 'ਤੇ ਡਾਕਟਰੀ ਇਲਾਜ ਨਾਲ ਹੀ ਘੱਟ ਹੁੰਦਾ ਹੈ। ਦੂਜੇ ਪਾਸੇ, ਬਿਨਾਂ ਦਿਲ ਵਾਲਾ ਛਾਤੀ ਦਾ ਦਰਦ ਘੱਟ ਗੰਭੀਰ ਹੁੰਦਾ ਹੈ, ਆਮ ਤੌਰ 'ਤੇ ਸਾਹ ਲੈਣ ਜਾਂ ਖੰਘਣ ਨਾਲ ਵਧਦਾ ਹੈ; ਅਤੇ ਕਈ ਦਿਨਾਂ ਤੱਕ ਰਹਿੰਦਾ ਹੈ। ਜੇ ਲੋੜ ਹੋਵੇ, ਉਪਰੋਕਤ ਕਿਸਮਾਂ ਅਨੁਸਾਰ ਛਾਤੀ ਦੇ ਦਰਦ ਦਾ ਮਤਲਬ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੋਵੇ, ਤਾਂ Id10181 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">There can be many potential causes of chest pain falling into two main categories: cardiac-related and non-cardiac causes. The purpose of this question is to find out whether chest pain occurred during the illness prior to death, and to identify chest pain associated with a heart attack. Cardiac-related chest pain starts suddenly, is often very severe, lasts from about 30 minutes to an hour, and usually subsides only with medical treatment. On the other hand, non-cardiac chest pain is less severe, usually worsens on breathing or coughing; and lasts for several days. If needed, clarify the meaning of chest pain according to the types above, and record the answer accordingly. If "No/Don't know/Refused", go to Id10181.</span>`
- **Corrected Text:** `<span style="color:blue">ਛਾਤੀ ਵਿੱਚ ਦਰਦ ਦੇ ਕਈ ਸੰਭਾਵੀ ਕਾਰਨ ਹੋ ਸਕਦੇ ਹਨ ਜੋ ਦੋ ਮੁੱਖ ਸ਼੍ਰੇਣੀਆਂ ਵਿੱਚ ਆਉਂਦੇ ਹਨ: ਦਿਲ ਨਾਲ ਸੰਬੰਧਿਤ ਅਤੇ ਬਿਨਾਂ ਦਿਲ ਵਾਲੇ ਕਾਰਨ। ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਇਹ ਪਤਾ ਲਗਾਉਣਾ ਹੈ ਕਿ ਕੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਵਾਲੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਛਾਤੀ ਵਿੱਚ ਦਰਦ ਹੋਇਆ ਸੀ, ਅਤੇ ਦਿਲ ਦੇ ਦੌਰੇ ਨਾਲ ਸੰਬੰਧਿਤ ਛਾਤੀ ਦੇ ਦਰਦ ਦੀ ਪਛਾਣ ਕਰਨਾ ਹੈ। ਦਿਲ ਨਾਲ ਸੰਬੰਧਿਤ ਛਾਤੀ ਦਾ ਦਰਦ ਅਚਾਨਕ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ, ਅਕਸਰ ਬਹੁਤ ਤੇਜ਼ ਹੁੰਦਾ ਹੈ, ਲਗਭਗ 30 ਮਿੰਟਾਂ ਤੋਂ ਇੱਕ ਘੰਟੇ ਤੱਕ ਰਹਿੰਦਾ ਹੈ, ਅਤੇ ਆਮ ਤੌਰ 'ਤੇ ਡਾਕਟਰੀ ਇਲਾਜ ਨਾਲ ਹੀ ਘੱਟ ਹੁੰਦਾ ਹੈ। ਦੂਜੇ ਪਾਸੇ, ਬਿਨਾਂ ਦਿਲ ਵਾਲਾ ਛਾਤੀ ਦਾ ਦਰਦ ਘੱਟ ਗੰਭੀਰ ਹੁੰਦਾ ਹੈ, ਆਮ ਤੌਰ 'ਤੇ ਸਾਹ ਲੈਣ ਜਾਂ ਖੰਘਣ ਨਾਲ ਵਧਦਾ ਹੈ; ਅਤੇ ਕਈ ਦਿਨਾਂ ਤੱਕ ਰਹਿੰਦਾ ਹੈ। ਜੇ ਲੋੜ ਹੋਵੇ, ਉਪਰੋਕਤ ਕਿਸਮਾਂ ਅਨੁਸਾਰ ਛਾਤੀ ਦੇ ਦਰਦ ਦਾ ਮਤਲਬ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੋਵੇ, ਤਾਂ Id10181 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">There can be several possible causes of chest pain that fall into two main categories: heart-related and non-heart causes. The purpose of this question is to find out whether there was chest pain during the illness before death, and to identify chest pain associated with a heart attack. Heart-related chest pain starts suddenly, is often very severe/sharp, lasts from about 30 minutes to an hour, and usually subsides only with medical treatment. On the other hand, non-heart chest pain is less severe, usually increases with breathing or coughing; and lasts for several days. If needed, clarify the meaning of chest pain according to the above types, and record the answer accordingly. If "No/Don't know/Refused to answer", go to Id10181.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M284. `question / Id10176 / guidance_hint`
- **Item:** `question / Id10176 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:**
~~~text
<span style="color:blue">Chest pain associated with cardiac disease is usually of acute onset and short duration. It often occurs within 24 hours before death. However, there may have been previous episodes of acute sudden chest pain, or chronic chest pain under medication, which may appear on exercise. If there were multiple episodes, record the duration since the last severe chest pain episode before death. On the other hand, however pain associated with chest disease such as pneumonia could have been present for several days, and is associated with breathing, and is not very severe. Record the response in number of days; if less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. If the respondent can’t recall exactly the duration of the chest pain, prompt and record according to what is medically relevant to capture. If the chest pain lasted: </span>
<span style="color:blue">● less than 3 days before death - interviewer to enter 2 days; </span>
<span style="color:blue">● at least more than 3 days before death – interviewer to enter 4 days. </span>
<span style="color:blue">For don't know, enter "99". For refused, enter "88". A valid response is between 0 and 99. If the answer happens to be 88 days, enter instead “87” so that the response is not automatically coded as refused to answer.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਦਿਲ ਦੀ ਬਿਮਾਰੀ ਨਾਲ ਸੰਬੰਧਿਤ ਛਾਤੀ ਦਾ ਦਰਦ ਆਮ ਤੌਰ 'ਤੇ ਅਚਾਨਕ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ ਅਤੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਰਹਿੰਦਾ ਹੈ। ਇਹ ਅਕਸਰ ਮੌਤ ਤੋਂ 24 ਘੰਟੇ ਪਹਿਲਾਂ ਹੁੰਦਾ ਹੈ। ਹਾਲਾਂਕਿ, ਪਹਿਲਾਂ ਵੀ ਅਚਾਨਕ ਤੇਜ਼ ਛਾਤੀ ਵਿੱਚ ਦਰਦ ਦੇ ਦੌਰੇ ਪਏ ਹੋ ਸਕਦੇ ਹਨ, ਜਾਂ ਦਵਾਈਆਂ ਵਾਲਾ ਪੁਰਾਣਾ ਛਾਤੀ ਦਾ ਦਰਦ ਹੋ ਸਕਦਾ ਹੈ, ਜੋ ਕਸਰਤ ਕਰਨ 'ਤੇ ਉੱਭਰ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕਈ ਵਾਰ ਦਰਦ ਹੋਇਆ ਸੀ, ਤਾਂ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਛਾਤੀ ਦੇ ਆਖਰੀ ਗੰਭੀਰ ਦਰਦ ਦੀ ਮਿਆਦ ਦਰਜ ਕਰੋ। ਦੂਜੇ ਪਾਸੇ, ਛਾਤੀ ਦੀ ਬਿਮਾਰੀ ਜਿਵੇਂ ਕਿ ਨਿਮੋਨੀਆ ਨਾਲ ਜੁੜਿਆ ਦਰਦ ਕਈ ਦਿਨਾਂ ਤੱਕ ਰਹਿ ਸਕਦਾ ਹੈ, ਇਹ ਸਾਹ ਲੈਣ ਨਾਲ ਸੰਬੰਧਿਤ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਬਹੁਤ ਜ਼ਿਆਦਾ ਗੰਭੀਰ ਨਹੀਂ ਹੁੰਦਾ। ਜਵਾਬ ਨੂੰ ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਵਿੱਚ ਦਰਜ ਕਰੋ; ਜੇਕਰ 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੋਵੇ, ਤਾਂ 0 ਦਿਨ ਦਰਜ ਕਰੋ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਤੈਅ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਛਾਤੀ ਦੇ ਦਰਦ ਦਾ ਸਹੀ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਸੰਕੇਤ ਦੇ ਕੇ ਪੁੱਛੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਢੁਕਵੀਂ ਜਾਣਕਾਰੀ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਛਾਤੀ ਦਾ ਦਰਦ ਰਿਹਾ ਸੀ: </span>
<span style="color:blue">● ਮੌਤ ਤੋਂ 3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਸਮਾਂ ਪਹਿਲਾਂ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ; </span>
<span style="color:blue">● ਮੌਤ ਤੋਂ ਘੱਟੋ-ਘੱਟ 3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮਾਂ ਪਹਿਲਾਂ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ। </span>
<span style="color:blue">ਪਤਾ ਨਹੀਂ ਲਈ "99" ਦਰਜ ਕਰੋ। ਇਨਕਾਰ ਲਈ "88" ਦਰਜ ਕਰੋ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0 ਅਤੇ 99 ਦੇ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ 88 ਦਿਨ ਨਿਕਲਦਾ ਹੈ, ਤਾਂ ਇਸਦੀ ਬਜਾਏ “87” ਦਰਜ ਕਰੋ ਤਾਂ ਜੋ ਜਵਾਬ ਸਵੈਚਲਿਤ ਤੌਰ 'ਤੇ ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਵਜੋਂ ਕੋਡ ਨਾ ਹੋਵੇ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Chest pain associated with heart disease usually begins suddenly and lasts for a short time. It often occurs within 24 hours before death. However, sudden episodes of severe chest pain might have occurred earlier too, or there may be chronic chest pain on medication, which may flare up on exertion. If pain occurred several times, record the duration of the final severe chest pain prior to death. On the other hand, pain associated with a chest disease such as pneumonia may last for several days, is linked to breathing, and is not very severe. Record the answer in number of days; if less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. If the respondent cannot recall the exact timing of chest pain, prompt and record according to medically appropriate information. If chest pain was present: </span>
<span style="color:blue">● Less than 3 days before death - interviewer should enter 2 days; </span>
<span style="color:blue">● More than at least 3 days before death – interviewer should enter 4 days. </span>
<span style="color:blue">For don't know enter "99". For refused enter "88". A valid answer is between 0 and 99. If the answer turns out to be 88 days, enter “87” instead so that the answer is not automatically coded as refused to answer.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਦਿਲ ਦੀ ਬਿਮਾਰੀ ਨਾਲ ਸੰਬੰਧਿਤ ਛਾਤੀ ਦਾ ਦਰਦ ਆਮ ਤੌਰ 'ਤੇ ਅਚਾਨਕ ਸ਼ੁਰੂ ਹੁੰਦਾ ਹੈ ਅਤੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਰਹਿੰਦਾ ਹੈ। ਇਹ ਅਕਸਰ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ 24 ਘੰਟਿਆਂ ਦੇ ਅੰਦਰ ਹੁੰਦਾ ਹੈ। ਹਾਲਾਂਕਿ, ਪਹਿਲਾਂ ਵੀ ਅਚਾਨਕ ਤੇਜ਼ ਛਾਤੀ ਵਿੱਚ ਦਰਦ ਦੇ ਦੌਰੇ ਪਏ ਹੋ ਸਕਦੇ ਹਨ, ਜਾਂ ਦਵਾਈਆਂ ਵਾਲਾ ਪੁਰਾਣਾ ਛਾਤੀ ਦਾ ਦਰਦ ਹੋ ਸਕਦਾ ਹੈ, ਜੋ ਕਸਰਤ ਕਰਨ 'ਤੇ ਉੱਭਰ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਕਈ ਵਾਰ ਦਰਦ ਹੋਇਆ ਸੀ, ਤਾਂ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਛਾਤੀ ਦੇ ਆਖਰੀ ਗੰਭੀਰ ਦਰਦ ਦੀ ਮਿਆਦ ਦਰਜ ਕਰੋ। ਦੂਜੇ ਪਾਸੇ, ਛਾਤੀ ਦੀ ਬਿਮਾਰੀ ਜਿਵੇਂ ਕਿ ਨਿਮੋਨੀਆ ਨਾਲ ਜੁੜਿਆ ਦਰਦ ਕਈ ਦਿਨਾਂ ਤੱਕ ਰਹਿ ਸਕਦਾ ਹੈ, ਇਹ ਸਾਹ ਲੈਣ ਨਾਲ ਸੰਬੰਧਿਤ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਬਹੁਤ ਜ਼ਿਆਦਾ ਗੰਭੀਰ ਨਹੀਂ ਹੁੰਦਾ। ਜਵਾਬ ਨੂੰ ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਵਿੱਚ ਦਰਜ ਕਰੋ; ਜੇਕਰ 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੋਵੇ, ਤਾਂ 0 ਦਿਨ ਦਰਜ ਕਰੋ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਤੈਅ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਛਾਤੀ ਦੇ ਦਰਦ ਦਾ ਸਹੀ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਸੰਕੇਤ ਦੇ ਕੇ ਪੁੱਛੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਢੁਕਵੀਂ ਜਾਣਕਾਰੀ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਛਾਤੀ ਦਾ ਦਰਦ ਰਿਹਾ ਸੀ: </span>
<span style="color:blue">● ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ 3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ; </span>
<span style="color:blue">● ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ। </span>
<span style="color:blue">"ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0 ਅਤੇ 99 ਦੇ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ 88 ਦਿਨ ਨਿਕਲਦਾ ਹੈ, ਤਾਂ ਇਸਦੀ ਬਜਾਏ “87” ਦਰਜ ਕਰੋ ਤਾਂ ਜੋ ਜਵਾਬ ਸਵੈਚਲਿਤ ਤੌਰ 'ਤੇ "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਵਜੋਂ ਕੋਡ ਨਾ ਹੋਵੇ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Chest pain related to heart disease usually starts suddenly and lasts for a short time. It often occurs within 24 hours before death. However, there may also have been attacks/episodes of sudden sharp/severe chest pain earlier, or there may be chronic/old chest pain with medications, which can flare up on exercising. If pain occurred multiple times, record the duration of the last severe chest pain before death. On the other hand, pain associated with chest illness such as pneumonia can last for several days, it is related to breathing, and is not very severe. Record the answer in number of days; if less than 1 day or 24 hours, record 0 days. Use 1 week = 7 days to determine the number of days. If the respondent cannot recall the exact duration/time of chest pain, ask by giving cues/prompts and record according to medically relevant/appropriate information. If chest pain lasted: </span>
<span style="color:blue">● for less than 3 days before death - interviewer should record 2 days; </span>
<span style="color:blue">● at least 3 days before death – interviewer should record 4 days. </span>
<span style="color:blue">Enter "99" for "Do not know". Enter "88" for "Refused to answer". A valid answer is between 0 and 99. If the answer turns out to be 88 days, enter “87” instead so that the answer is not automatically coded as "Refused to answer".</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Conflated comparator `'ਘੱਟੋ-ਘੱਟ 3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ'` ('at least more than 3 days') leaving exact 3 days ambiguous/excluded; use `'ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ ਪਹਿਲਾਂ'` (>=3 days).; Round 2: fix 'within 24 hours before death', '< 3 days before death' duration branch, and quotes on 'ਪਤਾ ਨਹੀਂ'. (BT note: Note 'ਘੱਟੋ-ਘੱਟ 3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ' mixes 'at least 3 days' and 'more than 3 days'.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M285. `question / Id10181 / guidance_hint`
- **Item:** `question / Id10181 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask the respondent about her/his understanding of what is diarrhoea (having more frequent loose or liquid stools than usual); if unclear or wrong, explain to the respondent that diarrhoea is the frequent passage of loose or watery stools, with or without blood. There may be local terms to describe it, if so include them in the local translated version of the questionnaire. If "NO/DK/Ref", skip to Id10186.</span>`
- **Previous Text:** `<span style="color:blue">ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਤੋਂ ਪੁੱਛੋ ਕਿ ਉਸਦੀ ਸਮਝ ਅਨੁਸਾਰ ਦਸਤ ਕੀ ਹੁੰਦੇ ਹਨ (ਆਮ ਨਾਲੋਂ ਜ਼ਿਆਦਾ ਵਾਰ ਪਤਲੇ ਜਾਂ ਪਾਣੀ ਵਰਗੇ ਦਸਤ ਆਉਣਾ); ਜੇਕਰ ਸਮਝ ਸਪੱਸ਼ਟ ਜਾਂ ਸਹੀ ਨਾ ਹੋਵੇ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਝਾਓ ਕਿ ਦਸਤ ਦਾ ਮਤਲਬ ਖ਼ੂਨ ਦੇ ਨਾਲ ਜਾਂ ਬਿਨਾਂ ਖ਼ੂਨ ਦੇ, ਵਾਰ-ਵਾਰ ਪਤਲੇ ਜਾਂ ਪਾਣੀ ਵਰਗੇ ਦਸਤ ਆਉਣਾ ਹੈ। ਇਸ ਨੂੰ ਬਿਆਨ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦੇ ਹਨ, ਜੇਕਰ ਅਜਿਹਾ ਹੈ ਤਾਂ ਉਹਨਾਂ ਨੂੰ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਸਥਾਨਕ ਅਨੁਵਾਦ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੋਵੇ, ਤਾਂ Id10186 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask the respondent what diarrhoea means according to their understanding (passing loose or watery stools more frequently than usual); if their understanding is unclear or incorrect, explain to the respondent that diarrhoea means repeatedly passing loose or watery stools, with or without blood. There may be local terms to describe this; if so, include them in the local translation of the questionnaire. If "No/Don't know/Refused", go to Id10186.</span>`
- **Corrected Text:** `<span style="color:blue">ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਤੋਂ ਪੁੱਛੋ ਕਿ ਉਸਦੀ ਸਮਝ ਅਨੁਸਾਰ ਦਸਤ ਕੀ ਹੁੰਦੇ ਹਨ (ਆਮ ਨਾਲੋਂ ਜ਼ਿਆਦਾ ਵਾਰ ਪਤਲੇ ਜਾਂ ਪਾਣੀ ਵਰਗੇ ਦਸਤ ਆਉਣਾ); ਜੇਕਰ ਸਮਝ ਸਪੱਸ਼ਟ ਜਾਂ ਸਹੀ ਨਾ ਹੋਵੇ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਝਾਓ ਕਿ ਦਸਤ ਦਾ ਮਤਲਬ ਖ਼ੂਨ ਦੇ ਨਾਲ ਜਾਂ ਬਿਨਾਂ ਖ਼ੂਨ ਦੇ, ਵਾਰ-ਵਾਰ ਪਤਲੇ ਜਾਂ ਪਾਣੀ ਵਰਗੇ ਦਸਤ ਆਉਣਾ ਹੈ। ਇਸ ਨੂੰ ਬਿਆਨ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦੇ ਹਨ, ਜੇਕਰ ਅਜਿਹਾ ਹੈ ਤਾਂ ਉਹਨਾਂ ਨੂੰ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਸਥਾਨਕ ਅਨੁਵਾਦ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੋਵੇ, ਤਾਂ Id10186 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask the respondent what diarrhea is according to their understanding (passing loose or watery stools/diarrhea more frequently than normal); if the understanding is not clear or correct, explain to the respondent that diarrhea means passing frequent loose or watery stools/diarrhea, with or without blood. There may be local terms to describe this; if so, include them in the local translation of the questionnaire. If "No/Don't know/Refused to answer", go to Id10186.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M286. `question / Id10182_units / guidance_hint`
- **Item:** `question / Id10182_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question is asked if the deceased reported having diarrhoea. This could occur over  varying periods of time; e.g. in conditions such as HIV/AIDS, chronic malnutrition; or coeliac disease, the affected individual could have diarrhoea over prolonged periods extending over weeks or months. On the other hand, it may be an episode of diarrhoea immediately preceding death. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 60 months. If the response given was greater than 60 months, confirm the response, and enter “60”. If the respondent can’t recall exactly the duration of the diarrhoea, prompt and record according to what is medically relevant to capture. If the diarrhoea lasted: </span>
<span style="color:blue">● less than 2 weeks - interviewer to enter 13 days;</span>
<span style="color:blue">● 2 to 4 weeks – interviewer to enter 15 days;</span>
<span style="color:blue">● more than 4 weeks – interviewer to enter 29 days. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਇਹ ਸਵਾਲ ਉਦੋਂ ਪੁੱਛਿਆ ਜਾਂਦਾ ਹੈ ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਦਸਤ ਹੋਣ ਦੀ ਜਾਣਕਾਰੀ ਮਿਲੀ ਹੋਵੇ। ਇਹ ਵੱਖ-ਵੱਖ ਸਮੇਂ ਲਈ ਹੋ ਸਕਦਾ ਹੈ; ਜਿਵੇਂ ਕਿ ਐਚਆਈਵੀ/ਏਡਜ਼ (HIV/AIDS), ਪੁਰਾਣਾ ਕੁਪੋਸ਼ਣ ਜਾਂ ਸੀਲੀਏਕ ਬਿਮਾਰੀ (coeliac disease) ਵਰਗੀਆਂ ਹਾਲਤਾਂ ਵਿੱਚ, ਪ੍ਰਭਾਵਿਤ ਵਿਅਕਤੀ ਨੂੰ ਹਫ਼ਤਿਆਂ ਜਾਂ ਮਹੀਨਿਆਂ ਤੱਕ ਲੰਬੇ ਸਮੇਂ ਲਈ ਦਸਤ ਰਹਿ ਸਕਦੇ ਹਨ। ਦੂਜੇ ਪਾਸੇ, ਇਹ ਮੌਤ ਤੋਂ ਠੀਕ ਪਹਿਲਾਂ ਦਸਤ ਦਾ ਦੌਰ ਵੀ ਹੋ ਸਕਦਾ ਹੈ। ਜਵਾਬ ਦੇ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਇਕਾਈ ਚੁਣੋ – ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0–30 ਦਿਨ ਜਾਂ 1–60 ਮਹੀਨਿਆਂ ਦੇ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ “60” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦਸਤ ਦੀ ਸਹੀ ਮਿਆਦ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾ ਰਿਹਾ ਹੈ, ਤਾਂ ਸੰਕੇਤ ਦਿਓ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਮਹੱਤਵਪੂਰਨ ਜਾਣਕਾਰੀ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਦਸਤ: </span>
<span style="color:blue">● 2 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਰਹੇ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 13 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● 2 ਤੋਂ 4 ਹਫ਼ਤਿਆਂ ਲਈ ਰਹੇ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 15 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● 4 ਹਫ਼ਤਿਆਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ ਰਹੇ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 29 ਦਿਨ ਦਰਜ ਕਰੇ। </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This question is asked if the deceased person was reported to have diarrhoea. This may be for varying durations; for instance in conditions like HIV/AIDS (HIV/AIDS), chronic malnutrition, or coeliac disease (coeliac disease), the affected person may have diarrhoea for a prolonged period over weeks or months. On the other hand, it may also be an episode of diarrhoea immediately prior to death. Select the most appropriate unit according to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A plausible answer is less than 60 months. If the given answer was more than 60 months, confirm the answer, and enter “60”. If the respondent cannot recall the exact duration of diarrhoea, prompt and record according to medically important information. If diarrhoea: </span>
<span style="color:blue">● Lasted less than 2 weeks - interviewer should enter 13 days;</span>
<span style="color:blue">● Lasted 2 to 4 weeks – interviewer should enter 15 days;</span>
<span style="color:blue">● Lasted more than 4 weeks – interviewer should enter 29 days. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਇਹ ਸਵਾਲ ਉਦੋਂ ਪੁੱਛਿਆ ਜਾਂਦਾ ਹੈ ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਦਸਤ ਹੋਣ ਦੀ ਜਾਣਕਾਰੀ ਮਿਲੀ ਹੋਵੇ। ਇਹ ਵੱਖ-ਵੱਖ ਸਮੇਂ ਲਈ ਹੋ ਸਕਦਾ ਹੈ; ਜਿਵੇਂ ਕਿ ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼, ਪੁਰਾਣਾ ਕੁਪੋਸ਼ਣ ਜਾਂ ਸੀਲੀਏਕ ਬਿਮਾਰੀ (ਅੰਤੜੀਆਂ ਦੀ ਬਿਮਾਰੀ) ਵਰਗੀਆਂ ਹਾਲਤਾਂ ਵਿੱਚ, ਪ੍ਰਭਾਵਿਤ ਵਿਅਕਤੀ ਨੂੰ ਹਫ਼ਤਿਆਂ ਜਾਂ ਮਹੀਨਿਆਂ ਤੱਕ ਲੰਬੇ ਸਮੇਂ ਲਈ ਦਸਤ ਰਹਿ ਸਕਦੇ ਹਨ। ਦੂਜੇ ਪਾਸੇ, ਇਹ ਮੌਤ ਤੋਂ ਠੀਕ ਪਹਿਲਾਂ ਦਸਤ ਦਾ ਦੌਰ ਵੀ ਹੋ ਸਕਦਾ ਹੈ। ਜਵਾਬ ਦੇ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਇਕਾਈ ਚੁਣੋ – ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0–30 ਦਿਨ ਜਾਂ 1–60 ਮਹੀਨਿਆਂ ਦੇ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ “60” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦਸਤ ਦੀ ਸਹੀ ਮਿਆਦ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾ ਰਿਹਾ ਹੈ, ਤਾਂ ਸੰਕੇਤ ਦਿਓ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਮਹੱਤਵਪੂਰਨ ਜਾਣਕਾਰੀ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਦਸਤ: </span>
<span style="color:blue">● 2 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਰਹੇ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 13 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● 2 ਤੋਂ 4 ਹਫ਼ਤਿਆਂ ਲਈ ਰਹੇ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 15 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● 4 ਹਫ਼ਤਿਆਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ ਰਹੇ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 29 ਦਿਨ ਦਰਜ ਕਰੇ। </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question is asked if the deceased person was reported to have had diarrhea. It can be for varying durations; in conditions such as HIV/AIDS, chronic malnutrition or celiac disease (an intestinal disease), the affected person may have prolonged diarrhea for weeks or months. On the other hand, it could also be an episode of diarrhea right before death. Choose the most appropriate unit according to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For a duration of less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. The expected/plausible answer is less than 60 months. If the given answer was more than 60 months, confirm the answer, and enter “60”. If the respondent is unable to remember the exact duration of diarrhea, prompt/give cues and record according to medically significant information. If diarrhea: </span>
<span style="color:blue">● lasted for less than 2 weeks - interviewer enter 13 days;</span>
<span style="color:blue">● lasted for 2 to 4 weeks – interviewer enter 15 days;</span>
<span style="color:blue">● lasted for more than 4 weeks – interviewer enter 29 days. </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIV/AIDS, coeliac, disease` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Parenthetical '(HIV/AIDS)' and '(coeliac disease)' retained.)

### M287. `question / Id10184_a / guidance_hint`
- **Item:** `question / Id10184_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question is asked to specifically relate the episode of diarrhoea to the death. If acute diarrhoea, record the number of days from onset to death. If chronic diarrhoea, record the duration of the final episode. If less than 1 day or 24 hours, enter “0” days. A valid duration cannot be longer than the age in days of the deceased. Use 1 week = 7 days to determine the number of days. For don’t know, enter “99”. For refused, enter “88”. If the respondent can’t recall exactly the number of days, prompt and record according to what is medically relevant to capture. If the diarrhoea:</span>
<span style="color:blue">● started less than 3 days before death - interviewer to enter 2 days; </span>
<span style="color:blue">● started at least 3 days before death – interviewer to enter 4 days.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਇਹ ਸਵਾਲ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਦਸਤ ਨੂੰ ਮੌਤ ਨਾਲ ਜੋੜਨ ਲਈ ਪੁੱਛਿਆ ਜਾਂਦਾ ਹੈ। ਜੇਕਰ ਅਚਾਨਕ ਹੋਏ ਤੇਜ਼ ਦਸਤ (acute diarrhoea) ਸਨ, ਤਾਂ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਲੈ ਕੇ ਮੌਤ ਤੱਕ ਦੇ ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਲੰਬੇ ਸਮੇਂ ਤੋਂ ਚੱਲ ਰਹੇ ਦਸਤ (chronic diarrhoea) ਸਨ, ਤਾਂ ਆਖ਼ਰੀ ਵਾਰ ਹੋਏ ਦਸਤਾਂ ਦਾ ਸਮਾਂ ਦਰਜ ਕਰੋ। ਜੇਕਰ 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੋਵੇ, ਤਾਂ “0” ਦਿਨ ਦਰਜ ਕਰੋ। ਕੋਈ ਵੀ ਵੈਧ ਸਮਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਦਿਨਾਂ ਵਿੱਚ ਉਮਰ ਤੋਂ ਵੱਧ ਨਹੀਂ ਹੋ ਸਕਦਾ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਨਿਰਧਾਰਤ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਜੇ ਪਤਾ ਨਹੀਂ ਹੈ, ਤਾਂ “99” ਦਰਜ ਕਰੋ। ਜੇ ਇਨਕਾਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਤਾਂ “88” ਦਰਜ ਕਰੋ। ਜੇ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦਿਨਾਂ ਦੀ ਸਹੀ ਗਿਣਤੀ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾ ਰਿਹਾ, ਤਾਂ ਪੁੱਛ-ਗਿੱਛ ਕਰ ਕੇ ਉਸ ਹਿਸਾਬ ਨਾਲ ਦਰਜ ਕਰੋ ਜੋ ਡਾਕਟਰੀ ਪੱਖੋਂ ਢੁਕਵਾਂ ਹੈ। ਜੇਕਰ ਦਸਤ:</span>
<span style="color:blue">● ਮੌਤ ਤੋਂ 3 ਦਿਨ ਤੋਂ ਘੱਟ ਸਮਾਂ ਪਹਿਲਾਂ ਸ਼ੁਰੂ ਹੋਏ ਸਨ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ; </span>
<span style="color:blue">● ਮੌਤ ਤੋਂ ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ ਪਹਿਲਾਂ ਸ਼ੁਰੂ ਹੋਏ ਸਨ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This question is asked specifically to link diarrhoea with death. If it was sudden severe diarrhoea (acute diarrhoea), enter the number of days from onset until death. If it was long-standing diarrhoea (chronic diarrhoea), enter the duration of the final episode of diarrhoea. If less than 1 day or 24 hours, enter “0” days. Any valid duration cannot exceed the deceased person's age in days. Use 1 week = 7 days to determine the number of days. If unknown, enter “99”. If refused, enter “88”. If the respondent cannot recall the exact number of days, probe and record according to what is medically appropriate. If diarrhoea:</span>
<span style="color:blue">● Started less than 3 days before death - interviewer should enter 2 days; </span>
<span style="color:blue">● Started at least 3 days before death – interviewer should enter 4 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਇਹ ਸਵਾਲ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਦਸਤ ਨੂੰ ਮੌਤ ਨਾਲ ਜੋੜਨ ਲਈ ਪੁੱਛਿਆ ਜਾਂਦਾ ਹੈ। ਜੇਕਰ ਅਚਾਨਕ ਹੋਏ ਤੇਜ਼ ਦਸਤ ਸਨ, ਤਾਂ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਲੈ ਕੇ ਮੌਤ ਤੱਕ ਦੇ ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਲੰਬੇ ਸਮੇਂ ਤੋਂ ਚੱਲ ਰਹੇ ਦਸਤ ਸਨ, ਤਾਂ ਆਖ਼ਰੀ ਵਾਰ ਹੋਏ ਦਸਤਾਂ ਦਾ ਸਮਾਂ ਦਰਜ ਕਰੋ। ਜੇਕਰ 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੋਵੇ, ਤਾਂ “0” ਦਿਨ ਦਰਜ ਕਰੋ। ਕੋਈ ਵੀ ਵੈਧ ਸਮਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਦਿਨਾਂ ਵਿੱਚ ਉਮਰ ਤੋਂ ਵੱਧ ਨਹੀਂ ਹੋ ਸਕਦਾ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਨਿਰਧਾਰਤ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਜੇ ਪਤਾ ਨਹੀਂ ਹੈ, ਤਾਂ “99” ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ “88” ਦਰਜ ਕਰੋ। ਜੇ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦਿਨਾਂ ਦੀ ਸਹੀ ਗਿਣਤੀ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾ ਰਿਹਾ, ਤਾਂ ਪੁੱਛ-ਗਿੱਛ ਕਰ ਕੇ ਉਸ ਹਿਸਾਬ ਨਾਲ ਦਰਜ ਕਰੋ ਜੋ ਡਾਕਟਰੀ ਪੱਖੋਂ ਢੁਕਵਾਂ ਹੈ। ਜੇਕਰ ਦਸਤ:</span>
<span style="color:blue">● ਮੌਤ ਤੋਂ 3 ਦਿਨ ਤੋਂ ਘੱਟ ਸਮਾਂ ਪਹਿਲਾਂ ਸ਼ੁਰੂ ਹੋਏ ਸਨ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ; </span>
<span style="color:blue">● ਮੌਤ ਤੋਂ ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ ਪਹਿਲਾਂ ਸ਼ੁਰੂ ਹੋਏ ਸਨ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question is asked specifically to link diarrhea with death. If it was sudden acute/severe diarrhea, enter the number of days from onset until death. If it was long-standing (chronic) diarrhea, enter the duration of the last episode of diarrhea. If less than 1 day or 24 hours, enter “0” days. Any valid duration cannot exceed the deceased person's age in days. Use 1 week = 7 days to determine the number of days. If don't know, enter “99”. For "Refused to answer", enter “88”. If the respondent is unable to remember the exact number of days, probe and record accordingly as is medically appropriate. If diarrhea:</span>
<span style="color:blue">● started less than 3 days before death - interviewer enter 2 days; </span>
<span style="color:blue">● started at least 3 days before death – interviewer enter 4 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `acute, diarrhoea, chronic` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Parenthetical English '(acute diarrhoea)' and '(chronic diarrhoea)' retained.)

### M288. `question / Id10188 / guidance_hint`
- **Item:** `question / Id10188 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Vomiting is a well-recognised symptom common to abdominal disease, but can occur in other conditions such as meningitis, urinary tract infection or other systemic infections. Its association with other symptoms can assist with identification of the cause of death. Neonates: if "NO/DK/Ref", skip to Id10275. For ADULTS and CHILDREN ONLY - if "NO/DK/Ref", skip to Id10194 </span>`
- **Previous Text:** `<span style="color:blue">ਉਲਟੀ ਪੇਟ ਦੀ ਬਿਮਾਰੀ ਦਾ ਇੱਕ ਜਾਣਿਆ-ਪਛਾਣਿਆ ਲੱਛਣ ਹੈ, ਪਰ ਇਹ ਮੈਨਿਨਜਾਈਟਿਸ (ਦਿਮਾਗੀ ਬੁਖ਼ਾਰ), ਪਿਸ਼ਾਬ ਦੀ ਨਾਲੀ ਦੀ ਇਨਫੈਕਸ਼ਨ ਜਾਂ ਸਰੀਰ ਦੀਆਂ ਹੋਰ ਇਨਫੈਕਸ਼ਨਾਂ ਵਰਗੀਆਂ ਹੋਰ ਹਾਲਤਾਂ ਵਿੱਚ ਵੀ ਹੋ ਸਕਦੀ ਹੈ। ਹੋਰ ਲੱਛਣਾਂ ਨਾਲ ਇਸਦਾ ਸੰਬੰਧ ਮੌਤ ਦਾ ਕਾਰਨ ਪਤਾ ਲਗਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦਾ ਹੈ। ਨਵਜੰਮੇ ਬੱਚੇ: ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ", ਤਾਂ Id10275 'ਤੇ ਜਾਓ। ਸਿਰਫ਼ ਬਾਲਗਾਂ ਅਤੇ ਬੱਚਿਆਂ ਲਈ - ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ", ਤਾਂ Id10194 'ਤੇ ਜਾਓ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Vomiting is a well-known symptom of stomach illness, however it can also occur in other conditions such as meningitis (brain fever), urinary tract infection, or other infections of the body. Its association with other symptoms can help ascertain the cause of death. Neonates: If "No/Don't know/Refused to answer", go to Id10275. For adults and children only - if "No/Don't know/Refused to answer", go to Id10194</span>`
- **Corrected Text:** `<span style="color:blue">ਉਲਟੀ ਪੇਟ ਦੀ ਬਿਮਾਰੀ ਦਾ ਇੱਕ ਜਾਣਿਆ-ਪਛਾਣਿਆ ਲੱਛਣ ਹੈ, ਪਰ ਇਹ ਮੈਨਿਨਜਾਈਟਿਸ (ਦਿਮਾਗੀ ਬੁਖ਼ਾਰ), ਪਿਸ਼ਾਬ ਦੀ ਨਾਲੀ ਦੀ ਇਨਫੈਕਸ਼ਨ ਜਾਂ ਸਰੀਰ ਦੀਆਂ ਹੋਰ ਇਨਫੈਕਸ਼ਨਾਂ ਵਰਗੀਆਂ ਹੋਰ ਹਾਲਤਾਂ ਵਿੱਚ ਵੀ ਹੋ ਸਕਦੀ ਹੈ। ਹੋਰ ਲੱਛਣਾਂ ਨਾਲ ਇਸਦਾ ਸੰਬੰਧ ਮੌਤ ਦਾ ਕਾਰਨ ਪਤਾ ਲਗਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦਾ ਹੈ। ਨਵਜੰਮੇ ਬੱਚੇ: ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ", ਤਾਂ Id10275 'ਤੇ ਜਾਓ। ਸਿਰਫ਼ ਬਾਲਗਾਂ ਅਤੇ ਬੱਚਿਆਂ ਲਈ - ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ", ਤਾਂ Id10194 'ਤੇ ਜਾਓ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Vomiting is a well-known symptom of abdominal/stomach disease, but it can also occur in other conditions such as meningitis (brain fever), urinary tract infection or other infections of the body. Its association with other symptoms can help identify the cause of death. Newborns: if "No/Don't know/Refused to answer", go to Id10275. For adults and children only - if "No/Don't know/Refused to answer", go to Id10194</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M289. `question / Id10190_units / guidance_hint`
- **Item:** `question / Id10190_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">It is helpful to know the period of time over which the episodes of vomiting were present, in order to understand the relationship of this symptom to a potential cause. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 60 months. If the response given was greater than 60 months, confirm the response, and enter “60”. If the respondent can’t recall exactly the number of days, prompt and record according to what is medically relevant to capture. If the vomiting lasted:</span>
<span style="color:blue">● for less than 3 days - interviewer to enter 2 days;</span>
<span style="color:blue">● for more than 3 days – interviewer to enter 4 days.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਕਿਸੇ ਸੰਭਾਵੀ ਕਾਰਨ ਨਾਲ ਇਸ ਲੱਛਣ ਦੇ ਸੰਬੰਧ ਨੂੰ ਸਮਝਣ ਲਈ ਇਹ ਜਾਣਨਾ ਮਦਦਗਾਰ ਹੁੰਦਾ ਹੈ ਕਿ ਉਲਟੀ ਕਿੰਨੇ ਸਮੇਂ ਤੱਕ ਆਉਂਦੀ ਰਹੀ। ਜਵਾਬ ਦੇ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਇਕਾਈ ਚੁਣੋ – ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0–30 ਦਿਨ ਜਾਂ 1–60 ਮਹੀਨਿਆਂ ਦੇ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਇੱਕ ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ “60” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦਿਨਾਂ ਦੀ ਸਹੀ ਗਿਣਤੀ ਯਾਦ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਸੰਕੇਤ ਦਿਓ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਮਹੱਤਵਪੂਰਨ ਜਾਣਕਾਰੀ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਉਲਟੀ ਆਉਂਦੀ ਰਹੀ:</span>
<span style="color:blue">● 3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● 3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">To understand the association of this symptom with a probable cause, it is helpful to know how long vomiting continued. Select the most appropriate unit according to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A plausible answer is less than 60 months. If the given answer was more than 60 months, confirm the answer, and enter “60”. If the respondent cannot recall the exact number of days, prompt and record according to medically important information. If vomiting continued:</span>
<span style="color:blue">● For less than 3 days - interviewer should enter 2 days;</span>
<span style="color:blue">● For more than 3 days – interviewer should enter 4 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਕਿਸੇ ਸੰਭਾਵੀ ਕਾਰਨ ਨਾਲ ਇਸ ਲੱਛਣ ਦੇ ਸੰਬੰਧ ਨੂੰ ਸਮਝਣ ਲਈ ਇਹ ਜਾਣਨਾ ਮਦਦਗਾਰ ਹੁੰਦਾ ਹੈ ਕਿ ਉਲਟੀ ਕਿੰਨੇ ਸਮੇਂ ਤੱਕ ਆਉਂਦੀ ਰਹੀ। ਜਵਾਬ ਦੇ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਇਕਾਈ ਚੁਣੋ – ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0–30 ਦਿਨ ਜਾਂ 1–60 ਮਹੀਨਿਆਂ ਦੇ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਇੱਕ ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ “60” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦਿਨਾਂ ਦੀ ਸਹੀ ਗਿਣਤੀ ਯਾਦ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਸੰਕੇਤ ਦਿਓ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਮਹੱਤਵਪੂਰਨ ਜਾਣਕਾਰੀ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਉਲਟੀ ਆਉਂਦੀ ਰਹੀ:</span>
<span style="color:blue">● 3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ ਦੇ ਸਮੇਂ ਲਈ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">To understand the relationship of this symptom with a possible cause, it is helpful to know for how long the vomiting continued. Choose the most appropriate unit according to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A plausible/expected answer is less than 60 months. If the given answer was more than 60 months, confirm the answer, and enter “60”. If the respondent cannot remember the exact number of days, give cues/prompt and record according to medically significant information. If vomiting continued:</span>
<span style="color:blue">● for less than 3 days - interviewer enter 2 days;</span>
<span style="color:blue">● for a period of at least 3 days – interviewer enter 4 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ'` (<3 days) vs `'3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ'` (>3 days), leaving exact 3 days orphaned; align upper branch to `'ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ'` (>=3 days). (BT note: Check boundary: '< 3 days' vs '> 3 days' ('3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ' vs 'at least 3 days').)

### M290. `question / Id10191 / guidance_hint`
- **Item:** `question / Id10191 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Vomiting of blood is an important sign of stomach or liver disease, and if of considerable volume, could have precipitated death. Fresh blood in the vomit is easily recognized and creates immediate awareness and concern about the illness. It is important to carefully distinguish between vomiting of blood (contents from the stomach) and coughing of blood (from the chest); as this is sometimes confused among respondents. Clarify with the respondent and note the response accordingly.</span>`
- **Previous Text:** `<span style="color:blue">ਉਲਟੀ ਵਿੱਚ ਖ਼ੂਨ ਆਉਣਾ ਪੇਟ ਜਾਂ ਜਿਗਰ (ਲੀਵਰ) ਦੀ ਬਿਮਾਰੀ ਦਾ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ, ਅਤੇ ਜੇਕਰ ਇਹ ਕਾਫ਼ੀ ਜ਼ਿਆਦਾ ਮਾਤਰਾ ਵਿੱਚ ਹੋਵੇ, ਤਾਂ ਇਹ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣ ਸਕਦਾ ਹੈ। ਉਲਟੀ ਵਿੱਚ ਤਾਜ਼ਾ ਖ਼ੂਨ ਆਸਾਨੀ ਨਾਲ ਪਛਾਣਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਬਿਮਾਰੀ ਬਾਰੇ ਤੁਰੰਤ ਸੁਚੇਤਤਾ ਅਤੇ ਚਿੰਤਾ ਪੈਦਾ ਕਰਦਾ ਹੈ। ਉਲਟੀ ਵਿੱਚ ਖ਼ੂਨ ਆਉਣ (ਪੇਟ ਵਿੱਚੋਂ ਨਿਕਲਿਆ ਮਵਾਦ) ਅਤੇ ਖੰਘ ਵਿੱਚ ਖ਼ੂਨ ਆਉਣ (ਛਾਤੀ ਵਿੱਚੋਂ) ਵਿੱਚ ਧਿਆਨ ਨਾਲ ਫ਼ਰਕ ਕਰਨਾ ਮਹੱਤਵਪੂਰਨ ਹੈ; ਕਿਉਂਕਿ ਕਈ ਵਾਰ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਵਿੱਚ ਇਸ ਬਾਰੇ ਭੁਲੇਖਾ ਪੈ ਜਾਂਦਾ ਹੈ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਤੋਂ ਸਪੱਸ਼ਟ ਕਰੋ ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Blood in vomit is an important sign of stomach or liver (liver) disease, and if in substantial quantity, can cause death. Fresh blood in vomit is easily recognized and creates immediate alertness and concern about the illness. It is important to carefully distinguish between vomiting blood (contents expelled from the stomach) and coughing up blood (from the chest); because sometimes confusion arises among respondents regarding this. Clarify with the respondent and record the answer accordingly.</span>`
- **Corrected Text:** `<span style="color:blue">ਉਲਟੀ ਵਿੱਚ ਖ਼ੂਨ ਆਉਣਾ ਪੇਟ ਜਾਂ ਜਿਗਰ (ਲੀਵਰ) ਦੀ ਬਿਮਾਰੀ ਦਾ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ, ਅਤੇ ਜੇਕਰ ਇਹ ਕਾਫ਼ੀ ਜ਼ਿਆਦਾ ਮਾਤਰਾ ਵਿੱਚ ਹੋਵੇ, ਤਾਂ ਇਹ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣ ਸਕਦਾ ਹੈ। ਉਲਟੀ ਵਿੱਚ ਤਾਜ਼ਾ ਖ਼ੂਨ ਆਸਾਨੀ ਨਾਲ ਪਛਾਣਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਬਿਮਾਰੀ ਬਾਰੇ ਤੁਰੰਤ ਸੁਚੇਤਤਾ ਅਤੇ ਚਿੰਤਾ ਪੈਦਾ ਕਰਦਾ ਹੈ। ਉਲਟੀ ਵਿੱਚ ਖ਼ੂਨ ਆਉਣ (ਪੇਟ ਵਿਚਲਾ ਪਦਾਰਥ) ਅਤੇ ਖੰਘ ਵਿੱਚ ਖ਼ੂਨ ਆਉਣ (ਛਾਤੀ ਵਿੱਚੋਂ) ਵਿੱਚ ਧਿਆਨ ਨਾਲ ਫ਼ਰਕ ਕਰਨਾ ਮਹੱਤਵਪੂਰਨ ਹੈ; ਕਿਉਂਕਿ ਕਈ ਵਾਰ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਵਿੱਚ ਇਸ ਬਾਰੇ ਭੁਲੇਖਾ ਪੈ ਜਾਂਦਾ ਹੈ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਤੋਂ ਸਪੱਸ਼ਟ ਕਰੋ ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Vomiting blood is an important symptom of stomach/abdominal or liver (liver) disease, and if it is in a sufficiently large amount, it can cause death. Fresh blood in vomit is easily recognized and creates immediate alertness and concern about the illness. It is important to carefully distinguish between blood in vomit (material from the stomach) and blood in cough (from the chest); because sometimes respondents get confused about this. Clarify with the respondent and record the answer accordingly.</span>`
- **Clinical / Verbal Autopsy Rationale:** Lexical homonym hazard: uses `'ਮਵਾਦ'` (commonly 'pus' in everyday Punjabi) for `'stomach contents'` (`'ਪੇਟ ਵਿੱਚੋਂ ਨਿਕਲਿਆ ਮਵਾਦ'`); use `'ਪੇਟ ਵਿਚਲੇ ਪਦਾਰਥ / ਅੰਸ਼'`. (BT note: Note 'ਮਵਾਦ' in Punjabi commonly means 'pus', though here 'ਪੇਟ ਵਿੱਚੋਂ ਨਿਕਲਿਆ ਮਵਾਦ' is used for 'stomach contents/matter' (same in Id10192).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M291. `question / Id10192 / guidance_hint`
- **Item:** `question / Id10192 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">In some instances, there could be minor bleeding into the stomach over a period of hours, before accumulating into sufficient volume to trigger vomiting. In such cases, the contents of the vomitus do not appear as bright red, as the blood gets mixed with other stomach contents and changes colour to a blackish, semi-solid substance. There may be more than one episode of such vomiting of blackish substance - that may look like coffee grounds. </span>`
- **Previous Text:** `<span style="color:blue">ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਉਲਟੀ ਆਉਣ ਤੋਂ ਪਹਿਲਾਂ ਕਈ ਘੰਟਿਆਂ ਦੌਰਾਨ ਪੇਟ ਵਿੱਚ ਥੋੜ੍ਹਾ-ਥੋੜ੍ਹਾ ਖ਼ੂਨ ਵਗਣਾ ਹੋ ਸਕਦਾ ਹੈ ਜੋ ਇਕੱਠਾ ਹੋ ਕੇ ਕਾਫ਼ੀ ਮਾਤਰਾ ਵਿੱਚ ਹੋ ਜਾਂਦਾ ਹੈ। ਅਜਿਹੇ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਉਲਟੀ ਦਾ ਮਵਾਦ ਚਮਕਦਾਰ ਲਾਲ ਨਹੀਂ ਦਿਖਾਈ ਦਿੰਦਾ, ਕਿਉਂਕਿ ਖ਼ੂਨ ਪੇਟ ਦੇ ਹੋਰ ਮਵਾਦ ਨਾਲ ਮਿਲ ਜਾਂਦਾ ਹੈ ਅਤੇ ਇਸਦਾ ਰੰਗ ਬਦਲ ਕੇ ਕਾਲੇ ਰੰਗ ਦੇ, ਅੱਧ-ਠੋਸ ਪਦਾਰਥ ਵਰਗਾ ਹੋ ਜਾਂਦਾ ਹੈ। ਕਾਲੇ ਰੰਗ ਦੇ ਪਦਾਰਥ ਦੀ ਅਜਿਹੀ ਉਲਟੀ ਇੱਕ ਤੋਂ ਵੱਧ ਵਾਰ ਹੋ ਸਕਦੀ ਹੈ - ਜੋ ਕੌਫ਼ੀ ਦੇ ਪਾਊਡਰ (ਦਾਣਿਆਂ) ਵਰਗੀ ਲੱਗ ਸਕਦੀ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In some cases, slow bleeding into the stomach may occur over several hours prior to vomiting, accumulating into a substantial amount. In such cases, the vomited matter does not look bright red, because the blood mixes with other stomach contents and changes colour to look like a black-coloured, semi-solid substance. Such vomiting of black-coloured material may occur more than once - which may look like coffee powder (grounds).</span>`
- **Corrected Text:** `<span style="color:blue">ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਉਲਟੀ ਆਉਣ ਤੋਂ ਪਹਿਲਾਂ ਕਈ ਘੰਟਿਆਂ ਦੌਰਾਨ ਪੇਟ ਵਿੱਚ ਥੋੜ੍ਹਾ-ਥੋੜ੍ਹਾ ਖ਼ੂਨ ਵਗਣਾ ਹੋ ਸਕਦਾ ਹੈ ਜੋ ਇਕੱਠਾ ਹੋ ਕੇ ਕਾਫ਼ੀ ਮਾਤਰਾ ਵਿੱਚ ਹੋ ਜਾਂਦਾ ਹੈ। ਅਜਿਹੇ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਉਲਟੀ ਵਿਚਲਾ ਪਦਾਰਥ ਚਮਕਦਾਰ ਲਾਲ ਨਹੀਂ ਦਿਖਾਈ ਦਿੰਦਾ, ਕਿਉਂਕਿ ਖ਼ੂਨ ਪੇਟ ਦੇ ਹੋਰ ਪਦਾਰਥ ਨਾਲ ਮਿਲ ਜਾਂਦਾ ਹੈ ਅਤੇ ਇਸਦਾ ਰੰਗ ਬਦਲ ਕੇ ਕਾਲੇ ਰੰਗ ਦੇ, ਅੱਧ-ਠੋਸ ਪਦਾਰਥ ਵਰਗਾ ਹੋ ਜਾਂਦਾ ਹੈ। ਕਾਲੇ ਰੰਗ ਦੇ ਪਦਾਰਥ ਦੀ ਅਜਿਹੀ ਉਲਟੀ ਇੱਕ ਤੋਂ ਵੱਧ ਵਾਰ ਹੋ ਸਕਦੀ ਹੈ - ਜੋ ਕੌਫ਼ੀ ਦੇ ਪਾਊਡਰ (ਦਾਣਿਆਂ) ਵਰਗੀ ਲੱਗ ਸਕਦੀ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In some cases, slow/trickling bleeding may occur in the stomach over several hours before vomiting, accumulating to a substantial amount. In such cases, the material in the vomit does not appear bright red, because the blood mixes with other stomach contents and changes its color to look like a black-colored, semi-solid substance. Such vomiting of black-colored material may happen more than once - which may look like coffee powder (grounds/granules).</span>`
- **Clinical / Verbal Autopsy Rationale:** Lexical homonym hazard: uses `'ਉਲਟੀ ਦਾ ਮਵਾਦ'` / `'ਪੇਟ ਦੇ ਹੋਰ ਮਵਾਦ'` ('pus' homonym in Punjabi) for `'contents of vomitus / stomach contents'`; use `'ਉਲਟੀ ਵਿਚਲਾ ਪਦਾਰਥ'` / `'ਪੇਟ ਦੇ ਹੋਰ ਪਦਾਰਥ'`. (BT note: Note 'ਮਵਾਦ' used for 'stomach contents' ('ਉਲਟੀ ਦਾ ਮਵਾਦ', 'ਪੇਟ ਦੇ ਹੋਰ ਮਵਾਦ'); in everyday Punjabi 'ਮਵਾਦ' usually means 'pus'.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M292. `question / Id10194 / guidance_hint`
- **Item:** `question / Id10194 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The presence of abdominal pain can give an indication as to the nature of the abdominal condition, and could also have led to an attempt to seek medical care or relief for the pain. In some instances, the pain of a heart attack may be felt or described as an acute pain in the upper abdomen. In general, this question focuses on the presence of a sudden onset  of abdominal pain. There may be a local term to describe it. Ensure that the local term is included in the ttranslated version of the questionnaire, and use the local term to probe. If the response is "NO/DK/Ref", skip to Id10200.</span>`
- **Previous Text:** `<span style="color:blue">ਪੇਟ ਵਿੱਚ ਦਰਦ ਹੋਣਾ ਪੇਟ ਦੀ ਸਥਿਤੀ ਦੇ ਲੱਛਣਾਂ ਬਾਰੇ ਸੰਕੇਤ ਦੇ ਸਕਦਾ ਹੈ, ਅਤੇ ਇਸ ਕਾਰਨ ਡਾਕਟਰੀ ਇਲਾਜ ਕਰਵਾਉਣ ਜਾਂ ਦਰਦ ਤੋਂ ਰਾਹਤ ਪਾਉਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਗਈ ਹੋ ਸਕਦੀ ਹੈ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਦਿਲ ਦੇ ਦੌਰੇ (ਹਾਰਟ ਅਟੈਕ) ਦਾ ਦਰਦ ਪੇਟ ਦੇ ਉੱਪਰਲੇ ਹਿੱਸੇ ਵਿੱਚ ਤੇਜ਼ ਦਰਦ ਵਜੋਂ ਮਹਿਸੂਸ ਕੀਤਾ ਜਾਂ ਦੱਸਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ, ਇਹ ਸਵਾਲ ਅਚਾਨਕ ਸ਼ੁਰੂ ਹੋਏ ਪੇਟ ਦਰਦ ਦੀ ਮੌਜੂਦਗੀ 'ਤੇ ਕੇਂਦਰਿਤ ਹੈ। ਇਸਨੂੰ ਬਿਆਨ ਕਰਨ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਅਨੁਵਾਦ ਕੀਤੇ ਗਏ ਸੰਸਕਰਣ ਵਿੱਚ ਸਥਾਨਕ ਸ਼ਬਦ ਸ਼ਾਮਲ ਹੋਵੇ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10200 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Having abdominal pain may give clues about features of an abdominal condition, and may have prompted seeking medical treatment or pain relief. In some cases, pain of a heart attack (heart attack) may be felt or reported as severe pain in the upper part of the abdomen. Generally, this question focuses on the presence of abdominal pain of sudden onset. There may be a local term to describe this. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to probe. If the answer is "No/Don't know/Refused to answer", go to Id10200.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੇਟ ਵਿੱਚ ਦਰਦ ਹੋਣਾ ਪੇਟ ਦੀ ਸਥਿਤੀ ਦੇ ਲੱਛਣਾਂ ਬਾਰੇ ਸੰਕੇਤ ਦੇ ਸਕਦਾ ਹੈ, ਅਤੇ ਇਸ ਕਾਰਨ ਡਾਕਟਰੀ ਇਲਾਜ ਕਰਵਾਉਣ ਜਾਂ ਦਰਦ ਤੋਂ ਰਾਹਤ ਪਾਉਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਗਈ ਹੋ ਸਕਦੀ ਹੈ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਦਿਲ ਦੇ ਦੌਰੇ (ਹਾਰਟ ਅਟੈਕ) ਦਾ ਦਰਦ ਪੇਟ ਦੇ ਉੱਪਰਲੇ ਹਿੱਸੇ ਵਿੱਚ ਤੇਜ਼ ਦਰਦ ਵਜੋਂ ਮਹਿਸੂਸ ਕੀਤਾ ਜਾਂ ਦੱਸਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ, ਇਹ ਸਵਾਲ ਅਚਾਨਕ ਸ਼ੁਰੂ ਹੋਏ ਪੇਟ ਦਰਦ ਦੀ ਮੌਜੂਦਗੀ 'ਤੇ ਕੇਂਦਰਿਤ ਹੈ। ਇਸਨੂੰ ਬਿਆਨ ਕਰਨ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਅਨੁਵਾਦ ਕੀਤੇ ਗਏ ਸੰਸਕਰਣ ਵਿੱਚ ਸਥਾਨਕ ਸ਼ਬਦ ਸ਼ਾਮਲ ਹੋਵੇ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10200 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Having pain in the abdomen/stomach can give clues about symptoms of an abdominal condition, and due to this, attempts may have been made to seek medical treatment or get relief from the pain. In some cases, the pain of a heart attack (heart attack) may be felt or described as severe pain in the upper part of the abdomen. Generally, this question focuses on the presence of sudden-onset abdominal pain. There may be a local term to describe this. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to probe. If the answer is "No/Don't know/Refused to answer", go to Id10200.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M293. `question / Id10200 / guidance_hint`
- **Item:** `question / Id10200 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Certain diseases (most commonly liver failure) cause an accumulation of fluid in the abdomen, and this results in an increase in the size of the abdomen making it unusually prominent and protruding. Also, in case of intestinal obstruction, there could be an accumulation of gas and other intestinal contents, but this is very rare, as compared to the accumulation of fluid. This increase in size of the abdomen is often observed and recalled by relatives of deceased. If "NO/DK/Ref", skip to Id10204.</span>`
- **Previous Text:** `<span style="color:blue">ਕੁਝ ਬਿਮਾਰੀਆਂ (ਸਭ ਤੋਂ ਆਮ ਤੌਰ 'ਤੇ ਜਿਗਰ (ਲੀਵਰ) ਫੇਲ੍ਹ ਹੋਣਾ) ਕਾਰਨ ਪੇਟ ਵਿੱਚ ਪਾਣੀ/ਤਰਲ ਜਮ੍ਹਾਂ ਹੋ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਇਸ ਦੇ ਨਤੀਜੇ ਵਜੋਂ ਪੇਟ ਦਾ ਆਕਾਰ ਵਧ ਜਾਂਦਾ ਹੈ ਜਿਸ ਨਾਲ ਇਹ ਅਸਾਧਾਰਨ ਤੌਰ 'ਤੇ ਉੱਭਰਿਆ ਹੋਇਆ ਜਾਂ ਬਾਹਰ ਨਿਕਲਿਆ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ। ਨਾਲ ਹੀ, ਆਂਦਰਾਂ ਵਿੱਚ ਰੁਕਾਵਟ ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਗੈਸ ਅਤੇ ਆਂਦਰਾਂ ਦੀ ਹੋਰ ਸਮੱਗਰੀ ਜਮ੍ਹਾਂ ਹੋ ਸਕਦੀ ਹੈ, ਪਰ ਤਰਲ ਜਮ੍ਹਾਂ ਹੋਣ ਦੇ ਮੁਕਾਬਲੇ ਇਹ ਬਹੁਤ ਦੁਰਲੱਭ ਹੈ। ਪੇਟ ਦੇ ਆਕਾਰ ਵਿੱਚ ਇਸ ਵਾਧੇ ਨੂੰ ਅਕਸਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਰਿਸ਼ਤੇਦਾਰਾਂ ਦੁਆਰਾ ਦੇਖਿਆ ਅਤੇ ਯਾਦ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10204 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Certain diseases (most commonly liver (liver) failure) cause water/fluid to accumulate in the abdomen, resulting in enlargement of the abdomen making it appear unusually bulging or protruding outward. Also, in the case of intestinal obstruction, gas and other intestinal contents may accumulate, though compared to fluid accumulation this is very rare. This increase in abdominal size is often noticed and remembered by relatives of the deceased person. If "No/Don't know/Refused to answer", go to Id10204.</span>`
- **Corrected Text:** `<span style="color:blue">ਕੁਝ ਬਿਮਾਰੀਆਂ (ਸਭ ਤੋਂ ਆਮ ਤੌਰ 'ਤੇ ਜਿਗਰ (ਲੀਵਰ) ਫੇਲ੍ਹ ਹੋਣਾ) ਕਾਰਨ ਪੇਟ ਵਿੱਚ ਪਾਣੀ/ਤਰਲ ਜਮ੍ਹਾਂ ਹੋ ਜਾਂਦਾ ਹੈ, ਅਤੇ ਇਸ ਦੇ ਨਤੀਜੇ ਵਜੋਂ ਪੇਟ ਦਾ ਆਕਾਰ ਵਧ ਜਾਂਦਾ ਹੈ ਜਿਸ ਨਾਲ ਇਹ ਅਸਾਧਾਰਨ ਤੌਰ 'ਤੇ ਉੱਭਰਿਆ ਹੋਇਆ ਜਾਂ ਬਾਹਰ ਨਿਕਲਿਆ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ। ਨਾਲ ਹੀ, ਆਂਦਰਾਂ ਵਿੱਚ ਰੁਕਾਵਟ ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਗੈਸ ਅਤੇ ਆਂਦਰਾਂ ਦੀ ਹੋਰ ਸਮੱਗਰੀ ਜਮ੍ਹਾਂ ਹੋ ਸਕਦੀ ਹੈ, ਪਰ ਤਰਲ ਜਮ੍ਹਾਂ ਹੋਣ ਦੇ ਮੁਕਾਬਲੇ ਇਹ ਬਹੁਤ ਦੁਰਲੱਭ ਹੈ। ਪੇਟ ਦੇ ਆਕਾਰ ਵਿੱਚ ਇਸ ਵਾਧੇ ਨੂੰ ਅਕਸਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਰਿਸ਼ਤੇਦਾਰਾਂ ਦੁਆਰਾ ਦੇਖਿਆ ਅਤੇ ਯਾਦ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10204 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Some diseases (most commonly liver (liver) failure) cause water/fluid to accumulate in the abdomen, and as a result the size of the abdomen increases, making it appear unusually bulging or protruding outward. Also, in a case of intestinal obstruction, gas and other intestinal contents may accumulate, but compared to fluid accumulation this is very rare. This increase in the size of the abdomen is often noticed and remembered by relatives of the deceased person. If "No/Don't know/Refused to answer", go to Id10204.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M294. `question / Id10204 / guidance_hint`
- **Item:** `question / Id10204 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Abdominal mass is a localized swelling or enlargement in one area of the abdomen. This may not be seen visibly by respondents, and may only be reported by the deceased to his relatives, as a sense of heaviness or discomfort. Often, there could have been an attempt to seek medical care, which could be recalled by relatives. In which case, there is potential for availability of a diagnosis which may be recalled by the respondent. If there is a positive response, probe carefully, and remember to come back to this issue during enquiry about health records in Section 9, and record all relevant details on health care access and diagnostic information in that section. If the answer is "NO/DK/Ref", skip to Id10207.</span>`
- **Previous Text:** `<span style="color:blue">ਪੇਟ ਵਿੱਚ ਗੰਢ (ਐਬਡੋਮੀਨਲ ਮਾਸ) ਪੇਟ ਦੇ ਕਿਸੇ ਇੱਕ ਹਿੱਸੇ ਵਿੱਚ ਸੋਜ ਜਾਂ ਵਾਧਾ ਹੁੰਦਾ ਹੈ। ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਇਹ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਬਾਹਰੋਂ ਨਾ ਦਿਖਾਈ ਦਿੱਤੀ ਹੋਵੇ, ਅਤੇ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਵੱਲੋਂ ਆਪਣੇ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਸਿਰਫ਼ ਭਾਰੇਪਣ ਜਾਂ ਬੇਚੈਨੀ ਵਜੋਂ ਦੱਸੀ ਗਈ ਹੋਵੇ। ਅਕਸਰ, ਡਾਕਟਰੀ ਇਲਾਜ ਲੈਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਗਈ ਹੋ ਸਕਦੀ ਹੈ, ਜਿਸ ਨੂੰ ਰਿਸ਼ਤੇਦਾਰ ਯਾਦ ਕਰ ਸਕਦੇ ਹਨ। ਅਜਿਹੇ ਮਾਮਲੇ ਵਿੱਚ, ਕਿਸੇ ਬਿਮਾਰੀ ਦੇ ਨਿਦਾਨ (ਡਾਇਗਨੋਸਿਸ) ਦੀ ਸੰਭਾਵਨਾ ਹੋ ਸਕਦੀ ਹੈ ਜੋ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਹੋ ਸਕਦੀ ਹੈ। ਜੇਕਰ ਜਵਾਬ ਹਾਂ ਵਿੱਚ ਹੈ, ਤਾਂ ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ, ਅਤੇ ਸੈਕਸ਼ਨ 9 ਵਿੱਚ ਸਿਹਤ ਰਿਕਾਰਡਾਂ ਬਾਰੇ ਪੁੱਛਗਿੱਛ ਦੌਰਾਨ ਇਸ ਮੁੱਦੇ 'ਤੇ ਵਾਪਸ ਆਉਣਾ ਯਾਦ ਰੱਖੋ, ਅਤੇ ਉਸ ਸੈਕਸ਼ਨ ਵਿੱਚ ਸਿਹਤ ਸੰਭਾਲ ਤੱਕ ਪਹੁੰਚ ਅਤੇ ਨਿਦਾਨ ਸੰਬੰਧੀ ਜਾਣਕਾਰੀ ਦੇ ਸਾਰੇ ਸੰਬੰਧਿਤ ਵੇਰਵੇ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10207 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">A lump in the abdomen (abdominal mass) is a swelling or growth in one part of the abdomen. It might not have been externally visible to the respondent, and might have been mentioned by the deceased to their relatives merely as heaviness or discomfort. Often, medical treatment might have been sought, which relatives can recall. In such a case, there may be a likely disease diagnosis (diagnosis) that the respondent may remember. If the answer is yes, probe carefully, and remember to return to this issue when inquiring about health records in Section 9, and record all relevant details of access to health care and diagnostic information in that section. If the answer is "No/Don't know/Refused", go to Id10207.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੇਟ ਵਿੱਚ ਗੰਢ (ਐਬਡੋਮੀਨਲ ਮਾਸ) ਪੇਟ ਦੇ ਕਿਸੇ ਇੱਕ ਹਿੱਸੇ ਵਿੱਚ ਸੋਜ ਜਾਂ ਵਾਧਾ ਹੁੰਦਾ ਹੈ। ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਇਹ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਬਾਹਰੋਂ ਨਾ ਦਿਖਾਈ ਦਿੱਤੀ ਹੋਵੇ, ਅਤੇ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਵੱਲੋਂ ਆਪਣੇ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਸਿਰਫ਼ ਭਾਰੇਪਣ ਜਾਂ ਬੇਚੈਨੀ ਵਜੋਂ ਦੱਸੀ ਗਈ ਹੋਵੇ। ਅਕਸਰ, ਡਾਕਟਰੀ ਇਲਾਜ ਲੈਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਗਈ ਹੋ ਸਕਦੀ ਹੈ, ਜਿਸ ਨੂੰ ਰਿਸ਼ਤੇਦਾਰ ਯਾਦ ਕਰ ਸਕਦੇ ਹਨ। ਅਜਿਹੇ ਮਾਮਲੇ ਵਿੱਚ, ਕਿਸੇ ਬਿਮਾਰੀ ਦੇ ਨਿਦਾਨ (ਡਾਇਗਨੋਸਿਸ) ਦੀ ਸੰਭਾਵਨਾ ਹੋ ਸਕਦੀ ਹੈ ਜੋ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਹੋ ਸਕਦੀ ਹੈ। ਜੇਕਰ ਜਵਾਬ ਹਾਂ ਵਿੱਚ ਹੈ, ਤਾਂ ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ, ਅਤੇ ਸੈਕਸ਼ਨ 9 ਵਿੱਚ ਸਿਹਤ ਰਿਕਾਰਡਾਂ ਬਾਰੇ ਪੁੱਛਗਿੱਛ ਦੌਰਾਨ ਇਸ ਮੁੱਦੇ 'ਤੇ ਵਾਪਸ ਆਉਣਾ ਯਾਦ ਰੱਖੋ, ਅਤੇ ਉਸ ਸੈਕਸ਼ਨ ਵਿੱਚ ਸਿਹਤ ਸੰਭਾਲ ਤੱਕ ਪਹੁੰਚ ਅਤੇ ਨਿਦਾਨ ਸੰਬੰਧੀ ਜਾਣਕਾਰੀ ਦੇ ਸਾਰੇ ਸੰਬੰਧਿਤ ਵੇਰਵੇ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10207 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A lump in the abdomen (abdominal mass) is a swelling or growth in one part of the abdomen. It may not have been visible externally to the respondent, and may only have been described by the deceased person to their relatives as heaviness or discomfort/uneasiness. Often, an attempt may have been made to seek medical treatment, which relatives may recall. In such a case, there may be a possibility of a disease diagnosis (diagnosis) that the respondent might remember. If the answer is in the affirmative, probe carefully, and remember to return to this issue when inquiring about health records in Section 9, and record all relevant details of access to health care and diagnostic information in that section. If the answer is "No/Don't know/Refused to answer", go to Id10207.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M295. `question / Id10208 / guidance_hint`
- **Item:** `question / Id10208 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">A stiff neck is generally identified by the inability to bend the neck forward to touch the chin to the chest, or in difficulty in raising head from the pillow. It is an important feature of meningitis (a brain infection), particularly in children. This sign may not be easily observed or recalled by the respondent. For some, a stiff neck can also be reported as a painful neck. If required, clarify to the respondent the description as provided above, and record the response. If "NO/DK/Ref", skip to Id10212.</span>`
- **Previous Text:** `<span style="color:blue">ਗਰਦਨ ਅਕੜਨਾ ਆਮ ਤੌਰ 'ਤੇ ਗਰਦਨ ਨੂੰ ਅੱਗੇ ਵੱਲ ਝੁਕਾ ਕੇ ਠੋਡੀ ਨੂੰ ਛਾਤੀ ਨਾਲ ਛੂਹਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੋਣ, ਜਾਂ ਸਿਰਹਾਣੇ ਤੋਂ ਸਿਰ ਚੁੱਕਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਹੋਣ ਤੋਂ ਪਛਾਣਿਆ ਜਾਂਦਾ ਹੈ। ਇਹ ਮੈਨਿਨਜਾਈਟਿਸ (ਦਿਮਾਗ ਦੀ ਇਨਫੈਕਸ਼ਨ) ਦਾ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ, ਖ਼ਾਸ ਕਰਕੇ ਬੱਚਿਆਂ ਵਿੱਚ। ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੇ ਇਸ ਲੱਛਣ ਨੂੰ ਆਸਾਨੀ ਨਾਲ ਨਾ ਦੇਖਿਆ ਹੋਵੇ ਜਾਂ ਯਾਦ ਨਾ ਰੱਖਿਆ ਹੋਵੇ। ਕੁਝ ਲੋਕਾਂ ਲਈ, ਗਰਦਨ ਅਕੜਨਾ ਨੂੰ ਗਰਦਨ ਵਿੱਚ ਦਰਦ ਵਜੋਂ ਵੀ ਦੱਸਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਲੋੜ ਹੋਵੇ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਉੱਪਰ ਦਿੱਤੇ ਵੇਰਵੇ ਅਨੁਸਾਰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੋਵੇ, ਤਾਂ Id10212 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Stiff neck is usually recognized by inability to bend the neck forward to touch the chin to the chest, or difficulty lifting the head off a pillow. This is an important sign of meningitis (brain infection), especially in children. The respondent might not have easily noticed or remembered this sign. For some people, stiff neck may also be reported as neck pain. If needed, clarify to the respondent according to the description above, and record the answer. If "No/Don't know/Refused to answer", go to Id10212.</span>`
- **Corrected Text:** `<span style="color:blue">ਗਰਦਨ ਅਕੜਨਾ ਆਮ ਤੌਰ 'ਤੇ ਗਰਦਨ ਨੂੰ ਅੱਗੇ ਵੱਲ ਝੁਕਾ ਕੇ ਠੋਡੀ ਨੂੰ ਛਾਤੀ ਨਾਲ ਛੂਹਣ ਵਿੱਚ ਅਸਮਰੱਥ ਹੋਣ, ਜਾਂ ਸਿਰਹਾਣੇ ਤੋਂ ਸਿਰ ਚੁੱਕਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਹੋਣ ਤੋਂ ਪਛਾਣਿਆ ਜਾਂਦਾ ਹੈ। ਇਹ ਮੈਨਿਨਜਾਈਟਿਸ (ਦਿਮਾਗ ਦੀ ਇਨਫੈਕਸ਼ਨ) ਦਾ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ, ਖ਼ਾਸ ਕਰਕੇ ਬੱਚਿਆਂ ਵਿੱਚ। ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੇ ਇਸ ਲੱਛਣ ਨੂੰ ਆਸਾਨੀ ਨਾਲ ਨਾ ਦੇਖਿਆ ਹੋਵੇ ਜਾਂ ਯਾਦ ਨਾ ਰੱਖਿਆ ਹੋਵੇ। ਕੁਝ ਲੋਕਾਂ ਲਈ, ਗਰਦਨ ਅਕੜਨਾ ਨੂੰ ਗਰਦਨ ਵਿੱਚ ਦਰਦ ਵਜੋਂ ਵੀ ਦੱਸਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਲੋੜ ਹੋਵੇ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਉੱਪਰ ਦਿੱਤੇ ਵੇਰਵੇ ਅਨੁਸਾਰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੋਵੇ, ਤਾਂ Id10212 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A stiff neck is usually recognized by an inability to bend the neck forward to touch the chin to the chest, or difficulty lifting the head off a pillow. It is an important symptom of meningitis (brain infection), especially in children. The respondent may not have easily noticed or remembered this symptom. For some people, a stiff neck may also be described as pain in the neck. If needed, clarify to the respondent according to the description given above, and record the answer. If "No/Don't know/Refused to answer", go to Id10212.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M296. `question / Id10209_units / guidance_hint`
- **Item:** `question / Id10209_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">A stiff neck is generally identified by the inability to bend the neck forward to touch the chin to the chest, or in difficulty in raising head from the pillow. It is an important feature of meningitis (a brain infection), particularly in children. This sign may not be easily observed or recalled by the respondent. For some, a stiff neck can also be reported as a painful neck. If required, clarify to the respondent the description as provided above, and record the response. If "NO/DK/Ref", skip to Id10212.</span>`
- **Previous Text:** `<span style="color:blue">ਗਰਦਨ ਅਕੜਨ ਦੀ ਪਛਾਣ ਆਮ ਤੌਰ 'ਤੇ ਗਰਦਨ ਨੂੰ ਅੱਗੇ ਝੁਕਾ ਕੇ ਠੋਡੀ ਨੂੰ ਛਾਤੀ ਨਾਲ ਨਾ ਲਗਾ ਸਕਣ, ਜਾਂ ਸਿਰਹਾਣੇ ਤੋਂ ਸਿਰ ਚੁੱਕਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਤੋਂ ਹੁੰਦੀ ਹੈ। ਇਹ ਮੈਨਿਨਜਾਈਟਿਸ (ਦਿਮਾਗ ਦੀ ਇਨਫੈਕਸ਼ਨ) ਦਾ ਇੱਕ ਅਹਿਮ ਲੱਛਣ ਹੈ, ਖਾਸ ਕਰਕੇ ਬੱਚਿਆਂ ਵਿੱਚ। ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੇ ਇਸ ਲੱਛਣ ਨੂੰ ਆਸਾਨੀ ਨਾਲ ਨਾ ਦੇਖਿਆ ਹੋਵੇ ਜਾਂ ਯਾਦ ਨਾ ਹੋਵੇ। ਕੁਝ ਲੋਕਾਂ ਲਈ, ਗਰਦਨ ਅਕੜਨ ਨੂੰ ਗਰਦਨ ਵਿੱਚ ਦਰਦ ਵਜੋਂ ਵੀ ਦੱਸਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਜੇ ਲੋੜ ਹੋਵੇ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਉੱਪਰ ਦਿੱਤਾ ਵੇਰਵਾ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" (NO/DK/Ref) ਹੋਵੇ, ਤਾਂ Id10212 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Stiff neck is usually recognized by inability to bend the neck forward to touch the chin to the chest, or difficulty lifting the head off a pillow. This is a key sign of meningitis (brain infection), especially in children. The respondent might not have easily noticed or remembered this sign. For some people, stiff neck may also be reported as neck pain. If needed, clarify the description given above to the respondent, and record the answer. If "No/Don't know/Refused" (NO/DK/Ref), go to Id10212.</span>`
- **Corrected Text:** `<span style="color:blue">ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਗਰਦਨ ਅਕੜਨ ਜਾਂ ਗਰਦਨ ਵਿੱਚ ਦਰਦ ਦੀ ਮਿਆਦ ਜਾਣਨਾ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਜਵਾਬ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਇਕਾਈ ਚੁਣੋ – ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0–30 ਦਿਨ ਜਾਂ 1–60 ਮਹੀਨਿਆਂ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ “60” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਸਹੀ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾ ਰਿਹਾ, ਤਾਂ ਪੁੱਛੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਜੋ ਢੁਕਵਾਂ ਹੈ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਗਰਦਨ ਅਕੜੀ ਹੋਈ ਜਾਂ ਦਰਦ ਕਰ ਰਹੀ ਸੀ: ● 1 ਹਫ਼ਤੇ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 6 ਦਿਨ ਦਰਜ ਕਰੇ; ● ਘੱਟੋ-ਘੱਟ 1 ਹਫ਼ਤੇ ਲਈ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 8 ਦਿਨ ਦਰਜ ਕਰੇ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">It is important to know the duration of stiff neck or neck pain before death. Choose the most appropriate unit according to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. The expected/plausible answer is less than 60 months. If the given answer was more than 60 months, confirm the answer, and enter “60”. If the respondent is unable to remember the exact duration, ask and record according to what is medically appropriate. If the neck was stiff or hurting: ● for less than 1 week - interviewer enter 6 days; ● for at least 1 week – interviewer enter 8 days.</span>`
- **Clinical / Verbal Autopsy Rationale:** Cross-pasted wrong question text + Rule #33 drift vs `Id10208|guidance_hint` + raw `'(NO/DK/Ref)'`: repeats `Id10208`'s stiff-neck definition and skip rule (`Id10212`) instead of `Id10209_units` duration/unit entry guidance (`0–30 ਦਿਨ` / `1–60 ਮਹੀਨੇ`, `< 1 ਹਫ਼ਤਾ -> 6 ਦਿਨ`, `>= 1 ਹਫ਼ਤਾ -> 8 ਦਿਨ`). Option-quote / skip-clause mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions; truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. Retains raw English/Latin token(s) `NO/DK/Ref` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: WARNING: Content defect! Target text for Id10209_units (duration/onset of stiff neck) is a cross-pasted duplicate of Id10208's guidance hint (definition + 'If NO/DK/Ref, go to Id10212') rather than duration guidance! Also parenthetical '(NO/DK/Ref)' retained.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M297. `question / Id10212 / guidance_hint`
- **Item:** `question / Id10212 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">“Confusion” implies disorientation in person, time and space. During the terminal illness, the person may have episodes when they do not recognise people, or are unaware of their location (in hospital or at home); or may not be aware of the time, part of day, month etc. “Confusion” is sometimes associated with periodic agitated or restless behaviour, with no obvious reason. It is not the same as losing consciousness. In fact, there is no associated impairment of consciousness. “Confusion” is an important sign of chronic conditions causing dementia (e.g. Alzheimer’s disease; long term effect following paralysis; etc.). This question only pertains to long standing mental confusion lasting several months or years. Clarify these points with the respondent, and record the response accordingly. If "NO/DK/Ref", skip to Id10214.</span>`
- **Previous Text:** `<span style="color:blue">"ਉਲਝਣ" (Confusion) ਦਾ ਮਤਲਬ ਹੈ ਵਿਅਕਤੀ, ਸਮੇਂ ਅਤੇ ਥਾਂ ਦੀ ਸੋਝੀ ਨਾ ਰਹਿਣਾ। ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ, ਵਿਅਕਤੀ ਨੂੰ ਅਜਿਹੇ ਦੌਰੇ ਪੈ ਸਕਦੇ ਹਨ ਜਦੋਂ ਉਹ ਲੋਕਾਂ ਨੂੰ ਨਹੀਂ ਪਛਾਣਦੇ, ਜਾਂ ਉਹਨਾਂ ਨੂੰ ਇਹ ਪਤਾ ਨਹੀਂ ਹੁੰਦਾ ਕਿ ਉਹ ਕਿੱਥੇ ਹਨ (ਹਸਪਤਾਲ ਵਿੱਚ ਜਾਂ ਘਰ ਵਿੱਚ); ਜਾਂ ਉਹਨਾਂ ਨੂੰ ਸਮੇਂ, ਦਿਨ ਦੇ ਵੇਲੇ, ਮਹੀਨੇ ਆਦਿ ਦੀ ਸੋਝੀ ਨਹੀਂ ਹੁੰਦੀ। "ਉਲਝਣ" ਕਈ ਵਾਰ ਬਿਨਾਂ ਕਿਸੇ ਸਪੱਸ਼ਟ ਕਾਰਨ ਦੇ ਵਾਰ-ਵਾਰ ਹੋਣ ਵਾਲੀ ਬੇਚੈਨੀ ਜਾਂ ਘਬਰਾਹਟ ਭਰੇ ਵਿਵਹਾਰ ਨਾਲ ਜੁੜੀ ਹੁੰਦੀ ਹੈ। ਇਹ ਬੇਹੋਸ਼ ਹੋਣ ਵਾਂਗ ਨਹੀਂ ਹੈ। ਅਸਲ ਵਿੱਚ, ਇਸ ਵਿੱਚ ਹੋਸ਼ ਗੁਆਚਣ ਦੀ ਕੋਈ ਸਮੱਸਿਆ ਨਹੀਂ ਹੁੰਦੀ। "ਉਲਝਣ" ਡਿਮੈਂਸ਼ੀਆ (ਯਾਦਦਾਸ਼ਤ ਖੋਹਣ) ਦਾ ਕਾਰਨ ਬਣਨ ਵਾਲੀਆਂ ਲੰਬੇ ਸਮੇਂ ਦੀਆਂ ਬਿਮਾਰੀਆਂ (ਜਿਵੇਂ ਕਿ ਅਲਜ਼ਾਈਮਰ ਦੀ ਬਿਮਾਰੀ; ਲਕਵਾ ਹੋਣ ਤੋਂ ਬਾਅਦ ਦਾ ਲੰਬੇ ਸਮੇਂ ਦਾ ਅਸਰ; ਆਦਿ) ਦਾ ਇੱਕ ਅਹਿਮ ਲੱਛਣ ਹੈ। ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਕਈ ਮਹੀਨਿਆਂ ਜਾਂ ਸਾਲਾਂ ਤੱਕ ਰਹਿਣ ਵਾਲੀ ਲੰਬੇ ਸਮੇਂ ਦੀ ਮਾਨਸਿਕ ਉਲਝਣ ਨਾਲ ਸਬੰਧਤ ਹੈ। ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨਾਲ ਇਹ ਗੱਲਾਂ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ", ਤਾਂ Id10214 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">"Confusion" (Confusion) means loss of orientation to person, time, and place. During the final illness, the person may have episodes when they do not recognize people, or do not know where they are (in hospital or at home); or lack awareness of time, time of day, month, etc. "Confusion" is sometimes associated with recurrent restlessness or agitated behaviour without any clear cause. This is not like being unconscious. In fact, there is no loss of consciousness in this. "Confusion" is a key sign of long-term diseases causing dementia (loss of memory) (such as Alzheimer's disease; long-term effect after a stroke; etc.). This question pertains solely to long-term mental confusion lasting several months or years. Clarify these points with the respondent, and record the answer accordingly. If "No/Don't know/Refused to answer", go to Id10214.</span>`
- **Corrected Text:** `<span style="color:blue">"ਉਲਝਣ" ਦਾ ਮਤਲਬ ਹੈ ਵਿਅਕਤੀ, ਸਮੇਂ ਅਤੇ ਥਾਂ ਦੀ ਸੋਝੀ ਨਾ ਰਹਿਣਾ। ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ, ਵਿਅਕਤੀ ਨੂੰ ਅਜਿਹੇ ਦੌਰੇ ਪੈ ਸਕਦੇ ਹਨ ਜਦੋਂ ਉਹ ਲੋਕਾਂ ਨੂੰ ਨਹੀਂ ਪਛਾਣਦੇ, ਜਾਂ ਉਹਨਾਂ ਨੂੰ ਇਹ ਪਤਾ ਨਹੀਂ ਹੁੰਦਾ ਕਿ ਉਹ ਕਿੱਥੇ ਹਨ (ਹਸਪਤਾਲ ਵਿੱਚ ਜਾਂ ਘਰ ਵਿੱਚ); ਜਾਂ ਉਹਨਾਂ ਨੂੰ ਸਮੇਂ, ਦਿਨ ਦੇ ਵੇਲੇ, ਮਹੀਨੇ ਆਦਿ ਦੀ ਸੋਝੀ ਨਹੀਂ ਹੁੰਦੀ। "ਉਲਝਣ" ਕਈ ਵਾਰ ਬਿਨਾਂ ਕਿਸੇ ਸਪੱਸ਼ਟ ਕਾਰਨ ਦੇ ਵਾਰ-ਵਾਰ ਹੋਣ ਵਾਲੀ ਬੇਚੈਨੀ ਜਾਂ ਘਬਰਾਹਟ ਭਰੇ ਵਿਵਹਾਰ ਨਾਲ ਜੁੜੀ ਹੁੰਦੀ ਹੈ। ਇਹ ਬੇਹੋਸ਼ ਹੋਣ ਵਾਂਗ ਨਹੀਂ ਹੈ। ਅਸਲ ਵਿੱਚ, ਇਸ ਵਿੱਚ ਹੋਸ਼ ਗੁਆਚਣ ਦੀ ਕੋਈ ਸਮੱਸਿਆ ਨਹੀਂ ਹੁੰਦੀ। "ਉਲਝਣ" ਡਿਮੈਂਸ਼ੀਆ (ਯਾਦਦਾਸ਼ਤ ਖੋਹਣ) ਦਾ ਕਾਰਨ ਬਣਨ ਵਾਲੀਆਂ ਲੰਬੇ ਸਮੇਂ ਦੀਆਂ ਬਿਮਾਰੀਆਂ (ਜਿਵੇਂ ਕਿ ਅਲਜ਼ਾਈਮਰ ਦੀ ਬਿਮਾਰੀ; ਲਕਵਾ ਹੋਣ ਤੋਂ ਬਾਅਦ ਦਾ ਲੰਬੇ ਸਮੇਂ ਦਾ ਅਸਰ; ਆਦਿ) ਦਾ ਇੱਕ ਅਹਿਮ ਲੱਛਣ ਹੈ। ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਕਈ ਮਹੀਨਿਆਂ ਜਾਂ ਸਾਲਾਂ ਤੱਕ ਰਹਿਣ ਵਾਲੀ ਲੰਬੇ ਸਮੇਂ ਦੀ ਮਾਨਸਿਕ ਉਲਝਣ ਨਾਲ ਸਬੰਧਤ ਹੈ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨਾਲ ਇਹ ਗੱਲਾਂ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ", ਤਾਂ Id10214 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">"Confusion" means loss of awareness/orientation of person, time, and place. During the final illness, the person may have episodes when they do not recognize people, or they do not know where they are (in the hospital or at home); or they have no awareness of the time, time of day, month, etc. "Confusion" is sometimes associated with recurrent restlessness or agitated/panicked behavior without any obvious cause. It is not like being unconscious. In fact, there is no problem of loss of consciousness in this. "Confusion" is a key symptom of chronic illnesses that cause dementia (loss of memory) (such as Alzheimer's disease; long-term effect after having paralysis/stroke; etc.). This question pertains only to long-term mental confusion lasting for several months or years. Clarify these points with the respondent, and record the answer accordingly. If "No/Don't know/Refused to answer", go to Id10214.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. Retains raw English/Latin token(s) `Confusion` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. Punjabi oblique-case grammar error before postposition: `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨਾਲ'` -> `'ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨਾਲ'`. (BT note: Parenthetical English '(Confusion)' retained; minor grammar 'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨਾਲ' -> 'ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨਾਲ'.)

### M298. `question / Id10213_units / guidance_hint`
- **Item:** `question / Id10213_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The duration for which confusion was present is important for the diagnosis. The response to this question confirms the presence of long-term confusion, as sought from this question. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 60 months. If the response given was greater than 60 months, confirm the response, and enter “60”.If the respondent can’t recall the duration of mental confusion, prompt and record according to what is medically relevant to capture. If the mental confusion lasted:</span>
<span style="color:blue">● for less than 3 months - interviewer to enter 2 months;</span>
<span style="color:blue">● for at least 3 months – interviewer to enter 4 months.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਉਲਝਣ ਕਿੰਨੇ ਸਮੇਂ ਤੱਕ ਰਹੀ, ਇਹ ਜਾਂਚ ਲਈ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ ਲੰਬੇ ਸਮੇਂ ਦੀ ਉਲਝਣ ਦੀ ਮੌਜੂਦਗੀ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ ਇਸ ਸਵਾਲ ਤੋਂ ਪਤਾ ਲਗਾਉਣਾ ਹੈ। ਜਵਾਬ ਦੇ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਵਧੀਆ ਇਕਾਈ ਚੁਣੋ – ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0–30 ਦਿਨ ਜਾਂ 1–60 ਮਹੀਨਿਆਂ ਦੇ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ “60” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨੂੰ ਮਾਨਸਿਕ ਉਲਝਣ ਦਾ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਆ ਰਿਹਾ ਹੈ, ਤਾਂ ਸੰਕੇਤ ਦਿਓ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਜੋ ਢੁਕਵਾਂ ਹੈ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਮਾਨਸਿਕ ਉਲਝਣ:</span>
<span style="color:blue">● 3 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਰਹੀ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਮਹੀਨੇ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ 3 ਮਹੀਨਿਆਂ ਲਈ ਰਹੀ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਮਹੀਨੇ ਦਰਜ ਕਰੇ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">How long confusion lasted is important for diagnosis. The answer to this question confirms the presence of long-term confusion, as intended by this question. Select the best unit according to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A plausible answer is less than 60 months. If the given answer was more than 60 months, confirm the answer, and enter “60”. If the respondent cannot recall the duration of mental confusion, prompt and record according to what is medically appropriate. If mental confusion:</span>
<span style="color:blue">● Lasted less than 3 months - interviewer should enter 2 months;</span>
<span style="color:blue">● Lasted at least 3 months – interviewer should enter 4 months.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਉਲਝਣ ਕਿੰਨੇ ਸਮੇਂ ਤੱਕ ਰਹੀ, ਇਹ ਜਾਂਚ ਲਈ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ ਲੰਬੇ ਸਮੇਂ ਦੀ ਉਲਝਣ ਦੀ ਮੌਜੂਦਗੀ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ ਇਸ ਸਵਾਲ ਤੋਂ ਪਤਾ ਲਗਾਉਣਾ ਹੈ। ਜਵਾਬ ਦੇ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਵਧੀਆ ਇਕਾਈ ਚੁਣੋ – ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0–30 ਦਿਨ ਜਾਂ 1–60 ਮਹੀਨਿਆਂ ਦੇ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ “60” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਮਾਨਸਿਕ ਉਲਝਣ ਦਾ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਆ ਰਿਹਾ ਹੈ, ਤਾਂ ਸੰਕੇਤ ਦਿਓ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਜੋ ਢੁਕਵਾਂ ਹੈ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਮਾਨਸਿਕ ਉਲਝਣ:</span>
<span style="color:blue">● 3 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਰਹੀ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਮਹੀਨੇ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ 3 ਮਹੀਨਿਆਂ ਲਈ ਰਹੀ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਮਹੀਨੇ ਦਰਜ ਕਰੇ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">How long the confusion lasted is important for investigation/diagnosis. The answer to this question confirms the presence of long-term confusion, as is to be determined by this question. Choose the best unit according to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. The expected/plausible answer is less than 60 months. If the given answer was more than 60 months, confirm the answer, and enter “60”. If the respondent is unable to remember the duration of mental confusion, give cues/prompt and record according to what is medically appropriate. If mental confusion:</span>
<span style="color:blue">● lasted for less than 3 months - interviewer enter 2 months;</span>
<span style="color:blue">● lasted for at least 3 months – interviewer enter 4 months.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Punjabi oblique-case grammar error before postposition: `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨੂੰ'` -> `'ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ'`. (BT note: Minor grammar 'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨੂੰ' -> 'ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ'.)

### M299. `question / Id10214 / guidance_hint`
- **Item:** `question / Id10214 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Unconsciousness means the complete inability to arouse the individual with no movement except for breathing. The individual does not respond even to physical stimuli including pain. Death due to any illness is usually preceded by a period of loss of consciousness. This series of questions is oriented toward identifying loss of consciousness as an important specific factor associated with the illness leading to death, usually indicating involvement of the brain. Sometimes there is some hesitation or uncertainty about this question. There may be a local term to describe unconsciousness. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to probe. If "NO/DK/Ref", skip to Id10220.</span>`
- **Previous Text:** `<span style="color:blue">ਬੇਹੋਸ਼ੀ ਦਾ ਮਤਲਬ ਹੈ ਵਿਅਕਤੀ ਨੂੰ ਜਗਾਉਣ ਵਿੱਚ ਪੂਰੀ ਤਰ੍ਹਾਂ ਅਸਮਰੱਥ ਹੋਣਾ, ਜਿੱਥੇ ਸਾਹ ਲੈਣ ਤੋਂ ਇਲਾਵਾ ਕੋਈ ਹਰਕਤ ਨਹੀਂ ਹੁੰਦੀ। ਵਿਅਕਤੀ ਦਰਦ ਸਮੇਤ ਕਿਸੇ ਵੀ ਸਰੀਰਕ ਛੂਹ ਜਾਂ ਹਰਕਤ ਦਾ ਕੋਈ ਜਵਾਬ ਨਹੀਂ ਦਿੰਦਾ। ਕਿਸੇ ਵੀ ਬਿਮਾਰੀ ਕਾਰਨ ਮੌਤ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਆਮ ਤੌਰ 'ਤੇ ਕੁਝ ਸਮੇਂ ਲਈ ਬੇਹੋਸ਼ੀ ਛਾ ਜਾਂਦੀ ਹੈ। ਪ੍ਰਸ਼ਨਾਂ ਦੀ ਇਹ ਲੜੀ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣਨ ਵਾਲੀ ਬਿਮਾਰੀ ਨਾਲ ਜੁੜੇ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਕਾਰਕ ਵਜੋਂ ਬੇਹੋਸ਼ੀ ਦੀ ਪਛਾਣ ਕਰਨ ਲਈ ਹੈ, ਜੋ ਆਮ ਤੌਰ 'ਤੇ ਦਿਮਾਗ ਦੇ ਪ੍ਰਭਾਵਿਤ ਹੋਣ ਦਾ ਸੰਕੇਤ ਦਿੰਦੀ ਹੈ। ਕਦੇ-ਕਦੇ ਇਸ ਸਵਾਲ ਬਾਰੇ ਕੁਝ ਝਿਜਕ ਜਾਂ ਅਨਿਸ਼ਚਿਤਤਾ ਹੁੰਦੀ ਹੈ। ਬੇਹੋਸ਼ੀ ਦਾ ਵਰਣਨ ਕਰਨ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਅਨੁਵਾਦ ਕੀਤੇ ਰੂਪ ਵਿੱਚ ਸਥਾਨਕ ਸ਼ਬਦ ਸ਼ਾਮਲ ਹੈ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10220 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Unconsciousness means being completely unable to wake the person, where there is no movement other than breathing. The person does not respond to any physical touch or movement, including pain. Before death occurs from any illness, unconsciousness usually sets in for some period. This series of questions is intended to identify unconsciousness as an important factor associated with the illness causing death, usually indicating brain involvement. Occasionally there is some hesitation or uncertainty about this question. There may be a local term to describe unconsciousness. Ensure the local term is included in the translated version of the questionnaire, and use the local term for probing. If "No/Don't know/Refused to answer", go to Id10220.</span>`
- **Corrected Text:** `<span style="color:blue">ਬੇਹੋਸ਼ੀ ਦਾ ਮਤਲਬ ਹੈ ਵਿਅਕਤੀ ਨੂੰ ਜਗਾਉਣ ਵਿੱਚ ਪੂਰੀ ਤਰ੍ਹਾਂ ਅਸਮਰੱਥ ਹੋਣਾ, ਜਿੱਥੇ ਸਾਹ ਲੈਣ ਤੋਂ ਇਲਾਵਾ ਕੋਈ ਹਰਕਤ ਨਹੀਂ ਹੁੰਦੀ। ਵਿਅਕਤੀ ਦਰਦ ਸਮੇਤ ਕਿਸੇ ਵੀ ਸਰੀਰਕ ਛੂਹ ਜਾਂ ਹਰਕਤ ਦਾ ਕੋਈ ਜਵਾਬ ਨਹੀਂ ਦਿੰਦਾ। ਕਿਸੇ ਵੀ ਬਿਮਾਰੀ ਕਾਰਨ ਮੌਤ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਆਮ ਤੌਰ 'ਤੇ ਕੁਝ ਸਮੇਂ ਲਈ ਬੇਹੋਸ਼ੀ ਛਾ ਜਾਂਦੀ ਹੈ। ਪ੍ਰਸ਼ਨਾਂ ਦੀ ਇਹ ਲੜੀ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣਨ ਵਾਲੀ ਬਿਮਾਰੀ ਨਾਲ ਜੁੜੇ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਕਾਰਕ ਵਜੋਂ ਬੇਹੋਸ਼ੀ ਦੀ ਪਛਾਣ ਕਰਨ ਲਈ ਹੈ, ਜੋ ਆਮ ਤੌਰ 'ਤੇ ਦਿਮਾਗ ਦੇ ਪ੍ਰਭਾਵਿਤ ਹੋਣ ਦਾ ਸੰਕੇਤ ਦਿੰਦੀ ਹੈ। ਕਦੇ-ਕਦੇ ਇਸ ਸਵਾਲ ਬਾਰੇ ਕੁਝ ਝਿਜਕ ਜਾਂ ਅਨਿਸ਼ਚਿਤਤਾ ਹੁੰਦੀ ਹੈ। ਬੇਹੋਸ਼ੀ ਦਾ ਵਰਣਨ ਕਰਨ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਅਨੁਵਾਦ ਕੀਤੇ ਰੂਪ ਵਿੱਚ ਸਥਾਨਕ ਸ਼ਬਦ ਸ਼ਾਮਲ ਹੈ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10220 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Unconsciousness means being completely unable to wake the person, where there is no movement other than breathing. The person gives no response to any physical touch or movement, including pain. Before death from any illness, unconsciousness usually sets in for some period of time. This series of questions is to identify unconsciousness as an important factor associated with the illness causing death, which usually indicates brain involvement. Sometimes there is some hesitation or uncertainty about this question. There may be a local term to describe unconsciousness. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to inquire. If "No/Don't know/Refused to answer", go to Id10220.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M300. `question / Id10220 / guidance_hint`
- **Item:** `question / Id10220 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This question refers to convulsions that affect the whole body, i.e. both arms and both legs, with considerable jerking, and usually subsiding in unconsciousness. In other forms, convulsions affect only one or two limbs, or sometimes only affect the eyeballs/face/clenching or chattering of teeth etc. This question refers only to convulsions affecting the whole body, so clarify this aspect, and record the response accordingly. Convulsions are rapid twitching or jerking movements of parts of the limbs or sometimes entire limbs, which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements. Appearance of such fits is indicative of certain illnesses, including epilepsy, and other diseases which cause abnormal levels of chemicals in the blood which causes fits. If necessary, demonstrate the convulsive movements of limbs (and eyeballs), and record the response accordingly. If "NO/DK/Ref", skip to Id10223.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਉਨ੍ਹਾਂ ਦੌਰਿਆਂ (ਫਿੱਟਸ) ਬਾਰੇ ਹੈ ਜੋ ਪੂਰੇ ਸਰੀਰ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਦੇ ਹਨ, ਯਾਨੀ ਦੋਵੇਂ ਬਾਹਾਂ ਅਤੇ ਦੋਵੇਂ ਲੱਤਾਂ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਕਾਫ਼ੀ ਝਟਕੇ ਲੱਗਦੇ ਹਨ ਅਤੇ ਆਮ ਤੌਰ 'ਤੇ ਬੇਹੋਸ਼ੀ ਨਾਲ ਸ਼ਾਂਤ ਹੁੰਦੇ ਹਨ। ਹੋਰ ਰੂਪਾਂ ਵਿੱਚ, ਦੌਰੇ (ਫਿੱਟਸ) ਸਿਰਫ਼ ਇੱਕ ਜਾਂ ਦੋ ਅੰਗਾਂ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਦੇ ਹਨ, ਜਾਂ ਕਈ ਵਾਰ ਸਿਰਫ਼ ਅੱਖਾਂ ਦੀਆਂ ਪੁਤਲੀਆਂ/ਚਿਹਰੇ/ਦੰਦ ਭੀਚਣ ਜਾਂ ਦੰਦ ਵੱਜਣ ਆਦਿ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਦੇ ਹਨ। ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਪੂਰੇ ਸਰੀਰ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਨ ਵਾਲੇ ਦੌਰਿਆਂ (ਫਿੱਟਸ) ਬਾਰੇ ਹੈ, ਇਸ ਲਈ ਇਸ ਗੱਲ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਦੌਰੇ (ਫਿੱਟਸ) ਅੰਗਾਂ ਦੇ ਹਿੱਸਿਆਂ ਜਾਂ ਕਈ ਵਾਰ ਪੂਰੇ ਅੰਗਾਂ ਵਿੱਚ ਤੇਜ਼ੀ ਨਾਲ ਫੜਕਣ ਜਾਂ ਝਟਕੇ ਲੱਗਣ ਦੀਆਂ ਹਰਕਤਾਂ ਹੁੰਦੀਆਂ ਹਨ, ਜੋ ਅਕਸਰ ਬੇਹੋਸ਼ੀ ਨਾਲ ਸ਼ਾਂਤ ਹੁੰਦੀਆਂ ਹਨ। ਦੌਰਿਆਂ ਲਈ ਆਮ ਸ਼ਬਦ ਫਿੱਟਸ ਹੈ, ਅਤੇ ਅਜਿਹੀਆਂ ਹਰਕਤਾਂ ਲਈ ਅਕਸਰ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਵੀ ਹੁੰਦਾ ਹੈ। ਅਜਿਹੇ ਦੌਰੇ ਪੈਣਾ ਮਿਰਗੀ ਸਮੇਤ ਕੁਝ ਬਿਮਾਰੀਆਂ ਦਾ ਸੰਕੇਤ ਹੋ ਸਕਦਾ ਹੈ, ਅਤੇ ਹੋਰ ਬਿਮਾਰੀਆਂ ਜਿਨ੍ਹਾਂ ਕਾਰਨ ਖ਼ੂਨ ਵਿੱਚ ਰਸਾਇਣਾਂ ਦਾ ਪੱਧਰ ਅਸਧਾਰਨ ਹੋ ਜਾਂਦਾ ਹੈ ਜਿਸ ਨਾਲ ਦੌਰੇ ਪੈਂਦੇ ਹਨ। ਜੇਕਰ ਲੋੜ ਹੋਵੇ, ਤਾਂ ਅੰਗਾਂ (ਅਤੇ ਅੱਖਾਂ ਦੀਆਂ ਪੁਤਲੀਆਂ) ਦੀਆਂ ਝਟਕੇਦਾਰ ਹਰਕਤਾਂ ਕਰਕੇ ਦਿਖਾਓ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10223 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is about convulsions (fits) that affect the entire body, i.e. both arms and both legs, involving marked jerking and usually subsiding with unconsciousness. In other forms, convulsions (fits) affect only one or two limbs, or sometimes affect only the eyeballs/face/clenching teeth or chattering teeth, etc. This question is solely about convulsions (fits) affecting the entire body, so clarify this point, and record the answer accordingly. Convulsions (fits) are rapid twitching or jerking movements in parts of limbs or sometimes whole limbs, which often subside with unconsciousness. The common word for convulsions is fits, and there is often a local term for such movements as well. Having such fits may indicate certain diseases including epilepsy, and other diseases causing abnormal chemical levels in the blood leading to fits. If necessary, demonstrate jerking movements of limbs (and eyeballs), and record the answer accordingly. If "No/Don't know/Refused", go to Id10223.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਉਨ੍ਹਾਂ ਦੌਰਿਆਂ (ਫਿੱਟਸ) ਬਾਰੇ ਹੈ ਜੋ ਪੂਰੇ ਸਰੀਰ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਦੇ ਹਨ, ਯਾਨੀ ਦੋਵੇਂ ਬਾਹਾਂ ਅਤੇ ਦੋਵੇਂ ਲੱਤਾਂ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਕਾਫ਼ੀ ਝਟਕੇ ਲੱਗਦੇ ਹਨ ਅਤੇ ਆਮ ਤੌਰ 'ਤੇ ਵਿਅਕਤੀ ਦੇ ਬੇਹੋਸ਼ ਹੋਣ 'ਤੇ ਰੁਕ ਜਾਂਦੇ ਹਨ। ਹੋਰ ਰੂਪਾਂ ਵਿੱਚ, ਦੌਰੇ (ਫਿੱਟਸ) ਸਿਰਫ਼ ਇੱਕ ਜਾਂ ਦੋ ਅੰਗਾਂ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਦੇ ਹਨ, ਜਾਂ ਕਈ ਵਾਰ ਸਿਰਫ਼ ਅੱਖਾਂ ਦੀਆਂ ਪੁਤਲੀਆਂ/ਚਿਹਰੇ/ਦੰਦ ਭੀਚਣ ਜਾਂ ਦੰਦ ਵੱਜਣ ਆਦਿ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਦੇ ਹਨ। ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਪੂਰੇ ਸਰੀਰ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਨ ਵਾਲੇ ਦੌਰਿਆਂ (ਫਿੱਟਸ) ਬਾਰੇ ਹੈ, ਇਸ ਲਈ ਇਸ ਗੱਲ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਦੌਰੇ (ਫਿੱਟਸ) ਅੰਗਾਂ ਦੇ ਹਿੱਸਿਆਂ ਜਾਂ ਕਈ ਵਾਰ ਪੂਰੇ ਅੰਗਾਂ ਵਿੱਚ ਤੇਜ਼ੀ ਨਾਲ ਫੜਕਣ ਜਾਂ ਝਟਕੇ ਲੱਗਣ ਦੀਆਂ ਹਰਕਤਾਂ ਹੁੰਦੀਆਂ ਹਨ, ਜੋ ਅਕਸਰ ਵਿਅਕਤੀ ਦੇ ਬੇਹੋਸ਼ ਹੋਣ 'ਤੇ ਰੁਕ ਜਾਂਦੀਆਂ ਹਨ। ਦੌਰਿਆਂ ਲਈ ਆਮ ਸ਼ਬਦ ਫਿੱਟਸ ਹੈ, ਅਤੇ ਅਜਿਹੀਆਂ ਹਰਕਤਾਂ ਲਈ ਅਕਸਰ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਵੀ ਹੁੰਦਾ ਹੈ। ਅਜਿਹੇ ਦੌਰੇ ਪੈਣਾ ਮਿਰਗੀ ਸਮੇਤ ਕੁਝ ਬਿਮਾਰੀਆਂ ਦਾ ਸੰਕੇਤ ਹੋ ਸਕਦਾ ਹੈ, ਅਤੇ ਹੋਰ ਬਿਮਾਰੀਆਂ ਜਿਨ੍ਹਾਂ ਕਾਰਨ ਖ਼ੂਨ ਵਿੱਚ ਰਸਾਇਣਾਂ ਦਾ ਪੱਧਰ ਅਸਧਾਰਨ ਹੋ ਜਾਂਦਾ ਹੈ ਜਿਸ ਨਾਲ ਦੌਰੇ ਪੈਂਦੇ ਹਨ। ਜੇਕਰ ਲੋੜ ਹੋਵੇ, ਤਾਂ ਅੰਗਾਂ (ਅਤੇ ਅੱਖਾਂ ਦੀਆਂ ਪੁਤਲੀਆਂ) ਦੀਆਂ ਝਟਕੇਦਾਰ ਹਰਕਤਾਂ ਕਰਕੇ ਦਿਖਾਓ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10223 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is about seizures/convulsions (fits) that affect the whole body, i.e., both arms and both legs, in which there is considerable jerking and which usually stop when the person becomes unconscious. In other forms, seizures (fits) affect only one or two limbs, or sometimes affect only the eyeballs/pupils/face/clenching of teeth or chattering/grinding of teeth, etc. This question is only about seizures (fits) affecting the whole body, so clarify this point, and record the answer accordingly. Seizures (fits) are rapid twitching or jerking movements in parts of limbs or sometimes whole limbs, which often stop when the person becomes unconscious. The common word for seizures is fits, and there is often a local term for such movements as well. Having such seizures can be a sign of certain diseases including epilepsy, and other diseases that cause abnormal levels of chemicals in the blood leading to seizures. If needed, demonstrate the jerking movements of the limbs (and eyeballs/pupils), and record the answer accordingly. If "No/Don't know/Refused to answer", go to Id10223.</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinically ambiguous `'ਬੇਹੋਸ਼ੀ ਨਾਲ ਸ਼ਾਂਤ ਹੁੰਦੇ ਹਨ'` ('calm down with unconsciousness') + truncated `'Refused'` quote `'ਇਨਕਾਰ'` in skip clause. Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. (BT note: Check phrasing: 'ਬੇਹੋਸ਼ੀ ਨਾਲ ਸ਼ਾਂਤ ਹੁੰਦੇ ਹਨ' ('subside with unconsciousness') used twice — check against English ('often associated with unconsciousness' vs 'subsiding with unconsciousness').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M301. `question / Id10223 / guidance_hint`
- **Item:** `question / Id10223 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Explain to the respondent that urine problems refer to urinating a lot or not at all, and blood in the urine. This is a general question to identify if the deceased had any problems with urination. The key problems with urination that are related to specific causes of death are difficulty in passing urine, passing less or no urine for some period, increased frequency of urination, and passage of blood in the urine. Ask whether (s)he had any of these problems. If "NO/DK/Ref", skip to Id10230.</span>`
- **Previous Text:** `<span style="color:blue">ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਝਾਓ ਕਿ ਪਿਸ਼ਾਬ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ ਤੋਂ ਭਾਵ ਬਹੁਤ ਜ਼ਿਆਦਾ ਜਾਂ ਬਿਲਕੁਲ ਵੀ ਪਿਸ਼ਾਬ ਨਾ ਆਉਣਾ, ਅਤੇ ਪਿਸ਼ਾਬ ਵਿੱਚ ਖ਼ੂਨ ਆਉਣਾ ਹੈ। ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਇੱਕ ਆਮ ਸਵਾਲ ਹੈ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਪਿਸ਼ਾਬ ਕਰਨ ਵਿੱਚ ਕੋਈ ਸਮੱਸਿਆ ਸੀ। ਪਿਸ਼ਾਬ ਨਾਲ ਸੰਬੰਧਿਤ ਮੁੱਖ ਸਮੱਸਿਆਵਾਂ ਜੋ ਮੌਤ ਦੇ ਖ਼ਾਸ ਕਾਰਨਾਂ ਨਾਲ ਜੁੜੀਆਂ ਹੁੰਦੀਆਂ ਹਨ, ਉਹ ਹਨ ਪਿਸ਼ਾਬ ਕਰਨ ਵਿੱਚ ਮੁਸ਼ਕਲ, ਕੁਝ ਸਮੇਂ ਲਈ ਘੱਟ ਜਾਂ ਬਿਲਕੁਲ ਪਿਸ਼ਾਬ ਨਾ ਆਉਣਾ, ਵਾਰ-ਵਾਰ ਪਿਸ਼ਾਬ ਆਉਣਾ, ਅਤੇ ਪਿਸ਼ਾਬ ਵਿੱਚ ਖ਼ੂਨ ਆਉਣਾ। ਪੁੱਛੋ ਕਿ ਕੀ ਉਨ੍ਹਾਂ ਨੂੰ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਸਮੱਸਿਆ ਸੀ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10230 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Explain to the respondent that urinary problems mean passing excessive urine or no urine at all, and passing blood in the urine. This is a general question to find out whether the deceased person had any problem passing urine. Key urinary problems associated with specific causes of death are difficulty passing urine, passing little or no urine for some time, frequent urination, and passing blood in the urine. Ask whether they had any of these problems. If "No/Don't know/Refused", go to Id10230.</span>`
- **Corrected Text:** `<span style="color:blue">ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਮਝਾਓ ਕਿ ਪਿਸ਼ਾਬ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ ਤੋਂ ਭਾਵ ਬਹੁਤ ਜ਼ਿਆਦਾ ਜਾਂ ਬਿਲਕੁਲ ਵੀ ਪਿਸ਼ਾਬ ਨਾ ਆਉਣਾ, ਅਤੇ ਪਿਸ਼ਾਬ ਵਿੱਚ ਖ਼ੂਨ ਆਉਣਾ ਹੈ। ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਇੱਕ ਆਮ ਸਵਾਲ ਹੈ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਪਿਸ਼ਾਬ ਕਰਨ ਵਿੱਚ ਕੋਈ ਸਮੱਸਿਆ ਸੀ। ਪਿਸ਼ਾਬ ਨਾਲ ਸੰਬੰਧਿਤ ਮੁੱਖ ਸਮੱਸਿਆਵਾਂ ਜੋ ਮੌਤ ਦੇ ਖ਼ਾਸ ਕਾਰਨਾਂ ਨਾਲ ਜੁੜੀਆਂ ਹੁੰਦੀਆਂ ਹਨ, ਉਹ ਹਨ ਪਿਸ਼ਾਬ ਕਰਨ ਵਿੱਚ ਮੁਸ਼ਕਲ, ਕੁਝ ਸਮੇਂ ਲਈ ਘੱਟ ਜਾਂ ਬਿਲਕੁਲ ਪਿਸ਼ਾਬ ਨਾ ਆਉਣਾ, ਵਾਰ-ਵਾਰ ਪਿਸ਼ਾਬ ਆਉਣਾ, ਅਤੇ ਪਿਸ਼ਾਬ ਵਿੱਚ ਖ਼ੂਨ ਆਉਣਾ। ਪੁੱਛੋ ਕਿ ਕੀ ਉਨ੍ਹਾਂ ਨੂੰ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕੋਈ ਸਮੱਸਿਆ ਸੀ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10230 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Explain to the respondent that urine problems mean passing too much urine or no urine at all, and passing blood in the urine. This is a general question to find out whether the deceased person had any problem passing urine. The main problems related to urine that are associated with specific causes of death are difficulty in passing urine, passing little or no urine for some time, frequent urination, and passing blood in the urine. Ask whether they had any of these problems. If "No/Don't know/Refused to answer", go to Id10230.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M302. `question / Id10224 / guidance_hint`
- **Item:** `question / Id10224 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This means the deceased stopped urinating. We ask this question because stoppage of urination for over a day or two prior to death can be due to disorder or failure of the kidney. Less commonly, it may be a symptom of obstruction to the canal that carries urine from the bladder out of the body, but this is accompanied by severe abdominal pain. In kidney disease, usually there is a considerable period of illness prior to the development of stoppage of urination. Clarify what is meant by stoppage of urine, and record the response as told. NOTE: It is possible that an individual both urinated more often than usual AND stopped urinating; both conditions could exist at different times during the illness that led to death.</span>`
- **Previous Text:** `<span style="color:blue">ਇਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਪਿਸ਼ਾਬ ਆਉਣਾ ਬੰਦ ਹੋ ਗਿਆ ਸੀ। ਅਸੀਂ ਇਹ ਸਵਾਲ ਇਸ ਲਈ ਪੁੱਛਦੇ ਹਾਂ ਕਿਉਂਕਿ ਮੌਤ ਤੋਂ ਇੱਕ ਜਾਂ ਦੋ ਦਿਨ ਪਹਿਲਾਂ ਪਿਸ਼ਾਬ ਦਾ ਬੰਦ ਹੋਣਾ ਗੁਰਦੇ ਦੀ ਖ਼ਰਾਬੀ ਜਾਂ ਫੇਲ੍ਹ ਹੋਣ ਕਾਰਨ ਹੋ ਸਕਦਾ ਹੈ। ਕਦੇ-ਕਦਾਈਂ, ਇਹ ਉਸ ਨਾਲੀ ਵਿੱਚ ਰੁਕਾਵਟ ਦਾ ਲੱਛਣ ਵੀ ਹੋ ਸਕਦਾ ਹੈ ਜੋ ਮਸਾਨੇ ਤੋਂ ਪਿਸ਼ਾਬ ਨੂੰ ਸਰੀਰ ਤੋਂ ਬਾਹਰ ਲੈ ਕੇ ਜਾਂਦੀ ਹੈ, ਪਰ ਇਸਦੇ ਨਾਲ ਪੇਟ ਵਿੱਚ ਤੇਜ਼ ਦਰਦ ਹੁੰਦਾ ਹੈ। ਗੁਰਦੇ ਦੀ ਬਿਮਾਰੀ ਵਿੱਚ, ਆਮ ਤੌਰ 'ਤੇ ਪਿਸ਼ਾਬ ਬੰਦ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਲੰਬੇ ਸਮੇਂ ਦੀ ਬਿਮਾਰੀ ਹੁੰਦੀ ਹੈ। ਇਹ ਸਪੱਸ਼ਟ ਕਰੋ ਕਿ ਪਿਸ਼ਾਬ ਬੰਦ ਹੋਣ ਤੋਂ ਕੀ ਭਾਵ ਹੈ, ਅਤੇ ਜਿਵੇਂ ਦੱਸਿਆ ਗਿਆ ਹੈ ਉਸੇ ਤਰ੍ਹਾਂ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਨੋਟ: ਇਹ ਸੰਭਵ ਹੈ ਕਿ ਕਿਸੇ ਵਿਅਕਤੀ ਨੂੰ ਆਮ ਨਾਲੋਂ ਜ਼ਿਆਦਾ ਵਾਰ ਪਿਸ਼ਾਬ ਆਇਆ ਹੋਵੇ ਅਤੇ ਪਿਸ਼ਾਬ ਬੰਦ ਵੀ ਹੋ ਗਿਆ ਹੋਵੇ; ਮੌਤ ਦਾ ਕਾਰਨ ਬਣਨ ਵਾਲੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਵੱਖ-ਵੱਖ ਸਮਿਆਂ 'ਤੇ ਇਹ ਦੋਵੇਂ ਸਥਿਤੀਆਂ ਮੌਜੂਦ ਹੋ ਸਕਦੀਆਂ ਹਨ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This means that the deceased person stopped passing urine. We ask this question because stopping urination one or two days before death may be due to kidney damage or failure. Occasionally, this may also be a sign of obstruction in the tube that carries urine from the bladder out of the body, however this is accompanied by severe pain in the abdomen. In kidney disease, there is usually a prolonged illness prior to urination stopping. Clarify what is meant by stopping urination, and record the answer just as stated. Note: It is possible that a person passed urine more frequently than usual and also stopped passing urine; both these conditions may be present at different times during the illness causing death.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਪਿਸ਼ਾਬ ਆਉਣਾ ਬੰਦ ਹੋ ਗਿਆ ਸੀ। ਅਸੀਂ ਇਹ ਸਵਾਲ ਇਸ ਲਈ ਪੁੱਛਦੇ ਹਾਂ ਕਿਉਂਕਿ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਇੱਕ ਜਾਂ ਦੋ ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ ਪਿਸ਼ਾਬ ਦਾ ਬੰਦ ਹੋਣਾ ਗੁਰਦੇ ਦੀ ਖ਼ਰਾਬੀ ਜਾਂ ਫੇਲ੍ਹ ਹੋਣ ਕਾਰਨ ਹੋ ਸਕਦਾ ਹੈ। ਕਦੇ-ਕਦਾਈਂ, ਇਹ ਉਸ ਨਾਲੀ ਵਿੱਚ ਰੁਕਾਵਟ ਦਾ ਲੱਛਣ ਵੀ ਹੋ ਸਕਦਾ ਹੈ ਜੋ ਮਸਾਨੇ ਤੋਂ ਪਿਸ਼ਾਬ ਨੂੰ ਸਰੀਰ ਤੋਂ ਬਾਹਰ ਲੈ ਕੇ ਜਾਂਦੀ ਹੈ, ਪਰ ਇਸਦੇ ਨਾਲ ਪੇਟ ਵਿੱਚ ਤੇਜ਼ ਦਰਦ ਹੁੰਦਾ ਹੈ। ਗੁਰਦੇ ਦੀ ਬਿਮਾਰੀ ਵਿੱਚ, ਆਮ ਤੌਰ 'ਤੇ ਪਿਸ਼ਾਬ ਬੰਦ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਲੰਬੇ ਸਮੇਂ ਦੀ ਬਿਮਾਰੀ ਹੁੰਦੀ ਹੈ। ਇਹ ਸਪੱਸ਼ਟ ਕਰੋ ਕਿ ਪਿਸ਼ਾਬ ਬੰਦ ਹੋਣ ਤੋਂ ਕੀ ਭਾਵ ਹੈ, ਅਤੇ ਜਿਵੇਂ ਦੱਸਿਆ ਗਿਆ ਹੈ ਉਸੇ ਤਰ੍ਹਾਂ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਨੋਟ: ਇਹ ਸੰਭਵ ਹੈ ਕਿ ਕਿਸੇ ਵਿਅਕਤੀ ਨੂੰ ਆਮ ਨਾਲੋਂ ਜ਼ਿਆਦਾ ਵਾਰ ਪਿਸ਼ਾਬ ਆਇਆ ਹੋਵੇ ਅਤੇ ਪਿਸ਼ਾਬ ਬੰਦ ਵੀ ਹੋ ਗਿਆ ਹੋਵੇ; ਮੌਤ ਦਾ ਕਾਰਨ ਬਣਨ ਵਾਲੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਵੱਖ-ਵੱਖ ਸਮਿਆਂ 'ਤੇ ਇਹ ਦੋਵੇਂ ਸਥਿਤੀਆਂ ਮੌਜੂਦ ਹੋ ਸਕਦੀਆਂ ਹਨ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This means that the deceased person had stopped passing urine. We ask this question because stopping of urine for more than one or two days before death may be due to kidney impairment or failure. Occasionally, it can also be a sign of obstruction in the tube that carries urine from the bladder out of the body, but this is accompanied by severe abdominal pain. In kidney disease, there is usually a chronic illness prior to urine stopping. Clarify what is meant by urine stopping, and record the answer as reported. Note: it is possible that a person may have passed urine more frequently than usual and also had urine stop; both of these conditions can be present at different times during the illness causing death.</span>`
- **Clinical / Verbal Autopsy Rationale:** Dropped `'over'` duration qualifier: `'ਮੌਤ ਤੋਂ ਇੱਕ ਜਾਂ ਦੋ ਦਿਨ ਪਹਿਲਾਂ'` says 'one or two days before death' instead of `'ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਇੱਕ ਜਾਂ ਦੋ ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ'` ('for over a day or two prior to death'). (BT note: Check threshold: 'ਮੌਤ ਤੋਂ ਇੱਕ ਜਾਂ ਦੋ ਦਿਨ ਪਹਿਲਾਂ' says 'one or two days before death' (vs 'for more than one or two days before death').)

### M303. `question / Id10227 / guidance_hint`
- **Item:** `question / Id10227 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Disorders of the skin are sometimes observed during the illness preceding death. These could have been in the form of sores or ulcers, or blisters, or infected or “septic” wounds, and could be associated with chronic ill health. In adolescents and adults, they may initially appear as blisters or raised patches of skin with fluid in them. In adults/elderly, there may be pressure sores on the back as a result of a long-standing bed ridden state. Clarify these points with the respondent, and record the response accordingly. There may be local terms to describe it. Ensure that the local terms are included in the translated version of the questionnaire, and use the local terms to probe. If "NO/DK/Ref", skip to Id10233.</span>`
- **Previous Text:** `<span style="color:blue">ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਦੇ-ਕਦੇ ਚਮੜੀ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ ਦੇਖੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਇਹ ਛਾਲਿਆਂ ਜਾਂ ਫ਼ੋੜਿਆਂ, ਜਾਂ ਪਾਣੀ ਵਾਲੇ ਛਾਲਿਆਂ, ਜਾਂ ਪਾਕ ਵਾਲੇ/ਇਨਫੈਕਸ਼ਨ ਵਾਲੇ ਜ਼ਖ਼ਮਾਂ ਦੇ ਰੂਪ ਵਿੱਚ ਹੋ ਸਕਦੀਆਂ ਹਨ, ਅਤੇ ਲੰਬੇ ਸਮੇਂ ਦੀ ਬਿਮਾਰੀ ਨਾਲ ਜੁੜੀਆਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਕਿਸ਼ੋਰਾਂ ਅਤੇ ਬਾਲਗਾਂ ਵਿੱਚ, ਇਹ ਸ਼ੁਰੂ ਵਿੱਚ ਪਾਣੀ ਭਰੇ ਛਾਲਿਆਂ ਜਾਂ ਚਮੜੀ ਦੇ ਉਭਰੇ ਹੋਏ ਧੱਬਿਆਂ ਵਜੋਂ ਦਿਖਾਈ ਦੇ ਸਕਦੇ ਹਨ। ਬਾਲਗਾਂ/ਬਜ਼ੁਰਗਾਂ ਵਿੱਚ, ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਮੰਜੇ 'ਤੇ ਪਏ ਰਹਿਣ ਦੇ ਕਾਰਨ ਪਿੱਠ 'ਤੇ ਬੈੱਡ ਸੋਰ (ਦਬਾਅ ਵਾਲੇ ਜ਼ਖ਼ਮ) ਹੋ ਸਕਦੇ ਹਨ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨਾਲ ਇਹਨਾਂ ਨੁਕਤਿਆਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਇਸਦਾ ਵਰਣਨ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦੇ ਹਨ। ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਸਥਾਨਕ ਸ਼ਬਦ ਸ਼ਾਮਲ ਹਨ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦਾਂ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ", ਤਾਂ Id10233 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Skin problems are occasionally observed during the illness prior to death. These may be in the form of ulcers or boils/sores, or fluid-filled blisters, or pus-filled/infected wounds, and may be associated with long-term illness. In adolescents and adults, these may initially appear as water-filled blisters or raised skin patches/rashes. In adults/elderly people, due to lying bedridden for a prolonged time, bedsores (pressure sores) may develop on the back. Clarify these points with the respondent, and record the answer accordingly. There may be local terms to describe this. Ensure local terms are included in the questionnaire, and use local terms for probing. If "No/Don't know/Refused to answer", go to Id10233.</span>`
- **Corrected Text:** `<span style="color:blue">ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਦੇ-ਕਦੇ ਚਮੜੀ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ ਦੇਖੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਇਹ ਛਾਲਿਆਂ ਜਾਂ ਫ਼ੋੜਿਆਂ, ਜਾਂ ਪਾਣੀ ਵਾਲੇ ਛਾਲਿਆਂ, ਜਾਂ ਪਾਕ ਵਾਲੇ/ਇਨਫੈਕਸ਼ਨ ਵਾਲੇ ਜ਼ਖ਼ਮਾਂ ਦੇ ਰੂਪ ਵਿੱਚ ਹੋ ਸਕਦੀਆਂ ਹਨ, ਅਤੇ ਲੰਬੇ ਸਮੇਂ ਦੀ ਬਿਮਾਰੀ ਨਾਲ ਜੁੜੀਆਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਕਿਸ਼ੋਰਾਂ ਅਤੇ ਬਾਲਗਾਂ ਵਿੱਚ, ਇਹ ਸ਼ੁਰੂ ਵਿੱਚ ਪਾਣੀ ਭਰੇ ਛਾਲਿਆਂ ਜਾਂ ਚਮੜੀ ਦੇ ਉਭਰੇ ਹੋਏ ਧੱਬਿਆਂ ਵਜੋਂ ਦਿਖਾਈ ਦੇ ਸਕਦੇ ਹਨ। ਬਾਲਗਾਂ/ਬਜ਼ੁਰਗਾਂ ਵਿੱਚ, ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਮੰਜੇ 'ਤੇ ਪਏ ਰਹਿਣ ਦੇ ਕਾਰਨ ਪਿੱਠ 'ਤੇ ਬੈੱਡ ਸੋਰ (ਦਬਾਅ ਵਾਲੇ ਜ਼ਖ਼ਮ) ਹੋ ਸਕਦੇ ਹਨ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨਾਲ ਇਹਨਾਂ ਨੁਕਤਿਆਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਇਸਦਾ ਵਰਣਨ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦੇ ਹਨ। ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਪ੍ਰਸ਼ਨਾਵਲੀ ਵਿੱਚ ਸਥਾਨਕ ਸ਼ਬਦ ਸ਼ਾਮਲ ਹਨ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦਾਂ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ", ਤਾਂ Id10233 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Skin problems are sometimes observed during the illness before death. These may be in the form of blisters/ulcers or boils, or water-filled blisters, or pus-filled/infected wounds/sores, and may be associated with a long-term illness. In adolescents and adults, these may initially appear as water-filled blisters or raised patches/spots on the skin. In adults/elderly, bed sores (pressure sores) may occur on the back due to lying in bed for a long time. Clarify these points with the respondent, and record the answer accordingly. There may be local terms to describe this. Ensure that local terms are included in the questionnaire, and use local terms for inquiry. If "No/Don't know/Refused to answer", go to Id10233.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M304. `question / Id10230 / guidance_hint`
- **Item:** `question / Id10230 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">In certain conditions, particularly among the elderly and in diabetics, chronic, non healing ulcers appear on the foot. These ulcers are prone to becoming septic (see next question), and often keep enlarging in size, with poor chances of healing. Presence of such ulcers is a vital clue in the diagnosis of these conditions. This has considerable significance in the case of individuals with diabetes. If "NO/DK/Ref", skip to Id10227. </span>`
- **Previous Text:** `<span style="color:blue">ਕੁਝ ਖ਼ਾਸ ਹਾਲਤਾਂ ਵਿੱਚ, ਖ਼ਾਸ ਕਰਕੇ ਬਜ਼ੁਰਗਾਂ ਅਤੇ ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਦੇ ਮਰੀਜ਼ਾਂ ਵਿੱਚ, ਪੈਰ 'ਤੇ ਪੁਰਾਣੇ, ਨਾ ਠੀਕ ਹੋਣ ਵਾਲੇ ਜ਼ਖ਼ਮ (ਛਾਲੇ) ਹੋ ਜਾਂਦੇ ਹਨ। ਇਹਨਾਂ ਜ਼ਖ਼ਮਾਂ (ਛਾਲਿਆਂ) ਵਿੱਚ ਇਨਫੈਕਸ਼ਨ (ਸੈਪਟਿਕ) ਹੋਣ ਦਾ ਖ਼ਤਰਾ ਜ਼ਿਆਦਾ ਹੁੰਦਾ ਹੈ (ਅਗਲਾ ਸਵਾਲ ਦੇਖੋ), ਅਤੇ ਅਕਸਰ ਇਹਨਾਂ ਦਾ ਆਕਾਰ ਵਧਦਾ ਰਹਿੰਦਾ ਹੈ ਅਤੇ ਠੀਕ ਹੋਣ ਦੀ ਸੰਭਾਵਨਾ ਬਹੁਤ ਘੱਟ ਹੁੰਦੀ ਹੈ। ਅਜਿਹੇ ਜ਼ਖ਼ਮਾਂ (ਛਾਲਿਆਂ) ਦੀ ਮੌਜੂਦਗੀ ਇਹਨਾਂ ਬਿਮਾਰੀਆਂ ਦੀ ਪਛਾਣ ਲਈ ਇੱਕ ਅਹਿਮ ਸੰਕੇਤ ਹੈ। ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਤੋਂ ਪੀੜਤ ਵਿਅਕਤੀਆਂ ਦੇ ਮਾਮਲੇ ਵਿੱਚ ਇਸਦੀ ਬਹੁਤ ਜ਼ਿਆਦਾ ਅਹਿਮੀਅਤ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10227 'ਤੇ ਜਾਓ। </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In certain specific conditions, especially in elderly people and patients with sugar (diabetes), chronic, non-healing sores/wounds (ulcers) develop on the foot. These sores (ulcers) carry a high risk of getting infected (septic) (see next question), and often their size keeps increasing with very little chance of healing. The presence of such sores (ulcers) is an important clue for identifying these diseases. In the case of persons suffering from sugar (diabetes) this carries great significance. If "No/Don't know/Refused to answer", go to Id10227. </span>`
- **Corrected Text:** `<span style="color:blue">ਕੁਝ ਖ਼ਾਸ ਹਾਲਤਾਂ ਵਿੱਚ, ਖ਼ਾਸ ਕਰਕੇ ਬਜ਼ੁਰਗਾਂ ਅਤੇ ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਦੇ ਮਰੀਜ਼ਾਂ ਵਿੱਚ, ਪੈਰ 'ਤੇ ਪੁਰਾਣੇ, ਨਾ ਠੀਕ ਹੋਣ ਵਾਲੇ ਜ਼ਖ਼ਮ (ਛਾਲੇ) ਹੋ ਜਾਂਦੇ ਹਨ। ਇਹਨਾਂ ਜ਼ਖ਼ਮਾਂ (ਛਾਲਿਆਂ) ਵਿੱਚ ਇਨਫੈਕਸ਼ਨ (ਸੈਪਟਿਕ) ਹੋਣ ਦਾ ਖ਼ਤਰਾ ਜ਼ਿਆਦਾ ਹੁੰਦਾ ਹੈ (ਅਗਲਾ ਸਵਾਲ ਦੇਖੋ), ਅਤੇ ਅਕਸਰ ਇਹਨਾਂ ਦਾ ਆਕਾਰ ਵਧਦਾ ਰਹਿੰਦਾ ਹੈ ਅਤੇ ਠੀਕ ਹੋਣ ਦੀ ਸੰਭਾਵਨਾ ਬਹੁਤ ਘੱਟ ਹੁੰਦੀ ਹੈ। ਅਜਿਹੇ ਜ਼ਖ਼ਮਾਂ (ਛਾਲਿਆਂ) ਦੀ ਮੌਜੂਦਗੀ ਇਹਨਾਂ ਬਿਮਾਰੀਆਂ ਦੀ ਪਛਾਣ ਲਈ ਇੱਕ ਅਹਿਮ ਸੰਕੇਤ ਹੈ। ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਤੋਂ ਪੀੜਤ ਵਿਅਕਤੀਆਂ ਦੇ ਮਾਮਲੇ ਵਿੱਚ ਇਸਦੀ ਬਹੁਤ ਜ਼ਿਆਦਾ ਅਹਿਮੀਅਤ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10227 'ਤੇ ਜਾਓ। </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In certain conditions, especially in the elderly and patients with diabetes (diabetes mellitus), chronic, non-healing wounds/sores (ulcers/blisters) develop on the foot. These wounds (ulcers) have a high risk of getting infected (septic) (see next question), and often their size keeps increasing and there is very little chance of healing. The presence of such wounds (ulcers) is an important clue for identifying these diseases. In the case of persons suffering from diabetes (diabetes mellitus), this has great importance. If "No/Don't know/Refused to answer", go to Id10227. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M305. `question / Id10233 / guidance_hint`
- **Item:** `question / Id10233 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">"Rash" is a skin abnormality that is not a cut or bruise. It usually appears as a collection of red spots on the skin, or sometimes as a red blotch or a patch on the skin. It is sometimes associated with irritation, itching or pain. There may be a local term to describe skin rash. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to probe. For Adult if "NO/DK/Ref", skip to Id10237. For Children if "NO/DK/Ref", skip to Id10238.</span>`
- **Previous Text:** `<span style="color:blue">"ਦਾਣੇ (ਧੱਫੜ)" ਚਮੜੀ ਦੀ ਉਹ ਖ਼ਰਾਬੀ ਹੈ ਜੋ ਕੋਈ ਚੀਰਾ ਜਾਂ ਸੱਟ/ਨੀਲ ਨਹੀਂ ਹੁੰਦੀ। ਇਹ ਆਮ ਤੌਰ 'ਤੇ ਚਮੜੀ 'ਤੇ ਲਾਲ ਨਿਸ਼ਾਨਾਂ ਜਾਂ ਦਾਣਿਆਂ ਦੇ ਰੂਪ ਵਿੱਚ, ਜਾਂ ਕਈ ਵਾਰ ਚਮੜੀ 'ਤੇ ਲਾਲ ਧੱਬੇ ਜਾਂ ਚਟਾਕ ਵਜੋਂ ਦਿਖਾਈ ਦਿੰਦੀ ਹੈ। ਇਹ ਕਈ ਵਾਰ ਜਲਣ, ਖਾਰਸ਼ ਜਾਂ ਦਰਦ ਨਾਲ ਜੁੜੀ ਹੁੰਦੀ ਹੈ। ਚਮੜੀ ਦੇ ਦਾਣਿਆਂ (ਧੱਫੜਾਂ) ਨੂੰ ਦਰਸਾਉਣ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਅਨੁਵਾਦ ਕੀਤੇ ਰੂਪ ਵਿੱਚ ਸਥਾਨਕ ਸ਼ਬਦ ਸ਼ਾਮਲ ਹੋਵੇ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਬਾਲਗਾਂ ਲਈ ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10237 'ਤੇ ਜਾਓ। ਬੱਚਿਆਂ ਲਈ ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10238 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">"Rash (eruptions)" is a skin lesion that is not a cut or injury/bruise. It usually appears in the form of red marks or pimples/spots on the skin, or sometimes as a red patch or blotch on the skin. It is sometimes associated with burning, itching, or pain. There may be a local term to denote skin rash. Ensure the local term is included in the translated version of the questionnaire, and use the local term for probing. For adults if "No/Don't know/Refused to answer", go to Id10237. For children if "No/Don't know/Refused to answer", go to Id10238.</span>`
- **Corrected Text:** `<span style="color:blue">"ਦਾਣੇ (ਧੱਫੜ)" ਚਮੜੀ ਦੀ ਉਹ ਖ਼ਰਾਬੀ ਹੈ ਜੋ ਕੋਈ ਚੀਰਾ ਜਾਂ ਸੱਟ/ਨੀਲ ਨਹੀਂ ਹੁੰਦੀ। ਇਹ ਆਮ ਤੌਰ 'ਤੇ ਚਮੜੀ 'ਤੇ ਲਾਲ ਨਿਸ਼ਾਨਾਂ ਜਾਂ ਦਾਣਿਆਂ ਦੇ ਰੂਪ ਵਿੱਚ, ਜਾਂ ਕਈ ਵਾਰ ਚਮੜੀ 'ਤੇ ਲਾਲ ਧੱਬੇ ਜਾਂ ਚਟਾਕ ਵਜੋਂ ਦਿਖਾਈ ਦਿੰਦੀ ਹੈ। ਇਹ ਕਈ ਵਾਰ ਜਲਣ, ਖਾਰਸ਼ ਜਾਂ ਦਰਦ ਨਾਲ ਜੁੜੀ ਹੁੰਦੀ ਹੈ। ਚਮੜੀ ਦੇ ਦਾਣਿਆਂ (ਧੱਫੜਾਂ) ਨੂੰ ਦਰਸਾਉਣ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਅਨੁਵਾਦ ਕੀਤੇ ਰੂਪ ਵਿੱਚ ਸਥਾਨਕ ਸ਼ਬਦ ਸ਼ਾਮਲ ਹੋਵੇ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਬਾਲਗਾਂ ਲਈ ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10237 'ਤੇ ਜਾਓ। ਬੱਚਿਆਂ ਲਈ ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10238 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">"Pimples/spots (rash)" is a skin abnormality/lesion that is not a cut or an injury/bruise. It usually appears in the form of red marks or spots/pimples on the skin, or sometimes as red patches or blotches on the skin. It is sometimes associated with burning, itching, or pain. There may be a local term to denote skin spots (rash). Ensure that the local term is included in the translated version of the questionnaire, and use the local term to inquire. For adults, if "No/Don't know/Refused to answer", go to Id10237. For children, if "No/Don't know/Refused to answer", go to Id10238.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M306. `question / Id10243 / guidance_hint`
- **Item:** `question / Id10243 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Certain diseases are characteristically associated with rapid weight loss preceding death, which could be described as “becoming very thin and weak”, “developing sunken cheeks”, “clothes / belt becoming loose” etc. Weight loss of over 10% within 3 months or so is an important sign. Clarify these aspects with the respondent to confirm or exclude weight loss, and record the response accordingly. Irrespective of whether the response is "YES/NO/DK/Ref", the next question should be asked.</span>`
- **Previous Text:** `<span style="color:blue">ਕੁਝ ਬਿਮਾਰੀਆਂ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਤੇਜ਼ੀ ਨਾਲ ਭਾਰ ਘਟਣ ਨਾਲ ਜੁੜੀਆਂ ਹੁੰਦੀਆਂ ਹਨ, ਜਿਸ ਨੂੰ "ਬਹੁਤ ਪਤਲੇ ਅਤੇ ਕਮਜ਼ੋਰ ਹੋ ਜਾਣਾ", "ਗੱਲ੍ਹਾਂ ਅੰਦਰ ਧਸ ਜਾਣਾ", "ਕੱਪੜੇ / ਬੈਲਟ ਢਿੱਲੇ ਹੋ ਜਾਣਾ" ਆਦਿ ਵਜੋਂ ਦੱਸਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਲਗਭਗ 3 ਮਹੀਨਿਆਂ ਦੇ ਅੰਦਰ 10% ਤੋਂ ਵੱਧ ਭਾਰ ਘਟਣਾ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਸੰਕੇਤ ਹੈ। ਭਾਰ ਘਟਣ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਜਾਂ ਨਕਾਰਨ ਲਈ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨਾਲ ਇਹਨਾਂ ਪਹਿਲੂਆਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਭਾਵੇਂ ਜਵਾਬ "ਹਾਂ/ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੋਵੇ, ਅਗਲਾ ਸਵਾਲ ਪੁੱਛਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Certain diseases are specifically associated with rapid weight loss prior to death, which may be described as "becoming very thin and weak", "cheeks sinking inward", "clothes / belt becoming loose", etc. Weight loss of more than 10% within about 3 months is an important sign. Clarify these aspects with the respondent to confirm or rule out weight loss, and record the answer accordingly. Whether the answer is "Yes/No/Don't know/Refused to answer", the next question must be asked.</span>`
- **Corrected Text:** `<span style="color:blue">ਕੁਝ ਬਿਮਾਰੀਆਂ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਤੇਜ਼ੀ ਨਾਲ ਭਾਰ ਘਟਣ ਨਾਲ ਜੁੜੀਆਂ ਹੁੰਦੀਆਂ ਹਨ, ਜਿਸ ਨੂੰ "ਬਹੁਤ ਪਤਲੇ ਅਤੇ ਕਮਜ਼ੋਰ ਹੋ ਜਾਣਾ", "ਗੱਲ੍ਹਾਂ ਅੰਦਰ ਧਸ ਜਾਣਾ", "ਕੱਪੜੇ / ਬੈਲਟ ਢਿੱਲੇ ਹੋ ਜਾਣਾ" ਆਦਿ ਵਜੋਂ ਦੱਸਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਲਗਭਗ 3 ਮਹੀਨਿਆਂ ਦੇ ਅੰਦਰ 10% ਤੋਂ ਵੱਧ ਭਾਰ ਘਟਣਾ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਸੰਕੇਤ ਹੈ। ਭਾਰ ਘਟਣ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਜਾਂ ਨਕਾਰਨ ਲਈ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨਾਲ ਇਹਨਾਂ ਪਹਿਲੂਆਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਭਾਵੇਂ ਜਵਾਬ "ਹਾਂ/ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੋਵੇ, ਅਗਲਾ ਸਵਾਲ ਪੁੱਛਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Certain diseases are specifically associated with rapid weight loss before death, which may be described as "becoming very thin and weak", "cheeks sinking inward", "clothes / belt becoming loose", etc. Losing more than 10% of weight within about 3 months is a significant sign. Clarify these aspects with the respondent to confirm or rule out weight loss, and record the answer accordingly. Regardless of whether the answer is "Yes/No/Don't know/Refused to answer", the next question must be asked.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M307. `question / Id10247 / guidance_hint`
- **Item:** `question / Id10247 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Puffiness or swelling in the face is observed when there is accumulation of fluid (or water) particularly in the spaces / bags around the eyes, and other parts. Clarify with the respondent that puffiness of the face can include puffiness of the eye. This accumulation of fluid is an important diagnostic sign, particularly of kidney disease, but also in some hormonal disorders. It can be observed and recalled by respondents, if prominent. Such facial puffiness may be present with or without any fluid accumulation on other parts of the body such as the ankles or feet, as asked in a later question. If "NO/DK/Ref", skip to Id10249.</span>`
- **Previous Text:** `<span style="color:blue">ਚਿਹਰੇ 'ਤੇ ਭਾਰੀਪਨ ਜਾਂ ਸੋਜ ਉਦੋਂ ਦੇਖੀ ਜਾਂਦੀ ਹੈ ਜਦੋਂ ਖ਼ਾਸ ਕਰਕੇ ਅੱਖਾਂ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਅਤੇ ਹੋਰ ਹਿੱਸਿਆਂ ਵਿੱਚ ਤਰਲ (ਜਾਂ ਪਾਣੀ) ਭਰ ਜਾਂਦਾ ਹੈ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ ਕਿ ਚਿਹਰੇ ਦੀ ਸੋਜ ਵਿੱਚ ਸਿਰਫ਼ ਅੱਖਾਂ ਦੀ ਸੋਜ ਵੀ ਸ਼ਾਮਲ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਪਾਣੀ ਭਰਨਾ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ, ਖ਼ਾਸ ਕਰਕੇ ਗੁਰਦੇ ਦੀ ਬਿਮਾਰੀ ਦਾ, ਪਰ ਕੁਝ ਹਾਰਮੋਨਲ ਸਮੱਸਿਆਵਾਂ ਵਿੱਚ ਵੀ। ਜੇਕਰ ਇਹ ਸਾਫ਼ ਦਿਖਾਈ ਦਿੰਦੀ ਸੀ ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਦੁਆਰਾ ਯਾਦ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ। ਚਿਹਰੇ ਦੀ ਅਜਿਹੀ ਸੋਜ ਸਰੀਰ ਦੇ ਹੋਰ ਹਿੱਸਿਆਂ ਜਿਵੇਂ ਕਿ ਗਿੱਟਿਆਂ ਜਾਂ ਪੈਰਾਂ 'ਤੇ ਪਾਣੀ ਭਰਨ ਦੇ ਨਾਲ ਜਾਂ ਬਿਨਾਂ ਵੀ ਹੋ ਸਕਦੀ ਹੈ, ਜਿਵੇਂ ਕਿ ਅਗਲੇ ਸਵਾਲ ਵਿੱਚ ਪੁੱਛਿਆ ਗਿਆ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ", ਤਾਂ Id10249 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Puffiness/heaviness or swelling on the face is seen when fluid (or water) accumulates especially around the eyes and in other areas. Clarify to the respondent that facial swelling can also include swelling of the eyes alone. This fluid accumulation is an important sign, particularly of kidney disease, though also in certain hormonal disorders. If clearly visible it can be recalled by respondents. Such facial swelling can occur with or without fluid accumulation in other parts of the body such as ankles or feet, as asked in the next question. If "No/Don't know/Refused", go to Id10249.</span>`
- **Corrected Text:** `<span style="color:blue">ਚਿਹਰੇ 'ਤੇ ਭਾਰੀਪਨ ਜਾਂ ਸੋਜ ਉਦੋਂ ਦੇਖੀ ਜਾਂਦੀ ਹੈ ਜਦੋਂ ਖ਼ਾਸ ਕਰਕੇ ਅੱਖਾਂ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਅਤੇ ਹੋਰ ਹਿੱਸਿਆਂ ਵਿੱਚ ਤਰਲ (ਜਾਂ ਪਾਣੀ) ਭਰ ਜਾਂਦਾ ਹੈ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ ਕਿ ਚਿਹਰੇ ਦੀ ਸੋਜ ਵਿੱਚ ਸਿਰਫ਼ ਅੱਖਾਂ ਦੀ ਸੋਜ ਵੀ ਸ਼ਾਮਲ ਹੋ ਸਕਦੀ ਹੈ। ਇਹ ਪਾਣੀ ਭਰਨਾ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ, ਖ਼ਾਸ ਕਰਕੇ ਗੁਰਦੇ ਦੀ ਬਿਮਾਰੀ ਦਾ, ਪਰ ਕੁਝ ਹਾਰਮੋਨਲ ਸਮੱਸਿਆਵਾਂ ਵਿੱਚ ਵੀ। ਜੇਕਰ ਇਹ ਸਾਫ਼ ਦਿਖਾਈ ਦਿੰਦੀ ਸੀ ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਦੁਆਰਾ ਯਾਦ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ। ਚਿਹਰੇ ਦੀ ਅਜਿਹੀ ਸੋਜ ਸਰੀਰ ਦੇ ਹੋਰ ਹਿੱਸਿਆਂ ਜਿਵੇਂ ਕਿ ਗਿੱਟਿਆਂ ਜਾਂ ਪੈਰਾਂ 'ਤੇ ਪਾਣੀ ਭਰਨ ਦੇ ਨਾਲ ਜਾਂ ਬਿਨਾਂ ਵੀ ਹੋ ਸਕਦੀ ਹੈ, ਜਿਵੇਂ ਕਿ ਅਗਲੇ ਸਵਾਲ ਵਿੱਚ ਪੁੱਛਿਆ ਗਿਆ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ", ਤਾਂ Id10249 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Puffiness/heaviness or swelling on the face is seen when fluid (or water) accumulates, especially around the eyes and in other parts. Clarify to the respondent that facial swelling can also include swelling of the eyes alone. This fluid accumulation is an important symptom, especially of kidney disease, but also in some hormonal problems. If it was clearly visible, it may be remembered by respondents. Such swelling of the face can occur with or without fluid accumulation in other parts of the body such as the ankles or feet, as asked in the next question. If "No/Don't know/Refused to answer", go to Id10249.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M308. `question / Id10248_units / guidance_hint`
- **Item:** `question / Id10248_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The duration of puffiness of the face before death is important, to understand the presence of chronic kidney disease. The patient may have been under treatment, in which case the puffiness could have been off and on over several months. Ask and record the duration of puffiness of face during the terminal illness. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 60 months. If the response given was greater than 60 months, confirm the response, and enter “60”. If the respondent can’t recall the duration, prompt and record according to what is medically relevant to capture. If the puffiness of the face lasted: </span>
<span style="color:blue">● for less than 1 week - interviewer to enter 6 days;</span>
<span style="color:blue">● for at least 1 week – interviewer to enter 8 days.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਗੁਰਦੇ ਦੀ ਲੰਬੇ ਸਮੇਂ ਦੀ ਬਿਮਾਰੀ (chronic kidney disease) ਦੀ ਮੌਜੂਦਗੀ ਨੂੰ ਸਮਝਣ ਲਈ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਚਿਹਰੇ 'ਤੇ ਸੋਜ ਦੀ ਮਿਆਦ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਮਰੀਜ਼ ਦਾ ਇਲਾਜ ਚੱਲ ਰਿਹਾ ਹੋਵੇ, ਜਿਸ ਸਥਿਤੀ ਵਿੱਚ ਕਈ ਮਹੀਨਿਆਂ ਦੌਰਾਨ ਸੋਜ ਆਉਂਦੀ-ਜਾਂਦੀ ਰਹੀ ਹੋਵੇ। ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਚਿਹਰੇ ਦੀ ਸੋਜ ਦੀ ਮਿਆਦ ਪੁੱਛੋ ਅਤੇ ਦਰਜ ਕਰੋ। ਜਵਾਬ ਦੇ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਵਧੀਆ ਇਕਾਈ ਚੁਣੋ – ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0–30 ਦਿਨ ਜਾਂ 1–60 ਮਹੀਨਿਆਂ ਦੇ ਵਿਚਕਾਰ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਸੰਭਾਵੀ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ “60” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਮਿਆਦ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾਉਂਦਾ ਹੈ, ਤਾਂ ਸੰਕੇਤ ਦਿਓ ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ ਜੋ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਜੇਕਰ ਚਿਹਰੇ ਦੀ ਸੋਜ ਰਹੀ: </span>
<span style="color:blue">● 1 ਹਫ਼ਤੇ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 6 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ 1 ਹਫ਼ਤੇ ਲਈ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 8 ਦਿਨ ਦਰਜ ਕਰੇ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The duration of facial swelling prior to death is important for understanding the presence of chronic kidney disease (chronic kidney disease). The patient might have been undergoing treatment, in which case swelling might have come and gone over several months. Ask and record the duration of facial swelling during the final illness. Select the best unit according to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A plausible answer is less than 60 months. If the given answer was more than 60 months, confirm the answer, and enter “60”. If the respondent cannot recall the duration, prompt and record according to what is medically important. If facial swelling lasted: </span>
<span style="color:blue">● Less than 1 week - interviewer should enter 6 days;</span>
<span style="color:blue">● At least 1 week – interviewer should enter 8 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਗੁਰਦੇ ਦੀ ਲੰਬੇ ਸਮੇਂ ਦੀ ਬਿਮਾਰੀ ਦੀ ਮੌਜੂਦਗੀ ਨੂੰ ਸਮਝਣ ਲਈ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਚਿਹਰੇ 'ਤੇ ਸੋਜ ਦੀ ਮਿਆਦ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਮਰੀਜ਼ ਦਾ ਇਲਾਜ ਚੱਲ ਰਿਹਾ ਹੋਵੇ, ਜਿਸ ਸਥਿਤੀ ਵਿੱਚ ਕਈ ਮਹੀਨਿਆਂ ਦੌਰਾਨ ਸੋਜ ਆਉਂਦੀ-ਜਾਂਦੀ ਰਹੀ ਹੋਵੇ। ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਚਿਹਰੇ ਦੀ ਸੋਜ ਦੀ ਮਿਆਦ ਪੁੱਛੋ ਅਤੇ ਦਰਜ ਕਰੋ। ਜਵਾਬ ਦੇ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਵਧੀਆ ਇਕਾਈ ਚੁਣੋ – ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0–30 ਦਿਨ ਜਾਂ 1–60 ਮਹੀਨਿਆਂ ਦੇ ਵਿਚਕਾਰ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਸੰਭਾਵੀ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ “60” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਮਿਆਦ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾਉਂਦਾ ਹੈ, ਤਾਂ ਸੰਕੇਤ ਦਿਓ ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ ਜੋ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਜੇਕਰ ਚਿਹਰੇ ਦੀ ਸੋਜ ਰਹੀ: </span>
<span style="color:blue">● 1 ਹਫ਼ਤੇ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 6 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ 1 ਹਫ਼ਤੇ ਲਈ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 8 ਦਿਨ ਦਰਜ ਕਰੇ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">To understand the presence of chronic kidney disease, the duration of swelling on the face before death is important. The patient may have been undergoing treatment, in which case the swelling may have come and gone over several months. Ask and record the duration of facial swelling during the final illness. Choose the best unit according to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For a duration of less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. The plausible/expected answer is less than 60 months. If the given answer was more than 60 months, confirm the answer, and enter “60”. If the respondent is unable to remember the duration, give cues/prompt and record according to what is medically significant. If facial swelling lasted: </span>
<span style="color:blue">● for less than 1 week - interviewer enter 6 days;</span>
<span style="color:blue">● for at least 1 week – interviewer enter 8 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `chronic, kidney, disease` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Parenthetical English '(chronic kidney disease)' retained.)

### M309. `question / Id10249 / guidance_hint`
- **Item:** `question / Id10249 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Swollen feet, ankles and even legs may occur due to the accumulation of fluid in diseases of the heart and circulation, or kidney disease. Several diseases produce an imbalance in water regulation, resulting in its accumulation in the dependent parts of the body. Such accumulation most often appears as collection of fluid around the ankles, the presence of which could be recalled by respondents. If "NO/DK/Ref", skip to Id10252.</span>`
- **Previous Text:** `<span style="color:blue">ਦਿਲ ਅਤੇ ਖੂਨ ਦੇ ਗੇੜ (circulation) ਦੀਆਂ ਬਿਮਾਰੀਆਂ, ਜਾਂ ਗੁਰਦੇ ਦੀ ਬਿਮਾਰੀ ਵਿੱਚ ਤਰਲ ਇਕੱਠਾ ਹੋਣ ਕਾਰਨ ਪੈਰਾਂ, ਗਿੱਟਿਆਂ ਅਤੇ ਲੱਤਾਂ ਵਿੱਚ ਵੀ ਸੋਜ ਆ ਸਕਦੀ ਹੈ। ਕਈ ਬਿਮਾਰੀਆਂ ਸਰੀਰ ਵਿੱਚ ਪਾਣੀ ਦੇ ਸੰਤੁਲਨ ਵਿੱਚ ਗੜਬੜੀ ਪੈਦਾ ਕਰਦੀਆਂ ਹਨ, ਜਿਸਦੇ ਨਤੀਜੇ ਵਜੋਂ ਇਹ ਸਰੀਰ ਦੇ ਹੇਠਲੇ ਹਿੱਸਿਆਂ ਵਿੱਚ ਇਕੱਠਾ ਹੋ ਜਾਂਦਾ ਹੈ। ਅਜਿਹਾ ਇਕੱਠਾ ਹੋਣਾ ਅਕਸਰ ਗਿੱਟਿਆਂ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਤਰਲ ਦੇ ਇਕੱਠੇ ਹੋਣ ਵਜੋਂ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ, ਜਿਸਦੀ ਮੌਜੂਦਗੀ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਦੁਆਰਾ ਯਾਦ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ", ਤਾਂ Id10252 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Fluid accumulation in diseases of the heart and blood circulation (circulation), or in kidney disease, can also cause swelling in the feet, ankles, and legs. Many diseases disturb water balance in the body, resulting in fluid accumulating in the lower parts of the body. Such accumulation often appears as fluid build-up around the ankles, whose presence can be recalled by respondents. If "No/Don't know/Refused to answer", go to Id10252.</span>`
- **Corrected Text:** `<span style="color:blue">ਦਿਲ ਅਤੇ ਖ਼ੂਨ ਦੇ ਗੇੜ ਦੀਆਂ ਬਿਮਾਰੀਆਂ, ਜਾਂ ਗੁਰਦੇ ਦੀ ਬਿਮਾਰੀ ਵਿੱਚ ਤਰਲ ਇਕੱਠਾ ਹੋਣ ਕਾਰਨ ਪੈਰਾਂ, ਗਿੱਟਿਆਂ ਅਤੇ ਲੱਤਾਂ ਵਿੱਚ ਵੀ ਸੋਜ ਆ ਸਕਦੀ ਹੈ। ਕਈ ਬਿਮਾਰੀਆਂ ਸਰੀਰ ਵਿੱਚ ਪਾਣੀ ਦੇ ਸੰਤੁਲਨ ਵਿੱਚ ਗੜਬੜੀ ਪੈਦਾ ਕਰਦੀਆਂ ਹਨ, ਜਿਸਦੇ ਨਤੀਜੇ ਵਜੋਂ ਇਹ ਸਰੀਰ ਦੇ ਹੇਠਲੇ ਹਿੱਸਿਆਂ ਵਿੱਚ ਇਕੱਠਾ ਹੋ ਜਾਂਦਾ ਹੈ। ਅਜਿਹਾ ਇਕੱਠਾ ਹੋਣਾ ਅਕਸਰ ਗਿੱਟਿਆਂ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਤਰਲ ਦੇ ਇਕੱਠੇ ਹੋਣ ਵਜੋਂ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ, ਜਿਸਦੀ ਮੌਜੂਦਗੀ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਦੁਆਰਾ ਯਾਦ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ", ਤਾਂ Id10252 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In heart and blood circulation diseases, or in kidney disease, swelling can also occur in the feet, ankles, and legs due to fluid accumulation. Several diseases cause a disturbance in the water balance in the body, as a result of which it accumulates in the lower parts of the body. Such accumulation often appears as fluid collecting around the ankles, the presence of which may be remembered by respondents. If "No/Don't know/Refused to answer", go to Id10252.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. Retains raw English/Latin token(s) `circulation` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Parenthetical English '(circulation)' retained.)

### M310. `question / Id10250_units / guidance_hint`
- **Item:** `question / Id10250_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The duration for which fluid collection was present is important to understand the chronicity and severity of the condition. It could occur off and on, particularly if the patient was receiving treatment for the condition. Probe carefully and record the number of days for which swollen ankles were present during the terminal illness. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 60 months. If the response given was greater than 60 months, confirm the response, and enter “60”. If the respondent can’t recall the exact duration, prompt and record according to what is medically relevant to capture. If the swelling lasted:</span>
<span style="color:blue">● for less than 3 days - interviewer to enter 2 days;</span>
<span style="color:blue">● for more than 3 days – interviewer to enter 4 days.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਇਹ ਸਮਝਣ ਲਈ ਕਿ ਸਥਿਤੀ ਕਿੰਨੀ ਪੁਰਾਣੀ ਅਤੇ ਗੰਭੀਰ ਸੀ, ਇਹ ਜਾਣਨਾ ਮਹੱਤਵਪੂਰਨ ਹੈ ਕਿ ਪਾਣੀ (ਤਰਲ) ਕਿੰਨੇ ਸਮੇਂ ਤੱਕ ਭਰਿਆ ਰਿਹਾ। ਇਹ ਰੁਕ-ਰੁਕ ਕੇ ਵੀ ਹੋ ਸਕਦਾ ਹੈ, ਖ਼ਾਸ ਕਰਕੇ ਜੇਕਰ ਮਰੀਜ਼ ਉਸ ਸਥਿਤੀ ਲਈ ਇਲਾਜ ਕਰਵਾ ਰਿਹਾ ਸੀ। ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ ਅਤੇ ਦਰਜ ਕਰੋ ਕਿ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿੰਨੇ ਦਿਨਾਂ ਤੱਕ ਗਿੱਟਿਆਂ 'ਤੇ ਸੋਜ ਰਹੀ ਸੀ। ਜਵਾਬ ਦੇ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਇਕਾਈ ਚੁਣੋ – ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0–30 ਦਿਨ ਜਾਂ 1–60 ਮਹੀਨਿਆਂ ਦੇ ਵਿਚਕਾਰ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ “60” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਠੀਕ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾ ਰਿਹਾ ਹੈ, ਤਾਂ ਸੰਕੇਤ ਦਿਓ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਮਹੱਤਵਪੂਰਨ ਜਾਣਕਾਰੀ ਦੇ ਆਧਾਰ 'ਤੇ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਸੋਜ ਰਹੀ ਸੀ:</span>
<span style="color:blue">● 3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● 3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">To understand how chronic and severe the condition was, it is important to know how long water (fluid) remained accumulated. This may also occur intermittently, especially if the patient was receiving treatment for that condition. Probe carefully and record how many days ankle swelling lasted during the final illness. Select the most appropriate unit according to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A plausible answer is less than 60 months. If the given answer was more than 60 months, confirm the answer, and enter “60”. If the respondent cannot recall the exact duration, prompt and record based on medically important information. If swelling lasted:</span>
<span style="color:blue">● Less than 3 days - interviewer should enter 2 days;</span>
<span style="color:blue">● More than 3 days – interviewer should enter 4 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਇਹ ਸਮਝਣ ਲਈ ਕਿ ਸਥਿਤੀ ਕਿੰਨੀ ਪੁਰਾਣੀ ਅਤੇ ਗੰਭੀਰ ਸੀ, ਇਹ ਜਾਣਨਾ ਮਹੱਤਵਪੂਰਨ ਹੈ ਕਿ ਪਾਣੀ (ਤਰਲ) ਕਿੰਨੇ ਸਮੇਂ ਤੱਕ ਭਰਿਆ ਰਿਹਾ। ਇਹ ਰੁਕ-ਰੁਕ ਕੇ ਵੀ ਹੋ ਸਕਦਾ ਹੈ, ਖ਼ਾਸ ਕਰਕੇ ਜੇਕਰ ਮਰੀਜ਼ ਉਸ ਸਥਿਤੀ ਲਈ ਇਲਾਜ ਕਰਵਾ ਰਿਹਾ ਸੀ। ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ ਅਤੇ ਦਰਜ ਕਰੋ ਕਿ ਆਖਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿੰਨੇ ਦਿਨਾਂ ਤੱਕ ਗਿੱਟਿਆਂ 'ਤੇ ਸੋਜ ਰਹੀ ਸੀ। ਜਵਾਬ ਦੇ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਇਕਾਈ ਚੁਣੋ – ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0–30 ਦਿਨ ਜਾਂ 1–60 ਮਹੀਨਿਆਂ ਦੇ ਵਿਚਕਾਰ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਸੰਭਾਵਿਤ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 60 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ “60” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਠੀਕ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾ ਰਿਹਾ ਹੈ, ਤਾਂ ਸੰਕੇਤ ਦਿਓ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਮਹੱਤਵਪੂਰਨ ਜਾਣਕਾਰੀ ਦੇ ਆਧਾਰ 'ਤੇ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਸੋਜ ਰਹੀ ਸੀ:</span>
<span style="color:blue">● 3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 2 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ ਦੇ ਸਮੇਂ ਲਈ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 4 ਦਿਨ ਦਰਜ ਕਰੇ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">To understand how chronic and severe the condition was, it is important to know for how long the water (fluid) remained accumulated. This can also happen intermittently, especially if the patient was getting treated for that condition. Probe carefully and record for how many days there was swelling on the ankles during the final illness. Choose the most appropriate unit according to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For a duration of less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. The expected/plausible answer is less than 60 months. If the given answer was more than 60 months, confirm the answer, and enter “60”. If the respondent is unable to remember the exact duration, give cues/prompt and record based on medically significant information. If the swelling lasted:</span>
<span style="color:blue">● for less than 3 days - interviewer enter 2 days;</span>
<span style="color:blue">● for a period of at least 3 days – interviewer enter 4 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'3 ਦਿਨਾਂ ਤੋਂ ਘੱਟ'` (<3 days) vs `'3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ'` (>3 days), leaving exact 3 days orphaned; align upper branch to `'ਘੱਟੋ-ਘੱਟ 3 ਦਿਨ'` (>=3 days). (BT note: Check boundary: '< 3 days' vs '> 3 days' ('3 ਦਿਨਾਂ ਤੋਂ ਵੱਧ' vs 'at least 3 days').)

### M311. `question / Id10253 / guidance_hint`
- **Item:** `question / Id10253 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Lumps are small, solid and painless swellings that are sometimes observed near the armpit, neck or groin. They are seen in association with certain types of infections or rarely, in certain cancers. In some instances, the lumps may be present in multiple locations and on both sides, indicative of a more generalised form of disease. Unless the lumps are rather large, or the patient is in a bed ridden state, they may not be observed by the respondent. There may be a local term to describe lumps. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to probe. If "NO/DK/Ref", skip to Id10258.</span>`
- **Previous Text:** `<span style="color:blue">ਗਿਲ੍ਹਟੀਆਂ/ਰਸੌਲੀਆਂ (ਲੰਪ) ਛੋਟੀਆਂ, ਠੋਸ ਅਤੇ ਦਰਦਰਹਿਤ ਸੋਜ ਹੁੰਦੀਆਂ ਹਨ ਜੋ ਕਈ ਵਾਰ ਕੱਛ, ਗਰਦਨ ਜਾਂ ਪੱਟਾਂ ਦੇ ਜੋੜ (ਗਰੋਇਨ) ਦੇ ਨੇੜੇ ਦੇਖੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਇਹ ਕੁਝ ਕਿਸਮਾਂ ਦੇ ਇਨਫੈਕਸ਼ਨਾਂ ਜਾਂ ਕਦੇ-ਕਦਾਈਂ ਕੁਝ ਕੈਂਸਰਾਂ ਦੇ ਸੰਬੰਧ ਵਿੱਚ ਦੇਖੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਗਿਲ੍ਹਟੀਆਂ ਕਈ ਥਾਵਾਂ 'ਤੇ ਅਤੇ ਦੋਵਾਂ ਪਾਸਿਆਂ 'ਤੇ ਮੌਜੂਦ ਹੋ ਸਕਦੀਆਂ ਹਨ, ਜੋ ਬਿਮਾਰੀ ਦੇ ਵਧੇਰੇ ਵਿਆਪਕ ਰੂਪ ਦਾ ਸੰਕੇਤ ਦਿੰਦੀਆਂ ਹਨ। ਜਦੋਂ ਤੱਕ ਗਿਲ੍ਹਟੀਆਂ ਕਾਫ਼ੀ ਵੱਡੀਆਂ ਨਾ ਹੋਣ, ਜਾਂ ਮਰੀਜ਼ ਮੰਜੇ 'ਤੇ ਪਿਆ ਨਾ ਹੋਵੇ, ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੇ ਉਹਨਾਂ ਨੂੰ ਨਾ ਦੇਖਿਆ ਹੋਵੇ। ਗਿਲ੍ਹਟੀਆਂ ਦਾ ਵਰਣਨ ਕਰਨ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਅਨੁਵਾਦ ਕੀਤੇ ਸੰਸਕਰਣ ਵਿੱਚ ਸਥਾਨਕ ਸ਼ਬਦ ਸ਼ਾਮਲ ਹੋਵੇ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10258 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Lumps/nodules (lump) are small, firm, and painless swellings sometimes seen near the armpit, neck, or thigh joint (groin). These are seen in association with certain types of infections or occasionally certain cancers. In some cases, lumps may be present at multiple sites and on both sides, indicating a more widespread form of disease. Unless the lumps are fairly large, or the patient is bedridden, the respondent might not have noticed them. There may be a local term to describe lumps. Ensure the local term is included in the translated version of the questionnaire, and use the local term for probing. If "No/Don't know/Refused to answer", go to Id10258.</span>`
- **Corrected Text:** `<span style="color:blue">ਗਿਲ੍ਹਟੀਆਂ/ਰਸੌਲੀਆਂ (ਲੰਪ) ਛੋਟੀਆਂ, ਠੋਸ ਅਤੇ ਦਰਦਰਹਿਤ ਸੋਜ ਹੁੰਦੀਆਂ ਹਨ ਜੋ ਕਈ ਵਾਰ ਕੱਛ, ਗਰਦਨ ਜਾਂ ਪੱਟਾਂ ਦੇ ਜੋੜ (ਗਰੋਇਨ) ਦੇ ਨੇੜੇ ਦੇਖੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਇਹ ਕੁਝ ਕਿਸਮਾਂ ਦੇ ਇਨਫੈਕਸ਼ਨਾਂ ਜਾਂ ਕਦੇ-ਕਦਾਈਂ ਕੁਝ ਕੈਂਸਰਾਂ ਦੇ ਸੰਬੰਧ ਵਿੱਚ ਦੇਖੀਆਂ ਜਾਂਦੀਆਂ ਹਨ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਗਿਲ੍ਹਟੀਆਂ ਕਈ ਥਾਵਾਂ 'ਤੇ ਅਤੇ ਦੋਵਾਂ ਪਾਸਿਆਂ 'ਤੇ ਮੌਜੂਦ ਹੋ ਸਕਦੀਆਂ ਹਨ, ਜੋ ਬਿਮਾਰੀ ਦੇ ਵਧੇਰੇ ਵਿਆਪਕ ਰੂਪ ਦਾ ਸੰਕੇਤ ਦਿੰਦੀਆਂ ਹਨ। ਜਦੋਂ ਤੱਕ ਗਿਲ੍ਹਟੀਆਂ ਕਾਫ਼ੀ ਵੱਡੀਆਂ ਨਾ ਹੋਣ, ਜਾਂ ਮਰੀਜ਼ ਮੰਜੇ 'ਤੇ ਪਿਆ ਨਾ ਹੋਵੇ, ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੇ ਉਹਨਾਂ ਨੂੰ ਨਾ ਦੇਖਿਆ ਹੋਵੇ। ਗਿਲ੍ਹਟੀਆਂ ਦਾ ਵਰਣਨ ਕਰਨ ਲਈ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਅਨੁਵਾਦ ਕੀਤੇ ਸੰਸਕਰਣ ਵਿੱਚ ਸਥਾਨਕ ਸ਼ਬਦ ਸ਼ਾਮਲ ਹੋਵੇ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਕਰਨ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10258 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Swollen glands/tumors/nodules (lumps) are small, solid/firm, and painless swellings that are sometimes seen near the armpit, neck, or thigh joint (groin). These are seen in connection with certain types of infections or occasionally certain cancers. In some cases, the lumps/glands may be present in multiple places and on both sides, indicating a more widespread form of the disease. Unless the lumps/glands are quite large, or the patient is bedridden, the respondent may not have noticed them. There may be a local term to describe lumps/glands. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to inquire. If "No/Don't know/Refused to answer", go to Id10258.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M312. `question / Id10258 / guidance_hint`
- **Item:** `question / Id10258 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Paralysis implies the weakness or loss of strength or power in certain parts of the body. The weakness may be partial or sometimes total, with complete loss of power. Paralysis is usually an easily recognized and recalled sign, and is an important feature of diseases or injuries to the nervous system. If "NO/DK/Ref", skip to Id10261.</span>`
- **Previous Text:** `<span style="color:blue">ਲਕਵਾ ਦਾ ਮਤਲਬ ਸਰੀਰ ਦੇ ਕੁਝ ਹਿੱਸਿਆਂ ਵਿੱਚ ਕਮਜ਼ੋਰੀ ਜਾਂ ਤਾਕਤ ਦਾ ਖ਼ਤਮ ਹੋ ਜਾਣਾ ਹੈ। ਇਹ ਕਮਜ਼ੋਰੀ ਅੰਸ਼ਕ ਜਾਂ ਕਦੇ-ਕਦੇ ਪੂਰੀ ਤਰ੍ਹਾਂ ਹੋ ਸਕਦੀ ਹੈ, ਜਿਸ ਨਾਲ ਹਰਕਤ ਬਿਲਕੁਲ ਖ਼ਤਮ ਹੋ ਜਾਂਦੀ ਹੈ। ਲਕਵਾ ਆਮ ਤੌਰ 'ਤੇ ਆਸਾਨੀ ਨਾਲ ਪਛਾਣਿਆ ਜਾਣ ਵਾਲਾ ਅਤੇ ਯਾਦ ਰਹਿਣ ਵਾਲਾ ਲੱਛਣ ਹੈ, ਅਤੇ ਇਹ ਨਾੜੀ ਪ੍ਰਣਾਲੀ (ਦਿਮਾਗ ਜਾਂ ਨਸਾਂ) ਦੀਆਂ ਬਿਮਾਰੀਆਂ ਜਾਂ ਸੱਟਾਂ ਦਾ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10261 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Paralysis means weakness or loss of strength in parts of the body. This weakness may be partial or occasionally complete, resulting in total loss of movement. Paralysis is generally an easily recognizable and memorable symptom, and is an important sign of diseases or injuries of the nervous system (brain or nerves). If "No/Don't know/Refused to answer", go to Id10261.</span>`
- **Corrected Text:** `<span style="color:blue">ਲਕਵਾ ਦਾ ਮਤਲਬ ਸਰੀਰ ਦੇ ਕੁਝ ਹਿੱਸਿਆਂ ਵਿੱਚ ਕਮਜ਼ੋਰੀ ਜਾਂ ਤਾਕਤ ਦਾ ਖ਼ਤਮ ਹੋ ਜਾਣਾ ਹੈ। ਇਹ ਕਮਜ਼ੋਰੀ ਅੰਸ਼ਕ ਜਾਂ ਕਦੇ-ਕਦੇ ਪੂਰੀ ਤਰ੍ਹਾਂ ਹੋ ਸਕਦੀ ਹੈ, ਜਿਸ ਨਾਲ ਹਰਕਤ ਬਿਲਕੁਲ ਖ਼ਤਮ ਹੋ ਜਾਂਦੀ ਹੈ। ਲਕਵਾ ਆਮ ਤੌਰ 'ਤੇ ਆਸਾਨੀ ਨਾਲ ਪਛਾਣਿਆ ਜਾਣ ਵਾਲਾ ਅਤੇ ਯਾਦ ਰਹਿਣ ਵਾਲਾ ਲੱਛਣ ਹੈ, ਅਤੇ ਇਹ ਨਾੜੀ ਪ੍ਰਣਾਲੀ (ਦਿਮਾਗ ਜਾਂ ਨਸਾਂ) ਦੀਆਂ ਬਿਮਾਰੀਆਂ ਜਾਂ ਸੱਟਾਂ ਦਾ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10261 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Paralysis means weakness or loss of strength in some parts of the body. This weakness can be partial or sometimes complete, whereby movement is completely lost. Paralysis is usually an easily recognizable and memorable symptom, and it is an important symptom of diseases or injuries of the nervous system (brain or nerves). If "No/Don't know/Refused to answer", go to Id10261.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M313. `question / Id10260 / guidance_hint`
- **Item:** `question / Id10260 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">It is important to confirm whether the paralysis was affecting only a particular limb, or parts of the body or the whole body. Mark the specific body parts that were observed to have been paralysed. Select all that apply.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਪੁਸ਼ਟੀ ਕਰਨਾ ਮਹੱਤਵਪੂਰਨ ਹੈ ਕਿ ਲਕਵਾ ਸਿਰਫ਼ ਕਿਸੇ ਖ਼ਾਸ ਅੰਗ, ਸਰੀਰ ਦੇ ਕੁਝ ਹਿੱਸਿਆਂ ਜਾਂ ਪੂਰੇ ਸਰੀਰ 'ਤੇ ਸੀ। ਸਰੀਰ ਦੇ ਉਹਨਾਂ ਖ਼ਾਸ ਹਿੱਸਿਆਂ 'ਤੇ ਨਿਸ਼ਾਨ ਲਗਾਓ ਜਿਨ੍ਹਾਂ 'ਤੇ ਲਕਵਾ ਦੇਖਿਆ ਗਿਆ ਸੀ। ਲਾਗੂ ਹੋਣ ਵਾਲੇ ਸਾਰੇ ਵਿਕਲਪ ਚੁਣੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">It is important to confirm whether paralysis affected only a specific limb, certain parts of the body, or the entire body. Mark the specific parts of the body where paralysis was observed. Select all options that apply.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਪੁਸ਼ਟੀ ਕਰਨਾ ਮਹੱਤਵਪੂਰਨ ਹੈ ਕਿ ਲਕਵਾ ਸਿਰਫ਼ ਕਿਸੇ ਖ਼ਾਸ ਅੰਗ, ਸਰੀਰ ਦੇ ਕੁਝ ਹਿੱਸਿਆਂ ਜਾਂ ਪੂਰੇ ਸਰੀਰ 'ਤੇ ਸੀ। ਸਰੀਰ ਦੇ ਉਹਨਾਂ ਖ਼ਾਸ ਹਿੱਸਿਆਂ ਬਾਰੇ ਦਰਜ ਕਰੋ ਜਿੱਥੇ ਲਕਵਾ ਦੇਖਿਆ ਗਿਆ ਸੀ (ਇੱਥੇ ਦੋਵੇਂ ਲੱਤਾਂ ਬਾਰੇ ਪੁੱਛਿਆ ਗਿਆ ਹੈ; ਢੁਕਵਾਂ ਵਿਕਲਪ ਚੁਣੋ)।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">It is important to confirm whether the paralysis was only on a specific limb/part, some parts of the body, or the whole body. Record about those specific parts of the body where paralysis was observed (here it is asked about both legs; select the appropriate option).</span>`
- **Clinical / Verbal Autopsy Rationale:** Legacy multi-select instruction (`'ਲਾਗੂ ਹੋਣ ਵਾਲੇ ਸਾਰੇ ਵਿਕਲਪ ਚੁਣੋ'` = 'Select all that apply') on `YES_NO_DK_REF` single-select question (`Id10260` paralysis of both legs). [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M314. `question / Id10261 / guidance_hint`
- **Item:** `question / Id10261 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Difficulty when swallowing is the sensation that food is stuck in the throat or chest. This may be felt high in the neck or lower down, behind the breastbone (sternum), or near the entry into the belly. This is a subjective sensation and is usually reported by patients (and recalled by relatives) especially when interfering with daily food intake, which is when it is readily recognized and recalled by relatives. Also, there could be pain associated with the difficulty in swallowing, as a burning or squeezing pain in the centre of the chest, behind the breastbone, or in the upper stomach. This is an important symptom, so probe carefully and try to ensure there is no false negative response. If "NO/DK/Ref", skip to Id10265.</span>`
- **Previous Text:** `<span style="color:blue">ਨਿਗਲਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਦਾ ਮਤਲਬ ਇਹ ਮਹਿਸੂਸ ਹੋਣਾ ਹੈ ਕਿ ਖਾਣਾ ਗਲੇ ਜਾਂ ਛਾਤੀ ਵਿੱਚ ਫਸ ਗਿਆ ਹੈ। ਇਹ ਗਰਦਨ ਦੇ ਉੱਪਰਲੇ ਹਿੱਸੇ ਵਿੱਚ ਜਾਂ ਹੇਠਾਂ, ਛਾਤੀ ਦੀ ਹੱਡੀ ਦੇ ਪਿੱਛੇ, ਜਾਂ ਪੇਟ ਦੇ ਸ਼ੁਰੂਆਤੀ ਹਿੱਸੇ ਕੋਲ ਮਹਿਸੂਸ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਇੱਕ ਅਜਿਹਾ ਅਹਿਸਾਸ ਹੈ ਜੋ ਆਮ ਤੌਰ 'ਤੇ ਮਰੀਜ਼ਾਂ ਦੁਆਰਾ ਦੱਸਿਆ ਜਾਂਦਾ ਹੈ (ਅਤੇ ਰਿਸ਼ਤੇਦਾਰਾਂ ਦੁਆਰਾ ਯਾਦ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ) ਖ਼ਾਸ ਕਰਕੇ ਜਦੋਂ ਇਹ ਰੋਜ਼ਾਨਾ ਖਾਣਾ ਖਾਣ ਵਿੱਚ ਰੁਕਾਵਟ ਪਾਉਂਦਾ ਹੈ, ਜਿਸ ਸਮੇਂ ਰਿਸ਼ਤੇਦਾਰ ਇਸ ਨੂੰ ਆਸਾਨੀ ਨਾਲ ਪਛਾਣ ਅਤੇ ਯਾਦ ਰੱਖ ਲੈਂਦੇ ਹਨ। ਇਸ ਤੋਂ ਇਲਾਵਾ, ਨਿਗਲਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਦੇ ਨਾਲ ਦਰਦ ਵੀ ਹੋ ਸਕਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ ਛਾਤੀ ਦੇ ਵਿਚਕਾਰ, ਛਾਤੀ ਦੀ ਹੱਡੀ ਦੇ ਪਿੱਛੇ, ਜਾਂ ਉੱਪਰਲੇ ਪੇਟ ਵਿੱਚ ਜਲਣ ਜਾਂ ਦਬਾਅ ਵਾਲਾ ਦਰਦ। ਇਹ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ, ਇਸ ਲਈ ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ ਅਤੇ ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰੋ ਕਿ ਕੋਈ ਗਲਤ ਨਾਂਹ-ਪੱਖੀ ਜਵਾਬ ਨਾ ਹੋਵੇ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੋਵੇ, ਤਾਂ Id10265 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Difficulty swallowing means feeling that food is stuck in the throat or chest. This may be felt in the upper part of the neck or lower down, behind the breastbone, or near the entrance to the stomach. This is a sensation commonly reported by patients (and remembered by relatives), especially when it interferes with daily eating, at which point relatives easily recognize and remember it. Furthermore, difficulty swallowing may be accompanied by pain, such as burning or pressure-like pain in the middle of the chest, behind the breastbone, or in the upper abdomen. This is an important symptom, so probe carefully and try to ensure there is no false negative answer. If "No/Don't know/Refused to answer", go to Id10265.</span>`
- **Corrected Text:** `<span style="color:blue">ਨਿਗਲਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਦਾ ਮਤਲਬ ਇਹ ਮਹਿਸੂਸ ਹੋਣਾ ਹੈ ਕਿ ਖਾਣਾ ਗਲੇ ਜਾਂ ਛਾਤੀ ਵਿੱਚ ਫਸ ਗਿਆ ਹੈ। ਇਹ ਗਰਦਨ ਦੇ ਉੱਪਰਲੇ ਹਿੱਸੇ ਵਿੱਚ ਜਾਂ ਹੇਠਾਂ, ਛਾਤੀ ਦੀ ਹੱਡੀ ਦੇ ਪਿੱਛੇ, ਜਾਂ ਪੇਟ ਦੇ ਸ਼ੁਰੂਆਤੀ ਹਿੱਸੇ ਕੋਲ ਮਹਿਸੂਸ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਇੱਕ ਅਜਿਹਾ ਅਹਿਸਾਸ ਹੈ ਜੋ ਆਮ ਤੌਰ 'ਤੇ ਮਰੀਜ਼ਾਂ ਦੁਆਰਾ ਦੱਸਿਆ ਜਾਂਦਾ ਹੈ (ਅਤੇ ਰਿਸ਼ਤੇਦਾਰਾਂ ਦੁਆਰਾ ਯਾਦ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ) ਖ਼ਾਸ ਕਰਕੇ ਜਦੋਂ ਇਹ ਰੋਜ਼ਾਨਾ ਖਾਣਾ ਖਾਣ ਵਿੱਚ ਰੁਕਾਵਟ ਪਾਉਂਦਾ ਹੈ, ਜਿਸ ਸਮੇਂ ਰਿਸ਼ਤੇਦਾਰ ਇਸ ਨੂੰ ਆਸਾਨੀ ਨਾਲ ਪਛਾਣ ਅਤੇ ਯਾਦ ਰੱਖ ਲੈਂਦੇ ਹਨ। ਇਸ ਤੋਂ ਇਲਾਵਾ, ਨਿਗਲਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਦੇ ਨਾਲ ਦਰਦ ਵੀ ਹੋ ਸਕਦਾ ਹੈ, ਜਿਵੇਂ ਕਿ ਛਾਤੀ ਦੇ ਵਿਚਕਾਰ, ਛਾਤੀ ਦੀ ਹੱਡੀ ਦੇ ਪਿੱਛੇ, ਜਾਂ ਉੱਪਰਲੇ ਪੇਟ ਵਿੱਚ ਜਲਣ ਜਾਂ ਦਬਾਅ ਵਾਲਾ ਦਰਦ। ਇਹ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਲੱਛਣ ਹੈ, ਇਸ ਲਈ ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ ਅਤੇ ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰੋ ਕਿ ਕੋਈ ਗਲਤ ਨਾਂਹ-ਪੱਖੀ ਜਵਾਬ ਨਾ ਹੋਵੇ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੋਵੇ, ਤਾਂ Id10265 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Difficulty in swallowing means feeling that food has got stuck in the throat or chest. This may be felt in the upper part of the neck or lower down, behind the breastbone, or near the upper/entry part of the stomach. This is a sensation that is usually reported by patients (and remembered by relatives), especially when it interferes with eating daily meals, at which point relatives easily recognize and remember it. In addition, difficulty in swallowing may be accompanied by pain, such as burning or pressure-like pain in the middle of the chest, behind the breastbone, or in the upper abdomen/stomach. This is an important symptom, so probe carefully and try to ensure there is no false negative answer. If "No/Don't know/Refused to answer", go to Id10265.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M315. `question / Id10265 / guidance_hint`
- **Item:** `question / Id10265 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Yellow discolouration of the eyes, known as jaundice, is often present in neonates, and is usually mild. However, in the newborn, it can occur in relation to problems with the blood group of the mother and baby, particularly observed within 1–2 days after birth. It can also be seen with severe infections. Sometimes in advanced stages there is also yellow discolouration of palms or skin, and if observed, the urine is also of an intense yellow colour.Children and Adults: If "NO/DK/Ref", skip to Id10267.</span>`
- **Previous Text:** `<span style="color:blue">ਅੱਖਾਂ ਦਾ ਪੀਲਾ ਪੈ ਜਾਣਾ, ਜਿਸਨੂੰ ਪੀਲੀਆ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਅਕਸਰ ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਵਿੱਚ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਇਹ ਆਮ ਤੌਰ 'ਤੇ ਹਲਕਾ ਹੁੰਦਾ ਹੈ। ਹਾਲਾਂਕਿ, ਨਵਜੰਮੇ ਬੱਚੇ ਵਿੱਚ, ਇਹ ਮਾਂ ਅਤੇ ਬੱਚੇ ਦੇ ਖ਼ੂਨ ਦੇ ਗਰੁੱਪ ਨਾਲ ਸਬੰਧਤ ਸਮੱਸਿਆਵਾਂ ਕਾਰਨ ਹੋ ਸਕਦਾ ਹੈ, ਜੋ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਜਨਮ ਤੋਂ 1–2 ਦਿਨਾਂ ਦੇ ਅੰਦਰ ਦੇਖਿਆ ਜਾਂਦਾ ਹੈ। ਇਹ ਗੰਭੀਰ ਇਨਫੈਕਸ਼ਨਾਂ ਵਿੱਚ ਵੀ ਦੇਖਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਕਈ ਵਾਰ ਵਧੇ ਹੋਏ ਪੜਾਵਾਂ ਵਿੱਚ ਹਥੇਲੀਆਂ ਜਾਂ ਚਮੜੀ ਵੀ ਪੀਲੀ ਪੈ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਜੇਕਰ ਦੇਖਿਆ ਜਾਵੇ, ਤਾਂ ਪਿਸ਼ਾਬ ਵੀ ਬਹੁਤ ਗੂੜ੍ਹੇ ਪੀਲੇ ਰੰਗ ਦਾ ਹੁੰਦਾ ਹੈ। ਬੱਚੇ ਅਤੇ ਬਾਲਗ: ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ", ਤਾਂ Id10267 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Yellowing of the eyes, called jaundice, occurs frequently in neonates, and is usually mild. However, in a neonate, it can happen due to blood group incompatibility problems between mother and baby, seen particularly within 1–2 days after birth. It can also be seen in severe infections. Sometimes in advanced stages the palms or skin also turn yellow, and if noticed, urine is also very dark yellow in colour. Children and adults: If "No/Don't know/Refused to answer", go to Id10267.</span>`
- **Corrected Text:** `<span style="color:blue">ਅੱਖਾਂ ਦਾ ਪੀਲਾ ਪੈ ਜਾਣਾ, ਜਿਸਨੂੰ ਪੀਲੀਆ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਅਕਸਰ ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਵਿੱਚ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਇਹ ਆਮ ਤੌਰ 'ਤੇ ਹਲਕਾ ਹੁੰਦਾ ਹੈ। ਹਾਲਾਂਕਿ, ਨਵਜੰਮੇ ਬੱਚੇ ਵਿੱਚ, ਇਹ ਮਾਂ ਅਤੇ ਬੱਚੇ ਦੇ ਖ਼ੂਨ ਦੇ ਗਰੁੱਪ ਨਾਲ ਸਬੰਧਤ ਸਮੱਸਿਆਵਾਂ ਕਾਰਨ ਹੋ ਸਕਦਾ ਹੈ, ਜੋ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਜਨਮ ਤੋਂ 1–2 ਦਿਨਾਂ ਦੇ ਅੰਦਰ ਦੇਖਿਆ ਜਾਂਦਾ ਹੈ। ਇਹ ਗੰਭੀਰ ਇਨਫੈਕਸ਼ਨਾਂ ਵਿੱਚ ਵੀ ਦੇਖਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਕਈ ਵਾਰ ਵਧੇ ਹੋਏ ਪੜਾਵਾਂ ਵਿੱਚ ਹਥੇਲੀਆਂ ਜਾਂ ਚਮੜੀ ਵੀ ਪੀਲੀ ਪੈ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਜੇਕਰ ਦੇਖਿਆ ਜਾਵੇ, ਤਾਂ ਪਿਸ਼ਾਬ ਵੀ ਬਹੁਤ ਗੂੜ੍ਹੇ ਪੀਲੇ ਰੰਗ ਦਾ ਹੁੰਦਾ ਹੈ। ਬੱਚੇ ਅਤੇ ਬਾਲਗ: ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ", ਤਾਂ Id10267 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Yellowing of the eyes, which is called jaundice, often occurs in newborn babies, and it is usually mild. However, in a newborn baby, it can happen due to problems related to the blood group of the mother and the baby, which is specifically observed within 1–2 days of birth. It can also be seen in severe infections. Sometimes in advanced stages the palms or skin also turn yellow, and if observed, the urine is also dark yellow in color. Children and adults: if "No/Don't know/Refused to answer", go to Id10267.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M316. `question / Id10268 / guidance_hint`
- **Item:** `question / Id10268 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Long term deficiency of the blood results in a pale, whitish appearance of the lips, tongue, and eye sac. Sometimes it is referred to as thinning of blood. This can be due to chronic blood loss, destruction or decreased production of blood due to infection of cancer. Pale appearance could be recognized and recalled by respondents.</span>`
- **Previous Text:** `<span style="color:blue">ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਖ਼ੂਨ ਦੀ ਕਮੀ ਹੋਣ ਨਾਲ ਬੁੱਲ੍ਹਾਂ, ਜੀਭ ਅਤੇ ਅੱਖਾਂ ਦੇ ਹੇਠਲੇ ਹਿੱਸੇ ਦਾ ਰੰਗ ਫਿੱਕਾ ਜਾਂ ਚਿੱਟਾ ਪੈ ਜਾਂਦਾ ਹੈ। ਕਈ ਵਾਰ ਇਸਨੂੰ ਖ਼ੂਨ ਪਤਲਾ ਹੋਣਾ ਵੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ। ਇਹ ਲੰਬੇ ਸਮੇਂ ਤੋਂ ਖ਼ੂਨ ਵਹਿਣ, ਖ਼ੂਨ ਦੇ ਨਸ਼ਟ ਹੋਣ ਜਾਂ ਇਨਫੈਕਸ਼ਨ ਜਾਂ ਕੈਂਸਰ ਕਾਰਨ ਖ਼ੂਨ ਘੱਟ ਬਣਨ ਕਰਕੇ ਹੋ ਸਕਦਾ ਹੈ। ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਵੱਲੋਂ ਪੀਲਾਪਣ ਪਛਾਣਿਆ ਅਤੇ ਯਾਦ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Prolonged deficiency of blood causes the colour of the lips, tongue, and lower inner part of the eyes to become pale or white. Sometimes this is also called thinning of blood. This can occur due to chronic blood loss, destruction of blood, or reduced blood production due to infection or cancer. Paleness can be recognized and recalled by respondents.</span>`
- **Corrected Text:** `<span style="color:blue">ਲੰਬੇ ਸਮੇਂ ਤੱਕ ਖ਼ੂਨ ਦੀ ਕਮੀ ਹੋਣ ਨਾਲ ਬੁੱਲ੍ਹਾਂ, ਜੀਭ ਅਤੇ ਅੱਖਾਂ ਦੀਆਂ ਹੇਠਲੀਆਂ ਪਲਕਾਂ ਦੇ ਅੰਦਰਲੇ ਹਿੱਸੇ ਦਾ ਰੰਗ ਫਿੱਕਾ ਜਾਂ ਚਿੱਟਾ ਪੈ ਜਾਂਦਾ ਹੈ। ਕਈ ਵਾਰ ਇਸਨੂੰ ਖ਼ੂਨ ਪਤਲਾ ਹੋਣਾ ਵੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ। ਇਹ ਲੰਬੇ ਸਮੇਂ ਤੋਂ ਖ਼ੂਨ ਵਹਿਣ, ਖ਼ੂਨ ਦੇ ਨਸ਼ਟ ਹੋਣ ਜਾਂ ਇਨਫੈਕਸ਼ਨ ਜਾਂ ਕੈਂਸਰ ਕਾਰਨ ਖ਼ੂਨ ਘੱਟ ਬਣਨ ਕਰਕੇ ਹੋ ਸਕਦਾ ਹੈ। ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਵੱਲੋਂ ਫਿੱਕਾਪਣ ਪਛਾਣਿਆ ਅਤੇ ਯਾਦ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Having a lack of blood (anaemia) for a long time causes the color of the lips, tongue, and the inner side of the lower eyelids to become pale or white. Sometimes this is also called thinning of the blood. This can happen due to prolonged bleeding, destruction of blood, or reduced production of blood due to infection or cancer. Paleness can be recognized and remembered by respondents.</span>`
- **Clinical / Verbal Autopsy Rationale:** Anatomy & pallor overlap: `'ਅੱਖਾਂ ਦੇ ਹੇਠਲੇ ਹਿੱਸੇ'` ('lower part of eyes' / under-eye area instead of inner lower eyelid `'ਹੇਠਲੀ ਪਲਕ ਦੇ ਅੰਦਰਲੇ ਹਿੱਸੇ'`) and `'ਪੀਲਾਪਣ'` (jaundice overlap; prefer `'ਫਿੱਕਾਪਣ'`). (BT note: Note 'ਪੀਲਾਪਣ' in Punjabi means both 'paleness/pallor' and 'yellowness'.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M317. `question / Id10273 / guidance_hint`
- **Item:** `question / Id10273 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">In certain infections such as tetanus, the baby loses the ability to suckle. The mother can recognise this and is able to report such a stoppage if asked carefully. Ask only for deceased who were <1 year. If "NO/DK/Ref", skip to Id10277.</span>`
- **Previous Text:** `<span style="color:blue">ਟੈਟਨਸ ਵਰਗੀਆਂ ਕੁਝ ਲਾਗਾਂ (ਇਨਫੈਕਸ਼ਨਾਂ) ਵਿੱਚ, ਬੱਚਾ ਦੁੱਧ ਚੁੰਘਣ ਦੀ ਸਮਰੱਥਾ ਗੁਆ ਦਿੰਦਾ ਹੈ। ਮਾਂ ਇਸ ਨੂੰ ਪਛਾਣ ਸਕਦੀ ਹੈ ਅਤੇ ਧਿਆਨ ਨਾਲ ਪੁੱਛੇ ਜਾਣ 'ਤੇ ਦੁੱਧ ਛੱਡਣ ਬਾਰੇ ਦੱਸ ਸਕਦੀ ਹੈ। ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਲਈ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ (<1 ਸਾਲ) ਸੀ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ", ਤਾਂ Id10277 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In certain infections (infections) such as tetanus, the baby loses the ability to suckle milk. The mother can recognize this and when probed carefully can report stopping of feeding. Ask solely for deceased persons whose age was less than 1 year (<1 year). If "No/Don't know/Refused to answer", go to Id10277.</span>`
- **Corrected Text:** `<span style="color:blue">ਟੈਟਨਸ ਵਰਗੀਆਂ ਕੁਝ ਲਾਗਾਂ (ਇਨਫੈਕਸ਼ਨਾਂ) ਵਿੱਚ, ਬੱਚਾ ਦੁੱਧ ਚੁੰਘਣ ਦੀ ਸਮਰੱਥਾ ਗੁਆ ਦਿੰਦਾ ਹੈ। ਮਾਂ ਇਸ ਨੂੰ ਪਛਾਣ ਸਕਦੀ ਹੈ ਅਤੇ ਧਿਆਨ ਨਾਲ ਪੁੱਛੇ ਜਾਣ 'ਤੇ ਦੁੱਧ ਛੱਡਣ ਬਾਰੇ ਦੱਸ ਸਕਦੀ ਹੈ। ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਲਈ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ (<1 ਸਾਲ) ਸੀ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ", ਤਾਂ Id10277 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In certain infections (infections) such as tetanus, the baby loses the ability to suckle milk. The mother can recognize this and, when asked carefully, can report the stopping of suckling/breastfeeding. Ask only for those deceased person [singular noun with plural pronoun] whose age was less than 1 year (<1 year). If "No/Don't know/Refused to answer", go to Id10277.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M318. `question / Id10274_units / guidance_hint`
- **Item:** `question / Id10274_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:**
~~~text
<span style="color:blue">Ask only for deceased who were < 1 year old. The number of days after birth the baby stopped sucking is an important indicator to diagnose neonatal tetanus. Probe carefully to get an accurate response. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–11 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 12 months. If the response given was greater than 11 months, confirm the response, and enter “11”. If the respondent can’t recall exactly when the baby stopped suckling, prompt and record according to what is medically relevant to capture. If the baby stopped suckling:.</span>
<span style="color:blue">● within the first day of life - interviewer to enter 0 days;.</span>
<span style="color:blue">● at least by the second day of life – interviewer to enter 3 days.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਲਈ ਪੁੱਛੋ ਜੋ 1 ਸਾਲ ਤੋਂ ਘੱਟ ਉਮਰ ਦੇ ਸਨ। ਜਨਮ ਤੋਂ ਕਿੰਨੇ ਦਿਨਾਂ ਬਾਅਦ ਬੱਚੇ ਨੇ ਦੁੱਧ ਚੁੰਘਣਾ ਬੰਦ ਕਰ ਦਿੱਤਾ, ਇਹ ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਟੈਟਨਸ ਦੀ ਪਛਾਣ ਕਰਨ ਲਈ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਸੰਕੇਤ ਹੈ। ਸਹੀ ਜਵਾਬ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ। ਜਵਾਬ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਇਕਾਈ ਚੁਣੋ - ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0–30 ਦਿਨਾਂ ਜਾਂ 1–11 ਮਹੀਨਿਆਂ ਵਿਚਕਾਰ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਸੰਭਾਵਿਤ ਜਵਾਬ 12 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 11 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ “11” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਇਹ ਠੀਕ ਤਰ੍ਹਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾ ਰਿਹਾ ਕਿ ਬੱਚੇ ਨੇ ਦੁੱਧ ਚੁੰਘਣਾ ਕਦੋਂ ਬੰਦ ਕੀਤਾ ਸੀ, ਤਾਂ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਮਹੱਤਵਪੂਰਨ ਜਾਣਕਾਰੀ ਦਰਜ ਕਰਨ ਲਈ ਸੰਕੇਤ ਦਿਓ ਅਤੇ ਰਿਕਾਰਡ ਕਰੋ। ਜੇਕਰ ਬੱਚੇ ਨੇ ਦੁੱਧ ਚੁੰਘਣਾ ਬੰਦ ਕੀਤਾ:.</span>
<span style="color:blue">● ਜ਼ਿੰਦਗੀ ਦੇ ਪਹਿਲੇ ਦਿਨ ਦੇ ਅੰਦਰ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 0 ਦਿਨ ਦਰਜ ਕਰੇ;.</span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ ਜ਼ਿੰਦਗੀ ਦੇ ਦੂਜੇ ਦਿਨ ਤੱਕ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 3 ਦਿਨ ਦਰਜ ਕਰੇ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask solely for deceased persons who were less than 1 year of age. How many days after birth the baby stopped suckling milk is an important indicator for identifying neonatal tetanus. Probe carefully to obtain an accurate answer. Select the most appropriate unit according to the answer - days or months. A valid answer is between 0–30 days or 1–11 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A plausible answer is less than 12 months. If the given answer was more than 11 months, confirm the answer, and enter “11”. If the respondent cannot recall accurately when the baby stopped suckling milk, prompt and record to capture medically important information. If the baby stopped suckling milk:.</span>
<span style="color:blue">● Within the first day of life - interviewer should enter 0 days;.</span>
<span style="color:blue">● By at least the second day of life – interviewer should enter 3 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਲਈ ਪੁੱਛੋ ਜੋ 1 ਸਾਲ ਤੋਂ ਘੱਟ ਉਮਰ ਦੇ ਸਨ। ਜਨਮ ਤੋਂ ਕਿੰਨੇ ਦਿਨਾਂ ਬਾਅਦ ਬੱਚੇ ਨੇ ਦੁੱਧ ਚੁੰਘਣਾ ਬੰਦ ਕਰ ਦਿੱਤਾ, ਇਹ ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਟੈਟਨਸ ਦੀ ਪਛਾਣ ਕਰਨ ਲਈ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਸੰਕੇਤ ਹੈ। ਸਹੀ ਜਵਾਬ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ। ਜਵਾਬ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਇਕਾਈ ਚੁਣੋ - ਦਿਨ ਜਾਂ ਮਹੀਨੇ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0–30 ਦਿਨਾਂ ਜਾਂ 1–11 ਮਹੀਨਿਆਂ ਵਿਚਕਾਰ ਹੈ। 1 ਦਿਨ ਜਾਂ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਲਈ, “0” ਦਿਨ ਦਰਜ ਕਰੋ। 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। ਸੰਭਾਵਿਤ ਜਵਾਬ 12 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ। ਜੇਕਰ ਦਿੱਤਾ ਗਿਆ ਜਵਾਬ 11 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ “11” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਇਹ ਠੀਕ ਤਰ੍ਹਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾ ਰਿਹਾ ਕਿ ਬੱਚੇ ਨੇ ਦੁੱਧ ਚੁੰਘਣਾ ਕਦੋਂ ਬੰਦ ਕੀਤਾ ਸੀ, ਤਾਂ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਮਹੱਤਵਪੂਰਨ ਜਾਣਕਾਰੀ ਦਰਜ ਕਰਨ ਲਈ ਸੰਕੇਤ ਦਿਓ ਅਤੇ ਰਿਕਾਰਡ ਕਰੋ। ਜੇਕਰ ਬੱਚੇ ਨੇ ਦੁੱਧ ਚੁੰਘਣਾ ਬੰਦ ਕੀਤਾ:</span>
<span style="color:blue">● ਜ਼ਿੰਦਗੀ ਦੇ ਪਹਿਲੇ ਦਿਨ ਦੇ ਅੰਦਰ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 0 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ ਜ਼ਿੰਦਗੀ ਦੇ ਦੂਜੇ ਦਿਨ ਤੱਕ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 3 ਦਿਨ ਦਰਜ ਕਰੇ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask only for those deceased persons who were less than 1 year of age. How many days after birth the baby stopped suckling milk is an important sign for identifying neonatal tetanus. Probe carefully to obtain an accurate answer. Choose the most appropriate unit according to the answer - days or months. A valid answer is between 0–30 days or 1–11 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. The expected/plausible answer is less than 12 months. If the given answer was more than 11 months, confirm the answer, and enter “11”. If the respondent is unable to remember accurately when the baby stopped suckling milk, give cues/prompt and record to capture medically significant information. If the baby stopped suckling milk:</span>
<span style="color:blue">● within the first day of life - interviewer enter 0 days;</span>
<span style="color:blue">● at least by/until the second day of life – interviewer enter 3 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Stray punctuation artifacts `':.'` and `';.'` copied from EN. (BT note: Minor punctuation artifact: ':.', ';.' present in target.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M319. `question / Id10275 / guidance_hint`
- **Item:** `question / Id10275 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Questions Id10275 and Id10276 are to confirm the timing and to identify the onset of convulsions immediately after birth, within the first day of life, which are likely to be associated with some congenital disorders of the brain or other abnormalities of chemicals in the blood. Ask only for deceased who were < 1 year old. Neonates: If "YES", skip to Id10233. Children:  If "YES", skip to Id10223.</span>`
- **Previous Text:** `<span style="color:blue">ਸਵਾਲ Id10275 ਅਤੇ Id10276 ਜਨਮ ਤੋਂ ਤੁਰੰਤ ਬਾਅਦ, ਜ਼ਿੰਦਗੀ ਦੇ ਪਹਿਲੇ ਦਿਨ ਦੌਰਾਨ ਦੌਰੇ (ਫਿੱਟਸ) ਸ਼ੁਰੂ ਹੋਣ ਦੇ ਸਮੇਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਅਤੇ ਪਛਾਣ ਕਰਨ ਲਈ ਹਨ, ਜੋ ਦਿਮਾਗ਼ ਦੀਆਂ ਕੁਝ ਜਨਮਜਾਤ ਬਿਮਾਰੀਆਂ ਜਾਂ ਖ਼ੂਨ ਵਿੱਚ ਰਸਾਇਣਾਂ ਦੀਆਂ ਹੋਰ ਖ਼ਰਾਬੀਆਂ ਨਾਲ ਸੰਬੰਧਿਤ ਹੋ ਸਕਦੇ ਹਨ। ਸਿਰਫ਼ ਉਹਨਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਲਈ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ (< 1 year) ਸੀ। ਨਵਜੰਮੇ ਬੱਚੇ: ਜੇ "ਹਾਂ", ਤਾਂ Id10233 'ਤੇ ਜਾਓ। ਬੱਚੇ: ਜੇ "ਹਾਂ", ਤਾਂ Id10223 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Questions Id10275 and Id10276 are intended to confirm and identify the timing of convulsions (fits) starting during the first day of life immediately after birth, which may be associated with certain congenital brain conditions or other chemical disorders in the blood. Ask solely for deceased persons whose age was less than 1 year (< 1 year). Neonates: If "Yes", go to Id10233. Children: If "Yes", go to Id10223.</span>`
- **Corrected Text:** `<span style="color:blue">ਸਵਾਲ Id10275 ਅਤੇ Id10276 ਜਨਮ ਤੋਂ ਤੁਰੰਤ ਬਾਅਦ, ਜ਼ਿੰਦਗੀ ਦੇ ਪਹਿਲੇ ਦਿਨ ਦੌਰਾਨ ਦੌਰੇ (ਫਿੱਟਸ) ਸ਼ੁਰੂ ਹੋਣ ਦੇ ਸਮੇਂ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਅਤੇ ਪਛਾਣ ਕਰਨ ਲਈ ਹਨ, ਜੋ ਦਿਮਾਗ਼ ਦੀਆਂ ਕੁਝ ਜਨਮਜਾਤ ਬਿਮਾਰੀਆਂ ਜਾਂ ਖ਼ੂਨ ਵਿੱਚ ਰਸਾਇਣਾਂ ਦੀਆਂ ਹੋਰ ਖ਼ਰਾਬੀਆਂ ਨਾਲ ਸੰਬੰਧਿਤ ਹੋ ਸਕਦੇ ਹਨ। ਸਿਰਫ਼ ਉਹਨਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਲਈ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ (< 1 ਸਾਲ) ਸੀ। ਨਵਜੰਮੇ ਬੱਚੇ: ਜੇ "ਹਾਂ", ਤਾਂ Id10233 'ਤੇ ਜਾਓ। ਬੱਚੇ: ਜੇ "ਹਾਂ", ਤਾਂ Id10223 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Questions Id10275 and Id10276 are to confirm and identify the timing of the onset of seizures/convulsions (fits) immediately after birth, during the first day of life, which may be related to certain congenital diseases of the brain or other abnormalities of chemicals in the blood. Ask only for those deceased persons whose age was less than 1 year (< 1 year). Newborns: if "Yes", go to Id10233. Children: if "Yes", go to Id10223.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `year` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Parenthetical English '(< 1 year)' retained.)

### M320. `question / Id10276 / guidance_hint`
- **Item:** `question / Id10276 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Convulsions occurring after the first day of life could be associated with neonatal tetanus. Ask only for deceased who were <1 year old</span>`
- **Previous Text:** `<span style="color:blue">ਜ਼ਿੰਦਗੀ ਦੇ ਪਹਿਲੇ ਦਿਨ ਤੋਂ ਬਾਅਦ ਪੈਣ ਵਾਲੇ ਦੌਰੇ (ਫਿੱਟਸ) ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਟੈਟਨਸ ਨਾਲ ਸੰਬੰਧਿਤ ਹੋ ਸਕਦੇ ਹਨ। ਸਿਰਫ਼ ਉਹਨਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਲਈ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ (<1 year) ਸੀ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Convulsions (fits) occurring after the first day of life may be associated with neonatal tetanus. Ask solely for deceased persons whose age was less than 1 year (<1 year)</span>`
- **Corrected Text:** `<span style="color:blue">ਜ਼ਿੰਦਗੀ ਦੇ ਪਹਿਲੇ ਦਿਨ ਤੋਂ ਬਾਅਦ ਪੈਣ ਵਾਲੇ ਦੌਰੇ (ਫਿੱਟਸ) ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਟੈਟਨਸ ਨਾਲ ਸੰਬੰਧਿਤ ਹੋ ਸਕਦੇ ਹਨ। ਸਿਰਫ਼ ਉਹਨਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਲਈ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ (< 1 ਸਾਲ) ਸੀ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Seizures/convulsions (fits) occurring after the first day of life may be related to neonatal tetanus. Ask only for those deceased persons whose age was less than 1 year (< 1 year)</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `year` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Parenthetical English '(<1 year)' retained.)

### M321. `question / Id10277 / guidance_hint`
- **Item:** `question / Id10277 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The neonate’s body can become stiff and arched backwards in neonatal tetanus. Mothers can recognise this and report when asked. If the respondent has difficulty in understanding this question, demonstrate a stiff body arching backwards. Ask only for deceased who were < 1 year old.</span>`
- **Previous Text:** `<span style="color:blue">ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਟੈਟਨਸ ਵਿੱਚ ਬੱਚੇ ਦਾ ਸਰੀਰ ਆਕੜ ਸਕਦਾ ਹੈ ਅਤੇ ਪਿੱਛੇ ਵੱਲ ਧਨੁਸ਼ ਵਾਂਗ ਮੁੜ ਸਕਦਾ ਹੈ। ਮਾਵਾਂ ਇਸ ਨੂੰ ਪਛਾਣ ਸਕਦੀਆਂ ਹਨ ਅਤੇ ਪੁੱਛੇ ਜਾਣ 'ਤੇ ਦੱਸ ਸਕਦੀਆਂ ਹਨ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨੂੰ ਇਹ ਸਵਾਲ ਸਮਝਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਆਉਂਦੀ ਹੈ, ਤਾਂ ਸਰੀਰ ਨੂੰ ਆਕੜ ਕੇ ਪਿੱਛੇ ਵੱਲ ਮੁੜਨ ਦਾ ਤਰੀਕਾ ਕਰਕੇ ਦਿਖਾਓ। ਸਿਰਫ਼ ਉਹਨਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਲਈ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ (< 1 year) ਸੀ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In neonatal tetanus the baby's body may stiffen and arch backward like a bow. Mothers can recognize this and report it when asked. If the respondent has difficulty understanding this question, demonstrate how the body stiffens and bends backward. Ask solely for deceased persons whose age was less than 1 year (< 1 year).</span>`
- **Corrected Text:** `<span style="color:blue">ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਟੈਟਨਸ ਵਿੱਚ ਬੱਚੇ ਦਾ ਸਰੀਰ ਆਕੜ ਸਕਦਾ ਹੈ ਅਤੇ ਪਿੱਛੇ ਵੱਲ ਧਨੁਸ਼ ਵਾਂਗ ਮੁੜ ਸਕਦਾ ਹੈ। ਮਾਵਾਂ ਇਸ ਨੂੰ ਪਛਾਣ ਸਕਦੀਆਂ ਹਨ ਅਤੇ ਪੁੱਛੇ ਜਾਣ 'ਤੇ ਦੱਸ ਸਕਦੀਆਂ ਹਨ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਇਹ ਸਵਾਲ ਸਮਝਣ ਵਿੱਚ ਮੁਸ਼ਕਲ ਆਉਂਦੀ ਹੈ, ਤਾਂ ਸਰੀਰ ਨੂੰ ਆਕੜ ਕੇ ਪਿੱਛੇ ਵੱਲ ਮੁੜਨ ਦਾ ਤਰੀਕਾ ਕਰਕੇ ਦਿਖਾਓ। ਸਿਰਫ਼ ਉਹਨਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਲਈ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ (< 1 ਸਾਲ) ਸੀ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In neonatal tetanus, the baby's body may stiffen and arch/bend backward like a bow. Mothers can recognize this and report it when asked. If the respondent has difficulty understanding this question, demonstrate the manner in which the body stiffens and bends backward. Ask only for those deceased persons whose age was less than 1 year (< 1 year).</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `year` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. Punjabi oblique-case grammar error before postposition: `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨੂੰ'` -> `'ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ'`. (BT note: Parenthetical English '(< 1 year)' retained; minor grammar 'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਨੂੰ' -> 'ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ'.)

### M322. `question / Id10278 / guidance_hint`
- **Item:** `question / Id10278 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Fontanelle is the soft spot toward the front of an baby/infant's head which can get swollen and raised when there is an infection of the brain. Bulging means that it was swollen and pushed out and tense when the infant was in a sitting position. Mothers can recognise and report this correctly if it was present. Probe carefully in order to get an accurate response.  Ask only for deceased who were < 1 year old. For Children: If "YES", skip to Id10354. For Neonate: If "YES", skip to id10281.</span>`
- **Previous Text:** `<span style="color:blue">ਤਾਲੂ (ਫੌਂਟਾਨੇਲ) ਬੱਚੇ/ਨਿਆਣੇ ਦੇ ਸਿਰ ਦੇ ਅਗਲੇ ਪਾਸੇ ਦਾ ਨਰਮ ਹਿੱਸਾ ਹੁੰਦਾ ਹੈ ਜੋ ਦਿਮਾਗ਼ ਦੀ ਲਾਗ (ਇਨਫੈਕਸ਼ਨ) ਹੋਣ 'ਤੇ ਸੁੱਜ ਸਕਦਾ ਹੈ ਅਤੇ ਉੱਭਰ ਸਕਦਾ ਹੈ। ਉੱਭਰਨ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਜਦੋਂ ਬੱਚਾ ਬੈਠੀ ਸਥਿਤੀ ਵਿੱਚ ਸੀ ਤਾਂ ਇਹ ਸੁੱਜਿਆ ਹੋਇਆ, ਬਾਹਰ ਨਿਕਲਿਆ ਹੋਇਆ ਅਤੇ ਤਣਿਆ ਹੋਇਆ ਸੀ। ਮਾਵਾਂ ਇਸ ਨੂੰ ਪਛਾਣ ਸਕਦੀਆਂ ਹਨ ਅਤੇ ਜੇਕਰ ਇਹ ਮੌਜੂਦ ਸੀ ਤਾਂ ਸਹੀ ਜਾਣਕਾਰੀ ਦੇ ਸਕਦੀਆਂ ਹਨ। ਸਹੀ ਜਵਾਬ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ। ਸਿਰਫ਼ ਉਹਨਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਲਈ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ (< 1 year) ਸੀ। ਬੱਚਿਆਂ ਲਈ: ਜੇ "ਹਾਂ", ਤਾਂ Id10354 'ਤੇ ਜਾਓ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ: ਜੇ "ਹਾਂ", ਤਾਂ id10281 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Fontanelle (fontanelle) is the soft area on the front part of an infant's/baby's head that can swell and bulge when there is brain infection (infection). Bulging means that when the baby was in a sitting position it was swollen, protruding outward, and tense. Mothers can recognize this and give accurate information if it was present. Probe carefully to obtain an accurate answer. Ask solely for deceased persons whose age was less than 1 year (< 1 year). For children: If "Yes", go to Id10354. For neonates: If "Yes", go to id10281.</span>`
- **Corrected Text:** `<span style="color:blue">ਤਾਲੂ (ਫੌਂਟਾਨੇਲ) ਬੱਚੇ/ਨਿਆਣੇ ਦੇ ਸਿਰ ਦੇ ਅਗਲੇ ਪਾਸੇ ਦਾ ਨਰਮ ਹਿੱਸਾ ਹੁੰਦਾ ਹੈ ਜੋ ਦਿਮਾਗ਼ ਦੀ ਲਾਗ (ਇਨਫੈਕਸ਼ਨ) ਹੋਣ 'ਤੇ ਸੁੱਜ ਸਕਦਾ ਹੈ ਅਤੇ ਉੱਭਰ ਸਕਦਾ ਹੈ। ਉੱਭਰਨ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਜਦੋਂ ਬੱਚਾ ਬੈਠੀ ਸਥਿਤੀ ਵਿੱਚ ਸੀ ਤਾਂ ਇਹ ਸੁੱਜਿਆ ਹੋਇਆ, ਬਾਹਰ ਨਿਕਲਿਆ ਹੋਇਆ ਅਤੇ ਤਣਿਆ ਹੋਇਆ ਸੀ। ਮਾਵਾਂ ਇਸ ਨੂੰ ਪਛਾਣ ਸਕਦੀਆਂ ਹਨ ਅਤੇ ਜੇਕਰ ਇਹ ਮੌਜੂਦ ਸੀ ਤਾਂ ਸਹੀ ਜਾਣਕਾਰੀ ਦੇ ਸਕਦੀਆਂ ਹਨ। ਸਹੀ ਜਵਾਬ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ। ਸਿਰਫ਼ ਉਹਨਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਲਈ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ (< 1 ਸਾਲ) ਸੀ। ਬੱਚਿਆਂ ਲਈ: ਜੇ "ਹਾਂ", ਤਾਂ Id10354 'ਤੇ ਜਾਓ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ: ਜੇ "ਹਾਂ", ਤਾਂ Id10281 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The fontanelle (fontanelle) is the soft part at the front of a child's/infant's head, which can swell and bulge when there is a brain infection (infection). Bulging means that when the baby was in a sitting position, it was swollen, protruding outward, and tense/stretched. Mothers can recognize this and provide accurate information if it was present. Probe carefully to obtain an accurate answer. Ask only for those deceased persons whose age was less than 1 year (< 1 year). For children: if "Yes", go to Id10354. For newborns: if "Yes", go to Id10281.</span>`
- **Clinical / Verbal Autopsy Rationale:** ID code casing mismatch (copied WHO EN) + raw Latin: uses lowercase `'id10281'` instead of `'Id10281'`, and retains raw `'(< 1 year)'`. Retains raw English/Latin token(s) `year` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Parenthetical English '(< 1 year)' retained; lowercase 'id10281' in neonate skip target.)

### M323. `question / Id10279 / guidance_hint`
- **Item:** `question / Id10279 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">A sunken fontanelle, or the soft spot in the front of the head, is a sign of serious dehydration. This may be a difficult sign for the mother or caregiver to notice or recall. However, if probed carefully they can respond correctly. Ask only for deceased who were < 1 year old.</span>`
- **Previous Text:** `<span style="color:blue">ਧਸਿਆ ਹੋਇਆ ਤਾਲੂ, ਜਾਂ ਸਿਰ ਦੇ ਅਗਲੇ ਪਾਸੇ ਦਾ ਨਰਮ ਹਿੱਸਾ, ਪਾਣੀ ਦੀ ਭਾਰੀ ਕਮੀ (ਡੀਹਾਈਡ੍ਰੇਸ਼ਨ) ਦਾ ਸੰਕੇਤ ਹੁੰਦਾ ਹੈ। ਮਾਂ ਜਾਂ ਦੇਖਭਾਲ ਕਰਨ ਵਾਲੇ ਲਈ ਇਸ ਲੱਛਣ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖਣਾ ਜਾਂ ਯਾਦ ਕਰਨਾ ਮੁਸ਼ਕਲ ਹੋ ਸਕਦਾ ਹੈ। ਹਾਲਾਂਕਿ, ਜੇਕਰ ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕੀਤੀ ਜਾਵੇ ਤਾਂ ਉਹ ਸਹੀ ਜਵਾਬ ਦੇ ਸਕਦੇ ਹਨ। ਸਿਰਫ਼ ਉਹਨਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਲਈ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ (< 1 year) ਸੀ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">A sunken fontanelle, or soft spot on the front part of the head, is a sign of severe water depletion (dehydration). It may be difficult for the mother or caregiver to notice or recall this sign. However, if probed carefully they can give an accurate answer. Ask solely for deceased persons whose age was less than 1 year (< 1 year).</span>`
- **Corrected Text:** `<span style="color:blue">ਧਸਿਆ ਹੋਇਆ ਤਾਲੂ, ਜਾਂ ਸਿਰ ਦੇ ਅਗਲੇ ਪਾਸੇ ਦਾ ਨਰਮ ਹਿੱਸਾ, ਪਾਣੀ ਦੀ ਭਾਰੀ ਕਮੀ (ਡੀਹਾਈਡ੍ਰੇਸ਼ਨ) ਦਾ ਸੰਕੇਤ ਹੁੰਦਾ ਹੈ। ਮਾਂ ਜਾਂ ਦੇਖਭਾਲ ਕਰਨ ਵਾਲੇ ਲਈ ਇਸ ਲੱਛਣ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖਣਾ ਜਾਂ ਯਾਦ ਕਰਨਾ ਮੁਸ਼ਕਲ ਹੋ ਸਕਦਾ ਹੈ। ਹਾਲਾਂਕਿ, ਜੇਕਰ ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕੀਤੀ ਜਾਵੇ ਤਾਂ ਉਹ ਸਹੀ ਜਵਾਬ ਦੇ ਸਕਦੇ ਹਨ। ਸਿਰਫ਼ ਉਹਨਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਲਈ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ (< 1 ਸਾਲ) ਸੀ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A sunken fontanelle, or the soft part at the front of the head, is a sign of severe lack of water (dehydration). It may be difficult for the mother or caregiver to notice or remember this symptom. However, if probed carefully, they can give an accurate answer. Ask only for those deceased persons whose age was less than 1 year (< 1 year).</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `year` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Parenthetical English '(< 1 year)' retained.)

### M324. `question / Id10281 / guidance_hint`
- **Item:** `question / Id10281 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Unconsciousness means the complete inability to arouse the neonate with no movement except for breathing. The child does not respond even to physical stimuli including pain. Sick neonates could be sleeping for long periods, but need to check if they could not be aroused even for feeding. The identification of unconsciousness is largely in regard to its suggestion of brain or central nervous system disease or disorder. A short period of unconsciousness usually precedes death. In the case of neonates, delineating unconsciousness as a specific symptom of brain or nervous system involvement is difficult. If "NO/DK/Ref" to Id10281, skip to Id10284</span>`
- **Previous Text:** `<span style="color:blue">ਬੇਹੋਸ਼ੀ ਦਾ ਮਤਲਬ ਹੈ ਨਵਜੰਮੇ ਬੱਚੇ ਨੂੰ ਜਗਾਉਣ ਵਿੱਚ ਪੂਰੀ ਤਰ੍ਹਾਂ ਅਸਮਰੱਥ ਹੋਣਾ, ਜਿਸ ਵਿੱਚ ਸਾਹ ਤੋਂ ਇਲਾਵਾ ਸਰੀਰ ਵਿੱਚ ਕੋਈ ਹਰਕਤ ਨਹੀਂ ਹੁੰਦੀ। ਬੱਚਾ ਦਰਦ ਸਮੇਤ ਕਿਸੇ ਵੀ ਸਰੀਰਕ ਛੂਹਣ 'ਤੇ ਕੋਈ ਹੁੰਗਾਰਾ ਨਹੀਂ ਦਿੰਦਾ। ਬਿਮਾਰ ਨਵਜੰਮੇ ਬੱਚੇ ਲੰਬੇ ਸਮੇਂ ਲਈ ਸੌਂ ਸਕਦੇ ਹਨ, ਪਰ ਇਹ ਪਤਾ ਕਰਨ ਦੀ ਲੋੜ ਹੈ ਕਿ ਕੀ ਉਨ੍ਹਾਂ ਨੂੰ ਦੁੱਧ ਪਿਲਾਉਣ ਲਈ ਵੀ ਨਹੀਂ ਜਗਾਇਆ ਜਾ ਸਕਿਆ ਸੀ। ਬੇਹੋਸ਼ੀ ਦੀ ਪਛਾਣ ਮੁੱਖ ਤੌਰ 'ਤੇ ਦਿਮਾਗ ਜਾਂ ਨਾੜੀ ਪ੍ਰਣਾਲੀ (ਨਰਵਸ ਸਿਸਟਮ) ਦੀ ਬਿਮਾਰੀ ਜਾਂ ਵਿਗਾੜ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੀ ਹੈ। ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਆਮ ਤੌਰ 'ਤੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਬੇਹੋਸ਼ੀ ਹੁੰਦੀ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਬੇਹੋਸ਼ੀ ਨੂੰ ਦਿਮਾਗ ਜਾਂ ਨਾੜੀ ਪ੍ਰਣਾਲੀ ਦੇ ਅਸਰ ਦੇ ਇੱਕ ਖ਼ਾਸ ਲੱਛਣ ਵਜੋਂ ਪਛਾਣਨਾ ਔਖਾ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ Id10281 ਦਾ ਜਵਾਬ "NO/DK/Ref" ਹੈ, ਤਾਂ Id10284 'ਤੇ ਜਾਓ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Unconsciousness means being completely unable to wake the neonate, with no movement in the body other than breathing. The baby gives no response to any physical touch, including pain. Sick neonates may sleep for long periods, however it needs to be checked whether they could not be woken even for feeding milk. Identification of unconsciousness points primarily toward a disease or disorder of the brain or nervous system (nervous system). Brief unconsciousness usually occurs prior to death. In the case of neonates, it is difficult to identify unconsciousness as a specific sign of brain or nervous system involvement. If the answer to Id10281 is "NO/DK/Ref", go to Id10284</span>`
- **Corrected Text:** `<span style="color:blue">ਬੇਹੋਸ਼ੀ ਦਾ ਮਤਲਬ ਹੈ ਨਵਜੰਮੇ ਬੱਚੇ ਨੂੰ ਜਗਾਉਣ ਵਿੱਚ ਪੂਰੀ ਤਰ੍ਹਾਂ ਅਸਮਰੱਥ ਹੋਣਾ, ਜਿਸ ਵਿੱਚ ਸਾਹ ਤੋਂ ਇਲਾਵਾ ਸਰੀਰ ਵਿੱਚ ਕੋਈ ਹਰਕਤ ਨਹੀਂ ਹੁੰਦੀ। ਬੱਚਾ ਦਰਦ ਸਮੇਤ ਕਿਸੇ ਵੀ ਸਰੀਰਕ ਛੂਹਣ 'ਤੇ ਕੋਈ ਹੁੰਗਾਰਾ ਨਹੀਂ ਦਿੰਦਾ। ਬਿਮਾਰ ਨਵਜੰਮੇ ਬੱਚੇ ਲੰਬੇ ਸਮੇਂ ਲਈ ਸੌਂ ਸਕਦੇ ਹਨ, ਪਰ ਇਹ ਪਤਾ ਕਰਨ ਦੀ ਲੋੜ ਹੈ ਕਿ ਕੀ ਉਨ੍ਹਾਂ ਨੂੰ ਦੁੱਧ ਪਿਲਾਉਣ ਲਈ ਵੀ ਨਹੀਂ ਜਗਾਇਆ ਜਾ ਸਕਿਆ ਸੀ। ਬੇਹੋਸ਼ੀ ਦੀ ਪਛਾਣ ਮੁੱਖ ਤੌਰ 'ਤੇ ਦਿਮਾਗ ਜਾਂ ਨਾੜੀ ਪ੍ਰਣਾਲੀ (ਨਰਵਸ ਸਿਸਟਮ) ਦੀ ਬਿਮਾਰੀ ਜਾਂ ਵਿਗਾੜ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੀ ਹੈ। ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਆਮ ਤੌਰ 'ਤੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਬੇਹੋਸ਼ੀ ਹੁੰਦੀ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਬੇਹੋਸ਼ੀ ਨੂੰ ਦਿਮਾਗ ਜਾਂ ਨਾੜੀ ਪ੍ਰਣਾਲੀ ਦੇ ਅਸਰ ਦੇ ਇੱਕ ਖ਼ਾਸ ਲੱਛਣ ਵਜੋਂ ਪਛਾਣਨਾ ਔਖਾ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ Id10281 ਦਾ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10284 'ਤੇ ਜਾਓ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Unconsciousness means being completely unable to wake the newborn baby, in which there is no movement in the body other than breath. The baby gives no response to any physical touch, including pain. Sick newborns may sleep for long periods, but it needs to be determined whether they could not be awakened even for feeding milk. Identification of unconsciousness mainly points toward a disease or disorder of the brain or nervous system (nervous system). Usually there is unconsciousness for a short period before death. In the case of newborns, it is difficult to identify unconsciousness as a specific sign of brain or nervous system involvement. If the answer to Id10281 is "No/Don't know/Refused to answer", go to Id10284</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `NO/DK/Ref` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: English '"NO/DK/Ref"' retained.)

### M325. `question / Id10282 / guidance_hint`
- **Item:** `question / Id10282 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Unconsciousness means the complete inability to arouse the neonate with no movement except for breathing. The child does not respond even to physical stimuli including pain. Sick neonates could be sleeping for long periods, but need to check if they could not be aroused even for feeding. The identification of unconsciousness is largely in regard to its suggestion of brain or central nervous system disease or disorder. A short period of unconsciousness usually precedes death. In the case of neonates, delineating unconsciousness as a specific symptom of brain or nervous system involvement is difficult. If "YES" to Id10282, skip to Id10284.</span>`
- **Previous Text:** `<span style="color:blue">ਬੇਹੋਸ਼ੀ ਦਾ ਮਤਲਬ ਹੈ ਨਵਜੰਮੇ ਬੱਚੇ ਨੂੰ ਜਗਾਉਣ ਵਿੱਚ ਪੂਰੀ ਤਰ੍ਹਾਂ ਅਸਮਰੱਥ ਹੋਣਾ, ਜਿਸ ਵਿੱਚ ਸਾਹ ਤੋਂ ਇਲਾਵਾ ਸਰੀਰ ਵਿੱਚ ਕੋਈ ਹਰਕਤ ਨਹੀਂ ਹੁੰਦੀ। ਬੱਚਾ ਦਰਦ ਸਮੇਤ ਕਿਸੇ ਵੀ ਸਰੀਰਕ ਛੂਹਣ 'ਤੇ ਕੋਈ ਹੁੰਗਾਰਾ ਨਹੀਂ ਦਿੰਦਾ। ਬਿਮਾਰ ਨਵਜੰਮੇ ਬੱਚੇ ਲੰਬੇ ਸਮੇਂ ਲਈ ਸੌਂ ਸਕਦੇ ਹਨ, ਪਰ ਇਹ ਪਤਾ ਕਰਨ ਦੀ ਲੋੜ ਹੈ ਕਿ ਕੀ ਉਨ੍ਹਾਂ ਨੂੰ ਦੁੱਧ ਪਿਲਾਉਣ ਲਈ ਵੀ ਨਹੀਂ ਜਗਾਇਆ ਜਾ ਸਕਿਆ ਸੀ। ਬੇਹੋਸ਼ੀ ਦੀ ਪਛਾਣ ਮੁੱਖ ਤੌਰ 'ਤੇ ਦਿਮਾਗ ਜਾਂ ਨਾੜੀ ਪ੍ਰਣਾਲੀ (ਨਰਵਸ ਸਿਸਟਮ) ਦੀ ਬਿਮਾਰੀ ਜਾਂ ਵਿਗਾੜ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੀ ਹੈ। ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਆਮ ਤੌਰ 'ਤੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਬੇਹੋਸ਼ੀ ਹੁੰਦੀ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਬੇਹੋਸ਼ੀ ਨੂੰ ਦਿਮਾਗ ਜਾਂ ਨਾੜੀ ਪ੍ਰਣਾਲੀ ਦੇ ਅਸਰ ਦੇ ਇੱਕ ਖ਼ਾਸ ਲੱਛਣ ਵਜੋਂ ਪਛਾਣਨਾ ਔਖਾ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ Id10282 ਦਾ ਜਵਾਬ "YES" ਹੈ, ਤਾਂ Id10284 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Unconsciousness means being completely unable to wake the neonate, with no movement in the body other than breathing. The baby gives no response to any physical touch, including pain. Sick neonates may sleep for long periods, however it needs to be checked whether they could not be woken even for feeding milk. Identification of unconsciousness points primarily toward a disease or disorder of the brain or nervous system (nervous system). Brief unconsciousness usually occurs prior to death. In the case of neonates, it is difficult to identify unconsciousness as a specific sign of brain or nervous system involvement. If the answer to Id10282 is "YES", go to Id10284.</span>`
- **Corrected Text:** `<span style="color:blue">ਬੇਹੋਸ਼ੀ ਦਾ ਮਤਲਬ ਹੈ ਨਵਜੰਮੇ ਬੱਚੇ ਨੂੰ ਜਗਾਉਣ ਵਿੱਚ ਪੂਰੀ ਤਰ੍ਹਾਂ ਅਸਮਰੱਥ ਹੋਣਾ, ਜਿਸ ਵਿੱਚ ਸਾਹ ਤੋਂ ਇਲਾਵਾ ਸਰੀਰ ਵਿੱਚ ਕੋਈ ਹਰਕਤ ਨਹੀਂ ਹੁੰਦੀ। ਬੱਚਾ ਦਰਦ ਸਮੇਤ ਕਿਸੇ ਵੀ ਸਰੀਰਕ ਛੂਹਣ 'ਤੇ ਕੋਈ ਹੁੰਗਾਰਾ ਨਹੀਂ ਦਿੰਦਾ। ਬਿਮਾਰ ਨਵਜੰਮੇ ਬੱਚੇ ਲੰਬੇ ਸਮੇਂ ਲਈ ਸੌਂ ਸਕਦੇ ਹਨ, ਪਰ ਇਹ ਪਤਾ ਕਰਨ ਦੀ ਲੋੜ ਹੈ ਕਿ ਕੀ ਉਨ੍ਹਾਂ ਨੂੰ ਦੁੱਧ ਪਿਲਾਉਣ ਲਈ ਵੀ ਨਹੀਂ ਜਗਾਇਆ ਜਾ ਸਕਿਆ ਸੀ। ਬੇਹੋਸ਼ੀ ਦੀ ਪਛਾਣ ਮੁੱਖ ਤੌਰ 'ਤੇ ਦਿਮਾਗ ਜਾਂ ਨਾੜੀ ਪ੍ਰਣਾਲੀ (ਨਰਵਸ ਸਿਸਟਮ) ਦੀ ਬਿਮਾਰੀ ਜਾਂ ਵਿਗਾੜ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੀ ਹੈ। ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਆਮ ਤੌਰ 'ਤੇ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਬੇਹੋਸ਼ੀ ਹੁੰਦੀ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਬੇਹੋਸ਼ੀ ਨੂੰ ਦਿਮਾਗ ਜਾਂ ਨਾੜੀ ਪ੍ਰਣਾਲੀ ਦੇ ਅਸਰ ਦੇ ਇੱਕ ਖ਼ਾਸ ਲੱਛਣ ਵਜੋਂ ਪਛਾਣਨਾ ਔਖਾ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ Id10282 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10284 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Unconsciousness means being completely unable to wake the newborn baby, in which there is no movement in the body other than breath. The baby gives no response to any physical touch, including pain. Sick newborns may sleep for long periods, but it needs to be determined whether they could not be awakened even for feeding milk. Identification of unconsciousness mainly points toward a disease or disorder of the brain or nervous system (nervous system). Usually there is unconsciousness for a short period before death. In the case of newborns, it is difficult to identify unconsciousness as a specific sign of brain or nervous system involvement. If the answer to Id10282 is "Yes", go to Id10284.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `YES` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: English '"YES"' retained.)

### M326. `question / Id10283 / guidance_hint`
- **Item:** `question / Id10283 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Unconsciousness means the complete inability to arouse the neonate with no movement except for breathing. The child does not respond even to physical stimuli including pain. Sick neonates could be sleeping for long periods, but need to check if they could not be aroused even for feeding. The identification of unconsciousness is largely in regard to its suggestion of brain or central nervous system disease or disorder. A short period of unconsciousness usually precedes death. In the case of neonates, delineating unconsciousness as a specific symptom of brain or nervous system involvement is difficult. If "NO/DK/Ref" to Id10281, skip to Id10284. If "YES" to Id10282, skip to Id10284.</span>`
- **Previous Text:** `<span style="color:blue">ਬੇਹੋਸ਼ੀ ਦਾ ਮਤਲਬ ਹੈ ਨਵਜੰਮੇ ਬੱਚੇ ਨੂੰ ਜਗਾਉਣ ਵਿੱਚ ਪੂਰੀ ਤਰ੍ਹਾਂ ਅਸਮਰੱਥ ਹੋਣਾ ਜਿਸ ਵਿੱਚ ਸਾਹ ਲੈਣ ਤੋਂ ਇਲਾਵਾ ਕੋਈ ਹਿਲਜੁਲ ਨਹੀਂ ਹੁੰਦੀ। ਬੱਚਾ ਦਰਦ ਸਮੇਤ ਕਿਸੇ ਵੀ ਸਰੀਰਕ ਹਰਕਤ ਪ੍ਰਤੀ ਕੋਈ ਪ੍ਰਤੀਕਿਰਿਆ ਨਹੀਂ ਦਿੰਦਾ। ਬਿਮਾਰ ਨਵਜੰਮੇ ਬੱਚੇ ਲੰਬੇ ਸਮੇਂ ਲਈ ਸੌਂ ਸਕਦੇ ਹਨ, ਪਰ ਇਹ ਦੇਖਣ ਦੀ ਲੋੜ ਹੈ ਕਿ ਕੀ ਉਹਨਾਂ ਨੂੰ ਦੁੱਧ ਚੁੰਘਾਉਣ ਲਈ ਵੀ ਜਗਾਇਆ ਨਹੀਂ ਜਾ ਸਕਦਾ ਸੀ। ਬੇਹੋਸ਼ੀ ਦੀ ਪਛਾਣ ਮੁੱਖ ਤੌਰ 'ਤੇ ਦਿਮਾਗ ਜਾਂ ਕੇਂਦਰੀ ਨਾੜੀ ਪ੍ਰਣਾਲੀ ਦੀ ਬਿਮਾਰੀ ਜਾਂ ਵਿਕਾਰ ਦੇ ਸੰਕੇਤ ਵਜੋਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਬੇਹੋਸ਼ੀ ਹੁੰਦੀ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਦਿਮਾਗ ਜਾਂ ਨਾੜੀ ਪ੍ਰਣਾਲੀ ਦੇ ਸ਼ਾਮਲ ਹੋਣ ਦੇ ਇੱਕ ਖਾਸ ਲੱਛਣ ਵਜੋਂ ਬੇਹੋਸ਼ੀ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰਨਾ ਮੁਸ਼ਕਲ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ Id10281 ਦਾ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10284 'ਤੇ ਜਾਓ। ਜੇਕਰ Id10282 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10284 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Unconsciousness means being completely unable to wake the neonate, with no movement other than breathing. The baby gives no reaction to any physical stimulus, including pain. Sick neonates may sleep for long periods, however it needs to be seen whether they could not be woken even for breastfeeding. Unconsciousness is identified primarily as a sign of a disease or disorder of the brain or central nervous system. Brief unconsciousness usually occurs prior to death. In the case of neonates, it is difficult to clarify unconsciousness as a specific sign of brain or nervous system involvement. If the answer to Id10281 is "No/Don't know/Refused to answer", go to Id10284. If the answer to Id10282 is "Yes", go to Id10284.</span>`
- **Corrected Text:** `<span style="color:blue">ਬੇਹੋਸ਼ੀ ਦਾ ਮਤਲਬ ਹੈ ਨਵਜੰਮੇ ਬੱਚੇ ਨੂੰ ਜਗਾਉਣ ਵਿੱਚ ਪੂਰੀ ਤਰ੍ਹਾਂ ਅਸਮਰੱਥ ਹੋਣਾ ਜਿਸ ਵਿੱਚ ਸਾਹ ਲੈਣ ਤੋਂ ਇਲਾਵਾ ਕੋਈ ਹਿਲਜੁਲ ਨਹੀਂ ਹੁੰਦੀ। ਬੱਚਾ ਦਰਦ ਸਮੇਤ ਕਿਸੇ ਵੀ ਸਰੀਰਕ ਹਰਕਤ ਪ੍ਰਤੀ ਕੋਈ ਪ੍ਰਤੀਕਿਰਿਆ ਨਹੀਂ ਦਿੰਦਾ। ਬਿਮਾਰ ਨਵਜੰਮੇ ਬੱਚੇ ਲੰਬੇ ਸਮੇਂ ਲਈ ਸੌਂ ਸਕਦੇ ਹਨ, ਪਰ ਇਹ ਦੇਖਣ ਦੀ ਲੋੜ ਹੈ ਕਿ ਕੀ ਉਹਨਾਂ ਨੂੰ ਦੁੱਧ ਚੁੰਘਾਉਣ ਲਈ ਵੀ ਜਗਾਇਆ ਨਹੀਂ ਜਾ ਸਕਦਾ ਸੀ। ਬੇਹੋਸ਼ੀ ਦੀ ਪਛਾਣ ਮੁੱਖ ਤੌਰ 'ਤੇ ਦਿਮਾਗ ਜਾਂ ਕੇਂਦਰੀ ਨਾੜੀ ਪ੍ਰਣਾਲੀ ਦੀ ਬਿਮਾਰੀ ਜਾਂ ਵਿਕਾਰ ਦੇ ਸੰਕੇਤ ਵਜੋਂ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਥੋੜ੍ਹੇ ਸਮੇਂ ਲਈ ਬੇਹੋਸ਼ੀ ਹੁੰਦੀ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਦਿਮਾਗ ਜਾਂ ਨਾੜੀ ਪ੍ਰਣਾਲੀ ਦੇ ਸ਼ਾਮਲ ਹੋਣ ਦੇ ਇੱਕ ਖਾਸ ਲੱਛਣ ਵਜੋਂ ਬੇਹੋਸ਼ੀ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰਨਾ ਮੁਸ਼ਕਲ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ Id10281 ਦਾ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10284 'ਤੇ ਜਾਓ। ਜੇਕਰ Id10282 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10284 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Unconsciousness means being completely unable to wake the newborn baby, in which there is no movement other than breathing. The baby gives no reaction to any physical movement/stimulus, including pain. Sick newborns may sleep for long periods, but it needs to be seen whether they could not be awakened even for breastfeeding. Unconsciousness is mainly identified as a sign of a disease or disorder of the brain or central nervous system. Usually there is unconsciousness for a short period before death. In the case of newborns, it is difficult to clarify/distinguish unconsciousness as a specific sign of brain or nervous system involvement. If the answer to Id10281 is "No/Don't know/Refused to answer", go to Id10284. If the answer to Id10282 is "Yes", go to Id10284.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M327. `question / Id10294 / guidance_hint`
- **Item:** `question / Id10294 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">A swelling or lump in the breast that remains unresolved over a period of weeks during the period leading to death is a significant sign of potential cancer of the breast. This usually occurs in middle aged or elderly women. Although this is an internal sign, and hence may not be directly observed by respondents, this condition may have been brought to the notice of female caregivers in the family, and may trigger an attempt to seek health care. In some instances, the growth in the breast may break through the skin and cause a non healing ulcer. This is an openly observable sign, and is usually brought to the attention of caregivers, to clean and dress the wound. Hence, there is a high likelihood of recall when present. Also, there may have been an attempt to seek health care, with the potential for a medical opinion as to diagnosis. Clarify these aspects, and record all details in relevant sections of the questionnaire.</span>`
- **Previous Text:** `<span style="color:blue">ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਹਫ਼ਤਿਆਂ ਦੌਰਾਨ ਛਾਤੀ ਵਿੱਚ ਸੋਜ ਜਾਂ ਗੰਢ (ਗਿਲਟੀ) ਦਾ ਠੀਕ ਨਾ ਹੋਣਾ ਛਾਤੀ ਦੇ ਸੰਭਾਵੀ ਕੈਂਸਰ ਦਾ ਇੱਕ ਵੱਡਾ ਲੱਛਣ ਹੈ। ਇਹ ਆਮ ਤੌਰ 'ਤੇ ਅੱਧਖੜ੍ਹ ਜਾਂ ਬਜ਼ੁਰਗ ਔਰਤਾਂ ਵਿੱਚ ਹੁੰਦਾ ਹੈ। ਹਾਲਾਂਕਿ ਇਹ ਇੱਕ ਅੰਦਰੂਨੀ ਲੱਛਣ ਹੈ, ਅਤੇ ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਉੱਤਰਦਾਤਾਵਾਂ ਦੁਆਰਾ ਸਿੱਧੇ ਤੌਰ 'ਤੇ ਨਾ ਦੇਖਿਆ ਗਿਆ ਹੋਵੇ, ਪਰ ਇਹ ਸਥਿਤੀ ਪਰਿਵਾਰ ਦੀਆਂ ਮਹਿਲਾ ਦੇਖਭਾਲ ਕਰਨ ਵਾਲਿਆਂ ਦੇ ਧਿਆਨ ਵਿੱਚ ਆਈ ਹੋ ਸਕਦੀ ਹੈ, ਅਤੇ ਡਾਕਟਰੀ ਇਲਾਜ ਲੈਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਗਈ ਹੋ ਸਕਦੀ ਹੈ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਛਾਤੀ ਦੀ ਗਿਲਟੀ ਚਮੜੀ ਨੂੰ ਪਾੜ ਸਕਦੀ ਹੈ ਅਤੇ ਇੱਕ ਨਾ ਭਰਨ ਵਾਲਾ ਜ਼ਖ਼ਮ (ਛਾਲਾ) ਬਣਾ ਸਕਦੀ ਹੈ। ਇਹ ਸਾਫ਼ ਦਿਖਾਈ ਦੇਣ ਵਾਲਾ ਲੱਛਣ ਹੈ, ਅਤੇ ਜ਼ਖ਼ਮ ਨੂੰ ਸਾਫ਼ ਕਰਨ ਅਤੇ ਪੱਟੀ ਕਰਨ ਲਈ ਆਮ ਤੌਰ 'ਤੇ ਦੇਖਭਾਲ ਕਰਨ ਵਾਲਿਆਂ ਦੇ ਧਿਆਨ ਵਿੱਚ ਆਉਂਦਾ ਹੈ। ਇਸ ਲਈ, ਜੇਕਰ ਇਹ ਮੌਜੂਦ ਸੀ ਤਾਂ ਇਸ ਦੇ ਯਾਦ ਰਹਿਣ ਦੀ ਬਹੁਤ ਸੰਭਾਵਨਾ ਹੈ। ਨਾਲ ਹੀ, ਬਿਮਾਰੀ ਦੀ ਜਾਂਚ ਸਬੰਧੀ ਡਾਕਟਰੀ ਰਾਏ ਲੈਣ ਲਈ ਇਲਾਜ ਕਰਵਾਉਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਵੀ ਕੀਤੀ ਗਈ ਹੋ ਸਕਦੀ ਹੈ। ਇਹਨਾਂ ਪਹਿਲੂਆਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਸੰਬੰਧਿਤ ਭਾਗਾਂ ਵਿੱਚ ਸਾਰੇ ਵੇਰਵੇ ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Non-resolution of a swelling or lump (nodule) in the breast during the weeks prior to death is a major sign of probable breast cancer. This usually occurs in middle-aged or older women. Although this is a private/internal sign, and might not have been directly seen by respondents, this condition might have come to the attention of female caregivers in the family, and medical treatment might have been sought. In some cases, a breast lump may break through the skin and form a non-healing sore (ulcer). This is a clearly visible sign, and usually comes to caregivers' attention for cleaning and bandaging the wound. Therefore, if present it is highly likely to be remembered. Also, treatment might have been sought to obtain a medical opinion regarding diagnosis of the disease. Clarify these aspects, and record all details in the relevant sections of the questionnaire.</span>`
- **Corrected Text:** `<span style="color:blue">ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਹਫ਼ਤਿਆਂ ਦੌਰਾਨ ਛਾਤੀ ਵਿੱਚ ਸੋਜ ਜਾਂ ਗੰਢ (ਗਿਲਟੀ) ਦਾ ਠੀਕ ਨਾ ਹੋਣਾ ਛਾਤੀ ਦੇ ਸੰਭਾਵੀ ਕੈਂਸਰ ਦਾ ਇੱਕ ਵੱਡਾ ਲੱਛਣ ਹੈ। ਇਹ ਆਮ ਤੌਰ 'ਤੇ ਅੱਧਖੜ੍ਹ ਜਾਂ ਬਜ਼ੁਰਗ ਔਰਤਾਂ ਵਿੱਚ ਹੁੰਦਾ ਹੈ। ਹਾਲਾਂਕਿ ਇਹ ਇੱਕ ਅੰਦਰੂਨੀ ਲੱਛਣ ਹੈ, ਅਤੇ ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਦੁਆਰਾ ਸਿੱਧੇ ਤੌਰ 'ਤੇ ਨਾ ਦੇਖਿਆ ਗਿਆ ਹੋਵੇ, ਪਰ ਇਹ ਸਥਿਤੀ ਪਰਿਵਾਰ ਦੀਆਂ ਮਹਿਲਾ ਦੇਖਭਾਲ ਕਰਨ ਵਾਲਿਆਂ ਦੇ ਧਿਆਨ ਵਿੱਚ ਆਈ ਹੋ ਸਕਦੀ ਹੈ, ਅਤੇ ਡਾਕਟਰੀ ਇਲਾਜ ਲੈਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਗਈ ਹੋ ਸਕਦੀ ਹੈ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਛਾਤੀ ਦੀ ਗਿਲਟੀ ਚਮੜੀ ਨੂੰ ਪਾੜ ਸਕਦੀ ਹੈ ਅਤੇ ਇੱਕ ਨਾ ਭਰਨ ਵਾਲਾ ਜ਼ਖ਼ਮ (ਛਾਲਾ) ਬਣਾ ਸਕਦੀ ਹੈ। ਇਹ ਸਾਫ਼ ਦਿਖਾਈ ਦੇਣ ਵਾਲਾ ਲੱਛਣ ਹੈ, ਅਤੇ ਜ਼ਖ਼ਮ ਨੂੰ ਸਾਫ਼ ਕਰਨ ਅਤੇ ਪੱਟੀ ਕਰਨ ਲਈ ਆਮ ਤੌਰ 'ਤੇ ਦੇਖਭਾਲ ਕਰਨ ਵਾਲਿਆਂ ਦੇ ਧਿਆਨ ਵਿੱਚ ਆਉਂਦਾ ਹੈ। ਇਸ ਲਈ, ਜੇਕਰ ਇਹ ਮੌਜੂਦ ਸੀ ਤਾਂ ਇਸ ਦੇ ਯਾਦ ਰਹਿਣ ਦੀ ਬਹੁਤ ਸੰਭਾਵਨਾ ਹੈ। ਨਾਲ ਹੀ, ਬਿਮਾਰੀ ਦੀ ਜਾਂਚ ਸਬੰਧੀ ਡਾਕਟਰੀ ਰਾਏ ਲੈਣ ਲਈ ਇਲਾਜ ਕਰਵਾਉਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਵੀ ਕੀਤੀ ਗਈ ਹੋ ਸਕਦੀ ਹੈ। ਇਹਨਾਂ ਪਹਿਲੂਆਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਸੰਬੰਧਿਤ ਭਾਗਾਂ ਵਿੱਚ ਸਾਰੇ ਵੇਰਵੇ ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">During the weeks before death, a non-healing swelling or lump (nodule) in the breast/chest is a major sign of possible breast cancer. This usually occurs in middle-aged or older women. Although this is an internal/private symptom, and may not have been seen directly by respondents, this condition may have come to the notice of female caregivers in the family, and an attempt may have been made to seek medical treatment. In some cases, a breast lump can break/tear through the skin and form a non-healing wound/sore (ulcer). This is a clearly visible sign, and usually comes to the notice of caregivers for cleaning and dressing the wound. Therefore, if it was present, it is very likely to be remembered. Also, an attempt may have been made to seek treatment to get a medical opinion regarding diagnosis of the disease. Clarify these aspects, and record all details in the relevant sections of the questionnaire.</span>`
- **Clinical / Verbal Autopsy Rationale:** Register/glossary drift on `'respondent'`: uses formal Sanskritized `'ਉੱਤਰਦਾਤਾ'`/`'ਉੱਤਰਦਾਤਾਵਾਂ'` instead of form-wide plain Punjabi `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ'`/`'ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ'`. (BT note: Note formal term 'ਉੱਤਰਦਾਤਾਵਾਂ' used here for respondents.)

### M328. `question / Id10296 / guidance_hint`
- **Item:** `question / Id10296 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is to confirm whether the deceased had attained puberty/menarche, with monthly cycles of bleeding from the womb. If “yes”, the cause of her death could potentially be linked to pregnancy-related conditions. Some probing or clarification may be necessary if the deceased was very young (e.g. 12–15 years); otherwise in most instances, this question would be straightforward with a straightforward response. If the answer is “NO”, please ensure that there was no chance that the deceased had recently been pregnant. If "NO/DK/Ref", then skip to Id10301.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਇਹ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਹੈ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਬੱਚੇਦਾਨੀ ਤੋਂ ਮਹੀਨਾਵਾਰ ਖ਼ੂਨ ਵਗਣਾ (ਮਾਹਵਾਰੀ) ਸ਼ੁਰੂ ਹੋ ਚੁੱਕੀ ਸੀ। ਜੇਕਰ ਜਵਾਬ “ਹਾਂ” ਹੈ, ਤਾਂ ਉਨ੍ਹਾਂ ਦੀ ਮੌਤ ਦਾ ਕਾਰਨ ਗਰਭ ਅਵਸਥਾ ਨਾਲ ਸੰਬੰਧਿਤ ਸਥਿਤੀਆਂ ਨਾਲ ਜੁੜਿਆ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਬਹੁਤ ਛੋਟੀ ਉਮਰ (ਜਿਵੇਂ ਕਿ 12-15 ਸਾਲ) ਦੇ ਸਨ, ਤਾਂ ਕੁਝ ਪੁੱਛਗਿੱਛ ਜਾਂ ਸਪੱਸ਼ਟੀਕਰਨ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ; ਨਹੀਂ ਤਾਂ ਜ਼ਿਆਦਾਤਰ ਮਾਮਲਿਆਂ ਵਿੱਚ ਇਹ ਇੱਕ ਸਿੱਧਾ ਸਵਾਲ ਅਤੇ ਸਿੱਧਾ ਜਵਾਬ ਹੋਵੇਗਾ। ਜੇਕਰ ਜਵਾਬ “ਨਹੀਂ” ਹੈ, ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਹਾਲ ਹੀ ਵਿੱਚ ਗਰਭਵਤੀ ਹੋਣ ਦੀ ਕੋਈ ਸੰਭਾਵਨਾ ਨਹੀਂ ਸੀ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10301 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is to confirm whether monthly bleeding from the uterus (menstruation) had started in the deceased person. If the answer is “Yes”, their cause of death could be associated with pregnancy-related conditions. If the deceased person was of very young age (such as 12-15 years), some probing or clarification may be needed; otherwise in most cases this will be a straightforward question and a straightforward answer. If the answer is “No”, please ensure there was no possibility of the deceased having been recently pregnant. If "No/Don't know/Refused to answer", go to Id10301.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਇਹ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਹੈ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਬੱਚੇਦਾਨੀ ਤੋਂ ਮਹੀਨਾਵਾਰ ਖ਼ੂਨ ਵਗਣਾ (ਮਾਹਵਾਰੀ) ਸ਼ੁਰੂ ਹੋ ਚੁੱਕੀ ਸੀ। ਜੇਕਰ ਜਵਾਬ “ਹਾਂ” ਹੈ, ਤਾਂ ਉਨ੍ਹਾਂ ਦੀ ਮੌਤ ਦਾ ਕਾਰਨ ਗਰਭ ਅਵਸਥਾ ਨਾਲ ਸੰਬੰਧਿਤ ਸਥਿਤੀਆਂ ਨਾਲ ਜੁੜਿਆ ਹੋ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਬਹੁਤ ਛੋਟੀ ਉਮਰ (ਜਿਵੇਂ ਕਿ 12-15 ਸਾਲ) ਦੇ ਸਨ, ਤਾਂ ਕੁਝ ਪੁੱਛਗਿੱਛ ਜਾਂ ਸਪੱਸ਼ਟੀਕਰਨ ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ; ਨਹੀਂ ਤਾਂ ਜ਼ਿਆਦਾਤਰ ਮਾਮਲਿਆਂ ਵਿੱਚ ਇਹ ਇੱਕ ਸਿੱਧਾ ਸਵਾਲ ਅਤੇ ਸਿੱਧਾ ਜਵਾਬ ਹੋਵੇਗਾ। ਜੇਕਰ ਜਵਾਬ “ਨਹੀਂ” ਹੈ, ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਹਾਲ ਹੀ ਵਿੱਚ ਗਰਭਵਤੀ ਹੋਣ ਦੀ ਕੋਈ ਸੰਭਾਵਨਾ ਨਹੀਂ ਸੀ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10301 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is to confirm whether monthly bleeding from the uterus (menstruation) had started for the deceased person. If the answer is “Yes”, their cause of death could be linked to pregnancy-related conditions. If the deceased person was very young in age (e.g., 12-15 years), some probing or clarification may be required; otherwise in most cases this will be a straightforward question and a straightforward answer. If the answer is “No”, please ensure that there was no possibility of the deceased person having been pregnant recently. If "No/Don't know/Refused to answer", go to Id10301.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M329. `question / Id10299 / guidance_hint`
- **Item:** `question / Id10299 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is relevant for women who may have experienced the natural menopause, or stoppage of regular monthly cycles of bleeding that happens during late adulthood. There may be a local language term or phrase for menopause, which should be used in the translated version of the questionnaire, and use the local term to probe. If the deceased has attained menopause, one could exclude the possibility of pregnancy related deaths. If the response is "YES", go to Id10300. If "NO/DK/Ref", go to Id10301.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਉਨ੍ਹਾਂ ਔਰਤਾਂ ਲਈ ਢੁਕਵਾਂ ਹੈ ਜਿਨ੍ਹਾਂ ਦੀ ਕੁਦਰਤੀ ਤੌਰ 'ਤੇ ਮਾਹਵਾਰੀ ਬੰਦ ਹੋ ਗਈ ਹੋਵੇ (ਮੀਨੋਪੌਜ਼ ਹੋ ਗਿਆ ਹੋਵੇ), ਜਾਂ ਵੱਡੀ ਉਮਰ ਵਿੱਚ ਹਰ ਮਹੀਨੇ ਨਿਯਮਿਤ ਤੌਰ 'ਤੇ ਖ਼ੂਨ ਵਗਣਾ ਬੰਦ ਹੋ ਗਿਆ ਹੋਵੇ। ਮੀਨੋਪੌਜ਼ ਲਈ ਸਥਾਨਕ ਭਾਸ਼ਾ ਦਾ ਕੋਈ ਸ਼ਬਦ ਜਾਂ ਵਾਕੰਸ਼ ਹੋ ਸਕਦਾ ਹੈ, ਜਿਸਦੀ ਵਰਤੋਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਅਨੁਵਾਦ ਕੀਤੇ ਰੂਪ ਵਿੱਚ ਕੀਤੀ ਜਾਣੀ ਚਾਹੀਦੀ ਹੈ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਵਰਤੋ। ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮਾਹਵਾਰੀ ਬੰਦ ਹੋ ਚੁੱਕੀ ਸੀ, ਤਾਂ ਗਰਭ ਅਵਸਥਾ ਨਾਲ ਸਬੰਧਤ ਮੌਤਾਂ ਦੀ ਸੰਭਾਵਨਾ ਨੂੰ ਖਾਰਜ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10300 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10301 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is relevant to women whose menstruation had naturally stopped (had reached menopause), or whose regular monthly bleeding had stopped at an older age. There may be a local language word or phrase for menopause, which should be used in the translated version of the questionnaire, and use the local term for probing. If the deceased person's menstruation had stopped, the possibility of pregnancy-related deaths can be ruled out. If the answer is "Yes", go to Id10300. If "No/Don't know/Refused", go to Id10301.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਉਨ੍ਹਾਂ ਔਰਤਾਂ ਲਈ ਢੁਕਵਾਂ ਹੈ ਜਿਨ੍ਹਾਂ ਦੀ ਕੁਦਰਤੀ ਤੌਰ 'ਤੇ ਮਾਹਵਾਰੀ ਬੰਦ ਹੋ ਗਈ ਹੋਵੇ (ਮੀਨੋਪੌਜ਼ ਹੋ ਗਿਆ ਹੋਵੇ), ਜਾਂ ਵੱਡੀ ਉਮਰ ਵਿੱਚ ਹਰ ਮਹੀਨੇ ਨਿਯਮਿਤ ਤੌਰ 'ਤੇ ਖ਼ੂਨ ਵਗਣਾ ਬੰਦ ਹੋ ਗਿਆ ਹੋਵੇ। ਮੀਨੋਪੌਜ਼ ਲਈ ਸਥਾਨਕ ਭਾਸ਼ਾ ਦਾ ਕੋਈ ਸ਼ਬਦ ਜਾਂ ਵਾਕੰਸ਼ ਹੋ ਸਕਦਾ ਹੈ, ਜਿਸਦੀ ਵਰਤੋਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਅਨੁਵਾਦ ਕੀਤੇ ਰੂਪ ਵਿੱਚ ਕੀਤੀ ਜਾਣੀ ਚਾਹੀਦੀ ਹੈ, ਅਤੇ ਪੁੱਛਗਿੱਛ ਲਈ ਸਥਾਨਕ ਸ਼ਬਦ ਵਰਤੋ। ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮਾਹਵਾਰੀ ਬੰਦ ਹੋ ਚੁੱਕੀ ਸੀ, ਤਾਂ ਗਰਭ ਅਵਸਥਾ ਨਾਲ ਸਬੰਧਤ ਮੌਤਾਂ ਦੀ ਸੰਭਾਵਨਾ ਨੂੰ ਖਾਰਜ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10300 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10301 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is relevant for women whose menstruation had naturally stopped (menopause had occurred), or whose regular monthly bleeding had stopped in older age. There may be a local-language word or phrase for menopause, which should be used in the translated version of the questionnaire, and use the local term for inquiry. If the deceased person's menstruation had stopped, the possibility of pregnancy-related deaths can be ruled out. If the answer is "Yes", go to Id10300. If "No/Don't know/Refused to answer", go to Id10301.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M330. `question / Id10300 / guidance_hint`
- **Item:** `question / Id10300 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is relevant for women who have experienced menopause. An interval of several months to years after attainment of menopause following which there is occurrence of vaginal bleeding is highly suggestive of genital tract cancers. Ensure that there is a clear interval between menopause and recurrence of vaginal bleeding. If possible, record details provided by the respondent in the narrative section of the questionnaire. This question does not need to be asked of non-menopausal women</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਉਨ੍ਹਾਂ ਔਰਤਾਂ ਲਈ ਢੁਕਵਾਂ ਹੈ ਜਿਨ੍ਹਾਂ ਦੀ ਮਾਹਵਾਰੀ ਬੰਦ ਹੋ ਚੁੱਕੀ ਹੈ (ਮੀਨੋਪੌਜ਼ ਹੋ ਚੁੱਕਾ ਹੈ)। ਮਾਹਵਾਰੀ ਬੰਦ ਹੋਣ ਤੋਂ ਬਾਅਦ ਕਈ ਮਹੀਨਿਆਂ ਤੋਂ ਲੈ ਕੇ ਸਾਲਾਂ ਦੇ ਵਕਫ਼ੇ ਮਗਰੋਂ ਯੋਨੀ ਵਿੱਚੋਂ ਖ਼ੂਨ ਵਗਣਾ ਜਣਨ ਅੰਗਾਂ ਦੇ ਕੈਂਸਰ ਦਾ ਸੰਕੇਤ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਮਾਹਵਾਰੀ ਬੰਦ ਹੋਣ ਅਤੇ ਯੋਨੀ ਵਿੱਚੋਂ ਦੁਬਾਰਾ ਖ਼ੂਨ ਵਗਣਾ ਸ਼ੁਰੂ ਹੋਣ ਵਿਚਕਾਰ ਸਪੱਸ਼ਟ ਸਮਾਂ ਬੀਤਿਆ ਹੋਵੇ। ਜੇ ਸੰਭਵ ਹੋਵੇ, ਤਾਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਵੇਰਵਾ ਭਾਗ ਵਿੱਚ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਵੱਲੋਂ ਦਿੱਤੇ ਗਏ ਵੇਰਵੇ ਦਰਜ ਕਰੋ। ਇਹ ਸਵਾਲ ਉਨ੍ਹਾਂ ਔਰਤਾਂ ਨੂੰ ਪੁੱਛਣ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ ਜਿਨ੍ਹਾਂ ਦੀ ਮਾਹਵਾਰੀ ਅਜੇ ਬੰਦ ਨਹੀਂ ਹੋਈ ਹੈ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is relevant to women whose menstruation has stopped (have reached menopause). Vaginal bleeding after an interval of several months to years following cessation of menstruation may be a sign of cancer of the reproductive organs. Ensure that a clear interval of time elapsed between cessation of menstruation and vaginal bleeding restarting. If possible, record the details given by the respondent in the narrative section of the questionnaire. There is no need to ask this question to women whose menstruation has not yet stopped</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਉਨ੍ਹਾਂ ਔਰਤਾਂ ਲਈ ਢੁਕਵਾਂ ਹੈ ਜਿਨ੍ਹਾਂ ਦੀ ਮਾਹਵਾਰੀ ਬੰਦ ਹੋ ਚੁੱਕੀ ਹੈ (ਮੀਨੋਪੌਜ਼ ਹੋ ਚੁੱਕਾ ਹੈ)। ਮਾਹਵਾਰੀ ਬੰਦ ਹੋਣ ਤੋਂ ਬਾਅਦ ਕਈ ਮਹੀਨਿਆਂ ਤੋਂ ਲੈ ਕੇ ਸਾਲਾਂ ਦੇ ਵਕਫ਼ੇ ਮਗਰੋਂ ਯੋਨੀ ਵਿੱਚੋਂ ਖ਼ੂਨ ਵਗਣਾ ਜਣਨ ਅੰਗਾਂ ਦੇ ਕੈਂਸਰ ਦਾ ਸੰਕੇਤ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਮਾਹਵਾਰੀ ਬੰਦ ਹੋਣ ਅਤੇ ਯੋਨੀ ਵਿੱਚੋਂ ਦੁਬਾਰਾ ਖ਼ੂਨ ਵਗਣਾ ਸ਼ੁਰੂ ਹੋਣ ਵਿਚਕਾਰ ਸਪੱਸ਼ਟ ਸਮਾਂ ਬੀਤਿਆ ਹੋਵੇ। ਜੇ ਸੰਭਵ ਹੋਵੇ, ਤਾਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਵੇਰਵਾ ਭਾਗ ਵਿੱਚ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵੱਲੋਂ ਦਿੱਤੇ ਗਏ ਵੇਰਵੇ ਦਰਜ ਕਰੋ। ਇਹ ਸਵਾਲ ਉਨ੍ਹਾਂ ਔਰਤਾਂ ਨੂੰ ਪੁੱਛਣ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ ਜਿਨ੍ਹਾਂ ਦੀ ਮਾਹਵਾਰੀ ਅਜੇ ਬੰਦ ਨਹੀਂ ਹੋਈ ਹੈ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is relevant for women whose menstruation has stopped (menopause has occurred). Bleeding from the vagina after an interval of several months to years following the stopping of menstruation can be a sign of cancer of the reproductive organs. Ensure that a clear interval of time had passed between the stopping of menstruation and the restarting of vaginal bleeding. If possible, record the details given by the respondent in the narrative/description section of the questionnaire. There is no need to ask this question to women whose menstruation has not yet stopped</span>`
- **Clinical / Verbal Autopsy Rationale:** Punjabi oblique-case grammar error before postposition: `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਵੱਲੋਂ'` -> `'ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵੱਲੋਂ'`. (BT note: Minor grammar 'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਵੱਲੋਂ' -> 'ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵੱਲੋਂ'.)

### M331. `question / Id10301 / guidance_hint`
- **Item:** `question / Id10301 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Excessive vaginal bleeding in the week before death could be related to the terminal illness. This excessive bleeding could be related to pregnancy, labour, delivery or not related to any of these. Whatever the case, record the response to vaginal bleeding in the week preceding death here. Some degree of bleeding occurs naturally during and immediately after delivery, which is usually controlled by standard procedures by birth attendants. Bleeding which does not get easily controlled and is continuous and prolonged over several hours could be considered excessive, and referred as such by the birth attendant team to household members, and this could potentially be recalled, with particular reference to its occurrence in the immediate week after delivery. On the other hand, there could be excessive bleeding not associated with pregnancy or delivery, at any age. In relation to menstrual bleeding, it may be considered excessive when a woman bleeds more than 7 days (1 week), or uses more than six well-soaked sanitary pads per day. Clarify the term “excessive” as well as the occurrence in the few days immediately preceding death, and record the response accordingly.</span>
<span style="color:blue">NOTE:</span>
<span style="color:blue">● For women reported to never having a period (i.e., Id10296=NO), skip to Id10305. Questions Id10305-10308 are asked to confirm this was not a maternal death and avoid false negative responses to Id10296.</span>
<span style="color:blue">● For women aged 50 years or more reported to be menopausal (i.e., Id10299=YES), following Id10301 skip to Id10340.</span>
<span style="color:blue">● For women aged 40 to 50 years old reported to be menopausal (i.e., Id10299=YES), skip to Id10305. Questions Id10305-10308 are asked to confirm this was not a maternal death and avoid false positive responses to Id10299. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਮੌਤ ਤੋਂ ਪਹਿਲੇ ਹਫ਼ਤੇ ਵਿੱਚ ਯੋਨੀ ਵਿੱਚੋਂ ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣਾ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਨਾਲ ਸਬੰਧਤ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣਾ ਗਰਭ ਅਵਸਥਾ, ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ, ਜਣੇਪਾ ਨਾਲ ਸਬੰਧਤ ਹੋ ਸਕਦਾ ਹੈ ਜਾਂ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਨਾਲ ਵੀ ਸਬੰਧਤ ਨਹੀਂ ਹੋ ਸਕਦਾ। ਮਾਮਲਾ ਜੋ ਵੀ ਹੋਵੇ, ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਹਫ਼ਤੇ ਵਿੱਚ ਯੋਨੀ ਵਿੱਚੋਂ ਖ਼ੂਨ ਵਗਣ ਬਾਰੇ ਜਵਾਬ ਇੱਥੇ ਦਰਜ ਕਰੋ। ਜਣੇਪੇ ਦੌਰਾਨ ਅਤੇ ਜਣੇਪੇ ਤੋਂ ਤੁਰੰਤ ਬਾਅਦ ਕੁਝ ਹੱਦ ਤੱਕ ਖ਼ੂਨ ਵਗਣਾ ਕੁਦਰਤੀ ਤੌਰ 'ਤੇ ਹੁੰਦਾ ਹੈ, ਜਿਸ ਨੂੰ ਆਮ ਤੌਰ 'ਤੇ ਜਣੇਪਾ ਕਰਵਾਉਣ ਵਾਲਿਆਂ ਦੁਆਰਾ ਆਮ ਤਰੀਕਿਆਂ ਨਾਲ ਕੰਟਰੋਲ ਕਰ ਲਿਆ ਜਾਂਦਾ ਹੈ। ਜਿਸ ਖ਼ੂਨ ਵਗਣ ਨੂੰ ਆਸਾਨੀ ਨਾਲ ਕੰਟਰੋਲ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਦਾ ਅਤੇ ਜੋ ਲਗਾਤਾਰ ਕਈ ਘੰਟਿਆਂ ਤੱਕ ਚੱਲਦਾ ਰਹਿੰਦਾ ਹੈ, ਉਸ ਨੂੰ ਬਹੁਤ ਜ਼ਿਆਦਾ ਮੰਨਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਅਤੇ ਜਣੇਪਾ ਕਰਵਾਉਣ ਵਾਲੀ ਟੀਮ ਦੁਆਰਾ ਪਰਿਵਾਰ ਦੇ ਮੈਂਬਰਾਂ ਨੂੰ ਇਸ ਬਾਰੇ ਦੱਸਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਅਤੇ ਇਸ ਨੂੰ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਜਣੇਪੇ ਤੋਂ ਤੁਰੰਤ ਬਾਅਦ ਦੇ ਹਫ਼ਤੇ ਵਿੱਚ ਵਾਪਰਨ ਦੇ ਸੰਦਰਭ ਵਿੱਚ ਯਾਦ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ। ਦੂਜੇ ਪਾਸੇ, ਕਿਸੇ ਵੀ ਉਮਰ ਵਿੱਚ ਗਰਭ ਅਵਸਥਾ ਜਾਂ ਜਣੇਪੇ ਨਾਲ ਸਬੰਧਤ ਨਾ ਹੋਣ ਵਾਲਾ ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣਾ ਵੀ ਹੋ ਸਕਦਾ ਹੈ। ਮਹਾਵਾਰੀ ਦੌਰਾਨ ਖ਼ੂਨ ਵਗਣ ਦੇ ਸੰਬੰਧ ਵਿੱਚ, ਇਸ ਨੂੰ ਉਦੋਂ ਬਹੁਤ ਜ਼ਿਆਦਾ ਮੰਨਿਆ ਜਾ ਸਕਦਾ ਹੈ ਜਦੋਂ ਕਿਸੇ ਔਰਤ ਨੂੰ 7 ਦਿਨਾਂ (1 ਹਫ਼ਤੇ) ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ ਖ਼ੂਨ ਵਗਦਾ ਹੈ, ਜਾਂ ਉਹ ਪ੍ਰਤੀ ਦਿਨ ਛੇ ਤੋਂ ਵੱਧ ਚੰਗੀ ਤਰ੍ਹਾਂ ਭਿੱਜੇ ਹੋਏ ਸੈਨੇਟਰੀ ਪੈਡਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ। "ਬਹੁਤ ਜ਼ਿਆਦਾ" ਸ਼ਬਦ ਦੇ ਨਾਲ-ਨਾਲ ਮੌਤ ਤੋਂ ਠੀਕ ਪਹਿਲਾਂ ਦੇ ਕੁਝ ਦਿਨਾਂ ਵਿੱਚ ਇਸ ਦੇ ਵਾਪਰਨ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ।</span>
<span style="color:blue">ਨੋਟ:</span>
<span style="color:blue">● ਜਿਨ੍ਹਾਂ ਔਰਤਾਂ ਬਾਰੇ ਇਹ ਦੱਸਿਆ ਗਿਆ ਹੈ ਕਿ ਉਹਨਾਂ ਨੂੰ ਕਦੇ ਮਹਾਵਾਰੀ ਨਹੀਂ ਆਈ (ਭਾਵ, Id10296=ਨਹੀਂ), ਉਹਨਾਂ ਲਈ Id10305 'ਤੇ ਜਾਓ। ਇਹ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਕਿ ਇਹ ਮਾਂ ਦੀ ਮੌਤ ਨਹੀਂ ਸੀ ਅਤੇ Id10296 ਦੇ ਗ਼ਲਤ ਨਕਾਰਾਤਮਕ ਜਵਾਬਾਂ ਤੋਂ ਬਚਣ ਲਈ ਸਵਾਲ Id10305-10308 ਪੁੱਛੇ ਜਾਂਦੇ ਹਨ।</span>
<span style="color:blue">● 50 ਸਾਲ ਜਾਂ ਇਸ ਤੋਂ ਵੱਧ ਉਮਰ ਦੀਆਂ ਔਰਤਾਂ ਜਿਨ੍ਹਾਂ ਦੀ ਮਹਾਵਾਰੀ ਬੰਦ ਹੋ ਚੁੱਕੀ ਹੈ (ਭਾਵ, Id10299=ਹਾਂ), Id10301 ਤੋਂ ਬਾਅਦ Id10340 'ਤੇ ਜਾਓ।</span>
<span style="color:blue">● 40 ਤੋਂ 50 ਸਾਲ ਦੀਆਂ ਔਰਤਾਂ ਜਿਨ੍ਹਾਂ ਦੀ ਮਹਾਵਾਰੀ ਬੰਦ ਹੋ ਚੁੱਕੀ ਹੈ (ਭਾਵ, Id10299=ਹਾਂ), Id10305 'ਤੇ ਜਾਓ। ਇਹ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਕਿ ਇਹ ਮਾਂ ਦੀ ਮੌਤ ਨਹੀਂ ਸੀ ਅਤੇ Id10299 ਦੇ ਗ਼ਲਤ ਸਕਾਰਾਤਮਕ ਜਵਾਬਾਂ ਤੋਂ ਬਚਣ ਲਈ ਸਵਾਲ Id10305-10308 ਪੁੱਛੇ ਜਾਂਦੇ ਹਨ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Excessive vaginal bleeding in the week prior to death may be related to the final illness. This excessive bleeding may be related to pregnancy, labour pains, delivery, or unrelated to any of these. Whatever the case, record here the answer regarding vaginal bleeding in the week prior to death. During delivery and immediately after delivery some degree of bleeding occurs naturally, which is usually controlled by birth attendants using routine methods. Bleeding that cannot be easily controlled and continues non-stop for several hours can be considered excessive, and may be communicated to family members by the delivery team, and can be recalled particularly in the context of occurring in the week immediately after delivery. On the other hand, excessive bleeding unrelated to pregnancy or delivery can also occur at any age. With regard to menstrual bleeding, it may be considered excessive when a woman bleeds for more than 7 days (1 week), or uses more than six thoroughly soaked sanitary pads per day. Clarify the term "excessive" as well as its occurrence in the few days immediately prior to death, and record the answer accordingly.</span>
<span style="color:blue">Note:</span>
<span style="color:blue">● For women reported to have never menstruated (i.e., Id10296=No), go to Id10305. Questions Id10305-10308 are asked to confirm this was not a maternal death and to avoid false negative answers to Id10296.</span>
<span style="color:blue">● For women aged 50 years or older whose menstruation has stopped (i.e., Id10299=Yes), go to Id10340 after Id10301.</span>
<span style="color:blue">● For women aged 40 to 50 years whose menstruation has stopped (i.e., Id10299=Yes), go to Id10305. Questions Id10305-10308 are asked to confirm this was not a maternal death and to avoid false positive answers to Id10299.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਮੌਤ ਤੋਂ ਪਹਿਲੇ ਹਫ਼ਤੇ ਵਿੱਚ ਯੋਨੀ ਵਿੱਚੋਂ ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣਾ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਨਾਲ ਸਬੰਧਤ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣਾ ਗਰਭ ਅਵਸਥਾ, ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ, ਜਣੇਪਾ ਨਾਲ ਸਬੰਧਤ ਹੋ ਸਕਦਾ ਹੈ ਜਾਂ ਇਹਨਾਂ ਵਿੱਚੋਂ ਕਿਸੇ ਨਾਲ ਵੀ ਸਬੰਧਤ ਨਹੀਂ ਹੋ ਸਕਦਾ। ਮਾਮਲਾ ਜੋ ਵੀ ਹੋਵੇ, ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਹਫ਼ਤੇ ਵਿੱਚ ਯੋਨੀ ਵਿੱਚੋਂ ਖ਼ੂਨ ਵਗਣ ਬਾਰੇ ਜਵਾਬ ਇੱਥੇ ਦਰਜ ਕਰੋ। ਜਣੇਪੇ ਦੌਰਾਨ ਅਤੇ ਜਣੇਪੇ ਤੋਂ ਤੁਰੰਤ ਬਾਅਦ ਕੁਝ ਹੱਦ ਤੱਕ ਖ਼ੂਨ ਵਗਣਾ ਕੁਦਰਤੀ ਤੌਰ 'ਤੇ ਹੁੰਦਾ ਹੈ, ਜਿਸ ਨੂੰ ਆਮ ਤੌਰ 'ਤੇ ਜਣੇਪਾ ਕਰਵਾਉਣ ਵਾਲਿਆਂ ਦੁਆਰਾ ਆਮ ਤਰੀਕਿਆਂ ਨਾਲ ਕੰਟਰੋਲ ਕਰ ਲਿਆ ਜਾਂਦਾ ਹੈ। ਜਿਸ ਖ਼ੂਨ ਵਗਣ ਨੂੰ ਆਸਾਨੀ ਨਾਲ ਕੰਟਰੋਲ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਦਾ ਅਤੇ ਜੋ ਲਗਾਤਾਰ ਕਈ ਘੰਟਿਆਂ ਤੱਕ ਚੱਲਦਾ ਰਹਿੰਦਾ ਹੈ, ਉਸ ਨੂੰ ਬਹੁਤ ਜ਼ਿਆਦਾ ਮੰਨਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਅਤੇ ਜਣੇਪਾ ਕਰਵਾਉਣ ਵਾਲੀ ਟੀਮ ਦੁਆਰਾ ਪਰਿਵਾਰ ਦੇ ਮੈਂਬਰਾਂ ਨੂੰ ਇਸ ਬਾਰੇ ਦੱਸਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਅਤੇ ਇਸ ਨੂੰ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਜਣੇਪੇ ਤੋਂ ਤੁਰੰਤ ਬਾਅਦ ਦੇ ਹਫ਼ਤੇ ਵਿੱਚ ਵਾਪਰਨ ਦੇ ਸੰਦਰਭ ਵਿੱਚ ਯਾਦ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ। ਦੂਜੇ ਪਾਸੇ, ਕਿਸੇ ਵੀ ਉਮਰ ਵਿੱਚ ਗਰਭ ਅਵਸਥਾ ਜਾਂ ਜਣੇਪੇ ਨਾਲ ਸਬੰਧਤ ਨਾ ਹੋਣ ਵਾਲਾ ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣਾ ਵੀ ਹੋ ਸਕਦਾ ਹੈ। ਮਹਾਵਾਰੀ ਦੌਰਾਨ ਖ਼ੂਨ ਵਗਣ ਦੇ ਸੰਬੰਧ ਵਿੱਚ, ਇਸ ਨੂੰ ਉਦੋਂ ਬਹੁਤ ਜ਼ਿਆਦਾ ਮੰਨਿਆ ਜਾ ਸਕਦਾ ਹੈ ਜਦੋਂ ਕਿਸੇ ਔਰਤ ਨੂੰ 7 ਦਿਨਾਂ (1 ਹਫ਼ਤੇ) ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ ਖ਼ੂਨ ਵਗਦਾ ਹੈ, ਜਾਂ ਉਹ ਪ੍ਰਤੀ ਦਿਨ ਛੇ ਤੋਂ ਵੱਧ ਚੰਗੀ ਤਰ੍ਹਾਂ ਭਿੱਜੇ ਹੋਏ ਸੈਨੇਟਰੀ ਪੈਡਾਂ ਦੀ ਵਰਤੋਂ ਕਰਦੀ ਹੈ। "ਬਹੁਤ ਜ਼ਿਆਦਾ" ਸ਼ਬਦ ਦੇ ਨਾਲ-ਨਾਲ ਮੌਤ ਤੋਂ ਠੀਕ ਪਹਿਲਾਂ ਦੇ ਕੁਝ ਦਿਨਾਂ ਵਿੱਚ ਇਸ ਦੇ ਵਾਪਰਨ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ।</span>
<span style="color:blue">ਨੋਟ:</span>
<span style="color:blue">● ਜਿਨ੍ਹਾਂ ਔਰਤਾਂ ਬਾਰੇ ਇਹ ਦੱਸਿਆ ਗਿਆ ਹੈ ਕਿ ਉਹਨਾਂ ਨੂੰ ਕਦੇ ਮਹਾਵਾਰੀ ਨਹੀਂ ਆਈ (ਭਾਵ, Id10296=ਨਹੀਂ), ਉਹਨਾਂ ਲਈ Id10305 'ਤੇ ਜਾਓ। ਸਵਾਲ Id10305-10308 ਇਹ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਕਿ ਇਹ ਮਾਂ ਦੀ ਮੌਤ ਨਹੀਂ ਸੀ ਅਤੇ Id10296 ਦੇ ਗ਼ਲਤ ਨਕਾਰਾਤਮਕ ਜਵਾਬਾਂ ਤੋਂ ਬਚਣ ਲਈ ਪੁੱਛੇ ਜਾਂਦੇ ਹਨ।</span>
<span style="color:blue">● 50 ਸਾਲ ਜਾਂ ਇਸ ਤੋਂ ਵੱਧ ਉਮਰ ਦੀਆਂ ਔਰਤਾਂ ਜਿਨ੍ਹਾਂ ਦੀ ਮਹਾਵਾਰੀ ਬੰਦ ਹੋ ਚੁੱਕੀ ਹੈ (ਭਾਵ, Id10299=ਹਾਂ), Id10301 ਤੋਂ ਬਾਅਦ Id10340 'ਤੇ ਜਾਓ।</span>
<span style="color:blue">● 40 ਤੋਂ 50 ਸਾਲ ਦੀਆਂ ਔਰਤਾਂ ਜਿਨ੍ਹਾਂ ਦੀ ਮਹਾਵਾਰੀ ਬੰਦ ਹੋ ਚੁੱਕੀ ਹੈ (ਭਾਵ, Id10299=ਹਾਂ), Id10305 'ਤੇ ਜਾਓ। ਸਵਾਲ Id10305-10308 ਇਹ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਕਿ ਇਹ ਮਾਂ ਦੀ ਮੌਤ ਨਹੀਂ ਸੀ ਅਤੇ Id10299 ਦੇ ਗ਼ਲਤ ਸਕਾਰਾਤਮਕ ਜਵਾਬਾਂ ਤੋਂ ਬਚਣ ਲਈ ਪੁੱਛੇ ਜਾਂਦੇ ਹਨ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Excessive bleeding from the vagina in the week before death may be related to the final illness. This excessive bleeding may be related to pregnancy, labor pains, delivery, or may not be related to any of these. Whatever the case, record the answer here regarding bleeding from the vagina in the week before death. Some degree of bleeding occurs naturally during delivery and immediately after delivery, which is usually controlled by standard methods by those attending the delivery. Bleeding that cannot be easily controlled and continues continuously for several hours can be considered excessive, and family members may be told about this by the delivery team, and it may be recalled specifically in the context of occurring in the week immediately after delivery. On the other hand, excessive bleeding unrelated to pregnancy or delivery can also occur at any age. Regarding bleeding during menstruation, it can be considered excessive when a woman bleeds for more than 7 days (1 week), or she uses more than six well-soaked sanitary pads per day. Clarify the term "excessive" along with its occurrence in the few days right before death, and record the answer accordingly.</span>
<span style="color:blue">Note:</span>
<span style="color:blue">● For women who are reported to have never had menstruation (i.e., Id10296=No), go to Id10305. Questions Id10305-10308 are asked to confirm that this was not a maternal death and to avoid false negative answers to Id10296.</span>
<span style="color:blue">● Women aged 50 years or more whose menstruation has stopped (i.e., Id10299=Yes), after Id10301 go to Id10340.</span>
<span style="color:blue">● Women aged 40 to 50 years whose menstruation has stopped (i.e., Id10299=Yes), go to Id10305. Questions Id10305-10308 are asked to confirm that this was not a maternal death and to avoid false positive answers to Id10299.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** ID code order divergence vs EN (`..., Id10299, Id10305` vs EN `..., Id10305-10308 ... Id10299`).

### M332. `question / Id10302 / guidance_hint`
- **Item:** `question / Id10302 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is to identify if the deceased was known to be pregnant or could have potentially been pregnant at the time of death. In some instances of early pregnancy, the overdue period may not be known even to close female relatives. However, in more advanced pregnancies, beyond 2–3 months, this is generally known by members of the household. Probe carefully and record the response. If the woman was known to be pregnant at death or died during labour or delivery, then the answer to the question should be “YES”. If "NO/DK/Ref", skip to Id10305.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਹੈ ਕਿ ਕੀ ਮੌਤ ਦੇ ਸਮੇਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਗਰਭਵਤੀ ਹੋਣ ਬਾਰੇ ਪਤਾ ਸੀ ਜਾਂ ਉਹ ਸੰਭਾਵੀ ਤੌਰ 'ਤੇ ਗਰਭਵਤੀ ਹੋ ਸਕਦੀ ਸੀ। ਸ਼ੁਰੂਆਤੀ ਗਰਭ ਅਵਸਥਾ ਦੇ ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਮਹਾਵਾਰੀ ਚੜ੍ਹ ਜਾਣ (ਸਮੇਂ ਸਿਰ ਨਾ ਆਉਣ) ਬਾਰੇ ਨਜ਼ਦੀਕੀ ਮਹਿਲਾ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਵੀ ਪਤਾ ਨਹੀਂ ਹੋ ਸਕਦਾ ਹੈ। ਹਾਲਾਂਕਿ, 2-3 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਦੀ ਅਗਲੇਰੀ ਗਰਭ ਅਵਸਥਾ ਵਿੱਚ, ਆਮ ਤੌਰ 'ਤੇ ਪਰਿਵਾਰ ਦੇ ਮੈਂਬਰਾਂ ਨੂੰ ਇਸ ਬਾਰੇ ਪਤਾ ਹੁੰਦਾ ਹੈ। ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ ਅਤੇ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਮੌਤ ਸਮੇਂ ਔਰਤ ਦੇ ਗਰਭਵਤੀ ਹੋਣ ਬਾਰੇ ਪਤਾ ਸੀ ਜਾਂ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਜਾਂ ਜਣੇਪੇ ਦੌਰਾਨ ਮੌਤ ਹੋਈ ਸੀ, ਤਾਂ ਸਵਾਲ ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ", ਤਾਂ Id10305 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is to find out whether the deceased person was known to be pregnant or might potentially have been pregnant at the time of death. In some cases of early pregnancy, even close female relatives might not know about an overdue period (not coming on time). However, in later pregnancy beyond 2-3 months, family members are usually aware of it. Probe carefully and record the answer. If the woman was known to be pregnant at the time of death or died during labour pains or delivery, the answer to the question must be "Yes". If "No/Don't know/Refused to answer", go to Id10305.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਹੈ ਕਿ ਕੀ ਮੌਤ ਦੇ ਸਮੇਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਗਰਭਵਤੀ ਹੋਣ ਬਾਰੇ ਪਤਾ ਸੀ ਜਾਂ ਉਹ ਸੰਭਾਵੀ ਤੌਰ 'ਤੇ ਗਰਭਵਤੀ ਹੋ ਸਕਦੀ ਸੀ। ਸ਼ੁਰੂਆਤੀ ਗਰਭ ਅਵਸਥਾ ਦੇ ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਮਹਾਵਾਰੀ ਚੜ੍ਹ ਜਾਣ (ਸਮੇਂ ਸਿਰ ਨਾ ਆਉਣ) ਬਾਰੇ ਨਜ਼ਦੀਕੀ ਮਹਿਲਾ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਵੀ ਪਤਾ ਨਹੀਂ ਹੋ ਸਕਦਾ ਹੈ। ਹਾਲਾਂਕਿ, 2-3 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਦੀ ਅਗਲੇਰੀ ਗਰਭ ਅਵਸਥਾ ਵਿੱਚ, ਆਮ ਤੌਰ 'ਤੇ ਪਰਿਵਾਰ ਦੇ ਮੈਂਬਰਾਂ ਨੂੰ ਇਸ ਬਾਰੇ ਪਤਾ ਹੁੰਦਾ ਹੈ। ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ ਅਤੇ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਮੌਤ ਸਮੇਂ ਔਰਤ ਦੇ ਗਰਭਵਤੀ ਹੋਣ ਬਾਰੇ ਪਤਾ ਸੀ ਜਾਂ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਜਾਂ ਜਣੇਪੇ ਦੌਰਾਨ ਮੌਤ ਹੋਈ ਸੀ, ਤਾਂ ਸਵਾਲ ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ", ਤਾਂ Id10305 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is to find out whether the deceased person was known to be pregnant at the time of death or could potentially have been pregnant. In some cases of early pregnancy, even close female relatives might not know about a missed period (not coming on time). However, in a more advanced pregnancy of more than 2-3 months, family members usually know about it. Inquire carefully and record the answer. If the woman was known to be pregnant at the time of death or if death occurred during labor pains or delivery, the answer to the question should be "Yes". If "No/Don't know/Refused to answer", go to Id10305.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M333. `question / Id10303 / guidance_hint`
- **Item:** `question / Id10303 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question clarifies the likely duration of pregnancy, if known. In early stages, the overdue period may not confirm pregnancy, unless the household is aware of the result of any specific pregnancy test, if done. Nevertheless, any information of this nature could help diagnose the likelihood of the death being related to early pregnancy. Less than 1 week = 0 weeks. Use 7 days = 1 week to determine the number of weeks. A valid response is between 0 and 99. If the response was more than 98 weeks, confirm the response and enter “98”. If the respondent can’t recall exactly for how long the period was overdue, prompt and record according to what is medically relevant to capture. If the period was overdue:</span>
<span style="color:blue">● less than 4 weeks - interviewer to enter 3 weeks;</span>
<span style="color:blue">● at least 4 weeks– interviewer to enter 5 weeks.For don’t know, enter “99”. For refused, enter “88”.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਇਹ ਸਵਾਲ ਗਰਭ ਅਵਸਥਾ ਦੇ ਸੰਭਾਵਿਤ ਸਮੇਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰਦਾ ਹੈ, ਜੇਕਰ ਪਤਾ ਹੋਵੇ। ਸ਼ੁਰੂਆਤੀ ਪੜਾਵਾਂ ਵਿੱਚ, ਮਾਹਵਾਰੀ (ਪੀਰੀਅਡ) ਚੜ੍ਹਨਾ ਗਰਭ ਅਵਸਥਾ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਜਦੋਂ ਤੱਕ ਕਿ ਪਰਿਵਾਰ ਨੂੰ ਗਰਭ ਅਵਸਥਾ ਦੇ ਕਿਸੇ ਖਾਸ ਟੈਸਟ (ਜੇ ਕੀਤਾ ਗਿਆ ਹੋਵੇ) ਦੇ ਨਤੀਜੇ ਬਾਰੇ ਪਤਾ ਨਾ ਹੋਵੇ। ਫਿਰ ਵੀ, ਇਸ ਕਿਸਮ ਦੀ ਕੋਈ ਵੀ ਜਾਣਕਾਰੀ ਮੌਤ ਦੇ ਸ਼ੁਰੂਆਤੀ ਗਰਭ ਅਵਸਥਾ ਨਾਲ ਸੰਬੰਧਿਤ ਹੋਣ ਦੀ ਸੰਭਾਵਨਾ ਦਾ ਪਤਾ ਲਗਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦੀ ਹੈ। 1 ਹਫ਼ਤੇ ਤੋਂ ਘੱਟ = 0 ਹਫ਼ਤੇ। ਹਫ਼ਤਿਆਂ ਦੀ ਗਿਣਤੀ ਨਿਰਧਾਰਤ ਕਰਨ ਲਈ 7 ਦਿਨ = 1 ਹਫ਼ਤਾ ਵਰਤੋ। ਇੱਕ ਜਾਇਜ਼ ਜਵਾਬ 0 ਅਤੇ 99 ਦੇ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ 98 ਹਫ਼ਤਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ “98” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਇਹ ਠੀਕ ਤਰ੍ਹਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਸਕਦਾ ਕਿ ਮਾਹਵਾਰੀ ਕਿੰਨੇ ਸਮੇਂ ਤੋਂ ਚੜ੍ਹੀ ਹੋਈ ਸੀ, ਤਾਂ ਪੁੱਛੋ ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ ਜੋ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਦਰਜ ਕਰਨਾ ਢੁਕਵਾਂ ਹੈ। ਜੇਕਰ ਮਾਹਵਾਰੀ ਚੜ੍ਹੀ ਸੀ:</span>
<span style="color:blue">● 4 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 3 ਹਫ਼ਤੇ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ 4 ਹਫ਼ਤੇ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 5 ਹਫ਼ਤੇ ਦਰਜ ਕਰੇ। 'ਪਤਾ ਨਹੀਂ' ਲਈ “99” ਦਰਜ ਕਰੋ। 'ਇਨਕਾਰ ਕੀਤਾ' ਲਈ “88” ਦਰਜ ਕਰੋ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This question clarifies the probable duration of pregnancy, if known. In early stages, an overdue period (period) cannot confirm pregnancy unless the family knows the result of a specific pregnancy test (if performed). Even so, any information of this kind can help determine the likelihood of death being related to early pregnancy. Less than 1 week = 0 weeks. Use 7 days = 1 week to determine the number of weeks. A valid answer is between 0 and 99. If the answer was more than 98 weeks, confirm the answer and enter “98”. If the respondent cannot accurately recall how long the period had been overdue, probe and record according to what is medically appropriate to record. If the period was overdue by:</span>
<span style="color:blue">● Less than 4 weeks - interviewer should enter 3 weeks;</span>
<span style="color:blue">● At least 4 weeks - interviewer should enter 5 weeks. For 'Don't know' enter “99”. For 'Refused' enter “88”.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਇਹ ਸਵਾਲ ਗਰਭ ਅਵਸਥਾ ਦੇ ਸੰਭਾਵਿਤ ਸਮੇਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰਦਾ ਹੈ, ਜੇਕਰ ਪਤਾ ਹੋਵੇ। ਸ਼ੁਰੂਆਤੀ ਪੜਾਵਾਂ ਵਿੱਚ, ਮਾਹਵਾਰੀ (ਪੀਰੀਅਡ) ਚੜ੍ਹਨਾ ਗਰਭ ਅਵਸਥਾ ਦੀ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਜਦੋਂ ਤੱਕ ਕਿ ਪਰਿਵਾਰ ਨੂੰ ਗਰਭ ਅਵਸਥਾ ਦੇ ਕਿਸੇ ਖਾਸ ਟੈਸਟ (ਜੇ ਕੀਤਾ ਗਿਆ ਹੋਵੇ) ਦੇ ਨਤੀਜੇ ਬਾਰੇ ਪਤਾ ਨਾ ਹੋਵੇ। ਫਿਰ ਵੀ, ਇਸ ਕਿਸਮ ਦੀ ਕੋਈ ਵੀ ਜਾਣਕਾਰੀ ਮੌਤ ਦੇ ਸ਼ੁਰੂਆਤੀ ਗਰਭ ਅਵਸਥਾ ਨਾਲ ਸੰਬੰਧਿਤ ਹੋਣ ਦੀ ਸੰਭਾਵਨਾ ਦਾ ਪਤਾ ਲਗਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦੀ ਹੈ। 1 ਹਫ਼ਤੇ ਤੋਂ ਘੱਟ = 0 ਹਫ਼ਤੇ। ਹਫ਼ਤਿਆਂ ਦੀ ਗਿਣਤੀ ਨਿਰਧਾਰਤ ਕਰਨ ਲਈ 7 ਦਿਨ = 1 ਹਫ਼ਤਾ ਵਰਤੋ। ਇੱਕ ਜਾਇਜ਼ ਜਵਾਬ 0 ਅਤੇ 99 ਦੇ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ 98 ਹਫ਼ਤਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ “98” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਇਹ ਠੀਕ ਤਰ੍ਹਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਸਕਦਾ ਕਿ ਮਾਹਵਾਰੀ ਕਿੰਨੇ ਸਮੇਂ ਤੋਂ ਚੜ੍ਹੀ ਹੋਈ ਸੀ, ਤਾਂ ਪੁੱਛੋ ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ ਜੋ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਦਰਜ ਕਰਨਾ ਢੁਕਵਾਂ ਹੈ। ਜੇਕਰ ਮਾਹਵਾਰੀ ਚੜ੍ਹੀ ਸੀ:</span>
<span style="color:blue">● 4 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 3 ਹਫ਼ਤੇ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ 4 ਹਫ਼ਤੇ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 5 ਹਫ਼ਤੇ ਦਰਜ ਕਰੇ। "ਪਤਾ ਨਹੀਂ" ਲਈ “99” ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ “88” ਦਰਜ ਕਰੋ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question clarifies the probable duration of pregnancy, if known. In early stages, a missed menstruation (period) cannot confirm pregnancy, unless the family knows the result of a specific pregnancy test (if done). Even so, any information of this kind can help determine the likelihood of the death being related to early pregnancy. Less than 1 week = 0 weeks. Use 7 days = 1 week to determine the number of weeks. A valid answer is between 0 and 99. If the answer was more than 98 weeks, confirm the answer and record “98”. If the respondent cannot accurately remember how long menstruation had been overdue/missed, ask and record accordingly what is medically appropriate to record. If menstruation was overdue/missed:</span>
<span style="color:blue">● Less than 4 weeks - the interviewer should record 3 weeks;</span>
<span style="color:blue">● At least 4 weeks - the interviewer should record 5 weeks. For "Don't know" record “99”. For "Refused to answer" record “88”.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: quotes non-canonical `'Refused'` string instead of exact `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M334. `question / Id10304 / guidance_hint`
- **Item:** `question / Id10304 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The abdomen is part of the body below the rib cage and above the pelvic bones. It is important to know whether the deceased complained of abdominal pain during the first 3 months of the pregnancy, and the severity of pain. Certain maternal causes, including ectopic pregnancy, are associated with acute, intense pain in the abdomen, and if really intense, such pain is usually brought to the notice of near relatives. Such acute pain could be experienced in the first 3 months of pregnancy, even when the deceased or relatives may not be aware of the pregnancy. If the response is “NO/DK/Ref” skip to Id10309. </span>`
- **Previous Text:** `<span style="color:blue">ਪੇਟ ਸਰੀਰ ਦਾ ਉਹ ਹਿੱਸਾ ਹੈ ਜੋ ਪਸਲੀਆਂ ਦੇ ਹੇਠਾਂ ਅਤੇ ਪੇਡੂ (ਕੁੱਲ੍ਹੇ) ਦੀਆਂ ਹੱਡੀਆਂ ਦੇ ਉੱਪਰ ਹੁੰਦਾ ਹੈ। ਇਹ ਜਾਣਨਾ ਮਹੱਤਵਪੂਰਨ ਹੈ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੇ ਗਰਭ ਅਵਸਥਾ ਦੇ ਪਹਿਲੇ 3 ਮਹੀਨਿਆਂ ਦੌਰਾਨ ਪੇਟ ਵਿੱਚ ਦਰਦ ਦੀ ਸ਼ਿਕਾਇਤ ਕੀਤੀ ਸੀ, ਅਤੇ ਦਰਦ ਕਿੰਨਾ ਗੰਭੀਰ ਸੀ। ਮਾਵਾਂ ਦੇ ਕੁਝ ਕਾਰਨ, ਜਿਵੇਂ ਕਿ ਬੱਚੇਦਾਨੀ ਤੋਂ ਬਾਹਰ ਗਰਭ ਠਹਿਰਨਾ (ਐਕਟੋਪਿਕ ਪ੍ਰੈਗਨੈਂਸੀ), ਪੇਟ ਵਿੱਚ ਤੇਜ਼ ਅਤੇ ਗੰਭੀਰ ਦਰਦ ਨਾਲ ਜੁੜੇ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਜੇਕਰ ਦਰਦ ਬਹੁਤ ਤੇਜ਼ ਹੋਵੇ, ਤਾਂ ਅਜਿਹਾ ਦਰਦ ਆਮ ਤੌਰ 'ਤੇ ਨਜ਼ਦੀਕੀ ਰਿਸ਼ਤੇਦਾਰਾਂ ਦੇ ਧਿਆਨ ਵਿੱਚ ਲਿਆਂਦਾ ਜਾਂਦਾ ਹੈ। ਅਜਿਹਾ ਤੇਜ਼ ਦਰਦ ਗਰਭ ਅਵਸਥਾ ਦੇ ਪਹਿਲੇ 3 ਮਹੀਨਿਆਂ ਵਿੱਚ ਮਹਿਸੂਸ ਹੋ ਸਕਦਾ ਹੈ, ਭਾਵੇਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਜਾਂ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਗਰਭ ਅਵਸਥਾ ਬਾਰੇ ਪਤਾ ਨਾ ਵੀ ਹੋਵੇ। ਜੇਕਰ ਜਵਾਬ “ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ” ਹੈ ਤਾਂ Id10309 'ਤੇ ਜਾਓ। </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The abdomen is the part of the body below the ribs and above the pelvic (hip) bones. It is important to know whether the deceased person complained of pain in the abdomen during the first 3 months of pregnancy, and how severe the pain was. Certain maternal causes, such as pregnancy implanting outside the uterus (ectopic pregnancy), are associated with sharp and severe pain in the abdomen, and if the pain is very intense, such pain is usually brought to the attention of close relatives. Such severe pain may be experienced in the first 3 months of pregnancy, even if the deceased person or relatives did not know about the pregnancy. If the answer is “No/Don't know/Refused” go to Id10309. </span>`
- **Corrected Text:** `<span style="color:blue">ਪੇਟ ਸਰੀਰ ਦਾ ਉਹ ਹਿੱਸਾ ਹੈ ਜੋ ਪਸਲੀਆਂ ਦੇ ਹੇਠਾਂ ਅਤੇ ਪੇਡੂ (ਕੁੱਲ੍ਹੇ) ਦੀਆਂ ਹੱਡੀਆਂ ਦੇ ਉੱਪਰ ਹੁੰਦਾ ਹੈ। ਇਹ ਜਾਣਨਾ ਮਹੱਤਵਪੂਰਨ ਹੈ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੇ ਗਰਭ ਅਵਸਥਾ ਦੇ ਪਹਿਲੇ 3 ਮਹੀਨਿਆਂ ਦੌਰਾਨ ਪੇਟ ਵਿੱਚ ਦਰਦ ਦੀ ਸ਼ਿਕਾਇਤ ਕੀਤੀ ਸੀ, ਅਤੇ ਦਰਦ ਕਿੰਨਾ ਗੰਭੀਰ ਸੀ। ਮਾਵਾਂ ਦੇ ਕੁਝ ਕਾਰਨ, ਜਿਵੇਂ ਕਿ ਬੱਚੇਦਾਨੀ ਤੋਂ ਬਾਹਰ ਗਰਭ ਠਹਿਰਨਾ (ਐਕਟੋਪਿਕ ਪ੍ਰੈਗਨੈਂਸੀ), ਪੇਟ ਵਿੱਚ ਤੇਜ਼ ਅਤੇ ਗੰਭੀਰ ਦਰਦ ਨਾਲ ਜੁੜੇ ਹੁੰਦੇ ਹਨ, ਅਤੇ ਜੇਕਰ ਦਰਦ ਬਹੁਤ ਤੇਜ਼ ਹੋਵੇ, ਤਾਂ ਅਜਿਹਾ ਦਰਦ ਆਮ ਤੌਰ 'ਤੇ ਨਜ਼ਦੀਕੀ ਰਿਸ਼ਤੇਦਾਰਾਂ ਦੇ ਧਿਆਨ ਵਿੱਚ ਲਿਆਂਦਾ ਜਾਂਦਾ ਹੈ। ਅਜਿਹਾ ਤੇਜ਼ ਦਰਦ ਗਰਭ ਅਵਸਥਾ ਦੇ ਪਹਿਲੇ 3 ਮਹੀਨਿਆਂ ਵਿੱਚ ਮਹਿਸੂਸ ਹੋ ਸਕਦਾ ਹੈ, ਭਾਵੇਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਜਾਂ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਗਰਭ ਅਵਸਥਾ ਬਾਰੇ ਪਤਾ ਨਾ ਵੀ ਹੋਵੇ। ਜੇਕਰ ਜਵਾਬ “ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ” ਹੈ ਤਾਂ Id10309 'ਤੇ ਜਾਓ। </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The abdomen is the part of the body below the ribs and above the pelvic (hip) bones. It is important to know whether the deceased person complained of pain in the abdomen during the first 3 months of pregnancy, and how severe the pain was. Some maternal causes, such as pregnancy occurring outside the uterus (ectopic pregnancy), are associated with sharp/severe and serious pain in the abdomen, and if the pain is very severe, such pain is usually brought to the attention of close relatives. Such severe pain can be felt in the first 3 months of pregnancy, even if the deceased person or relatives did not know about the pregnancy. If the answer is “No/Don't know/Refused to answer” then go to Id10309. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M335. `question / Id10305 / guidance_hint`
- **Item:** `question / Id10305 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question aims to determine if the deceased was pregnant at the time of death. That is, a “YES” response to this question means a foetus or baby remained in the mother’s body after she died. If she was already in labour or actively aborting - please answer “NO” to this question. Knowledge of pregnancy may be obvious after about 3 months. However, earlier than this, when the period is overdue only by a few weeks, it may be known to only immediate relatives such as the husband or sister. Confirmation of pregnancy is an important diagnostic contribution to the cause of death. Note that the question will be asked even following a “NO” response to Id10296 (Did she ever have a period or menstruate). This is to ensure that all pregnant women are captured, such as the case of a young woman getting pregnant before observing her first period, or in the case of a false negative response to Id10296. If the response to Id10305 is "YES", then skip to question Id10304. If the respondent states that she was not pregnant or that the death occurred during or after delivery when she was already not carrying the foetus/baby, record the answer to this question as "NO"; and proceed to the next question. If the response to Id10305 is "DK/Ref", continue to the next question. </span>`
- **Previous Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਇਹ ਪਤਾ ਲਗਾਉਣਾ ਹੈ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਮੌਤ ਦੇ ਸਮੇਂ ਗਰਭਵਤੀ ਸੀ। ਭਾਵ, ਇਸ ਸਵਾਲ ਦਾ "ਹਾਂ" ਜਵਾਬ ਹੋਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਉਸਦੀ ਮੌਤ ਤੋਂ ਬਾਅਦ ਭਰੂਣ ਜਾਂ ਬੱਚਾ ਮਾਂ ਦੇ ਸਰੀਰ ਵਿੱਚ ਹੀ ਰਹਿ ਗਿਆ ਸੀ। ਜੇਕਰ ਉਸ ਨੂੰ ਪਹਿਲਾਂ ਹੀ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਲੱਗੀਆਂ ਹੋਈਆਂ ਸਨ ਜਾਂ ਗਰਭਪਾਤ ਹੋ ਰਿਹਾ ਸੀ - ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ "ਨਹੀਂ" ਦਿਓ। ਗਰਭ ਅਵਸਥਾ ਦੀ ਜਾਣਕਾਰੀ ਲਗਭਗ 3 ਮਹੀਨਿਆਂ ਬਾਅਦ ਸਪੱਸ਼ਟ ਹੋ ਸਕਦੀ ਹੈ। ਹਾਲਾਂਕਿ, ਇਸ ਤੋਂ ਪਹਿਲਾਂ, ਜਦੋਂ ਮਾਹਵਾਰੀ ਨੂੰ ਚੜ੍ਹੇ ਅਜੇ ਕੁਝ ਹੀ ਹਫ਼ਤੇ ਹੋਏ ਹੋਣ, ਤਾਂ ਇਹ ਸਿਰਫ਼ ਨਜ਼ਦੀਕੀ ਰਿਸ਼ਤੇਦਾਰਾਂ ਜਿਵੇਂ ਕਿ ਪਤੀ ਜਾਂ ਭੈਣ ਨੂੰ ਹੀ ਪਤਾ ਹੋ ਸਕਦੀ ਹੈ। ਗਰਭ ਅਵਸਥਾ ਦੀ ਪੁਸ਼ਟੀ ਮੌਤ ਦਾ ਕਾਰਨ ਪਤਾ ਲਗਾਉਣ ਵਿੱਚ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਯੋਗਦਾਨ ਪਾਉਂਦੀ ਹੈ। ਧਿਆਨ ਦਿਓ ਕਿ ਇਹ ਸਵਾਲ Id10296 (ਕੀ ਉਸ ਨੂੰ ਕਦੇ ਮਾਹਵਾਰੀ ਜਾਂ ਮਹੀਨਾ ਆਇਆ ਸੀ) ਦੇ "ਨਹੀਂ" ਜਵਾਬ ਤੋਂ ਬਾਅਦ ਵੀ ਪੁੱਛਿਆ ਜਾਵੇਗਾ। ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ ਹੈ ਕਿ ਸਾਰੀਆਂ ਗਰਭਵਤੀ ਔਰਤਾਂ ਸ਼ਾਮਲ ਹੋ ਸਕਣ, ਜਿਵੇਂ ਕਿ ਕਿਸੇ ਮੁਟਿਆਰ ਦਾ ਆਪਣੀ ਪਹਿਲੀ ਮਾਹਵਾਰੀ ਆਉਣ ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਗਰਭਵਤੀ ਹੋ ਜਾਣਾ, ਜਾਂ Id10296 ਦੇ ਗਲਤ ਨਾਂਹ-ਪੱਖੀ ਜਵਾਬ ਦੇ ਮਾਮਲੇ ਵਿੱਚ। ਜੇਕਰ Id10305 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10304 'ਤੇ ਜਾਓ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦੱਸਦਾ ਹੈ ਕਿ ਉਹ ਗਰਭਵਤੀ ਨਹੀਂ ਸੀ ਜਾਂ ਮੌਤ ਜਣੇਪੇ ਦੌਰਾਨ ਜਾਂ ਬਾਅਦ ਵਿੱਚ ਹੋਈ ਸੀ ਜਦੋਂ ਉਸ ਦੇ ਗਰਭ ਵਿੱਚ ਭਰੂਣ/ਬੱਚਾ ਨਹੀਂ ਸੀ, ਤਾਂ ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ "ਨਹੀਂ" ਵਜੋਂ ਦਰਜ ਕਰੋ; ਅਤੇ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ। ਜੇਕਰ Id10305 ਦਾ ਜਵਾਬ "ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ। </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The purpose of this question is to find out whether the deceased person was pregnant at the time of death. That is, a "Yes" answer to this question means that the fetus or baby remained inside the mother's body after her death. If she was already having labour pains or miscarrying/having an abortion - please answer "No" to this question. Awareness of pregnancy may become clear after about 3 months. However, prior to this, when the period has been overdue by only a few weeks, only close relatives such as a husband or sister may know it. Confirmation of pregnancy makes an important contribution toward finding the cause of death. Note that this question will still be asked even after a "No" answer to Id10296 (did she ever have a period or menstruation). This is to ensure all pregnant women are captured, such as a young woman becoming pregnant before her first menstrual period, or in the case of a false negative answer to Id10296. If the answer to Id10305 is "Yes", go to question Id10304. If the respondent states she was not pregnant or death occurred during or after delivery when there was no fetus/baby in her womb, record the answer to this question as "No"; and proceed to the next question. If the answer to Id10305 is "Don't know/Refused to answer", proceed to the next question. </span>`
- **Corrected Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਇਹ ਪਤਾ ਲਗਾਉਣਾ ਹੈ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਮੌਤ ਦੇ ਸਮੇਂ ਗਰਭਵਤੀ ਸੀ। ਭਾਵ, ਇਸ ਸਵਾਲ ਦਾ "ਹਾਂ" ਜਵਾਬ ਹੋਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਉਸਦੀ ਮੌਤ ਤੋਂ ਬਾਅਦ ਭਰੂਣ ਜਾਂ ਬੱਚਾ ਮਾਂ ਦੇ ਸਰੀਰ ਵਿੱਚ ਹੀ ਰਹਿ ਗਿਆ ਸੀ। ਜੇਕਰ ਉਸ ਨੂੰ ਪਹਿਲਾਂ ਹੀ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਲੱਗੀਆਂ ਹੋਈਆਂ ਸਨ ਜਾਂ ਗਰਭਪਾਤ ਹੋ ਰਿਹਾ ਸੀ - ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ "ਨਹੀਂ" ਦਿਓ। ਗਰਭ ਅਵਸਥਾ ਦੀ ਜਾਣਕਾਰੀ ਲਗਭਗ 3 ਮਹੀਨਿਆਂ ਬਾਅਦ ਸਪੱਸ਼ਟ ਹੋ ਸਕਦੀ ਹੈ। ਹਾਲਾਂਕਿ, ਇਸ ਤੋਂ ਪਹਿਲਾਂ, ਜਦੋਂ ਮਾਹਵਾਰੀ ਨੂੰ ਚੜ੍ਹੇ ਅਜੇ ਕੁਝ ਹੀ ਹਫ਼ਤੇ ਹੋਏ ਹੋਣ, ਤਾਂ ਇਹ ਸਿਰਫ਼ ਨਜ਼ਦੀਕੀ ਰਿਸ਼ਤੇਦਾਰਾਂ ਜਿਵੇਂ ਕਿ ਪਤੀ ਜਾਂ ਭੈਣ ਨੂੰ ਹੀ ਪਤਾ ਹੋ ਸਕਦੀ ਹੈ। ਗਰਭ ਅਵਸਥਾ ਦੀ ਪੁਸ਼ਟੀ ਮੌਤ ਦਾ ਕਾਰਨ ਪਤਾ ਲਗਾਉਣ ਵਿੱਚ ਇੱਕ ਮਹੱਤਵਪੂਰਨ ਯੋਗਦਾਨ ਪਾਉਂਦੀ ਹੈ। ਧਿਆਨ ਦਿਓ ਕਿ ਇਹ ਸਵਾਲ Id10296 (ਕੀ ਉਸ ਨੂੰ ਕਦੇ ਮਾਹਵਾਰੀ ਜਾਂ ਮਹੀਨਾ ਆਇਆ ਸੀ) ਦੇ "ਨਹੀਂ" ਜਵਾਬ ਤੋਂ ਬਾਅਦ ਵੀ ਪੁੱਛਿਆ ਜਾਵੇਗਾ। ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ ਹੈ ਕਿ ਸਾਰੀਆਂ ਗਰਭਵਤੀ ਔਰਤਾਂ ਸ਼ਾਮਲ ਹੋ ਸਕਣ, ਜਿਵੇਂ ਕਿ ਕਿਸੇ ਮੁਟਿਆਰ ਦਾ ਆਪਣੀ ਪਹਿਲੀ ਮਾਹਵਾਰੀ ਆਉਣ ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਗਰਭਵਤੀ ਹੋ ਜਾਣਾ, ਜਾਂ Id10296 ਦੇ ਗਲਤ ਨਾਂਹ-ਪੱਖੀ ਜਵਾਬ ਦੇ ਮਾਮਲੇ ਵਿੱਚ। ਜੇਕਰ Id10305 ਦਾ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10304 'ਤੇ ਜਾਓ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਦੱਸਦਾ ਹੈ ਕਿ ਉਹ ਗਰਭਵਤੀ ਨਹੀਂ ਸੀ ਜਾਂ ਮੌਤ ਜਣੇਪੇ ਦੌਰਾਨ ਜਾਂ ਬਾਅਦ ਵਿੱਚ ਹੋਈ ਸੀ ਜਦੋਂ ਉਸ ਦੇ ਗਰਭ ਵਿੱਚ ਭਰੂਣ/ਬੱਚਾ ਨਹੀਂ ਸੀ, ਤਾਂ ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ "ਨਹੀਂ" ਵਜੋਂ ਦਰਜ ਕਰੋ; ਅਤੇ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ। ਜੇਕਰ Id10305 ਦਾ ਜਵਾਬ "ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ। </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The purpose of this question is to find out whether the deceased person was pregnant at the time of death. That is, a "Yes" answer to this question means that after her death, the fetus or baby remained inside the mother's body. If she was already having labor pains or was having an abortion/miscarriage - please answer "No" to this question. Information about pregnancy may become clear after about 3 months. However, before this, when menstruation has been overdue/missed for only a few weeks, it may be known only to close relatives such as a husband or sister. Confirmation of pregnancy makes an important contribution to finding out the cause of death. Note that this question will also be asked after a "No" answer to Id10296 (did she ever have menstruation or monthly period). This is to ensure that all pregnant women can be included, such as a young woman becoming pregnant before her first menstruation occurs, or in the case of a false negative answer to Id10296. If the answer to Id10305 is "Yes", go to question Id10304. If the respondent states that she was not pregnant or that death occurred during or after delivery when there was no fetus/baby in her womb, record the answer to this question as "No"; and go to the next question. If the answer to Id10305 is "Don't know/Refused to answer", go to the next question. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M336. `question / Id10306 / guidance_hint`
- **Item:** `question / Id10306 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This question is used to ascertain the time period between delivery and death. A “YES” response to this question means that a foetus or baby was delivered (vaginally or by C section) within 6 weeks before she died - whether the termination was due to occurrence of a term or near term live or stillbirth. Clarify the time relationship between the end of pregnancy and death, and record the response accordingly. If the response is "YES", skip to Id10309. If "NO/DK/Ref", proceed to the next question.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਜਣੇਪੇ ਅਤੇ ਮੌਤ ਦੇ ਵਿਚਕਾਰਲੇ ਸਮੇਂ ਦਾ ਪਤਾ ਲਗਾਉਣ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਇਸ ਸਵਾਲ ਦਾ "ਹਾਂ" ਜਵਾਬ ਹੋਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਮੌਤ ਤੋਂ 6 ਹਫ਼ਤਿਆਂ ਦੇ ਅੰਦਰ ਭਰੂਣ ਜਾਂ ਬੱਚੇ ਦਾ ਜਣੇਪਾ (ਨਾਰਮਲ ਜਾਂ ਆਪਰੇਸ਼ਨ ਰਾਹੀਂ) ਹੋਇਆ ਸੀ - ਭਾਵੇਂ ਗਰਭ ਅਵਸਥਾ ਪੂਰੀ ਹੋਣ 'ਤੇ ਜਾਂ ਨੇੜੇ ਹੋਣ 'ਤੇ ਜਿਉਂਦਾ ਬੱਚਾ ਜੰਮਿਆ ਹੋਵੇ ਜਾਂ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ ਹੋਇਆ ਹੋਵੇ। ਗਰਭ ਅਵਸਥਾ ਖਤਮ ਹੋਣ ਅਤੇ ਮੌਤ ਵਿਚਕਾਰ ਸਮੇਂ ਦੇ ਸੰਬੰਧ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10309 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is used to find out the time interval between delivery and death. A "Yes" answer to this question means that delivery of the fetus or baby occurred (normal or via operation) within 6 weeks of death - whether a live baby was born at or near full term or a stillbirth occurred. Clarify the timing relationship between end of pregnancy and death, and record the answer accordingly. If the answer is "Yes", go to Id10309. If "No/Don't know/Refused to answer", proceed to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਜਣੇਪੇ ਅਤੇ ਮੌਤ ਦੇ ਵਿਚਕਾਰਲੇ ਸਮੇਂ ਦਾ ਪਤਾ ਲਗਾਉਣ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਇਸ ਸਵਾਲ ਦਾ "ਹਾਂ" ਜਵਾਬ ਹੋਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਮੌਤ ਤੋਂ 6 ਹਫ਼ਤਿਆਂ ਦੇ ਅੰਦਰ ਭਰੂਣ ਜਾਂ ਬੱਚੇ ਦਾ ਜਣੇਪਾ (ਨਾਰਮਲ ਜਾਂ ਆਪਰੇਸ਼ਨ ਰਾਹੀਂ) ਹੋਇਆ ਸੀ - ਭਾਵੇਂ ਗਰਭ ਅਵਸਥਾ ਪੂਰੀ ਹੋਣ 'ਤੇ ਜਾਂ ਨੇੜੇ ਹੋਣ 'ਤੇ ਜਿਉਂਦਾ ਬੱਚਾ ਜੰਮਿਆ ਹੋਵੇ ਜਾਂ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ ਹੋਇਆ ਹੋਵੇ। ਗਰਭ ਅਵਸਥਾ ਖਤਮ ਹੋਣ ਅਤੇ ਮੌਤ ਵਿਚਕਾਰ ਸਮੇਂ ਦੇ ਸੰਬੰਧ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10309 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is used to find out the time interval between delivery and death. A "Yes" answer to this question means that delivery of a fetus or baby (normal or through operation) occurred within 6 weeks before/of death - whether a live baby was born or a stillbirth occurred at or near full-term pregnancy. Clarify the time relationship between the end of pregnancy and death, and record the answer accordingly. If the answer is "Yes", go to Id10309. If "No/Don't know/Refused to answer", go to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M337. `question / Id10308 / guidance_hint`
- **Item:** `question / Id10308 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is targeted to identify deaths that occurred after 6 weeks but within 1 year of the delivery or termination of the pregnancy. The cut-off of 1 year is considered to be the outer bound for the definition of late maternal deaths. If the response is "YES", skip to Id10309. If "NO/DK/Ref", go to Id10310. </span>`
- **Previous Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਉਹਨਾਂ ਮੌਤਾਂ ਦੀ ਪਛਾਣ ਕਰਨਾ ਹੈ ਜੋ ਜਣੇਪੇ ਜਾਂ ਗਰਭ ਅਵਸਥਾ ਖਤਮ ਹੋਣ ਦੇ 6 ਹਫ਼ਤਿਆਂ ਬਾਅਦ ਪਰ 1 ਸਾਲ ਦੇ ਅੰਦਰ ਹੋਈਆਂ ਸਨ। 1 ਸਾਲ ਦੀ ਸੀਮਾ ਨੂੰ ਦੇਰ ਨਾਲ ਹੋਣ ਵਾਲੀਆਂ ਜਣੇਪਾ ਮੌਤਾਂ ਦੀ ਪਰਿਭਾਸ਼ਾ ਲਈ ਬਾਹਰੀ ਹੱਦ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10309 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10310 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The purpose of this question is to identify deaths that occurred after 6 weeks of delivery or end of pregnancy but within 1 year. The 1-year limit is considered the outer bound for the definition of late maternal deaths. If the answer is "Yes", go to Id10309. If "No/Don't know/Refused to answer", go to Id10310.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਉਹਨਾਂ ਮੌਤਾਂ ਦੀ ਪਛਾਣ ਕਰਨਾ ਹੈ ਜੋ ਜਣੇਪੇ ਜਾਂ ਗਰਭ ਅਵਸਥਾ ਖਤਮ ਹੋਣ ਦੇ 6 ਹਫ਼ਤਿਆਂ ਬਾਅਦ ਪਰ 1 ਸਾਲ ਦੇ ਅੰਦਰ ਹੋਈਆਂ ਸਨ। 1 ਸਾਲ ਦੀ ਸੀਮਾ ਨੂੰ ਦੇਰ ਨਾਲ ਹੋਣ ਵਾਲੀਆਂ ਜਣੇਪਾ ਮੌਤਾਂ ਦੀ ਪਰਿਭਾਸ਼ਾ ਲਈ ਬਾਹਰੀ ਹੱਦ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10309 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10310 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The purpose of this question is to identify those deaths that occurred more than/after 6 weeks after delivery or end of pregnancy, but within 1 year. The 1-year limit is considered the outer limit for the definition of late maternal/delivery deaths. If the answer is "Yes", go to Id10309. If "No/Don't know/Refused to answer", go to Id10310.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M338. `question / Id10309 / guidance_hint`
- **Item:** `question / Id10309 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question is directed to record the actual duration of the pregnancy in months, at the time of death. Write the number of completed months of pregnancy, e.g. 7.5 months is written as 7 months. A valid response is between 0 and 11. If the response is more than 11 months, confirm the response and enter “11”. If the respondent can’t recall exactly the duration, prompt and record according to what is medically relevant to capture. If the pregnancy lasted:</span>
<span style="color:blue">● for less than 6 months - interviewer to enter 5 months;</span>
<span style="color:blue">● or more than 6 months – interviewer to enter 7 months.</span>
<span style="color:blue">For don’t know, enter “99”. For refused, enter “88”.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਇਹ ਸਵਾਲ ਮੌਤ ਦੇ ਸਮੇਂ ਮਹੀਨਿਆਂ ਵਿੱਚ ਗਰਭ ਅਵਸਥਾ ਦਾ ਅਸਲ ਸਮਾਂ ਦਰਜ ਕਰਨ ਲਈ ਹੈ। ਗਰਭ ਅਵਸਥਾ ਦੇ ਪੂਰੇ ਹੋਏ ਮਹੀਨਿਆਂ ਦੀ ਗਿਣਤੀ ਲਿਖੋ, ਜਿਵੇਂ ਕਿ 7.5 ਮਹੀਨਿਆਂ ਨੂੰ 7 ਮਹੀਨੇ ਲਿਖਿਆ ਜਾਵੇਗਾ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0 ਤੋਂ 11 ਦੇ ਵਿਚਕਾਰ ਹੈ। ਜੇਕਰ ਜਵਾਬ 11 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਹੈ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ “11” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਅਸਲ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਪੁੱਛੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਜੋ ਢੁਕਵਾਂ ਹੈ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਗਰਭ ਅਵਸਥਾ ਰਹੀ ਸੀ:</span>
<span style="color:blue">● 6 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 5 ਮਹੀਨੇ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਜਾਂ 6 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 7 ਮਹੀਨੇ ਦਰਜ ਕਰੇ।</span>
<span style="color:blue">ਜੇਕਰ ਪਤਾ ਨਹੀਂ ਹੈ, ਤਾਂ “99” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਇਨਕਾਰ ਕੀਤਾ ਗਿਆ ਹੈ, ਤਾਂ “88” ਦਰਜ ਕਰੋ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This question is to record the actual duration of pregnancy in months at the time of death. Write the number of completed months of pregnancy, for instance 7.5 months will be written as 7 months. A valid answer is between 0 to 11. If the answer is more than 11 months, confirm the answer and enter “11”. If the respondent cannot recall the actual duration, probe and record according to what is medically appropriate. If pregnancy lasted:</span>
<span style="color:blue">● Less than 6 months - interviewer should enter 5 months;</span>
<span style="color:blue">● Or more than 6 months – interviewer should enter 7 months.</span>
<span style="color:blue">If unknown, enter “99”. If refused, enter “88”.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਇਹ ਸਵਾਲ ਮੌਤ ਦੇ ਸਮੇਂ ਮਹੀਨਿਆਂ ਵਿੱਚ ਗਰਭ ਅਵਸਥਾ ਦਾ ਅਸਲ ਸਮਾਂ ਦਰਜ ਕਰਨ ਲਈ ਹੈ। ਗਰਭ ਅਵਸਥਾ ਦੇ ਪੂਰੇ ਹੋਏ ਮਹੀਨਿਆਂ ਦੀ ਗਿਣਤੀ ਲਿਖੋ, ਜਿਵੇਂ ਕਿ 7.5 ਮਹੀਨਿਆਂ ਨੂੰ 7 ਮਹੀਨੇ ਲਿਖਿਆ ਜਾਵੇਗਾ। ਇੱਕ ਵੈਧ ਜਵਾਬ 0 ਤੋਂ 11 ਦੇ ਵਿਚਕਾਰ ਹੈ। ਜੇਕਰ ਜਵਾਬ 11 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਹੈ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ “11” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਅਸਲ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਪੁੱਛੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਜੋ ਢੁਕਵਾਂ ਹੈ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਗਰਭ ਅਵਸਥਾ ਰਹੀ ਸੀ:</span>
<span style="color:blue">● 6 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 5 ਮਹੀਨੇ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਜਾਂ ਘੱਟੋ-ਘੱਟ 6 ਮਹੀਨੇ ਦੇ ਸਮੇਂ ਲਈ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 7 ਮਹੀਨੇ ਦਰਜ ਕਰੇ।</span>
<span style="color:blue">ਜੇਕਰ ਪਤਾ ਨਹੀਂ ਹੈ, ਤਾਂ “99” ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ “88” ਦਰਜ ਕਰੋ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question is for recording the actual duration of pregnancy in months at the time of death. Write the number of completed months of pregnancy, for example 7.5 months will be written as 7 months. A valid answer is between 0 and 11. If the answer is more than 11 months, confirm the answer and record “11”. If the respondent cannot remember the actual duration, ask and record according to what is medically appropriate. If the pregnancy had lasted:</span>
<span style="color:blue">● For less than 6 months - the interviewer should record 5 months;</span>
<span style="color:blue">● Or for a duration of at least 6 months – the interviewer should record 7 months.</span>
<span style="color:blue">If not known, record “99”. For "Refused to answer" record “88”.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Pregnancy duration boundary gap: contrasts `'6 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ'` (<6 months) vs `'6 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ'` (>6 months), leaving exact 6 months orphaned; align upper branch to `'ਘੱਟੋ-ਘੱਟ 6 ਮਹੀਨੇ'` (>=6 months). (BT note: Check boundary: '< 6 months' vs '> 6 months' ('6 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ' vs 'at least 6 months').)

### M339. `question / Id10310 / guidance_hint`
- **Item:** `question / Id10310 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The above note appears when the answers to Id10305/Id10312/Id10313/Id10334/Id10308 are NO/DK/Ref. Negative responses to all of these questions is suggestive of the situation that the deceased was not pregnant at the time of death, and also, that the death had not occurred any time within I year of any delivery or termination of pregnancy. In which case, there is absolutely no potential for the deceased to have a cause of death which is related to pregnancy. Hence, by checking the checkbox to this note (Id10310) - it is confirmed that the death was not associated in any manner with pregnancy, and hence rules out any maternal causes. Therefore, there is no need for further questions related to maternal causes. If there is some uncertainty as to whether the cause of death could have been a maternal or pregnancy-related cause, go back to Id10305; and repeat the questions, to ascertain whether the women could have been pregnant or recently delivered before death, and follow the same process again.</span>`
- **Previous Text:** `<span style="color:blue">ਉਪਰੋਕਤ ਨੋਟ ਉਦੋਂ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ ਜਦੋਂ Id10305/Id10312/Id10313/Id10334/Id10308 ਦੇ ਜਵਾਬ ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ ਹਨ। ਇਹਨਾਂ ਸਾਰੇ ਸਵਾਲਾਂ ਦੇ ਨਕਾਰਾਤਮਕ ਜਵਾਬ ਇਸ ਸਥਿਤੀ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੇ ਹਨ ਕਿ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਮੌਤ ਦੇ ਸਮੇਂ ਗਰਭਵਤੀ ਨਹੀਂ ਸੀ, ਅਤੇ ਇਹ ਵੀ ਕਿ ਮੌਤ ਕਿਸੇ ਜਣੇਪੇ ਜਾਂ ਗਰਭ ਅਵਸਥਾ ਖ਼ਤਮ ਹੋਣ ਦੇ 1 ਸਾਲ ਦੇ ਅੰਦਰ ਕਿਸੇ ਵੀ ਸਮੇਂ ਨਹੀਂ ਹੋਈ ਸੀ। ਅਜਿਹੀ ਸਥਿਤੀ ਵਿੱਚ, ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮੌਤ ਦਾ ਕਾਰਨ ਗਰਭ ਅਵਸਥਾ ਨਾਲ ਸਬੰਧਤ ਹੋਣ ਦੀ ਬਿਲਕੁਲ ਕੋਈ ਸੰਭਾਵਨਾ ਨਹੀਂ ਹੈ। ਇਸ ਲਈ, ਇਸ ਨੋਟ (Id10310) ਦੇ ਚੈੱਕਬਾਕਸ ਨੂੰ ਚੁਣ ਕੇ - ਇਹ ਪੁਸ਼ਟੀ ਹੁੰਦੀ ਹੈ ਕਿ ਮੌਤ ਕਿਸੇ ਵੀ ਤਰ੍ਹਾਂ ਗਰਭ ਅਵਸਥਾ ਨਾਲ ਸਬੰਧਤ ਨਹੀਂ ਸੀ, ਅਤੇ ਇਸ ਲਈ ਕਿਸੇ ਵੀ ਗਰਭ ਅਵਸਥਾ ਜਾਂ ਜਣੇਪੇ ਨਾਲ ਸਬੰਧਤ ਕਾਰਨਾਂ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ। ਇਸ ਲਈ, ਜਣੇਪੇ ਜਾਂ ਗਰਭ ਅਵਸਥਾ ਨਾਲ ਸਬੰਧਤ ਕਾਰਨਾਂ ਬਾਰੇ ਹੋਰ ਸਵਾਲਾਂ ਦੀ ਕੋਈ ਲੋੜ ਨਹੀਂ ਹੈ। ਜੇਕਰ ਕੋਈ ਸ਼ੱਕ ਹੈ ਕਿ ਕੀ ਮੌਤ ਦਾ ਕਾਰਨ ਗਰਭ ਅਵਸਥਾ ਜਾਂ ਜਣੇਪੇ ਨਾਲ ਸਬੰਧਤ ਕਾਰਨ ਹੋ ਸਕਦਾ ਹੈ, ਤਾਂ ਵਾਪਸ Id10305 'ਤੇ ਜਾਓ; ਅਤੇ ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਸਵਾਲ ਦੁਹਰਾਓ ਕਿ ਕੀ ਔਰਤ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਗਰਭਵਤੀ ਹੋ ਸਕਦੀ ਸੀ ਜਾਂ ਹਾਲ ਹੀ ਵਿੱਚ ਉਸਦਾ ਜਣੇਪਾ ਹੋਇਆ ਸੀ, ਅਤੇ ਫਿਰ ਉਹੀ ਪ੍ਰਕਿਰਿਆ ਦੁਬਾਰਾ ਅਪਣਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The note above appears when the answers to Id10305/Id10312/Id10313/Id10334/Id10308 are No/Don't know/Refused. Negative answers to all these questions point to the situation that the deceased person was not pregnant at the time of death, and also that death did not occur at any time within 1 year of any delivery or end of pregnancy. In such a situation, there is zero possibility of the deceased person's cause of death being pregnancy-related. Therefore, selecting the checkbox of this note (Id10310) - confirms that death was in no way related to pregnancy, and hence rules out any pregnancy- or delivery-related causes. Therefore, there is no need for further questions about delivery- or pregnancy-related causes. If there is any doubt as to whether the cause of death might be a pregnancy- or delivery-related cause, go back to Id10305; and repeat the questions to find out whether the woman could have been pregnant prior to death or had recently delivered, and then follow the same procedure again.</span>`
- **Corrected Text:** `<span style="color:blue">ਉਪਰੋਕਤ ਨੋਟ ਉਦੋਂ ਦਿਖਾਈ ਦਿੰਦਾ ਹੈ ਜਦੋਂ Id10305/Id10312/Id10313/Id10334/Id10308 ਦੇ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹਨ। ਇਹਨਾਂ ਸਾਰੇ ਸਵਾਲਾਂ ਦੇ ਨਕਾਰਾਤਮਕ ਜਵਾਬ ਇਸ ਸਥਿਤੀ ਵੱਲ ਇਸ਼ਾਰਾ ਕਰਦੇ ਹਨ ਕਿ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਮੌਤ ਦੇ ਸਮੇਂ ਗਰਭਵਤੀ ਨਹੀਂ ਸੀ, ਅਤੇ ਇਹ ਵੀ ਕਿ ਮੌਤ ਕਿਸੇ ਜਣੇਪੇ ਜਾਂ ਗਰਭ ਅਵਸਥਾ ਖ਼ਤਮ ਹੋਣ ਦੇ 1 ਸਾਲ ਦੇ ਅੰਦਰ ਕਿਸੇ ਵੀ ਸਮੇਂ ਨਹੀਂ ਹੋਈ ਸੀ। ਅਜਿਹੀ ਸਥਿਤੀ ਵਿੱਚ, ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਮੌਤ ਦਾ ਕਾਰਨ ਗਰਭ ਅਵਸਥਾ ਨਾਲ ਸਬੰਧਤ ਹੋਣ ਦੀ ਬਿਲਕੁਲ ਕੋਈ ਸੰਭਾਵਨਾ ਨਹੀਂ ਹੈ। ਇਸ ਲਈ, ਇਸ ਨੋਟ (Id10310) ਦੇ ਚੈੱਕਬਾਕਸ ਨੂੰ ਚੁਣ ਕੇ - ਇਹ ਪੁਸ਼ਟੀ ਹੁੰਦੀ ਹੈ ਕਿ ਮੌਤ ਕਿਸੇ ਵੀ ਤਰ੍ਹਾਂ ਗਰਭ ਅਵਸਥਾ ਨਾਲ ਸਬੰਧਤ ਨਹੀਂ ਸੀ, ਅਤੇ ਇਸ ਲਈ ਕਿਸੇ ਵੀ ਗਰਭ ਅਵਸਥਾ ਜਾਂ ਜਣੇਪੇ ਨਾਲ ਸਬੰਧਤ ਕਾਰਨਾਂ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ। ਇਸ ਲਈ, ਜਣੇਪੇ ਜਾਂ ਗਰਭ ਅਵਸਥਾ ਨਾਲ ਸਬੰਧਤ ਕਾਰਨਾਂ ਬਾਰੇ ਹੋਰ ਸਵਾਲਾਂ ਦੀ ਕੋਈ ਲੋੜ ਨਹੀਂ ਹੈ। ਜੇਕਰ ਕੋਈ ਸ਼ੱਕ ਹੈ ਕਿ ਕੀ ਮੌਤ ਦਾ ਕਾਰਨ ਗਰਭ ਅਵਸਥਾ ਜਾਂ ਜਣੇਪੇ ਨਾਲ ਸਬੰਧਤ ਕਾਰਨ ਹੋ ਸਕਦਾ ਹੈ, ਤਾਂ ਵਾਪਸ Id10305 'ਤੇ ਜਾਓ; ਅਤੇ ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਸਵਾਲ ਦੁਹਰਾਓ ਕਿ ਕੀ ਔਰਤ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਗਰਭਵਤੀ ਹੋ ਸਕਦੀ ਸੀ ਜਾਂ ਹਾਲ ਹੀ ਵਿੱਚ ਉਸਦਾ ਜਣੇਪਾ ਹੋਇਆ ਸੀ, ਅਤੇ ਫਿਰ ਉਹੀ ਪ੍ਰਕਿਰਿਆ ਦੁਬਾਰਾ ਅਪਣਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The above note appears when the answers to Id10305/Id10312/Id10313/Id10334/Id10308 are "No/Don't know/Refused to answer". Negative answers to all these questions point to the situation that the deceased person was not pregnant at the time of death, and also that the death did not occur at any time within 1 year of any delivery or end of pregnancy. In such a situation, there is absolutely no possibility of the deceased person's cause of death being related to pregnancy. Therefore, by selecting the checkbox of this note (Id10310) - it is confirmed that the death was in no way related to pregnancy, and therefore rules out any causes related to pregnancy or delivery. Therefore, there is no need for further questions about causes related to delivery or pregnancy. If there is any doubt whether the cause of death could be a cause related to pregnancy or delivery, go back to Id10305; and repeat the questions to find out whether the woman might have been pregnant before death or had recently had a delivery, and then follow the same procedure again.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M340. `question / Id10312 / guidance_hint`
- **Item:** `question / Id10312 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is to confirm whether the death occurred during the process of delivering the baby, i.e. the death occurred after the labour pains had started and some signs of progression of labour had been observed. However, the death occurred before the delivery was completed. Complete delivery is defined as delivery of the baby. Cases in which death occurs from incomplete placental delivery should be considered post partum. This determination may be sometimes difficult for respondents who are not familiar with the process of labour – hence the choice of respondent is important – where available, a female relative with close proximity should be chosen as the respondent, even if not a member of the household. A “YES” response to this question excludes women dying during abortion or miscarriage. If the answer is "YES", then skip to Id10309. If the answer is "NO/DK/Ref", continue to Id10313. </span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਇਹ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਹੈ ਕਿ ਕੀ ਮੌਤ ਬੱਚੇ ਦੇ ਜਣੇਪੇ ਦੀ ਪ੍ਰਕਿਰਿਆ ਦੌਰਾਨ ਹੋਈ ਸੀ, ਭਾਵ ਮੌਤ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਸ਼ੁਰੂ ਹੋਣ ਅਤੇ ਜਣੇਪੇ ਦੇ ਅੱਗੇ ਵਧਣ ਦੇ ਕੁਝ ਲੱਛਣ ਦਿਖਣ ਤੋਂ ਬਾਅਦ ਹੋਈ ਸੀ। ਪਰ, ਮੌਤ ਜਣੇਪਾ ਪੂਰਾ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਹੋਈ ਸੀ। ਪੂਰਾ ਜਣੇਪਾ ਬੱਚੇ ਦੇ ਜਨਮ ਵਜੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤਾ ਗਿਆ ਹੈ। ਉਹ ਮਾਮਲੇ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਔਲ (ਜੇਰ) ਪੂਰੀ ਤਰ੍ਹਾਂ ਬਾਹਰ ਨਾ ਨਿਕਲਣ ਕਾਰਨ ਮੌਤ ਹੁੰਦੀ ਹੈ, ਉਹਨਾਂ ਨੂੰ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਇਹ ਫੈਸਲਾ ਉਹਨਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਲਈ ਕਈ ਵਾਰ ਮੁਸ਼ਕਲ ਹੋ ਸਕਦਾ ਹੈ ਜੋ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਦੀ ਪ੍ਰਕਿਰਿਆ ਤੋਂ ਚੰਗੀ ਤਰ੍ਹਾਂ ਜਾਣੂ ਨਹੀਂ ਹਨ – ਇਸ ਲਈ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦੀ ਚੋਣ ਮਹੱਤਵਪੂਰਨ ਹੈ – ਜਿੱਥੇ ਉਪਲਬਧ ਹੋਵੇ, ਕਿਸੇ ਨੇੜਲੀ ਮਹਿਲਾ ਰਿਸ਼ਤੇਦਾਰ ਨੂੰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵਜੋਂ ਚੁਣਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ, ਭਾਵੇਂ ਉਹ ਪਰਿਵਾਰ ਦੀ ਮੈਂਬਰ ਨਾ ਵੀ ਹੋਵੇ। ਇਸ ਸਵਾਲ ਦਾ "ਹਾਂ" ਜਵਾਬ ਉਹਨਾਂ ਔਰਤਾਂ ਨੂੰ ਵੱਖ ਕਰਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਦੀ ਮੌਤ ਗਰਭਪਾਤ ਜਾਂ ਗਰਭ ਡਿੱਗਣ ਦੌਰਾਨ ਹੋਈ ਸੀ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10309 'ਤੇ ਜਾਓ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10313 'ਤੇ ਜਾਰੀ ਰੱਖੋ। </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is to confirm whether death occurred during the process of delivering the baby, meaning death occurred after labour pains started and some signs of labour progression appeared. However, death occurred before delivery was completed. Complete delivery is defined as birth of the baby. Cases in which death occurs due to the placenta (afterbirth) not coming out completely should be considered postpartum (after delivery). This determination may sometimes be difficult for respondents who are not well acquainted with the process of labour pains – therefore choice of respondent is important – where available, a close female relative should be selected as respondent, even if she is not a member of the household. A "Yes" answer to this question excludes women who died during abortion or miscarriage. If the answer is "Yes", go to Id10309. If the answer is "No/Don't know/Refused", continue to Id10313. </span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਇਹ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਹੈ ਕਿ ਕੀ ਮੌਤ ਬੱਚੇ ਦੇ ਜਣੇਪੇ ਦੀ ਪ੍ਰਕਿਰਿਆ ਦੌਰਾਨ ਹੋਈ ਸੀ, ਭਾਵ ਮੌਤ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਸ਼ੁਰੂ ਹੋਣ ਅਤੇ ਜਣੇਪੇ ਦੇ ਅੱਗੇ ਵਧਣ ਦੇ ਕੁਝ ਲੱਛਣ ਦਿਖਣ ਤੋਂ ਬਾਅਦ ਹੋਈ ਸੀ। ਪਰ, ਮੌਤ ਜਣੇਪਾ ਪੂਰਾ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਹੋਈ ਸੀ। ਪੂਰਾ ਜਣੇਪਾ ਬੱਚੇ ਦੇ ਜਨਮ ਵਜੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤਾ ਗਿਆ ਹੈ। ਉਹ ਮਾਮਲੇ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਔਲ (ਜੇਰ) ਪੂਰੀ ਤਰ੍ਹਾਂ ਬਾਹਰ ਨਾ ਨਿਕਲਣ ਕਾਰਨ ਮੌਤ ਹੁੰਦੀ ਹੈ, ਉਹਨਾਂ ਨੂੰ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਇਹ ਫੈਸਲਾ ਉਹਨਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਲਈ ਕਈ ਵਾਰ ਮੁਸ਼ਕਲ ਹੋ ਸਕਦਾ ਹੈ ਜੋ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਦੀ ਪ੍ਰਕਿਰਿਆ ਤੋਂ ਚੰਗੀ ਤਰ੍ਹਾਂ ਜਾਣੂ ਨਹੀਂ ਹਨ – ਇਸ ਲਈ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦੀ ਚੋਣ ਮਹੱਤਵਪੂਰਨ ਹੈ – ਜਿੱਥੇ ਉਪਲਬਧ ਹੋਵੇ, ਕਿਸੇ ਨੇੜਲੀ ਮਹਿਲਾ ਰਿਸ਼ਤੇਦਾਰ ਨੂੰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵਜੋਂ ਚੁਣਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ, ਭਾਵੇਂ ਉਹ ਪਰਿਵਾਰ ਦੀ ਮੈਂਬਰ ਨਾ ਵੀ ਹੋਵੇ। ਇਸ ਸਵਾਲ ਦਾ "ਹਾਂ" ਜਵਾਬ ਉਹਨਾਂ ਔਰਤਾਂ ਨੂੰ ਵੱਖ ਕਰਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਦੀ ਮੌਤ ਗਰਭਪਾਤ ਜਾਂ ਗਰਭ ਡਿੱਗਣ ਦੌਰਾਨ ਹੋਈ ਸੀ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10309 'ਤੇ ਜਾਓ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10313 'ਤੇ ਜਾਰੀ ਰੱਖੋ। </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is to confirm whether the death occurred during the process of delivering a baby, i.e., death occurred after labor pains started and some signs of progression of delivery appeared. However, death occurred before delivery was completed. Complete delivery is defined as the birth of the baby. Cases in which death occurs due to the placenta (afterbirth) not coming out completely should be considered as after delivery. This decision can sometimes be difficult for respondents who are not well acquainted with the process of labor pains – therefore the choice of respondent is important – where available, a close female relative should be selected as the respondent, even if she is not a member of the family/household. A "Yes" answer to this question separates out those women whose death occurred during abortion or miscarriage. If the answer is "Yes", go to Id10309. If the answer is "No/Don't know/Refused to answer", continue to Id10313. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M341. `question / Id10313 / guidance_hint`
- **Item:** `question / Id10313 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Most maternal deaths occur just after the delivery. This question is to confirm that the death occurred after the baby was delivered, and not during pregnancy or labour (period of delivery).Note that a maternal death is relevant up to 1 year after delivering a baby. If "YES", proceed to Id10314. If "NO/DK/Ref", skip to Id10334.</span>`
- **Previous Text:** `<span style="color:blue">ਜ਼ਿਆਦਾਤਰ ਮਾਵਾਂ ਦੀ ਮੌਤ ਜਣੇਪੇ ਤੋਂ ਤੁਰੰਤ ਬਾਅਦ ਹੁੰਦੀ ਹੈ। ਇਹ ਸਵਾਲ ਇਹ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਹੈ ਕਿ ਮੌਤ ਬੱਚੇ ਦੇ ਜਨਮ ਤੋਂ ਬਾਅਦ ਹੋਈ ਸੀ, ਨਾ ਕਿ ਗਰਭ ਅਵਸਥਾ ਜਾਂ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ (ਜਣੇਪੇ ਦਾ ਸਮਾਂ) ਦੌਰਾਨ। ਧਿਆਨ ਦਿਓ ਕਿ ਮਾਂ ਦੀ ਮੌਤ ਬੱਚੇ ਦੇ ਜਣੇਪੇ ਤੋਂ 1 ਸਾਲ ਬਾਅਦ ਤੱਕ ਢੁਕਵੀਂ ਮੰਨੀ ਜਾਂਦੀ ਹੈ। ਜੇਕਰ "ਹਾਂ" ਹੈ, ਤਾਂ Id10314 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10334 'ਤੇ ਜਾਓ。</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Most maternal deaths occur immediately after delivery. This question is to confirm that death occurred after the birth of the baby, rather than during pregnancy or labour pains (time of delivery). Note that maternal death is considered relevant up to 1 year after delivery of the baby. If "Yes", go to Id10314. If "No/Don't know/Refused", go to Id10334.</span>`
- **Corrected Text:** `<span style="color:blue">ਜ਼ਿਆਦਾਤਰ ਮਾਵਾਂ ਦੀ ਮੌਤ ਜਣੇਪੇ ਤੋਂ ਤੁਰੰਤ ਬਾਅਦ ਹੁੰਦੀ ਹੈ। ਇਹ ਸਵਾਲ ਇਹ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਹੈ ਕਿ ਮੌਤ ਬੱਚੇ ਦੇ ਜਨਮ ਤੋਂ ਬਾਅਦ ਹੋਈ ਸੀ, ਨਾ ਕਿ ਗਰਭ ਅਵਸਥਾ ਜਾਂ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ (ਜਣੇਪੇ ਦਾ ਸਮਾਂ) ਦੌਰਾਨ। ਧਿਆਨ ਦਿਓ ਕਿ ਮਾਂ ਦੀ ਮੌਤ ਬੱਚੇ ਦੇ ਜਣੇਪੇ ਤੋਂ 1 ਸਾਲ ਬਾਅਦ ਤੱਕ ਢੁਕਵੀਂ ਮੰਨੀ ਜਾਂਦੀ ਹੈ। ਜੇਕਰ "ਹਾਂ" ਹੈ, ਤਾਂ Id10314 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10334 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Most maternal deaths occur immediately after delivery. This question is to confirm that death occurred after the birth of the baby, and not during pregnancy or labor pains (time of delivery). Note that a maternal death is considered relevant up to 1 year after delivery of the baby. If "Yes", go to Id10314. If "No/Don't know/Refused to answer", go to Id10334.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. Foreign CJK punctuation (`U+3002`): ends with CJK ideographic full stop `'。'` (`'Id10334 \'ਤੇ ਜਾਓ。'`) instead of Gurmukhi danda `'।'`. (BT note: Note CJK fullwidth period '。' (`U+3002`) at the end of Id10313|guidance_hint ('Id10334 'ਤੇ ਜਾਓ。')!)

### M342. `question / Id10314 / guidance_hint`
- **Item:** `question / Id10314 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is used to ascertain the time period between delivery and death. Several maternal causes are known to cause death within the first day after delivery, most importantly bleeding that occurs after delivery of the baby. If "YES", skip to Id10309. If "NO/DK/Ref", continue to the next question. </span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਜਣੇਪੇ ਅਤੇ ਮੌਤ ਵਿਚਕਾਰਲੇ ਸਮੇਂ ਦਾ ਪਤਾ ਲਗਾਉਣ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਕਈ ਮਾਵਾਂ ਸੰਬੰਧੀ ਕਾਰਨ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਪਹਿਲੇ ਦਿਨ ਅੰਦਰ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣਦੇ ਹਨ, ਸਭ ਤੋਂ ਮਹੱਤਵਪੂਰਨ ਬੱਚੇ ਦੇ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਖ਼ੂਨ ਵਗਣਾ ਹੈ। ਜੇਕਰ "ਹਾਂ", ਤਾਂ Id10309 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ", ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ। </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is used to find out the time interval between delivery and death. Many maternal causes lead to death within the first day after delivery, the most important being bleeding after delivery of the baby. If "Yes", go to Id10309. If "No/Don't know/Refused to answer", proceed to the next question. </span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਜਣੇਪੇ ਅਤੇ ਮੌਤ ਵਿਚਕਾਰਲੇ ਸਮੇਂ ਦਾ ਪਤਾ ਲਗਾਉਣ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਕਈ ਮਾਵਾਂ ਸੰਬੰਧੀ ਕਾਰਨ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਪਹਿਲੇ ਦਿਨ ਅੰਦਰ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣਦੇ ਹਨ, ਸਭ ਤੋਂ ਮਹੱਤਵਪੂਰਨ ਬੱਚੇ ਦੇ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਖ਼ੂਨ ਵਗਣਾ ਹੈ। ਜੇਕਰ "ਹਾਂ", ਤਾਂ Id10309 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ", ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ। </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is used to determine the time interval between delivery and death. Several maternal-related causes cause death within the first day after delivery, the most important being bleeding after delivery of the baby. If "Yes", go to Id10309. If "No/Don't know/Refused to answer", go to the next question. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M343. `question / Id10320 / guidance_hint`
- **Item:** `question / Id10320 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask and record whether any of the child births had taken place through operations. The history of previous Caesarean sections increases the risk of certain maternal causes of death. Some respondents may not be aware of the term Caesarean section so you can also ask about a surgical or operative abdominal delivery.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਅਤੇ ਦਰਜ ਕਰੋ ਕਿ ਕੀ ਬੱਚਿਆਂ ਵਿੱਚੋਂ ਕੋਈ ਜਨਮ ਆਪ੍ਰੇਸ਼ਨ ਰਾਹੀਂ ਹੋਇਆ ਸੀ। ਪਿਛਲੇ ਸਿਜ਼ੇਰੀਅਨ ਸੈਕਸ਼ਨ (ਵੱਡੇ ਆਪ੍ਰੇਸ਼ਨ) ਦਾ ਇਤਿਹਾਸ ਮਾਵਾਂ ਦੀ ਮੌਤ ਦੇ ਕੁਝ ਖ਼ਾਸ ਕਾਰਨਾਂ ਦੇ ਜੋਖ਼ਮ ਨੂੰ ਵਧਾਉਂਦਾ ਹੈ। ਕੁਝ ਉੱਤਰਦਾਤਾਵਾਂ ਨੂੰ ਸਿਜ਼ੇਰੀਅਨ ਸੈਕਸ਼ਨ ਸ਼ਬਦ ਬਾਰੇ ਪਤਾ ਨਹੀਂ ਹੋ ਸਕਦਾ, ਇਸ ਲਈ ਤੁਸੀਂ ਪੇਟ ਦੇ ਆਪ੍ਰੇਸ਼ਨ ਰਾਹੀਂ ਜਣੇਪੇ ਬਾਰੇ ਵੀ ਪੁੱਛ ਸਕਦੇ ਹੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask and record whether any of the childbirths took place via operation. A history of previous caesarean section (major operation) increases the risk of certain specific causes of maternal death. Some respondents may not know the term caesarean section, so you may also ask about delivery via abdominal operation.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਅਤੇ ਦਰਜ ਕਰੋ ਕਿ ਕੀ ਬੱਚਿਆਂ ਵਿੱਚੋਂ ਕੋਈ ਜਨਮ ਆਪ੍ਰੇਸ਼ਨ ਰਾਹੀਂ ਹੋਇਆ ਸੀ। ਪਿਛਲੇ ਸਿਜ਼ੇਰੀਅਨ ਸੈਕਸ਼ਨ (ਵੱਡੇ ਆਪ੍ਰੇਸ਼ਨ) ਦਾ ਇਤਿਹਾਸ ਮਾਵਾਂ ਦੀ ਮੌਤ ਦੇ ਕੁਝ ਖ਼ਾਸ ਕਾਰਨਾਂ ਦੇ ਜੋਖ਼ਮ ਨੂੰ ਵਧਾਉਂਦਾ ਹੈ। ਕੁਝ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਨੂੰ ਸਿਜ਼ੇਰੀਅਨ ਸੈਕਸ਼ਨ ਸ਼ਬਦ ਬਾਰੇ ਪਤਾ ਨਹੀਂ ਹੋ ਸਕਦਾ, ਇਸ ਲਈ ਤੁਸੀਂ ਪੇਟ ਦੇ ਆਪ੍ਰੇਸ਼ਨ ਰਾਹੀਂ ਜਣੇਪੇ ਬਾਰੇ ਵੀ ਪੁੱਛ ਸਕਦੇ ਹੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask and record whether any of the births among the children was through an operation. A history of previous Caesarean section (major operation) increases the risk of certain specific causes of maternal death. Some respondents may not know the term Caesarean section, so you can also ask about delivery through an abdominal operation.</span>`
- **Clinical / Verbal Autopsy Rationale:** Register/glossary drift on `'respondent'`: uses formal Sanskritized `'ਉੱਤਰਦਾਤਾ'`/`'ਉੱਤਰਦਾਤਾਵਾਂ'` instead of form-wide plain Punjabi `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ'`/`'ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ'`. (BT note: Formal 'ਉੱਤਰਦਾਤਾਵਾਂ' used.)

### M344. `question / Id10322_b / guidance_hint`
- **Item:** `question / Id10322_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Foul smelling vaginal discharge is indicative of infection of the birth canal, and can be noticed after delivery or abortion. There may be accompanying signs of pain in the lower abdomen and fever. Probe carefully and record the responses. For women that had an abortion or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) skip to Id10319. Otherwise, continue to Id10331. NOTE: The following questions Id10331-Id10337 are only relevant for women that died during or post-delivery (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES).</span>`
- **Previous Text:** `<span style="color:blue">ਬਦਬੂਦਾਰ ਯੋਨੀ ਡਿਸਚਾਰਜ (ਗੰਦਾ ਪਾਣੀ ਪੈਣਾ) ਜਨਮ ਨਲੀ ਵਿੱਚ ਇਨਫੈਕਸ਼ਨ ਦਾ ਸੰਕੇਤ ਹੈ, ਅਤੇ ਇਹ ਜਣੇਪੇ ਜਾਂ ਗਰਭਪਾਤ ਤੋਂ ਬਾਅਦ ਦੇਖਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਇਸ ਦੇ ਨਾਲ ਪੇਟ ਦੇ ਹੇਠਲੇ ਹਿੱਸੇ ਵਿੱਚ ਦਰਦ ਅਤੇ ਬੁਖ਼ਾਰ ਦੇ ਲੱਛਣ ਵੀ ਹੋ ਸਕਦੇ ਹਨ। ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ ਅਤੇ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜਿਨ੍ਹਾਂ ਔਰਤਾਂ ਦਾ ਗਰਭਪਾਤ ਹੋਇਆ ਸੀ ਜਾਂ ਗਰਭ ਡਿੱਗ ਗਿਆ ਸੀ (ਭਾਵ, Id10334=YES; (Id10313=NO ਅਤੇ Id10308=YES)), Id10319 'ਤੇ ਜਾਓ। ਨਹੀਂ ਤਾਂ, Id10331 'ਤੇ ਜਾਰੀ ਰੱਖੋ। ਨੋਟ: ਹੇਠਾਂ ਦਿੱਤੇ ਸਵਾਲ Id10331-Id10337 ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਔਰਤਾਂ ਲਈ ਢੁਕਵੇਂ ਹਨ ਜਿਨ੍ਹਾਂ ਦੀ ਮੌਤ ਜਣੇਪੇ ਦੌਰਾਨ ਜਾਂ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਹੋਈ ਸੀ (ਭਾਵ, Id10312=YES; Id10313=YES; Id10313=YES ਅਤੇ Id10308=YES)।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Foul-smelling vaginal discharge (passing foul water) is a sign of infection in the birth canal, and this may be observed after delivery or abortion. It may also be accompanied by symptoms of pain in the lower part of the abdomen and fever. Probe carefully and record the answer. For women who had an abortion or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)), go to Id10319. Otherwise, continue to Id10331. Note: The questions below Id10331-Id10337 are relevant solely to women who died during delivery or after delivery (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES).</span>`
- **Corrected Text:** `<span style="color:blue">ਬਦਬੂਦਾਰ ਯੋਨੀ ਡਿਸਚਾਰਜ (ਗੰਦਾ ਪਾਣੀ ਪੈਣਾ) ਜਨਮ ਨਲੀ ਵਿੱਚ ਇਨਫੈਕਸ਼ਨ ਦਾ ਸੰਕੇਤ ਹੈ, ਅਤੇ ਇਹ ਜਣੇਪੇ ਜਾਂ ਗਰਭਪਾਤ ਤੋਂ ਬਾਅਦ ਦੇਖਿਆ ਜਾ ਸਕਦਾ ਹੈ। ਇਸ ਦੇ ਨਾਲ ਪੇਟ ਦੇ ਹੇਠਲੇ ਹਿੱਸੇ ਵਿੱਚ ਦਰਦ ਅਤੇ ਬੁਖ਼ਾਰ ਦੇ ਲੱਛਣ ਵੀ ਹੋ ਸਕਦੇ ਹਨ। ਧਿਆਨ ਨਾਲ ਪੁੱਛਗਿੱਛ ਕਰੋ ਅਤੇ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜਿਨ੍ਹਾਂ ਔਰਤਾਂ ਦਾ ਗਰਭਪਾਤ ਹੋਇਆ ਸੀ ਜਾਂ ਗਰਭ ਡਿੱਗ ਗਿਆ ਸੀ (ਭਾਵ, Id10334=ਹਾਂ; (Id10313=ਨਹੀਂ ਅਤੇ Id10308=ਹਾਂ)), Id10319 'ਤੇ ਜਾਓ। ਨਹੀਂ ਤਾਂ, Id10331 'ਤੇ ਜਾਰੀ ਰੱਖੋ। ਨੋਟ: ਹੇਠਾਂ ਦਿੱਤੇ ਸਵਾਲ Id10331-Id10337 ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਔਰਤਾਂ ਲਈ ਢੁਕਵੇਂ ਹਨ ਜਿਨ੍ਹਾਂ ਦੀ ਮੌਤ ਜਣੇਪੇ ਦੌਰਾਨ ਜਾਂ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਹੋਈ ਸੀ (ਭਾਵ, Id10312=ਹਾਂ; Id10313=ਹਾਂ; Id10313=ਹਾਂ ਅਤੇ Id10308=ਹਾਂ)।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Foul-smelling vaginal discharge (passing dirty fluid) is a sign of infection in the birth canal, and it can be seen after delivery or abortion/miscarriage. Along with this, there may also be symptoms of lower abdominal pain and fever. Inquire carefully and record the answer. For women who had an abortion or miscarriage (i.e., Id10334=Yes; (Id10313=No and Id10308=Yes)), go to Id10319. Otherwise, continue to Id10331. Note: The following questions Id10331-Id10337 are only relevant for those women who died during delivery or after delivery (i.e., Id10312=Yes; Id10313=Yes; Id10313=Yes and Id10308=Yes).</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `YES, NO` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: English 'YES' and 'NO' retained in logic expressions.)

### M345. `question / Id10323 / guidance_hint`
- **Item:** `question / Id10323 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Convulsions are rapid twitching or jerking movements of parts of the limbs or sometimes the entire limbs which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements. Convulsions are a serious sign, and are usually remembered by observers, and hence reported by respondents. Confirm the definition of convulsions carefully, if necessary with a demonstration, and record the response accordingly. Convulsions can indicate eclampsia (toxaemia of pregnancy), epilepsy, or several other serious medical conditions. The timing of the onset of these convulsions is important to distinguish the condition. Note that the last 3 months of pregnancy refers to the 7th-9th months of a full-term pregnancy.</span>`
- **Previous Text:** `<span style="color:blue">ਦੌਰੇ (ਫਿੱਟਸ) ਅੰਗਾਂ ਦੇ ਹਿੱਸਿਆਂ ਜਾਂ ਕਈ ਵਾਰ ਪੂਰੇ ਅੰਗਾਂ ਦੇ ਤੇਜ਼ੀ ਨਾਲ ਫੜਕਣ ਜਾਂ ਝਟਕੇ ਲੱਗਣ ਵਾਲੀਆਂ ਹਰਕਤਾਂ ਹੁੰਦੀਆਂ ਹਨ ਜੋ ਅਕਸਰ ਬੇਹੋਸ਼ ਹੋਣ ਤੋਂ ਬਾਅਦ ਸ਼ਾਂਤ ਹੋ ਜਾਂਦੀਆਂ ਹਨ। ਦੌਰੇ (ਫਿੱਟਸ) ਲਈ ਆਮ ਸ਼ਬਦ ਫਿੱਟਸ ਹੈ, ਅਤੇ ਅਜਿਹੀਆਂ ਹਰਕਤਾਂ ਲਈ ਅਕਸਰ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਵੀ ਹੁੰਦਾ ਹੈ। ਦੌਰੇ (ਫਿੱਟਸ) ਇੱਕ ਗੰਭੀਰ ਸੰਕੇਤ ਹਨ, ਅਤੇ ਆਮ ਤੌਰ 'ਤੇ ਦੇਖਣ ਵਾਲਿਆਂ ਨੂੰ ਯਾਦ ਰਹਿੰਦੇ ਹਨ, ਅਤੇ ਇਸ ਲਈ ਉੱਤਰਦਾਤਾਵਾਂ ਦੁਆਰਾ ਦੱਸੇ ਜਾਂਦੇ ਹਨ। ਦੌਰੇ (ਫਿੱਟਸ) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦੀ ਧਿਆਨ ਨਾਲ ਪੁਸ਼ਟੀ ਕਰੋ, ਜੇ ਲੋੜ ਹੋਵੇ ਤਾਂ ਕਰਕੇ ਦਿਖਾਓ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਦੌਰੇ (ਫਿੱਟਸ) ਇਕਲੈਂਪਸੀਆ (ਗਰਭ ਅਵਸਥਾ ਦਾ ਜ਼ਹਿਰੀਲਾਪਣ), ਮਿਰਗੀ, ਜਾਂ ਕਈ ਹੋਰ ਗੰਭੀਰ ਡਾਕਟਰੀ ਸਥਿਤੀਆਂ ਦਾ ਸੰਕੇਤ ਦੇ ਸਕਦੇ ਹਨ। ਇਸ ਸਥਿਤੀ ਦੀ ਪਛਾਣ ਕਰਨ ਲਈ ਇਹਨਾਂ ਦੌਰਿਆਂ ਦੇ ਸ਼ੁਰੂ ਹੋਣ ਦਾ ਸਮਾਂ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਧਿਆਨ ਦਿਓ ਕਿ ਗਰਭ ਅਵਸਥਾ ਦੇ ਆਖਰੀ 3 ਮਹੀਨਿਆਂ ਦਾ ਮਤਲਬ ਪੂਰੇ ਸਮੇਂ ਦੀ ਗਰਭ ਅਵਸਥਾ ਦੇ 7ਵੇਂ ਤੋਂ 9ਵੇਂ ਮਹੀਨੇ ਹਨ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Convulsions (fits) are rapid twitching or jerking movements of parts of limbs or sometimes entire limbs that often subside after losing consciousness. The common word for convulsions (fits) is fits, and there is often a local term for such movements as well. Convulsions (fits) are a serious sign, and are usually remembered by onlookers, and hence reported by respondents. Carefully confirm the definition of convulsions (fits), demonstrate if needed, and record the answer accordingly. Convulsions (fits) may indicate eclampsia (toxaemia of pregnancy), epilepsy, or several other serious medical conditions. The timing of onset of these convulsions is important for identifying this condition. Note that the last 3 months of pregnancy refer to the 7th to 9th months of a full-term pregnancy.</span>`
- **Corrected Text:** `<span style="color:blue">ਦੌਰੇ (ਫਿੱਟਸ) ਅੰਗਾਂ ਦੇ ਹਿੱਸਿਆਂ ਜਾਂ ਕਈ ਵਾਰ ਪੂਰੇ ਅੰਗਾਂ ਦੇ ਤੇਜ਼ੀ ਨਾਲ ਫੜਕਣ ਜਾਂ ਝਟਕੇ ਲੱਗਣ ਵਾਲੀਆਂ ਹਰਕਤਾਂ ਹੁੰਦੀਆਂ ਹਨ ਜੋ ਅਕਸਰ ਵਿਅਕਤੀ ਦੇ ਬੇਹੋਸ਼ ਹੋਣ 'ਤੇ ਰੁਕ ਜਾਂਦੀਆਂ ਹਨ। ਦੌਰੇ (ਫਿੱਟਸ) ਲਈ ਆਮ ਸ਼ਬਦ ਫਿੱਟਸ ਹੈ, ਅਤੇ ਅਜਿਹੀਆਂ ਹਰਕਤਾਂ ਲਈ ਅਕਸਰ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਵੀ ਹੁੰਦਾ ਹੈ। ਦੌਰੇ (ਫਿੱਟਸ) ਇੱਕ ਗੰਭੀਰ ਸੰਕੇਤ ਹਨ, ਅਤੇ ਆਮ ਤੌਰ 'ਤੇ ਦੇਖਣ ਵਾਲਿਆਂ ਨੂੰ ਯਾਦ ਰਹਿੰਦੇ ਹਨ, ਅਤੇ ਇਸ ਲਈ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਦੁਆਰਾ ਦੱਸੇ ਜਾਂਦੇ ਹਨ। ਦੌਰੇ (ਫਿੱਟਸ) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦੀ ਧਿਆਨ ਨਾਲ ਪੁਸ਼ਟੀ ਕਰੋ, ਜੇ ਲੋੜ ਹੋਵੇ ਤਾਂ ਕਰਕੇ ਦਿਖਾਓ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਦੌਰੇ (ਫਿੱਟਸ) ਇਕਲੈਂਪਸੀਆ (ਗਰਭ ਅਵਸਥਾ ਦਾ ਜ਼ਹਿਰੀਲਾਪਣ), ਮਿਰਗੀ, ਜਾਂ ਕਈ ਹੋਰ ਗੰਭੀਰ ਡਾਕਟਰੀ ਸਥਿਤੀਆਂ ਦਾ ਸੰਕੇਤ ਦੇ ਸਕਦੇ ਹਨ। ਇਸ ਸਥਿਤੀ ਦੀ ਪਛਾਣ ਕਰਨ ਲਈ ਇਹਨਾਂ ਦੌਰਿਆਂ ਦੇ ਸ਼ੁਰੂ ਹੋਣ ਦਾ ਸਮਾਂ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਧਿਆਨ ਦਿਓ ਕਿ ਗਰਭ ਅਵਸਥਾ ਦੇ ਆਖਰੀ 3 ਮਹੀਨਿਆਂ ਦਾ ਮਤਲਬ ਪੂਰੇ ਸਮੇਂ ਦੀ ਗਰਭ ਅਵਸਥਾ ਦੇ 7ਵੇਂ ਤੋਂ 9ਵੇਂ ਮਹੀਨੇ ਹਨ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Convulsions/seizures (fits) are rapid twitching or jerking movements of parts of limbs or sometimes entire limbs that often stop when the person becomes unconscious. The common term for convulsions (fits) is fits, and there is often a local term for such movements as well. Convulsions (fits) are a serious sign, and are usually remembered by witnesses, and are therefore reported by respondents. Carefully confirm the definition of convulsions (fits), demonstrate if necessary, and record the answer accordingly. Convulsions (fits) can indicate eclampsia (toxemia/poisoning of pregnancy), epilepsy, or several other serious medical conditions. The timing of onset of these convulsions is important to identify this condition. Note that the last 3 months of pregnancy mean the 7th to 9th months of a full-term pregnancy.</span>`
- **Clinical / Verbal Autopsy Rationale:** Register/glossary drift on `'respondent'`: uses formal Sanskritized `'ਉੱਤਰਦਾਤਾ'`/`'ਉੱਤਰਦਾਤਾਵਾਂ'` instead of form-wide plain Punjabi `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ'`/`'ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ'`. (BT note: Note formal term 'ਉੱਤਰਦਾਤਾਵਾਂ' used for respondents.)

### M346. `question / Id10324 / guidance_hint`
- **Item:** `question / Id10324 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Blurred vision means dimness of sight in normal light. This may or may not be accompanied by convulsions. Blurred vision is a subjective symptom, and may not be reported by the patient to her relatives. Explain the meaning of blurred vision, and record the response accordingly. The last 3 months of pregnancy refers to the 7th-9th months of a full-term pregnancy. For women that died during pregnancy (i.e., Id10305=YES), skip to Id10319. For women that had an abortion or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) skip to Id10329_b. For women that died during or post-delivery (i.e.,  Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES), continue to Id10328.</span>`
- **Previous Text:** `<span style="color:blue">ਧੁੰਦਲਾ ਦਿਖਾਈ ਦੇਣ ਦਾ ਮਤਲਬ ਹੈ ਆਮ ਰੌਸ਼ਨੀ ਵਿੱਚ ਨਜ਼ਰ ਦੀ ਕਮਜ਼ੋਰੀ ਜਾਂ ਘੱਟ ਦਿਖਣਾ। ਇਸ ਦੇ ਨਾਲ ਦੌਰੇ (ਫਿੱਟਸ) ਪੈ ਵੀ ਸਕਦੇ ਹਨ ਜਾਂ ਨਹੀਂ ਵੀ। ਧੁੰਦਲਾ ਦਿਖਾਈ ਦੇਣਾ ਇੱਕ ਨਿੱਜੀ ਲੱਛਣ ਹੈ, ਅਤੇ ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਮਰੀਜ਼ ਨੇ ਆਪਣੇ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਇਸ ਬਾਰੇ ਨਾ ਦੱਸਿਆ ਹੋਵੇ। ਧੁੰਦਲਾ ਦਿਖਾਈ ਦੇਣ ਦਾ ਮਤਲਬ ਸਮਝਾਓ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਗਰਭ ਅਵਸਥਾ ਦੇ ਆਖਰੀ 3 ਮਹੀਨਿਆਂ ਦਾ ਮਤਲਬ ਪੂਰੇ ਸਮੇਂ ਦੀ ਗਰਭ ਅਵਸਥਾ ਦੇ 7ਵੇਂ ਤੋਂ 9ਵੇਂ ਮਹੀਨੇ ਹਨ। ਜਿਹੜੀਆਂ ਔਰਤਾਂ ਦੀ ਮੌਤ ਗਰਭ ਅਵਸਥਾ ਦੌਰਾਨ ਹੋਈ (ਭਾਵ, Id10305=YES), ਉਹਨਾਂ ਲਈ Id10319 'ਤੇ ਜਾਓ। ਜਿਨ੍ਹਾਂ ਔਰਤਾਂ ਦਾ ਗਰਭਪਾਤ ਹੋਇਆ ਸੀ ਜਾਂ ਗਰਭ ਡਿੱਗ ਗਿਆ ਸੀ (ਭਾਵ, Id10334=YES; (Id10313=NO ਅਤੇ Id10308=YES)), Id10329_b 'ਤੇ ਜਾਓ। ਜਿਹੜੀਆਂ ਔਰਤਾਂ ਦੀ ਮੌਤ ਜਣੇਪੇ ਦੌਰਾਨ ਜਾਂ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਹੋਈ (ਭਾਵ, Id10312=YES; Id10313=YES; Id10313=YES ਅਤੇ Id10308=YES), ਉਹਨਾਂ ਲਈ Id10328 'ਤੇ ਜਾਰੀ ਰੱਖੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Blurred vision means weakness of eyesight or reduced visibility in normal light. Convulsions (fits) may or may not accompany it. Blurred vision is a subjective symptom, and the patient might not have told her relatives about it. Explain the meaning of blurred vision, and record the answer accordingly. The last 3 months of pregnancy refer to the 7th to 9th months of a full-term pregnancy. For women who died during pregnancy (i.e., Id10305=YES), go to Id10319. For women who had an abortion or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)), go to Id10329_b. For women who died during delivery or after delivery (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES), continue to Id10328.</span>`
- **Corrected Text:** `<span style="color:blue">ਧੁੰਦਲਾ ਦਿਖਾਈ ਦੇਣ ਦਾ ਮਤਲਬ ਹੈ ਆਮ ਰੌਸ਼ਨੀ ਵਿੱਚ ਨਜ਼ਰ ਦੀ ਕਮਜ਼ੋਰੀ ਜਾਂ ਘੱਟ ਦਿਖਣਾ। ਇਸ ਦੇ ਨਾਲ ਦੌਰੇ (ਫਿੱਟਸ) ਪੈ ਵੀ ਸਕਦੇ ਹਨ ਜਾਂ ਨਹੀਂ ਵੀ। ਧੁੰਦਲਾ ਦਿਖਾਈ ਦੇਣਾ ਇੱਕ ਨਿੱਜੀ ਲੱਛਣ ਹੈ, ਅਤੇ ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਮਰੀਜ਼ ਨੇ ਆਪਣੇ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਇਸ ਬਾਰੇ ਨਾ ਦੱਸਿਆ ਹੋਵੇ। ਧੁੰਦਲਾ ਦਿਖਾਈ ਦੇਣ ਦਾ ਮਤਲਬ ਸਮਝਾਓ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਗਰਭ ਅਵਸਥਾ ਦੇ ਆਖਰੀ 3 ਮਹੀਨਿਆਂ ਦਾ ਮਤਲਬ ਪੂਰੇ ਸਮੇਂ ਦੀ ਗਰਭ ਅਵਸਥਾ ਦੇ 7ਵੇਂ ਤੋਂ 9ਵੇਂ ਮਹੀਨੇ ਹਨ। ਜਿਹੜੀਆਂ ਔਰਤਾਂ ਦੀ ਮੌਤ ਗਰਭ ਅਵਸਥਾ ਦੌਰਾਨ ਹੋਈ (ਭਾਵ, Id10305=ਹਾਂ), ਉਹਨਾਂ ਲਈ Id10319 'ਤੇ ਜਾਓ। ਜਿਨ੍ਹਾਂ ਔਰਤਾਂ ਦਾ ਗਰਭਪਾਤ ਹੋਇਆ ਸੀ ਜਾਂ ਗਰਭ ਡਿੱਗ ਗਿਆ ਸੀ (ਭਾਵ, Id10334=ਹਾਂ; (Id10313=ਨਹੀਂ ਅਤੇ Id10308=ਹਾਂ)), Id10329_b 'ਤੇ ਜਾਓ। ਜਿਹੜੀਆਂ ਔਰਤਾਂ ਦੀ ਮੌਤ ਜਣੇਪੇ ਦੌਰਾਨ ਜਾਂ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਹੋਈ (ਭਾਵ, Id10312=ਹਾਂ; Id10313=ਹਾਂ; Id10313=ਹਾਂ ਅਤੇ Id10308=ਹਾਂ), ਉਹਨਾਂ ਲਈ Id10328 'ਤੇ ਜਾਰੀ ਰੱਖੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Blurred vision means weakness of eyesight or seeing dimly/less in normal light. This may or may not be accompanied by convulsions (fits). Blurred vision is a subjective/personal symptom, and the patient might not have told her relatives about it. Explain the meaning of blurred vision, and record the answer accordingly. The last 3 months of pregnancy mean the 7th to 9th months of a full-term pregnancy. For women who died during pregnancy (i.e., Id10305=Yes), go to Id10319. For women who had an abortion or miscarriage (i.e., Id10334=Yes; (Id10313=No and Id10308=Yes)), go to Id10329_b. For women who died during delivery or after delivery (i.e., Id10312=Yes; Id10313=Yes; Id10313=Yes and Id10308=Yes), continue to Id10328.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `YES, NO` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: English 'YES' and 'NO' retained in logic expressions.)

### M347. `question / Id10325 / guidance_hint`
- **Item:** `question / Id10325 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question enquires about bleeding from the birth canal during the duration of pregnancy BEFORE the onset of birth pains or delivery. During pregnancy, the presence and timing of the bleeding is indicative of specific conditions. Note that the bleeding occurs while the deceased was still carrying the pregnancy. If bleeding was present, there will be following questions attempting to clarify more specific details of the timing of the bleeding during pregnancy. If "NO/DK/Ref", then skip to Id10323. NOTE: Questions Id10327, Id10323 and Id10324 are only relevant in the third trimester of pregnancy (and/or after delivery for Id10323-10324). It is important to cross check responses to these questions against the length of the pregnancy (Id10309). In the electronic version of the instrument, the questions will be skipped if pregnancy duration is below 6 months. In case of a “DK/Ref” answer to Id10309, questions Id10327, Id10323 and Id10324 should be asked as lack of exact awareness of pregnancy duration occurs not infrequently and these questions may have useful pertinent positive responses.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਜਾਂ ਜਣੇਪੇ ਦੇ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਗਰਭ ਅਵਸਥਾ ਦੌਰਾਨ ਜਨਮ ਨਲੀ ਵਿੱਚੋਂ ਖ਼ੂਨ ਵਗਣ ਬਾਰੇ ਪੁੱਛਦਾ ਹੈ। ਗਰਭ ਅਵਸਥਾ ਦੌਰਾਨ, ਖ਼ੂਨ ਵਗਣਾ ਅਤੇ ਇਸਦਾ ਸਮਾਂ ਖ਼ਾਸ ਸਥਿਤੀਆਂ ਦਾ ਸੰਕੇਤ ਦਿੰਦਾ ਹੈ। ਧਿਆਨ ਦਿਓ ਕਿ ਖ਼ੂਨ ਵਗਣਾ ਉਦੋਂ ਹੁੰਦਾ ਹੈ ਜਦੋਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਅਜੇ ਗਰਭ ਅਵਸਥਾ ਵਿੱਚ ਸੀ। ਜੇਕਰ ਖ਼ੂਨ ਵਗ ਰਿਹਾ ਸੀ, ਤਾਂ ਗਰਭ ਅਵਸਥਾ ਦੌਰਾਨ ਖ਼ੂਨ ਵਗਣ ਦੇ ਸਮੇਂ ਬਾਰੇ ਹੋਰ ਵਿਸ਼ੇਸ਼ ਵੇਰਵਿਆਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰਨ ਲਈ ਅਗਲੇ ਸਵਾਲ ਹੋਣਗੇ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10323 'ਤੇ ਜਾਓ। ਨੋਟ: ਸਵਾਲ Id10327, Id10323 ਅਤੇ Id10324 ਸਿਰਫ਼ ਗਰਭ ਅਵਸਥਾ ਦੀ ਤੀਜੀ ਤਿਮਾਹੀ ਵਿੱਚ (ਅਤੇ/ਜਾਂ Id10323-10324 ਲਈ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ) ਸੰਬੰਧਿਤ ਹਨ। ਗਰਭ ਅਵਸਥਾ ਦੇ ਸਮੇਂ (Id10309) ਦੇ ਮੁਤਾਬਕ ਇਹਨਾਂ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬਾਂ ਦੀ ਦੁਬਾਰਾ ਜਾਂਚ ਕਰਨਾ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਟੂਲ ਦੇ ਇਲੈਕਟ੍ਰਾਨਿਕ ਸੰਸਕਰਣ ਵਿੱਚ, ਜੇਕਰ ਗਰਭ ਅਵਸਥਾ ਦਾ ਸਮਾਂ 6 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ ਤਾਂ ਇਹ ਸਵਾਲ ਛੱਡ ਦਿੱਤੇ ਜਾਣਗੇ। Id10309 ਦੇ "ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਜਵਾਬ ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਸਵਾਲ Id10327, Id10323 ਅਤੇ Id10324 ਪੁੱਛੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ ਕਿਉਂਕਿ ਗਰਭ ਅਵਸਥਾ ਦੀ ਸਹੀ ਮਿਆਦ ਬਾਰੇ ਜਾਣਕਾਰੀ ਦੀ ਘਾਟ ਅਕਸਰ ਹੁੰਦੀ ਹੈ ਅਤੇ ਇਹਨਾਂ ਸਵਾਲਾਂ ਦੇ ਲਾਭਦਾਇਕ ਸੰਬੰਧਿਤ ਹਾਂ-ਪੱਖੀ ਜਵਾਬ ਹੋ ਸਕਦੇ ਹਨ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question asks about bleeding from the birth canal during pregnancy prior to the onset of labour pains or delivery. During pregnancy, bleeding and its timing indicate specific conditions. Note that the bleeding occurs while the deceased person was still pregnant. If bleeding was occurring, there will be follow-up questions to clarify more specific details regarding the timing of bleeding during pregnancy. If "No/Don't know/Refused", go to Id10323. Note: Questions Id10327, Id10323, and Id10324 are relevant solely in the third trimester of pregnancy (and/or after delivery for Id10323-10324). It is important to cross-check answers to these questions against duration of pregnancy (Id10309). In the electronic version of the tool, if pregnancy duration is less than 6 months these questions will be skipped. In the case of a "Don't know/Refused" answer to Id10309, questions Id10327, Id10323, and Id10324 must be asked because lack of knowledge about exact pregnancy duration occurs frequently and these questions may yield useful relevant positive answers.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਜਾਂ ਜਣੇਪੇ ਦੇ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਗਰਭ ਅਵਸਥਾ ਦੌਰਾਨ ਜਨਮ ਨਲੀ ਵਿੱਚੋਂ ਖ਼ੂਨ ਵਗਣ ਬਾਰੇ ਪੁੱਛਦਾ ਹੈ। ਗਰਭ ਅਵਸਥਾ ਦੌਰਾਨ, ਖ਼ੂਨ ਵਗਣਾ ਅਤੇ ਇਸਦਾ ਸਮਾਂ ਖ਼ਾਸ ਸਥਿਤੀਆਂ ਦਾ ਸੰਕੇਤ ਦਿੰਦਾ ਹੈ। ਧਿਆਨ ਦਿਓ ਕਿ ਖ਼ੂਨ ਵਗਣਾ ਉਦੋਂ ਹੁੰਦਾ ਹੈ ਜਦੋਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਅਜੇ ਗਰਭ ਅਵਸਥਾ ਵਿੱਚ ਸੀ। ਜੇਕਰ ਖ਼ੂਨ ਵਗ ਰਿਹਾ ਸੀ, ਤਾਂ ਗਰਭ ਅਵਸਥਾ ਦੌਰਾਨ ਖ਼ੂਨ ਵਗਣ ਦੇ ਸਮੇਂ ਬਾਰੇ ਹੋਰ ਵਿਸ਼ੇਸ਼ ਵੇਰਵਿਆਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰਨ ਲਈ ਅਗਲੇ ਸਵਾਲ ਹੋਣਗੇ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10323 'ਤੇ ਜਾਓ। ਨੋਟ: ਸਵਾਲ Id10327, Id10323 ਅਤੇ Id10324 ਸਿਰਫ਼ ਗਰਭ ਅਵਸਥਾ ਦੀ ਤੀਜੀ ਤਿਮਾਹੀ ਵਿੱਚ (ਅਤੇ/ਜਾਂ Id10323-10324 ਲਈ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ) ਸੰਬੰਧਿਤ ਹਨ। ਗਰਭ ਅਵਸਥਾ ਦੇ ਸਮੇਂ (Id10309) ਦੇ ਮੁਤਾਬਕ ਇਹਨਾਂ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬਾਂ ਦੀ ਦੁਬਾਰਾ ਜਾਂਚ ਕਰਨਾ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਟੂਲ ਦੇ ਇਲੈਕਟ੍ਰਾਨਿਕ ਸੰਸਕਰਣ ਵਿੱਚ, ਜੇਕਰ ਗਰਭ ਅਵਸਥਾ ਦਾ ਸਮਾਂ 6 ਮਹੀਨਿਆਂ ਤੋਂ ਘੱਟ ਹੈ ਤਾਂ ਇਹ ਸਵਾਲ ਛੱਡ ਦਿੱਤੇ ਜਾਣਗੇ। Id10309 ਦੇ "ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਜਵਾਬ ਦੇ ਮਾਮਲੇ ਵਿੱਚ, ਸਵਾਲ Id10327, Id10323 ਅਤੇ Id10324 ਪੁੱਛੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ ਕਿਉਂਕਿ ਗਰਭ ਅਵਸਥਾ ਦੀ ਸਹੀ ਮਿਆਦ ਬਾਰੇ ਜਾਣਕਾਰੀ ਦੀ ਘਾਟ ਅਕਸਰ ਹੁੰਦੀ ਹੈ ਅਤੇ ਇਹਨਾਂ ਸਵਾਲਾਂ ਦੇ ਲਾਭਦਾਇਕ ਸੰਬੰਧਿਤ ਹਾਂ-ਪੱਖੀ ਜਵਾਬ ਹੋ ਸਕਦੇ ਹਨ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question asks about bleeding from the birth canal during pregnancy before the start of labor pains or delivery. During pregnancy, bleeding and its timing indicate specific conditions. Note that the bleeding occurs while the deceased person was still in pregnancy. If there was bleeding, there will be follow-up questions to clarify more specific details about the timing of bleeding during pregnancy. If "No/Don't know/Refused to answer", go to Id10323. Note: Questions Id10327, Id10323, and Id10324 are relevant only in the third trimester of pregnancy (and/or post-delivery for Id10323-10324). It is important to re-check the answers to these questions against the duration of pregnancy (Id10309). In the electronic version of the tool, these questions will be skipped if the duration of pregnancy is less than 6 months. In the case of a "Don't know/Refused to answer" response to Id10309, questions Id10327, Id10323, and Id10324 should be asked because lack of knowledge about the exact duration of pregnancy is frequent and these questions may yield useful relevant affirmative answers.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M348. `question / Id10328 / guidance_hint`
- **Item:** `question / Id10328 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This question refers to bleeding during the birth process AFTER the onset of labour pains but before the complete delivery of the birth. Excessive bleeding during labour and delivery could be due to injury to the uterus (use local term) or birth canal. Confirm the timing of the bleeding as having started AFTER the onset of birth pains, and during labour before delivering the baby, and record the response accordingly. For women that died during labour or delivery (i.e., Id10312=YES), skip to Id10331. For women that died post-delivery (i.e., Id10313=YES and Id10308=YES), continue to Id10329_a. </span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਬਾਅਦ ਪਰ ਬੱਚੇ ਦੇ ਪੂਰੇ ਜਣੇਪੇ ਤੋਂ ਪਹਿਲਾਂ ਜਨਮ ਪ੍ਰਕਿਰਿਆ ਦੌਰਾਨ ਖ਼ੂਨ ਵਗਣ ਦਾ ਹਵਾਲਾ ਦਿੰਦਾ ਹੈ। ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਅਤੇ ਜਣੇਪੇ ਦੌਰਾਨ ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣਾ ਬੱਚੇਦਾਨੀ ਜਾਂ ਜਨਮ ਨਲੀ ਦੀ ਸੱਟ ਕਾਰਨ ਹੋ ਸਕਦਾ ਹੈ। ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਖ਼ੂਨ ਵਗਣਾ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਬਾਅਦ ਅਤੇ ਬੱਚੇ ਨੂੰ ਜਨਮ ਦੇਣ ਤੋਂ ਪਹਿਲਾਂ ਸ਼ੁਰੂ ਹੋਇਆ ਸੀ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜਿਹੜੀਆਂ ਔਰਤਾਂ ਦੀ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਜਾਂ ਜਣੇਪੇ ਦੌਰਾਨ ਮੌਤ ਹੋਈ ਸੀ (ਭਾਵ, Id10312=ਹਾਂ), ਉਹ Id10331 'ਤੇ ਜਾਣ। ਜਿਹੜੀਆਂ ਔਰਤਾਂ ਦੀ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਮੌਤ ਹੋਈ ਸੀ (ਭਾਵ, Id10313=ਹਾਂ ਅਤੇ Id10308=ਹਾਂ), ਉਹ Id10329_a 'ਤੇ ਜਾਰੀ ਰੱਖਣ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question refers to bleeding during the birth process after labour pains started, but before complete delivery of the baby. Excessive bleeding during labour pains and delivery can occur due to injury to the uterus or birth canal. Confirm that bleeding started after labour pains began and before giving birth to the baby, and record the answer accordingly. Women who died during labour pains or delivery (i.e., Id10312=Yes) go to Id10331. Women who died after delivery (i.e., Id10313=Yes and Id10308=Yes) continue to Id10329_a.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਬਾਅਦ ਪਰ ਬੱਚੇ ਦੇ ਪੂਰੇ ਜਣੇਪੇ ਤੋਂ ਪਹਿਲਾਂ ਜਨਮ ਪ੍ਰਕਿਰਿਆ ਦੌਰਾਨ ਖ਼ੂਨ ਵਗਣ ਦਾ ਹਵਾਲਾ ਦਿੰਦਾ ਹੈ। ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਅਤੇ ਜਣੇਪੇ ਦੌਰਾਨ ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣਾ ਬੱਚੇਦਾਨੀ ਜਾਂ ਜਨਮ ਨਲੀ ਦੀ ਸੱਟ ਕਾਰਨ ਹੋ ਸਕਦਾ ਹੈ। ਪੁਸ਼ਟੀ ਕਰੋ ਕਿ ਖ਼ੂਨ ਵਗਣਾ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਬਾਅਦ ਅਤੇ ਬੱਚੇ ਨੂੰ ਜਨਮ ਦੇਣ ਤੋਂ ਪਹਿਲਾਂ ਸ਼ੁਰੂ ਹੋਇਆ ਸੀ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜਿਹੜੀਆਂ ਔਰਤਾਂ ਦੀ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਜਾਂ ਜਣੇਪੇ ਦੌਰਾਨ ਮੌਤ ਹੋਈ ਸੀ (ਭਾਵ, Id10312=ਹਾਂ), ਉਹਨਾਂ ਲਈ Id10331 'ਤੇ ਜਾਓ। ਜਿਹੜੀਆਂ ਔਰਤਾਂ ਦੀ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਮੌਤ ਹੋਈ ਸੀ (ਭਾਵ, Id10313=ਹਾਂ; Id10313=ਹਾਂ ਅਤੇ Id10308=ਹਾਂ), ਉਹਨਾਂ ਲਈ Id10329_a 'ਤੇ ਜਾਰੀ ਰੱਖੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question refers to bleeding during the birth process after labor pains have started but before complete delivery of the baby. Excessive bleeding during labor pains and delivery can occur due to injury to the uterus or birth canal. Confirm that the bleeding started after labor pains began and before giving birth to the baby, and record the answer accordingly. For women who died during labor pains or delivery (i.e., Id10312=Yes), go to Id10331. For women who died after delivery (i.e., Id10313=Yes; Id10313=Yes and Id10308=Yes), continue to Id10329_a.</span>`
- **Clinical / Verbal Autopsy Rationale:** Omitted standalone postpartum condition + addressee shift: `'ਜਿਹੜੀਆਂ ਔਰਤਾਂ ਦੀ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਮੌਤ ਹੋਈ ਸੀ (ਭਾਵ, Id10313=ਹਾਂ ਅਤੇ Id10308=ਹਾਂ), ਉਹ Id10329_a \'ਤੇ ਜਾਰੀ ਰੱਖਣ'` omits standalone `'Id10313=ਹਾਂ;'` (compare `Id10324`/`Id10329_a`) and grammatically instructs the deceased women (`'ਉਹ ... ਜਾਣ / ਜਾਰੀ ਰੱਖਣ'`) rather than the interviewer. (BT note: Check postpartum condition: 'Id10313=ਹਾਂ ਅਤੇ Id10308=ਹਾਂ' omits standalone 'Id10313=YES;' (also phrasing says 'Women who died... go to...' addressing the women in 3rd person plural instead of the interviewer).) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M349. `question / Id10329_a / guidance_hint`
- **Item:** `question / Id10329_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Some bleeding is normal immediately (up to 1–2 hours) after the delivery. However, excessive bleeding (more than the normal expectation of up to 500 ml in addition to the placenta (afterbirth) leading to death within 1–2 days of delivery is usually distinctly remembered and reported as such by family respondents. In such cases, even if the delivery were at home, the excessive bleeding would be reported by the attending midwife, and would have led to an attempt to seek health care, which would also be recalled. Use these probes to confirm excessive bleeding. For women that died post-delivery (i.e., Id10313=YES; Id10313=YES and Id10308=YES), skip to Id10322_b.</span>`
- **Previous Text:** `<span style="color:blue">ਜਣੇਪੇ ਤੋਂ ਤੁਰੰਤ ਬਾਅਦ (1–2 ਘੰਟੇ ਤੱਕ) ਥੋੜ੍ਹਾ ਖ਼ੂਨ ਵਗਣਾ ਆਮ ਹੈ। ਪਰ, ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣਾ (ਜੇਰ ਤੋਂ ਇਲਾਵਾ 500 ਮਿਲੀਲੀਟਰ ਦੀ ਆਮ ਉਮੀਦ ਤੋਂ ਵੱਧ) ਜਿਸ ਕਾਰਨ ਜਣੇਪੇ ਦੇ 1–2 ਦਿਨਾਂ ਦੇ ਅੰਦਰ ਮੌਤ ਹੋ ਜਾਂਦੀ ਹੈ, ਪਰਿਵਾਰਕ ਉੱਤਰਦਾਤਾਵਾਂ ਵੱਲੋਂ ਆਮ ਤੌਰ 'ਤੇ ਸਪੱਸ਼ਟ ਰੂਪ ਵਿੱਚ ਯਾਦ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਇਸੇ ਤਰ੍ਹਾਂ ਦੱਸਿਆ ਜਾਂਦਾ ਹੈ। ਅਜਿਹੇ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਭਾਵੇਂ ਜਣੇਪਾ ਘਰ ਵਿੱਚ ਹੋਇਆ ਹੋਵੇ, ਹਾਜ਼ਰ ਦਾਈ ਵੱਲੋਂ ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣ ਦੀ ਜਾਣਕਾਰੀ ਦਿੱਤੀ ਗਈ ਹੋਵੇਗੀ, ਅਤੇ ਸਿਹਤ ਸੰਭਾਲ ਲੈਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਗਈ ਹੋਵੇਗੀ, ਜੋ ਕਿ ਯਾਦ ਵੀ ਹੋਵੇਗੀ। ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਇਹਨਾਂ ਪੜਤਾਲੀਆ ਸਵਾਲਾਂ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜਿਹੜੀਆਂ ਔਰਤਾਂ ਦੀ ਮੌਤ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਹੋਈ (ਭਾਵ, Id10313=YES; Id10313=YES ਅਤੇ Id10308=YES), ਉਹਨਾਂ ਲਈ Id10322_b 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Slight bleeding immediately after delivery (up to 1–2 hours) is normal. However, excessive bleeding (more than the normally expected 500 ml apart from the placenta) causing death within 1–2 days of delivery is usually clearly remembered by family respondents and reported as such. In such cases, even if delivery occurred at home, excessive bleeding would have been reported by the attending midwife/dai, and health care would have been sought, which will also be remembered. Use these probing questions to confirm excessive bleeding. For women who died after delivery (i.e., Id10313=YES; Id10313=YES and Id10308=YES), go to Id10322_b.</span>`
- **Corrected Text:** `<span style="color:blue">ਜਣੇਪੇ ਤੋਂ ਤੁਰੰਤ ਬਾਅਦ (1–2 ਘੰਟੇ ਤੱਕ) ਥੋੜ੍ਹਾ ਖ਼ੂਨ ਵਗਣਾ ਆਮ ਹੈ। ਪਰ, ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣਾ (ਜੇਰ ਤੋਂ ਇਲਾਵਾ 500 ਮਿਲੀਲੀਟਰ ਦੀ ਆਮ ਉਮੀਦ ਤੋਂ ਵੱਧ) ਜਿਸ ਕਾਰਨ ਜਣੇਪੇ ਦੇ 1–2 ਦਿਨਾਂ ਦੇ ਅੰਦਰ ਮੌਤ ਹੋ ਜਾਂਦੀ ਹੈ, ਪਰਿਵਾਰਕ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਵੱਲੋਂ ਆਮ ਤੌਰ 'ਤੇ ਸਪੱਸ਼ਟ ਰੂਪ ਵਿੱਚ ਯਾਦ ਰੱਖਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਇਸੇ ਤਰ੍ਹਾਂ ਦੱਸਿਆ ਜਾਂਦਾ ਹੈ। ਅਜਿਹੇ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਭਾਵੇਂ ਜਣੇਪਾ ਘਰ ਵਿੱਚ ਹੋਇਆ ਹੋਵੇ, ਹਾਜ਼ਰ ਦਾਈ ਵੱਲੋਂ ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣ ਦੀ ਜਾਣਕਾਰੀ ਦਿੱਤੀ ਗਈ ਹੋਵੇਗੀ, ਅਤੇ ਸਿਹਤ ਸੰਭਾਲ ਲੈਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਗਈ ਹੋਵੇਗੀ, ਜੋ ਕਿ ਯਾਦ ਵੀ ਹੋਵੇਗੀ। ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣ ਦੀ ਪੁਸ਼ਟੀ ਕਰਨ ਲਈ ਇਹਨਾਂ ਪੜਤਾਲੀਆ ਸਵਾਲਾਂ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਜਿਹੜੀਆਂ ਔਰਤਾਂ ਦੀ ਮੌਤ ਜਣੇਪੇ ਤੋਂ ਬਾਅਦ ਹੋਈ (ਭਾਵ, Id10313=ਹਾਂ; Id10313=ਹਾਂ ਅਤੇ Id10308=ਹਾਂ), ਉਹਨਾਂ ਲਈ Id10322_b 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Slight bleeding immediately after delivery (up to 1–2 hours) is normal. However, excessive bleeding (more than the normally expected 500 milliliters apart from the placenta) leading to death within 1–2 days of delivery is usually clearly remembered by family respondents and reported as such. In such cases, even if the delivery took place at home, the attending birth attendant/midwife would have reported excessive bleeding, and an attempt to seek health care would have been made, which would also be remembered. Use these probing questions to confirm excessive bleeding. For women who died after delivery (i.e., Id10313=Yes; Id10313=Yes and Id10308=Yes), go to Id10322_b.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `YES` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. Register/glossary drift on `'respondent'`: uses formal Sanskritized `'ਉੱਤਰਦਾਤਾ'`/`'ਉੱਤਰਦਾਤਾਵਾਂ'` instead of form-wide plain Punjabi `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ'`/`'ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ'`. (BT note: English 'YES' retained in logic expressions; formal 'ਉੱਤਰਦਾਤਾਵਾਂ' used.)

### M350. `question / Id10332 / guidance_hint`
- **Item:** `question / Id10332 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The length of time from the start of birth pains till the delivery of the baby is an important indicator of the likely cause of death. In first pregnancies, this is likely to be within 6–12 hours (average 8 hours); and in subsequent pregnancies is shorter. A prolonged labour of more than 12 hours is likely to be remembered by relatives. The answer could be given in another unit, but for data entry use hours. Less than 60 minutes = 0 hours. 1 day = 24 hours. Enter "99" for don't know. Enter "88" for refused to answer. A valid response is between 0 and 99. If the response was more than 98 hours, confirm the response and enter “98”. If the answer to duration happens to be 88 hours, enter instead “87” so that the response is not automatically coded as refused to answer. If the respondent can’t recall exactly the duration, prompt and record according to what is medically relevant to capture. If the labour lasted:</span>
<span style="color:blue">● for less than 24 hours - interviewer to enter 23 hours; </span>
<span style="color:blue">● for more than 24 hours – interviewer to enter 25 hours.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਲੈ ਕੇ ਬੱਚੇ ਦੇ ਜਣੇਪੇ ਤੱਕ ਦਾ ਸਮਾਂ ਮੌਤ ਦਾ ਕਾਰਨ ਪਤਾ ਕਰਨ ਲਈ ਇੱਕ ਅਹਿਮ ਸੰਕੇਤ ਹੈ। ਪਹਿਲੀ ਗਰਭ ਅਵਸਥਾ ਵਿੱਚ, ਇਹ ਸਮਾਂ ਆਮ ਤੌਰ 'ਤੇ 6–12 ਘੰਟੇ (ਔਸਤਨ 8 ਘੰਟੇ) ਹੋਣ ਦੀ ਸੰਭਾਵਨਾ ਹੁੰਦੀ ਹੈ; ਅਤੇ ਬਾਅਦ ਦੀਆਂ ਗਰਭ ਅਵਸਥਾਵਾਂ ਵਿੱਚ ਇਹ ਘੱਟ ਹੁੰਦਾ ਹੈ। 12 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ ਲੰਬੀਆਂ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਅਕਸਰ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਯਾਦ ਰਹਿੰਦੀਆਂ ਹਨ। ਜਵਾਬ ਕਿਸੇ ਹੋਰ ਇਕਾਈ ਵਿੱਚ ਦਿੱਤਾ ਜਾ ਸਕਦਾ ਹੈ, ਪਰ ਡਾਟਾ ਦਰਜ ਕਰਨ ਲਈ ਘੰਟਿਆਂ ਦੀ ਵਰਤੋਂ ਕਰੋ। 60 ਮਿੰਟਾਂ ਤੋਂ ਘੱਟ = 0 ਘੰਟੇ। 1 ਦਿਨ = 24 ਘੰਟੇ। ਪਤਾ ਨਹੀਂ ਲਈ "99" ਦਰਜ ਕਰੋ। ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕਰਨ ਲਈ "88" ਦਰਜ ਕਰੋ। ਇੱਕ ਮਾਨਤਾ ਪ੍ਰਾਪਤ ਜਵਾਬ 0 ਤੋਂ 99 ਦੇ ਵਿਚਕਾਰ ਹੈ। ਜੇਕਰ ਜਵਾਬ 98 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ “98” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਸਮੇਂ ਦਾ ਜਵਾਬ 88 ਘੰਟੇ ਆਉਂਦਾ ਹੈ, ਤਾਂ ਇਸਦੀ ਥਾਂ “87” ਦਰਜ ਕਰੋ ਤਾਂ ਜੋ ਜਵਾਬ ਆਪਣੇ ਆਪ ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਵਜੋਂ ਕੋਡ ਨਾ ਹੋ ਜਾਵੇ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਸਹੀ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾ ਰਿਹਾ, ਤਾਂ ਪੁੱਛੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਜੋ ਦਰਜ ਕਰਨਾ ਢੁਕਵਾਂ ਹੈ ਉਸ ਅਨੁਸਾਰ ਰਿਕਾਰਡ ਕਰੋ। ਜੇਕਰ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਰਹੀਆਂ:</span>
<span style="color:blue">● 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 23 ਘੰਟੇ ਦਰਜ ਕਰੇ; </span>
<span style="color:blue">● 24 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 25 ਘੰਟੇ ਦਰਜ ਕਰੇ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The duration from onset of labour pains until delivery of the baby is an important indicator for ascertaining the cause of death. In a first pregnancy, this duration is usually likely to be 6–12 hours (average 8 hours); and in subsequent pregnancies it is shorter. Labour pains lasting longer than 12 hours are often remembered by relatives. The answer may be stated in another unit, however use hours for data entry. Less than 60 minutes = 0 hours. 1 day = 24 hours. For don't know enter "99". For refusing to answer enter "88". A valid answer is between 0 to 99. If the answer was more than 98 hours, confirm the answer and enter “98”. If the answer for duration comes to 88 hours, enter “87” instead so that the answer is not automatically coded as refused to answer. If the respondent cannot recall the exact duration, probe and record according to what is medically appropriate to record. If labour pains lasted:</span>
<span style="color:blue">● Less than 24 hours - interviewer should enter 23 hours; </span>
<span style="color:blue">● More than 24 hours – interviewer should enter 25 hours.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਲੈ ਕੇ ਬੱਚੇ ਦੇ ਜਣੇਪੇ ਤੱਕ ਦਾ ਸਮਾਂ ਮੌਤ ਦਾ ਕਾਰਨ ਪਤਾ ਕਰਨ ਲਈ ਇੱਕ ਅਹਿਮ ਸੰਕੇਤ ਹੈ। ਪਹਿਲੀ ਗਰਭ ਅਵਸਥਾ ਵਿੱਚ, ਇਹ ਸਮਾਂ ਆਮ ਤੌਰ 'ਤੇ 6–12 ਘੰਟੇ (ਔਸਤਨ 8 ਘੰਟੇ) ਹੋਣ ਦੀ ਸੰਭਾਵਨਾ ਹੁੰਦੀ ਹੈ; ਅਤੇ ਬਾਅਦ ਦੀਆਂ ਗਰਭ ਅਵਸਥਾਵਾਂ ਵਿੱਚ ਇਹ ਘੱਟ ਹੁੰਦਾ ਹੈ। 12 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ ਲੰਬੀਆਂ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਅਕਸਰ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਯਾਦ ਰਹਿੰਦੀਆਂ ਹਨ। ਜਵਾਬ ਕਿਸੇ ਹੋਰ ਇਕਾਈ ਵਿੱਚ ਦਿੱਤਾ ਜਾ ਸਕਦਾ ਹੈ, ਪਰ ਡਾਟਾ ਦਰਜ ਕਰਨ ਲਈ ਘੰਟਿਆਂ ਦੀ ਵਰਤੋਂ ਕਰੋ। 60 ਮਿੰਟਾਂ ਤੋਂ ਘੱਟ = 0 ਘੰਟੇ। 1 ਦਿਨ = 24 ਘੰਟੇ। ਪਤਾ ਨਹੀਂ ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ। ਇੱਕ ਮਾਨਤਾ ਪ੍ਰਾਪਤ ਜਵਾਬ 0 ਤੋਂ 99 ਦੇ ਵਿਚਕਾਰ ਹੈ। ਜੇਕਰ ਜਵਾਬ 98 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ “98” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਸਮੇਂ ਦਾ ਜਵਾਬ 88 ਘੰਟੇ ਆਉਂਦਾ ਹੈ, ਤਾਂ ਇਸਦੀ ਥਾਂ “87” ਦਰਜ ਕਰੋ ਤਾਂ ਜੋ ਜਵਾਬ ਆਪਣੇ ਆਪ "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਵਜੋਂ ਕੋਡ ਨਾ ਹੋ ਜਾਵੇ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਸਹੀ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾ ਰਿਹਾ, ਤਾਂ ਪੁੱਛੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਜੋ ਦਰਜ ਕਰਨਾ ਢੁਕਵਾਂ ਹੈ ਉਸ ਅਨੁਸਾਰ ਰਿਕਾਰਡ ਕਰੋ। ਜੇਕਰ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਰਹੀਆਂ:</span>
<span style="color:blue">● 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 23 ਘੰਟੇ ਦਰਜ ਕਰੇ; </span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ 24 ਘੰਟੇ ਦੇ ਸਮੇਂ ਲਈ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 25 ਘੰਟੇ ਦਰਜ ਕਰੇ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The time from the start of labor pains until the delivery of the baby is a crucial indicator for determining the cause of death. In a first pregnancy, this duration is usually likely to be 6–12 hours (8 hours on average); and in subsequent pregnancies it is shorter. Labor pains lasting longer than 12 hours are often remembered by relatives. The answer may be given in another unit, but use hours for entering data. Less than 60 minutes = 0 hours. 1 day = 24 hours. For don't know record "99". For "Refused to answer" record "88". A recognized/valid answer is between 0 and 99. If the answer was more than 98 hours, confirm the answer and record “98”. If the duration answer comes to 88 hours, record “87” instead so that the answer does not automatically get coded as "Refused to answer". If the respondent is unable to recall the exact duration, ask and record according to what is medically appropriate to record. If labor pains lasted:</span>
<span style="color:blue">● For less than 24 hours - the interviewer should record 23 hours; </span>
<span style="color:blue">● For a duration of at least 24 hours – the interviewer should record 25 hours.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Labour duration boundary gap: contrasts `'24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ'` (<24h) vs `'24 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ'` (>24h), leaving exact 24 hours orphaned; align upper branch to `'ਘੱਟੋ-ਘੱਟ 24 ਘੰਟੇ'` (>=24h).

### M351. `question / Id10333 / guidance_hint`
- **Item:** `question / Id10333 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is to identify if the deceased had attempted to end the pregnancy due to any reason, and whether through medical attention or using other means. In some instances, such non-professional attempts can have adverse consequences including excessive bleeding or infection. Close family relatives may be aware of such intentions or attempts, but may not be forthcoming in the response, owing to social circumstances and stigma. Hence, ask the question carefully, and explain the meaning of “attempt to terminate”; as required. If there are culturally acceptable terms that could be used to probe for this answer, they should be used. NOTE: Id10334 and Id10336 should NOT be asked if there was a live birth (i.e. Id10316 =” YES”).</span>`
- **Previous Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਇਹ ਪਤਾ ਲਗਾਉਣਾ ਹੈ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੇ ਕਿਸੇ ਵੀ ਕਾਰਨ ਕਰਕੇ ਗਰਭ ਅਵਸਥਾ ਨੂੰ ਖ਼ਤਮ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਸੀ, ਚਾਹੇ ਡਾਕਟਰੀ ਦੇਖਭਾਲ ਰਾਹੀਂ ਜਾਂ ਕਿਸੇ ਹੋਰ ਤਰੀਕੇ ਨਾਲ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਗੈਰ-ਪੇਸ਼ੇਵਰ ਤਰੀਕਿਆਂ ਨਾਲ ਕੀਤੀਆਂ ਅਜਿਹੀਆਂ ਕੋਸ਼ਿਸ਼ਾਂ ਦੇ ਮਾੜੇ ਨਤੀਜੇ ਨਿਕਲ ਸਕਦੇ ਹਨ, ਜਿਵੇਂ ਕਿ ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣਾ ਜਾਂ ਇਨਫੈਕਸ਼ਨ। ਪਰਿਵਾਰ ਦੇ ਨਜ਼ਦੀਕੀ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਅਜਿਹੇ ਇਰਾਦਿਆਂ ਜਾਂ ਕੋਸ਼ਿਸ਼ਾਂ ਬਾਰੇ ਪਤਾ ਹੋ ਸਕਦਾ ਹੈ, ਪਰ ਸਮਾਜਿਕ ਹਾਲਾਤਾਂ ਅਤੇ ਲੋਕ-ਲਾਜ ਕਾਰਨ ਸ਼ਾਇਦ ਉਹ ਖੁੱਲ੍ਹ ਕੇ ਜਵਾਬ ਨਾ ਦੇਣ। ਇਸ ਲਈ, ਇਹ ਸਵਾਲ ਧਿਆਨ ਨਾਲ ਪੁੱਛੋ, ਅਤੇ ਲੋੜ ਅਨੁਸਾਰ "ਗਰਭ ਖ਼ਤਮ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼" ਦਾ ਮਤਲਬ ਸਮਝਾਓ। ਜੇਕਰ ਸੱਭਿਆਚਾਰਕ ਤੌਰ 'ਤੇ ਸਵੀਕਾਰਯੋਗ ਸ਼ਬਦ ਮੌਜੂਦ ਹਨ ਜਿਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਇਸ ਜਵਾਬ ਨੂੰ ਪੁੱਛਣ ਲਈ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ, ਤਾਂ ਉਹ ਵਰਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਨੋਟ: ਜੇਕਰ ਬੱਚੇ ਦਾ ਜਨਮ ਜਿਊਂਦਾ ਹੋਇਆ ਸੀ (ਭਾਵ Id10316 =” YES”), ਤਾਂ Id10334 ਅਤੇ Id10336 ਨਹੀਂ ਪੁੱਛੇ ਜਾਣੇ ਚਾਹੀਦੇ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The purpose of this question is to find out whether the deceased person attempted to terminate the pregnancy for any reason, whether through medical care or by some other means. In some cases, such attempts made by non-professional methods can lead to adverse outcomes, such as heavy bleeding or infection. Close relatives in the family may know about such intentions or attempts, however due to social circumstances and social stigma/shame they might not answer openly. Therefore, ask this question carefully, and explain the meaning of "attempt to terminate pregnancy" as needed. If culturally acceptable terms exist that can be used to ask for this answer, they should be used. Note: If the baby was born alive (i.e. Id10316 =” YES”), Id10334 and Id10336 must not be asked.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਇਹ ਪਤਾ ਲਗਾਉਣਾ ਹੈ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੇ ਕਿਸੇ ਵੀ ਕਾਰਨ ਕਰਕੇ ਗਰਭ ਅਵਸਥਾ ਨੂੰ ਖ਼ਤਮ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਸੀ, ਚਾਹੇ ਡਾਕਟਰੀ ਦੇਖਭਾਲ ਰਾਹੀਂ ਜਾਂ ਕਿਸੇ ਹੋਰ ਤਰੀਕੇ ਨਾਲ। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਗੈਰ-ਪੇਸ਼ੇਵਰ ਤਰੀਕਿਆਂ ਨਾਲ ਕੀਤੀਆਂ ਅਜਿਹੀਆਂ ਕੋਸ਼ਿਸ਼ਾਂ ਦੇ ਮਾੜੇ ਨਤੀਜੇ ਨਿਕਲ ਸਕਦੇ ਹਨ, ਜਿਵੇਂ ਕਿ ਬਹੁਤ ਜ਼ਿਆਦਾ ਖ਼ੂਨ ਵਗਣਾ ਜਾਂ ਇਨਫੈਕਸ਼ਨ। ਪਰਿਵਾਰ ਦੇ ਨਜ਼ਦੀਕੀ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਅਜਿਹੇ ਇਰਾਦਿਆਂ ਜਾਂ ਕੋਸ਼ਿਸ਼ਾਂ ਬਾਰੇ ਪਤਾ ਹੋ ਸਕਦਾ ਹੈ, ਪਰ ਸਮਾਜਿਕ ਹਾਲਾਤਾਂ ਅਤੇ ਲੋਕ-ਲਾਜ ਕਾਰਨ ਸ਼ਾਇਦ ਉਹ ਖੁੱਲ੍ਹ ਕੇ ਜਵਾਬ ਨਾ ਦੇਣ। ਇਸ ਲਈ, ਇਹ ਸਵਾਲ ਧਿਆਨ ਨਾਲ ਪੁੱਛੋ, ਅਤੇ ਲੋੜ ਅਨੁਸਾਰ "ਗਰਭ ਖ਼ਤਮ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼" ਦਾ ਮਤਲਬ ਸਮਝਾਓ। ਜੇਕਰ ਸੱਭਿਆਚਾਰਕ ਤੌਰ 'ਤੇ ਸਵੀਕਾਰਯੋਗ ਸ਼ਬਦ ਮੌਜੂਦ ਹਨ ਜਿਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਇਸ ਜਵਾਬ ਨੂੰ ਪੁੱਛਣ ਲਈ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ, ਤਾਂ ਉਹ ਵਰਤੇ ਜਾਣੇ ਚਾਹੀਦੇ ਹਨ। ਨੋਟ: Id10334 ਅਤੇ Id10336 ਸਵਾਲ ਨਹੀਂ ਪੁੱਛੇ ਜਾਣੇ ਚਾਹੀਦੇ ਜੇਕਰ ਬੱਚੇ ਦਾ ਜਨਮ ਜਿਊਂਦਾ ਹੋਇਆ ਸੀ (ਭਾਵ Id10316="ਹਾਂ")।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The purpose of this question is to find out whether the deceased person attempted to terminate the pregnancy for any reason, whether through medical care or by any other means. In some cases, such attempts made by non-professional methods can lead to adverse consequences, such as excessive bleeding or infection. Close family relatives may know about such intentions or attempts, but due to social circumstances and social stigma/shame they may not answer openly. Therefore, ask this question carefully, and explain the meaning of "attempt to terminate pregnancy" as needed. If culturally acceptable terms exist that can be used to ask for this response, they should be used. Note: Questions Id10334 and Id10336 should not be asked if the baby was born alive (i.e., Id10316="Yes").</span>`
- **Clinical / Verbal Autopsy Rationale:** Reordered question ID references (`Id10316, Id10334, Id10336` vs EN `Id10334, Id10336, Id10316`) + retains raw `'=” YES”'`. Retains raw English/Latin token(s) `YES` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: English '=” YES”' retained.)

### M352. `question / Id10334 / guidance_hint`
- **Item:** `question / Id10334 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This question is specifically targeted to identify if the death was associated with an abortion. The word “spontaneous” implies that the abortion occurred naturally (by itself); and the word “induced” means that the abortion was specifically caused by some external action. Miscarriage is broadly defined for the purpose of this interview as a natural, spontaneous failure of pregnancy, usually in the first or second trimester. Spontaneous abortion may overlap somewhat with miscarriage but usually captures later second trimester abortions. Most resource-limited countries use a 28 week cut-off for determination of stillbirth. This means that those that died before 28 weeks in utero are intrauterine fetal deaths, and when expelled are abortions. An induced abortion refers to an intervention used to terminate the pregnancy. Where necessary, clarify the terms miscarriage and abortion. A “YES” response to this question means that a foetus or baby was lost or removed or delivered (vaginally or by C-section) within 6 weeks before she died. If "NO/DK/Ref", then skip to question Id10337. </span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਖਾਸ ਤੌਰ 'ਤੇ ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਹੈ ਕਿ ਕੀ ਮੌਤ ਗਰਭਪਾਤ ਨਾਲ ਜੁੜੀ ਹੋਈ ਸੀ। "ਕੁਦਰਤੀ" ਸ਼ਬਦ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਗਰਭਪਾਤ ਆਪਣੇ ਆਪ (ਕੁਦਰਤੀ ਤੌਰ 'ਤੇ) ਹੋਇਆ ਸੀ; ਅਤੇ "ਕਰਵਾਇਆ ਗਿਆ" ਸ਼ਬਦ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਗਰਭਪਾਤ ਖਾਸ ਤੌਰ 'ਤੇ ਕਿਸੇ ਬਾਹਰੀ ਕਾਰਵਾਈ ਨਾਲ ਕਰਵਾਇਆ ਗਿਆ ਸੀ। ਇਸ ਇੰਟਰਵਿਊ ਦੇ ਮਕਸਦ ਲਈ ਗਰਭ ਡਿੱਗਣਾ ਮੋਟੇ ਤੌਰ 'ਤੇ ਗਰਭ ਅਵਸਥਾ ਦੇ ਕੁਦਰਤੀ ਤੌਰ 'ਤੇ ਅਸਫ਼ਲ ਹੋਣ ਵਜੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤਾ ਗਿਆ ਹੈ, ਜੋ ਆਮ ਤੌਰ 'ਤੇ ਪਹਿਲੀ ਜਾਂ ਦੂਜੀ ਤਿਮਾਹੀ ਵਿੱਚ ਹੁੰਦਾ ਹੈ। ਕੁਦਰਤੀ ਗਰਭਪਾਤ ਕੁਝ ਹੱਦ ਤੱਕ ਗਰਭ ਡਿੱਗਣ ਨਾਲ ਮਿਲਦਾ-ਜੁਲਦਾ ਹੋ ਸਕਦਾ ਹੈ ਪਰ ਆਮ ਤੌਰ 'ਤੇ ਇਹ ਦੂਜੀ ਤਿਮਾਹੀ ਦੇ ਬਾਅਦ ਵਾਲੇ ਗਰਭਪਾਤ ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ। ਬਹੁਤੇ ਸੀਮਤ ਵਸੀਲਿਆਂ ਵਾਲੇ ਦੇਸ਼ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ ਨਿਰਧਾਰਤ ਕਰਨ ਲਈ 28 ਹਫ਼ਤਿਆਂ ਦੀ ਹੱਦ ਵਰਤਦੇ ਹਨ। ਇਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਜਿਹੜੇ ਬੱਚੇ ਗਰਭ ਵਿੱਚ 28 ਹਫ਼ਤਿਆਂ ਤੋਂ ਪਹਿਲਾਂ ਮਰ ਜਾਂਦੇ ਹਨ, ਉਹ ਅੰਦਰੂਨੀ ਭਰੂਣ ਮੌਤਾਂ ਹਨ, ਅਤੇ ਬਾਹਰ ਨਿਕਲਣ 'ਤੇ ਗਰਭਪਾਤ ਅਖਵਾਉਂਦੇ ਹਨ। ਕਰਵਾਏ ਗਏ ਗਰਭਪਾਤ ਤੋਂ ਭਾਵ ਗਰਭ ਅਵਸਥਾ ਨੂੰ ਖ਼ਤਮ ਕਰਨ ਲਈ ਵਰਤਿਆ ਗਿਆ ਕੋਈ ਤਰੀਕਾ ਹੈ। ਜਿੱਥੇ ਜ਼ਰੂਰੀ ਹੋਵੇ, ਗਰਭ ਡਿੱਗਣਾ ਅਤੇ ਗਰਭਪਾਤ ਦੇ ਸ਼ਬਦਾਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ। ਇਸ ਸਵਾਲ ਦਾ "ਹਾਂ" ਵਿੱਚ ਜਵਾਬ ਹੋਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਉਸਦੀ ਮੌਤ ਤੋਂ 6 ਹਫ਼ਤੇ ਪਹਿਲਾਂ ਕੋਈ ਭਰੂਣ ਜਾਂ ਬੱਚਾ ਨਸ਼ਟ ਹੋਇਆ ਸੀ, ਕੱਢਿਆ ਗਿਆ ਸੀ ਜਾਂ ਜਣੇਪਾ ਹੋਇਆ ਸੀ (ਨਾਰਮਲ ਜਾਂ ਸੀ-ਸੈਕਸ਼ਨ ਰਾਹੀਂ)। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10337 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is specifically to find out whether the death was associated with abortion. The word "spontaneous/natural" means the abortion happened on its own (naturally); and the word "induced" means the abortion was specifically brought about by some external action. For the purpose of this interview, miscarriage is broadly defined as natural failure of pregnancy, usually occurring in the first or second trimester. Spontaneous abortion may be somewhat similar to miscarriage, however usually it denotes later abortion in the second trimester. Most resource-limited countries use a 28-week threshold to define stillbirth. This means babies that die in the womb before 28 weeks are intrauterine fetal deaths, and upon expulsion are called abortions. Induced abortion means any method used to terminate pregnancy. Where necessary, clarify the terms miscarriage and abortion. A "Yes" answer to this question means that a fetus or baby was lost, removed, or delivered (normal or via C-section) 6 weeks prior to her death. If the answer is "No/Don't know/Refused", go to question Id10337.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਖਾਸ ਤੌਰ 'ਤੇ ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਹੈ ਕਿ ਕੀ ਮੌਤ ਗਰਭਪਾਤ ਨਾਲ ਜੁੜੀ ਹੋਈ ਸੀ। "ਕੁਦਰਤੀ" ਸ਼ਬਦ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਗਰਭਪਾਤ ਆਪਣੇ ਆਪ (ਕੁਦਰਤੀ ਤੌਰ 'ਤੇ) ਹੋਇਆ ਸੀ; ਅਤੇ "ਕਰਵਾਇਆ ਗਿਆ" ਸ਼ਬਦ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਗਰਭਪਾਤ ਖਾਸ ਤੌਰ 'ਤੇ ਕਿਸੇ ਬਾਹਰੀ ਕਾਰਵਾਈ ਨਾਲ ਕਰਵਾਇਆ ਗਿਆ ਸੀ। ਇਸ ਇੰਟਰਵਿਊ ਦੇ ਮਕਸਦ ਲਈ ਗਰਭ ਡਿੱਗਣਾ ਮੋਟੇ ਤੌਰ 'ਤੇ ਗਰਭ ਅਵਸਥਾ ਦੇ ਕੁਦਰਤੀ ਤੌਰ 'ਤੇ ਅਸਫ਼ਲ ਹੋਣ ਵਜੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤਾ ਗਿਆ ਹੈ, ਜੋ ਆਮ ਤੌਰ 'ਤੇ ਪਹਿਲੀ ਜਾਂ ਦੂਜੀ ਤਿਮਾਹੀ ਵਿੱਚ ਹੁੰਦਾ ਹੈ। ਕੁਦਰਤੀ ਗਰਭਪਾਤ ਕੁਝ ਹੱਦ ਤੱਕ ਗਰਭ ਡਿੱਗਣ ਨਾਲ ਮਿਲਦਾ-ਜੁਲਦਾ ਹੋ ਸਕਦਾ ਹੈ ਪਰ ਆਮ ਤੌਰ 'ਤੇ ਇਹ ਦੂਜੀ ਤਿਮਾਹੀ ਦੇ ਬਾਅਦ ਵਾਲੇ ਗਰਭਪਾਤ ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ। ਬਹੁਤੇ ਸੀਮਤ ਵਸੀਲਿਆਂ ਵਾਲੇ ਦੇਸ਼ ਮਰਿਆ ਹੋਇਆ ਬੱਚਾ ਜੰਮਣਾ ਨਿਰਧਾਰਤ ਕਰਨ ਲਈ 28 ਹਫ਼ਤਿਆਂ ਦੀ ਹੱਦ ਵਰਤਦੇ ਹਨ। ਇਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਜਿਹੜੇ ਬੱਚੇ ਗਰਭ ਵਿੱਚ 28 ਹਫ਼ਤਿਆਂ ਤੋਂ ਪਹਿਲਾਂ ਮਰ ਜਾਂਦੇ ਹਨ, ਉਹ ਅੰਦਰੂਨੀ ਭਰੂਣ ਮੌਤਾਂ ਹਨ, ਅਤੇ ਬਾਹਰ ਨਿਕਲਣ 'ਤੇ ਗਰਭਪਾਤ ਅਖਵਾਉਂਦੇ ਹਨ। ਕਰਵਾਏ ਗਏ ਗਰਭਪਾਤ ਤੋਂ ਭਾਵ ਗਰਭ ਅਵਸਥਾ ਨੂੰ ਖ਼ਤਮ ਕਰਨ ਲਈ ਵਰਤਿਆ ਗਿਆ ਕੋਈ ਤਰੀਕਾ ਹੈ। ਜਿੱਥੇ ਜ਼ਰੂਰੀ ਹੋਵੇ, ਗਰਭ ਡਿੱਗਣਾ ਅਤੇ ਗਰਭਪਾਤ ਦੇ ਸ਼ਬਦਾਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ। ਇਸ ਸਵਾਲ ਦਾ "ਹਾਂ" ਵਿੱਚ ਜਵਾਬ ਹੋਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਉਸਦੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ 6 ਹਫ਼ਤਿਆਂ ਦੇ ਅੰਦਰ ਕੋਈ ਭਰੂਣ ਜਾਂ ਬੱਚਾ ਨਸ਼ਟ ਹੋਇਆ ਸੀ, ਕੱਢਿਆ ਗਿਆ ਸੀ ਜਾਂ ਜਣੇਪਾ ਹੋਇਆ ਸੀ (ਨਾਰਮਲ ਜਾਂ ਸੀ-ਸੈਕਸ਼ਨ ਰਾਹੀਂ)। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ ਸਵਾਲ Id10337 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is specifically to find out whether the death was associated with abortion. The word "natural" [spontaneous] means that the abortion occurred on its own (naturally); and the word "induced" [had done] means that the abortion was specifically brought about by some external action. For the purpose of this interview, miscarriage ('pregnancy falling') is broadly defined as the natural failure of pregnancy, which usually occurs in the first or second trimester. Natural [spontaneous] abortion may somewhat resemble miscarriage, but usually it refers to a later second-trimester abortion. Most resource-limited countries use a threshold of 28 weeks to determine stillbirth. This means that babies who die in the womb before 28 weeks are intrauterine/internal fetal deaths, and upon expulsion are called abortions. Induced abortion means any method used to terminate a pregnancy. Where necessary, clarify the terms miscarriage and abortion. A "Yes" answer to this question means that within 6 weeks before her death, a fetus or baby was destroyed/lost, extracted/expelled, or delivered (normal or via C-section). If the answer is "No/Don't know/Refused to answer", go to question Id10337.</span>`
- **Clinical / Verbal Autopsy Rationale:** Omitted `'within'` time-window bound + truncated `'Refused'` quote: `'ਉਸਦੀ ਮੌਤ ਤੋਂ 6 ਹਫ਼ਤੇ ਪਹਿਲਾਂ'` says '6 weeks prior to her death' instead of `'ਉਸਦੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ 6 ਹਫ਼ਤਿਆਂ ਦੇ ਅੰਦਰ'` ('within 6 weeks before she died'), and quotes `'ਇਨਕਾਰ'` instead of `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`. (BT note: WARNING: Boundary precision in Id10334 (both context label and guidance hint): 'ਉਸਦੀ ਮੌਤ ਤੋਂ 6 ਹਫ਼ਤੇ ਪਹਿਲਾਂ' reads '6 weeks before her death' rather than 'within 6 weeks before her death' ('6 ਹਫ਼ਤਿਆਂ ਦੇ ਅੰਦਰ').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M353. `question / Id10342 / guidance_hint`
- **Item:** `question / Id10342 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">A normal vaginal delivery is one in which the head of the baby is delivered first; and there is no support or assistance to the process through use of instruments. Instrumental deliveries, using forceps or a vacuum, are only conducted in health facilities, and the family members are usually informed if this was conducted. Confirm the mode of delivery, and record the response accordingly. If the response is "YES", skip to Id10330. If the response is "NO/DK/Ref", proceed to the next question.</span>`
- **Previous Text:** `<span style="color:blue">ਸਧਾਰਨ ਕੁਦਰਤੀ (ਯੋਨੀ ਰਾਹੀਂ) ਜਣੇਪਾ ਉਹ ਹੁੰਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਬੱਚੇ ਦਾ ਸਿਰ ਪਹਿਲਾਂ ਬਾਹਰ ਆਉਂਦਾ ਹੈ; ਅਤੇ ਇਸ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਔਜ਼ਾਰਾਂ ਦੀ ਵਰਤੋਂ ਰਾਹੀਂ ਕੋਈ ਸਹਾਇਤਾ ਨਹੀਂ ਲਈ ਜਾਂਦੀ। ਫੋਰਸੈਪਸ (ਚਿਮਟੇ) ਜਾਂ ਵੈਕਿਊਮ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਔਜ਼ਾਰਾਂ ਵਾਲੇ ਜਣੇਪੇ ਸਿਰਫ਼ ਸਿਹਤ ਕੇਂਦਰਾਂ ਵਿੱਚ ਹੀ ਕਰਵਾਏ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਜੇਕਰ ਅਜਿਹਾ ਕੀਤਾ ਗਿਆ ਹੋਵੇ ਤਾਂ ਪਰਿਵਾਰ ਦੇ ਮੈਂਬਰਾਂ ਨੂੰ ਆਮ ਤੌਰ 'ਤੇ ਇਸ ਬਾਰੇ ਦੱਸਿਆ ਜਾਂਦਾ ਹੈ। ਜਣੇਪੇ ਦੇ ਤਰੀਕੇ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10330 'ਤੇ ਜਾਓ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Normal natural (vaginal) delivery is one in which the baby's head comes out first; and no assistance through the use of instruments is taken in this process. Instrumental deliveries using forceps (tongs/forceps) or vacuum are performed solely in health facilities, and if done family members are usually informed about it. Confirm the mode of delivery, and record the answer accordingly. If the answer is "Yes", go to Id10330. If the answer is "No/Don't know/Refused", proceed to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">ਸਧਾਰਨ ਕੁਦਰਤੀ (ਯੋਨੀ ਰਾਹੀਂ) ਜਣੇਪਾ ਉਹ ਹੁੰਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਬੱਚੇ ਦਾ ਸਿਰ ਪਹਿਲਾਂ ਬਾਹਰ ਆਉਂਦਾ ਹੈ; ਅਤੇ ਇਸ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਔਜ਼ਾਰਾਂ ਦੀ ਵਰਤੋਂ ਰਾਹੀਂ ਕੋਈ ਸਹਾਇਤਾ ਨਹੀਂ ਲਈ ਜਾਂਦੀ। ਫੋਰਸੈਪਸ (ਚਿਮਟੇ) ਜਾਂ ਵੈਕਿਊਮ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਔਜ਼ਾਰਾਂ ਵਾਲੇ ਜਣੇਪੇ ਸਿਰਫ਼ ਸਿਹਤ ਕੇਂਦਰਾਂ ਵਿੱਚ ਹੀ ਕਰਵਾਏ ਜਾਂਦੇ ਹਨ, ਅਤੇ ਜੇਕਰ ਅਜਿਹਾ ਕੀਤਾ ਗਿਆ ਹੋਵੇ ਤਾਂ ਪਰਿਵਾਰ ਦੇ ਮੈਂਬਰਾਂ ਨੂੰ ਆਮ ਤੌਰ 'ਤੇ ਇਸ ਬਾਰੇ ਦੱਸਿਆ ਜਾਂਦਾ ਹੈ। ਜਣੇਪੇ ਦੇ ਤਰੀਕੇ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10330 'ਤੇ ਜਾਓ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A normal natural (vaginal) delivery is one in which the baby's head comes out first; and no assistance is taken through the use of instruments in this process. Assisted/instrumental deliveries using forceps (tongs) or vacuum are performed only in health centers/facilities, and if this was done, family members are usually told about it. Confirm the mode of delivery, and record the answer accordingly. If the answer is "Yes", go to Id10330. If the answer is "No/Don't know/Refused to answer", go to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M354. `question / Id10343 / guidance_hint`
- **Item:** `question / Id10343 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If instrumentation was used to assist the delivery, record “YES” here, and skip to Id10330. These instruments (forceps or vacuum) may be placed on the baby’s head or in some cases used to assist with a breech delivery (forceps). If the response is "NO/DK/Ref", proceed with the next question.</span>`
- **Previous Text:** `<span style="color:blue">ਜੇਕਰ ਜਣੇਪੇ ਵਿੱਚ ਮਦਦ ਲਈ ਔਜ਼ਾਰਾਂ ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਗਈ ਸੀ, ਤਾਂ ਇੱਥੇ “ਹਾਂ” ਦਰਜ ਕਰੋ, ਅਤੇ Id10330 'ਤੇ ਜਾਓ। ਇਹ ਔਜ਼ਾਰ (ਫੋਰਸੈਪਸ ਜਾਂ ਵੈਕਿਊਮ) ਬੱਚੇ ਦੇ ਸਿਰ 'ਤੇ ਲਗਾਏ ਜਾ ਸਕਦੇ ਹਨ ਜਾਂ ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ ਉਲਟੇ ਬੱਚੇ ਦੇ ਜਣੇਪੇ ਵਿੱਚ ਮਦਦ ਲਈ (ਫੋਰਸੈਪਸ) ਵਰਤੇ ਜਾਂਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If instruments were used to assist in delivery, enter “Yes” here, and go to Id10330. These instruments (forceps or vacuum) may be applied to the baby's head or in some cases (forceps) are used to assist in breech delivery. If the answer is "No/Don't know/Refused", proceed to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">ਜੇਕਰ ਜਣੇਪੇ ਵਿੱਚ ਮਦਦ ਲਈ ਔਜ਼ਾਰਾਂ ਦੀ ਵਰਤੋਂ ਕੀਤੀ ਗਈ ਸੀ, ਤਾਂ ਇੱਥੇ “ਹਾਂ” ਦਰਜ ਕਰੋ, ਅਤੇ Id10330 'ਤੇ ਜਾਓ। ਇਹ ਔਜ਼ਾਰ (ਫੋਰਸੈਪਸ ਜਾਂ ਵੈਕਿਊਮ) ਬੱਚੇ ਦੇ ਸਿਰ 'ਤੇ ਲਗਾਏ ਜਾ ਸਕਦੇ ਹਨ ਜਾਂ ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ ਉਲਟੇ ਬੱਚੇ ਦੇ ਜਣੇਪੇ ਵਿੱਚ ਮਦਦ ਲਈ (ਫੋਰਸੈਪਸ) ਵਰਤੇ ਜਾਂਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If instruments were used to assist in the delivery, record “Yes” here, and go to Id10330. These instruments (forceps or vacuum) may be applied to the baby's head or in some cases (forceps) are used to assist in the delivery of a breech (upside-down/inverted) baby. If the answer is "No/Don't know/Refused to answer", go to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M355. `question / Id10351 / guidance_hint`
- **Item:** `question / Id10351 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is asked to determine the age in days at the start of the illness. In most instances of early neonatal death, this would be right from the day of birth, day zero. You should only answer in days. The maximum number of days for neonates is 27 days. Less than 24 hours = 0 days. Use 1 week = 7 days to determine the number of days. For don’t know, enter “99”. For refused, enter “88”. Response should not be more than the age of the neonate at death.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਬਿਮਾਰੀ ਸ਼ੁਰੂ ਹੋਣ ਸਮੇਂ ਦਿਨਾਂ ਵਿੱਚ ਉਮਰ ਜਾਣਨ ਲਈ ਪੁੱਛਿਆ ਜਾਂਦਾ ਹੈ। ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਸ਼ੁਰੂਆਤੀ ਮੌਤ ਦੇ ਜ਼ਿਆਦਾਤਰ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਇਹ ਜਨਮ ਦੇ ਦਿਨ ਤੋਂ ਹੀ ਹੋਵੇਗਾ, ਭਾਵ ਸਿਫ਼ਰ (0) ਦਿਨ। ਤੁਹਾਨੂੰ ਸਿਰਫ਼ ਦਿਨਾਂ ਵਿੱਚ ਹੀ ਜਵਾਬ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ ਦਿਨਾਂ ਦੀ ਵੱਧ ਤੋਂ ਵੱਧ ਗਿਣਤੀ 27 ਦਿਨ ਹੈ। 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਪਤਾ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। 'ਪਤਾ ਨਹੀਂ' ਲਈ, “99” ਦਰਜ ਕਰੋ। 'ਇਨਕਾਰ' ਲਈ, “88” ਦਰਜ ਕਰੋ। ਜਵਾਬ ਮੌਤ ਵੇਲੇ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਉਮਰ ਤੋਂ ਵੱਧ ਨਹੀਂ ਹੋਣਾ ਚਾਹੀਦਾ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is asked to find out the age in days at the time illness started. In most cases of early neonatal death, this will be right from the day of birth, i.e. zero (0) days. You must answer only in days. The maximum number of days for neonates is 27 days. Less than 24 hours = 0 days. Use 1 week = 7 days to find the number of days. For 'Don't know', enter “99”. For 'Refused', enter “88”. The answer must not exceed the neonate's age at death.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਬਿਮਾਰੀ ਸ਼ੁਰੂ ਹੋਣ ਸਮੇਂ ਦਿਨਾਂ ਵਿੱਚ ਉਮਰ ਜਾਣਨ ਲਈ ਪੁੱਛਿਆ ਜਾਂਦਾ ਹੈ। ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਸ਼ੁਰੂਆਤੀ ਮੌਤ ਦੇ ਜ਼ਿਆਦਾਤਰ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਇਹ ਜਨਮ ਦੇ ਦਿਨ ਤੋਂ ਹੀ ਹੋਵੇਗਾ, ਭਾਵ ਸਿਫ਼ਰ (0) ਦਿਨ। ਤੁਹਾਨੂੰ ਸਿਰਫ਼ ਦਿਨਾਂ ਵਿੱਚ ਹੀ ਜਵਾਬ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ ਦਿਨਾਂ ਦੀ ਵੱਧ ਤੋਂ ਵੱਧ ਗਿਣਤੀ 27 ਦਿਨ ਹੈ। 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ = 0 ਦਿਨ। ਦਿਨਾਂ ਦੀ ਗਿਣਤੀ ਪਤਾ ਕਰਨ ਲਈ 1 ਹਫ਼ਤਾ = 7 ਦਿਨ ਵਰਤੋ। "ਪਤਾ ਨਹੀਂ" ਲਈ, “99” ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ, “88” ਦਰਜ ਕਰੋ। ਜਵਾਬ ਮੌਤ ਵੇਲੇ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਉਮਰ ਤੋਂ ਵੱਧ ਨਹੀਂ ਹੋਣਾ ਚਾਹੀਦਾ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is asked to know the age in days at the time the illness started. In most cases of early neonatal death, this will be from the day of birth itself, i.e., zero (0) days. You should answer only in days. The maximum number of days for newborns is 27 days. Less than 24 hours = 0 days. Use 1 week = 7 days to determine the number of days. For "Don't know", record “99”. For "Refused to answer", record “88”. The answer must not exceed the newborn's age at the time of death.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: quotes non-canonical `'Refused'` string instead of exact `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M356. `question / Id10354 / guidance_hint`
- **Item:** `question / Id10354 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This is important to know because babies from multiple births carry additional risks from some causes. If two or more children are born at the same time, it is counted as multiple births even if one or more of the babies are born dead. Ask only for deceased who were < 1 year old. For Neonates: If "NO/DK/Ref", skip to Id10356.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਜਾਣਨਾ ਜ਼ਰੂਰੀ ਹੈ ਕਿਉਂਕਿ ਇੱਕ ਤੋਂ ਵੱਧ ਬੱਚਿਆਂ ਦੇ ਇਕੱਠੇ ਜਨਮ (ਜੁੜਵਾਂ ਆਦਿ) ਵਾਲੇ ਬੱਚਿਆਂ ਨੂੰ ਕੁਝ ਕਾਰਨਾਂ ਕਰਕੇ ਵਾਧੂ ਖ਼ਤਰਾ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਇੱਕੋ ਸਮੇਂ ਦੋ ਜਾਂ ਦੋ ਤੋਂ ਵੱਧ ਬੱਚੇ ਪੈਦਾ ਹੁੰਦੇ ਹਨ, ਤਾਂ ਇਸ ਨੂੰ ਇੱਕ ਤੋਂ ਵੱਧ ਜਨਮ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ, ਭਾਵੇਂ ਉਹਨਾਂ ਵਿੱਚੋਂ ਇੱਕ ਜਾਂ ਵੱਧ ਬੱਚੇ ਮ੍ਰਿਤਕ ਹੀ ਕਿਉਂ ਨਾ ਪੈਦਾ ਹੋਏ ਹੋਣ। ਇਹ ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਬਾਰੇ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ ਸੀ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ: ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ", ਤਾਂ Id10356 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Knowing this is essential because babies from multiple births (twins, etc.) face extra risk due to certain causes. If two or more babies are born at the same time, it is considered a multiple birth, even if one or more of those babies were born dead. Ask this solely about deceased persons whose age was less than 1 year. For neonates: If "No/Don't know/Refused to answer", go to Id10356.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਜਾਣਨਾ ਜ਼ਰੂਰੀ ਹੈ ਕਿਉਂਕਿ ਇੱਕ ਤੋਂ ਵੱਧ ਬੱਚਿਆਂ ਦੇ ਇਕੱਠੇ ਜਨਮ (ਜੁੜਵਾਂ ਆਦਿ) ਵਾਲੇ ਬੱਚਿਆਂ ਨੂੰ ਕੁਝ ਕਾਰਨਾਂ ਕਰਕੇ ਵਾਧੂ ਖ਼ਤਰਾ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਇੱਕੋ ਸਮੇਂ ਦੋ ਜਾਂ ਦੋ ਤੋਂ ਵੱਧ ਬੱਚੇ ਪੈਦਾ ਹੁੰਦੇ ਹਨ, ਤਾਂ ਇਸ ਨੂੰ ਇੱਕ ਤੋਂ ਵੱਧ ਜਨਮ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ, ਭਾਵੇਂ ਉਹਨਾਂ ਵਿੱਚੋਂ ਇੱਕ ਜਾਂ ਵੱਧ ਬੱਚੇ ਮ੍ਰਿਤਕ ਹੀ ਕਿਉਂ ਨਾ ਪੈਦਾ ਹੋਏ ਹੋਣ। ਇਹ ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀਆਂ ਬਾਰੇ ਪੁੱਛੋ ਜਿਨ੍ਹਾਂ ਦੀ ਉਮਰ 1 ਸਾਲ ਤੋਂ ਘੱਟ ਸੀ। ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਲਈ: ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ", ਤਾਂ Id10356 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Knowing this is necessary because babies from a birth of more than one baby together (twins, etc.) have extra risk from certain causes. If two or more babies are born at the same time, it is considered a multiple birth, even if one or more of those babies were born dead [stillborn]. Ask this only about deceased persons whose age was less than 1 year. For newborns: if "No/Don't know/Refused to answer", go to Id10356.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M357. `question / Id10365 / guidance_hint`
- **Item:** `question / Id10365 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is to be asked only if the response to Id10363 was "NO/DK/Ref". Babies born larger than usual are associated with problems caused to the mother during delivery, but sometimes the newborn also carries increased risks from birth injuries, and from congenital malformations, and diabetes.</span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਉਦੋਂ ਹੀ ਪੁੱਛਿਆ ਜਾਣਾ ਹੈ ਜੇਕਰ Id10363 ਦਾ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਸੀ। ਆਮ ਨਾਲੋਂ ਵੱਡੇ ਪੈਦਾ ਹੋਏ ਬੱਚਿਆਂ ਕਾਰਨ ਜਣੇਪੇ ਦੌਰਾਨ ਮਾਂ ਨੂੰ ਸਮੱਸਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ, ਪਰ ਕਈ ਵਾਰ ਨਵਜੰਮਿਆ ਬੱਚਾ ਵੀ ਜਨਮ ਵੇਲੇ ਦੀਆਂ ਸੱਟਾਂ, ਜਮਾਂਦਰੂ ਨੁਕਸਾਂ (ਜਨਮਜਾਤ ਵਿਕਾਰ) ਅਤੇ ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਦੇ ਵਧੇ ਹੋਏ ਖ਼ਤਰੇ ਵਿੱਚ ਹੁੰਦਾ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is to be asked solely if the answer to Id10363 was "No/Don't know/Refused to answer". Babies born larger than normal can cause complications for the mother during delivery, and sometimes the neonate is also at increased risk of birth injuries, congenital defects (congenital disorders), and sugar (diabetes).</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਉਦੋਂ ਹੀ ਪੁੱਛਿਆ ਜਾਣਾ ਹੈ ਜੇਕਰ Id10363 ਦਾ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਸੀ। ਆਮ ਨਾਲੋਂ ਵੱਡੇ ਪੈਦਾ ਹੋਏ ਬੱਚਿਆਂ ਕਾਰਨ ਜਣੇਪੇ ਦੌਰਾਨ ਮਾਂ ਨੂੰ ਸਮੱਸਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ, ਪਰ ਕਈ ਵਾਰ ਨਵਜੰਮਿਆ ਬੱਚਾ ਵੀ ਜਨਮ ਵੇਲੇ ਦੀਆਂ ਸੱਟਾਂ, ਜਮਾਂਦਰੂ ਨੁਕਸਾਂ (ਜਨਮਜਾਤ ਵਿਕਾਰ) ਅਤੇ ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਦੇ ਵਧੇ ਹੋਏ ਖ਼ਤਰੇ ਵਿੱਚ ਹੁੰਦਾ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is only to be asked if the answer to Id10363 was "No/Don't know/Refused to answer". Babies born larger than normal can cause problems for the mother during delivery, and sometimes the newborn baby is also at increased risk of birth injuries, congenital defects (birth disorders), and sugar (diabetes).</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M358. `question / Id10366 / guidance_hint`
- **Item:** `question / Id10366 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask if the child health card is available. If the card is available and the birth weight is recorded, enter the birth weight from the card. Record the weight in grams in four digits. Respondents may give the response in kilograms. For data entry, convert to grams. 1 kilogram = 1,000 grams. If the card is not available and/or birth weight is not available, go to Id10363. If weight is recorded, skip to Id10367.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਬਾਲ ਸਿਹਤ ਕਾਰਡ (ਚਾਈਲਡ ਹੈਲਥ ਕਾਰਡ) ਉਪਲਬਧ ਹੈ। ਜੇਕਰ ਕਾਰਡ ਉਪਲਬਧ ਹੈ ਅਤੇ ਜਨਮ ਸਮੇਂ ਦਾ ਵਜ਼ਨ ਦਰਜ ਹੈ, ਤਾਂ ਕਾਰਡ ਤੋਂ ਜਨਮ ਦਾ ਵਜ਼ਨ ਦਰਜ ਕਰੋ। ਵਜ਼ਨ ਨੂੰ ਚਾਰ ਅੰਕਾਂ ਵਿੱਚ ਗ੍ਰਾਮ ਵਿੱਚ ਦਰਜ ਕਰੋ। ਉੱਤਰਦਾਤਾ ਜਵਾਬ ਕਿਲੋਗ੍ਰਾਮ ਵਿੱਚ ਦੇ ਸਕਦੇ ਹਨ। ਡਾਟਾ ਐਂਟਰੀ ਲਈ, ਗ੍ਰਾਮ ਵਿੱਚ ਬਦਲੋ। 1 ਕਿਲੋਗ੍ਰਾਮ = 1,000 ਗ੍ਰਾਮ। ਜੇਕਰ ਕਾਰਡ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਅਤੇ/ਜਾਂ ਜਨਮ ਸਮੇਂ ਦਾ ਵਜ਼ਨ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ Id10363 'ਤੇ ਜਾਓ। ਜੇਕਰ ਵਜ਼ਨ ਦਰਜ ਹੈ, ਤਾਂ Id10367 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the child health card (child health card) is available. If the card is available and birth weight is recorded, enter the birth weight from the card. Enter weight in grams in four digits. Respondents may give the answer in kilograms. For data entry, convert into grams. 1 kilogram = 1,000 grams. If the card is unavailable and/or birth weight is unavailable, go to Id10363. If weight is recorded, go to Id10367.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਬਾਲ ਸਿਹਤ ਕਾਰਡ (ਚਾਈਲਡ ਹੈਲਥ ਕਾਰਡ) ਉਪਲਬਧ ਹੈ। ਜੇਕਰ ਕਾਰਡ ਉਪਲਬਧ ਹੈ ਅਤੇ ਜਨਮ ਸਮੇਂ ਦਾ ਵਜ਼ਨ ਦਰਜ ਹੈ, ਤਾਂ ਕਾਰਡ ਤੋਂ ਜਨਮ ਦਾ ਵਜ਼ਨ ਦਰਜ ਕਰੋ। ਵਜ਼ਨ ਨੂੰ ਚਾਰ ਅੰਕਾਂ ਵਿੱਚ ਗ੍ਰਾਮ ਵਿੱਚ ਦਰਜ ਕਰੋ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਜਵਾਬ ਕਿਲੋਗ੍ਰਾਮ ਵਿੱਚ ਦੇ ਸਕਦੇ ਹਨ। ਡਾਟਾ ਐਂਟਰੀ ਲਈ, ਗ੍ਰਾਮ ਵਿੱਚ ਬਦਲੋ। 1 ਕਿਲੋਗ੍ਰਾਮ = 1,000 ਗ੍ਰਾਮ। ਜੇਕਰ ਕਾਰਡ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਅਤੇ/ਜਾਂ ਜਨਮ ਸਮੇਂ ਦਾ ਵਜ਼ਨ ਉਪਲਬਧ ਨਹੀਂ ਹੈ, ਤਾਂ Id10363 'ਤੇ ਜਾਓ। ਜੇਕਰ ਵਜ਼ਨ ਦਰਜ ਹੈ, ਤਾਂ Id10367 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a Child Health Card (Child Health Card) is available. If the card is available and the weight at the time of birth is recorded, record the birth weight from the card. Record the weight in grams in four digits. Respondents may give the answer in kilograms. For data entry, convert into grams. 1 kilogram = 1,000 grams. If the card is not available and/or the weight at birth is not available, go to Id10363. If the weight is recorded, go to Id10367.</span>`
- **Clinical / Verbal Autopsy Rationale:** Register/glossary drift on `'respondent'`: uses formal Sanskritized `'ਉੱਤਰਦਾਤਾ'`/`'ਉੱਤਰਦਾਤਾਵਾਂ'` instead of form-wide plain Punjabi `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ'`/`'ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ'`. (BT note: Formal 'ਉੱਤਰਦਾਤਾ' used.)

### M359. `question / Id10370 / guidance_hint`
- **Item:** `question / Id10370 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">An abnormal shape of limb due to physical deformity, or any external physical abnormality can cause difficult labour, and can also be associated with other congenital malformations of internal organs which could be the cause of death. If the answer is "NO", skip to Id10382. If "YES/DK/Ref" proceed with the next questions.</span>`
- **Previous Text:** `<span style="color:blue">ਸਰੀਰਕ ਨੁਕਸ ਕਾਰਨ ਅੰਗ ਦਾ ਅਸਧਾਰਨ ਆਕਾਰ, ਜਾਂ ਕੋਈ ਵੀ ਬਾਹਰੀ ਸਰੀਰਕ ਅਸਧਾਰਨਤਾ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਨੂੰ ਮੁਸ਼ਕਲ ਬਣਾ ਸਕਦੀ ਹੈ, ਅਤੇ ਅੰਦਰੂਨੀ ਅੰਗਾਂ ਦੇ ਹੋਰ ਜਨਮਜਾਤ ਨੁਕਸਾਂ ਨਾਲ ਵੀ ਜੁੜੀ ਹੋ ਸਕਦੀ ਹੈ ਜੋ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣ ਸਕਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ Id10382 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਹਾਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ ਤਾਂ ਅਗਲੇ ਸਵਾਲਾਂ 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Abnormal shape of a limb due to physical defect, or any external physical abnormality can make labour pains difficult, and may also be associated with other congenital defects of internal organs that can cause death. If the answer is "No", go to Id10382. If "Yes/Don't know/Refused" proceed to the next questions.</span>`
- **Corrected Text:** `<span style="color:blue">ਸਰੀਰਕ ਨੁਕਸ ਕਾਰਨ ਅੰਗ ਦਾ ਅਸਧਾਰਨ ਆਕਾਰ, ਜਾਂ ਕੋਈ ਵੀ ਬਾਹਰੀ ਸਰੀਰਕ ਅਸਧਾਰਨਤਾ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਨੂੰ ਮੁਸ਼ਕਲ ਬਣਾ ਸਕਦੀ ਹੈ, ਅਤੇ ਅੰਦਰੂਨੀ ਅੰਗਾਂ ਦੇ ਹੋਰ ਜਨਮਜਾਤ ਨੁਕਸਾਂ ਨਾਲ ਵੀ ਜੁੜੀ ਹੋ ਸਕਦੀ ਹੈ ਜੋ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣ ਸਕਦੇ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ Id10382 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਹਾਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ ਤਾਂ ਅਗਲੇ ਸਵਾਲਾਂ 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">An abnormal size/shape of a body part due to a physical defect, or any external physical abnormality, can make labor pains [labor] difficult, and may also be associated with other congenital defects of internal organs that can cause death. If the answer is "No", go to Id10382. If "Yes/Don't know/Refused to answer", go to the next questions.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M360. `question / Id10377 / guidance_hint`
- **Item:** `question / Id10377 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Reduced movements leading to complete absence of movement, particularly in the days to hours before the delivery, may be a sign that death occurred prior to delivery. At a minimum, it is a warning sign that there may be a problem with the health of the foetus. Mothers are usually aware of such changes, and can recall and report this sign. If the response is "NO/DK/Ref" skip to Id10109.</span>`
- **Previous Text:** `<span style="color:blue">ਹਿਲਜੁਲ ਘੱਟ ਹੋਣਾ ਅਤੇ ਫਿਰ ਬਿਲਕੁਲ ਬੰਦ ਹੋ ਜਾਣਾ, ਖ਼ਾਸ ਕਰਕੇ ਜਣੇਪੇ ਤੋਂ ਕੁਝ ਦਿਨ ਜਾਂ ਘੰਟੇ ਪਹਿਲਾਂ, ਇਹ ਸੰਕੇਤ ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਜਣੇਪੇ ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਮੌਤ ਹੋ ਚੁੱਕੀ ਸੀ। ਘੱਟੋ-ਘੱਟ, ਇਹ ਇੱਕ ਚੇਤਾਵਨੀ ਸੰਕੇਤ ਹੈ ਕਿ ਗਰਭ ਵਿੱਚ ਬੱਚੇ ਦੀ ਸਿਹਤ ਨਾਲ ਕੋਈ ਸਮੱਸਿਆ ਹੋ ਸਕਦੀ ਹੈ। ਮਾਵਾਂ ਨੂੰ ਆਮ ਤੌਰ 'ਤੇ ਅਜਿਹੇ ਬਦਲਾਵਾਂ ਬਾਰੇ ਪਤਾ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਉਹ ਇਸ ਲੱਛਣ ਨੂੰ ਯਾਦ ਰੱਖ ਕੇ ਦੱਸ ਸਕਦੀਆਂ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ ਤਾਂ Id10109 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Movements decreasing and then stopping completely, especially a few days or hours before delivery, may be a sign that death had already occurred prior to delivery. At minimum, it is a warning sign that there may be a problem with the baby's health in the womb. Mothers are usually aware of such changes, and can remember and report this sign. If the answer is "No/Don't know/Refused" go to Id10109.</span>`
- **Corrected Text:** `<span style="color:blue">ਹਿਲਜੁਲ ਘੱਟ ਹੋਣਾ ਅਤੇ ਫਿਰ ਬਿਲਕੁਲ ਬੰਦ ਹੋ ਜਾਣਾ, ਖ਼ਾਸ ਕਰਕੇ ਜਣੇਪੇ ਤੋਂ ਕੁਝ ਦਿਨ ਜਾਂ ਘੰਟੇ ਪਹਿਲਾਂ, ਇਹ ਸੰਕੇਤ ਹੋ ਸਕਦਾ ਹੈ ਕਿ ਜਣੇਪੇ ਤੋਂ ਪਹਿਲਾਂ ਹੀ ਮੌਤ ਹੋ ਚੁੱਕੀ ਸੀ। ਘੱਟੋ-ਘੱਟ, ਇਹ ਇੱਕ ਚੇਤਾਵਨੀ ਸੰਕੇਤ ਹੈ ਕਿ ਗਰਭ ਵਿੱਚ ਬੱਚੇ ਦੀ ਸਿਹਤ ਨਾਲ ਕੋਈ ਸਮੱਸਿਆ ਹੋ ਸਕਦੀ ਹੈ। ਮਾਵਾਂ ਨੂੰ ਆਮ ਤੌਰ 'ਤੇ ਅਜਿਹੇ ਬਦਲਾਵਾਂ ਬਾਰੇ ਪਤਾ ਹੁੰਦਾ ਹੈ, ਅਤੇ ਉਹ ਇਸ ਲੱਛਣ ਨੂੰ ਯਾਦ ਰੱਖ ਕੇ ਦੱਸ ਸਕਦੀਆਂ ਹਨ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ ਤਾਂ Id10109 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Movement decreasing and then stopping completely, especially a few days or hours before delivery, may be a sign that death had already occurred before delivery. At the very least, it is a warning sign that there might be a problem with the baby's health in the womb. Mothers are usually aware of such changes, and they can remember and report this symptom. If the answer is "No/Don't know/Refused to answer", go to Id10109.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M361. `question / Id10382 / guidance_hint`
- **Item:** `question / Id10382 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The duration of labour has important implications for the well-being of the newborn as well as the mother. Enquire and record the total duration of labour from onset of pains to delivery of placenta in hours. It is expected that this response would mostly be an approximation, rather than an exact measurement. If less than 1 hour enter "0" hours. A valid response is between 0 and 99. If the response was more than 98 hours, confirm the response and enter “98”. If the respondent can’t recall exactly the duration, prompt and record according to what is medically relevant to capture: If labour and delivery lasted:</span>
<span style="color:blue">● for less than 24 hours - interviewer to enter 23 hours;</span>
<span style="color:blue">● for more than 24 hours – interviewer to enter 25 hours.</span>
<span style="color:blue">For don’t know, enter “99”. For refused, enter “88”. If the duration given happens to be 88 hours, enter "87" so that the response is not automatically coded as refused to answer. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਦਾ ਸਮਾਂ ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਨਾਲ-ਨਾਲ ਮਾਂ ਦੀ ਸਿਹਤ ਅਤੇ ਭਲਾਈ ਲਈ ਵੀ ਬਹੁਤ ਮਹੱਤਵਪੂਰਨ ਹੁੰਦਾ ਹੈ। ਪੀੜਾਂ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਲੈ ਕੇ ਜੇਰ ਬਾਹਰ ਆਉਣ ਤੱਕ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਦਾ ਕੁੱਲ ਸਮਾਂ ਘੰਟਿਆਂ ਵਿੱਚ ਪੁੱਛੋ ਅਤੇ ਦਰਜ ਕਰੋ। ਇਹ ਉਮੀਦ ਕੀਤੀ ਜਾਂਦੀ ਹੈ ਕਿ ਇਹ ਜਵਾਬ ਬਿਲਕੁਲ ਸਹੀ ਮਾਪ ਦੀ ਬਜਾਏ ਜ਼ਿਆਦਾਤਰ ਇੱਕ ਅੰਦਾਜ਼ਾ ਹੀ ਹੋਵੇਗਾ। ਜੇਕਰ 1 ਘੰਟੇ ਤੋਂ ਘੱਟ ਸਮਾਂ ਲੱਗਿਆ ਹੋਵੇ ਤਾਂ "0" ਘੰਟੇ ਦਰਜ ਕਰੋ। ਵੈਧ ਜਵਾਬ 0 ਤੋਂ 99 ਦੇ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ 98 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ "98" ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਸਹੀ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾ ਰਿਹਾ, ਤਾਂ ਪੁੱਛੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਢੁਕਵੀਂ ਜਾਣਕਾਰੀ ਦੇ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ: ਜੇਕਰ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਅਤੇ ਜਣੇਪਾ ਚੱਲਿਆ ਸੀ:</span>
<span style="color:blue">● 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 23 ਘੰਟੇ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● 24 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 25 ਘੰਟੇ ਦਰਜ ਕਰੇ।</span>
<span style="color:blue">ਪਤਾ ਨਾ ਹੋਣ 'ਤੇ, "99" ਦਰਜ ਕਰੋ। ਇਨਕਾਰ ਕਰਨ 'ਤੇ, "88" ਦਰਜ ਕਰੋ। ਜੇਕਰ ਦੱਸਿਆ ਗਿਆ ਸਮਾਂ 88 ਘੰਟੇ ਬਣਦਾ ਹੈ, ਤਾਂ "87" ਦਰਜ ਕਰੋ ਤਾਂ ਜੋ ਜਵਾਬ ਆਪਣੇ ਆਪ ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਵਜੋਂ ਕੋਡ ਨਾ ਹੋ ਜਾਵੇ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Duration of labour pains is very important for the health and well-being of the neonate as well as the mother. Ask and record in hours the total duration of labour pains from onset of pains until the placenta came out. It is expected that this answer will mostly be an approximation rather than an exact measurement. If it took less than 1 hour enter "0" hours. A valid answer is between 0 to 99. If the answer was more than 98 hours, confirm the answer and enter "98". If the respondent cannot recall the exact duration, probe and record according to medically appropriate information: if labour pains and delivery lasted:</span>
<span style="color:blue">● Less than 24 hours - interviewer should enter 23 hours;</span>
<span style="color:blue">● More than 24 hours – interviewer should enter 25 hours.</span>
<span style="color:blue">If unknown, enter "99". On refusal, enter "88". If the stated duration comes to 88 hours, enter "87" so that the answer is not automatically coded as refused to answer.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਦਾ ਸਮਾਂ ਨਵਜੰਮੇ ਬੱਚੇ ਦੇ ਨਾਲ-ਨਾਲ ਮਾਂ ਦੀ ਸਿਹਤ ਅਤੇ ਭਲਾਈ ਲਈ ਵੀ ਬਹੁਤ ਮਹੱਤਵਪੂਰਨ ਹੁੰਦਾ ਹੈ। ਪੀੜਾਂ ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਲੈ ਕੇ ਜੇਰ ਬਾਹਰ ਆਉਣ ਤੱਕ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਦਾ ਕੁੱਲ ਸਮਾਂ ਘੰਟਿਆਂ ਵਿੱਚ ਪੁੱਛੋ ਅਤੇ ਦਰਜ ਕਰੋ। ਇਹ ਉਮੀਦ ਕੀਤੀ ਜਾਂਦੀ ਹੈ ਕਿ ਇਹ ਜਵਾਬ ਬਿਲਕੁਲ ਸਹੀ ਮਾਪ ਦੀ ਬਜਾਏ ਜ਼ਿਆਦਾਤਰ ਇੱਕ ਅੰਦਾਜ਼ਾ ਹੀ ਹੋਵੇਗਾ। ਜੇਕਰ 1 ਘੰਟੇ ਤੋਂ ਘੱਟ ਸਮਾਂ ਲੱਗਿਆ ਹੋਵੇ ਤਾਂ "0" ਘੰਟੇ ਦਰਜ ਕਰੋ। ਵੈਧ ਜਵਾਬ 0 ਤੋਂ 99 ਦੇ ਵਿਚਕਾਰ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ 98 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ ਅਤੇ "98" ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਸਹੀ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਕਰ ਪਾ ਰਿਹਾ, ਤਾਂ ਪੁੱਛੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਢੁਕਵੀਂ ਜਾਣਕਾਰੀ ਦੇ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ: ਜੇਕਰ ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਅਤੇ ਜਣੇਪਾ ਚੱਲਿਆ ਸੀ:</span>
<span style="color:blue">● 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 23 ਘੰਟੇ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਘੱਟੋ-ਘੱਟ 24 ਘੰਟੇ ਦੇ ਸਮੇਂ ਲਈ – ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 25 ਘੰਟੇ ਦਰਜ ਕਰੇ।</span>
<span style="color:blue">"ਪਤਾ ਨਹੀਂ" ਲਈ "99" ਦਰਜ ਕਰੋ। "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਲਈ "88" ਦਰਜ ਕਰੋ। ਜੇਕਰ ਦੱਸਿਆ ਗਿਆ ਸਮਾਂ 88 ਘੰਟੇ ਬਣਦਾ ਹੈ, ਤਾਂ "87" ਦਰਜ ਕਰੋ ਤਾਂ ਜੋ ਜਵਾਬ ਆਪਣੇ ਆਪ "ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਵਜੋਂ ਕੋਡ ਨਾ ਹੋ ਜਾਵੇ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The duration of labor pains is very important for the health and well-being of the mother as well as the newborn baby. Ask and record in hours the total duration of labor pains from the start of pains until the placenta comes out. It is expected that this answer will mostly be an estimate rather than an exact measurement. If it took less than 1 hour, record "0" hours. A valid answer is between 0 and 99. If the answer was more than 98 hours, confirm the answer and record "98". If the respondent is unable to recall the exact duration, ask and record according to medically appropriate information: if labor pains and delivery lasted:</span>
<span style="color:blue">● For less than 24 hours - the interviewer should record 23 hours;</span>
<span style="color:blue">● For a duration of at least 24 hours – the interviewer should record 25 hours.</span>
<span style="color:blue">For "Don't know" record "99". For "Refused to answer" record "88". If the reported duration comes to 88 hours, record "87" so that the answer does not automatically get coded as "Refused to answer".</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Labour duration boundary gap: contrasts `'24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ'` (<24h) vs `'24 ਘੰਟਿਆਂ ਤੋਂ ਵੱਧ'` (>24h), leaving exact 24 hours orphaned; align upper branch to `'ਘੱਟੋ-ਘੱਟ 24 ਘੰਟੇ'` (>=24h).

### M362. `question / Id10387 / guidance_hint`
- **Item:** `question / Id10387 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Most deliveries occur with the head of the baby being delivered first, from the birth canal. Such a delivery, if it occurs without the assistance of any instruments, is termed a normal delivery. Any use of instruments, presentation other than head first, or delivery from an abdominal operation, is not a normal delivery, and is associated with a different pattern of risks for the death of the neonate. Clarify the meaning of normal vaginal delivery (taking care to specify head first”) to the respondent, before recording the response. If the response is "YES", skip to Id10391. If the response is "NO/DK/Ref", proceed with the next question.</span>`
- **Previous Text:** `<span style="color:blue">ਜ਼ਿਆਦਾਤਰ ਜਣੇਪਿਆਂ ਵਿੱਚ ਬੱਚੇ ਦਾ ਸਿਰ ਪਹਿਲਾਂ ਬਾਹਰ ਆਉਂਦਾ ਹੈ। ਜੇਕਰ ਅਜਿਹਾ ਜਣੇਪਾ ਬਿਨਾਂ ਕਿਸੇ ਔਜ਼ਾਰ ਦੀ ਮਦਦ ਦੇ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਇਸਨੂੰ ਸਧਾਰਨ ਜਣੇਪਾ ਕਿਹਾ ਜਾਂਦਾ ਹੈ। ਕਿਸੇ ਵੀ ਔਜ਼ਾਰ ਦੀ ਵਰਤੋਂ, ਸਿਰ ਤੋਂ ਇਲਾਵਾ ਕਿਸੇ ਹੋਰ ਅੰਗ ਦਾ ਪਹਿਲਾਂ ਆਉਣਾ, ਜਾਂ ਪੇਟ ਦੇ ਅਪਰੇਸ਼ਨ ਰਾਹੀਂ ਜਣੇਪਾ ਹੋਣਾ ਸਧਾਰਨ ਜਣੇਪਾ ਨਹੀਂ ਹੁੰਦਾ, ਅਤੇ ਇਹ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਮੌਤ ਦੇ ਵੱਖ-ਵੱਖ ਖ਼ਤਰਿਆਂ ਨਾਲ ਜੁੜਿਆ ਹੁੰਦਾ ਹੈ। ਜਵਾਬ ਦਰਜ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਧਾਰਨ ਕੁਦਰਤੀ ਜਣੇਪੇ ਦਾ ਅਰਥ (ਵਿਸ਼ੇਸ਼ ਤੌਰ 'ਤੇ "ਸਿਰ ਪਹਿਲਾਂ ਆਉਣਾ" ਦੱਸਦੇ ਹੋਏ) ਸਪੱਸ਼ਟ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10391 'ਤੇ ਜਾਓ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਵਧੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In most deliveries the baby's head comes out first. If such a delivery occurs without the help of any instruments, it is called a normal delivery. Use of any instrument, any body part other than the head coming first, or delivery taking place via abdominal operation is not a normal delivery, and is associated with various risks of neonatal death. Prior to recording the answer, clarify the meaning of normal natural delivery to the respondent (specifically stating "head coming first"). If the answer is "Yes", go to Id10391. If the answer is "No/Don't know/Refused", proceed to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">ਜ਼ਿਆਦਾਤਰ ਜਣੇਪਿਆਂ ਵਿੱਚ ਬੱਚੇ ਦਾ ਸਿਰ ਪਹਿਲਾਂ ਬਾਹਰ ਆਉਂਦਾ ਹੈ। ਜੇਕਰ ਅਜਿਹਾ ਜਣੇਪਾ ਬਿਨਾਂ ਕਿਸੇ ਔਜ਼ਾਰ ਦੀ ਮਦਦ ਦੇ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਇਸਨੂੰ ਸਧਾਰਨ ਜਣੇਪਾ ਕਿਹਾ ਜਾਂਦਾ ਹੈ। ਕਿਸੇ ਵੀ ਔਜ਼ਾਰ ਦੀ ਵਰਤੋਂ, ਸਿਰ ਤੋਂ ਇਲਾਵਾ ਕਿਸੇ ਹੋਰ ਅੰਗ ਦਾ ਪਹਿਲਾਂ ਆਉਣਾ, ਜਾਂ ਪੇਟ ਦੇ ਅਪਰੇਸ਼ਨ ਰਾਹੀਂ ਜਣੇਪਾ ਹੋਣਾ ਸਧਾਰਨ ਜਣੇਪਾ ਨਹੀਂ ਹੁੰਦਾ, ਅਤੇ ਇਹ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਮੌਤ ਦੇ ਵੱਖ-ਵੱਖ ਖ਼ਤਰਿਆਂ ਨਾਲ ਜੁੜਿਆ ਹੁੰਦਾ ਹੈ। ਜਵਾਬ ਦਰਜ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਧਾਰਨ ਕੁਦਰਤੀ ਜਣੇਪੇ ਦਾ ਅਰਥ (ਵਿਸ਼ੇਸ਼ ਤੌਰ 'ਤੇ "ਸਿਰ ਪਹਿਲਾਂ ਆਉਣਾ" ਦੱਸਦੇ ਹੋਏ) ਸਪੱਸ਼ਟ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ Id10391 'ਤੇ ਜਾਓ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਵਧੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In most deliveries, the baby's head comes out first. If such a delivery occurs without the help of any instrument, it is called a normal delivery. Use of any instrument, any body part other than the head coming out first, or delivery taking place via an abdominal operation is not a normal delivery, and it is associated with various risks of newborn death. Before recording the answer, clarify to the respondent the meaning of normal natural delivery (specifically stating "head coming first"). If the answer is "Yes", go to Id10391. If the answer is "No/Don't know/Refused to answer", proceed to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M363. `question / Id10388 / guidance_hint`
- **Item:** `question / Id10388 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Often, a local term is applied for the use of instruments to assist the delivery. Enquire using this term, and mark the response accordingly. Mark the response accordingly, and if "YES", then skip to Id10391. If "NO/DK/Ref", proceed with the next question.</span>`
- **Previous Text:** `<span style="color:blue">ਅਕਸਰ, ਜਣੇਪੇ ਵਿੱਚ ਮਦਦ ਲਈ ਔਜ਼ਾਰਾਂ ਦੀ ਵਰਤੋਂ ਵਾਸਤੇ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਉਸ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਪੁੱਛਗਿੱਛ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜਵਾਬ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ, ਅਤੇ ਜੇਕਰ "ਹਾਂ" ਹੈ, ਤਾਂ Id10391 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਵਧੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Often, a local term is used for the use of instruments to assist in delivery. Probe using that term, and record the answer accordingly. Record the answer accordingly, and if "Yes", go to Id10391. If "No/Don't know/Refused", proceed to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">ਅਕਸਰ, ਜਣੇਪੇ ਵਿੱਚ ਮਦਦ ਲਈ ਔਜ਼ਾਰਾਂ ਦੀ ਵਰਤੋਂ ਵਾਸਤੇ ਕੋਈ ਸਥਾਨਕ ਸ਼ਬਦ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਉਸ ਸ਼ਬਦ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਪੁੱਛਗਿੱਛ ਕਰੋ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ। ਜਵਾਬ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ, ਅਤੇ ਜੇਕਰ "ਹਾਂ" ਹੈ, ਤਾਂ Id10391 'ਤੇ ਜਾਓ। ਜੇਕਰ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲ 'ਤੇ ਵਧੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Often, a local term is used for the use of instruments to assist in delivery. Inquire using that term, and record the answer accordingly. Record the answer accordingly, and if "Yes", go to Id10391. If "No/Don't know/Refused to answer", proceed to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M364. `question / Id10389 / guidance_hint`
- **Item:** `question / Id10389 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The term “Caesarean” refers to an abdominal operation that is used to cut open the womb and extract the child from the abdomen. This term “Caesarean” is commonly known to members of the community, but where necessary, the local words or terms for delivery of child through abdominal operation could be used.</span>`
- **Previous Text:** `<span style="color:blue">"ਸਿਜ਼ੇਰੀਅਨ" (Caesarean) ਸ਼ਬਦ ਤੋਂ ਭਾਵ ਪੇਟ ਦਾ ਉਹ ਅਪਰੇਸ਼ਨ ਹੈ ਜੋ ਬੱਚੇਦਾਨੀ ਨੂੰ ਚੀਰਾ ਦੇ ਕੇ ਪੇਟ ਵਿੱਚੋਂ ਬੱਚਾ ਬਾਹਰ ਕੱਢਣ ਲਈ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ ਲੋਕ "ਸਿਜ਼ੇਰੀਅਨ" ਜਾਂ "ਵੱਡਾ ਅਪਰੇਸ਼ਨ" ਸ਼ਬਦ ਜਾਣਦੇ ਹਨ, ਪਰ ਜੇ ਲੋੜ ਪਵੇ ਤਾਂ ਪੇਟ ਦੇ ਅਪਰੇਸ਼ਨ ਰਾਹੀਂ ਬੱਚੇ ਦੇ ਜਣੇਪੇ ਲਈ ਸਥਾਨਕ ਬੋਲਚਾਲ ਦੇ ਸ਼ਬਦ ਵਰਤੇ ਜਾ ਸਕਦੇ ਹਨ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The word "Caesarean" (Caesarean) refers to the abdominal operation performed by making an incision in the uterus to deliver the baby through the abdomen. Commonly people know the terms "Caesarean" or "major operation", however if needed local colloquial terms may be used for delivery of a baby via abdominal operation.</span>`
- **Corrected Text:** `<span style="color:blue">"ਸਿਜ਼ੇਰੀਅਨ" ਸ਼ਬਦ ਤੋਂ ਭਾਵ ਪੇਟ ਦਾ ਉਹ ਅਪਰੇਸ਼ਨ ਹੈ ਜੋ ਬੱਚੇਦਾਨੀ ਨੂੰ ਚੀਰਾ ਦੇ ਕੇ ਪੇਟ ਵਿੱਚੋਂ ਬੱਚਾ ਬਾਹਰ ਕੱਢਣ ਲਈ ਕੀਤਾ ਜਾਂਦਾ ਹੈ। ਆਮ ਤੌਰ 'ਤੇ ਲੋਕ "ਸਿਜ਼ੇਰੀਅਨ" ਜਾਂ "ਵੱਡਾ ਅਪਰੇਸ਼ਨ" ਸ਼ਬਦ ਜਾਣਦੇ ਹਨ, ਪਰ ਜੇ ਲੋੜ ਪਵੇ ਤਾਂ ਪੇਟ ਦੇ ਅਪਰੇਸ਼ਨ ਰਾਹੀਂ ਬੱਚੇ ਦੇ ਜਣੇਪੇ ਲਈ ਸਥਾਨਕ ਬੋਲਚਾਲ ਦੇ ਸ਼ਬਦ ਵਰਤੇ ਜਾ ਸਕਦੇ ਹਨ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The term "Caesarean" means an abdominal operation performed to take the baby out of the abdomen by making an incision in the uterus. Usually people know the terms "Caesarean" or "major operation", but if needed, local colloquial words for delivering a baby via abdominal operation can be used.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Caesarean` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Parenthetical English '(Caesarean)' retained.)

### M365. `question / Id10391 / guidance_hint`
- **Item:** `question / Id10391 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Pregnant women are given vaccine injections to prevent the occurrence of a serious infection to newborn infants. Vaccination during previous pregnancies can also provide some degree of protection, hence this question asks for any such vaccinations after reaching adulthood. If the response is "NO/DK/Ref", then skip to Id10395.</span>`
- **Previous Text:** `<span style="color:blue">ਗਰਭਵਤੀ ਔਰਤਾਂ ਨੂੰ ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਵਿੱਚ ਕਿਸੇ ਗੰਭੀਰ ਇਨਫੈਕਸ਼ਨ ਨੂੰ ਰੋਕਣ ਲਈ ਟੀਕੇ ਲਗਾਏ ਜਾਂਦੇ ਹਨ। ਪਿਛਲੀਆਂ ਗਰਭ ਅਵਸਥਾਵਾਂ ਦੌਰਾਨ ਲੱਗੇ ਟੀਕੇ ਵੀ ਕੁਝ ਹੱਦ ਤੱਕ ਸੁਰੱਖਿਆ ਪ੍ਰਦਾਨ ਕਰ ਸਕਦੇ ਹਨ, ਇਸ ਲਈ ਇਹ ਸਵਾਲ ਬਾਲਗ ਹੋਣ ਤੋਂ ਬਾਅਦ ਲੱਗੇ ਅਜਿਹੇ ਟੀਕਿਆਂ ਬਾਰੇ ਪੁੱਛਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਦੱਸਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10395 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Vaccines/injections are given to pregnant women to prevent serious infection in neonates. Vaccines received during previous pregnancies may also confer some degree of protection, which is why this question asks about such vaccines received since reaching adulthood. If the answer is "No/Don't know/Refused to state", go to Id10395.</span>`
- **Corrected Text:** `<span style="color:blue">ਗਰਭਵਤੀ ਔਰਤਾਂ ਨੂੰ ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਵਿੱਚ ਕਿਸੇ ਗੰਭੀਰ ਇਨਫੈਕਸ਼ਨ ਨੂੰ ਰੋਕਣ ਲਈ ਟੀਕੇ ਲਗਾਏ ਜਾਂਦੇ ਹਨ। ਪਿਛਲੀਆਂ ਗਰਭ ਅਵਸਥਾਵਾਂ ਦੌਰਾਨ ਲੱਗੇ ਟੀਕੇ ਵੀ ਕੁਝ ਹੱਦ ਤੱਕ ਸੁਰੱਖਿਆ ਪ੍ਰਦਾਨ ਕਰ ਸਕਦੇ ਹਨ, ਇਸ ਲਈ ਇਹ ਸਵਾਲ ਬਾਲਗ ਹੋਣ ਤੋਂ ਬਾਅਦ ਲੱਗੇ ਅਜਿਹੇ ਟੀਕਿਆਂ ਬਾਰੇ ਪੁੱਛਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10395 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Pregnant women are given injections/vaccines to prevent a serious infection in newborn babies. Injections/vaccines received during previous pregnancies can also provide protection to some extent, so this question asks about such injections/vaccines received since becoming an adult. If the answer is "No/Don't know/Refused to answer", go to Id10395.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M366. `question / Id10397 / guidance_hint`
- **Item:** `question / Id10397 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Maternal diabetes is associated with birth of larger sized babies, which have their own risks for neonatal death. Maternal diabetes is also associated with various types of congenital abnormalities including congenital heart malformations. The next series of questions relate to the health of the mother during pregnancy and delivery. These symptoms and signs are helpful in identifying the cause of death in the neonate. Mention the nature of the following questions, and the reason for asking them, and then proceed.</span>`
- **Previous Text:** `<span style="color:blue">ਮਾਂ ਨੂੰ ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਹੋਣ ਕਾਰਨ ਵੱਡੇ ਆਕਾਰ ਦੇ ਬੱਚਿਆਂ ਦਾ ਜਨਮ ਹੋ ਸਕਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਮੌਤ ਦੇ ਆਪਣੇ ਖ਼ਤਰੇ ਹੁੰਦੇ ਹਨ। ਮਾਂ ਦੀ ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਦਾ ਸਬੰਧ ਵੱਖ-ਵੱਖ ਤਰ੍ਹਾਂ ਦੇ ਜਨਮਜਾਤ ਨੁਕਸਾਂ ਨਾਲ ਵੀ ਹੁੰਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਦਿਲ ਦੇ ਜਨਮਜਾਤ ਨੁਕਸ ਸ਼ਾਮਲ ਹਨ। ਅਗਲੇ ਸਵਾਲ ਗਰਭ ਅਵਸਥਾ ਅਤੇ ਜਣੇਪੇ ਦੌਰਾਨ ਮਾਂ ਦੀ ਸਿਹਤ ਨਾਲ ਸਬੰਧਤ ਹਨ। ਇਹ ਲੱਛਣ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਮੌਤ ਦਾ ਕਾਰਨ ਪਛਾਣਨ ਵਿੱਚ ਮਦਦਗਾਰ ਹੁੰਦੇ ਹਨ। ਉੱਤਰਦਾਤਾ ਨੂੰ ਅਗਲੇ ਸਵਾਲਾਂ ਦੇ ਵਿਸ਼ੇ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਪੁੱਛਣ ਦਾ ਕਾਰਨ ਦੱਸੋ, ਅਤੇ ਫਿਰ ਅੱਗੇ ਵਧੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Maternal sugar (diabetes) can lead to the birth of large-sized babies, carrying their own risks of neonatal death. Maternal sugar (diabetes) is also associated with various congenital defects, including congenital heart defects. The next questions relate to the mother's health during pregnancy and delivery. These signs are helpful in identifying the cause of neonatal death. Inform the respondent about the subject of the next questions and the reason for asking them, and then proceed.</span>`
- **Corrected Text:** `<span style="color:blue">ਮਾਂ ਨੂੰ ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਹੋਣ ਕਾਰਨ ਵੱਡੇ ਆਕਾਰ ਦੇ ਬੱਚਿਆਂ ਦਾ ਜਨਮ ਹੋ ਸਕਦਾ ਹੈ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਮੌਤ ਦੇ ਆਪਣੇ ਖ਼ਤਰੇ ਹੁੰਦੇ ਹਨ। ਮਾਂ ਦੀ ਸ਼ੂਗਰ (ਮਧੂਮੇਹ) ਦਾ ਸਬੰਧ ਵੱਖ-ਵੱਖ ਤਰ੍ਹਾਂ ਦੇ ਜਨਮਜਾਤ ਨੁਕਸਾਂ ਨਾਲ ਵੀ ਹੁੰਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਦਿਲ ਦੇ ਜਨਮਜਾਤ ਨੁਕਸ ਸ਼ਾਮਲ ਹਨ। ਅਗਲੇ ਸਵਾਲ ਗਰਭ ਅਵਸਥਾ ਅਤੇ ਜਣੇਪੇ ਦੌਰਾਨ ਮਾਂ ਦੀ ਸਿਹਤ ਨਾਲ ਸਬੰਧਤ ਹਨ। ਇਹ ਲੱਛਣ ਨਵਜੰਮੇ ਬੱਚੇ ਦੀ ਮੌਤ ਦਾ ਕਾਰਨ ਪਛਾਣਨ ਵਿੱਚ ਮਦਦਗਾਰ ਹੁੰਦੇ ਹਨ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਅਗਲੇ ਸਵਾਲਾਂ ਦੇ ਵਿਸ਼ੇ ਅਤੇ ਉਹਨਾਂ ਨੂੰ ਪੁੱਛਣ ਦਾ ਕਾਰਨ ਦੱਸੋ, ਅਤੇ ਫਿਰ ਅੱਗੇ ਵਧੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The mother having sugar (diabetes) can lead to the birth of large-sized babies, who have their own risks of neonatal death. Maternal sugar (diabetes) is also associated with various kinds of congenital defects, including congenital heart defects. The next questions relate to the mother's health during pregnancy and delivery. These symptoms are helpful in identifying the cause of death of the newborn baby. Explain to the respondent the topic of the next questions and the reason for asking them, and then proceed.</span>`
- **Clinical / Verbal Autopsy Rationale:** Register/glossary drift on `'respondent'`: uses formal Sanskritized `'ਉੱਤਰਦਾਤਾ'`/`'ਉੱਤਰਦਾਤਾਵਾਂ'` instead of form-wide plain Punjabi `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ'`/`'ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ'`. (BT note: Formal 'ਉੱਤਰਦਾਤਾ' used.)

### M367. `question / Id10411 / guidance_hint`
- **Item:** `question / Id10411 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Consumption of alcohol could be associated with liver disease, as well as in relation to mental health conditions associated with depression and suicide, and also associated with risk taking leading to road traffic accidents or interpersonal violence. While alcohol may be directly related to the specific event or circumstance leading to death, there could be an underlying risk associated with chronic or regular alcohol consumption. This question is intended to capture regular consumption at least once a week or more often. Note any specific details provided by the respondent in the narrative section of the questionnaire. This question is used by the automated analysis software. Because alcohol use is a sensitive issue, no further information about frequency or quantity of use is asked.</span>`
- **Previous Text:** `<span style="color:blue">ਸ਼ਰਾਬ ਪੀਣਾ ਜਿਗਰ (ਲੀਵਰ) ਦੀ ਬਿਮਾਰੀ ਦੇ ਨਾਲ-ਨਾਲ ਡਿਪ੍ਰੈਸ਼ਨ ਅਤੇ ਖ਼ੁਦਕੁਸ਼ੀ ਨਾਲ ਸੰਬੰਧਿਤ ਮਾਨਸਿਕ ਸਿਹਤ ਸਥਿਤੀਆਂ ਨਾਲ ਜੁੜਿਆ ਹੋ ਸਕਦਾ ਹੈ, ਅਤੇ ਅਜਿਹੇ ਖ਼ਤਰੇ ਮੁੱਲ ਲੈਣ ਨਾਲ ਵੀ ਜੁੜਿਆ ਹੋ ਸਕਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਨਾਲ ਸੜਕ ਹਾਦਸੇ ਜਾਂ ਆਪਸੀ ਹਿੰਸਾ ਹੁੰਦੀ ਹੈ। ਭਾਵੇਂ ਸ਼ਰਾਬ ਸਿੱਧੇ ਤੌਰ 'ਤੇ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣਨ ਵਾਲੀ ਕਿਸੇ ਖ਼ਾਸ ਘਟਨਾ ਜਾਂ ਹਾਲਾਤ ਨਾਲ ਜੁੜੀ ਹੋ ਸਕਦੀ ਹੈ, ਪਰ ਲੰਬੇ ਸਮੇਂ ਤੋਂ ਜਾਂ ਨਿਯਮਿਤ ਤੌਰ 'ਤੇ ਸ਼ਰਾਬ ਪੀਣ ਨਾਲ ਵੀ ਅੰਦਰੂਨੀ ਖ਼ਤਰਾ ਜੁੜਿਆ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਸਵਾਲ ਹਫ਼ਤੇ ਵਿੱਚ ਘੱਟੋ-ਘੱਟ ਇੱਕ ਵਾਰ ਜਾਂ ਇਸ ਤੋਂ ਵੱਧ ਵਾਰ ਨਿਯਮਿਤ ਤੌਰ 'ਤੇ ਪੀਣ ਬਾਰੇ ਪਤਾ ਲਗਾਉਣ ਲਈ ਹੈ। ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਵੇਰਵਾ ਵਾਲੇ ਭਾਗ ਵਿੱਚ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਵੱਲੋਂ ਦਿੱਤੇ ਗਏ ਕਿਸੇ ਵੀ ਖ਼ਾਸ ਵੇਰਵੇ ਨੂੰ ਨੋਟ ਕਰੋ। ਇਹ ਸਵਾਲ ਸਵੈਚਾਲਿਤ ਵਿਸ਼ਲੇਸ਼ਣ ਸਾਫ਼ਟਵੇਅਰ ਦੁਆਰਾ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਕਿਉਂਕਿ ਸ਼ਰਾਬ ਦੀ ਵਰਤੋਂ ਇੱਕ ਸੰਵੇਦਨਸ਼ੀਲ ਮੁੱਦਾ ਹੈ, ਇਸ ਲਈ ਵਰਤੋਂ ਦੀ ਬਾਰੰਬਾਰਤਾ ਜਾਂ ਮਾਤਰਾ ਬਾਰੇ ਕੋਈ ਹੋਰ ਜਾਣਕਾਰੀ ਨਹੀਂ ਪੁੱਛੀ ਜਾਂਦੀ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Drinking alcohol may be associated with liver (liver) disease as well as mental health conditions linked to depression and suicide, and may also be associated with risk-taking leading to road accidents or interpersonal violence. Although alcohol may be directly linked to a specific event or circumstance causing death, underlying risk may also be associated with long-term or regular alcohol drinking. This question is to find out about regular drinking at least once a week or more frequently. Note any specific detail given by the respondent in the narrative section of the questionnaire. This question is used by automated analysis software. Because alcohol use is a sensitive issue, no further information on frequency or quantity of use is asked.</span>`
- **Corrected Text:** `<span style="color:blue">ਸ਼ਰਾਬ ਪੀਣਾ ਜਿਗਰ (ਲੀਵਰ) ਦੀ ਬਿਮਾਰੀ ਦੇ ਨਾਲ-ਨਾਲ ਡਿਪ੍ਰੈਸ਼ਨ ਅਤੇ ਖ਼ੁਦਕੁਸ਼ੀ ਨਾਲ ਸੰਬੰਧਿਤ ਮਾਨਸਿਕ ਸਿਹਤ ਸਥਿਤੀਆਂ ਨਾਲ ਜੁੜਿਆ ਹੋ ਸਕਦਾ ਹੈ, ਅਤੇ ਅਜਿਹੇ ਖ਼ਤਰੇ ਮੁੱਲ ਲੈਣ ਨਾਲ ਵੀ ਜੁੜਿਆ ਹੋ ਸਕਦਾ ਹੈ ਜਿਨ੍ਹਾਂ ਨਾਲ ਸੜਕ ਹਾਦਸੇ ਜਾਂ ਆਪਸੀ ਹਿੰਸਾ ਹੁੰਦੀ ਹੈ। ਭਾਵੇਂ ਸ਼ਰਾਬ ਸਿੱਧੇ ਤੌਰ 'ਤੇ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣਨ ਵਾਲੀ ਕਿਸੇ ਖ਼ਾਸ ਘਟਨਾ ਜਾਂ ਹਾਲਾਤ ਨਾਲ ਜੁੜੀ ਹੋ ਸਕਦੀ ਹੈ, ਪਰ ਲੰਬੇ ਸਮੇਂ ਤੋਂ ਜਾਂ ਨਿਯਮਿਤ ਤੌਰ 'ਤੇ ਸ਼ਰਾਬ ਪੀਣ ਨਾਲ ਵੀ ਅੰਦਰੂਨੀ ਖ਼ਤਰਾ ਜੁੜਿਆ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਸਵਾਲ ਹਫ਼ਤੇ ਵਿੱਚ ਘੱਟੋ-ਘੱਟ ਇੱਕ ਵਾਰ ਜਾਂ ਇਸ ਤੋਂ ਵੱਧ ਵਾਰ ਨਿਯਮਿਤ ਤੌਰ 'ਤੇ ਪੀਣ ਬਾਰੇ ਪਤਾ ਲਗਾਉਣ ਲਈ ਹੈ। ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਵੇਰਵਾ ਵਾਲੇ ਭਾਗ ਵਿੱਚ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵੱਲੋਂ ਦਿੱਤੇ ਗਏ ਕਿਸੇ ਵੀ ਖ਼ਾਸ ਵੇਰਵੇ ਨੂੰ ਨੋਟ ਕਰੋ। ਇਹ ਸਵਾਲ ਸਵੈਚਾਲਿਤ ਵਿਸ਼ਲੇਸ਼ਣ ਸਾਫ਼ਟਵੇਅਰ ਦੁਆਰਾ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। ਕਿਉਂਕਿ ਸ਼ਰਾਬ ਦੀ ਵਰਤੋਂ ਇੱਕ ਸੰਵੇਦਨਸ਼ੀਲ ਮੁੱਦਾ ਹੈ, ਇਸ ਲਈ ਵਰਤੋਂ ਦੀ ਬਾਰੰਬਾਰਤਾ ਜਾਂ ਮਾਤਰਾ ਬਾਰੇ ਕੋਈ ਹੋਰ ਜਾਣਕਾਰੀ ਨਹੀਂ ਪੁੱਛੀ ਜਾਂਦੀ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Drinking alcohol can be associated with liver (liver) disease as well as mental health conditions related to depression and suicide, and can also be associated with taking risks that lead to road accidents or interpersonal violence. Although alcohol may be directly linked to a specific event or circumstance causing death, long-term or regular alcohol drinking can also carry an underlying/inherent risk. This question is to find out about drinking regularly at least once a week or more often. Note any specific details given by the respondent in the narrative/description section of the questionnaire. This question is used by automated analysis software. Because alcohol use is a sensitive issue, no further information is asked about the frequency or quantity of use.</span>`
- **Clinical / Verbal Autopsy Rationale:** Punjabi oblique-case grammar error before postposition: `'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਵੱਲੋਂ'` -> `'ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵੱਲੋਂ'`. (BT note: Minor grammar 'ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਵੱਲੋਂ' -> 'ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਵੱਲੋਂ'.)

### M368. `question / Id10413 / guidance_hint`
- **Item:** `question / Id10413 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The term “smoke” is used in this question to specifically capture kinds of tobacco that are smoked. Smoking tobacco is related to lung cancer, oral cancer, and chronic asthma, among others. This question does not aim to capture use or consumption of chewing tobacco. The series inquires about smoking tobacco about any period during life (i.e. not only the current status before death). If the response is "NO/DK/Ref", skip to Id10414.</span>`
- **Previous Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਵਿੱਚ "ਧੂੰਆਂ ਖਿੱਚਣ / ਪੀਣ" (ਸਮੋਕ) ਸ਼ਬਦ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਤੰਬਾਕੂ ਦੀਆਂ ਉਨ੍ਹਾਂ ਕਿਸਮਾਂ ਲਈ ਵਰਤਿਆ ਗਿਆ ਹੈ ਜੋ ਪੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ (ਜਿਵੇਂ ਬੀੜੀ ਜਾਂ ਸਿਗਰਟ)। ਤੰਬਾਕੂ ਪੀਣਾ ਫੇਫੜਿਆਂ ਦੇ ਕੈਂਸਰ, ਮੂੰਹ ਦੇ ਕੈਂਸਰ ਅਤੇ ਪੁਰਾਣੇ ਦਮੇ ਆਦਿ ਨਾਲ ਜੁੜਿਆ ਹੋਇਆ ਹੈ। ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਚਬਾਉਣ ਵਾਲੇ ਤੰਬਾਕੂ ਦੀ ਵਰਤੋਂ ਬਾਰੇ ਪੁੱਛਣਾ ਨਹੀਂ ਹੈ। ਇਹ ਪ੍ਰਸ਼ਨ-ਲੜੀ ਜੀਵਨ ਦੇ ਕਿਸੇ ਵੀ ਸਮੇਂ ਦੌਰਾਨ ਤੰਬਾਕੂ ਪੀਣ ਬਾਰੇ ਪੁੱਛਦੀ ਹੈ (ਭਾਵ ਸਿਰਫ਼ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਸਥਿਤੀ ਹੀ ਨਹੀਂ)। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10414 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In this question the term "inhaling smoke / smoking" (smoke) is used specifically for those forms of tobacco that are smoked (such as bidi or cigarette). Smoking tobacco is associated with lung cancer, oral cancer, chronic asthma, etc. The purpose of this question is not to ask about the use of chewing tobacco. This series of questions asks about smoking tobacco at any time in life (meaning not solely status prior to death). If the answer is "No/Don't know/Refused to answer", go to Id10414.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਵਿੱਚ "ਧੂੰਆਂ ਖਿੱਚਣ / ਪੀਣ" (ਸਮੋਕ) ਸ਼ਬਦ ਖ਼ਾਸ ਤੌਰ 'ਤੇ ਤੰਬਾਕੂ ਦੀਆਂ ਉਨ੍ਹਾਂ ਕਿਸਮਾਂ ਲਈ ਵਰਤਿਆ ਗਿਆ ਹੈ ਜੋ ਪੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ (ਜਿਵੇਂ ਬੀੜੀ ਜਾਂ ਸਿਗਰਟ)। ਤੰਬਾਕੂ ਪੀਣਾ ਫੇਫੜਿਆਂ ਦੇ ਕੈਂਸਰ, ਮੂੰਹ ਦੇ ਕੈਂਸਰ ਅਤੇ ਪੁਰਾਣੇ ਦਮੇ ਆਦਿ ਨਾਲ ਜੁੜਿਆ ਹੋਇਆ ਹੈ। ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਚਬਾਉਣ ਵਾਲੇ ਤੰਬਾਕੂ ਦੀ ਵਰਤੋਂ ਬਾਰੇ ਪੁੱਛਣਾ ਨਹੀਂ ਹੈ। ਇਹ ਪ੍ਰਸ਼ਨ-ਲੜੀ ਜੀਵਨ ਦੇ ਕਿਸੇ ਵੀ ਸਮੇਂ ਦੌਰਾਨ ਤੰਬਾਕੂ ਪੀਣ ਬਾਰੇ ਪੁੱਛਦੀ ਹੈ (ਭਾਵ ਸਿਰਫ਼ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਸਥਿਤੀ ਹੀ ਨਹੀਂ)। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10414 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In this question, the term "drawing smoke / smoking" (smoke) is used specifically for those types of tobacco that are smoked (such as bidi or cigarette). Smoking tobacco is associated with lung cancer, oral/mouth cancer, and chronic asthma, etc. The purpose of this question is not to ask about the use of chewing tobacco. This series of questions asks about smoking tobacco during any time in life (i.e., not just the status right before death). If the answer is "No/Don't know/Refused to answer", go to Id10414.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M369. `question / Id10414 / guidance_hint`
- **Item:** `question / Id10414 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The question aims to capture consumption of smokeless tobacco products in the form of chewing and/or sniffing. If the response is "NO/DK/Ref", skip to Id10418.</span>`
- **Previous Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਧੂੰਆਂ-ਰਹਿਤ ਤੰਬਾਕੂ ਉਤਪਾਦਾਂ ਦੀ ਚਬਾਉਣ ਅਤੇ/ਜਾਂ ਸੁੰਘਣ ਦੇ ਰੂਪ ਵਿੱਚ ਵਰਤੋਂ ਬਾਰੇ ਪਤਾ ਲਗਾਉਣਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10418 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The purpose of this question is to find out about the use of smokeless tobacco products in the form of chewing and/or sniffing. If the answer is "No/Don't know/Refused", go to Id10418.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਸ ਸਵਾਲ ਦਾ ਮਕਸਦ ਧੂੰਆਂ-ਰਹਿਤ ਤੰਬਾਕੂ ਉਤਪਾਦਾਂ ਦੀ ਚਬਾਉਣ ਅਤੇ/ਜਾਂ ਸੁੰਘਣ ਦੇ ਰੂਪ ਵਿੱਚ ਵਰਤੋਂ ਬਾਰੇ ਪਤਾ ਲਗਾਉਣਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10418 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The purpose of this question is to find out about the use of smokeless tobacco products in the form of chewing and/or sniffing [snuff]. If the answer is "No/Don't know/Refused to answer", go to Id10418.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M370. `question / Id10419 / guidance_hint`
- **Item:** `question / Id10419 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Oral rehydration salts are supplied as a packet of powder which is to be dissolved in water and given to individuals suffering from diarrhoea, particularly children. This is an effective remedy which is known to prevent death. This question only refers to packets supplied by health professionals, and not home-made solutions. This question is directed to assess the availability and access to health services.</span>`
- **Previous Text:** `<span style="color:blue">ਓਰਲ ਰੀਹਾਈਡ੍ਰੇਸ਼ਨ ਸਾਲਟਸ (ORS - ਪਾਣੀ ਦੀ ਕਮੀ ਪੂਰੀ ਕਰਨ ਵਾਲਾ ਘੋਲ) ਪਾਊਡਰ ਦੇ ਪੈਕੇਟ ਵਜੋਂ ਮਿਲਦੇ ਹਨ ਜਿਨ੍ਹਾਂ ਨੂੰ ਪਾਣੀ ਵਿੱਚ ਘੋਲ ਕੇ ਦਸਤ ਤੋਂ ਪੀੜਤ ਵਿਅਕਤੀਆਂ, ਖ਼ਾਸ ਕਰਕੇ ਬੱਚਿਆਂ ਨੂੰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ। ਇਹ ਇੱਕ ਅਸਰਦਾਰ ਉਪਾਅ ਹੈ ਜੋ ਮੌਤ ਨੂੰ ਰੋਕਣ ਲਈ ਜਾਣਿਆ ਜਾਂਦਾ ਹੈ। ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਸਿਹਤ ਪੇਸ਼ੇਵਰਾਂ ਦੁਆਰਾ ਦਿੱਤੇ ਗਏ ਪੈਕੇਟਾਂ ਨਾਲ ਸੰਬੰਧਿਤ ਹੈ, ਘਰ ਵਿੱਚ ਬਣਾਏ ਗਏ ਘੋਲਾਂ ਨਾਲ ਨਹੀਂ। ਇਹ ਸਵਾਲ ਸਿਹਤ ਸੇਵਾਵਾਂ ਦੀ ਉਪਲਬਧਤਾ ਅਤੇ ਪਹੁੰਚ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨ ਲਈ ਹੈ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Oral Rehydration Salts (ORS - solution replenishing water deficiency) come as powder packets that are dissolved in water and given to individuals suffering from diarrhoea, especially children. This is an effective measure known to prevent death. This question relates solely to packets provided by health professionals, not solutions prepared at home. This question is to assess availability and access to health services.</span>`
- **Corrected Text:** `<span style="color:blue">ਓ.ਆਰ.ਐੱਸ. (ਲੂਣ-ਖੰਡ ਵਾਲਾ ਘੋਲ — ਓਰਲ ਰੀਹਾਈਡ੍ਰੇਸ਼ਨ ਸਾਲਟਸ) ਪਾਊਡਰ ਦੇ ਪੈਕੇਟ ਵਜੋਂ ਮਿਲਦੇ ਹਨ ਜਿਨ੍ਹਾਂ ਨੂੰ ਪਾਣੀ ਵਿੱਚ ਘੋਲ ਕੇ ਦਸਤ ਤੋਂ ਪੀੜਤ ਵਿਅਕਤੀਆਂ, ਖ਼ਾਸ ਕਰਕੇ ਬੱਚਿਆਂ ਨੂੰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ। ਇਹ ਇੱਕ ਅਸਰਦਾਰ ਉਪਾਅ ਹੈ ਜੋ ਮੌਤ ਨੂੰ ਰੋਕਣ ਲਈ ਜਾਣਿਆ ਜਾਂਦਾ ਹੈ। ਇਹ ਸਵਾਲ ਸਿਰਫ਼ ਸਿਹਤ ਪੇਸ਼ੇਵਰਾਂ ਦੁਆਰਾ ਦਿੱਤੇ ਗਏ ਪੈਕੇਟਾਂ ਨਾਲ ਸੰਬੰਧਿਤ ਹੈ, ਘਰ ਵਿੱਚ ਬਣਾਏ ਗਏ ਘੋਲਾਂ ਨਾਲ ਨਹੀਂ। ਇਹ ਸਵਾਲ ਸਿਹਤ ਸੇਵਾਵਾਂ ਦੀ ਉਪਲਬਧਤਾ ਅਤੇ ਪਹੁੰਚ ਦਾ ਮੁਲਾਂਕਣ ਕਰਨ ਲਈ ਹੈ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">O.R.S. (salt-sugar solution — Oral Rehydration Salts) comes as powder packets that are dissolved in water and given to persons suffering from diarrhea, especially children. This is an effective measure known to prevent death. This question relates only to packets given by health professionals, not to solutions made at home. This question is to assess the availability and access of health services.</span>`
- **Clinical / Verbal Autopsy Rationale:** Say-It-Aloud ORS defect: retains raw Latin `'ORS'` instead of native Gurmukhi `'ਓ.ਆਰ.ਐੱਸ.'` + plain salt-sugar packet gloss. Retains raw English/Latin token(s) `ORS` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Latin 'ORS' retained in '(ORS - ਪਾਣੀ ਦੀ ਕਮੀ ਪੂਰੀ ਕਰਨ ਵਾਲਾ ਘੋਲ)' without native-script 'ਓ.ਆਰ.ਐੱਸ.' or salt-sugar gloss here.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M371. `question / Id10424 / guidance_hint`
- **Item:** `question / Id10424 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">ART drug therapy is given to patients with HIV. This therapy consists of pills for adults and often liquid suspensions (syrups) for children that are taken usually on a daily and a long term basis. This question may or may not be relevant, given the epidemiological profile of the country or region of the country where this questionnaire is being administered. Also, the patient’s relatives may not know these details. Explain the question carefully, and record the response accordingly.</span>`
- **Previous Text:** `<span style="color:blue">ਏ.ਆਰ.ਟੀ. (ART) ਦਵਾਈਆਂ ਦਾ ਇਲਾਜ ਐੱਚ.ਆਈ.ਵੀ. (HIV) ਦੇ ਮਰੀਜ਼ਾਂ ਨੂੰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ। ਇਸ ਇਲਾਜ ਵਿੱਚ ਵੱਡਿਆਂ ਲਈ ਗੋਲੀਆਂ ਅਤੇ ਬੱਚਿਆਂ ਲਈ ਅਕਸਰ ਪੀਣ ਵਾਲੀ ਦਵਾਈ (ਸੀਰਪ) ਹੁੰਦੀ ਹੈ ਜੋ ਆਮ ਤੌਰ 'ਤੇ ਰੋਜ਼ਾਨਾ ਅਤੇ ਲੰਬੇ ਸਮੇਂ ਲਈ ਲਈ ਜਾਂਦੀ ਹੈ। ਇਹ ਸਵਾਲ ਉਸ ਦੇਸ਼ ਜਾਂ ਖੇਤਰ ਦੇ ਬਿਮਾਰੀਆਂ ਸੰਬੰਧੀ ਹਾਲਾਤਾਂ ਅਨੁਸਾਰ ਢੁਕਵਾਂ ਹੋ ਵੀ ਸਕਦਾ ਹੈ ਅਤੇ ਨਹੀਂ ਵੀ, ਜਿੱਥੇ ਇਹ ਪ੍ਰਸ਼ਨਾਵਲੀ ਭਰੀ ਜਾ ਰਹੀ ਹੈ। ਨਾਲ ਹੀ, ਮਰੀਜ਼ ਦੇ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਇਹਨਾਂ ਵੇਰਵਿਆਂ ਬਾਰੇ ਸ਼ਾਇਦ ਜਾਣਕਾਰੀ ਨਾ ਹੋਵੇ। ਸਵਾਲ ਨੂੰ ਧਿਆਨ ਨਾਲ ਸਮਝਾਓ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">ART (ART) medication treatment is given to HIV (HIV) patients. This treatment consists of tablets for adults and often liquid medicine (syrup) for children, usually taken daily and over the long term. This question may or may not be relevant depending on the disease profile of the country or region where this questionnaire is being administered. Also, relatives of the patient might not be aware of these details. Explain the question carefully, and record the answer accordingly.</span>`
- **Corrected Text:** `<span style="color:blue">ਐੱਚ.ਆਈ.ਵੀ./ਏਡਜ਼ ਦੀਆਂ ਦਵਾਈਆਂ (ਏ.ਆਰ.ਟੀ.) ਦਾ ਇਲਾਜ ਐੱਚ.ਆਈ.ਵੀ. ਦੇ ਮਰੀਜ਼ਾਂ ਨੂੰ ਦਿੱਤਾ ਜਾਂਦਾ ਹੈ। ਇਸ ਇਲਾਜ ਵਿੱਚ ਵੱਡਿਆਂ ਲਈ ਗੋਲੀਆਂ ਅਤੇ ਬੱਚਿਆਂ ਲਈ ਅਕਸਰ ਪੀਣ ਵਾਲੀ ਦਵਾਈ (ਸੀਰਪ) ਹੁੰਦੀ ਹੈ ਜੋ ਆਮ ਤੌਰ 'ਤੇ ਰੋਜ਼ਾਨਾ ਅਤੇ ਲੰਬੇ ਸਮੇਂ ਲਈ ਲਈ ਜਾਂਦੀ ਹੈ। ਇਹ ਸਵਾਲ ਉਸ ਦੇਸ਼ ਜਾਂ ਖੇਤਰ ਦੇ ਬਿਮਾਰੀਆਂ ਸੰਬੰਧੀ ਹਾਲਾਤਾਂ ਅਨੁਸਾਰ ਢੁਕਵਾਂ ਹੋ ਵੀ ਸਕਦਾ ਹੈ ਅਤੇ ਨਹੀਂ ਵੀ, ਜਿੱਥੇ ਇਹ ਪ੍ਰਸ਼ਨਾਵਲੀ ਭਰੀ ਜਾ ਰਹੀ ਹੈ। ਨਾਲ ਹੀ, ਮਰੀਜ਼ ਦੇ ਰਿਸ਼ਤੇਦਾਰਾਂ ਨੂੰ ਇਹਨਾਂ ਵੇਰਵਿਆਂ ਬਾਰੇ ਸ਼ਾਇਦ ਜਾਣਕਾਰੀ ਨਾ ਹੋਵੇ। ਸਵਾਲ ਨੂੰ ਧਿਆਨ ਨਾਲ ਸਮਝਾਓ, ਅਤੇ ਉਸ ਅਨੁਸਾਰ ਜਵਾਬ ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Treatment with H.I.V./AIDS medicines (A.R.T.) is given to H.I.V. patients. This treatment consists of tablets/pills for adults and often liquid medicine (syrup) for children, which is usually taken daily and for a long time. This question may or may not be relevant depending on the disease situation [epidemiology] of the country or region where this questionnaire is being filled out. Also, the patient's relatives might not have information about these details. Explain the question carefully, and record the answer accordingly.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw Latin `'(ART)'` and `'(HIV)'` without expanding ART plainly in Gurmukhi. Retains raw English/Latin token(s) `ART, HIV` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Parenthetical Latin '(ART)' and '(HIV)' retained without full expansion of ART.)

### M372. `question / Id10435 / guidance_hint`
- **Item:** `question / Id10435 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If the response is "NO/DK/Ref", then skip to Id10446.</span>`
- **Previous Text:** `<span style="color:blue">ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ" ਹੈ, ਤਾਂ Id10446 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If the answer is "No/Don't know/Refused to answer", go to Id10446.</span>`
- **Corrected Text:** `<span style="color:blue">ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ/ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ Id10446 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If the answer is "No/Don't know/Refused to answer", go to Id10446.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M373. `question / Id10463 / guidance_hint`
- **Item:** `question / Id10463 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask if you can see the medical certificate of cause of death in order to record information about the cause of death. During country adaptation, countries should specify the specific name of the local civil registration authority that issues the Death Certificates; country adaptation should also indicate if there are other “certificates” such as the burial permit that this question may be confused with. Fill in the following questions only if you are shown the copy of the certificate. Do not fill in just based on oral statements. Record “NO” if medical information about the cause of death is not available. </span>`
- **Previous Text:** `<span style="color:blue">ਮੌਤ ਦਾ ਕਾਰਨ ਬਾਰੇ ਜਾਣਕਾਰੀ ਦਰਜ ਕਰਨ ਲਈ ਪੁੱਛੋ ਕਿ ਕੀ ਤੁਸੀਂ ਮੌਤ ਦਾ ਕਾਰਨ ਦੱਸਣ ਵਾਲਾ ਮੈਡੀਕਲ ਸਰਟੀਫਿਕੇਟ ਦੇਖ ਸਕਦੇ ਹੋ। ਦੇਸ਼ ਅਨੁਕੂਲਨ ਦੌਰਾਨ, ਦੇਸ਼ਾਂ ਨੂੰ ਉਸ ਸਥਾਨਕ ਸਿਵਲ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਅਥਾਰਟੀ ਦਾ ਖਾਸ ਨਾਮ ਦੱਸਣਾ ਚਾਹੀਦਾ ਹੈ ਜੋ ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਜਾਰੀ ਕਰਦੀ ਹੈ; ਦੇਸ਼ ਅਨੁਕੂਲਨ ਵਿੱਚ ਇਹ ਵੀ ਦਰਸਾਇਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ ਕਿ ਕੀ ਕੋਈ ਹੋਰ “ਸਰਟੀਫਿਕੇਟ” ਹਨ ਜਿਵੇਂ ਕਿ ਦਫ਼ਨਾਉਣ ਦੀ ਇਜਾਜ਼ਤ ਜਿਸ ਨਾਲ ਇਹ ਸਵਾਲ ਉਲਝਣ ਵਿੱਚ ਪੈ ਸਕਦਾ ਹੈ। ਹੇਠਾਂ ਦਿੱਤੇ ਸਵਾਲ ਤਾਂ ਹੀ ਭਰੋ ਜੇਕਰ ਤੁਹਾਨੂੰ ਸਰਟੀਫਿਕੇਟ ਦੀ ਕਾਪੀ ਦਿਖਾਈ ਜਾਵੇ। ਸਿਰਫ਼ ਜ਼ੁਬਾਨੀ ਬਿਆਨਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਨਾ ਭਰੋ। ਜੇਕਰ ਮੌਤ ਦਾ ਕਾਰਨ ਬਾਰੇ ਡਾਕਟਰੀ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਤਾਂ “ਨਹੀਂ” ਦਰਜ ਕਰੋ। </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether you may see the medical certificate of cause of death to record information about the cause of death. During country adaptation, countries should specify the exact name of the local civil registration authority that issues the death certificate; country adaptation should also indicate whether there are any other “certificates” such as a burial permit with which this question might be confused. Fill in the questions below only if a copy of the certificate is shown to you. Do not fill based solely on verbal statements. If medical information about the cause of death is unavailable enter “No”. </span>`
- **Corrected Text:** `<span style="color:blue">ਮੌਤ ਦੇ ਕਾਰਨ ਬਾਰੇ ਜਾਣਕਾਰੀ ਦਰਜ ਕਰਨ ਲਈ ਪੁੱਛੋ ਕਿ ਕੀ ਤੁਸੀਂ ਮੌਤ ਦਾ ਕਾਰਨ ਦੱਸਣ ਵਾਲਾ ਮੈਡੀਕਲ ਸਰਟੀਫਿਕੇਟ ਦੇਖ ਸਕਦੇ ਹੋ। ਦੇਸ਼ ਅਨੁਕੂਲਨ ਦੌਰਾਨ, ਦੇਸ਼ਾਂ ਨੂੰ ਉਸ ਸਥਾਨਕ ਸਿਵਲ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਅਥਾਰਟੀ ਦਾ ਖਾਸ ਨਾਮ ਦੱਸਣਾ ਚਾਹੀਦਾ ਹੈ ਜੋ ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਜਾਰੀ ਕਰਦੀ ਹੈ; ਦੇਸ਼ ਅਨੁਕੂਲਨ ਵਿੱਚ ਇਹ ਵੀ ਦਰਸਾਇਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ ਕਿ ਕੀ ਕੋਈ ਹੋਰ “ਸਰਟੀਫਿਕੇਟ” ਹਨ ਜਿਵੇਂ ਕਿ ਦਫ਼ਨਾਉਣ ਦੀ ਇਜਾਜ਼ਤ ਜਿਸ ਨਾਲ ਇਹ ਸਵਾਲ ਉਲਝਣ ਵਿੱਚ ਪੈ ਸਕਦਾ ਹੈ। ਹੇਠਾਂ ਦਿੱਤੇ ਸਵਾਲ ਤਾਂ ਹੀ ਭਰੋ ਜੇਕਰ ਤੁਹਾਨੂੰ ਸਰਟੀਫਿਕੇਟ ਦੀ ਕਾਪੀ ਦਿਖਾਈ ਜਾਵੇ। ਸਿਰਫ਼ ਜ਼ੁਬਾਨੀ ਬਿਆਨਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਨਾ ਭਰੋ। ਜੇਕਰ ਮੌਤ ਦੇ ਕਾਰਨ ਬਾਰੇ ਡਾਕਟਰੀ ਜਾਣਕਾਰੀ ਉਪਲਬਧ ਨਹੀਂ ਹੈ ਤਾਂ “ਨਹੀਂ” ਦਰਜ ਕਰੋ। </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">To record information about the cause of death, ask whether you can see the medical certificate stating the cause of death. During country adaptation, countries should specify the exact name of the local civil registration authority that issues the death certificate; country adaptation should also indicate whether there are any other “certificates” such as a burial permit with which this question could be confused. Fill out the questions below only if you are shown a copy of the certificate. Do not fill out based solely on verbal statements. If medical information about the cause of death is not available, record “No”. </span>`
- **Clinical / Verbal Autopsy Rationale:** Punjabi oblique-case grammar error before postposition: `'ਮੌਤ ਦਾ ਕਾਰਨ ਬਾਰੇ'` -> `'ਮੌਤ ਦੇ ਕਾਰਨ ਬਾਰੇ'`.

### M374. `question / Id10464 / guidance_hint`
- **Item:** `question / Id10464 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This section aims to collect information from the international standard medical certificate of cause of death. This level of detail may or may not be present in the death certificate issued to the family. If this detail is not present, fill in “-” for Id10464–Id10473. Copy the cause of death from the first line of the death certificate. There should always be a cause recorded here. If a duration for which that cause was experienced is also recorded in the column beside the cause, enter that in Id10465.</span>`
- **Previous Text:** `<span style="color:blue">ਇਸ ਭਾਗ ਦਾ ਉਦੇਸ਼ ਮੌਤ ਦਾ ਕਾਰਨ ਦੱਸਣ ਵਾਲੇ ਅੰਤਰਰਾਸ਼ਟਰੀ ਮਿਆਰੀ ਮੈਡੀਕਲ ਸਰਟੀਫਿਕੇਟ ਤੋਂ ਜਾਣਕਾਰੀ ਇਕੱਠੀ ਕਰਨਾ ਹੈ। ਇਹ ਵੇਰਵਾ ਪਰਿਵਾਰ ਨੂੰ ਜਾਰੀ ਕੀਤੇ ਗਏ ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ ਮੌਜੂਦ ਹੋ ਵੀ ਸਕਦਾ ਹੈ ਅਤੇ ਨਹੀਂ ਵੀ। ਜੇਕਰ ਇਹ ਵੇਰਵਾ ਮੌਜੂਦ ਨਹੀਂ ਹੈ, ਤਾਂ Id10464–Id10473 ਲਈ “-” ਭਰੋ। ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਦੀ ਪਹਿਲੀ ਲਾਈਨ ਤੋਂ ਮੌਤ ਦਾ ਕਾਰਨ ਨਕਲ ਕਰਕੇ ਲਿਖੋ। ਇੱਥੇ ਹਮੇਸ਼ਾ ਇੱਕ ਕਾਰਨ ਦਰਜ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਜੇਕਰ ਕਾਰਨ ਦੇ ਨਾਲ ਵਾਲੇ ਕਾਲਮ ਵਿੱਚ ਉਹ ਸਮਾਂ (ਮਿਆਦ) ਵੀ ਦਰਜ ਹੈ ਜਿੰਨੇ ਸਮੇਂ ਲਈ ਉਹ ਕਾਰਨ ਰਿਹਾ ਸੀ, ਤਾਂ ਉਸਨੂੰ Id10465 ਵਿੱਚ ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The purpose of this section is to collect information from the international standard medical certificate of cause of death. This detail may or may not be present on the death certificate issued to the family. If this detail is absent, fill in “-” for Id10464–Id10473. Copy and write the cause of death from the first line of the death certificate. One cause should always be recorded here. If the duration (period) for how long that cause lasted is also recorded in the column next to the cause, enter it in Id10465.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਸ ਭਾਗ ਦਾ ਉਦੇਸ਼ ਮੌਤ ਦਾ ਕਾਰਨ ਦੱਸਣ ਵਾਲੇ ਅੰਤਰਰਾਸ਼ਟਰੀ ਮਿਆਰੀ ਮੈਡੀਕਲ ਸਰਟੀਫਿਕੇਟ ਤੋਂ ਜਾਣਕਾਰੀ ਇਕੱਠੀ ਕਰਨਾ ਹੈ। ਇਹ ਵੇਰਵਾ ਪਰਿਵਾਰ ਨੂੰ ਜਾਰੀ ਕੀਤੇ ਗਏ ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ ਮੌਜੂਦ ਹੋ ਵੀ ਸਕਦਾ ਹੈ ਅਤੇ ਨਹੀਂ ਵੀ। ਜੇਕਰ ਇਹ ਵੇਰਵਾ ਮੌਜੂਦ ਨਹੀਂ ਹੈ, ਤਾਂ Id10464–Id10473 ਲਈ “-” ਭਰੋ। ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਦੀ ਪਹਿਲੀ ਲਾਈਨ ਤੋਂ ਮੌਤ ਦਾ ਕਾਰਨ ਨਕਲ ਕਰਕੇ ਲਿਖੋ। ਇੱਥੇ ਹਮੇਸ਼ਾ ਇੱਕ ਕਾਰਨ ਦਰਜ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਜੇਕਰ ਕਾਰਨ ਦੇ ਨਾਲ ਵਾਲੇ ਕਾਲਮ ਵਿੱਚ ਉਹ ਸਮਾਂ (ਮਿਆਦ) ਵੀ ਦਰਜ ਹੈ ਜਿੰਨੇ ਸਮੇਂ ਲਈ ਉਹ ਕਾਰਨ ਰਿਹਾ ਸੀ, ਤਾਂ ਉਸਨੂੰ Id10465 ਵਿੱਚ ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The purpose of this section is to collect information from the international standard medical certificate of cause of death. This detail may or may not be present in the death certificate issued to the family. If this detail is not present, fill in “-” for Id10464–Id10473. Copy and write the cause of death from the first line of the death certificate. A cause should always be recorded here. If the column next to the cause also records the time (duration) for how long that cause had lasted, record that in Id10465.</span>`
- **Clinical / Verbal Autopsy Rationale:** Punjabi oblique-case grammar error before postposition: `'ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ/ਦੀ'` -> `'ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ/ਦੀ'`. (BT note: Minor grammar 'ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ/ਦੀ' -> 'ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ/ਦੀ'.)

### M375. `question / Id10465 / guidance_hint`
- **Item:** `question / Id10465 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This section aims to collect information from the international standard medical certificate of cause of death. This level of detail may or may not be present in the death certificate issued to the family. If this detail is not present, fill in “-” for Id10464–Id10473. Copy the cause of death from the first line of the death certificate. There should always be a cause recorded here. If a duration for which that cause was experienced is also recorded in the column beside the cause, enter that in Id10465.</span>`
- **Previous Text:** `<span style="color:blue">ਇਸ ਭਾਗ ਦਾ ਉਦੇਸ਼ ਮੌਤ ਦਾ ਕਾਰਨ ਦੱਸਣ ਵਾਲੇ ਅੰਤਰਰਾਸ਼ਟਰੀ ਮਿਆਰੀ ਮੈਡੀਕਲ ਸਰਟੀਫਿਕੇਟ ਤੋਂ ਜਾਣਕਾਰੀ ਇਕੱਠੀ ਕਰਨਾ ਹੈ। ਇਹ ਵੇਰਵਾ ਪਰਿਵਾਰ ਨੂੰ ਜਾਰੀ ਕੀਤੇ ਗਏ ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ ਮੌਜੂਦ ਹੋ ਵੀ ਸਕਦਾ ਹੈ ਅਤੇ ਨਹੀਂ ਵੀ। ਜੇਕਰ ਇਹ ਵੇਰਵਾ ਮੌਜੂਦ ਨਹੀਂ ਹੈ, ਤਾਂ Id10464–Id10473 ਲਈ “-” ਭਰੋ। ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਦੀ ਪਹਿਲੀ ਲਾਈਨ ਤੋਂ ਮੌਤ ਦਾ ਕਾਰਨ ਨਕਲ ਕਰਕੇ ਲਿਖੋ। ਇੱਥੇ ਹਮੇਸ਼ਾ ਇੱਕ ਕਾਰਨ ਦਰਜ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਜੇਕਰ ਕਾਰਨ ਦੇ ਨਾਲ ਵਾਲੇ ਕਾਲਮ ਵਿੱਚ ਉਹ ਸਮਾਂ (ਮਿਆਦ) ਵੀ ਦਰਜ ਹੈ ਜਿੰਨੇ ਸਮੇਂ ਲਈ ਉਹ ਕਾਰਨ ਰਿਹਾ ਸੀ, ਤਾਂ ਉਸਨੂੰ Id10465 ਵਿੱਚ ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The purpose of this section is to collect information from the international standard medical certificate of cause of death. This detail may or may not be present on the death certificate issued to the family. If this detail is absent, fill in “-” for Id10464–Id10473. Copy and write the cause of death from the first line of the death certificate. One cause should always be recorded here. If the duration (period) for how long that cause lasted is also recorded in the column next to the cause, enter it in Id10465.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਸ ਭਾਗ ਦਾ ਉਦੇਸ਼ ਮੌਤ ਦਾ ਕਾਰਨ ਦੱਸਣ ਵਾਲੇ ਅੰਤਰਰਾਸ਼ਟਰੀ ਮਿਆਰੀ ਮੈਡੀਕਲ ਸਰਟੀਫਿਕੇਟ ਤੋਂ ਜਾਣਕਾਰੀ ਇਕੱਠੀ ਕਰਨਾ ਹੈ। ਇਹ ਵੇਰਵਾ ਪਰਿਵਾਰ ਨੂੰ ਜਾਰੀ ਕੀਤੇ ਗਏ ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ ਮੌਜੂਦ ਹੋ ਵੀ ਸਕਦਾ ਹੈ ਅਤੇ ਨਹੀਂ ਵੀ। ਜੇਕਰ ਇਹ ਵੇਰਵਾ ਮੌਜੂਦ ਨਹੀਂ ਹੈ, ਤਾਂ Id10464–Id10473 ਲਈ “-” ਭਰੋ। ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਦੀ ਪਹਿਲੀ ਲਾਈਨ ਤੋਂ ਮੌਤ ਦਾ ਕਾਰਨ ਨਕਲ ਕਰਕੇ ਲਿਖੋ। ਇੱਥੇ ਹਮੇਸ਼ਾ ਇੱਕ ਕਾਰਨ ਦਰਜ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਜੇਕਰ ਕਾਰਨ ਦੇ ਨਾਲ ਵਾਲੇ ਕਾਲਮ ਵਿੱਚ ਉਹ ਸਮਾਂ (ਮਿਆਦ) ਵੀ ਦਰਜ ਹੈ ਜਿੰਨੇ ਸਮੇਂ ਲਈ ਉਹ ਕਾਰਨ ਰਿਹਾ ਸੀ, ਤਾਂ ਉਸਨੂੰ Id10465 ਵਿੱਚ ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The purpose of this section is to collect information from the international standard medical certificate of cause of death. This detail may or may not be present in the death certificate issued to the family. If this detail is not present, fill in “-” for Id10464–Id10473. Copy and write the cause of death from the first line of the death certificate. A cause should always be recorded here. If the column next to the cause also records the time (duration) for how long that cause had lasted, record that in Id10465.</span>`
- **Clinical / Verbal Autopsy Rationale:** Punjabi oblique-case grammar error before postposition: `'ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ/ਦੀ'` -> `'ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ/ਦੀ'`. (BT note: Minor grammar 'ਮੌਤ ਦਾ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ/ਦੀ' -> 'ਮੌਤ ਦੇ ਸਰਟੀਫਿਕੇਟ ਵਿੱਚ/ਦੀ'.)

### M376. `question / Id10482 / guidance_hint`
- **Item:** `question / Id10482 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have COVID-19. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਕੋਵਿਡ-19 (COVID-19) ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਿਰ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਜਾਂਚ ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever confirmed to have COVID-19 (COVID-19). Remind the respondent that we are asking about diagnosis made by a doctor, health worker, or other health specialist during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਕਦੇ ਕੋਵਿਡ-19 ਹੋਣ ਦੀ ਪੁਸ਼ਟੀ ਹੋਈ ਸੀ। ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਯਾਦ ਦਿਵਾਓ ਕਿ ਅਸੀਂ ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿਸੇ ਡਾਕਟਰ, ਸਿਹਤ ਕਰਮਚਾਰੀ, ਜਾਂ ਹੋਰ ਸਿਹਤ ਮਾਹਰ ਵੱਲੋਂ ਕੀਤੀ ਗਈ ਜਾਂਚ (ਡਾਇਗਨੋਸਿਸ) ਬਾਰੇ ਪੁੱਛ ਰਹੇ ਹਾਂ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever confirmed to have COVID-19. Remind the respondent that we are asking about an examination/diagnosis (diagnosis) made by a doctor, health worker, or other health specialist/professional during or before the final illness.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ'` ('during the final illness' ONLY), omitting `'ਜਾਂ ਉਸ ਤੋਂ ਪਹਿਲਾਂ'` ('or earlier'). Retains raw English/Latin token(s) `COVID-19` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Parenthetical '(COVID-19)' retained; reminder restricts to 'ਆਖ਼ਰੀ ਬਿਮਾਰੀ ਦੌਰਾਨ' without 'or earlier'.)

### M377. `question / Id10483 / guidance_hint`
- **Item:** `question / Id10483 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a COVID-19 test (nasal/throat swab or dipstick; viral rapid tests or laboratory tests) was done during the illness that led to death. Note that rapid tests are performed or interpreted by a health professional at a health facility. Laboratory tests include RT-PCR and other types of nucleic acid amplification tests (NAATS). If the response to this question is "NO", skip to Id10130.</span>`
- **Previous Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕੋਵਿਡ-19 ਦਾ ਟੈਸਟ (ਨੱਕ/ਗਲੇ ਦਾ ਸਵੈਬ ਜਾਂ ਡਿੱਪਸਟਿੱਕ; ਵਾਇਰਲ ਰੈਪਿਡ ਟੈਸਟ ਜਾਂ ਲੈਬਾਰਟਰੀ ਟੈਸਟ) ਕੀਤਾ ਗਿਆ ਸੀ। ਧਿਆਨ ਦਿਓ ਕਿ ਰੈਪਿਡ ਟੈਸਟ ਸਿਹਤ ਕੇਂਦਰ ਵਿਖੇ ਕਿਸੇ ਸਿਹਤ ਮਾਹਿਰ ਦੁਆਰਾ ਕੀਤੇ ਜਾਂ ਜਾਂਚੇ ਜਾਂਦੇ ਹਨ। ਲੈਬਾਰਟਰੀ ਟੈਸਟਾਂ ਵਿੱਚ ਆਰ.ਟੀ.-ਪੀ.ਸੀ.ਆਰ. (RT-PCR) ਅਤੇ ਹੋਰ ਕਿਸਮ ਦੇ ਨਿਊਕਲੀਇਕ ਐਸਿਡ ਐਂਪਲੀਫਿਕੇਸ਼ਨ ਟੈਸਟ (NAATS) ਸ਼ਾਮਲ ਹਨ। ਜੇਕਰ ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ Id10130 'ਤੇ ਜਾਓ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a COVID-19 test (nose/throat swab or dipstick; viral rapid test or laboratory test) was performed during the illness that caused death. Note that rapid tests are performed or checked by a health specialist at a health facility. Laboratory tests include RT-PCR (RT-PCR) and other types of nucleic acid amplification tests (NAATS). If the answer to this question is "No", go to Id10130.</span>`
- **Corrected Text:** `<span style="color:blue">ਪੁੱਛੋ ਕਿ ਕੀ ਮੌਤ ਦਾ ਕਾਰਨ ਬਣੀ ਬਿਮਾਰੀ ਦੌਰਾਨ ਕੋਵਿਡ-19 ਦਾ ਟੈਸਟ (ਨੱਕ/ਗਲੇ ਦਾ ਸਵੈਬ ਜਾਂ ਡਿੱਪਸਟਿੱਕ; ਵਾਇਰਲ ਰੈਪਿਡ ਟੈਸਟ ਜਾਂ ਲੈਬਾਰਟਰੀ ਟੈਸਟ) ਕੀਤਾ ਗਿਆ ਸੀ। ਧਿਆਨ ਦਿਓ ਕਿ ਰੈਪਿਡ ਟੈਸਟ ਸਿਹਤ ਕੇਂਦਰ ਵਿਖੇ ਕਿਸੇ ਸਿਹਤ ਮਾਹਿਰ ਦੁਆਰਾ ਕੀਤੇ ਜਾਂ ਜਾਂਚੇ ਜਾਂਦੇ ਹਨ। ਲੈਬਾਰਟਰੀ ਟੈਸਟਾਂ ਵਿੱਚ ਆਰ.ਟੀ.-ਪੀ.ਸੀ.ਆਰ. ਅਤੇ ਹੋਰ ਕਿਸਮ ਦੇ ਨਿਊਕਲੀਇਕ ਐਸਿਡ ਐਂਪਲੀਫਿਕੇਸ਼ਨ ਟੈਸਟ (ਐੱਨ.ਏ.ਏ.ਟੀ.ਐੱਸ.) ਸ਼ਾਮਲ ਹਨ। ਜੇਕਰ ਇਸ ਸਵਾਲ ਦਾ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ Id10130 'ਤੇ ਜਾਓ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a COVID-19 test (nasal/throat swab or dipstick; viral rapid test or laboratory test) was performed during the illness that caused death. Note that rapid tests are performed or checked by a health specialist/professional at a health center/facility. Laboratory tests include RT-PCR and other types of nucleic acid amplification tests (NAATs). If the answer to this question is "No", go to Id10130.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `RT-PCR, NAATS` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script.

### M378. `question / comment / guidance_hint`
- **Item:** `question / comment / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Record any additional details about the interviewer here.</span>`
- **Previous Text:** `<span style="color:blue">ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਬਾਰੇ ਕੋਈ ਵੀ ਵਾਧੂ ਵੇਰਵੇ ਇੱਥੇ ਦਰਜ ਕਰੋ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter any additional details about the interviewer here.</span>`
- **Corrected Text:** `<span style="color:blue">ਇੰਟਰਵਿਊ ਬਾਰੇ ਕੋਈ ਵੀ ਵਾਧੂ ਵੇਰਵਾ ਇੱਥੇ ਦਰਜ ਕਰੋ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record any additional detail about the interview here.</span>`
- **Clinical / Verbal Autopsy Rationale:** Interviewer role inversion (copied WHO EN `'about the interviewer'`): `'ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਬਾਰੇ ਕੋਈ ਵੀ ਵਾਧੂ ਵੇਰਵੇ'` instructs recording details ABOUT the interviewer instead of BY the interviewer about the interview (`'ਇੰਟਰਵਿਊ ਬਾਰੇ ਕੋਈ ਵੀ ਵਾਧੂ ਵੇਰਵੇ'`). (BT note: WARNING: Semantic error! 'ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਬਾਰੇ' means 'about the interviewer' (instead of 'about the interview' = 'ਇੰਟਰਵਿਊ ਬਾਰੇ').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M379. `question / id10120_unit / guidance_hint`
- **Item:** `question / id10120_unit / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Select the best unit according to the response – days, months, or years. If less than 24 hours, select days and enter “0”. If the response was greater than 30 days, ask the respondent to report in either months or years. If the response was greater than 11 months, ask the respondent to report in years. A valid response is less than the child’s age at death. If the respondent can’t recall exactly the duration of illness, prompt and record according to what is medically relevant to capture:</span>
<span style="color:blue">● if the deceased was ill for less than 3 weeks - interviewer to enter 14 days;</span>
<span style="color:blue">● if the deceased was ill for more than 3 weeks - interviewer to enter 1 month.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ਜਵਾਬ ਦੇ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਇਕਾਈ ਚੁਣੋ - ਦਿਨ, ਮਹੀਨੇ, ਜਾਂ ਸਾਲ। ਜੇਕਰ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੈ, ਤਾਂ ਦਿਨ ਚੁਣੋ ਅਤੇ “0” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਮਹੀਨਿਆਂ ਜਾਂ ਸਾਲਾਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ। ਜੇਕਰ ਜਵਾਬ 11 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਾਲਾਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ। ਇੱਕ ਵੈਧ ਜਵਾਬ ਬੱਚੇ ਦੀ ਮੌਤ ਵੇਲੇ ਉਮਰ ਤੋਂ ਘੱਟ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਬਿਮਾਰੀ ਦਾ ਠੀਕ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਆ ਰਿਹਾ ਹੈ, ਤਾਂ ਪੁੱਛੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਜੋ ਢੁਕਵਾਂ ਹੈ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ:</span>
<span style="color:blue">● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ 3 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਬਿਮਾਰ ਸੀ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 14 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ 3 ਹਫ਼ਤਿਆਂ ਤੋਂ ਵੱਧ ਸਮੇਂ ਲਈ ਬਿਮਾਰ ਸੀ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 1 ਮਹੀਨਾ ਦਰਜ ਕਰੇ।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the most appropriate unit according to the answer - days, months, or years. If less than 24 hours, select days and enter “0”. If the answer was more than 30 days, ask the respondent to state in months or years. If the answer was more than 11 months, ask the respondent to state in years. A valid answer is less than the child's age at death. If the respondent cannot recall the exact duration of illness, probe and record according to what is medically appropriate:</span>
<span style="color:blue">● If the deceased person was ill for less than 3 weeks - interviewer should enter 14 days;</span>
<span style="color:blue">● If the deceased person was ill for more than 3 weeks - interviewer should enter 1 month.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ਜਵਾਬ ਦੇ ਅਨੁਸਾਰ ਸਭ ਤੋਂ ਢੁਕਵੀਂ ਇਕਾਈ ਚੁਣੋ - ਦਿਨ, ਮਹੀਨੇ, ਜਾਂ ਸਾਲ। ਜੇਕਰ 24 ਘੰਟਿਆਂ ਤੋਂ ਘੱਟ ਹੈ, ਤਾਂ ਦਿਨ ਚੁਣੋ ਅਤੇ “0” ਦਰਜ ਕਰੋ। ਜੇਕਰ ਜਵਾਬ 30 ਦਿਨਾਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਮਹੀਨਿਆਂ ਜਾਂ ਸਾਲਾਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ। ਜੇਕਰ ਜਵਾਬ 11 ਮਹੀਨਿਆਂ ਤੋਂ ਵੱਧ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਸਾਲਾਂ ਵਿੱਚ ਦੱਸਣ ਲਈ ਕਹੋ। ਇੱਕ ਵੈਧ ਜਵਾਬ ਬੱਚੇ ਦੀ ਮੌਤ ਵੇਲੇ ਉਮਰ ਤੋਂ ਘੱਟ ਹੁੰਦਾ ਹੈ। ਜੇਕਰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਨੂੰ ਬਿਮਾਰੀ ਦਾ ਠੀਕ ਸਮਾਂ ਯਾਦ ਨਹੀਂ ਆ ਰਿਹਾ ਹੈ, ਤਾਂ ਪੁੱਛੋ ਅਤੇ ਡਾਕਟਰੀ ਤੌਰ 'ਤੇ ਜੋ ਢੁਕਵਾਂ ਹੈ ਉਸ ਅਨੁਸਾਰ ਦਰਜ ਕਰੋ:</span>
<span style="color:blue">● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ 3 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ ਸਮੇਂ ਲਈ ਬਿਮਾਰ ਸੀ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 14 ਦਿਨ ਦਰਜ ਕਰੇ;</span>
<span style="color:blue">● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਘੱਟੋ-ਘੱਟ 3 ਹਫ਼ਤੇ ਦੇ ਸਮੇਂ ਲਈ ਬਿਮਾਰ ਸੀ - ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲਾ 1 ਮਹੀਨਾ ਦਰਜ ਕਰੇ।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the most appropriate unit according to the answer - days, months, or years. If less than 24 hours, select days and record “0”. If the answer was more than 30 days, ask the respondent to state it in months or years. If the answer was more than 11 months, ask the respondent to state it in years. A valid answer is less than the child's age at the time of death. If the respondent cannot recall the exact duration of the illness, ask and record according to what is medically appropriate:</span>
<span style="color:blue">● If the deceased person was ill for less than 3 weeks - the interviewer should record 14 days;</span>
<span style="color:blue">● If the deceased person was ill for a duration of at least 3 weeks - the interviewer should record 1 month.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'3 ਹਫ਼ਤਿਆਂ ਤੋਂ ਘੱਟ'` (<3 weeks) vs `'ਤਿੰਨ/3 ਹਫ਼ਤਿਆਂ ਤੋਂ ਵੱਧ'` (>3 weeks), leaving exact 3 weeks orphaned; align upper branch to `'ਘੱਟੋ-ਘੱਟ 3 ਹਫ਼ਤੇ'` (>=3 weeks). (BT note: Check comparators: 'ਉਮਰ ਤੋਂ ਘੱਟ ਹੁੰਦਾ ਹੈ' (< age at death) and '3 ਹਫ਼ਤਿਆਂ ਤੋਂ ਵੱਧ' (> 3 weeks vs >= 3 weeks).)

### M380. `question / injuries_accidents_yes / guidance_hint`
- **Item:** `question / injuries_accidents_yes / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This is an opening question to check whether the death was associated with any injury or accident. If the response is “YES”, proceed with the following questions. These questions are generally straightforward and readily understood, with little potential for error in the response, except in the case of stigma or apprehension of involvement with police or other administration.If the answer is "NO", then skip to Id10351. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. </span>`
- **Previous Text:** `<span style="color:blue">ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਇਹ ਇੱਕ ਸ਼ੁਰੂਆਤੀ ਸਵਾਲ ਹੈ ਕਿ ਕੀ ਮੌਤ ਕਿਸੇ ਸੱਟ ਜਾਂ ਹਾਦਸੇ ਨਾਲ ਸੰਬੰਧਿਤ ਸੀ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲਾਂ ਨਾਲ ਅੱਗੇ ਵਧੋ। ਇਹ ਸਵਾਲ ਆਮ ਤੌਰ 'ਤੇ ਸਿੱਧੇ ਅਤੇ ਆਸਾਨੀ ਨਾਲ ਸਮਝ ਆਉਣ ਵਾਲੇ ਹੁੰਦੇ ਹਨ, ਜਿਨ੍ਹਾਂ ਦੇ ਜਵਾਬ ਵਿੱਚ ਗਲਤੀ ਦੀ ਸੰਭਾਵਨਾ ਬਹੁਤ ਘੱਟ ਹੁੰਦੀ ਹੈ, ਸਿਵਾਏ ਸਮਾਜਿਕ ਬਦਨਾਮੀ ਜਾਂ ਪੁਲਿਸ ਜਾਂ ਹੋਰ ਪ੍ਰਸ਼ਾਸਨ ਨਾਲ ਉਲਝਣ ਦੇ ਡਰ ਦੇ ਮਾਮਲੇ ਵਿੱਚ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ Id10351 'ਤੇ ਜਾਓ। ਹਾਲਾਂਕਿ, ਜੇਕਰ ਜਵਾਬ "ਪਤਾ ਨਹੀਂ/ਇਨਕਾਰ" ਹੈ, ਤਾਂ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਨੂੰ ਹੋਰ ਪੁੱਛਗਿੱਛ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ ਅਤੇ ਅਗਲੇ ਸਵਾਲ ਜਾਰੀ ਰੱਖਣੇ ਚਾਹੀਦੇ ਹਨ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This is an initial question to find out whether the death was associated with any injury or accident. If the answer is "Yes", proceed with the subsequent questions. These questions are generally straightforward and easily understood, with very little chance of error in the answer, except in cases of fear of social stigma or entanglement with police or other administration/authorities. If the answer is "No", go to Id10351. However, if the answer is "Don't know/Refused", the interviewer should probe further and continue the subsequent questions.</span>`
- **Corrected Text:** `<span style="color:blue">ਇਹ ਪਤਾ ਲਗਾਉਣ ਲਈ ਇਹ ਇੱਕ ਸ਼ੁਰੂਆਤੀ ਸਵਾਲ ਹੈ ਕਿ ਕੀ ਮੌਤ ਕਿਸੇ ਸੱਟ ਜਾਂ ਹਾਦਸੇ ਨਾਲ ਸੰਬੰਧਿਤ ਸੀ। ਜੇਕਰ ਜਵਾਬ "ਹਾਂ" ਹੈ, ਤਾਂ ਅਗਲੇ ਸਵਾਲਾਂ ਨਾਲ ਅੱਗੇ ਵਧੋ। ਇਹ ਸਵਾਲ ਆਮ ਤੌਰ 'ਤੇ ਸਿੱਧੇ ਅਤੇ ਆਸਾਨੀ ਨਾਲ ਸਮਝ ਆਉਣ ਵਾਲੇ ਹੁੰਦੇ ਹਨ, ਜਿਨ੍ਹਾਂ ਦੇ ਜਵਾਬ ਵਿੱਚ ਗਲਤੀ ਦੀ ਸੰਭਾਵਨਾ ਬਹੁਤ ਘੱਟ ਹੁੰਦੀ ਹੈ, ਸਿਵਾਏ ਸਮਾਜਿਕ ਬਦਨਾਮੀ ਜਾਂ ਪੁਲਿਸ ਜਾਂ ਹੋਰ ਪ੍ਰਸ਼ਾਸਨ ਨਾਲ ਉਲਝਣ ਦੇ ਡਰ ਦੇ ਮਾਮਲੇ ਵਿੱਚ। ਜੇਕਰ ਜਵਾਬ "ਨਹੀਂ" ਹੈ, ਤਾਂ Id10351 'ਤੇ ਜਾਓ। ਹਾਲਾਂਕਿ, ਜੇਕਰ ਜਵਾਬ "ਪਤਾ ਨਹੀਂ/ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ" ਹੈ, ਤਾਂ ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਨੂੰ ਹੋਰ ਪੁੱਛਗਿੱਛ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ ਅਤੇ ਅਗਲੇ ਸਵਾਲ ਜਾਰੀ ਰੱਖਣੇ ਚਾਹੀਦੇ ਹਨ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This is an initial/opening question to find out whether the death was related to an injury or accident. If the answer is "Yes", proceed with the following questions. These questions are usually straightforward and easily understood, with very little likelihood of error in the answer, except in the case of social stigma/disrepute or fear of entanglement/trouble with the police or other administration/authorities. If the answer is "No", go to Id10351. However, if the answer is "Don't know/Refused to answer", the interviewer should probe further and continue with the next questions.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause mismatch: truncates/alters `'Refused to answer'` in skip rule instead of canonical `'ਜਵਾਬ ਦੇਣ ਤੋਂ ਇਨਕਾਰ ਕੀਤਾ'`.

### M381. `question / language / guidance_hint`
- **Item:** `question / language / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Select the language used for the interview. The options of answers for this field are programmable at the project level. For instructions on how to modify the answer options for the questions, please refer to the ODK for VA: A quick guide. For changing the answers, in the choice worksheet of the ODK VA instrument at lines 3-5 it is possible to replace the values in the label column (currently English, Language 2, Language 3) with the languages used in the VA settings. If less than 3 languages are used, is it possible to remove one or more rows, or if more than 3 are used, is it possible to add one or more rows with the other languages (e.g language 4 Language 4).</span>`
- **Previous Text:** `<span style="color:blue">ਇੰਟਰਵਿਊ ਲਈ ਵਰਤੀ ਜਾਣ ਵਾਲੀ ਭਾਸ਼ਾ ਚੁਣੋ। ਇਸ ਖੇਤਰ ਲਈ ਜਵਾਬਾਂ ਦੇ ਵਿਕਲਪ ਪ੍ਰੋਜੈਕਟ ਪੱਧਰ 'ਤੇ ਪ੍ਰੋਗਰਾਮ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ। ਸਵਾਲਾਂ ਲਈ ਜਵਾਬ ਦੇ ਵਿਕਲਪਾਂ ਨੂੰ ਕਿਵੇਂ ਸੋਧਣਾ ਹੈ ਇਸ ਬਾਰੇ ਹਦਾਇਤਾਂ ਲਈ, ਕਿਰਪਾ ਕਰਕੇ ODK for VA: A quick guide ਵੇਖੋ। ਜਵਾਬ ਬਦਲਣ ਲਈ, ODK VA ਟੂਲ ਦੀ choice ਵਰਕਸ਼ੀਟ ਵਿੱਚ ਲਾਈਨ 3-5 'ਤੇ ਲੇਬਲ ਕਾਲਮ ਵਿੱਚ ਦਿੱਤੇ ਮੁੱਲਾਂ (ਮੌਜੂਦਾ ਸਮੇਂ ਅੰਗਰੇਜ਼ੀ, Language 2, Language 3) ਨੂੰ VA ਸੈਟਿੰਗਾਂ ਵਿੱਚ ਵਰਤੀਆਂ ਜਾਂਦੀਆਂ ਭਾਸ਼ਾਵਾਂ ਨਾਲ ਬਦਲਣਾ ਸੰਭਵ ਹੈ। ਜੇਕਰ 3 ਤੋਂ ਘੱਟ ਭਾਸ਼ਾਵਾਂ ਵਰਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਤਾਂ ਇੱਕ ਜਾਂ ਵੱਧ ਕਤਾਰਾਂ ਨੂੰ ਹਟਾਇਆ ਜਾ ਸਕਦਾ ਹੈ, ਜਾਂ ਜੇਕਰ 3 ਤੋਂ ਵੱਧ ਵਰਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਤਾਂ ਹੋਰ ਭਾਸ਼ਾਵਾਂ (ਜਿਵੇਂ language 4 Language 4) ਦੇ ਨਾਲ ਇੱਕ ਜਾਂ ਵੱਧ ਕਤਾਰਾਂ ਜੋੜੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ।</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Select the language used for the interview. Answer options for this field can be programmed at the project level. For instructions on how to modify answer options for questions, please see ODK for VA: A quick guide. To change answers, in lines 3-5 on the choice worksheet of the ODK VA tool, it is possible to replace the values given in the label column (currently Punjabi 'ਅੰਗਰੇਜ਼ੀ' [English], Language 2, Language 3) with the languages used in the VA settings. If fewer than 3 languages are used, one or more rows can be removed, or if more than 3 are used, one or more rows can be added with other languages (such as language 4 Language 4).</span>`
- **Corrected Text:** `<span style="color:blue">ਇੰਟਰਵਿਊ ਲਈ ਵਰਤੀ ਜਾਣ ਵਾਲੀ ਭਾਸ਼ਾ ਚੁਣੋ। ਇਸ ਖੇਤਰ ਲਈ ਜਵਾਬਾਂ ਦੇ ਵਿਕਲਪ ਪ੍ਰੋਜੈਕਟ ਪੱਧਰ 'ਤੇ ਪ੍ਰੋਗਰਾਮ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ। ਸਵਾਲਾਂ ਲਈ ਜਵਾਬ ਦੇ ਵਿਕਲਪਾਂ ਨੂੰ ਕਿਵੇਂ ਸੋਧਣਾ ਹੈ ਇਸ ਬਾਰੇ ਹਦਾਇਤਾਂ ਲਈ, ਕਿਰਪਾ ਕਰਕੇ ਓ.ਡੀ.ਕੇ. ਫ਼ਾਰ ਵੀ.ਏ.: ਤੁਰੰਤ ਗਾਈਡ ਵੇਖੋ। ਜਵਾਬ ਬਦਲਣ ਲਈ, ਓ.ਡੀ.ਕੇ. ਵਰਬਲ ਆਟੋਪਸੀ ਟੂਲ ਦੀ ਚੋਣ (ਚੁਆਇਸ) ਵਰਕਸ਼ੀਟ ਵਿੱਚ ਲਾਈਨ 3-5 'ਤੇ ਲੇਬਲ ਕਾਲਮ ਵਿੱਚ ਦਿੱਤੇ ਮੁੱਲਾਂ (ਮੌਜੂਦਾ ਸਮੇਂ ਅੰਗਰੇਜ਼ੀ, ਭਾਸ਼ਾ 2, ਭਾਸ਼ਾ 3) ਨੂੰ ਵਰਬਲ ਆਟੋਪਸੀ ਸੈਟਿੰਗਾਂ ਵਿੱਚ ਵਰਤੀਆਂ ਜਾਂਦੀਆਂ ਭਾਸ਼ਾਵਾਂ ਨਾਲ ਬਦਲਣਾ ਸੰਭਵ ਹੈ। ਜੇਕਰ 3 ਤੋਂ ਘੱਟ ਭਾਸ਼ਾਵਾਂ ਵਰਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਤਾਂ ਇੱਕ ਜਾਂ ਵੱਧ ਕਤਾਰਾਂ ਨੂੰ ਹਟਾਇਆ ਜਾ ਸਕਦਾ ਹੈ, ਜਾਂ ਜੇਕਰ 3 ਤੋਂ ਵੱਧ ਵਰਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਤਾਂ ਹੋਰ ਭਾਸ਼ਾਵਾਂ (ਜਿਵੇਂ ਭਾਸ਼ਾ 4) ਦੇ ਨਾਲ ਇੱਕ ਜਾਂ ਵੱਧ ਕਤਾਰਾਂ ਜੋੜੀਆਂ ਜਾ ਸਕਦੀਆਂ ਹਨ।</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Select the language to be used for the interview. Answer options for this field can be programmed at the project level. For instructions on how to modify answer options for questions, please see O.D.K. for V.A.: Quick Guide. To change the answers, it is possible to replace the values given in the label column on lines 3-5 in the selection (choice) worksheet of the O.D.K. Verbal Autopsy tool (currently English, Language 2, Language 3) with the languages used in the Verbal Autopsy settings. If fewer than 3 languages are used, one or more rows can be removed, or if more than 3 are used, one or more rows can be added along with additional languages (e.g., Language 4).</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ODK, for, VA, A, quick, guide, choice, Language, language` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Latin 'VA', 'choice' retained; literal 'English' translated as 'ਅੰਗਰੇਜ਼ੀ' inside worksheet column values list.)

### M382. `question / noteend / guidance_hint`
- **Item:** `question / noteend / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Record any additional details about the interviewer here.`
- **Previous Text:** `ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਬਾਰੇ ਕੋਈ ਵੀ ਵਾਧੂ ਵੇਰਵਾ ਇੱਥੇ ਦਰਜ ਕਰੋ।`
- **Blind Back-Translation (Before):** `Enter any additional detail about the interviewer here.`
- **Corrected Text:** `ਇੰਟਰਵਿਊ ਬਾਰੇ ਕੋਈ ਵੀ ਵਾਧੂ ਵੇਰਵਾ ਇੱਥੇ ਦਰਜ ਕਰੋ।`
- **Verified Back-Translation (After):** `Record any additional detail about the interview here.`
- **Clinical / Verbal Autopsy Rationale:** Interviewer role inversion (copied WHO EN `'about the interviewer'`): `'ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਬਾਰੇ ਕੋਈ ਵੀ ਵਾਧੂ ਵੇਰਵਾ'` instructs recording details ABOUT the interviewer instead of BY the interviewer about the interview (`'ਇੰਟਰਵਿਊ ਬਾਰੇ ਕੋਈ ਵੀ ਵਾਧੂ ਵੇਰਵਾ'`). (BT note: WARNING: Semantic error! 'ਇੰਟਰਵਿਊ ਲੈਣ ਵਾਲੇ ਬਾਰੇ' means 'about the interviewer' (instead of 'about the interview' = 'ਇੰਟਰਵਿਊ ਬਾਰੇ'). Also no <span style="color:blue"> wrapper on noteend.) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M383. `question / noteon / guidance_hint`
- **Item:** `question / noteon / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:**
~~~text
<span style="color:blue"> Ask respondents to describe the events that led to death. You will read “Thank you for your information. Now can you please tell me in your own words about the events that led to the death?” During the response, record detailed written notes of what is mentioned or audio record the response if the option is available. Make sure to capture key items such as signs and symptoms, timing of care seeking, and any points that need to be clarified. If using an electronic data capture system (e.g. ODK), enter the notes into the electronic system after concluding the interview.Once the respondent has completed the initial response, prompt for additional information as relevant:</span>
<span style="color:blue"> ● Symptom recognition (when were first symptoms recognised, what other symptoms did s(he) have, when did the respondent/family realise it was severe, who recognized the first and most severe symptoms);</span>
<span style="color:blue"> ● Timing (how long it took from first symptoms to realising it was severe); </span>
<span style="color:blue"> ● Actions taken in home and outside the home (how long after first symptom(s) and severe symptom(s) was any action taken, what actions, was there any treatment given, what treatment, who made the decision to seek or not to seek care, reason for this action, if care outside the home was not sought – why?)</span>
<span style="color:blue"> ● Transport (time spent from making the decision for seeking care outside the home to getting transport, type of transportation used to reach the first level of care and any potential referrals, time spent during transport, any delays that may have occurred before reaching care). </span>
<span style="color:blue"> ● Provider behaviour (advice given, treatment given, how long did it take to receive the care after reaching health care services, complete referral history, timing of referral, time spent on travel to and between facilities, reasons for not going or delaying referral, referral experience).</span>
<span style="color:blue"> When attempting to identify suspected COVID-19 deaths, the open narrative can be very useful to uncover important details and information not included in the closed questions’ section of the VA questionnaire. For guidance on useful questions that can be used to probe respondents on relevant information for COVID-19, see the PCVA guidance manual (to be made available on the WHO VA standards webpage). The checklist below provides a list of additional items that may be included in the open narrative if identified in the interview. You should feel free to denote additional items even if they are not included on the checklist. </span>
<span style="color:blue"> CHECKLIST OF ADDITIONAL ITEMS TO RECORD IN THE NARRATIVE OPEN SPACE</span>
<span style="color:blue"> ● If there is an official police or medico-legal opinion as to the cause of death – provided by local authorities (usually for accidents or injuries). Additional information about injuries If the family reported an injury, record the specifics of the injury (type, mode, location of event, and affected body parts that were injured);</span>
<span style="color:blue"> ● If it was self-inflicted even when you did not ask;</span>
<span style="color:blue"> ● if it was an accident in transport other than on the road, e.g. fatal injury from train / boat / aircraft; </span>
<span style="color:blue"> ● If a fall, record the body parts injured; </span>
<span style="color:blue"> ● If a poisoning from pesticides, kerosene, or any other chemicals, record the type of poison;</span>
<span style="color:blue"> ● If a drowning, record location where the drowning occurred – river / lake / sea / swimming pool, etc.;</span>
<span style="color:blue"> ● If injured by burns / fire, record the all of the body parts affected by burns and how the burn occurred;</span>
<span style="color:blue"> ● If injured by a force of nature, record the type of force of nature (lightning, flood, earthquake, etc.). </span>
<span style="color:blue"> Additional findings in the deceased</span>
<span style="color:blue"> ● If the deceased had any birth defects, describe body part(s) and what it looked like, and/or if the deceased had ambiguous genitalia/intersex. </span>
<span style="color:blue"> ● If you recorded the birth weight given to you and it was self-reported (not verified on the records), then record that the birth weight was reported by the respondent here. </span>
<span style="color:blue"> ● If the deceased appeared healthy and died suddenly (unexpectedly within 24 hours of being in regular health) and there are any other details about the death, record them (e.g. happened during the sleep). In some instances, this may be the main information provided by the respondent. </span>
<span style="color:blue"> ● If the deceased had a recent health visit, note any details of the diagnosis, laboratory tests, and treatment etc. in the open narrative section of the questionnaire.</span>
<span style="color:blue"> ● If there is any additional information on health services or medical opinions provided on the cause of death for the deceased who may have attended medical care prior to his/her death, record that here. </span>
<span style="color:blue"> ● If the deceased received or needed treatment or food passed through the nose, enquire how long feedings were provided through the tube and whether the tube was in place prior to death, and record relevant information here. </span>
<span style="color:blue"> ● If the deceased had any presence of lumps on the neck, if there was an opinion as to the medical cause for the lump and (s)he received treatment, record relevant information here. </span>
<span style="color:blue"> ● If the deceased had an operation, enquire from the respondent if (s)he knows the medical condition (e.g. cancer, stomach ulcer, heart disease, etc.) that was the reason for the operation; note relevant details here.</span>
<span style="color:blue"> Maternal and delivery information</span>
<span style="color:blue"> ● For stillbirths and neonatal deaths, record any details of the pregnancy, labour and delivery. </span>
<span style="color:blue"> ● If the water broke for delivery, and the water was abnormal, record any description here. </span>
<span style="color:blue"> ● If the mother died and you obtained any additional information, record what you learned about the mother’s death (e.g. timing of death in relation to delivery, symptoms, etc.).</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue"> ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਨੂੰ ਉਹਨਾਂ ਘਟਨਾਵਾਂ ਬਾਰੇ ਦੱਸਣ ਲਈ ਕਹੋ ਜਿਨ੍ਹਾਂ ਕਾਰਨ ਮੌਤ ਹੋਈ। ਤੁਸੀਂ ਇਹ ਪੜ੍ਹੋਗੇ, “ਤੁਹਾਡੀ ਜਾਣਕਾਰੀ ਲਈ ਧੰਨਵਾਦ। ਹੁਣ ਕੀ ਤੁਸੀਂ ਕਿਰਪਾ ਕਰਕੇ ਆਪਣੇ ਸ਼ਬਦਾਂ ਵਿੱਚ ਉਹਨਾਂ ਘਟਨਾਵਾਂ ਬਾਰੇ ਦੱਸ ਸਕਦੇ ਹੋ ਜਿਨ੍ਹਾਂ ਕਾਰਨ ਮੌਤ ਹੋਈ?” ਜਵਾਬ ਦੇ ਦੌਰਾਨ, ਦੱਸੀਆਂ ਗਈਆਂ ਗੱਲਾਂ ਦੇ ਵਿਸਤ੍ਰਿਤ ਲਿਖਤੀ ਨੋਟਸ ਦਰਜ ਕਰੋ ਜਾਂ ਜੇਕਰ ਵਿਕਲਪ ਉਪਲਬਧ ਹੈ ਤਾਂ ਜਵਾਬ ਦੀ ਆਡੀਓ ਰਿਕਾਰਡਿੰਗ ਕਰੋ। ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਮੁੱਖ ਨੁਕਤੇ ਜਿਵੇਂ ਕਿ ਨਿਸ਼ਾਨੀਆਂ ਅਤੇ ਲੱਛਣ, ਦੇਖਭਾਲ ਲੈਣ ਦਾ ਸਮਾਂ, ਅਤੇ ਕੋਈ ਵੀ ਨੁਕਤੇ ਜਿਨ੍ਹਾਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰਨ ਦੀ ਲੋੜ ਹੈ, ਉਹ ਦਰਜ ਕੀਤੇ ਜਾਣ। ਜੇਕਰ ਇਲੈਕਟ੍ਰਾਨਿਕ ਡਾਟਾ ਪ੍ਰਣਾਲੀ (ਜਿਵੇਂ ਕਿ ODK) ਦੀ ਵਰਤੋਂ ਕਰ ਰਹੇ ਹੋ, ਤਾਂ ਇੰਟਰਵਿਊ ਪੂਰੀ ਕਰਨ ਤੋਂ ਬਾਅਦ ਨੋਟਸ ਨੂੰ ਇਲੈਕਟ੍ਰਾਨਿਕ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਦਰਜ ਕਰੋ। ਇੱਕ ਵਾਰ ਜਦੋਂ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਸ਼ੁਰੂਆਤੀ ਜਵਾਬ ਪੂਰਾ ਕਰ ਲਵੇ, ਤਾਂ ਲੋੜ ਅਨੁਸਾਰ ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ ਪੁੱਛੋ:</span>
<span style="color:blue"> ● ਲੱਛਣਾਂ ਦੀ ਪਛਾਣ (ਪਹਿਲੇ ਲੱਛਣ ਕਦੋਂ ਪਛਾਣੇ ਗਏ, ਉਹਨਾਂ ਨੂੰ ਹੋਰ ਕਿਹੜੇ ਲੱਛਣ ਸਨ, ਜਵਾਬ ਦੇਣ ਵਾਲੇ/ਪਰਿਵਾਰ ਨੂੰ ਕਦੋਂ ਅਹਿਸਾਸ ਹੋਇਆ ਕਿ ਹਾਲਤ ਗੰਭੀਰ ਸੀ, ਪਹਿਲੇ ਅਤੇ ਸਭ ਤੋਂ ਗੰਭੀਰ ਲੱਛਣਾਂ ਦੀ ਪਛਾਣ ਕਿਸਨੇ ਕੀਤੀ);</span>
<span style="color:blue"> ● ਸਮਾਂ (ਪਹਿਲੇ ਲੱਛਣਾਂ ਤੋਂ ਲੈ ਕੇ ਹਾਲਤ ਗੰਭੀਰ ਹੋਣ ਦਾ ਅਹਿਸਾਸ ਹੋਣ ਤੱਕ ਕਿੰਨਾ ਸਮਾਂ ਲੱਗਾ); </span>
<span style="color:blue"> ● ਘਰ ਵਿੱਚ ਅਤੇ ਘਰ ਤੋਂ ਬਾਹਰ ਚੁੱਕੇ ਗਏ ਕਦਮ (ਪਹਿਲੇ ਲੱਛਣ(ਲੱਛਣਾਂ) ਅਤੇ ਗੰਭੀਰ ਲੱਛਣ(ਲੱਛਣਾਂ) ਤੋਂ ਕਿੰਨੀ ਦੇਰ ਬਾਅਦ ਕੋਈ ਕਦਮ ਚੁੱਕਿਆ ਗਿਆ, ਕੀ ਕਦਮ ਚੁੱਕੇ ਗਏ, ਕੀ ਕੋਈ ਇਲਾਜ ਦਿੱਤਾ ਗਿਆ, ਕਿਹੜਾ ਇਲਾਜ, ਦੇਖਭਾਲ ਕਰਵਾਉਣ ਜਾਂ ਨਾ ਕਰਵਾਉਣ ਦਾ ਫ਼ੈਸਲਾ ਕਿਸਨੇ ਲਿਆ, ਇਸ ਕਦਮ ਦਾ ਕਾਰਨ, ਜੇ ਘਰੋਂ ਬਾਹਰ ਦੇਖਭਾਲ ਨਹੀਂ ਕਰਵਾਈ ਗਈ - ਤਾਂ ਕਿਉਂ?)</span>
<span style="color:blue"> ● ਆਵਾਜਾਈ (ਘਰੋਂ ਬਾਹਰ ਦੇਖਭਾਲ ਕਰਵਾਉਣ ਦਾ ਫ਼ੈਸਲਾ ਕਰਨ ਤੋਂ ਲੈ ਕੇ ਵਾਹਨ ਮਿਲਣ ਤੱਕ ਲੱਗਾ ਸਮਾਂ, ਦੇਖਭਾਲ ਦੇ ਪਹਿਲੇ ਪੱਧਰ ਅਤੇ ਕਿਸੇ ਵੀ ਸੰਭਾਵੀ ਰੈਫ਼ਰਲ (ਵੱਡੇ ਹਸਪਤਾਲ ਭੇਜਣਾ) ਤੱਕ ਪਹੁੰਚਣ ਲਈ ਵਰਤੀ ਗਈ ਆਵਾਜਾਈ ਦੀ ਕਿਸਮ, ਆਵਾਜਾਈ ਦੌਰਾਨ ਲੱਗਾ ਸਮਾਂ, ਦੇਖਭਾਲ ਤੱਕ ਪਹੁੰਚਣ ਤੋਂ ਪਹਿਲਾਂ ਹੋਈ ਕੋਈ ਵੀ ਦੇਰੀ)। </span>
<span style="color:blue"> ● ਸਿਹਤ ਕਰਮਚਾਰੀ ਦਾ ਵਿਵਹਾਰ (ਦਿੱਤੀ ਗਈ ਸਲਾਹ, ਦਿੱਤਾ ਗਿਆ ਇਲਾਜ, ਸਿਹਤ ਸੰਭਾਲ ਸੇਵਾਵਾਂ ਤੱਕ ਪਹੁੰਚਣ ਤੋਂ ਬਾਅਦ ਦੇਖਭਾਲ ਮਿਲਣ ਵਿੱਚ ਕਿੰਨਾ ਸਮਾਂ ਲੱਗਾ, ਰੈਫ਼ਰਲ (ਵੱਡੇ ਹਸਪਤਾਲ ਭੇਜਣਾ) ਦਾ ਪੂਰਾ ਇਤਿਹਾਸ, ਰੈਫ਼ਰਲ ਦਾ ਸਮਾਂ, ਹਸਪਤਾਲਾਂ ਤੱਕ ਅਤੇ ਉਹਨਾਂ ਦੇ ਵਿਚਕਾਰ ਯਾਤਰਾ ਕਰਨ ਵਿੱਚ ਲੱਗਾ ਸਮਾਂ, ਰੈਫ਼ਰਲ 'ਤੇ ਨਾ ਜਾਣ ਜਾਂ ਦੇਰੀ ਕਰਨ ਦੇ ਕਾਰਨ, ਰੈਫ਼ਰਲ ਦਾ ਤਜਰਬਾ)।</span>
<span style="color:blue"> ਜਦੋਂ ਕੋਵਿਡ-19 ਨਾਲ ਹੋਈਆਂ ਸ਼ੱਕੀ ਮੌਤਾਂ ਦੀ ਪਛਾਣ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ, ਤਾਂ ਖੁੱਲ੍ਹਾ ਵੇਰਵਾ ਉਹਨਾਂ ਮਹੱਤਵਪੂਰਨ ਵੇਰਵਿਆਂ ਅਤੇ ਜਾਣਕਾਰੀ ਨੂੰ ਸਾਹਮਣੇ ਲਿਆਉਣ ਲਈ ਬਹੁਤ ਲਾਭਦਾਇਕ ਹੋ ਸਕਦਾ ਹੈ ਜੋ VA ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਬੰਦ ਸਵਾਲਾਂ ਵਾਲੇ ਭਾਗ ਵਿੱਚ ਸ਼ਾਮਲ ਨਹੀਂ ਹਨ। ਕੋਵਿਡ-19 ਸੰਬੰਧੀ ਉਚਿਤ ਜਾਣਕਾਰੀ ਲਈ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਤੋਂ ਪੁੱਛਗਿੱਛ ਕਰਨ ਵਾਸਤੇ ਵਰਤੇ ਜਾ ਸਕਣ ਵਾਲੇ ਲਾਭਦਾਇਕ ਸਵਾਲਾਂ ਦੇ ਮਾਰਗਦਰਸ਼ਨ ਲਈ, PCVA ਮਾਰਗਦਰਸ਼ਨ ਮੈਨੂਅਲ ਵੇਖੋ (ਜੋ WHO VA ਮਿਆਰਾਂ ਦੇ ਵੈੱਬਪੇਜ 'ਤੇ ਉਪਲਬਧ ਕਰਵਾਇਆ ਜਾਵੇਗਾ)। ਹੇਠਾਂ ਦਿੱਤੀ ਚੈੱਕਲਿਸਟ ਵਾਧੂ ਨੁਕਤਿਆਂ ਦੀ ਇੱਕ ਸੂਚੀ ਪ੍ਰਦਾਨ ਕਰਦੀ ਹੈ ਜੋ ਇੰਟਰਵਿਊ ਵਿੱਚ ਸਾਹਮਣੇ ਆਉਣ 'ਤੇ ਖੁੱਲ੍ਹੇ ਵੇਰਵੇ ਵਿੱਚ ਸ਼ਾਮਲ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ। ਤੁਸੀਂ ਹੋਰ ਵਾਧੂ ਨੁਕਤੇ ਵੀ ਲਿਖ ਸਕਦੇ ਹੋ, ਭਾਵੇਂ ਉਹ ਚੈੱਕਲਿਸਟ ਵਿੱਚ ਸ਼ਾਮਲ ਨਾ ਹੋਣ। </span>
<span style="color:blue"> ਖੁੱਲ੍ਹੇ ਵੇਰਵੇ ਵਾਲੀ ਥਾਂ 'ਤੇ ਦਰਜ ਕਰਨ ਲਈ ਵਾਧੂ ਨੁਕਤਿਆਂ ਦੀ ਚੈੱਕਲਿਸਟ</span>
<span style="color:blue"> ● ਜੇਕਰ ਮੌਤ ਦਾ ਕਾਰਨ ਸੰਬੰਧੀ ਕੋਈ ਅਧਿਕਾਰਤ ਪੁਲਿਸ ਜਾਂ ਡਾਕਟਰੀ-ਕਾਨੂੰਨੀ ਰਾਏ ਹੈ - ਜੋ ਸਥਾਨਕ ਅਧਿਕਾਰੀਆਂ ਦੁਆਰਾ ਦਿੱਤੀ ਗਈ ਹੈ (ਆਮ ਤੌਰ 'ਤੇ ਹਾਦਸਿਆਂ ਜਾਂ ਸੱਟਾਂ ਲਈ)। ਸੱਟਾਂ ਬਾਰੇ ਵਾਧੂ ਜਾਣਕਾਰੀ: ਜੇਕਰ ਪਰਿਵਾਰ ਨੇ ਕਿਸੇ ਸੱਟ ਬਾਰੇ ਦੱਸਿਆ ਹੈ, ਤਾਂ ਸੱਟ ਦੇ ਖ਼ਾਸ ਵੇਰਵੇ ਦਰਜ ਕਰੋ (ਕਿਸਮ, ਤਰੀਕਾ, ਘਟਨਾ ਦੀ ਥਾਂ, ਅਤੇ ਸਰੀਰ ਦੇ ਪ੍ਰਭਾਵਿਤ ਅੰਗ ਜਿਨ੍ਹਾਂ 'ਤੇ ਸੱਟ ਲੱਗੀ ਸੀ);</span>
<span style="color:blue"> ● ਜੇਕਰ ਇਹ ਆਪਣੇ ਆਪ ਨੂੰ ਪਹੁੰਚਾਈ ਗਈ ਸੱਟ ਸੀ, ਭਾਵੇਂ ਤੁਸੀਂ ਨਾ ਵੀ ਪੁੱਛਿਆ ਹੋਵੇ;</span>
<span style="color:blue"> ● ਜੇਕਰ ਇਹ ਸੜਕ ਤੋਂ ਇਲਾਵਾ ਕਿਸੇ ਹੋਰ ਆਵਾਜਾਈ ਸਾਧਨ ਵਿੱਚ ਹਾਦਸਾ ਸੀ, ਜਿਵੇਂ ਕਿ ਰੇਲਗੱਡੀ / ਕਿਸ਼ਤੀ / ਹਵਾਈ ਜਹਾਜ਼ ਤੋਂ ਜਾਨਲੇਵਾ ਸੱਟ; </span>
<span style="color:blue"> ● ਜੇਕਰ ਡਿੱਗਣ ਕਾਰਨ ਸੀ, ਤਾਂ ਸਰੀਰ ਦੇ ਉਹਨਾਂ ਅੰਗਾਂ ਨੂੰ ਦਰਜ ਕਰੋ ਜਿੱਥੇ ਸੱਟ ਲੱਗੀ ਸੀ; </span>
<span style="color:blue"> ● ਜੇਕਰ ਕੀਟਨਾਸ਼ਕਾਂ, ਮਿੱਟੀ ਦੇ ਤੇਲ ਜਾਂ ਕਿਸੇ ਹੋਰ ਰਸਾਇਣਾਂ ਤੋਂ ਜ਼ਹਿਰ ਚੜ੍ਹਿਆ ਹੋਵੇ, ਤਾਂ ਜ਼ਹਿਰ ਦੀ ਕਿਸਮ ਦਰਜ ਕਰੋ;</span>
<span style="color:blue"> ● ਜੇਕਰ ਡੁੱਬਣਾ ਸੀ, ਤਾਂ ਉਹ ਥਾਂ ਦਰਜ ਕਰੋ ਜਿੱਥੇ ਡੁੱਬਣ ਦੀ ਘਟਨਾ ਹੋਈ - ਨਦੀ / ਝੀਲ / ਸਮੁੰਦਰ / ਸਵੀਮਿੰਗ ਪੂਲ, ਆਦਿ;</span>
<span style="color:blue"> ● ਜੇਕਰ ਸੜਨ / ਅੱਗ ਨਾਲ ਸੱਟ ਲੱਗੀ ਸੀ, ਤਾਂ ਸੜਨ ਨਾਲ ਪ੍ਰਭਾਵਿਤ ਸਰੀਰ ਦੇ ਸਾਰੇ ਅੰਗਾਂ ਨੂੰ ਦਰਜ ਕਰੋ ਅਤੇ ਇਹ ਵੀ ਕਿ ਸੜਨਾ ਕਿਵੇਂ ਹੋਇਆ;</span>
<span style="color:blue"> ● ਜੇਕਰ ਕੁਦਰਤੀ ਆਫ਼ਤ ਨਾਲ ਸੱਟ ਲੱਗੀ ਸੀ, ਤਾਂ ਕੁਦਰਤੀ ਆਫ਼ਤ ਦੀ ਕਿਸਮ ਦਰਜ ਕਰੋ (ਅਸਮਾਨੀ ਬਿਜਲੀ, ਹੜ੍ਹ, ਭੂਚਾਲ, ਆਦਿ)। </span>
<span style="color:blue"> ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਬਾਰੇ ਵਾਧੂ ਜਾਣਕਾਰੀਆਂ</span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਵਿੱਚ ਜਨਮ ਤੋਂ ਹੀ ਕੋਈ ਨੁਕਸ ਸੀ, ਤਾਂ ਸਰੀਰ ਦੇ ਅੰਗ(ਅੰਗਾਂ) ਦਾ ਵਰਣਨ ਕਰੋ ਅਤੇ ਇਹ ਕਿਵੇਂ ਦਿਖਾਈ ਦਿੰਦਾ ਸੀ, ਅਤੇ/ਜਾਂ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਗੁਪਤ ਅੰਗ ਅਸਪੱਸ਼ਟ/ਅੰਤਰਲਿੰਗੀ ਸਨ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਤੁਸੀਂ ਤੁਹਾਨੂੰ ਦੱਸਿਆ ਗਿਆ ਜਨਮ ਸਮੇਂ ਦਾ ਭਾਰ ਦਰਜ ਕੀਤਾ ਹੈ ਅਤੇ ਇਹ ਖ਼ੁਦ ਦੱਸਿਆ ਗਿਆ ਸੀ (ਰਿਕਾਰਡਾਂ ਤੋਂ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕੀਤੀ ਗਈ), ਤਾਂ ਇੱਥੇ ਦਰਜ ਕਰੋ ਕਿ ਜਨਮ ਸਮੇਂ ਦਾ ਭਾਰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦੁਆਰਾ ਦੱਸਿਆ ਗਿਆ ਸੀ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਤੰਦਰੁਸਤ ਜਾਪਦਾ ਸੀ ਅਤੇ ਅਚਾਨਕ ਮੌਤ ਹੋ ਗਈ (ਆਮ ਸਿਹਤ ਠੀਕ ਹੋਣ ਦੇ 24 ਘੰਟਿਆਂ ਦੇ ਅੰਦਰ ਅਣਕਿਆਸੇ ਢੰਗ ਨਾਲ) ਅਤੇ ਮੌਤ ਬਾਰੇ ਕੋਈ ਹੋਰ ਵੇਰਵੇ ਹਨ, ਤਾਂ ਉਹਨਾਂ ਨੂੰ ਦਰਜ ਕਰੋ (ਜਿਵੇਂ ਕਿ ਨੀਂਦ ਦੌਰਾਨ ਹੋਈ)। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਇਹ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦੁਆਰਾ ਦਿੱਤੀ ਗਈ ਮੁੱਖ ਜਾਣਕਾਰੀ ਹੋ ਸਕਦੀ ਹੈ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੇ ਹਾਲ ਹੀ ਵਿੱਚ ਸਿਹਤ ਸੰਬੰਧੀ ਫੇਰੀ ਕੀਤੀ ਸੀ, ਤਾਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਖੁੱਲ੍ਹੇ ਵੇਰਵੇ ਵਾਲੇ ਭਾਗ ਵਿੱਚ ਬਿਮਾਰੀ ਦੀ ਪਛਾਣ, ਲੈਬਾਰਟਰੀ ਟੈਸਟਾਂ ਅਤੇ ਇਲਾਜ ਆਦਿ ਦੇ ਕੋਈ ਵੀ ਵੇਰਵੇ ਨੋਟ ਕਰੋ।</span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਲਈ ਸਿਹਤ ਸੇਵਾਵਾਂ ਜਾਂ ਮੌਤ ਦਾ ਕਾਰਨ ਬਾਰੇ ਦਿੱਤੀਆਂ ਗਈਆਂ ਡਾਕਟਰੀ ਰਾਵਾਂ 'ਤੇ ਕੋਈ ਵਾਧੂ ਜਾਣਕਾਰੀ ਹੈ, ਜਿਸ ਨੇ ਆਪਣੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਡਾਕਟਰੀ ਦੇਖਭਾਲ ਲਈ ਹੋ ਸਕਦੀ ਹੈ, ਤਾਂ ਉਸ ਨੂੰ ਇੱਥੇ ਦਰਜ ਕਰੋ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਨੱਕ ਰਾਹੀਂ ਇਲਾਜ ਜਾਂ ਭੋਜਨ ਦਿੱਤਾ ਗਿਆ ਸੀ ਜਾਂ ਇਸਦੀ ਲੋੜ ਸੀ, ਤਾਂ ਪੁੱਛੋ ਕਿ ਨਲੀ ਰਾਹੀਂ ਕਿੰਨੇ ਸਮੇਂ ਤੱਕ ਖੁਰਾਕ ਦਿੱਤੀ ਗਈ ਸੀ ਅਤੇ ਕੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਨਲੀ ਲੱਗੀ ਹੋਈ ਸੀ, ਅਤੇ ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਇੱਥੇ ਦਰਜ ਕਰੋ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਗਰਦਨ 'ਤੇ ਕੋਈ ਗੰਢਾਂ ਮੌਜੂਦ ਸਨ, ਜੇਕਰ ਗੰਢ ਦੇ ਡਾਕਟਰੀ ਕਾਰਨ ਬਾਰੇ ਕੋਈ ਰਾਏ ਸੀ ਅਤੇ ਉਸਨੇ ਇਲਾਜ ਕਰਵਾਇਆ ਸੀ, ਤਾਂ ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਇੱਥੇ ਦਰਜ ਕਰੋ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਅਪਰੇਸ਼ਨ ਹੋਇਆ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਤੋਂ ਪੁੱਛੋ ਕਿ ਕੀ ਉਹ ਉਸ ਡਾਕਟਰੀ ਸਥਿਤੀ (ਜਿਵੇਂ ਕਿ ਕੈਂਸਰ, ਪੇਟ ਦਾ ਜ਼ਖ਼ਮ (ਛਾਲਾ), ਦਿਲ ਦੀ ਬਿਮਾਰੀ, ਆਦਿ) ਬਾਰੇ ਜਾਣਦਾ ਹੈ ਜੋ ਅਪਰੇਸ਼ਨ ਦਾ ਕਾਰਨ ਸੀ; ਸੰਬੰਧਿਤ ਵੇਰਵੇ ਇੱਥੇ ਨੋਟ ਕਰੋ।</span>
<span style="color:blue"> ਮਾਵਾਂ ਅਤੇ ਜਣੇਪੇ ਸੰਬੰਧੀ ਜਾਣਕਾਰੀ</span>
<span style="color:blue"> ● ਮਰੇ ਹੋਏ ਜੰਮੇ ਬੱਚਿਆਂ ਅਤੇ ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਦੀਆਂ ਮੌਤਾਂ ਲਈ, ਗਰਭ ਅਵਸਥਾ, ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਅਤੇ ਜਣੇਪਾ ਦੇ ਕੋਈ ਵੀ ਵੇਰਵੇ ਦਰਜ ਕਰੋ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਜਣੇਪਾ ਲਈ ਪਾਣੀ ਦੀ ਥੈਲੀ ਫਟੀ ਸੀ, ਅਤੇ ਪਾਣੀ ਅਸਾਧਾਰਨ ਸੀ, ਤਾਂ ਕੋਈ ਵੀ ਵੇਰਵਾ ਇੱਥੇ ਦਰਜ ਕਰੋ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਮਾਂ ਦੀ ਮੌਤ ਹੋ ਗਈ ਅਤੇ ਤੁਹਾਨੂੰ ਕੋਈ ਵਾਧੂ ਜਾਣਕਾਰੀ ਮਿਲੀ, ਤਾਂ ਤੁਸੀਂ ਮਾਂ ਦੀ ਮੌਤ ਬਾਰੇ ਜੋ ਵੀ ਜਾਣਿਆ ਹੈ ਉਸ ਨੂੰ ਦਰਜ ਕਰੋ (ਜਿਵੇਂ ਕਿ ਜਣੇਪਾ ਦੇ ਸੰਬੰਧ ਵਿੱਚ ਮੌਤ ਦਾ ਸਮਾਂ, ਲੱਛਣ, ਆਦਿ)।</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue"> Ask respondents to describe the events that led to death. You will read this, “Thank you for your information. Now could you please tell me in your own words about the events that led to the death?” During the response, record detailed written notes of what is stated or audio-record the response if the option is available. Ensure key points such as signs and symptoms, timing of seeking care, and any points needing clarification are recorded. If using an electronic data system (such as ODK), enter the notes into the electronic system after completing the interview. Once the respondent completes the initial response, probe for further information as needed:</span>
<span style="color:blue"> ● Recognition of symptoms (when first symptoms were recognized, what other symptoms they had, when the respondent/family realized the condition was serious, who recognized the first and most severe symptoms);</span>
<span style="color:blue"> ● Timing (how long it took from first symptoms until realizing the condition was serious); </span>
<span style="color:blue"> ● Actions taken inside and outside the home (how long after first symptom(s) and severe symptom(s) any action was taken, what actions were taken, whether any treatment was given, which treatment, who made the decision to seek or not seek care, reason for this action, if care outside the home was not sought - why?)</span>
<span style="color:blue"> ● Transport (time taken from deciding to seek care outside the home until getting a vehicle, type of transport used to reach first level of care and any potential referral (sending to a larger hospital), time spent in transit, any delay occurring before reaching care). </span>
<span style="color:blue"> ● Behaviour of health worker (advice given, treatment given, how long it took to receive care after reaching health care services, complete history of referral (sending to a larger hospital), timing of referral, time taken travelling to and between hospitals, reasons for not going on referral or delaying, experience of referral).</span>
<span style="color:blue"> When trying to identify suspected deaths from COVID-19, the open narrative can be very useful for bringing out important details and information not covered in the closed-questions section of the VA questionnaire. For guidance on useful questions that can be used to probe respondents for appropriate information regarding COVID-19, see the PCVA guidance manual (which will be made available on the WHO VA standards webpage). The checklist below provides a list of additional items that may be included in the open narrative if they emerge in the interview. You may also write other additional points even if not included in the checklist. </span>
<span style="color:blue"> Checklist of additional items to record in the open narrative space</span>
<span style="color:blue"> ● If there is any official police or medico-legal opinion regarding the cause of death - given by local authorities (usually for accidents or injuries). Additional information about injuries: if the family mentioned any injury, record specific details of the injury (type, mechanism/manner, place of incident, and affected body parts that were injured);</span>
<span style="color:blue"> ● If it was a self-inflicted injury, even if you did not ask;</span>
<span style="color:blue"> ● If it was an accident in a mode of transport other than road, such as fatal injury from train / boat / airplane; </span>
<span style="color:blue"> ● If due to falling, record the body parts where injury occurred; </span>
<span style="color:blue"> ● If poisoned by pesticides, kerosene, or any other chemicals, record the type of poison;</span>
<span style="color:blue"> ● If drowning, record the place where the drowning incident occurred - river / lake / sea / swimming pool, etc.;</span>
<span style="color:blue"> ● If injury from burns / fire, record all body parts affected by burns and also how the burning happened;</span>
<span style="color:blue"> ● If injury from a natural disaster, record the type of natural disaster (lightning, flood, earthquake, etc.). </span>
<span style="color:blue"> Additional information about the deceased person</span>
<span style="color:blue"> ● If the deceased person had any defect from birth, describe the body part(s) and how it looked, and/or whether the deceased had ambiguous/intersex genitalia. </span>
<span style="color:blue"> ● If you entered a birth weight told to you and it was self-reported (not confirmed from records), record here that the birth weight was stated by the respondent. </span>
<span style="color:blue"> ● If the deceased appeared healthy and died suddenly (unexpectedly within 24 hours of normal good health) and there are any other details about the death, record them (such as happened during sleep). In some cases, this might be the main information given by the respondent. </span>
<span style="color:blue"> ● If the deceased recently made a health-related visit, note any details of diagnosis, laboratory tests, and treatment etc. in the open narrative section of the questionnaire.</span>
<span style="color:blue"> ● If there is any additional information on health services or medical opinions given about the cause of death for a deceased person who might have received medical care prior to their death, record it here. </span>
<span style="color:blue"> ● If the deceased was given or needed treatment or food through the nose, ask how long feeding was given through the tube and whether the tube was in place prior to death, and record the relevant information here. </span>
<span style="color:blue"> ● If any lumps were present on the deceased's neck, if there was any opinion about the medical cause of the lump and they received treatment, record the relevant information here. </span>
<span style="color:blue"> ● If the deceased had an operation, ask the respondent whether they know about the medical condition (such as cancer, stomach ulcer (sore), heart disease, etc.) that was the reason for the operation; note relevant details here.</span>
<span style="color:blue"> Maternal and delivery-related information</span>
<span style="color:blue"> ● For stillborn babies and neonatal deaths, record any details of pregnancy, labour pains, and delivery. </span>
<span style="color:blue"> ● If the bag of waters broke for delivery, and the water was abnormal, record any detail here. </span>
<span style="color:blue"> ● If the mother died and you obtained any additional information, record whatever you learned about the mother's death (such as timing of death in relation to delivery, symptoms, etc.).</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue"> ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਨੂੰ ਉਹਨਾਂ ਘਟਨਾਵਾਂ ਬਾਰੇ ਦੱਸਣ ਲਈ ਕਹੋ ਜਿਨ੍ਹਾਂ ਕਾਰਨ ਮੌਤ ਹੋਈ। ਤੁਸੀਂ ਇਹ ਪੜ੍ਹੋਗੇ, “ਤੁਹਾਡੀ ਜਾਣਕਾਰੀ ਲਈ ਧੰਨਵਾਦ। ਹੁਣ ਕੀ ਤੁਸੀਂ ਕਿਰਪਾ ਕਰਕੇ ਆਪਣੇ ਸ਼ਬਦਾਂ ਵਿੱਚ ਉਹਨਾਂ ਘਟਨਾਵਾਂ ਬਾਰੇ ਦੱਸ ਸਕਦੇ ਹੋ ਜਿਨ੍ਹਾਂ ਕਾਰਨ ਮੌਤ ਹੋਈ?” ਜਵਾਬ ਦੇ ਦੌਰਾਨ, ਦੱਸੀਆਂ ਗਈਆਂ ਗੱਲਾਂ ਦੇ ਵਿਸਤ੍ਰਿਤ ਲਿਖਤੀ ਨੋਟਸ ਦਰਜ ਕਰੋ ਜਾਂ ਜੇਕਰ ਵਿਕਲਪ ਉਪਲਬਧ ਹੈ ਤਾਂ ਜਵਾਬ ਦੀ ਆਡੀਓ ਰਿਕਾਰਡਿੰਗ ਕਰੋ। ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਮੁੱਖ ਨੁਕਤੇ ਜਿਵੇਂ ਕਿ ਨਿਸ਼ਾਨੀਆਂ ਅਤੇ ਲੱਛਣ, ਦੇਖਭਾਲ ਲੈਣ ਦਾ ਸਮਾਂ, ਅਤੇ ਕੋਈ ਵੀ ਨੁਕਤੇ ਜਿਨ੍ਹਾਂ ਨੂੰ ਸਪੱਸ਼ਟ ਕਰਨ ਦੀ ਲੋੜ ਹੈ, ਉਹ ਦਰਜ ਕੀਤੇ ਜਾਣ। ਜੇਕਰ ਇਲੈਕਟ੍ਰਾਨਿਕ ਡਾਟਾ ਪ੍ਰਣਾਲੀ (ਜਿਵੇਂ ਕਿ ਓ.ਡੀ.ਕੇ.) ਦੀ ਵਰਤੋਂ ਕਰ ਰਹੇ ਹੋ, ਤਾਂ ਇੰਟਰਵਿਊ ਪੂਰੀ ਕਰਨ ਤੋਂ ਬਾਅਦ ਨੋਟਸ ਨੂੰ ਇਲੈਕਟ੍ਰਾਨਿਕ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਦਰਜ ਕਰੋ। ਇੱਕ ਵਾਰ ਜਦੋਂ ਜਵਾਬ ਦੇਣ ਵਾਲਾ ਸ਼ੁਰੂਆਤੀ ਜਵਾਬ ਪੂਰਾ ਕਰ ਲਵੇ, ਤਾਂ ਲੋੜ ਅਨੁਸਾਰ ਹੋਰ ਜਾਣਕਾਰੀ ਲਈ ਪੁੱਛੋ:</span>
<span style="color:blue"> ● ਲੱਛਣਾਂ ਦੀ ਪਛਾਣ (ਪਹਿਲੇ ਲੱਛਣ ਕਦੋਂ ਪਛਾਣੇ ਗਏ, ਉਹਨਾਂ ਨੂੰ ਹੋਰ ਕਿਹੜੇ ਲੱਛਣ ਸਨ, ਜਵਾਬ ਦੇਣ ਵਾਲੇ/ਪਰਿਵਾਰ ਨੂੰ ਕਦੋਂ ਅਹਿਸਾਸ ਹੋਇਆ ਕਿ ਹਾਲਤ ਗੰਭੀਰ ਸੀ, ਪਹਿਲੇ ਅਤੇ ਸਭ ਤੋਂ ਗੰਭੀਰ ਲੱਛਣਾਂ ਦੀ ਪਛਾਣ ਕਿਸਨੇ ਕੀਤੀ);</span>
<span style="color:blue"> ● ਸਮਾਂ (ਪਹਿਲੇ ਲੱਛਣਾਂ ਤੋਂ ਲੈ ਕੇ ਹਾਲਤ ਗੰਭੀਰ ਹੋਣ ਦਾ ਅਹਿਸਾਸ ਹੋਣ ਤੱਕ ਕਿੰਨਾ ਸਮਾਂ ਲੱਗਾ); </span>
<span style="color:blue"> ● ਘਰ ਵਿੱਚ ਅਤੇ ਘਰ ਤੋਂ ਬਾਹਰ ਚੁੱਕੇ ਗਏ ਕਦਮ (ਪਹਿਲੇ ਲੱਛਣ(ਲੱਛਣਾਂ) ਅਤੇ ਗੰਭੀਰ ਲੱਛਣ(ਲੱਛਣਾਂ) ਤੋਂ ਕਿੰਨੀ ਦੇਰ ਬਾਅਦ ਕੋਈ ਕਦਮ ਚੁੱਕਿਆ ਗਿਆ, ਕੀ ਕਦਮ ਚੁੱਕੇ ਗਏ, ਕੀ ਕੋਈ ਇਲਾਜ ਦਿੱਤਾ ਗਿਆ, ਕਿਹੜਾ ਇਲਾਜ, ਦੇਖਭਾਲ ਕਰਵਾਉਣ ਜਾਂ ਨਾ ਕਰਵਾਉਣ ਦਾ ਫ਼ੈਸਲਾ ਕਿਸਨੇ ਲਿਆ, ਇਸ ਕਦਮ ਦਾ ਕਾਰਨ, ਜੇ ਘਰੋਂ ਬਾਹਰ ਦੇਖਭਾਲ ਨਹੀਂ ਕਰਵਾਈ ਗਈ - ਤਾਂ ਕਿਉਂ?)</span>
<span style="color:blue"> ● ਆਵਾਜਾਈ (ਘਰੋਂ ਬਾਹਰ ਦੇਖਭਾਲ ਕਰਵਾਉਣ ਦਾ ਫ਼ੈਸਲਾ ਕਰਨ ਤੋਂ ਲੈ ਕੇ ਵਾਹਨ ਮਿਲਣ ਤੱਕ ਲੱਗਾ ਸਮਾਂ, ਦੇਖਭਾਲ ਦੇ ਪਹਿਲੇ ਪੱਧਰ ਅਤੇ ਕਿਸੇ ਵੀ ਸੰਭਾਵੀ ਰੈਫ਼ਰਲ (ਵੱਡੇ ਹਸਪਤਾਲ ਭੇਜਣਾ) ਤੱਕ ਪਹੁੰਚਣ ਲਈ ਵਰਤੀ ਗਈ ਆਵਾਜਾਈ ਦੀ ਕਿਸਮ, ਆਵਾਜਾਈ ਦੌਰਾਨ ਲੱਗਾ ਸਮਾਂ, ਦੇਖਭਾਲ ਤੱਕ ਪਹੁੰਚਣ ਤੋਂ ਪਹਿਲਾਂ ਹੋਈ ਕੋਈ ਵੀ ਦੇਰੀ)। </span>
<span style="color:blue"> ● ਸਿਹਤ ਕਰਮਚਾਰੀ ਦਾ ਵਿਵਹਾਰ (ਦਿੱਤੀ ਗਈ ਸਲਾਹ, ਦਿੱਤਾ ਗਿਆ ਇਲਾਜ, ਸਿਹਤ ਸੰਭਾਲ ਸੇਵਾਵਾਂ ਤੱਕ ਪਹੁੰਚਣ ਤੋਂ ਬਾਅਦ ਦੇਖਭਾਲ ਮਿਲਣ ਵਿੱਚ ਕਿੰਨਾ ਸਮਾਂ ਲੱਗਾ, ਰੈਫ਼ਰਲ (ਵੱਡੇ ਹਸਪਤਾਲ ਭੇਜਣਾ) ਦਾ ਪੂਰਾ ਇਤਿਹਾਸ, ਰੈਫ਼ਰਲ ਦਾ ਸਮਾਂ, ਹਸਪਤਾਲਾਂ ਤੱਕ ਅਤੇ ਉਹਨਾਂ ਦੇ ਵਿਚਕਾਰ ਯਾਤਰਾ ਕਰਨ ਵਿੱਚ ਲੱਗਾ ਸਮਾਂ, ਰੈਫ਼ਰਲ 'ਤੇ ਨਾ ਜਾਣ ਜਾਂ ਦੇਰੀ ਕਰਨ ਦੇ ਕਾਰਨ, ਰੈਫ਼ਰਲ ਦਾ ਤਜਰਬਾ)।</span>
<span style="color:blue"> ਜਦੋਂ ਕੋਵਿਡ-19 ਨਾਲ ਹੋਈਆਂ ਸ਼ੱਕੀ ਮੌਤਾਂ ਦੀ ਪਛਾਣ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ, ਤਾਂ ਖੁੱਲ੍ਹਾ ਵੇਰਵਾ ਉਹਨਾਂ ਮਹੱਤਵਪੂਰਨ ਵੇਰਵਿਆਂ ਅਤੇ ਜਾਣਕਾਰੀ ਨੂੰ ਸਾਹਮਣੇ ਲਿਆਉਣ ਲਈ ਬਹੁਤ ਲਾਭਦਾਇਕ ਹੋ ਸਕਦਾ ਹੈ ਜੋ ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਬੰਦ ਸਵਾਲਾਂ ਵਾਲੇ ਭਾਗ ਵਿੱਚ ਸ਼ਾਮਲ ਨਹੀਂ ਹਨ। ਕੋਵਿਡ-19 ਸੰਬੰਧੀ ਉਚਿਤ ਜਾਣਕਾਰੀ ਲਈ ਜਵਾਬ ਦੇਣ ਵਾਲਿਆਂ ਤੋਂ ਪੁੱਛਗਿੱਛ ਕਰਨ ਵਾਸਤੇ ਵਰਤੇ ਜਾ ਸਕਣ ਵਾਲੇ ਲਾਭਦਾਇਕ ਸਵਾਲਾਂ ਦੇ ਮਾਰਗਦਰਸ਼ਨ ਲਈ, ਪੀ.ਸੀ.ਵੀ.ਏ. (ਡਾਕਟਰ ਵੱਲੋਂ ਸਮੀਖਿਆ) ਮਾਰਗਦਰਸ਼ਨ ਮੈਨੂਅਲ ਵੇਖੋ (ਜੋ ਡਬਲਯੂ.ਐੱਚ.ਓ. ਵਰਬਲ ਆਟੋਪਸੀ (ਵੀ.ਏ.) ਮਿਆਰਾਂ ਦੇ ਵੈੱਬਪੇਜ 'ਤੇ ਉਪਲਬਧ ਕਰਵਾਇਆ ਜਾਵੇਗਾ)। ਹੇਠਾਂ ਦਿੱਤੀ ਚੈੱਕਲਿਸਟ ਵਾਧੂ ਨੁਕਤਿਆਂ ਦੀ ਇੱਕ ਸੂਚੀ ਪ੍ਰਦਾਨ ਕਰਦੀ ਹੈ ਜੋ ਇੰਟਰਵਿਊ ਵਿੱਚ ਸਾਹਮਣੇ ਆਉਣ 'ਤੇ ਖੁੱਲ੍ਹੇ ਵੇਰਵੇ ਵਿੱਚ ਸ਼ਾਮਲ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ। ਤੁਸੀਂ ਹੋਰ ਵਾਧੂ ਨੁਕਤੇ ਵੀ ਲਿਖ ਸਕਦੇ ਹੋ, ਭਾਵੇਂ ਉਹ ਚੈੱਕਲਿਸਟ ਵਿੱਚ ਸ਼ਾਮਲ ਨਾ ਹੋਣ। </span>
<span style="color:blue"> ਖੁੱਲ੍ਹੇ ਵੇਰਵੇ ਵਾਲੀ ਥਾਂ 'ਤੇ ਦਰਜ ਕਰਨ ਲਈ ਵਾਧੂ ਨੁਕਤਿਆਂ ਦੀ ਚੈੱਕਲਿਸਟ</span>
<span style="color:blue"> ● ਜੇਕਰ ਮੌਤ ਦੇ ਕਾਰਨ ਸੰਬੰਧੀ ਕੋਈ ਅਧਿਕਾਰਤ ਪੁਲਿਸ ਜਾਂ ਡਾਕਟਰੀ-ਕਾਨੂੰਨੀ ਰਾਏ ਹੈ - ਜੋ ਸਥਾਨਕ ਅਧਿਕਾਰੀਆਂ ਦੁਆਰਾ ਦਿੱਤੀ ਗਈ ਹੈ (ਆਮ ਤੌਰ 'ਤੇ ਹਾਦਸਿਆਂ ਜਾਂ ਸੱਟਾਂ ਲਈ)। ਸੱਟਾਂ ਬਾਰੇ ਵਾਧੂ ਜਾਣਕਾਰੀ: ਜੇਕਰ ਪਰਿਵਾਰ ਨੇ ਕਿਸੇ ਸੱਟ ਬਾਰੇ ਦੱਸਿਆ ਹੈ, ਤਾਂ ਸੱਟ ਦੇ ਖ਼ਾਸ ਵੇਰਵੇ ਦਰਜ ਕਰੋ (ਕਿਸਮ, ਤਰੀਕਾ, ਘਟਨਾ ਦੀ ਥਾਂ, ਅਤੇ ਸਰੀਰ ਦੇ ਪ੍ਰਭਾਵਿਤ ਅੰਗ ਜਿਨ੍ਹਾਂ 'ਤੇ ਸੱਟ ਲੱਗੀ ਸੀ);</span>
<span style="color:blue"> ● ਜੇਕਰ ਇਹ ਆਪਣੇ ਆਪ ਨੂੰ ਪਹੁੰਚਾਈ ਗਈ ਸੱਟ ਸੀ, ਭਾਵੇਂ ਤੁਸੀਂ ਨਾ ਵੀ ਪੁੱਛਿਆ ਹੋਵੇ, ਤਾਂ ਇਸਨੂੰ ਦਰਜ ਕਰੋ;</span>
<span style="color:blue"> ● ਜੇਕਰ ਇਹ ਸੜਕ ਤੋਂ ਇਲਾਵਾ ਕਿਸੇ ਹੋਰ ਆਵਾਜਾਈ ਸਾਧਨ ਵਿੱਚ ਹਾਦਸਾ ਸੀ, ਜਿਵੇਂ ਕਿ ਰੇਲਗੱਡੀ / ਕਿਸ਼ਤੀ / ਹਵਾਈ ਜਹਾਜ਼ ਤੋਂ ਜਾਨਲੇਵਾ ਸੱਟ, ਤਾਂ ਇਸਨੂੰ ਦਰਜ ਕਰੋ; </span>
<span style="color:blue"> ● ਜੇਕਰ ਡਿੱਗਣ ਕਾਰਨ ਸੀ, ਤਾਂ ਸਰੀਰ ਦੇ ਉਹਨਾਂ ਅੰਗਾਂ ਨੂੰ ਦਰਜ ਕਰੋ ਜਿੱਥੇ ਸੱਟ ਲੱਗੀ ਸੀ; </span>
<span style="color:blue"> ● ਜੇਕਰ ਕੀਟਨਾਸ਼ਕਾਂ, ਮਿੱਟੀ ਦੇ ਤੇਲ ਜਾਂ ਕਿਸੇ ਹੋਰ ਰਸਾਇਣਾਂ ਤੋਂ ਜ਼ਹਿਰ ਚੜ੍ਹਿਆ ਹੋਵੇ, ਤਾਂ ਜ਼ਹਿਰ ਦੀ ਕਿਸਮ ਦਰਜ ਕਰੋ;</span>
<span style="color:blue"> ● ਜੇਕਰ ਡੁੱਬਣਾ ਸੀ, ਤਾਂ ਉਹ ਥਾਂ ਦਰਜ ਕਰੋ ਜਿੱਥੇ ਡੁੱਬਣ ਦੀ ਘਟਨਾ ਹੋਈ - ਨਦੀ / ਝੀਲ / ਸਮੁੰਦਰ / ਸਵੀਮਿੰਗ ਪੂਲ, ਆਦਿ;</span>
<span style="color:blue"> ● ਜੇਕਰ ਸੜਨ / ਅੱਗ ਨਾਲ ਸੱਟ ਲੱਗੀ ਸੀ, ਤਾਂ ਸੜਨ ਨਾਲ ਪ੍ਰਭਾਵਿਤ ਸਰੀਰ ਦੇ ਸਾਰੇ ਅੰਗਾਂ ਨੂੰ ਦਰਜ ਕਰੋ ਅਤੇ ਇਹ ਵੀ ਕਿ ਸੜਨਾ ਕਿਵੇਂ ਹੋਇਆ;</span>
<span style="color:blue"> ● ਜੇਕਰ ਕੁਦਰਤੀ ਆਫ਼ਤ ਨਾਲ ਸੱਟ ਲੱਗੀ ਸੀ, ਤਾਂ ਕੁਦਰਤੀ ਆਫ਼ਤ ਦੀ ਕਿਸਮ ਦਰਜ ਕਰੋ (ਅਸਮਾਨੀ ਬਿਜਲੀ, ਹੜ੍ਹ, ਭੂਚਾਲ, ਆਦਿ)। </span>
<span style="color:blue"> ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਬਾਰੇ ਵਾਧੂ ਜਾਣਕਾਰੀਆਂ</span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਵਿੱਚ ਜਨਮ ਤੋਂ ਹੀ ਕੋਈ ਨੁਕਸ ਸੀ, ਤਾਂ ਸਰੀਰ ਦੇ ਅੰਗ(ਅੰਗਾਂ) ਦਾ ਵਰਣਨ ਕਰੋ ਅਤੇ ਇਹ ਕਿਵੇਂ ਦਿਖਾਈ ਦਿੰਦਾ ਸੀ, ਅਤੇ/ਜਾਂ ਕੀ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੇ ਗੁਪਤ ਅੰਗ ਅਸਪਸ਼ਟ ਸਨ (ਜਨਮ ਤੋਂ ਲਿੰਗ ਭੇਦ ਸਪੱਸ਼ਟ ਨਹੀਂ ਸੀ)। </span>
<span style="color:blue"> ● ਜੇਕਰ ਤੁਸੀਂ ਤੁਹਾਨੂੰ ਦੱਸਿਆ ਗਿਆ ਜਨਮ ਸਮੇਂ ਦਾ ਭਾਰ ਦਰਜ ਕੀਤਾ ਹੈ ਅਤੇ ਇਹ ਖ਼ੁਦ ਦੱਸਿਆ ਗਿਆ ਸੀ (ਰਿਕਾਰਡਾਂ ਤੋਂ ਪੁਸ਼ਟੀ ਨਹੀਂ ਕੀਤੀ ਗਈ), ਤਾਂ ਇੱਥੇ ਦਰਜ ਕਰੋ ਕਿ ਜਨਮ ਸਮੇਂ ਦਾ ਭਾਰ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦੁਆਰਾ ਦੱਸਿਆ ਗਿਆ ਸੀ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਤੰਦਰੁਸਤ ਜਾਪਦਾ ਸੀ ਅਤੇ ਅਚਾਨਕ ਮੌਤ ਹੋ ਗਈ (ਆਮ ਸਿਹਤ ਠੀਕ ਹੋਣ ਦੇ 24 ਘੰਟਿਆਂ ਦੇ ਅੰਦਰ ਅਣਕਿਆਸੇ ਢੰਗ ਨਾਲ) ਅਤੇ ਮੌਤ ਬਾਰੇ ਕੋਈ ਹੋਰ ਵੇਰਵੇ ਹਨ, ਤਾਂ ਉਹਨਾਂ ਨੂੰ ਦਰਜ ਕਰੋ (ਜਿਵੇਂ ਕਿ ਨੀਂਦ ਦੌਰਾਨ ਹੋਈ)। ਕੁਝ ਮਾਮਲਿਆਂ ਵਿੱਚ, ਇਹ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਦੁਆਰਾ ਦਿੱਤੀ ਗਈ ਮੁੱਖ ਜਾਣਕਾਰੀ ਹੋ ਸਕਦੀ ਹੈ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੇ ਹਾਲ ਹੀ ਵਿੱਚ ਸਿਹਤ ਸੰਬੰਧੀ ਫੇਰੀ ਕੀਤੀ ਸੀ, ਤਾਂ ਪ੍ਰਸ਼ਨਾਵਲੀ ਦੇ ਖੁੱਲ੍ਹੇ ਵੇਰਵੇ ਵਾਲੇ ਭਾਗ ਵਿੱਚ ਬਿਮਾਰੀ ਦੀ ਪਛਾਣ, ਲੈਬਾਰਟਰੀ ਟੈਸਟਾਂ ਅਤੇ ਇਲਾਜ ਆਦਿ ਦੇ ਕੋਈ ਵੀ ਵੇਰਵੇ ਨੋਟ ਕਰੋ।</span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਲਈ ਸਿਹਤ ਸੇਵਾਵਾਂ ਜਾਂ ਮੌਤ ਦੇ ਕਾਰਨ ਬਾਰੇ ਦਿੱਤੀਆਂ ਗਈਆਂ ਡਾਕਟਰੀ ਰਾਵਾਂ 'ਤੇ ਕੋਈ ਵਾਧੂ ਜਾਣਕਾਰੀ ਹੈ, ਜਿਸ ਨੇ ਆਪਣੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਡਾਕਟਰੀ ਦੇਖਭਾਲ ਲਈ ਹੋ ਸਕਦੀ ਹੈ, ਤਾਂ ਉਸ ਨੂੰ ਇੱਥੇ ਦਰਜ ਕਰੋ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਨੂੰ ਨੱਕ ਰਾਹੀਂ ਇਲਾਜ ਜਾਂ ਭੋਜਨ ਦਿੱਤਾ ਗਿਆ ਸੀ ਜਾਂ ਇਸਦੀ ਲੋੜ ਸੀ, ਤਾਂ ਪੁੱਛੋ ਕਿ ਨਲੀ ਰਾਹੀਂ ਕਿੰਨੇ ਸਮੇਂ ਤੱਕ ਖੁਰਾਕ ਦਿੱਤੀ ਗਈ ਸੀ ਅਤੇ ਕੀ ਮੌਤ ਤੋਂ ਪਹਿਲਾਂ ਨਲੀ ਲੱਗੀ ਹੋਈ ਸੀ, ਅਤੇ ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਇੱਥੇ ਦਰਜ ਕਰੋ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦੀ ਗਰਦਨ 'ਤੇ ਕੋਈ ਗੰਢਾਂ ਮੌਜੂਦ ਸਨ, ਜੇਕਰ ਗੰਢ ਦੇ ਡਾਕਟਰੀ ਕਾਰਨ ਬਾਰੇ ਕੋਈ ਰਾਏ ਸੀ ਅਤੇ ਉਸਨੇ ਇਲਾਜ ਕਰਵਾਇਆ ਸੀ, ਤਾਂ ਸੰਬੰਧਿਤ ਜਾਣਕਾਰੀ ਇੱਥੇ ਦਰਜ ਕਰੋ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਮ੍ਰਿਤਕ ਵਿਅਕਤੀ ਦਾ ਅਪਰੇਸ਼ਨ ਹੋਇਆ ਸੀ, ਤਾਂ ਜਵਾਬ ਦੇਣ ਵਾਲੇ ਤੋਂ ਪੁੱਛੋ ਕਿ ਕੀ ਉਹ ਉਸ ਡਾਕਟਰੀ ਸਥਿਤੀ (ਜਿਵੇਂ ਕਿ ਕੈਂਸਰ, ਪੇਟ ਦਾ ਜ਼ਖ਼ਮ (ਛਾਲਾ), ਦਿਲ ਦੀ ਬਿਮਾਰੀ, ਆਦਿ) ਬਾਰੇ ਜਾਣਦਾ ਹੈ ਜੋ ਅਪਰੇਸ਼ਨ ਦਾ ਕਾਰਨ ਸੀ; ਸੰਬੰਧਿਤ ਵੇਰਵੇ ਇੱਥੇ ਨੋਟ ਕਰੋ।</span>
<span style="color:blue"> ਮਾਵਾਂ ਅਤੇ ਜਣੇਪੇ ਸੰਬੰਧੀ ਜਾਣਕਾਰੀ</span>
<span style="color:blue"> ● ਮਰੇ ਹੋਏ ਜੰਮੇ ਬੱਚਿਆਂ ਅਤੇ ਨਵਜੰਮੇ ਬੱਚਿਆਂ ਦੀਆਂ ਮੌਤਾਂ ਲਈ, ਗਰਭ ਅਵਸਥਾ, ਜਣੇਪੇ ਦੀਆਂ ਪੀੜਾਂ ਅਤੇ ਜਣੇਪੇ ਦੇ ਕੋਈ ਵੀ ਵੇਰਵੇ ਦਰਜ ਕਰੋ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਜਣੇਪੇ ਲਈ ਪਾਣੀ ਦੀ ਥੈਲੀ ਫਟੀ ਸੀ, ਅਤੇ ਪਾਣੀ ਅਸਾਧਾਰਨ ਸੀ, ਤਾਂ ਕੋਈ ਵੀ ਵੇਰਵਾ ਇੱਥੇ ਦਰਜ ਕਰੋ। </span>
<span style="color:blue"> ● ਜੇਕਰ ਮਾਂ ਦੀ ਮੌਤ ਹੋ ਗਈ ਅਤੇ ਤੁਹਾਨੂੰ ਕੋਈ ਵਾਧੂ ਜਾਣਕਾਰੀ ਮਿਲੀ, ਤਾਂ ਤੁਸੀਂ ਮਾਂ ਦੀ ਮੌਤ ਬਾਰੇ ਜੋ ਵੀ ਜਾਣਿਆ ਹੈ ਉਸ ਨੂੰ ਦਰਜ ਕਰੋ (ਜਿਵੇਂ ਕਿ ਜਣੇਪੇ ਦੇ ਸੰਬੰਧ ਵਿੱਚ ਮੌਤ ਦਾ ਸਮਾਂ, ਲੱਛਣ, ਆਦਿ)।</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue"> Ask the respondents to tell about the events that caused the death. You will read this, “Thank you for your information. Now could you please tell in your own words about the events that caused the death?” During the response, record detailed written notes of the things stated or make an audio recording of the response if the option is available. Ensure that key points such as signs and symptoms, timing of seeking care, and any points that need clarification are recorded. If using an electronic data system (such as O.D.K.), enter the notes into the electronic system after completing the interview. Once the respondent completes the initial response, ask for further information as needed:</span>
<span style="color:blue"> ● Recognition of symptoms (when the first symptoms were recognized, what other symptoms they had, when the respondent/family realized that the condition was serious, who recognized the first and most serious symptoms);</span>
<span style="color:blue"> ● Timing (how long it took from the first symptoms until realizing the condition had become serious); </span>
<span style="color:blue"> ● Steps/actions taken inside the home and outside the home (how long after the first symptom(s) and serious symptom(s) any action was taken, what actions were taken, whether any treatment was given, which treatment, who made the decision to seek or not seek care, the reason for this action, if care was not sought outside the home - why?)</span>
<span style="color:blue"> ● Transport (time taken from deciding to seek care outside the home until getting a vehicle, type of transport used to reach the first level of care and any potential referral (sending to a bigger hospital), time taken during transport, any delay that occurred before reaching care). </span>
<span style="color:blue"> ● Health worker's behavior/conduct (advice given, treatment given, how long it took to receive care after reaching health care services, complete history of referral (sending to a bigger hospital), time of referral, time taken traveling to and between hospitals, reasons for not going on referral or delaying, experience of referral).</span>
<span style="color:blue"> When trying to identify suspected deaths due to COVID-19, the open narrative/description can be very useful for bringing out important details and information that are not covered in the closed-questions section of the Verbal Autopsy (V.A.) questionnaire. For guidance on useful questions that can be used to probe respondents for appropriate information regarding COVID-19, see the P.C.V.A. (review by physician) guidance manual (which will be made available on the W.H.O. Verbal Autopsy (V.A.) standards webpage). The checklist below provides a list of additional points that can be included in the open narrative if they come up in the interview. You may also write other additional points, even if they are not included in the checklist. </span>
<span style="color:blue"> Checklist of additional points to record in the open narrative space</span>
<span style="color:blue"> ● If there is any official police or medico-legal opinion regarding the cause of death - given by local authorities (usually for accidents or injuries). Additional information about injuries: if the family reported any injury, record the specific details of the injury (type, mechanism/manner, place of incident, and affected parts of the body that were injured);</span>
<span style="color:blue"> ● If it was a self-inflicted injury, even if you did not ask, record it;</span>
<span style="color:blue"> ● If it was an accident in a mode of transport other than road, such as a fatal injury from a train / boat / airplane, record it; </span>
<span style="color:blue"> ● If it was due to a fall, record those parts of the body where the injury occurred; </span>
<span style="color:blue"> ● If poisoned by pesticides, kerosene, or any other chemicals, record the type of poison;</span>
<span style="color:blue"> ● If it was drowning, record the place where the drowning incident occurred - river / lake / sea / swimming pool, etc.;</span>
<span style="color:blue"> ● If injured by burns / fire, record all parts of the body affected by burning and also how the burning occurred;</span>
<span style="color:blue"> ● If injured by a natural disaster, record the type of natural disaster (lightning, flood, earthquake, etc.). </span>
<span style="color:blue"> Additional information about the deceased person</span>
<span style="color:blue"> ● If the deceased person had any defect from birth, describe the body part(s) and how it looked, and/or whether the deceased person's private parts/genitalia were ambiguous (sex distinction was not clear from birth). </span>
<span style="color:blue"> ● If you recorded a birth weight told to you and it was self-reported (not confirmed from records), record here that the birth weight was reported by the respondent. </span>
<span style="color:blue"> ● If the deceased person appeared healthy and died suddenly (unexpectedly within 24 hours of normal good health) and there are any other details about the death, record them (e.g., occurred during sleep). In some cases, this may be the main information provided by the respondent. </span>
<span style="color:blue"> ● If the deceased person recently had a health-related visit, note any details of diagnosis/identification of illness, laboratory tests, and treatment, etc., in the open narrative section of the questionnaire.</span>
<span style="color:blue"> ● If there is any additional information on health services or medical opinions given about the cause of death for the deceased person, who may have received medical care before their death, record it here. </span>
<span style="color:blue"> ● If the deceased person was given or needed treatment or food through the nose [nasogastric tube], ask how long feeding was given through the tube and whether the tube was in place before death, and record relevant information here. </span>
<span style="color:blue"> ● If any lumps/swellings were present on the deceased person's neck, if there was any opinion about the medical cause of the lump and he/she received treatment, record relevant information here. </span>
<span style="color:blue"> ● If the deceased person had an operation, ask the respondent whether he/she knows about the medical condition (such as cancer, stomach wound (ulcer), heart disease, etc.) that was the reason for the operation; note relevant details here.</span>
<span style="color:blue"> Maternal and delivery-related information</span>
<span style="color:blue"> ● For stillborn babies and newborn deaths, record any details of pregnancy, labor pains, and delivery. </span>
<span style="color:blue"> ● If the bag of waters ruptured for delivery, and the fluid/water was abnormal, record any detail here. </span>
<span style="color:blue"> ● If the mother died and you obtained any additional information, record whatever you learned about the mother's death (such as timing of death in relation to delivery, symptoms, etc.).</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Incomplete checklist bullets + grammar + raw Latin: bullets 2–3 under `'ਖੁੱਲ੍ਹੇ ਵੇਰਵੇ ਵਾਲੀ ਥਾਂ \'ਤੇ ਦਰਜ ਕਰਨ ਲਈ ਵਾਧੂ ਨੁਕਤਿਆਂ ਦੀ ਚੈੱਕਲਿਸਟ'` (`'ਜੇਕਰ ਇਹ ਆਪਣੇ ਆਪ ਨੂੰ ਪਹੁੰਚਾਈ ਗਈ ਸੱਟ ਸੀ...'`, `'ਜੇਕਰ ਇਹ ਸੜਕ ਤੋਂ ਇਲਾਵਾ...'`) lack a main recording verb (`'ਤਾਂ ਇਸਨੂੰ ਦਰਜ ਕਰੋ'`), writes ungrammatical `'ਮੌਤ ਦਾ ਕਾਰਨ ਸੰਬੰਧੀ/ਬਾਰੇ'`, and retains raw `'ODK'`, `'VA'`, `'PCVA'`, `'WHO VA'`. Retains raw English/Latin token(s) `ODK, VA, PCVA, WHO` inside Gurmukhi string; localize/transliterate into Punjabi Gurmukhi script. (BT note: Latin 'VA', 'PCVA', 'WHO VA' retained; also checklist bullets 1-3 under 'ਖੁੱਲ੍ਹੇ ਵੇਰਵੇ ਵਾਲੀ ਥਾਂ 'ਤੇ ਦਰਜ ਕਰਨ ਲਈ ਵਾਧੂ ਨੁਕਤਿਆਂ ਦੀ ਚੈੱਕਲਿਸਟ' are incomplete 'ਜੇਕਰ...' ('If...') clauses missing a main recording verb ('ਤਾਂ ਇਸਨੂੰ ਦਰਜ ਕਰੋ').) [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

### M384. `question / Id10277 / label`
- **Item:** `question / Id10277 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10277) Did the baby's body become stiff, with the back arched backwards?`
- **Previous Text:** `(Id10277) ਕੀ ਬੱਚੇ ਦਾ ਸਰੀਰ ਆਕੜ ਗਿਆ ਸੀ ਅਤੇ ਪਿੱਠ ਪਿੱਛੇ ਵੱਲ ਮੁੜ ਗਈ ਸੀ?`
- **Blind Back-Translation (Before):** `(Id10277) Did the baby's body stiffen up and the back arch backward?`
- **Corrected Text:** `(Id10277) ਕੀ ਬੱਚੇ ਦਾ ਸਰੀਰ ਆਕੜ ਗਿਆ ਸੀ ਅਤੇ ਪਿੱਠ ਪਿੱਛੇ ਵੱਲ ਧਨੁਸ਼ (ਕਮਾਨ) ਵਾਂਗ ਮੁੜ ਗਈ ਸੀ?`
- **Verified Back-Translation (After):** `(Id10277) Did the child's body stiffen and the back bend/arch backward like a bow?`
- **Clinical / Verbal Autopsy Rationale:** Round 2: align label with guidance_hint bow-arching idiom 'ਧਨੁਸ਼ (ਕਮਾਨ) ਵਾਂਗ'. [Flagged `needs_native_clinician_check=true` for native Punjabi clinician sign-off.]

## Part 2: Queued Human/Site Corrections (`source = imported / edited`, 0 items)

No `imported` or `edited` human rows exist for Punjabi (`pa`) in `MapInstrumentTranslations` (`0 / 1,633`). All `1,633` rows are `machine`-sourced (`MasInstrumentLocales` remains `draft`, `is_active=False`, `version=0`), and [`pa_human_corrections.json`](./pa_human_corrections.json) is intentionally `[]` (`apply-corrections` dry-run: `would apply 0, already 0, skipped (changed since) 0, failed 0`).
