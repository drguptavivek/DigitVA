# Sinhala (`si`) WHO 2022 VA Linguistic Validation — Corrections & Rationale

- **Instrument:** `WHO_2022_VA`
- **Locale:** `si` (Sinhala) — SEAR Wave 2 / 11
- **Validation Date:** `2026-12-13`
- **Scope:** Complete row-by-row audit record of all **399** modified items out of **1,633** reference items (**379** modified pre-fix discrepancies + **20** Rule #33 / code-alignment rows; note `5` `discrepancies.json` anchors — `Id10148_b|hint`, `Id10182_a|constraint_message`, `Id10274_a|constraint_message`, `Id10479|constraint_message`, and `mother_deliv|label` — already equaled the canonical/Rule #88 target in dev DB with `0` edits required, so **404 / 404** items passed post-fix blind back-translation in `verified_after_bt.json`; **0** missing items).
- **Source Separation & DB State:**
  - **Part 1 — Machine Draft Fixes Applied (`source = machine`):** **399** items (**379** modified discrepancies + **20** alignment rows) updated directly in dev DB `MapInstrumentTranslations` (backed up in `scratch/lv_si/db_backup_si.json`; `MasInstrumentLocales` remains `draft`, `is_active=False`, `version=0`; verified 1,633/1,633 machine rows pass `validate_translation_text`, `script_ok('si')`, `0` Sinhala digits `෦-෯`, `0` legacy-font mojibake `U+0D84`/`U+0D8E`/`U+0DBF`/`U+02DB`, `0` disallowed Latin tokens, `${...}` and HTML tag parity, `0` forensic `මරණ පරීක්ෂණ` outside `doris_autopsy_*`, and exact ASCII `Id######` parity; source manifest: [`si_machine_fixes.json`](./si_machine_fixes.json)).
  - **Part 2 — Queued Human/Site Corrections (`source = imported / edited`):** **0** items (all `1,633` Sinhala rows in dev DB are `machine`-drafted; [`si_human_corrections.json`](./si_human_corrections.json) is empty `[]`, and `apply-corrections WHO_2022_VA` dry-run passes: `would apply 0, already 0, skipped (changed since) 0, failed 0`).
- **Post-Fix Verification:** **404 / 404** items verified `PASS` in blinded post-fix back-translation (**32** clinical/obstetric/Say-It-Aloud `machine` items flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off prior to promotion out of `draft`; `distinct_variants == 1` across repeated choice labels per Rule #33).

## Summary Counts

| Group | Total Items | Pass (Pre-Fix) | Pre-Fix Defects | `CRITICAL_SEMANTIC` | `CLINICAL_VA_CONTEXT` | `MECHANICAL_DEFECT` | `GLOSSARY_REGISTER` | Total Fixes (incl. Alignments) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Machine (`machine`) — Applied in Dev DB | 1,633 | 1,249 (76.48%) | 384* | 95 | 79 | 100 | 110 | **399** *(379 modified + 20 alignments)* |
| Human (`imported` / `edited`) — Queued | 0 | — | 0 | 0 | 0 | 0 | 0 | **0** (`[]`) |
| **Total (`si`)** | **1,633** | **1,249 (76.48%)** | **384*** | **95** | **79** | **100** | **110** | **399** *(404/404 verified)* |

> *\*`Id10148_b|hint`, `Id10182_a|constraint_message`, `Id10274_a|constraint_message`, `Id10479|constraint_message`, and `mother_deliv|label` (`machine`) were listed in `discrepancies.json` as canonical/Rule #88 anchors; their live DB text already matched the target verbatim (`0` edits required, verified `PASS` in `verified_after_bt.json`).* 

## Part 1: Machine Draft Fixes Applied (`source = machine`, 399 items)

### M1. `question / Id10017 / guidance_hint`
- **Item:** `question / Id10017 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Verify the name(s) of the deceased in the paperwork/electronic list on the assigned verbal autopsy case with what is reported by the respondent. If it is inconsistent, report this to the supervisor. If the name is consistent, record the name (if using paper form ensure it is legible). In Id10017 you are asked for the first or given name(s) of the deceased. In Id10018 you are asked for the surname(s) (or family name(s)) (i.e., multiple names can be added) of the deceased. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">පවරා ඇති වාචික මරණ පරීක්ෂණ සිද්ධියට අදාළ ලියකියවිලිවල/විද්‍යුත් ලැයිස්තුවේ ඇති මියගිය පුද්ගලයාගේ නම(නම්), පිළිතුරු දෙන පුද්ගලයා පවසන නම සමඟ ගැළපේදැයි තහවුරු කරගන්න. එය නොගැළපේ නම්, ඒ බව අධීක්ෂකවරයාට දන්වන්න. නම ගැළපේ නම්, නම සටහන් කරන්න (කඩදාසි පෝරමයක් භාවිතා කරන්නේ නම් එය පැහැදිලිව කියවිය හැකි බවට සහතික වන්න). Id10017 හිදී ඔබෙන් මියගිය පුද්ගලයාගේ මුල් නම හෝ භාවිත නම(නම්) අසනු ලැබේ. Id10018 හිදී ඔබෙන් මියගිය පුද්ගලයාගේ වාසගම(නම්) (හෝ පවුලේ නම(නම්)) (එනම් නම් කිහිපයක් එකතු කළ හැක) අසනු ලැබේ. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Confirm whether the name(s) of the deceased person in the documents/electronic list pertaining to the assigned Verbal Autopsy case match the name stated by the respondent. If it does not match, inform the supervisor about that. If the name matches, record the name (if using a paper form, make sure it is clearly legible). At Id10017 you are asked for the deceased person's first name or used/given name(s). At Id10018 you are asked for the deceased person's surname(s) (or family name(s)) (i.e. several names can be added). </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ඔබට පවරා ඇති මරණයට හේතුව පිළිබඳ වාචික විමසීමේ සිද්ධියට අදාළ ලිපි ලේඛනවල/විද්‍යුත් ලැයිස්තුවේ ඇති මියගිය පුද්ගලයාගේ නම(නම්), පිළිතුරු දෙන පුද්ගලයා පවසන නම සමඟ සසඳා තහවුරු කරගන්න. ඒවා නොගැළපේ නම්, ඒ බව අධීක්ෂකවරයාට දන්වන්න. නම ගැළපේ නම්, නම සටහන් කරන්න (කඩදාසි පෝරමයක් භාවිත කරන්නේ නම් එය පැහැදිලිව කියවිය හැකි බවට සහතික වන්න). Id10017 හිදී ඔබෙන් මියගිය පුද්ගලයාගේ මුල් නම හෝ භාවිත නම(නම්) විමසනු ලැබේ. Id10018 හිදී ඔබෙන් මියගිය පුද්ගලයාගේ වාසගම(නම්) (හෝ පවුලේ නම(නම්)) විමසනු ලැබේ (එනම් නම් කිහිපයක් එකතු කළ හැක). </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Compare and verify the deceased person's name(s) in the documents/electronic list pertaining to the cause-of-death verbal autopsy case assigned to you with the name stated by the respondent. If they do not match, inform the supervisor. If the name matches, record the name (if using a paper form, ensure that it is clearly legible). At Id10017 you are asked for the deceased person's first name or given/used name(s). At Id10018 you are asked for the deceased person's surname(s) (or family name(s)) (meaning multiple names can be added). </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Replace forensic inquest calque with respectful VA inquiry phrasing and converge `Id10017`/`Id10018` per Rule #33. VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M2. `question / Id10018 / guidance_hint`
- **Item:** `question / Id10018 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Verify the name(s) of the deceased in the paperwork/electronic list on the assigned verbal autopsy case with what is reported by the respondent. If it is inconsistent, report this to the supervisor. If the name is consistent, record the name (if using paper form ensure it is legible). In Id10017 you are asked for the first or given name(s) of the deceased. In Id10018 you are asked for the surname(s) (or family name(s)) (i.e., multiple names can be added) of the deceased. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ඔබට පවරා ඇති වාචික මරණ පරීක්ෂණ සිද්ධියට අදාළ ලිපි ලේඛනවල/විද්‍යුත් ලැයිස්තුවේ ඇති මියගිය පුද්ගලයාගේ නම(නම්), පිළිතුරු දෙන පුද්ගලයා පවසන නම සමඟ සසඳා තහවුරු කරගන්න. ඒවා නොගැළපේ නම්, ඒ බව අධීක්ෂකවරයාට දන්වන්න. නම ගැළපේ නම්, නම සටහන් කරන්න (මුද්‍රිත පෝරමයක් භාවිතා කරන්නේ නම් එය කියවිය හැකි පරිදි පැහැදිලිව ලියන්න). Id10017 හිදී ඔබෙන් මියගිය පුද්ගලයාගේ මුල් නම (හෝ තැබූ නම) විමසනු ලැබේ. Id10018 හිදී ඔබෙන් මියගිය පුද්ගලයාගේ පෙළපත් නාමය (හෝ වාසගම/පවුලේ නම) විමසනු ලැබේ (එනම්, නම් කිහිපයක් එකතු කළ හැක). </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Compare and confirm whether the name(s) of the deceased person in the documents/electronic list pertaining to the Verbal Autopsy case assigned to you match the name stated by the respondent. If they do not match, inform the supervisor about that. If the name matches, record the name (if using a printed form, write clearly so it is legible). At Id10017 you are asked for the deceased person's first name (or given name). At Id10018 you are asked for the deceased person's lineage name (or surname/family name) (i.e., several names can be added). </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ඔබට පවරා ඇති මරණයට හේතුව පිළිබඳ වාචික විමසීමේ සිද්ධියට අදාළ ලිපි ලේඛනවල/විද්‍යුත් ලැයිස්තුවේ ඇති මියගිය පුද්ගලයාගේ නම(නම්), පිළිතුරු දෙන පුද්ගලයා පවසන නම සමඟ සසඳා තහවුරු කරගන්න. ඒවා නොගැළපේ නම්, ඒ බව අධීක්ෂකවරයාට දන්වන්න. නම ගැළපේ නම්, නම සටහන් කරන්න (කඩදාසි පෝරමයක් භාවිත කරන්නේ නම් එය පැහැදිලිව කියවිය හැකි බවට සහතික වන්න). Id10017 හිදී ඔබෙන් මියගිය පුද්ගලයාගේ මුල් නම හෝ භාවිත නම(නම්) විමසනු ලැබේ. Id10018 හිදී ඔබෙන් මියගිය පුද්ගලයාගේ වාසගම(නම්) (හෝ පවුලේ නම(නම්)) විමසනු ලැබේ (එනම් නම් කිහිපයක් එකතු කළ හැක). </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Compare and verify the deceased person's name(s) in the documents/electronic list pertaining to the cause-of-death verbal autopsy case assigned to you with the name stated by the respondent. If they do not match, inform the supervisor. If the name matches, record the name (if using a paper form, ensure that it is clearly legible). At Id10017 you are asked for the deceased person's first name or given/used name(s). At Id10018 you are asked for the deceased person's surname(s) (or family name(s)) (meaning multiple names can be added). </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Replace forensic inquest calque with respectful VA inquiry phrasing and converge `Id10017`/`Id10018` per Rule #33. VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M3. `question / Id10023_a / guidance_hint`
- **Item:** `question / Id10023_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The death information from the paperwork on the assigned verbal autopsy should have this information. You should still ask the respondent and then record their response for the date of death using the day/month/year (dd/mm/yyyy) format. This will be a calendar format for ODK, so you will need to put in the full date. For the paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, record the year of death. If the deceased was a stillborn baby, enter the date of delivery as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate, child or adult. Therefore, be very careful in completing the date of birth and date of death. If you make a mistake in the date of birth or death you will fill in a wrong questionnaire. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">පැවරුණු වාචික මරණ පරීක්ෂණයට අදාළ ලියකියවිලිවල මෙම තොරතුරු අඩංගු විය යුතුය. එසේ වුවද ඔබ පිළිතුරු දෙන පුද්ගලයාගෙන් ඒ පිළිබඳව විමසා, මරණ දිනය සඳහා ඔවුන් ලබා දෙන පිළිතුර දිනය/මාසය/වසර (දිදි/මාමා/වවවව) ආකෘතියෙන් සටහන් කරගත යුතුය. ODK සඳහා මෙය දින දර්ශන ආකෘතියක් වන බැවින්, ඔබට සම්පූර්ණ දිනය ඇතුළත් කිරීමට සිදුවේ. මුද්‍රිත ප්‍රශ්නාවලිය සඳහා, ඔබ ලබා දී ඇති කොටු සම්පූර්ණ කළ යුතුය. ඔවුන්ට නිශ්චිත දිනය පිළිබඳව විශ්වාසයක් නොමැති නම්, මරණය සිදුවූ වසර සටහන් කරන්න. මියගිය පුද්ගලයා මළ දරු උපතක් නම්, දරු ප්‍රසූතිය සිදුවූ දිනය මරණ දිනය ලෙස ඇතුළත් කරන්න. ඔබ උපන් සම්පූර්ණ දිනය සහ සම්පූර්ණ මරණ දිනය සටහන් කර ඇත්නම්, ඉලෙක්ට්‍රොනික උපාංගය මඟින් වයස් කාණ්ඩ තුනෙන් (නවජන්ම, ළමා හෝ වැඩිහිටි) අදාළ ප්‍රශ්නාවලිය ස්වයංක්‍රීයව තෝරා ගනු ඇත. එබැවින්, උපන් දිනය සහ මරණ දිනය සම්පූර්ණ කිරීමේදී ඉතා ප්‍රවේශම් වන්න. ඔබ උපන් දිනයේ හෝ මරණ දිනයේ දෝෂයක් සිදු කළහොත්, ඔබ වැරදි ප්‍රශ්නාවලියක් පුරවනු ඇත. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This information should be contained in the documents pertaining to the assigned Verbal Autopsy. Even so, you must ask the respondent about it and record the answer they give for the date of death in the day/month/year (dd/mm/yyyy in Sinhala initials දිදි/මාමා/වවවව) format. Because for ODK this is a calendar format, you will have to enter the full date. For the printed questionnaire, you must fill in the provided boxes. If they are unsure about the exact date, record the year in which the death occurred. If the deceased person is a stillbirth, enter the date delivery occurred as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the relevant questionnaire out of the three age groups (neonate, child, or adult). Therefore, be very careful when completing the date of birth and date of death. If you make an error in the date of birth or date of death, you will fill out a wrong questionnaire. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">පැවරුණු මරණයට හේතුව පිළිබඳ වාචික විමසීමට අදාළ ලියකියවිලිවල මෙම තොරතුරු අඩංගු විය යුතුය. එසේ වුවද ඔබ පිළිතුරු දෙන පුද්ගලයාගෙන් ඒ පිළිබඳව විමසා, මරණ දිනය සඳහා ඔවුන් ලබා දෙන පිළිතුර දිනය/මාසය/වසර (දිදි/මාමා/වවවව) ආකෘතියෙන් සටහන් කරගත යුතුය. ඕ.ඩී.කේ. සඳහා මෙය දින දර්ශන ආකෘතියක් වන බැවින්, ඔබට සම්පූර්ණ දිනය ඇතුළත් කිරීමට සිදුවේ. මුද්‍රිත ප්‍රශ්නාවලිය සඳහා, ඔබ ලබා දී ඇති කොටු සම්පූර්ණ කළ යුතුය. ඔවුන්ට නිශ්චිත දිනය පිළිබඳව විශ්වාසයක් නොමැති නම්, මරණය සිදුවූ වසර සටහන් කරන්න. මියගිය පුද්ගලයා මළ දරු උපතක් නම්, දරු ප්‍රසූතිය සිදුවූ දිනය මරණ දිනය ලෙස ඇතුළත් කරන්න. ඔබ උපන් සම්පූර්ණ දිනය සහ සම්පූර්ණ මරණ දිනය සටහන් කර ඇත්නම්, ඉලෙක්ට්‍රොනික උපාංගය මඟින් වයස් කාණ්ඩ තුනෙන් (නවජන්ම, ළමා හෝ වැඩිහිටි) අදාළ ප්‍රශ්නාවලිය ස්වයංක්‍රීයව තෝරා ගනු ඇත. එබැවින්, උපන් දිනය සහ මරණ දිනය සම්පූර්ණ කිරීමේදී ඉතා ප්‍රවේශම් වන්න. ඔබ උපන් දිනයේ හෝ මරණ දිනයේ දෝෂයක් සිදු කළහොත්, ඔබ වැරදි ප්‍රශ්නාවලියක් පුරවනු ඇත. </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The documents pertaining to the assigned cause-of-death verbal autopsy should contain this information. Nevertheless, you must ask the respondent about it and record the answer they give for the date of death in the day/month/year (DD/MM/YYYY) format. Because this is a calendar format for O.D.K., you will have to enter the full date. For the printed questionnaire, you must fill in the provided boxes. If they are unsure about the exact date, record the year in which the death occurred. If the deceased person is a stillbirth, enter the date delivery occurred as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the relevant questionnaire out of the three age groups (neonatal, child, or adult). Therefore, be very careful when completing the date of birth and date of death. If you make an error in the date of birth or date of death, you will fill out a wrong questionnaire. </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Replace forensic inquest calque and raw Latin `ODK` cleanly across `Id10023_a`/`Id10023_b`. (BT note: Uses Sinhala letters දිදි/මාමා/වවවව for dd/mm/yyyy.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M4. `question / Id10023_b / guidance_hint`
- **Item:** `question / Id10023_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The death information from the paperwork on the assigned verbal autopsy should have this information. You should still ask the respondent and then record their response for the date of death using the day/month/year (dd/mm/yyyy) format. This will be a calendar format for ODK, so you will need to put in the full date. For the paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, record the year of death. If the deceased was a stillborn baby, enter the date of delivery as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate, child or adult. Therefore, be very careful in completing the date of birth and date of death. If you make a mistake in the date of birth or death you will fill in a wrong questionnaire. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">පැවරුණු වාචික මරණ පරීක්ෂණයට අදාළ ලියකියවිලිවල මෙම තොරතුරු අඩංගු විය යුතුය. එසේ වුවද ඔබ පිළිතුරු දෙන පුද්ගලයාගෙන් ඒ පිළිබඳව විමසා, මරණ දිනය සඳහා ඔවුන් ලබා දෙන පිළිතුර දිනය/මාසය/වසර (දිදි/මාමා/වවවව) ආකෘතියෙන් සටහන් කරගත යුතුය. ODK සඳහා මෙය දින දර්ශන ආකෘතියක් වන බැවින්, ඔබට සම්පූර්ණ දිනය ඇතුළත් කිරීමට සිදුවේ. මුද්‍රිත ප්‍රශ්නාවලිය සඳහා, ඔබ ලබා දී ඇති කොටු සම්පූර්ණ කළ යුතුය. ඔවුන්ට නිශ්චිත දිනය පිළිබඳව විශ්වාසයක් නොමැති නම්, මරණය සිදුවූ වසර සටහන් කරන්න. මියගිය පුද්ගලයා මළ දරු උපතක් නම්, දරු ප්‍රසූතිය සිදුවූ දිනය මරණ දිනය ලෙස ඇතුළත් කරන්න. ඔබ උපන් සම්පූර්ණ දිනය සහ සම්පූර්ණ මරණ දිනය සටහන් කර ඇත්නම්, ඉලෙක්ට්‍රොනික උපාංගය මඟින් වයස් කාණ්ඩ තුනෙන් (නවජන්ම, ළමා හෝ වැඩිහිටි) අදාළ ප්‍රශ්නාවලිය ස්වයංක්‍රීයව තෝරා ගනු ඇත. එබැවින්, උපන් දිනය සහ මරණ දිනය සම්පූර්ණ කිරීමේදී ඉතා ප්‍රවේශම් වන්න. ඔබ උපන් දිනයේ හෝ මරණ දිනයේ දෝෂයක් සිදු කළහොත්, ඔබ වැරදි ප්‍රශ්නාවලියක් පුරවනු ඇත. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This information should be contained in the documents pertaining to the assigned Verbal Autopsy. Even so, you must ask the respondent about it and record the answer they give for the date of death in the day/month/year (dd/mm/yyyy in Sinhala initials දිදි/මාමා/වවවව) format. Because for ODK this is a calendar format, you will have to enter the full date. For the printed questionnaire, you must fill in the provided boxes. If they are unsure about the exact date, record the year in which the death occurred. If the deceased person is a stillbirth, enter the date delivery occurred as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the relevant questionnaire out of the three age groups (neonate, child, or adult). Therefore, be very careful when completing the date of birth and date of death. If you make an error in the date of birth or date of death, you will fill out a wrong questionnaire. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">පැවරුණු මරණයට හේතුව පිළිබඳ වාචික විමසීමට අදාළ ලියකියවිලිවල මෙම තොරතුරු අඩංගු විය යුතුය. එසේ වුවද ඔබ පිළිතුරු දෙන පුද්ගලයාගෙන් ඒ පිළිබඳව විමසා, මරණ දිනය සඳහා ඔවුන් ලබා දෙන පිළිතුර දිනය/මාසය/වසර (දිදි/මාමා/වවවව) ආකෘතියෙන් සටහන් කරගත යුතුය. ඕ.ඩී.කේ. සඳහා මෙය දින දර්ශන ආකෘතියක් වන බැවින්, ඔබට සම්පූර්ණ දිනය ඇතුළත් කිරීමට සිදුවේ. මුද්‍රිත ප්‍රශ්නාවලිය සඳහා, ඔබ ලබා දී ඇති කොටු සම්පූර්ණ කළ යුතුය. ඔවුන්ට නිශ්චිත දිනය පිළිබඳව විශ්වාසයක් නොමැති නම්, මරණය සිදුවූ වසර සටහන් කරන්න. මියගිය පුද්ගලයා මළ දරු උපතක් නම්, දරු ප්‍රසූතිය සිදුවූ දිනය මරණ දිනය ලෙස ඇතුළත් කරන්න. ඔබ උපන් සම්පූර්ණ දිනය සහ සම්පූර්ණ මරණ දිනය සටහන් කර ඇත්නම්, ඉලෙක්ට්‍රොනික උපාංගය මඟින් වයස් කාණ්ඩ තුනෙන් (නවජන්ම, ළමා හෝ වැඩිහිටි) අදාළ ප්‍රශ්නාවලිය ස්වයංක්‍රීයව තෝරා ගනු ඇත. එබැවින්, උපන් දිනය සහ මරණ දිනය සම්පූර්ණ කිරීමේදී ඉතා ප්‍රවේශම් වන්න. ඔබ උපන් දිනයේ හෝ මරණ දිනයේ දෝෂයක් සිදු කළහොත්, ඔබ වැරදි ප්‍රශ්නාවලියක් පුරවනු ඇත. </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The documents pertaining to the assigned cause-of-death verbal autopsy should contain this information. Nevertheless, you must ask the respondent about it and record the answer they give for the date of death in the day/month/year (DD/MM/YYYY) format. Because this is a calendar format for O.D.K., you will have to enter the full date. For the printed questionnaire, you must fill in the provided boxes. If they are unsure about the exact date, record the year in which the death occurred. If the deceased person is a stillbirth, enter the date delivery occurred as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the relevant questionnaire out of the three age groups (neonatal, child, or adult). Therefore, be very careful when completing the date of birth and date of death. If you make an error in the date of birth or date of death, you will fill out a wrong questionnaire. </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Replace forensic inquest calque and raw Latin `ODK` cleanly across `Id10023_a`/`Id10023_b`. (BT note: Uses Sinhala letters දිදි/මාමා/වවවව for dd/mm/yyyy.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M5. `choice / select_18/hospital / label`
- **Item:** `choice / select_18/hospital / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Hospital`
- **Previous Text:** `රෝහලේදී`
- **Blind Back-Translation (Before):** `At the hospital`
- **Corrected Text:** `රෝහල`
- **Verified Back-Translation (After):** `Hospital`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Hospital`): converge to canonical `'රෝහල'`. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M6. `choice / select_18/other_health_facility / label`
- **Item:** `choice / select_18/other_health_facility / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Other health facility`
- **Previous Text:** `වෙනත් සෞඛ්‍ය මධ්‍යස්ථානයකදී`
- **Blind Back-Translation (Before):** `At another health center/facility`
- **Corrected Text:** `වෙනත් සෞඛ්‍ය මධ්‍යස්ථානයක්`
- **Verified Back-Translation (After):** `Another health facility`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Other health facility`): converge to canonical `'වෙනත් සෞඛ්‍ය මධ්‍යස්ථානයක්'`. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M7. `choice / select_18/home / label`
- **Item:** `choice / select_18/home / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Home`
- **Previous Text:** `නිවසේදී`
- **Blind Back-Translation (Before):** `At home`
- **Corrected Text:** `නිවස`
- **Verified Back-Translation (After):** `Home`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Home`): converge to canonical `'නිවස'`. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M8. `choice / select_18/other / label`
- **Item:** `choice / select_18/other / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Other`
- **Previous Text:** `වෙනත් ස්ථානයක`
- **Blind Back-Translation (Before):** `At another place`
- **Corrected Text:** `වෙනත්`
- **Verified Back-Translation (After):** `Other`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Other`): converge to canonical `'වෙනත්'`. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M9. `choice / select_18/DK / label`
- **Item:** `choice / select_18/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses colloquial 'දන්නේ නැත' (whereas select_58/DK & YES_NO_DK_REF/dk use 'නොදනී').) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M10. `question / Id10053 / hint`
- **Item:** `question / Id10053 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `මෙම තොරතුරු ලබාගත නොහැකි නම් “-“ ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `If this information cannot be obtained, enter “-“.`
- **Corrected Text:** `මෙම තොරතුරු නොමැති නම් "-" ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `If this information is not available, enter "-".`
- **Clinical / Verbal Autopsy Rationale:** Replace malformed smart quotes `“-“` with ASCII `"-"` and converge per Rule #33. (BT note: Uses two left smart quotes `“-“` (U+201C) instead of ASCII `"-"`.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M11. `question / social_group / hint`
- **Item:** `question / social_group / hint`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Ask neutrally. Never infer the answer from name, surname or appearance.`
- **Previous Text:** `මධ්‍යස්ථව විමසන්න. කිසිවිටෙකත් නම, වාසගම හෝ පෙනුම අනුව පිළිතුර අනුමාන නොකරන්න.`
- **Blind Back-Translation (Before):** `Ask neutrally. Never guess the answer according to name, surname, or appearance.`
- **Corrected Text:** `මධ්‍යස්ථව විමසන්න. කිසිවිටෙකත් නම, වාසගම හෝ බාහිර පෙනුම අනුව පිළිතුර අනුමාන නොකරන්න.`
- **Verified Back-Translation (After):** `Ask neutrally. Never guess the answer based on name, surname, or outward appearance.`
- **Clinical / Verbal Autopsy Rationale:** Converge `social_group`/`vulnerable_group` hints per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M12. `choice / SOCIAL_GROUP/ref / label`
- **Item:** `choice / SOCIAL_GROUP/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Prefer not to say`
- **Previous Text:** `ප්‍රකාශ කිරීමට අකමැතියි`
- **Blind Back-Translation (Before):** `Unwilling to state / Prefer not to say`
- **Corrected Text:** `පැවසීමට අකමැතියි`
- **Verified Back-Translation (After):** `Unwilling to say`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Prefer not to say`): converge to canonical `'පැවසීමට අකමැතියි'`. (BT note: ප්‍රකාශ කිරීමට අකමැතියි = unwilling to state.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M13. `choice / select_19/DK / label`
- **Item:** `choice / select_19/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M14. `choice / select_23/DK / label`
- **Item:** `choice / select_23/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M15. `choice / select_25/DK / label`
- **Item:** `choice / select_25/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M16. `question / vulnerable_group / hint`
- **Item:** `question / vulnerable_group / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Ask neutrally. Never infer the answer from name, surname or appearance.`
- **Previous Text:** `අපක්ෂපාතීව අසන්න. කිසි විටෙකත් නම, වාසගම හෝ බාහිර පෙනුම අනුව පිළිතුර නිගමනය නොකරන්න.`
- **Blind Back-Translation (Before):** `Ask impartially. Never conclude/infer the answer according to name, surname, or outward appearance.`
- **Corrected Text:** `මධ්‍යස්ථව විමසන්න. කිසිවිටෙකත් නම, වාසගම හෝ බාහිර පෙනුම අනුව පිළිතුර අනුමාන නොකරන්න.`
- **Verified Back-Translation (After):** `Ask neutrally. Never guess the answer based on name, surname, or outward appearance.`
- **Clinical / Verbal Autopsy Rationale:** Converge `social_group`/`vulnerable_group` hints per Rule #33. (BT note: Template variation vs social_group|hint (Rule #33 check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M17. `choice / VULNERABLE_GROUP/ref / label`
- **Item:** `choice / VULNERABLE_GROUP/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Prefer not to say`
- **Previous Text:** `ප්‍රකාශ කිරීමට අකමැතියි`
- **Blind Back-Translation (Before):** `Unwilling to state / Prefer not to say`
- **Corrected Text:** `පැවසීමට අකමැතියි`
- **Verified Back-Translation (After):** `Unwilling to say`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Prefer not to say`): converge to canonical `'පැවසීමට අකමැතියි'`. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M18. `choice / EQUITY_YES_NO_DK_REF/dk / label`
- **Item:** `choice / EQUITY_YES_NO_DK_REF/dk / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Don't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Don't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M19. `choice / HEALTH_COVERAGE/dk / label`
- **Item:** `choice / HEALTH_COVERAGE/dk / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Don't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Don't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M20. `question / Id10477 / constraint_message`
- **Item:** `question / Id10477 / constraint_message`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select "Don't know" or "None of the above" together with other options.`
- **Previous Text:** `"නොදනී" හෝ "ඉහත කිසිවක් නොවේ" යන්න අනෙක් විකල්ප සමඟ එකවර තේරීමට නොහැක.`
- **Blind Back-Translation (Before):** `"Don't know" or "None of the above" cannot be selected simultaneously with other options.`
- **Corrected Text:** `"නොදනී" හෝ "ඉහත කිසිවක් නොවේ" යන විකල්ප අනෙකුත් විකල්ප සමඟ එකවර තෝරාගත නොහැක.`
- **Verified Back-Translation (After):** `The options "Don't know" or "None of the above" cannot be selected simultaneously with other options.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 3 `Id10477..479` constraint messages quoting exact canonical options. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M21. `question / Id10478 / constraint_message`
- **Item:** `question / Id10478 / constraint_message`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select "Don't know" or "None of the above" together with other options.`
- **Previous Text:** `"නොදනී" හෝ "ඉහත කිසිවක් නොවේ" යන්න අනෙක් විකල්ප සමඟ එකවර තේරීමට නොහැක.`
- **Blind Back-Translation (Before):** `"Don't know" or "None of the above" cannot be selected simultaneously with other options.`
- **Corrected Text:** `"නොදනී" හෝ "ඉහත කිසිවක් නොවේ" යන විකල්ප අනෙකුත් විකල්ප සමඟ එකවර තෝරාගත නොහැක.`
- **Verified Back-Translation (After):** `The options "Don't know" or "None of the above" cannot be selected simultaneously with other options.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 3 `Id10477..479` constraint messages quoting exact canonical options. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M22. `question / Id10125 / hint`
- **Item:** `question / Id10125 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), a health worker, or another health professional during the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M23. `question / Id10126 / hint`
- **Item:** `question / Id10126 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අවසාන අසනීපය පැවති කාලය තුළ වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), a health worker, or another health professional during the period of the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts lifetime HIV test ('ever') to 'during the period of the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M24. `question / Id10127 / hint`
- **Item:** `question / Id10127 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අවසාන අසනීපය පැවති කාලය තුළ වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), a health worker, or another health professional during the period of the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION: restricts lifetime AIDS diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M25. `question / Id10128 / hint`
- **Item:** `question / Id10128 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අවසාන අසනීපය පැවති කාලය තුළ වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), a health worker, or another health professional during the period of the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: Part of the 22x diagnosis hint template (Rule #33 template check).) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M26. `question / Id10129 / hint`
- **Item:** `question / Id10129 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අවසාන අසනීපය පැවති කාලය තුළ වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), a health worker, or another health professional during the period of the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: Part of the 22x diagnosis hint template.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M27. `question / Id10482 / hint`
- **Item:** `question / Id10482 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප මෙහිදී විමසන්නේ අවසාන අසනීපය පැවති කාලයේදී වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් සිදුකළ රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking here is about a diagnosis made by a physician (doctor), a health worker, or another health professional during the time of the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a doctor (physician), health worker, or other health professional during or prior to the final illness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts COVID-19 diagnosis history to 'during the final illness' and uses another template variant.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M28. `question / Id10483 / hint`
- **Item:** `question / Id10483 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප මෙහිදී විමසන්නේ අවසාන අසනීපය පැවති කාලයේදී වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් සිදුකළ රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking here is about a diagnosis made by a physician (doctor), a health worker, or another health professional during the time of the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a doctor (physician), health worker, or other health professional during or prior to the final illness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: Part of the 22x diagnosis hint template.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M29. `question / Id10130 / hint`
- **Item:** `question / Id10130 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අවසාන අසනීපය පැවති කාලය තුළ වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), a health worker, or another health professional during the period of the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: Part of the 22x diagnosis hint template.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M30. `question / Id10131 / hint`
- **Item:** `question / Id10131 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking is about a diagnosis confirmed by a physician (doctor), a health worker, or another health professional during the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: Part of the 22x diagnosis hint template (variant wording).) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M31. `question / Id10132 / hint`
- **Item:** `question / Id10132 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking is about a diagnosis confirmed by a physician (doctor), a health worker, or another health professional during the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts chronic hypertension diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M32. `question / Id10133 / hint`
- **Item:** `question / Id10133 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking is about a diagnosis confirmed by a physician (doctor), a health worker, or another health professional during the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts chronic heart disease diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M33. `question / Id10134 / hint`
- **Item:** `question / Id10134 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප මෙහිදී අසන්නේ අවසන් අසනීපය පැවති කාලයේදී වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයකු විසින් තහවුරු කරන ලද රෝග තත්ත්වය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking here is about a disease condition confirmed by a physician (doctor), a health worker, or another health professional during the time of the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts chronic diabetes diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M34. `question / Id10135 / hint`
- **Item:** `question / Id10135 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප මෙහිදී අසන්නේ අවසන් අසනීපය පැවති කාලයේදී වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයකු විසින් තහවුරු කරන ලද රෝග තත්ත්වය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking here is about a disease condition confirmed by a physician (doctor), a health worker, or another health professional during the time of the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts chronic asthma diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M35. `question / Id10136 / hint`
- **Item:** `question / Id10136 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප මෙහිදී අසන්නේ අවසන් අසනීපය පැවති කාලයේදී වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයකු විසින් තහවුරු කරන ලද රෝග තත්ත්වය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking here is about a disease condition confirmed by a physician (doctor), a health worker, or another health professional during the time of the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a doctor, a health worker, or another health professional during the final illness or earlier.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts chronic epilepsy diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M36. `question / Id10137 / hint`
- **Item:** `question / Id10137 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප මෙහිදී අසන්නේ අවසන් අසනීපය පැවති කාලයේදී වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයකු විසින් තහවුරු කරන ලද රෝග තත්ත්වය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking here is about a disease condition confirmed by a physician (doctor), a health worker, or another health professional during the time of the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a doctor, a health worker, or another health professional during the final illness or earlier.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts cancer diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M37. `question / Id10138 / hint`
- **Item:** `question / Id10138 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප අසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කළ රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking is about a diagnosis confirmed by a physician (doctor), a health worker, or another health professional during the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a doctor, a health worker, or another health professional during the final illness or earlier.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts COPD diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M38. `question / Id10139 / hint`
- **Item:** `question / Id10139 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප අසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කළ රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking is about a diagnosis confirmed by a physician (doctor), a health worker, or another health professional during the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a doctor, a health worker, or another health professional during the final illness or earlier.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts dementia diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M39. `question / Id10140 / hint`
- **Item:** `question / Id10140 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප අසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කළ රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking is about a diagnosis confirmed by a physician (doctor), a health worker, or another health professional during the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a doctor, a health worker, or another health professional during the final illness or earlier.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts depression diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M40. `question / Id10141 / hint`
- **Item:** `question / Id10141 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චයක් පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking is about a diagnosis made by a physician (doctor), a health worker, or another health professional during the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a doctor, a health worker, or another health professional during the final illness or earlier.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts stroke diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M41. `question / Id10142 / hint`
- **Item:** `question / Id10142 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චයක් පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking is about a diagnosis made by a physician (doctor), a health worker, or another health professional during the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a doctor, a health worker, or another health professional during the final illness or earlier.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts sickle cell diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M42. `question / Id10143 / hint`
- **Item:** `question / Id10143 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චයක් පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking is about a diagnosis made by a physician (doctor), a health worker, or another health professional during the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a doctor, a health worker, or another health professional during the final illness or earlier.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts kidney disease diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M43. `question / Id10144 / hint`
- **Item:** `question / Id10144 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:**
~~~text
අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කළ රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Remind the respondent that what we are asking is about a diagnosis made by a physician (doctor), a health worker, or another health professional during the final illness.
~~~
- **Corrected Text:**
~~~text
අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Remind the respondent that we are asking about a diagnosis confirmed by a doctor, a health worker, or another health professional during the final illness or earlier.
~~~
- **Clinical / Verbal Autopsy Rationale:** Restore lifetime diagnosis scope ('හෝ ඊට පෙර') and converge all 22 medical-history reminder hints per Rule #33. (BT note: CRITICAL TEMPORAL RESTRICTION & RULE #33 DRIFT: restricts liver disease diagnosis history to 'during the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M44. `choice / legal_war/dk / label`
- **Item:** `choice / legal_war/dk / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M45. `question / Id10083 / hint`
- **Item:** `question / Id10083 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `හදිසි අනතුරු මෙන්ම, එය හදිසි අනතුරක්ද එසේත් නැතිනම් චේතනාන්විත ප්‍රචණ්ඩත්වයක්ද යන්න නොදන්නා අවස්ථාද මීට ඇතුළත් වේ.`
- **Blind Back-Translation (Before):** `This includes accidents as well as cases where it is unknown whether it was an accident or intentional violence.`
- **Corrected Text:** `මෙයට හදිසි අනතුරු මෙන්ම එය හදිසි අනතුරක්ද නැතහොත් චේතනාන්විත ප්‍රචණ්ඩත්වයක්ද යන්න නොදන්නා අවස්ථාද ඇතුළත් වේ.`
- **Verified Back-Translation (After):** `This includes accidents as well as instances where it is unknown whether it was an accident or intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 5 injury-intent hints per Rule #33. (BT note: Minor wording variation vs Id10084-86 & Id10096 (Rule #33 template check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M46. `question / Id10096 / hint`
- **Item:** `question / Id10096 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `හදිසි අනතුරු මෙන්ම එය හදිසි අනතුරක්ද නැතහොත් හිතාමතා කළ ප්‍රචණ්ඩත්වයක්ද යන්න නොදන්නා අවස්ථාද මෙයට ඇතුළත් වේ.`
- **Blind Back-Translation (Before):** `This includes accidents as well as cases where it is unknown whether it was an accident or deliberate violence.`
- **Corrected Text:** `මෙයට හදිසි අනතුරු මෙන්ම එය හදිසි අනතුරක්ද නැතහොත් චේතනාන්විත ප්‍රචණ්ඩත්වයක්ද යන්න නොදන්නා අවස්ථාද ඇතුළත් වේ.`
- **Verified Back-Translation (After):** `This includes accidents as well as instances where it is unknown whether it was an accident or intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 5 injury-intent hints per Rule #33. (BT note: Minor wording variation ('හිතාමතා කළ' vs 'චේතනාන්විත' in Id10084-86 — Rule #33 template check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M47. `question / Id10120_0 / constraint_message`
- **Item:** `question / Id10120_0 / constraint_message`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `කරුණාකර මරණය සිදුවූ අවස්ථාවේදී දිනවලින් දැක්වෙන නවජන්ම වයසට වඩා අඩු අගයක් ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Please enter a value less than the neonatal age shown in days at the time death occurred.`
- **Corrected Text:** `කරුණාකර දරුවා මිය යන විට දිනවලින් දැක්වෙන නවජන්ම වයසට වඩා අඩු අගයක් ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Please enter a value less than the neonatal age in days when the child died.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 6 neonatal age-bound constraint messages per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M48. `choice / units_1/DK / label`
- **Item:** `choice / units_1/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M49. `question / Id10120_1 / constraint_message`
- **Item:** `question / Id10120_1 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in another unit.`
- **Previous Text:** `ලැබුණු පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය වෙනත් ඒකකයකින් සඳහන් කරන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලන්න.`
- **Blind Back-Translation (Before):** `If the answer received is more than 30 days, ask the respondent to state the time in another unit.`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය වෙනත් ඒකකයකින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in another unit.`
- **Clinical / Verbal Autopsy Rationale:** Converge `Id10120_1`/`Id10161_1` constraint messages per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M50. `question / Id10148_a / constraint_message`
- **Item:** `question / Id10148_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `කරුණාකර මරණය සිදු වන විට අලුත උපන් දරුවාගේ වයස (දින වලින්) ට වඩා අඩු අගයක් ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Please enter a value less than the newborn child's age (in days) at the time death occurs.`
- **Corrected Text:** `කරුණාකර දරුවා මිය යන විට දිනවලින් දැක්වෙන නවජන්ම වයසට වඩා අඩු අගයක් ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Please enter a value less than the neonatal age in days when the child died.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 6 neonatal age-bound constraint messages per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M51. `choice / units_2/DK / label`
- **Item:** `choice / units_2/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M52. `question / Id10148_b / constraint_message`
- **Item:** `question / Id10148_b / constraint_message`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාස වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, request the respondent to state the time in months.`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 30 days` month-reporting constraints per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M53. `question / Id10148_c / constraint_message`
- **Item:** `question / Id10148_c / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `බොහෝ දුරට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The answer is most likely less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M54. `question / Id10154_a / hint`
- **Item:** `question / Id10154_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 අතර ඇතුළත් කරන්න. දින 1 කට හෝ පැය 24 කට අඩු කාලය = දින 0; සති 1 = දින 7.`
- **Blind Back-Translation (Before):** `Enter between 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. (BT note: RULE #33 TEMPLATE DRIFT across 'Enter 0-30 days...' hints (e.g. 'දින 0-30 අතර ඇතුළත් කරන්න' vs 'දින 0-30 ඇතුළත් කරන්න', 'කාලය = දින 0' vs 'නම් = දින 0' vs '= දින 0 කි', 'සති 1ක්' vs 'සති 1').) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M55. `question / Id10154_a / constraint_message`
- **Item:** `question / Id10154_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `පිළිතුර දින 30 කට වඩා වැඩි නම්, පිළිතුරු දෙන පුද්ගලයාගෙන් කාලය මාස වලින් පවසන ලෙස ඉල්ලන්න.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 30 days` month-reporting constraints per Rule #33. (BT note: RULE #33 TEMPLATE DRIFT across '> 30 days' constraint messages ('ඉල්ලන්න.' vs 'ඉල්ලා සිටින්න.' vs missing trailing period).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M56. `question / Id10154_b / hint`
- **Item:** `question / Id10154_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `මාස 1-60 අතර ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Enter between 1-60 months.`
- **Corrected Text:** `මාස 1-60 ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 17 `1-60 months` hints per Rule #33. (BT note: RULE #33 TEMPLATE DRIFT across 'Enter 1-60 months.' hints ('මාස 1-60 අතර ඇතුළත් කරන්න.' vs 'මාස 1-60 ඇතුළත් කරන්න.' vs 'මාස 1-60 අතර අගයක් ඇතුළත් කරන්න.').) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M57. `question / Id10154_b / constraint_message`
- **Item:** `question / Id10154_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `බොහෝ විට ලැබිය හැකි පිළිතුර මාස 60 ට අඩුය. පිළිතුර මාස 60 ට වඩා වැඩි නම්, එම පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The most likely answer obtainable is less than 60 months. If the answer is more than 60 months, confirm that answer and enter as 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. (BT note: RULE #33 TEMPLATE DRIFT across '> 60 months' constraint messages.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M58. `question / Id10161_0 / hint`
- **Item:** `question / Id10161_0 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:**
~~~text
දින 1කට හෝ පැය 24කට අඩු නම්, දින 0 ලෙස ඇතුළත් කරන්න. දින ගණන තීරණය කිරීමට සති 1 = දින 7 ලෙස භාවිත කරන්න. නොදන්නේ නම්, "99" ඇතුළත් කරන්න. ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.
~~~
- **Blind Back-Translation (Before):** `If less than 1 day or 24 hours, enter as 0 days. Use 1 week = 7 days to determine the number of days. If unknown, enter "99". If refused, enter "88".`
- **Corrected Text:**
~~~text
දින 1කට හෝ පැය 24කට අඩු නම්, දින 0 ලෙස ඇතුළත් කරන්න. දින ගණන තීරණය කිරීමට සති 1 = දින 7 ලෙස භාවිත කරන්න. නොදනී නම්, "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.
~~~
- **Verified Back-Translation (After):** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. If unknown, enter "99". If refused to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Converge `Id10161_0`/`Id10167_a` hints per Rule #33. (BT note: Minor template variation vs Id10148_a|hint / Id10167_a|hint (Rule #33 check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M59. `question / Id10161_0 / constraint_message`
- **Item:** `question / Id10161_0 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `කරුණාකර මියයන විට දින වලින් බිළිඳාගේ වයසට වඩා අඩු අගයක් ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Please enter a value less than the infant's age in days at the time of dying.`
- **Corrected Text:** `කරුණාකර දරුවා මිය යන විට දිනවලින් දැක්වෙන නවජන්ම වයසට වඩා අඩු අගයක් ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Please enter a value less than the neonatal age in days when the child died.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 6 neonatal age-bound constraint messages per Rule #33. (BT note: Template variation vs Id10120_0 / Id10148_a / Id10167_a / Id10184_a constraint messages (Rule #33 check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M60. `choice / units/DK / label`
- **Item:** `choice / units/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M61. `question / Id10161_1 / hint`
- **Item:** `question / Id10161_1 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 අතර ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0 කි; සති 1 = දින 7 කි.`
- **Blind Back-Translation (Before):** `Enter between 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M62. `question / Id10161_1 / constraint_message`
- **Item:** `question / Id10161_1 / constraint_message`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in another unit.`
- **Previous Text:** `පිළිතුර දින 30ට වඩා වැඩි නම්, කාලය වෙනත් ඒකකයකින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, request the respondent to state the time in another unit.`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය වෙනත් ඒකකයකින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in another unit.`
- **Clinical / Verbal Autopsy Rationale:** Converge `Id10120_1`/`Id10161_1` constraint messages per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M63. `question / Id10162 / hint`
- **Item:** `question / Id10162 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `මාස 1-60 අතර ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Enter between 1-60 months.`
- **Corrected Text:** `මාස 1-60 ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 17 `1-60 months` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M64. `question / Id10163 / constraint_message`
- **Item:** `question / Id10163 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Duration entered exceeds age at death.`
- **Previous Text:** `ඇතුළත් කළ කාලය මිය යන විට වයස ඉක්මවා යයි.`
- **Blind Back-Translation (Before):** `The entered time exceeds the age at the time of dying.`
- **Corrected Text:** `ඇතුළත් කළ කාලසීමාව මිය යන විට වයස ඉක්මවා යයි.`
- **Verified Back-Translation (After):** `The duration entered exceeds the age at death.`
- **Clinical / Verbal Autopsy Rationale:** Converge `Id10122`/`Id10163` constraint messages per Rule #33. (BT note: Minor template variation ('කාලය' vs 'කාලසීමාව' in Id10122|constraint_message — Rule #33 check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M65. `choice / select_80/DK / label`
- **Item:** `choice / select_80/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M66. `question / Id10167_a / hint`
- **Item:** `question / Id10167_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:**
~~~text
දින 1 කට හෝ පැය 24 කට වඩා අඩු නම්, දින 0 ක් ලෙස ඇතුළත් කරන්න. දින ගණන තීරණය කිරීමට සති 1 = දින 7 ලෙස භාවිත කරන්න. නොදනී නම්, "99" ඇතුළත් කරන්න. ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.
~~~
- **Blind Back-Translation (Before):** `If less than 1 day or 24 hours, enter as 0 days. Use 1 week = 7 days to determine the number of days. If don't know, enter "99". If refused, enter "88".`
- **Corrected Text:**
~~~text
දින 1කට හෝ පැය 24කට අඩු නම්, දින 0 ලෙස ඇතුළත් කරන්න. දින ගණන තීරණය කිරීමට සති 1 = දින 7 ලෙස භාවිත කරන්න. නොදනී නම්, "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.
~~~
- **Verified Back-Translation (After):** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. If unknown, enter "99". If refused to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Converge `Id10161_0`/`Id10167_a` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M67. `question / Id10167_a / constraint_message`
- **Item:** `question / Id10167_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `කරුණාකර මිය යන විට අලුත උපන් බිළිඳාගේ වයස දිනවලින් ඇති ප්‍රමාණයට වඩා අඩු අගයක් ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Please enter a value less than the newborn infant's age in days at the time of dying.`
- **Corrected Text:** `කරුණාකර දරුවා මිය යන විට දිනවලින් දැක්වෙන නවජන්ම වයසට වඩා අඩු අගයක් ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Please enter a value less than the neonatal age in days when the child died.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 6 neonatal age-bound constraint messages per Rule #33. (BT note: Template variation vs Id10148_a/161_0/184_a|constraint_message (Rule #33 check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M68. `question / Id10167_b / hint`
- **Item:** `question / Id10167_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 අතර ඇතුළත් කරන්න. දින 1 කට හෝ පැය 24 කට අඩු = දින 0; සති 1 = දින 7.`
- **Blind Back-Translation (Before):** `Enter between 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M69. `question / Id10167_b / constraint_message`
- **Item:** `question / Id10167_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `පිළිතුර දින 30 කට වඩා වැඩි නම්, එම කාලය මාස වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලන්න.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state that time in months.`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 30 days` month-reporting constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M70. `question / Id10167_c / hint`
- **Item:** `question / Id10167_c / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `මාස 1-60 අතර ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Enter between 1-60 months.`
- **Corrected Text:** `මාස 1-60 ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 17 `1-60 months` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M71. `question / Id10167_c / constraint_message`
- **Item:** `question / Id10167_c / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `බොහෝ විට ලැබිය හැකි පිළිතුර මාස 60 ට අඩු වේ. පිළිතුර මාස 60 කට වඩා වැඩි නම්, පිළිතුර තහවුරු කර 60 ලෙස ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The most likely answer obtainable is less than 60 months. If the answer is more than 60 months, confirm the answer and enter as 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M72. `question / Id10176 / constraint_message`
- **Item:** `question / Id10176 / constraint_message`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value between 0 and 99.  If response was greater than 98 days, confirm the response and enter 98.`
- **Previous Text:** `කරුණාකර 0 සහ 99 අතර අගයක් ඇතුළත් කරන්න. පිළිතුර දින 98 ට වඩා වැඩි නම්, පිළිතුර තහවුරු කර 98 ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Please enter a value between 0 and 99. If the answer is more than 98 days, confirm the answer and enter 98.`
- **Corrected Text:** `කරුණාකර 0 සහ 99 අතර අගයක් ඇතුළත් කරන්න. පිළිතුර දින 98කට වඩා වැඩි නම්, පිළිතුර තහවුරු කර 98 ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Please enter a value between 0 and 99. If the answer is more than 98 days, confirm the answer and enter 98.`
- **Clinical / Verbal Autopsy Rationale:** Converge `Id10176`/`Id10234` constraint messages per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M73. `choice / H_D_DK_REF/DK / label`
- **Item:** `choice / H_D_DK_REF/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M74. `question / Id10179_1 / hint`
- **Item:** `question / Id10179_1 / hint`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. 1 week = 7 days.`
- **Previous Text:** `දින 0-30 අතර ඇතුළත් කරන්න. සති 1 = දින 7.`
- **Blind Back-Translation (Before):** `Enter between 0-30 days. 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Converge `Id10179_1`/`Id10197_a` hints per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M75. `question / Id10182_a / hint`
- **Item:** `question / Id10182_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 අතර ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Blind Back-Translation (Before):** `Enter between 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M76. `question / Id10182_b / hint`
- **Item:** `question / Id10182_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `මාස 1-60 අතර අගයක් ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Enter a value between 1-60 months.`
- **Corrected Text:** `මාස 1-60 ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 17 `1-60 months` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M77. `question / Id10182_b / constraint_message`
- **Item:** `question / Id10182_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `බලාපොරොත්තු වන පිළිතුර මාස 60 ට අඩුය. පිළිතුර මාස 60 ට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The expected answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M78. `question / Id10183 / hint`
- **Item:** `question / Id10183 / hint`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `නොදන්නේ නම්, "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `If unknown, enter "99". If answering was refused, enter "88".`
- **Corrected Text:** `නොදනී නම්, "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `If unknown, enter "99". If refused to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Converge `Id10183`/`Id10319` hints per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M79. `question / Id10184_a / constraint_message`
- **Item:** `question / Id10184_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `කරුණාකර මරණය සිදුවන විට පැවති නවජන්ම වයසට (දින ගණනට) වඩා අඩු අගයක් ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Please enter a value less than the neonatal age (number of days) at the time death occurs.`
- **Corrected Text:** `කරුණාකර දරුවා මිය යන විට දිනවලින් දැක්වෙන නවජන්ම වයසට වඩා අඩු අගයක් ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Please enter a value less than the neonatal age in days when the child died.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 6 neonatal age-bound constraint messages per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M80. `question / Id10184_b / hint`
- **Item:** `question / Id10184_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 අතර ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට වඩා අඩු නම් = දින 0; සති 1ක් = දින 7.`
- **Blind Back-Translation (Before):** `Enter between 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M81. `question / Id10184_b / constraint_message`
- **Item:** `question / Id10184_b / constraint_message`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාස වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, request the respondent to state the time in months.`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 30 days` month-reporting constraints per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M82. `question / Id10184_c / hint`
- **Item:** `question / Id10184_c / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `මාස 1-60 අතර ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Enter between 1-60 months.`
- **Corrected Text:** `මාස 1-60 ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 17 `1-60 months` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M83. `question / Id10184_c / constraint_message`
- **Item:** `question / Id10184_c / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `බොහෝදුරට පිළිතුර මාස 60ට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The answer is most likely less than 60 months. If the answer is more than 60 months, confirm the answer and enter as 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M84. `question / Id10190_a / hint`
- **Item:** `question / Id10190_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 අතර ඇතුළත් කරන්න. දින 1 කට හෝ පැය 24 කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Blind Back-Translation (Before):** `Enter between 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M85. `question / Id10190_a / constraint_message`
- **Item:** `question / Id10190_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `පිළිතුර දින 30 කට වඩා වැඩි නම්, කාලය මාස වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, request the respondent to state the time in months.`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 30 days` month-reporting constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M86. `question / Id10190_b / hint`
- **Item:** `question / Id10190_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `මාස 1-60 අතර ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Enter between 1-60 months.`
- **Corrected Text:** `මාස 1-60 ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 17 `1-60 months` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M87. `question / Id10190_b / constraint_message`
- **Item:** `question / Id10190_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `බලාපොරොත්තු වන පිළිතුර මාස 60 ට අඩුය. පිළිතුර මාස 60 ට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The expected answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter as 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M88. `choice / H_D_M_DK/DK / label`
- **Item:** `choice / H_D_M_DK/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M89. `question / Id10197_a / hint`
- **Item:** `question / Id10197_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. 1 week = 7 days.`
- **Previous Text:** `දින 0-30 අතර ඇතුළත් කරන්න. සති 1ක් = දින 7ක්.`
- **Blind Back-Translation (Before):** `Enter between 0-30 days. 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Converge `Id10179_1`/`Id10197_a` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M90. `question / Id10197_a / constraint_message`
- **Item:** `question / Id10197_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාස වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලන්න`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake and converge `> 30 days` month-reporting constraints per Rule #33. (BT note: Missing trailing period '.'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M91. `question / Id10198 / hint`
- **Item:** `question / Id10198 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `මාස 1-60 අතර ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Enter between 1-60 months.`
- **Corrected Text:** `මාස 1-60 ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 17 `1-60 months` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M92. `question / Id10198 / constraint_message`
- **Item:** `question / Id10198 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `බොහෝ විට පිළිතුර මාස 60ට අඩු වනු ඇත. පිළිතුර 60ට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The answer will most likely be less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M93. `choice / D_M_DK_REF/DK / label`
- **Item:** `choice / D_M_DK_REF/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M94. `question / Id10201_a / hint`
- **Item:** `question / Id10201_a / hint`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1 කට හෝ පැය 24 කට අඩු = දින 0; සති 1 = දින 7.`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M95. `question / Id10201_a / constraint_message`
- **Item:** `question / Id10201_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `පිළිතුර දින 30 ට වැඩි නම්, කාලය මාස වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් විමසන්න`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake and converge `> 30 days` month-reporting constraints per Rule #33. (BT note: Missing trailing period '.' and minor verb variation ('විමසන්න').) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M96. `question / Id10202 / constraint_message`
- **Item:** `question / Id10202 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `බොහෝ දුරට ලැබෙන පිළිතුර මාස 60 ට අඩු වේ. පිළිතුර 60 ට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The answer received is most likely less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M97. `choice / select_103/DK / label`
- **Item:** `choice / select_103/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M98. `question / Id10205_a / hint`
- **Item:** `question / Id10205_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 අතර ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1ක් = දින 7.`
- **Blind Back-Translation (Before):** `Enter between 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M99. `question / Id10205_a / constraint_message`
- **Item:** `question / Id10205_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `පිළිතුර දින 30 කට වඩා වැඩි නම්, කාලය මාස වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, request the respondent to state the time in months`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake and converge `> 30 days` month-reporting constraints per Rule #33. (BT note: Missing trailing period '.'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M100. `question / Id10206 / constraint_message`
- **Item:** `question / Id10206 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `බොහෝ දුරට පිළිතුර මාස 60 ට අඩු විය හැක. පිළිතුර 60 ට වැඩි නම්, පිළිතුර තහවුරු කර 60 ලෙස ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The answer is most likely less than 60 months. If the answer is more than 60, confirm the answer and enter as 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M101. `question / Id10208 / guidance_hint`
- **Item:** `question / Id10208 / guidance_hint`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">A stiff neck is generally identified by the inability to bend the neck forward to touch the chin to the chest, or in difficulty in raising head from the pillow. It is an important feature of meningitis (a brain infection), particularly in children. This sign may not be easily observed or recalled by the respondent. For some, a stiff neck can also be reported as a painful neck. If required, clarify to the respondent the description as provided above, and record the response. If "NO/DK/Ref", skip to Id10212.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">බෙල්ල තද වීම සාමාන්‍යයෙන් හඳුනාගන්නේ නිකට පපුවේ ගෑවෙන සේ බෙල්ල ඉදිරියට නැමීමට නොහැකි වීමෙන් හෝ කොට්ටයෙන් හිස එසවීමේ අපහසුතාවයෙනි. එය මෙනින්ජයිටිස් (මොළයේ ආසාදනයක්) රෝගයේ වැදගත් ලක්ෂණයකි, විශේෂයෙන් ළමුන් තුළ. මෙම ලක්ෂණය පිළිතුරු දෙන පුද්ගලයාට පහසුවෙන් නිරීක්ෂණය නොවීමට හෝ මතක නැති වීමට ඉඩ ඇත. සමහරුන්ට, බෙල්ල තද වීම බෙල්ලේ වේදනාවක් ලෙසද වාර්තා විය හැක. අවශ්‍ය නම්, ඉහත දක්වා ඇති විස්තරය පිළිතුරු දෙන පුද්ගලයාට පැහැදිලි කර, පිළිතුර සටහන් කරගන්න. පිළිතුර "නැත/නොදනී/ප්‍රතික්ෂේප කළේය" නම්, Id10212 වෙත යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Stiff neck is usually identified by inability to bend the neck forward so the chin touches the chest or difficulty lifting the head off the pillow. It is an important sign of meningitis (an infection of the brain), especially in children. This sign might not be easily observed or remembered by the respondent. For some, stiff neck may also be reported as neck pain. If necessary, explain the description given above to the respondent, and record the answer. If the answer is "No/Don't know/Refused", go to Id10212.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">බෙල්ල තද වීම සාමාන්‍යයෙන් හඳුනාගනු ලබන්නේ නිකට පපුවේ ගෑවෙන සේ බෙල්ල ඉදිරියට නැමීමට නොහැකි වීමෙන් හෝ කොට්ටයෙන් හිස එසවීමේ අපහසුතාවයෙනි. එය විශේෂයෙන් ළමුන් තුළ, මෙනින්ජයිටිස් (මොළයේ ආසාදනයක්) රෝගයේ වැදගත් ලක්ෂණයකි. මෙම ලක්ෂණය පිළිතුරු දෙන පුද්ගලයාට පහසුවෙන් නිරීක්ෂණය නොවීමට හෝ මතකයේ නොතිබීමට ඉඩ ඇත. සමහරුන්ට, බෙල්ල තද වීම බෙල්ලේ වේදනාවක් ලෙසද වාර්තා විය හැක. අවශ්‍ය නම්, ඉහත දක්වා ඇති විස්තරය පිළිතුරු දෙන පුද්ගලයාට පැහැදිලි කර දී පිළිතුර සටහන් කරගන්න. පිළිතුර "නැත/නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම්, Id10212 වෙත යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">A stiff neck is usually recognized by an inability to bend the neck forward so that the chin touches the chest, or difficulty lifting the head off the pillow. Especially in children, it is an important sign of meningitis (an infection of the brain). This sign may not be easily observed or remembered by the respondent. For some, a stiff neck may also be reported as neck pain. If necessary, explain the above description to the respondent and record the answer. If the answer is "No/Don't know/Refused to answer", go to Id10212.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Align quoted `NO/DK/Ref` labels and converge `Id10208`/`Id10209_units` per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M102. `question / Id10209_units / guidance_hint`
- **Item:** `question / Id10209_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">A stiff neck is generally identified by the inability to bend the neck forward to touch the chin to the chest, or in difficulty in raising head from the pillow. It is an important feature of meningitis (a brain infection), particularly in children. This sign may not be easily observed or recalled by the respondent. For some, a stiff neck can also be reported as a painful neck. If required, clarify to the respondent the description as provided above, and record the response. If "NO/DK/Ref", skip to Id10212.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">බෙල්ල තද වීම සාමාන්‍යයෙන් හඳුනාගනු ලබන්නේ නිකට පපුවේ ගෑවෙන සේ බෙල්ල ඉදිරියට නැමීමට නොහැකි වීමෙන් හෝ කොට්ටයෙන් හිස එසවීමට අපහසු වීමෙනි. එය විශේෂයෙන් ළමුන් තුළ, මෙනින්ජයිටිස් (මොළයේ ආසාදනයක්) තත්ත්වයේ වැදගත් ලක්ෂණයකි. මෙම ලක්ෂණය පිළිතුරු දෙන පුද්ගලයාට පහසුවෙන් නිරීක්ෂණය නොවීමට හෝ මතකයේ නොතිබීමට ඉඩ ඇත. සමහරුන්ට, බෙල්ල තද වීම බෙල්ලේ වේදනාවක් ලෙසද වාර්තා විය හැක. අවශ්‍ය නම්, ඉහත දක්වා ඇති විස්තරය පිළිතුරු දෙන පුද්ගලයාට පැහැදිලි කර දී පිළිතුර සටහන් කරගන්න. "නැත/නොදනී/ප්‍රතික්ෂේප කළා" නම්, Id10212 වෙත යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Stiff neck is usually identified by inability to bend the neck forward so the chin touches the chest or difficulty lifting the head off the pillow. It is an important sign of meningitis (an infection of the brain), especially in children. This sign might not be easily observed or remembered by the respondent. For some, stiff neck may also be reported as neck pain. If necessary, explain the description given above to the respondent and record the answer. If "No/Don't know/Refused", go to Id10212.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">බෙල්ල තද වීම සාමාන්‍යයෙන් හඳුනාගනු ලබන්නේ නිකට පපුවේ ගෑවෙන සේ බෙල්ල ඉදිරියට නැමීමට නොහැකි වීමෙන් හෝ කොට්ටයෙන් හිස එසවීමේ අපහසුතාවයෙනි. එය විශේෂයෙන් ළමුන් තුළ, මෙනින්ජයිටිස් (මොළයේ ආසාදනයක්) රෝගයේ වැදගත් ලක්ෂණයකි. මෙම ලක්ෂණය පිළිතුරු දෙන පුද්ගලයාට පහසුවෙන් නිරීක්ෂණය නොවීමට හෝ මතකයේ නොතිබීමට ඉඩ ඇත. සමහරුන්ට, බෙල්ල තද වීම බෙල්ලේ වේදනාවක් ලෙසද වාර්තා විය හැක. අවශ්‍ය නම්, ඉහත දක්වා ඇති විස්තරය පිළිතුරු දෙන පුද්ගලයාට පැහැදිලි කර දී පිළිතුර සටහන් කරගන්න. පිළිතුර "නැත/නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම්, Id10212 වෙත යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">A stiff neck is usually recognized by an inability to bend the neck forward so that the chin touches the chest, or difficulty lifting the head off the pillow. Especially in children, it is an important sign of meningitis (an infection of the brain). This sign may not be easily observed or remembered by the respondent. For some, a stiff neck may also be reported as neck pain. If necessary, explain the above description to the respondent and record the answer. If the answer is "No/Don't know/Refused to answer", go to Id10212.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Align quoted `NO/DK/Ref` labels and converge `Id10208`/`Id10209_units` per Rule #33. VA impact: Expands unexplained Latin abbreviations into plain spoken Sinhala for field interviewers and respondents.

### M103. `question / Id10209_a / hint`
- **Item:** `question / Id10209_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1 කට හෝ පැය 24 කට අඩු කාලය = දින 0; සති 1 = දින 7.`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M104. `question / Id10209_a / constraint_message`
- **Item:** `question / Id10209_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `පිළිතුර දින 30 කට වඩා වැඩි නම්, කාලය මාස වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, request the respondent to state the time in months`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake and converge `> 30 days` month-reporting constraints per Rule #33. (BT note: Missing trailing period '.'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M105. `question / Id10209_b / constraint_message`
- **Item:** `question / Id10209_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `බොහෝ දුරට පිළිතුර මාස 60 ට අඩු විය හැක. පිළිතුර 60 ට වැඩි නම්, පිළිතුර තහවුරු කර 60 ලෙස ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The answer is most likely less than 60 months. If the answer is more than 60, confirm the answer and enter as 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M106. `question / Id10213_a / hint`
- **Item:** `question / Id10213_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1ක් = දින 7.`
- **Blind Back-Translation (Before):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M107. `question / Id10213_a / constraint_message`
- **Item:** `question / Id10213_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාස වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, request the respondent to state the time in months`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake and converge `> 30 days` month-reporting constraints per Rule #33. (BT note: Missing trailing period '.'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M108. `question / Id10213_b / constraint_message`
- **Item:** `question / Id10213_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `ලැබිය හැකි පිළිතුර මාස 60ට අඩු විය හැක. පිළිතුර 60ට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The obtainable answer may be less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M109. `choice / units_3/DK / label`
- **Item:** `choice / units_3/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M110. `question / Id10232_a / hint`
- **Item:** `question / Id10232_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 අතර ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1ක් = දින 7.`
- **Blind Back-Translation (Before):** `Enter between 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M111. `question / Id10232_a / constraint_message`
- **Item:** `question / Id10232_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `පිළිතුර දින 30 කට වඩා වැඩි නම්, පිළිතුරු දෙන පුද්ගලයාගෙන් කාලය මාස වලින් ප්‍රකාශ කරන ලෙස ඉල්ලන්න`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake and converge `> 30 days` month-reporting constraints per Rule #33. (BT note: Missing trailing period '.' and template variation ('ප්‍රකාශ කරන ලෙස ඉල්ලන්න').) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M112. `question / Id10232_b / hint`
- **Item:** `question / Id10232_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `මාස 1-60 අතර ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Enter between 1-60 months.`
- **Corrected Text:** `මාස 1-60 ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 17 `1-60 months` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M113. `question / Id10232_b / constraint_message`
- **Item:** `question / Id10232_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `බලාපොරොත්තු වන පිළිතුර මාස 60කට අඩුය. පිළිතුර 60ට වඩා වැඩි නම්, එම පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The expected answer is less than 60 months. If the answer is more than 60, confirm that answer and enter as 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M114. `question / Id10234 / constraint_message`
- **Item:** `question / Id10234 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value between 0 and 99.  If response was greater than 98 days, confirm the response and enter 98.`
- **Previous Text:** `කරුණාකර 0 ත් 99 ත් අතර අගයක් ඇතුළත් කරන්න. පිළිතුර දින 98 කට වඩා වැඩි නම්, පිළිතුර තහවුරු කර 98 ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Please enter a value between 0 and 99. If the answer is more than 98 days, confirm the answer and enter 98.`
- **Corrected Text:** `කරුණාකර 0 සහ 99 අතර අගයක් ඇතුළත් කරන්න. පිළිතුර දින 98කට වඩා වැඩි නම්, පිළිතුර තහවුරු කර 98 ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Please enter a value between 0 and 99. If the answer is more than 98 days, confirm the answer and enter 98.`
- **Clinical / Verbal Autopsy Rationale:** Converge `Id10176`/`Id10234` constraint messages per Rule #33. (BT note: Minor phrasing variation ('0 ත් 99 ත් අතර' vs '0 සහ 99 අතර' in Id10176|constraint_message — Rule #33 check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M115. `choice / select_135/DK / label`
- **Item:** `choice / select_135/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M116. `question / Id10248_a / hint`
- **Item:** `question / Id10248_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු = දින 0; සති 1ක් = දින 7.`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M117. `question / Id10248_a / constraint_message`
- **Item:** `question / Id10248_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාස වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලන්න`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake and converge `> 30 days` month-reporting constraints per Rule #33. (BT note: Missing trailing period '.'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M118. `question / Id10248_b / hint`
- **Item:** `question / Id10248_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `මාස 1-60 දක්වා ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Enter up to 1-60 months.`
- **Corrected Text:** `මාස 1-60 ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 17 `1-60 months` hints per Rule #33. (BT note: Minor template variation ('මාස 1-60 දක්වා ඇතුළත් කරන්න.' vs 'මාස 1-60 ඇතුළත් කරන්න.' — Rule #33 check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M119. `question / Id10248_b / constraint_message`
- **Item:** `question / Id10248_b / constraint_message`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `බොහෝ විට පිළිතුර මාස 60 ට අඩු විය හැක. පිළිතුර 60 ට වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The answer may most likely be less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M120. `question / Id10250_a / hint`
- **Item:** `question / Id10250_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 දක්වා ඇතුළත් කරන්න. දින 1 කට හෝ පැය 24 කට අඩු = දින 0; සතිය 1 = දින 7.`
- **Blind Back-Translation (Before):** `Enter up to 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. (BT note: Minor phrasing slip 'සතිය 1' ('the week 1' instead of 'සති 1') and 'දක්වා' (Rule #33 check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M121. `question / Id10250_a / constraint_message`
- **Item:** `question / Id10250_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `පිළිතුර දින 30 ට වඩා වැඩි නම්, කාලය මාස වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, request the respondent to state the time in months`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake and converge `> 30 days` month-reporting constraints per Rule #33. (BT note: Missing trailing period '.'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M122. `question / Id10250_b / hint`
- **Item:** `question / Id10250_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `මාස 1-60 දක්වා ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `Enter up to 1-60 months.`
- **Corrected Text:** `මාස 1-60 ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 17 `1-60 months` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M123. `question / Id10250_b / constraint_message`
- **Item:** `question / Id10250_b / constraint_message`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `බොහෝ විට පිළිතුර මාස 60 ට අඩු විය හැක. පිළිතුර 60 ට වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The answer may most likely be less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M124. `choice / units_5/DK / label`
- **Item:** `choice / units_5/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M125. `question / Id10262_a / hint`
- **Item:** `question / Id10262_a / hint`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1 කට හෝ පැය 24 කට අඩු = දින 0; සති 1 = දින 7.`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M126. `question / Id10262_a / constraint_message`
- **Item:** `question / Id10262_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `පිළිතුර දින 30 කට වඩා වැඩි නම්, කාලය මාස වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, request the respondent to state the time in months`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake and converge `> 30 days` month-reporting constraints per Rule #33. (BT note: Missing trailing period '.'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M127. `question / Id10262_b / constraint_message`
- **Item:** `question / Id10262_b / constraint_message`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `බොහෝ විට පිළිතුර මාස 60 ට අඩු විය හැක. පිළිතුර 60 ට වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The answer may most likely be less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer may be less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M128. `question / Id10266_a / hint`
- **Item:** `question / Id10266_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 අතර ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු = දින 0; සති 1 = දින 7.`
- **Blind Back-Translation (Before):** `Enter between 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M129. `question / Id10266_a / constraint_message`
- **Item:** `question / Id10266_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාස වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, request the respondent to state the time in months`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake and converge `> 30 days` month-reporting constraints per Rule #33. (BT note: Missing trailing period '.'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M130. `question / Id10266_b / constraint_message`
- **Item:** `question / Id10266_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `ලැබිය හැකි පිළිතුර මාස 60 ට අඩු වේ. පිළිතුර 60 ට වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `The obtainable answer is less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `බොහෝ විට පිළිතුර මාස 60කට අඩු විය හැක. පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන 60 ලෙස ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `Most likely the answer may be less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Converge `> 60 months` confirmation constraints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M131. `question / Id10271 / hint`
- **Item:** `question / Id10271 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `මෙම ප්‍රශ්නය ඇසිය යුත්තේ දරුවා මිය යන විට වයස අවුරුදු 1 ට අඩු වූවා නම් පමණි.`
- **Blind Back-Translation (Before):** `This question should be asked only if the child was less than 1 year of age at the time of dying.`
- **Corrected Text:** `මෙම ප්‍රශ්නය ඇසිය යුත්තේ දරුවා මිය යන විට වයස අවුරුදු 1ට අඩු වූවා නම් පමණි.`
- **Verified Back-Translation (After):** `This question should be asked only if the child was less than 1 year of age at the time of death.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 7 `< 1 year old` infant-filter hints per Rule #33. (BT note: Minor template variations across Id10271-273, Id10277, Id10281-283, Id10354, Id10363, Id10365 ('අඩු වූවා නම්' vs 'වඩා අඩු වූවා නම්' vs 'අඩු නම්', plus word order on Id10283 — Rule #33 check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M132. `question / Id10272 / hint`
- **Item:** `question / Id10272 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `මෙම ප්‍රශ්නය ඇසිය යුත්තේ දරුවා මිය යන විට වයස අවුරුදු 1 ට අඩු වූවා නම් පමණි.`
- **Blind Back-Translation (Before):** `This question should be asked only if the child was less than 1 year of age at the time of dying.`
- **Corrected Text:** `මෙම ප්‍රශ්නය ඇසිය යුත්තේ දරුවා මිය යන විට වයස අවුරුදු 1ට අඩු වූවා නම් පමණි.`
- **Verified Back-Translation (After):** `This question should be asked only if the child was less than 1 year of age at the time of death.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 7 `< 1 year old` infant-filter hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M133. `question / Id10273 / hint`
- **Item:** `question / Id10273 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `මෙම ප්‍රශ්නය ඇසිය යුත්තේ දරුවා මිය යන විට වයස අවුරුදු 1 ට අඩු වූවා නම් පමණි.`
- **Blind Back-Translation (Before):** `This question should be asked only if the child was less than 1 year of age at the time of dying.`
- **Corrected Text:** `මෙම ප්‍රශ්නය ඇසිය යුත්තේ දරුවා මිය යන විට වයස අවුරුදු 1ට අඩු වූවා නම් පමණි.`
- **Verified Back-Translation (After):** `This question should be asked only if the child was less than 1 year of age at the time of death.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 7 `< 1 year old` infant-filter hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M134. `question / Id10274_b / hint`
- **Item:** `question / Id10274_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `දින 0-30 අතර ඇතුළත් කරන්න. දින 1 කට හෟ පැ඿ 24 කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Blind Back-Translation (Before):** `Enter between 0-30 days. If less than 1 day or [corrupted: hෟ] 24 hours [corrupted: pæర] = 0 days; 1 week = 7 days.`
- **Corrected Text:** `දින 0-30 ඇතුළත් කරන්න. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.`
- **Verified Back-Translation (After):** `Enter 0-30 days. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake/numeral concord and converge all 17 `0-30 days` hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M135. `question / Id10274_b / constraint_message`
- **Item:** `question / Id10274_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `පිළිතුර දින 30 කට වඩා වැඩි නම්, පිළිතුරු දෙන පු˛ගල඿ාගෙන් කාල඿ මාස වලින් පවසන ලෙස ඉල්ලා සිටින්න`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, request the respondent [corrupted: pu˛galరa] to state the time [corrupted: kālaర] in months`
- **Corrected Text:** `පිළිතුර දින 30කට වඩා වැඩි නම්, කාලය මාසවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Fix mojibake and converge `> 30 days` month-reporting constraints per Rule #33. (BT note: MOJIBAKE CORRUPTION & MISSING PERIOD: `පු˛ගලරාගෙන්` (U+02DB OGONEK + `ර` instead of `පුද්ගලයාගෙන්`) and `කාලර` (`කාලය`), plus missing trailing period '.'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M136. `question / Id10277 / hint`
- **Item:** `question / Id10277 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `මෙම ප්‍රශ්නය ඇසිය යුත්තේ දරුවා මිය යන විට වයස අවුරුදු 1 ට වඩා අඩු වූවා නම් පමණි.`
- **Blind Back-Translation (Before):** `This question should be asked only if the child was less than 1 year of age at the time of dying.`
- **Corrected Text:** `මෙම ප්‍රශ්නය ඇසිය යුත්තේ දරුවා මිය යන විට වයස අවුරුදු 1ට අඩු වූවා නම් පමණි.`
- **Verified Back-Translation (After):** `This question should be asked only if the child was less than 1 year of age at the time of death.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 7 `< 1 year old` infant-filter hints per Rule #33. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M137. `question / Id10281 / hint`
- **Item:** `question / Id10281 / hint`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `මෙම ප්‍රශ්නය ඇසිය යුත්තේ දරුවා මිය යන විට වයස අවුරුදු 1 ට අඩු නම් පමණි.`
- **Blind Back-Translation (Before):** `This question should be asked only if the child is less than 1 year of age at the time of dying.`
- **Corrected Text:** `මෙම ප්‍රශ්නය ඇසිය යුත්තේ දරුවා මිය යන විට වයස අවුරුදු 1ට අඩු වූවා නම් පමණි.`
- **Verified Back-Translation (After):** `This question should be asked only if the child was less than 1 year of age at the time of death.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 7 `< 1 year old` infant-filter hints per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M138. `question / Id10282 / hint`
- **Item:** `question / Id10282 / hint`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `මෙම ප්‍රශ්නය ඇසිය යුත්තේ දරුවා මිය යන විට වයස අවුරුදු 1 ට අඩු නම් පමණි.`
- **Blind Back-Translation (Before):** `This question should be asked only if the child is less than 1 year of age at the time of dying.`
- **Corrected Text:** `මෙම ප්‍රශ්නය ඇසිය යුත්තේ දරුවා මිය යන විට වයස අවුරුදු 1ට අඩු වූවා නම් පමණි.`
- **Verified Back-Translation (After):** `This question should be asked only if the child was less than 1 year of age at the time of death.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 7 `< 1 year old` infant-filter hints per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M139. `question / Id10283 / hint`
- **Item:** `question / Id10283 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `දරුවා මිය යන විට වයස අවුරුදු 1 ට අඩු නම් පමණක් මෙම ප්‍රශ්නය ඇසිය යුතුය.`
- **Blind Back-Translation (Before):** `Only if the child is less than 1 year of age at the time of dying should this question be asked.`
- **Corrected Text:** `මෙම ප්‍රශ්නය ඇසිය යුත්තේ දරුවා මිය යන විට වයස අවුරුදු 1ට අඩු වූවා නම් පමණි.`
- **Verified Back-Translation (After):** `This question should be asked only if the child was less than 1 year of age at the time of death.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 7 `< 1 year old` infant-filter hints per Rule #33. (BT note: Word-order variation vs Id10281/10282|hint (Rule #33 check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M140. `question / Id10327 / hint`
- **Item:** `question / Id10327 / hint`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The last 3 months of pregnancy refers to the 7th-9th months of a full term pregnancy.`
- **Previous Text:** `ගර්භණීභාවයේ අවසන් මාස 3 යන්නෙන් අදහස් කරන්නේ සම්පූර්ණ ගර්භණී කාලයක 7 වන සිට 9 වන මාසය දක්වා කාලයයි.`
- **Blind Back-Translation (Before):** `The last 3 months of pregnancy mean the period from the 7th to the 9th month of a full pregnancy.`
- **Corrected Text:** `ගර්භණීභාවයේ අවසන් මාස 3 යනු සම්පූර්ණ කාලීන ගැබ්ගැනීමක 7 වන සිට 9 වන මාසය දක්වා කාලයයි.`
- **Verified Back-Translation (After):** `The last 3 months of pregnancy are the period from the 7th to the 9th month of a full-term pregnancy.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 3 third-trimester hints per Rule #33. VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M141. `question / Id10323 / hint`
- **Item:** `question / Id10323 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The last 3 months of pregnancy refers to the 7th-9th months of a full term pregnancy.`
- **Previous Text:** `ගර්භණීභාවයේ අවසාන මාස 3 යනු සම්පූර්ණ කාලීන ගැබ්ගැනීමක 7 වන සිට 9 වන මාසය දක්වා කාලයයි.`
- **Blind Back-Translation (Before):** `The last 3 months of pregnancy are the period from the 7th to the 9th month of a full-term pregnancy.`
- **Corrected Text:** `ගර්භණීභාවයේ අවසන් මාස 3 යනු සම්පූර්ණ කාලීන ගැබ්ගැනීමක 7 වන සිට 9 වන මාසය දක්වා කාලයයි.`
- **Verified Back-Translation (After):** `The last 3 months of pregnancy are the period from the 7th to the 9th month of a full-term pregnancy.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 3 third-trimester hints per Rule #33. (BT note: Template variation vs Id10327/10324 (Rule #33 check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M142. `question / Id10324 / hint`
- **Item:** `question / Id10324 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The last 3 months of pregnancy refers to the 7th-9th months of a full term pregnancy.`
- **Previous Text:** `ගර්භණීභාවයේ අවසන් මාස 3 යනු සම්පූර්ණ කාලය පිරුණු ගර්භණීභාවයක 7 සිට 9 දක්වා වූ මාස වේ.`
- **Blind Back-Translation (Before):** `The last 3 months of pregnancy are the months from 7 to 9 of a full-term pregnancy.`
- **Corrected Text:** `ගර්භණීභාවයේ අවසන් මාස 3 යනු සම්පූර්ණ කාලීන ගැබ්ගැනීමක 7 වන සිට 9 වන මාසය දක්වා කාලයයි.`
- **Verified Back-Translation (After):** `The last 3 months of pregnancy are the period from the 7th to the 9th month of a full-term pregnancy.`
- **Clinical / Verbal Autopsy Rationale:** Converge all 3 third-trimester hints per Rule #33. (BT note: Template variation vs Id10327/10323 (Rule #33 check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M143. `choice / select_208/DK / label`
- **Item:** `choice / select_208/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M144. `question / Id10319 / hint`
- **Item:** `question / Id10319 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `නොදනී නම්, "99" ඇතුළත් කරන්න. ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `If don't know, enter "99". If refused, enter "88".`
- **Corrected Text:** `නොදනී නම්, "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `If unknown, enter "99". If refused to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Converge `Id10183`/`Id10319` hints per Rule #33. (BT note: Minor template variation vs Id10183|hint (Rule #33 check).) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M145. `question / Id10414 / constraint_message`
- **Item:** `question / Id10414 / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `සිගරට් හෝ පයිප්ප තෝරා "ඔහු/ඇය දුම්කොළ දුම්බිව්වාද?" යන ප්‍රශ්නයට "නැත" තේරිය නොහැක. කරුණාකර ආපසු ගොස් තේරීම් නිවැරදි කරන්න.`
- **Blind Back-Translation (Before):** `Having selected cigarettes or pipe, "No" cannot be selected for the question "Did he/she smoke tobacco?". Please go back and correct the selections.`
- **Corrected Text:** `"ඔහු/ඇය කවදා හෝ දුම්කොළ දුම්බීම සිදු කළාද?" යන ප්‍රශ්නයට "නැත" යන්න තෝරා ඇති විට සිගරට් හෝ දුම් පයිප්පය තෝරාගත නොහැක. කරුණාකර ආපසු ගොස් තේරීම් නිවැරදි කරන්න.`
- **Verified Back-Translation (After):**
~~~text
Cigarettes or smoking pipe cannot be selected when "No" is selected for the question "Did he/she ever smoke tobacco?". Please go back and correct the selections.
~~~
- **Clinical / Verbal Autopsy Rationale:** Quote exact `Id10413|label` and `select_306/pipe` (`දුම් පයිප්පය`) and converge `Id10414/a/b` per Rule #33. VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M146. `question / Id10414_a / constraint_message`
- **Item:** `question / Id10414_a / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `"ඔහු/ඇය දුම්කොළ දුම් පානය කළාද?" යන ප්‍රශ්නයට "නැත" යන්න තෝරා ඇති විට සිගරට් හෝ පයිප්ප තෝරාගත නොහැක. කරුණාකර ආපසු ගොස් තේරීම් නිවැරදි කරන්න.`
- **Blind Back-Translation (Before):** `Cigarettes or pipe cannot be selected when "No" has been selected for the question "Did he/she smoke tobacco?". Please go back and correct the selections.`
- **Corrected Text:** `"ඔහු/ඇය කවදා හෝ දුම්කොළ දුම්බීම සිදු කළාද?" යන ප්‍රශ්නයට "නැත" යන්න තෝරා ඇති විට සිගරට් හෝ දුම් පයිප්පය තෝරාගත නොහැක. කරුණාකර ආපසු ගොස් තේරීම් නිවැරදි කරන්න.`
- **Verified Back-Translation (After):**
~~~text
Cigarettes or smoking pipe cannot be selected when "No" is selected for the question "Did he/she ever smoke tobacco?". Please go back and correct the selections.
~~~
- **Clinical / Verbal Autopsy Rationale:** Quote exact `Id10413|label` and `select_306/pipe` (`දුම් පයිප්පය`) and converge `Id10414/a/b` per Rule #33. (BT note: CROSS-PASTED CONSTRAINT & QUOTED QUESTION MISMATCH: attached to duration field Id10414_a, and quoted question differs from Id10413|label and Id10414|constraint_message.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M147. `question / Id10414_b / constraint_message`
- **Item:** `question / Id10414_b / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `"ඔහු/ඇය දුම්කොළ දුම් පානය කළාද?" යන ප්‍රශ්නයට "නැත" යන්න තෝරා ඇති විට සිගරට් හෝ පයිප්ප තෝරාගත නොහැක. කරුණාකර ආපසු ගොස් තේරීම් නිවැරදි කරන්න.`
- **Blind Back-Translation (Before):** `Cigarettes or pipe cannot be selected when "No" has been selected for the question "Did he/she smoke tobacco?". Please go back and correct the selections.`
- **Corrected Text:** `"ඔහු/ඇය කවදා හෝ දුම්කොළ දුම්බීම සිදු කළාද?" යන ප්‍රශ්නයට "නැත" යන්න තෝරා ඇති විට සිගරට් හෝ දුම් පයිප්පය තෝරාගත නොහැක. කරුණාකර ආපසු ගොස් තේරීම් නිවැරදි කරන්න.`
- **Verified Back-Translation (After):**
~~~text
Cigarettes or smoking pipe cannot be selected when "No" is selected for the question "Did he/she ever smoke tobacco?". Please go back and correct the selections.
~~~
- **Clinical / Verbal Autopsy Rationale:** Quote exact `Id10413|label` and `select_306/pipe` (`දුම් පයිප්පය`) and converge `Id10414/a/b` per Rule #33. (BT note: Same quoted question mismatch as Id10414_a|constraint_message.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M148. `question / Id10070 / hint`
- **Item:** `question / Id10070 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `මෙම තොරතුරු නොමැති නම් “-“ ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `If this information is not available, enter “-“.`
- **Corrected Text:** `මෙම තොරතුරු නොමැති නම් "-" ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `If this information is not available, enter "-".`
- **Clinical / Verbal Autopsy Rationale:** Replace malformed smart quotes `“-“` with ASCII `"-"` and converge per Rule #33. (BT note: Uses two left smart quotes `“-“` (and 'නොමැති නම්' vs 'ලබාගත නොහැකි නම්' in Id10053|hint — Rule #33 check).) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M149. `question / Id10072 / hint`
- **Item:** `question / Id10072 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `මෙම තොරතුරු නොමැති නම් “-“ ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):** `If this information is not available, enter “-“.`
- **Corrected Text:** `මෙම තොරතුරු නොමැති නම් "-" ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):** `If this information is not available, enter "-".`
- **Clinical / Verbal Autopsy Rationale:** Replace malformed smart quotes `“-“` with ASCII `"-"` and converge per Rule #33. (BT note: Uses two left smart quotes `“-“`.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M150. `question / Id10464 / hint`
- **Item:** `question / Id10464 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `මෙම විස්තරය නොමැති නම්, "-" (ලබාගත නොහැක) ලෙස සටහන් කරන්න.`
- **Blind Back-Translation (Before):** `If this detail is not available, record as "-" (Not available).`
- **Corrected Text:** `මෙම විස්තරය සඳහන්ව නැත්නම්, "-" (ලබාගත නොහැක) ලෙස සටහන් කරන්න.`
- **Verified Back-Translation (After):** `If this detail is not stated, record as "-" (not available).`
- **Clinical / Verbal Autopsy Rationale:** Converge all 8 MCCOD not-available hints per Rule #33. (BT note: RULE #33 TEMPLATE DRIFT across Id10464..Id10473 hints: Id10464 uses 'මෙම විස්තරය නොමැති නම්', Id10467 uses 'මෙම තොරතුර නොමැති නම්', and Id10468..473 use 'මෙම විස්තරය සඳහන්ව නැත්නම්'.) VA impact: Expands unexplained Latin abbreviations into plain spoken Sinhala for field interviewers and respondents.

### M151. `question / Id10464 / guidance_hint`
- **Item:** `question / Id10464 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This section aims to collect information from the international standard medical certificate of cause of death. This level of detail may or may not be present in the death certificate issued to the family. If this detail is not present, fill in “-” for Id10464–Id10473. Copy the cause of death from the first line of the death certificate. There should always be a cause recorded here. If a duration for which that cause was experienced is also recorded in the column beside the cause, enter that in Id10465.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මෙම කොටසෙහි අරමුණ වන්නේ මරණයට හේතුව දැක්වෙන ජාත්‍යන්තර සම්මත වෛද්‍ය සහතිකයෙන් තොරතුරු රැස් කිරීමයි. පවුලට නිකුත් කරන ලද මරණ සහතිකය තුළ මෙවැනි සවිස්තරාත්මක තොරතුරු තිබිය හැක හෝ නොතිබිය හැක. මෙම විස්තරය නොමැති නම්, Id10464–Id10473 සඳහා “-” ලෙස යොදන්න. මරණ සහතිකයේ පළමු පේළියේ ඇති මරණයට හේතුව පිටපත් කරන්න. මෙහි සැමවිටම යම් හේතුවක් සටහන්ව තිබිය යුතුය. එම හේතුව පැවති කාලසීමාවක්ද හේතුවට යාබද තීරුවේ සටහන් කර ඇත්නම්, එය Id10465 හි ඇතුළත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The purpose of this section is to collect information from the international standard medical certificate showing the cause of death. Such detailed information might or might not be present in the death certificate issued to the family. If this detail is absent, enter “-” for Id10464–Id10473. Copy the cause of death on the first line of the death certificate. Some cause should always be recorded here. If a duration for which that cause existed is also recorded in the column adjacent to the cause, enter it in Id10465.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම කොටසෙහි අරමුණ වන්නේ මරණයට හේතුව දැක්වෙන ජාත්‍යන්තර සම්මත වෛද්‍ය සහතිකයෙන් තොරතුරු රැස් කිරීමයි. පවුලට නිකුත් කරන ලද මරණ සහතිකය තුළ මෙවැනි සවිස්තරාත්මක තොරතුරු තිබිය හැක හෝ නොතිබිය හැක. මෙම විස්තරය නොමැති නම්, Id10464–Id10473 සඳහා "-" ලෙස යොදන්න. මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ පළමු පේළියේ ඇති මරණයට හේතුව පිටපත් කරන්න. මෙහි සැමවිටම යම් හේතුවක් සටහන්ව තිබිය යුතුය. එම හේතුව පැවති කාලසීමාවක්ද හේතුවට යාබද තීරුවේ සටහන් කර ඇත්නම්, එය Id10465 හි ඇතුළත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The purpose of this section is to collect information from the international standard Medical Certificate of Cause of Death. The death certificate issued to the family may or may not contain such detailed information. If this detail is not available, enter "-" for Id10464–Id10473. Copy the cause of death on the first line of the Medical Certificate of Cause of Death. There should always be some cause recorded here. If a duration for which that cause existed is also recorded in the column adjacent to the cause, enter it in Id10465.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Distinguish MCCOD (`මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ`) from civil death certificate across `Id10464`/`Id10465`. VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M152. `question / Id10465 / guidance_hint`
- **Item:** `question / Id10465 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This section aims to collect information from the international standard medical certificate of cause of death. This level of detail may or may not be present in the death certificate issued to the family. If this detail is not present, fill in “-” for Id10464–Id10473. Copy the cause of death from the first line of the death certificate. There should always be a cause recorded here. If a duration for which that cause was experienced is also recorded in the column beside the cause, enter that in Id10465.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මෙම කොටසෙහි අරමුණ වන්නේ මරණයට හේතුව දැක්වෙන ජාත්‍යන්තර සම්මත වෛද්‍ය සහතිකයෙන් තොරතුරු රැස් කිරීමයි. පවුලට නිකුත් කරන ලද මරණ සහතිකය තුළ මෙවැනි සවිස්තරාත්මක තොරතුරු තිබිය හැක හෝ නොතිබිය හැක. මෙම විස්තරය නොමැති නම්, Id10464–Id10473 සඳහා “-” ලෙස යොදන්න. මරණ සහතිකයේ පළමු පේළියේ ඇති මරණයට හේතුව පිටපත් කරන්න. මෙහි සැමවිටම යම් හේතුවක් සටහන්ව තිබිය යුතුය. එම හේතුව පැවති කාලසීමාවක්ද හේතුවට යාබද තීරුවේ සටහන් කර ඇත්නම්, එය Id10465 හි ඇතුළත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The purpose of this section is to collect information from the international standard medical certificate showing the cause of death. Such detailed information might or might not be present in the death certificate issued to the family. If this detail is absent, enter “-” for Id10464–Id10473. Copy the cause of death on the first line of the death certificate. Some cause should always be recorded here. If a duration for which that cause existed is also recorded in the column adjacent to the cause, enter it in Id10465.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම කොටසෙහි අරමුණ වන්නේ මරණයට හේතුව දැක්වෙන ජාත්‍යන්තර සම්මත වෛද්‍ය සහතිකයෙන් තොරතුරු රැස් කිරීමයි. පවුලට නිකුත් කරන ලද මරණ සහතිකය තුළ මෙවැනි සවිස්තරාත්මක තොරතුරු තිබිය හැක හෝ නොතිබිය හැක. මෙම විස්තරය නොමැති නම්, Id10464–Id10473 සඳහා "-" ලෙස යොදන්න. මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ පළමු පේළියේ ඇති මරණයට හේතුව පිටපත් කරන්න. මෙහි සැමවිටම යම් හේතුවක් සටහන්ව තිබිය යුතුය. එම හේතුව පැවති කාලසීමාවක්ද හේතුවට යාබද තීරුවේ සටහන් කර ඇත්නම්, එය Id10465 හි ඇතුළත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The purpose of this section is to collect information from the international standard Medical Certificate of Cause of Death. The death certificate issued to the family may or may not contain such detailed information. If this detail is not available, enter "-" for Id10464–Id10473. Copy the cause of death on the first line of the Medical Certificate of Cause of Death. There should always be some cause recorded here. If a duration for which that cause existed is also recorded in the column adjacent to the cause, enter it in Id10465.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Distinguish MCCOD (`මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ`) from civil death certificate across `Id10464`/`Id10465`. VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M153. `question / Id10466 / guidance_hint`
- **Item:** `question / Id10466 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Copy the cause from the second line of the death certificate if there is one listed as well as its duration.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණ සහතිකයේ දෙවන පේළියේ හේතුවක් සහ එහි කාලසීමාව සඳහන් කර ඇත්නම් එය පිටපත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">If a cause and its duration are mentioned on the second line of the death certificate, copy it.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ දෙවන පේළියේ හේතුවක් සහ එහි කාලසීමාව සඳහන් කර ඇත්නම් එය පිටපත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">If a cause and its duration are stated on the second line of the Medical Certificate of Cause of Death, copy it.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Distinguish MCCOD from civil death certificate across `Id10466`/`Id10467`. VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M154. `question / Id10467 / hint`
- **Item:** `question / Id10467 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `මෙම තොරතුර නොමැති නම්, "-" (ලබාගත නොහැක) ලෙස සටහන් කරන්න.`
- **Blind Back-Translation (Before):** `If this information is not available, record as "-" (Not available).`
- **Corrected Text:** `මෙම විස්තරය සඳහන්ව නැත්නම්, "-" (ලබාගත නොහැක) ලෙස සටහන් කරන්න.`
- **Verified Back-Translation (After):** `If this detail is not stated, record as "-" (not available).`
- **Clinical / Verbal Autopsy Rationale:** Converge all 8 MCCOD not-available hints per Rule #33. (BT note: Template variation vs Id10464 & Id10468..473 (Rule #33 check).) VA impact: Expands unexplained Latin abbreviations into plain spoken Sinhala for field interviewers and respondents.

### M155. `question / Id10467 / guidance_hint`
- **Item:** `question / Id10467 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Copy the cause from the second line of the death certificate if there is one listed as well as its duration.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණ සහතිකයේ දෙවන පේළියේ හේතුවක් සහ එහි කාලසීමාව සඳහන් කර ඇත්නම් එය පිටපත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">If a cause and its duration are mentioned on the second line of the death certificate, copy it.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ දෙවන පේළියේ හේතුවක් සහ එහි කාලසීමාව සඳහන් කර ඇත්නම් එය පිටපත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">If a cause and its duration are stated on the second line of the Medical Certificate of Cause of Death, copy it.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Distinguish MCCOD from civil death certificate across `Id10466`/`Id10467`. VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M156. `question / Id10468 / guidance_hint`
- **Item:** `question / Id10468 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Copy the cause from the third line of the death certificate if there is one listed as well as its duration.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණ සහතිකයේ තුන්වන පේළියේ හේතුවක් සහ එහි කාලසීමාව සඳහන් කර ඇත්නම් එය පිටපත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">If a cause and its duration are mentioned on the third line of the death certificate, copy it.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ තුන්වන පේළියේ හේතුවක් සහ එහි කාලසීමාව සඳහන් කර ඇත්නම් එය පිටපත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">If a cause and its duration are stated on the third line of the Medical Certificate of Cause of Death, copy it.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Distinguish MCCOD from civil death certificate and converge `Id10468`/`Id10469` per Rule #33. VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M157. `question / Id10469 / guidance_hint`
- **Item:** `question / Id10469 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Copy the cause from the third line of the death certificate if there is one listed as well as its duration.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණ සහතිකයේ තුන්වන පේළියේ හේතුවක් සඳහන් කර ඇත්නම්, එය සහ එහි පැවති කාලය පිටපත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">If a cause is mentioned on the third line of the death certificate, copy it and its duration.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ තුන්වන පේළියේ හේතුවක් සහ එහි කාලසීමාව සඳහන් කර ඇත්නම් එය පිටපත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">If a cause and its duration are stated on the third line of the Medical Certificate of Cause of Death, copy it.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Distinguish MCCOD from civil death certificate and converge `Id10468`/`Id10469` per Rule #33. VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M158. `question / Id10470 / guidance_hint`
- **Item:** `question / Id10470 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Copy the cause from the fourth line of the death certificate if there is one listed as well as its duration.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණ සහතිකයේ හතරවන පේළියේ හේතුවක් සඳහන් කර ඇත්නම්, එය සහ එහි පැවති කාලය පිටපත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">If a cause is mentioned on the fourth line of the death certificate, copy it and its duration.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ හතරවන පේළියේ හේතුවක් සහ එහි කාලසීමාව සඳහන් කර ඇත්නම් එය පිටපත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">If a cause and its duration are stated on the fourth line of the Medical Certificate of Cause of Death, copy it.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Distinguish MCCOD from civil death certificate across `Id10470`/`Id10471`. VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M159. `question / Id10471 / guidance_hint`
- **Item:** `question / Id10471 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Copy the cause from the fourth line of the death certificate if there is one listed as well as its duration.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණ සහතිකයේ හතරවන පේළියේ හේතුවක් සඳහන් කර ඇත්නම්, එය සහ එහි පැවති කාලය පිටපත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">If a cause is mentioned on the fourth line of the death certificate, copy it and its duration.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ හතරවන පේළියේ හේතුවක් සහ එහි කාලසීමාව සඳහන් කර ඇත්නම් එය පිටපත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">If a cause and its duration are stated on the fourth line of the Medical Certificate of Cause of Death, copy it.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Distinguish MCCOD from civil death certificate across `Id10470`/`Id10471`. VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M160. `question / Id10472 / guidance_hint`
- **Item:** `question / Id10472 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">List any contributing causes recorded in Part II of the death certificate.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණ සහතිකයේ II වන කොටසේ සටහන් කර ඇති දායක වූ හේතු කිසිවක් ඇත්නම් ඒවා ලැයිස්තුගත කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">If there are any contributing causes recorded in Part II of the death certificate, list them.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ 2 වන කොටසේ සටහන් කර ඇති දායක වූ හේතු කිසිවක් ඇත්නම් ඒවා ලැයිස්තුගත කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">List any contributing causes recorded in Part 2 of the Medical Certificate of Cause of Death.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Distinguish MCCOD from civil death certificate and localize `Part II` -> `2 වන කොටසේ` across `Id10472`/`Id10473`. VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M161. `question / Id10473 / guidance_hint`
- **Item:** `question / Id10473 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">List any contributing causes recorded in Part II of the death certificate.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණ සහතිකයේ II වන කොටසේ සටහන් කර ඇති දායක වූ හේතු කිසිවක් ඇත්නම් ඒවා ලැයිස්තුගත කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">If there are any contributing causes recorded in Part II of the death certificate, list them.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ 2 වන කොටසේ සටහන් කර ඇති දායක වූ හේතු කිසිවක් ඇත්නම් ඒවා ලැයිස්තුගත කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">List any contributing causes recorded in Part 2 of the Medical Certificate of Cause of Death.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Distinguish MCCOD from civil death certificate and localize `Part II` -> `2 වන කොටසේ` across `Id10472`/`Id10473`. VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M162. `choice / M_H_D_DK/DK / label`
- **Item:** `choice / M_H_D_DK/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M163. `choice / M_H_D_DK_REF/DK / label`
- **Item:** `choice / M_H_D_DK_REF/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M164. `choice / M_H_M_DK/DK / label`
- **Item:** `choice / M_H_M_DK/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M165. `choice / select_221/DK / label`
- **Item:** `choice / select_221/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M166. `choice / select_502/wheezing / label`
- **Item:** `choice / select_502/wheezing / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Wheezing`
- **Previous Text:** `හතිය (හුස්ම ගැනීමේදී ශබ්දයක් පිටවීම)`
- **Blind Back-Translation (Before):** `Panting/asthma (emitting a sound during breathing)`
- **Corrected Text:** `හතිය හෝ පපුවේ රූං හඬ (හුස්ම ගැනීමේදී එන විසිල් හඬ)`
- **Verified Back-Translation (After):** `Wheezing/panting or wheezing sound in the chest (whistling sound coming when breathing)`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Wheezing`): converge to canonical whistling-sound gloss. (BT note: Generic 'emitting a sound' rather than whistling sound (contrast select_501/wheezing).) VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M167. `choice / units_4/DK / label`
- **Item:** `choice / units_4/DK / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Doesn't know`
- **Previous Text:** `දන්නේ නැත`
- **Blind Back-Translation (Before):** `Don't know`
- **Corrected Text:** `නොදනී`
- **Verified Back-Translation (After):** `Does not know`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 choice-label convergence (`Doesn't know`): converge to canonical `'නොදනී'`. (BT note: Uses 'දන්නේ නැත'.) VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M168. `question / Id10179_1 / constraint_message`
- **Item:** `question / Id10179_1 / constraint_message`
- **Source:** `machine` *(pre-fix PASS — Rule #33 / code alignment)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Response should be less than the response for ID10176.`
- **Previous Text:** `පිළිතුර ID10176 සඳහා ලබා දුන් පිළිතුරට වඩා අඩු විය යුතුය.`
- **Blind Back-Translation (Before):** `The answer must be less than the answer given for ID10176.`
- **Corrected Text:** `පිළිතුර Id10176 සඳහා ලබා දුන් පිළිතුරට වඩා අඩු විය යුතුය.`
- **Verified Back-Translation (After):** `The answer must be less than the answer given for Id10176.`
- **Clinical / Verbal Autopsy Rationale:** Rule #88 ASCII `Id10176` casing parity (`ID10176` -> `Id10176`). VA impact: Enforces Rule #33 canonical consistency across repeated choice sets/templates and Policy #88 ASCII code alignment across the instrument.

### M169. `question / Interviewer / label`
- **Item:** `question / Interviewer / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `VA interviewer`
- **Previous Text:** `VA සම්මුඛ පරීක්ෂක`
- **Blind Back-Translation (Before):** `VA Interviewer`
- **Corrected Text:** `මරණයට හේතුව පිළිබඳ වාචික විමසීම් සම්මුඛ පරීක්ෂක`
- **Verified Back-Translation (After):** `Verbal Autopsy Interviewer`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin acronym 'VA' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M170. `question / presets / label`
- **Item:** `question / presets / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Preset HIV-Malaria mortality and season.`
- **Previous Text:** `කලින් සකසන ලද HIV-මැලේරියාව මරණ අනුපාතය සහ කාලගුණික ඍතුව.`
- **Blind Back-Translation (Before):** `Pre-set HIV-malaria mortality rate and weather season.`
- **Corrected Text:** `කලින් සකසන ලද එච්.අයි.වී.-මැලේරියා මරණ මට්ටම සහ කාලගුණික ඍතුව.`
- **Verified Back-Translation (After):** `Preset HIV-malaria mortality level and weather season.`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIV-` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'HIV' retained; trailing period present.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M171. `question / injuries_accidents_yes / guidance_hint`
- **Item:** `question / injuries_accidents_yes / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This is an opening question to check whether the death was associated with any injury or accident. If the response is “YES”, proceed with the following questions. These questions are generally straightforward and readily understood, with little potential for error in the response, except in the case of stigma or apprehension of involvement with police or other administration.If the answer is "NO", then skip to Id10351. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මෙය මරණය කිසියම් තුවාලයක් හෝ හදිසි අනතුරක් හා සම්බන්ධ දැයි පරීක්ෂා කිරීම සඳහා වන ආරම්භක ප්‍රශ්නයකි. පිළිතුර “ඔව්” නම්, පහත ප්‍රශ්න සමඟ ඉදිරියට යන්න. සමාජ අපවාදය හෝ පොලිසිය හෝ වෙනත් පරිපාලන ආයතන සම්බන්ධ වේ යැයි ඇති බිය නිසා හැර, සාමාන්‍යයෙන් මෙම ප්‍රශ්න සරල මෙන්ම පහසුවෙන් තේරුම් ගත හැකි බැවින් පිළිතුරු වල දෝෂ ඇතිවීමේ අවදානම අඩුය. පිළිතුර "නැත" නම්, Id10351 වෙත යන්න. කෙසේ වෙතත්, පිළිතුර "නොදනී/ප්‍රතික්ෂේප කළා" (DK/Ref) නම්, සම්මුඛ පරීක්ෂක විසින් තවදුරටත් විමසා බලා ඉදිරි ප්‍රශ්න කරගෙන යා යුතුය. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This is an opening question to check whether the death is related to any injury or accident. If the answer is “Yes”, proceed forward with the questions below. Except for fear of social stigma or that police or other administrative bodies will become involved, generally because these questions are simple and easy to understand, the risk of errors occurring in the answers is low. If the answer is "No", go to Id10351. However, if the answer is "Don't know/Refused" (DK/Ref), the interviewer must probe further and continue with the upcoming questions. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙය මරණය කිසියම් තුවාලයක් හෝ හදිසි අනතුරක් හා සම්බන්ධ දැයි පරීක්ෂා කිරීම සඳහා වන ආරම්භක ප්‍රශ්නයකි. පිළිතුර “ඔව්” නම්, පහත ප්‍රශ්න සමඟ ඉදිරියට යන්න. සමාජ අපවාදය හෝ පොලිසිය හෝ වෙනත් පරිපාලන ආයතන සම්බන්ධ වේ යැයි ඇති බිය නිසා හැර, සාමාන්‍යයෙන් මෙම ප්‍රශ්න සරල මෙන්ම පහසුවෙන් තේරුම් ගත හැකි බැවින් පිළිතුරුවල දෝෂ ඇතිවීමේ අවදානම අඩුය. පිළිතුර "නැත" නම්, Id10351 වෙත යන්න. කෙසේ වෙතත්, පිළිතුර "නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම්, සම්මුඛ පරීක්ෂක විසින් තවදුරටත් විමසා බලා ඉදිරි ප්‍රශ්න කරගෙන යා යුතුය. </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This is an opening question to check whether the death is related to any injury or accident. If the answer is “Yes”, proceed with the following questions. Except due to social stigma or fear that the police or other administrative bodies might get involved, usually because these questions are simple and easy to understand, the risk of errors in responses is low. If the answer is "No", go to Id10351. However, if the answer is "Don't know/Refused to answer", the interviewer should probe further and continue with the subsequent questions. </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `DK/Ref` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(DK/Ref)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M172. `question / neonatal_childC / label`
- **Item:** `question / neonatal_childC / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Neonatal child questions part C`
- **Previous Text:** `නවජන්ම සහ ළමා ප්‍රශ්න C කොටස`
- **Blind Back-Translation (Before):** `Neonatal and child questions Section C`
- **Corrected Text:** `නවජන්ම සහ ළමා ප්‍රශ්න ඇ කොටස`
- **Verified Back-Translation (After):** `Neonatal and Child Questions Part C`
- **Clinical / Verbal Autopsy Rationale:** Retains raw Latin section letter `'C'` in Sinhala section header. (BT note: Raw Latin 'C' used for section letter.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M173. `question / neonatal_childA / label`
- **Item:** `question / neonatal_childA / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Neonatal child questions part A`
- **Previous Text:** `නවජන්ම සහ ළමා ප්‍රශ්න A කොටස`
- **Blind Back-Translation (Before):** `Neonatal and child questions Section A`
- **Corrected Text:** `නවජන්ම සහ ළමා ප්‍රශ්න අ කොටස`
- **Verified Back-Translation (After):** `Neonatal and Child Questions Part A`
- **Clinical / Verbal Autopsy Rationale:** Retains raw Latin section letter `'A'` in Sinhala section header (`'අ'` or `'1'`). (BT note: Raw Latin 'A' used for section letter.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M174. `question / neonatal_childB / label`
- **Item:** `question / neonatal_childB / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(neonatal_childB) Neonatal child questions part B`
- **Previous Text:** `(neonatal_childB) නවජන්ම සහ ළමා ප්‍රශ්න B කොටස`
- **Blind Back-Translation (Before):** `(neonatal_childB) Neonatal and child questions Section B`
- **Corrected Text:** `(neonatal_childB) නවජන්ම සහ ළමා ප්‍රශ්න ආ කොටස`
- **Verified Back-Translation (After):** `(neonatal_childB) Neonatal and Child Questions Part B`
- **Clinical / Verbal Autopsy Rationale:** Leaks raw XLSForm group variable name `'(neonatal_childB)'` and raw Latin letter `'B'` into displayed Sinhala section header. (BT note: Prefix '(neonatal_childB)' and Latin 'B' preserved.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M175. `question / socialautopsy / label`
- **Item:** `question / socialautopsy / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Social Autopsy Questionnaire`
- **Previous Text:** `සමාජීය මරණ පරීක්ෂණ ප්‍රශ්නාවලිය`
- **Blind Back-Translation (Before):** `Social autopsy questionnaire`
- **Corrected Text:** `මරණයට බලපෑ සමාජීය තොරතුරු විමසීමේ ප්‍රශ්නාවලිය`
- **Verified Back-Translation (After):** `Questionnaire for inquiring into social information affecting death`
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque: `'සමාජීය මරණ පරීක්ෂණ තොරතුරු'` uses `'මරණ පරීක්ෂණය'` (the official Sri Lankan Sinhala term for a coroner's inquest / forensic post-mortem autopsy, cf. `doris_autopsy_requested`), alarming bereaved families. Use respectful inquiry phrasing (`'මරණයට බලපෑ සමාජීය තොරතුරු විමසීම'`). (BT note: සමාජීය මරණ පරීක්ෂණ literally = social post-mortem/death examination.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M176. `question / reachinghealthcare / label`
- **Item:** `question / reachinghealthcare / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Reaching health care facility (HCF)`
- **Previous Text:** `රෝහලක් හෝ සෞඛ්‍ය මධ්‍යස්ථානයක් (HCF) වෙත ළඟාවීම`
- **Blind Back-Translation (Before):** `Reaching a hospital or health center (HCF)`
- **Corrected Text:** `රෝහලක් හෝ සෞඛ්‍ය මධ්‍යස්ථානයක් වෙත ළඟාවීම`
- **Verified Back-Translation (After):** `Reaching a hospital or health facility`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HCF` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(HCF)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M177. `question / Id10010 / label`
- **Item:** `question / Id10010 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10010) [Name of VA interviewer]`
- **Previous Text:** `(Id10010) [වාචික මරණ පරීක්ෂණ (VA) සම්මුඛ පරීක්ෂකගේ නම]`
- **Blind Back-Translation (Before):** `(Id10010) [Name of the Verbal Autopsy (VA) interviewer]`
- **Corrected Text:** `(Id10010) [මරණයට හේතුව පිළිබඳ වාචික විමසීම් සම්මුඛ පරීක්ෂකගේ නම]`
- **Verified Back-Translation (After):** `(Id10010) [Name of the verbal autopsy interviewer regarding the cause of death]`
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque + raw Latin `'(VA)'`: `'වාචික මරණ පරීක්ෂණ (VA)'` uses forensic `'මරණ පරීක්ෂණ'` (coroner's inquest / post-mortem) and raw Latin `'(VA)'`. Use respectful Sinhala `'මරණයට හේතුව පිළිබඳ වාචික විමසීම්'` without `'(VA)'`. (BT note: Parenthetical raw Latin '(VA)' retained; වාචික මරණ පරීක්ෂණ = verbal death-examination/autopsy.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M178. `question / Id10010 / guidance_hint`
- **Item:** `question / Id10010 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record the name of the main VA interviewer here. The project office may add a list of interviewer names or recommend a standard format for reporting names (e.g. first name,surname).</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ප්‍රධාන වාචික මරණ පරීක්ෂණ (VA) සම්මුඛ පරීක්ෂකගේ නම මෙහි සටහන් කරන්න. ව්‍යාපෘති කාර්යාලය මඟින් සම්මුඛ පරීක්ෂකවරුන්ගේ නම් ලැයිස්තුවක් එක් කිරීමට හෝ නම් වාර්තා කිරීම සඳහා සම්මත ආකෘතියක් නිර්දේශ කිරීමට ඉඩ ඇත (උදා. මුල් නම, වාසගම).</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Record the name of the main Verbal Autopsy (VA) interviewer here. The project office may add a list of interviewers' names or recommend a standard format for reporting names (e.g. first name, surname).</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතුව පිළිබඳ වාචික විමසීමේ ප්‍රධාන සම්මුඛ පරීක්ෂකගේ නම මෙහි සටහන් කරන්න. ව්‍යාපෘති කාර්යාලය මඟින් සම්මුඛ පරීක්ෂකවරුන්ගේ නම් ලැයිස්තුවක් එක් කිරීමට හෝ නම් වාර්තා කිරීම සඳහා සම්මත ආකෘතියක් නිර්දේශ කිරීමට ඉඩ ඇත (උදා. මුල් නම, වාසගම).</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Record the name of the primary interviewer of the verbal autopsy regarding the cause of death here. The project office may add a list of interviewers' names or recommend a standard format for reporting names (e.g. first name, surname).</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ'`) + raw Latin `'(VA)'`. Use `'මරණයට හේතුව පිළිබඳ වාචික විමසීම්'`. (BT note: වාචික මරණ පරීක්ෂණ literally 'verbal death examination/inquest' + '(VA)'.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M179. `question / Id10010a / label`
- **Item:** `question / Id10010a / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10010a) [Age of VA interviewer]`
- **Previous Text:** `(Id10010a) [වාචික මරණ පරීක්ෂණ සම්මුඛ පරීක්ෂකගේ වයස]`
- **Blind Back-Translation (Before):** `(Id10010a) [Age of the Verbal Autopsy interviewer]`
- **Corrected Text:** `(Id10010a) [වාචික විමසීම් සම්මුඛ පරීක්ෂකගේ වයස]`
- **Verified Back-Translation (After):** `(Id10010a) [Age of the verbal autopsy interviewer]`
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ'`) in interviewer contact field; use `'වාචික විමසීම්'`. VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M180. `question / Id10010a / guidance_hint`
- **Item:** `question / Id10010a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record the age in years of the main VA interviewer here. Once filled in ODK Collect, the answer to the field becomes pre-filled. The field is not associated with cause of death assignment; however, it is useful information to see how the VA system is working. If interviewers do not wish to answer, enter “99”.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ප්‍රධාන වාචික මරණ පරීක්ෂණ සම්මුඛ පරීක්ෂකගේ වයස අවුරුදුවලින් මෙහි සටහන් කරන්න. ODK Collect හි එක් වරක් පිරවූ පසු, මෙම කොටසේ පිළිතුර කලින් පුරවන ලද්දක් ලෙස ස්වයංක්‍රීයව දිස්වනු ඇත. මෙම කොටස මරණයට හේතුව තීරණය කිරීමට සම්බන්ධ නොවේ; කෙසේ වෙතත්, වාචික මරණ පරීක්ෂණ පද්ධතිය ක්‍රියාත්මක වන ආකාරය සොයා බැලීමට එය ප්‍රයෝජනවත් තොරතුරකි. සම්මුඛ පරීක්ෂකවරුන් පිළිතුරු දීමට අකමැති නම්, “99” ඇතුළත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Record the age of the main Verbal Autopsy interviewer in years here. Once filled in ODK Collect, the answer to this section will automatically appear as pre-filled. This section is not related to determining the cause of death; however, it is useful information for examining how the Verbal Autopsy system operates. If interviewers are unwilling to answer, enter “99”.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">වාචික විමසීමේ ප්‍රධාන සම්මුඛ පරීක්ෂකගේ වයස අවුරුදුවලින් මෙහි සටහන් කරන්න. ඕ.ඩී.කේ. කලෙක්ට් හි එක් වරක් පිරවූ පසු, මෙම කොටසේ පිළිතුර කලින් පුරවන ලද්දක් ලෙස ස්වයංක්‍රීයව දිස්වනු ඇත. මෙම කොටස මරණයට හේතුව තීරණය කිරීමට සම්බන්ධ නොවේ; කෙසේ වෙතත්, වාචික විමසීම් පද්ධතිය ක්‍රියාත්මක වන ආකාරය සොයා බැලීමට එය ප්‍රයෝජනවත් තොරතුරකි. සම්මුඛ පරීක්ෂකවරුන් පිළිතුරු දීමට අකමැති නම්, “99” ඇතුළත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Record the age in years of the primary interviewer of the verbal autopsy here. Once filled in once in O.D.K. Collect, the answer in this field will automatically appear as pre-filled. This section is not related to determining the cause of death; however, it is useful information for examining how the verbal autopsy system operates. If interviewers are unwilling to answer, enter “99”.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ'`) + raw Latin `'ODK Collect'`; transliterate `'ඕ.ඩී.කේ. කලෙක්ට්'` and use `'වාචික විමසීම්'`. VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M181. `question / Id10010b / label`
- **Item:** `question / Id10010b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10010b) [Sex of VA interviewer]`
- **Previous Text:** `(Id10010b) [වාචික මරණ පරීක්ෂණ සම්මුඛ පරීක්ෂකගේ ස්ත්‍රී පුරුෂ භාවය]`
- **Blind Back-Translation (Before):** `(Id10010b) [Sex of the Verbal Autopsy interviewer]`
- **Corrected Text:** `(Id10010b) [වාචික විමසීම් සම්මුඛ පරීක්ෂකගේ ස්ත්‍රී පුරුෂ භාවය]`
- **Verified Back-Translation (After):** `(Id10010b) [Sex/gender of the verbal autopsy interviewer]`
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ'`) in interviewer sex field; use `'වාචික විමසීම්'`. VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M182. `question / Id10010b / guidance_hint`
- **Item:** `question / Id10010b / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record the sex of the main VA interviewer as female, male or ambiguous/intersex. Once filled in ODK Collect, the answer to the field becomes pre-filled.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ප්‍රධාන වාචික මරණ පරීක්ෂණ සම්මුඛ පරීක්ෂකගේ ස්ත්‍රී පුරුෂ භාවය ස්ත්‍රී, පුරුෂ හෝ අපැහැදිලි/අන්තර්ලිංගික ලෙස සටහන් කරන්න. ODK Collect හි එක් වරක් පිරවූ පසු, මෙම කොටසේ පිළිතුර කලින් පුරවන ලද්දක් ලෙස ස්වයංක්‍රීයව දිස්වනු ඇත.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Record the sex/gender of the main Verbal Autopsy interviewer as female, male, or unclear/intersex. Once filled in ODK Collect, the answer to this section will automatically appear as pre-filled.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">වාචික විමසීමේ ප්‍රධාන සම්මුඛ පරීක්ෂකගේ ස්ත්‍රී පුරුෂ භාවය ස්ත්‍රී, පුරුෂ හෝ අපැහැදිලි/අන්තර්ලිංගික ලෙස සටහන් කරන්න. ඕ.ඩී.කේ. කලෙක්ට් හි එක් වරක් පිරවූ පසු, මෙම කොටසේ පිළිතුර කලින් පුරවන ලද්දක් ලෙස ස්වයංක්‍රීයව දිස්වනු ඇත.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Record the sex/gender of the primary interviewer of the verbal autopsy as female, male, or unclear/intersex. Once filled in once in O.D.K. Collect, the answer in this field will automatically appear as pre-filled.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ'`) + raw Latin `'ODK Collect'`; transliterate `'ඕ.ඩී.කේ. කලෙක්ට්'` and use `'වාචික විමසීම්'`. (BT note: අපැහැදිලි/අන්තර්ලිංගික = unclear/intersex.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M183. `question / Id10010c / label`
- **Item:** `question / Id10010c / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10010c) [ID of VA interviewer]`
- **Previous Text:** `(Id10010c) [වාචික මරණ පරීක්ෂණ සම්මුඛ පරීක්ෂකගේ හැඳුනුම් අංකය]`
- **Blind Back-Translation (Before):** `(Id10010c) [ID number of the Verbal Autopsy interviewer]`
- **Corrected Text:** `(Id10010c) [වාචික විමසීම් සම්මුඛ පරීක්ෂකගේ හැඳුනුම් අංකය]`
- **Verified Back-Translation (After):** `(Id10010c) [ID number of the verbal autopsy interviewer]`
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ'`) in interviewer ID field; use `'වාචික විමසීම්'`. VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M184. `question / Id10010c / guidance_hint`
- **Item:** `question / Id10010c / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record a unique identifier code for the main VA interviewer. The interviewer ID can have numbers and letters. The kinds of IDs used for VA interviewers varies by sites. The project office should maintain a listing of the interviewer names and unique identifier codes.Once filled in ODK Collect, the answer to the field becomes pre-filled. Enter “NA” if ID of interviewer is not available.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ප්‍රධාන වාචික මරණ පරීක්ෂණ සම්මුඛ පරීක්ෂක සඳහා අනන්‍ය හඳුනාගැනීමේ කේතයක් සටහන් කරන්න. සම්මුඛ පරීක්ෂක හැඳුනුම් අංකය (ID) සඳහා අංක සහ අකුරු තිබිය හැක. වාචික මරණ පරීක්ෂණ සම්මුඛ පරීක්ෂකවරුන් සඳහා භාවිතා කරන හැඳුනුම්පත් වර්ග ස්ථානය අනුව වෙනස් වේ. ව්‍යාපෘති කාර්යාලය විසින් සම්මුඛ පරීක්ෂකවරුන්ගේ නම් සහ අනන්‍ය හඳුනාගැනීමේ කේත ලැයිස්තුවක් පවත්වා ගත යුතුය. ODK Collect හි එක් වරක් පිරවූ පසු, මෙම කොටසේ පිළිතුර කලින් පුරවන ලද්දක් ලෙස ස්වයංක්‍රීයව දිස්වනු ඇත. සම්මුඛ පරීක්ෂකගේ හැඳුනුම් අංකය නොමැති නම් “NA” ඇතුළත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Record a unique identification code for the main Verbal Autopsy interviewer. The interviewer identification number (ID) can have numbers and letters. The types of identification cards/IDs used for Verbal Autopsy interviewers vary by location. The project office should maintain a list of interviewers' names and unique identification codes. Once filled in ODK Collect, the answer to this section will automatically appear as pre-filled. If there is no interviewer identification number, enter “NA”.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">වාචික විමසීමේ ප්‍රධාන සම්මුඛ පරීක්ෂක සඳහා අනන්‍ය හඳුනාගැනීමේ කේතයක් සටහන් කරන්න. සම්මුඛ පරීක්ෂක හැඳුනුම් අංකය සඳහා අංක සහ අකුරු තිබිය හැක. වාචික විමසීම් සම්මුඛ පරීක්ෂකවරුන් සඳහා භාවිත කරන හැඳුනුම්පත් වර්ග ස්ථානය අනුව වෙනස් වේ. ව්‍යාපෘති කාර්යාලය විසින් සම්මුඛ පරීක්ෂකවරුන්ගේ නම් සහ අනන්‍ය හඳුනාගැනීමේ කේත ලැයිස්තුවක් පවත්වා ගත යුතුය. ඕ.ඩී.කේ. කලෙක්ට් හි එක් වරක් පිරවූ පසු, මෙම කොටසේ පිළිතුර කලින් පුරවන ලද්දක් ලෙස ස්වයංක්‍රීයව දිස්වනු ඇත. සම්මුඛ පරීක්ෂකගේ හැඳුනුම් අංකය නොමැති නම් “NA” ඇතුළත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Record a unique identification code for the primary interviewer of the verbal autopsy. The interviewer ID number may contain numbers and letters. The types of IDs used for verbal autopsy interviewers vary by site/location. The project office should maintain a list of interviewers' names and unique identification codes. Once filled in once in O.D.K. Collect, the answer in this field will automatically appear as pre-filled. If there is no interviewer ID number, enter “NA”.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ'`) + raw Latin `'(ID)'` and `'ODK Collect'` (keep literal ASCII `'"NA"'` sentinel untouched!). (BT note: Preserves 'NA' and '(ID)'.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M185. `question / language / guidance_hint`
- **Item:** `question / language / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Select the language used for the interview. The options of answers for this field are programmable at the project level. For instructions on how to modify the answer options for the questions, please refer to the ODK for VA: A quick guide. For changing the answers, in the choice worksheet of the ODK VA instrument at lines 3-5 it is possible to replace the values in the label column (currently English, Language 2, Language 3) with the languages used in the VA settings. If less than 3 languages are used, is it possible to remove one or more rows, or if more than 3 are used, is it possible to add one or more rows with the other languages (e.g language 4 Language 4).</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">සම්මුඛ සාකච්ඡාව සඳහා භාවිත කළ භාෂාව තෝරන්න. මෙම ක්ෂේත්‍රය සඳහා වන පිළිතුරු විකල්ප ව්‍යාපෘති මට්ටමින් සැකසිය හැක. ප්‍රශ්න සඳහා පිළිතුරු විකල්ප වෙනස් කරන්නේ කෙසේද යන්න පිළිබඳ උපදෙස් සඳහා, කරුණාකර ODK for VA: A quick guide වෙත යොමු වන්න. පිළිතුරු වෙනස් කිරීම සඳහා, ODK VA මෙවලමෙහි choice worksheet හි 3-5 පේළිවල ඇති label තීරුවේ අගයන් (දැනට English, Language 2, Language 3) VA පසුබිම්වල භාවිත කරන භාෂා සමඟ ප්‍රතිස්ථාපනය කළ හැක. භාෂා 3 කට වඩා අඩුවෙන් භාවිත කරන්නේ නම් පේළි එකක් හෝ කිහිපයක් ඉවත් කළ හැක, නැතහොත් 3 කට වඩා භාවිත කරන්නේ නම් වෙනත් භාෂා සහිත පේළි එකක් හෝ කිහිපයක් එක් කළ හැක (උදා. language 4 Language 4).</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the language used for the interview. Answer options for this field can be configured at the project level. For instructions on how to change answer options for questions, please refer to ODK for VA: A quick guide. To change answers, the values in the label column in rows 3-5 of the choice worksheet in the ODK VA tool (currently English, Language 2, Language 3) can be replaced with the languages used in the VA settings. If fewer than 3 languages are used, one or several rows can be removed, or if more than 3 are used, one or several rows with other languages can be added (e.g. language 4 Language 4).</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">සම්මුඛ සාකච්ඡාව සඳහා භාවිත කළ භාෂාව තෝරන්න. මෙම ක්ෂේත්‍රය සඳහා වන පිළිතුරු විකල්ප ව්‍යාපෘති මට්ටමින් සැකසිය හැක. ප්‍රශ්න සඳහා පිළිතුරු විකල්ප වෙනස් කරන්නේ කෙසේද යන්න පිළිබඳ උපදෙස් සඳහා, කරුණාකර "වාචික විමසීම් සඳහා ඕ.ඩී.කේ.: කෙටි මාර්ගෝපදේශය" වෙත යොමු වන්න. පිළිතුරු වෙනස් කිරීම සඳහා, ඕ.ඩී.කේ. වාචික විමසීම් මෙවලමෙහි විකල්ප වැඩ පත්‍රිකාවේ 3-5 පේළිවල ඇති ලේබල් තීරුවේ අගයන් (දැනට ඉංග්‍රීසි, භාෂාව 2, භාෂාව 3) වාචික විමසීම් පසුබිම්වල භාවිත කරන භාෂා සමඟ ප්‍රතිස්ථාපනය කළ හැක. භාෂා 3කට වඩා අඩුවෙන් භාවිත කරන්නේ නම් පේළි එකක් හෝ කිහිපයක් ඉවත් කළ හැක, නැතහොත් 3කට වඩා භාවිත කරන්නේ නම් වෙනත් භාෂා සහිත පේළි එකක් හෝ කිහිපයක් එක් කළ හැක (උදා. භාෂාව 4).</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the language used for the interview. The answer options for this field can be configured at the project level. For instructions on how to change answer options for questions, please refer to "ODK for Verbal Autopsy: Quick Guide". To change the answers, the values in the label column in rows 3-5 of the choices worksheet in the ODK Verbal Autopsy tool (currently English, Language 2, Language 3) can be replaced with the languages used in the verbal autopsy settings. One or more rows can be removed if fewer than 3 languages are used, or one or more rows with other languages can be added if more than 3 are used (e.g. Language 4).</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Untranslated / packed English guidance text: retains raw English `'ODK for VA: A quick guide'`, `'ODK VA'`, `'choice'`, `'worksheet'`, `'label::English'`, `'Language'`. Translate prose into clean Sinhala. VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M186. `question / Id10002 / label`
- **Item:** `question / Id10002 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10002) [Is this a region of high HIV/AIDS mortality?]`
- **Previous Text:** `(Id10002) [මෙය HIV/AIDS මරණ අනුපාතය ඉහළ කලාපයක්ද?]`
- **Blind Back-Translation (Before):** `(Id10002) [Is this a high HIV/AIDS mortality rate region?]`
- **Corrected Text:** `(Id10002) [මෙම ප්‍රදේශයේ එච්.අයි.වී./ඒඩ්ස් මරණ මට්ටම කුමක්ද?]`
- **Verified Back-Translation (After):** `(Id10002) [What is the HIV/AIDS mortality level in this area?]`
- **Clinical / Verbal Autopsy Rationale:** Yes/No question-frame mismatch with categorical `High / Low / Very low` options + raw Latin `'HIV/AIDS'`: `'මෙය HIV/AIDS මරණ අනුපාතය ඉහළ කලාපයක්ද?'` asks a Yes/No question ('Is this a high HIV/AIDS mortality region?') when options are `'ඉහළ'` / `'අඩු'` / `'ඉතා අඩු'`. Frame as level/category (`'මෙම ප්‍රදේශයේ එච්.අයි.වී./ඒඩ්ස් මරණ මට්ටම කුමක්ද?'`). (BT note: Raw Latin 'HIV/AIDS' retained.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M187. `question / Id10002 / hint`
- **Item:** `question / Id10002 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:red">Should be completed by the central office.HIGH corresponds to more than 1% of deaths due to HIV/AIDS, LOW around 0.1%, VERY LOW  less than 0.01%. Filling in during the interview is not mandatory. Usually the value is predetermined for the region.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:red">ප්‍රධාන කාර්යාලය මගින් සම්පූර්ණ කළ යුතුය. HIGH (ඉහළ) යන්නෙන් HIV/AIDS නිසා සිදුවන මරණ වලින් 1% කට වඩා වැඩි ප්‍රමාණයක්ද, LOW (අඩු) යන්නෙන් 0.1% ක් පමණද, VERY LOW (ඉතා අඩු) යන්නෙන් 0.01% කට වඩා අඩු ප්‍රමාණයක්ද අදහස් කෙරේ. සම්මුඛ සාකච්ඡාව අතරතුර මෙය පිරවීම අනිවාර්ය නොවේ. සාමාන්‍යයෙන් මෙම අගය අදාළ කලාපය සඳහා කලින් තීරණය කර ඇත.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:red">Must be completed by the head office. HIGH (high) means more than 1% of deaths due to HIV/AIDS, LOW (low) means about 0.1%, and VERY LOW (very low) means less than 0.01%. Filling this during the interview is not mandatory. Usually this value is pre-determined for the relevant region.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:red">ප්‍රධාන කාර්යාලය මගින් සම්පූර්ණ කළ යුතුය. "ඉහළ" යන්නෙන් එච්.අයි.වී./ඒඩ්ස් නිසා සිදුවන මරණවලින් 1%කට වඩා වැඩි ප්‍රමාණයක්ද, "අඩු" යන්නෙන් 0.1%ක් පමණද, "ඉතා අඩු" යන්නෙන් 0.01%කට වඩා අඩු ප්‍රමාණයක්ද අදහස් කෙරේ. සම්මුඛ සාකච්ඡාව අතරතුර මෙය පිරවීම අනිවාර්ය නොවේ. සාමාන්‍යයෙන් මෙම අගය අදාළ කලාපය සඳහා කලින් තීරණය කර ඇත.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:red">To be completed by the head office. "High" means more than 1% of deaths due to HIV/AIDS, "Low" means around 0.1%, and "Very low" means less than 0.01%. Filling this in during the interview is not mandatory. Usually this value is pre-determined for the relevant region.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIGH, HIV/AIDS, LOW, VERY` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: RAW ENGLISH TOKENS & THRESHOLD APPROXIMATION: contains raw Latin `HIGH`, `HIV/AIDS`, `LOW`, `VERY LOW`; translates 'LOW' threshold as '0.1% ක් පමණද' ('about 0.1%').) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M188. `question / Id10002 / guidance_hint`
- **Item:** `question / Id10002 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The answer to this question should be decided by the project office prior to the VA interview. The high mortality of HIV/AIDS is not based on a specific mortality of HIV in the study population, but on the regional mortality where the population is located. Typically, all countries in East and Southern Africa are classified as high mortality and the rest of the regions in AFRO, SEARO, WPRO and PAHO as low or very low mortality. HIGH corresponds to >1% of deaths, LOW around 0.1% and VERY LOW <0.01%. Filling in during the interview is not mandatory; the project office may make this question hidden to the interviewers.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නයට පිළිතුර VA සම්මුඛ සාකච්ඡාවට පෙර ව්‍යාපෘති කාර්යාලය විසින් තීරණය කළ යුතුය. HIV/AIDS මරණ අනුපාතය ඉහළ බව තීරණය වන්නේ අධ්‍යයනයට ලක්වන ජනගහනයේ විශේෂිත HIV මරණ අනුපාතය මත නොව, එම ජනගහනය පිහිටි කලාපීය මරණ අනුපාතය මතය. සාමාන්‍යයෙන්, නැගෙනහිර සහ දකුණු අප්‍රිකාවේ සියලුම රටවල් ඉහළ මරණ අනුපාතයක් ඇති රටවල් ලෙසද, AFRO, SEARO, WPRO සහ PAHO හි අනෙකුත් කලාප අඩු හෝ ඉතා අඩු මරණ අනුපාතයක් ඇති කලාප ලෙසද වර්ග කෙරේ. HIGH (ඉහළ) යනු මරණ වලින් >1% කි, LOW (අඩු) යනු 0.1% ක් පමණ වන අතර VERY LOW (ඉතා අඩු) යනු <0.01% කි. සම්මුඛ සාකච්ඡාව අතරතුර මෙය පිරවීම අනිවාර්ය නොවේ; ව්‍යාපෘති කාර්යාලයට මෙම ප්‍රශ්නය සම්මුඛ සාකච්ඡාකරුවන්ට නොපෙනෙන පරිදි සඟවා තැබිය හැකිය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The answer to this question must be decided by the project office prior to the VA interview. Whether the HIV/AIDS mortality rate is high is determined not on the specific HIV mortality rate of the population under study, but on the regional mortality rate where that population is located. Generally, all countries in Eastern and Southern Africa are classified as countries having a high mortality rate, and other regions of AFRO, SEARO, WPRO, and PAHO as regions having a low or very low mortality rate. HIGH (ඉහළ) is >1% of deaths, LOW (අඩු) is about 0.1%, and VERY LOW (ඉතා අඩු) is <0.01%. Filling this during the interview is not mandatory; the project office can keep this question hidden so it is not visible to interviewers.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නයට පිළිතුර වාචික විමසීම් සම්මුඛ සාකච්ඡාවට පෙර ව්‍යාපෘති කාර්යාලය විසින් තීරණය කළ යුතුය. එච්.අයි.වී./ඒඩ්ස් මරණ අනුපාතය ඉහළ බව තීරණය වන්නේ අධ්‍යයනයට ලක්වන ජනගහනයේ විශේෂිත එච්.අයි.වී. මරණ අනුපාතය මත නොව, එම ජනගහනය පිහිටි කලාපීය මරණ අනුපාතය මතය. සාමාන්‍යයෙන්, නැගෙනහිර සහ දකුණු අප්‍රිකාවේ සියලුම රටවල් ඉහළ මරණ අනුපාතයක් ඇති රටවල් ලෙසද, ලෝක සෞඛ්‍ය සංවිධානයේ අප්‍රිකානු, අග්නිදිග ආසියානු, බටහිර පැසිෆික් සහ ඇමරිකානු කලාපවල අනෙකුත් ප්‍රදේශ අඩු හෝ ඉතා අඩු මරණ අනුපාතයක් ඇති කලාප ලෙසද වර්ග කෙරේ. "ඉහළ" යනු මරණවලින් >1% කි, "අඩු" යනු 0.1%ක් පමණ වන අතර "ඉතා අඩු" යනු <0.01% කි. සම්මුඛ සාකච්ඡාව අතරතුර මෙය පිරවීම අනිවාර්ය නොවේ; ව්‍යාපෘති කාර්යාලයට මෙම ප්‍රශ්නය සම්මුඛ පරීක්ෂකවරුන්ට නොපෙනෙන පරිදි සඟවා තැබිය හැකිය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The answer to this question must be decided by the project office prior to the verbal autopsy interview. A high HIV/AIDS mortality rate is determined not by the specific HIV mortality rate of the study population, but by the regional mortality rate where that population is located. Generally, all countries in Eastern and Southern Africa are classified as countries with a high mortality rate, and other areas in the World Health Organization's African, South-East Asian, Western Pacific, and American regions are classified as regions with a low or very low mortality rate. "High" is >1% of deaths, "Low" is around 0.1%, and "Very low" is <0.01%. Filling this in during the interview is not mandatory; the project office may keep this question hidden so that it is not visible to interviewers.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA, HIV/AIDS, HIV, AFRO, SEARO, WPRO, PAHO, HIGH, LOW, VERY` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Includes English HIGH/LOW/VERY LOW with Sinhala in parentheses.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M189. `question / Id10003 / label`
- **Item:** `question / Id10003 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10003) [Is this a region of high malaria mortality?]`
- **Previous Text:** `(Id10003) [මෙය මැලේරියාව නිසා සිදුවන මරණ අනුපාතය ඉහළ කලාපයක්ද?]`
- **Blind Back-Translation (Before):** `(Id10003) [Is this a high mortality rate region due to malaria?]`
- **Corrected Text:** `(Id10003) [මෙම ප්‍රදේශයේ මැලේරියා මරණ මට්ටම කුමක්ද?]`
- **Verified Back-Translation (After):** `(Id10003) [What is the malaria mortality level in this area?]`
- **Clinical / Verbal Autopsy Rationale:** Yes/No question-frame mismatch with categorical `High / Low / Very low` options: `'මෙය මැලේරියාව නිසා සිදුවන මරණ අනුපාතය ඉහළ කලාපයක්ද?'` asks a Yes/No question when options are `'ඉහළ'` / `'අඩු'` / `'ඉතා අඩු'`. Frame as level/category (`'මෙම ප්‍රදේශයේ මැලේරියා මරණ මට්ටම කුමක්ද?'`). VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M190. `question / Id10003 / hint`
- **Item:** `question / Id10003 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:red">Should be completed by the central office.HIGH corresponds to more than 1% of deaths due to malaria, LOW around 0.1%, VERY LOW less than 0.01%. Filling in during the interview is not mandatory. Usually the value is predetermined for the region.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:red">ප්‍රධාන කාර්යාලය මගින් සම්පූර්ණ කළ යුතුය. HIGH (ඉහළ) යන්නෙන් මැලේරියාව නිසා සිදුවන මරණ වලින් 1% කට වඩා වැඩි ප්‍රමාණයක්ද, LOW (අඩු) යන්නෙන් 0.1% ක් පමණද, VERY LOW (ඉතා අඩු) යන්නෙන් 0.01% කට වඩා අඩු ප්‍රමාණයක්ද අදහස් කෙරේ. සම්මුඛ සාකච්ඡාව අතරතුර මෙය පිරවීම අනිවාර්ය නොවේ. සාමාන්‍යයෙන් මෙම අගය අදාළ කලාපය සඳහා කලින් තීරණය කර ඇත.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:red">Must be completed by the head office. HIGH (high) means more than 1% of deaths due to malaria, LOW (low) means about 0.1%, and VERY LOW (very low) means less than 0.01%. Filling this during the interview is not mandatory. Usually this value is pre-determined for the relevant region.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:red">ප්‍රධාන කාර්යාලය මගින් සම්පූර්ණ කළ යුතුය. "ඉහළ" යන්නෙන් මැලේරියාව නිසා සිදුවන මරණවලින් 1%කට වඩා වැඩි ප්‍රමාණයක්ද, "අඩු" යන්නෙන් 0.1%ක් පමණද, "ඉතා අඩු" යන්නෙන් 0.01%කට වඩා අඩු ප්‍රමාණයක්ද අදහස් කෙරේ. සම්මුඛ සාකච්ඡාව අතරතුර මෙය පිරවීම අනිවාර්ය නොවේ. සාමාන්‍යයෙන් මෙම අගය අදාළ කලාපය සඳහා කලින් තීරණය කර ඇත.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:red">To be completed by the head office. "High" means more than 1% of deaths due to malaria, "Low" means around 0.1%, and "Very low" means less than 0.01%. Filling this in during the interview is not mandatory. Usually this value is pre-determined for the relevant region.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIGH, LOW, VERY` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: RAW ENGLISH TOKENS & THRESHOLD APPROXIMATION: contains raw Latin `HIGH`, `LOW`, `VERY LOW`; translates 'LOW' threshold as '0.1% ක් පමණද' ('about 0.1%').) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M191. `question / Id10003 / guidance_hint`
- **Item:** `question / Id10003 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The answer to this question should be decided by the project office prior to the VA interview. The high mortality of malaria is not based on a specific mortality of malaria in the study population, but on the regional prevalence where the population is located. Typically, all countries in East and Southern Africa are classified as high mortality and the rest of the regions in AFRO, SEARO, WPRO and PAHO as low or very low mortality. HIGH corresponds to more than 1% of deaths, LOW around 0.1% and VERY LOW <0.01%. Filling in during the interview is not mandatory; the project office may make this question hidden to the interviewers.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නයට පිළිතුර VA සම්මුඛ සාකච්ඡාවට පෙර ව්‍යාපෘති කාර්යාලය විසින් තීරණය කළ යුතුය. මැලේරියාව නිසා සිදුවන මරණ අනුපාතය ඉහළ බව තීරණය වන්නේ අධ්‍යයනයට ලක්වන ජනගහනයේ විශේෂිත මැලේරියා මරණ අනුපාතය මත නොව, එම ජනගහනය පිහිටි කලාපයේ රෝග ව්‍යාප්තිය මතය. සාමාන්‍යයෙන්, නැගෙනහිර සහ දකුණු අප්‍රිකාවේ සියලුම රටවල් ඉහළ මරණ අනුපාතයක් ඇති රටවල් ලෙසද, AFRO, SEARO, WPRO සහ PAHO හි අනෙකුත් කලාප අඩු හෝ ඉතා අඩු මරණ අනුපාතයක් ඇති කලාප ලෙසද වර්ග කෙරේ. HIGH (ඉහළ) යනු මරණ වලින් 1% කට වඩා වැඩි ප්‍රමාණයක්ද, LOW (අඩු) යනු 0.1% ක් පමණ වන අතර VERY LOW (ඉතා අඩු) යනු <0.01% කි. සම්මුඛ සාකච්ඡාව අතරතුර මෙය පිරවීම අනිවාර්ය නොවේ; ව්‍යාපෘති කාර්යාලයට මෙම ප්‍රශ්නය සම්මුඛ සාකච්ඡාකරුවන්ට නොපෙනෙන පරිදි සඟවා තැබිය හැකිය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The answer to this question must be decided by the project office prior to the VA interview. Whether the mortality rate due to malaria is high is determined not on the specific malaria mortality rate of the population under study, but on the disease prevalence of the region where that population is located. Generally, all countries in Eastern and Southern Africa are classified as countries having a high mortality rate, and other regions of AFRO, SEARO, WPRO, and PAHO as regions having a low or very low mortality rate. HIGH (ඉහළ) is more than 1% of deaths, LOW (අඩු) is about 0.1%, and VERY LOW (ඉතා අඩු) is <0.01%. Filling this during the interview is not mandatory; the project office can keep this question hidden so it is not visible to interviewers.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නයට පිළිතුර වාචික විමසීම් සම්මුඛ සාකච්ඡාවට පෙර ව්‍යාපෘති කාර්යාලය විසින් තීරණය කළ යුතුය. මැලේරියාව නිසා සිදුවන මරණ අනුපාතය ඉහළ බව තීරණය වන්නේ අධ්‍යයනයට ලක්වන ජනගහනයේ විශේෂිත මැලේරියා මරණ අනුපාතය මත නොව, එම ජනගහනය පිහිටි කලාපයේ රෝග ව්‍යාප්තිය මතය. සාමාන්‍යයෙන්, නැගෙනහිර සහ දකුණු අප්‍රිකාවේ සියලුම රටවල් ඉහළ මරණ අනුපාතයක් ඇති රටවල් ලෙසද, ලෝක සෞඛ්‍ය සංවිධානයේ අප්‍රිකානු, අග්නිදිග ආසියානු, බටහිර පැසිෆික් සහ ඇමරිකානු කලාපවල අනෙකුත් ප්‍රදේශ අඩු හෝ ඉතා අඩු මරණ අනුපාතයක් ඇති කලාප ලෙසද වර්ග කෙරේ. "ඉහළ" යනු මරණවලින් 1%කට වඩා වැඩි ප්‍රමාණයක්ද, "අඩු" යනු 0.1%ක් පමණ වන අතර "ඉතා අඩු" යනු <0.01% කි. සම්මුඛ සාකච්ඡාව අතරතුර මෙය පිරවීම අනිවාර්ය නොවේ; ව්‍යාපෘති කාර්යාලයට මෙම ප්‍රශ්නය සම්මුඛ පරීක්ෂකවරුන්ට නොපෙනෙන පරිදි සඟවා තැබිය හැකිය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The answer to this question must be decided by the project office prior to the verbal autopsy interview. A high mortality rate due to malaria is determined not by the specific malaria mortality rate of the study population, but by the disease prevalence/spread in the region where that population is located. Generally, all countries in Eastern and Southern Africa are classified as countries with a high mortality rate, and other areas in the World Health Organization's African, South-East Asian, Western Pacific, and American regions are classified as regions with a low or very low mortality rate. "High" is more than 1% of deaths, "Low" is around 0.1%, and "Very low" is <0.01%. Filling this in during the interview is not mandatory; the project office may keep this question hidden so that it is not visible to interviewers.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA, AFRO, SEARO, WPRO, PAHO, HIGH, LOW, VERY` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Includes English HIGH/LOW/VERY LOW with Sinhala in parentheses.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M192. `question / Id10007 / label`
- **Item:** `question / Id10007 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10007) What is the full name of VA respondent?`
- **Previous Text:** `(Id10007) වාචික මරණ පරීක්ෂණයට (VA) පිළිතුරු දෙන පුද්ගලයාගේ සම්පූර්ණ නම කුමක්ද?`
- **Blind Back-Translation (Before):** `(Id10007) What is the full name of the person responding to the Verbal Autopsy (VA)?`
- **Corrected Text:** `(Id10007) මරණයට හේතුව පිළිබඳ වාචික විමසීමට පිළිතුරු දෙන පුද්ගලයාගේ සම්පූර්ණ නම කුමක්ද?`
- **Verified Back-Translation (After):** `(Id10007) What is the full name of the respondent to the verbal autopsy regarding the cause of death?`
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ (VA)'`) + raw Latin `'(VA)'` on respondent-facing question; use `'මරණයට හේතුව පිළිබඳ වාචික විමසීම'`. (BT note: Parenthetical raw Latin '(VA)' retained.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M193. `question / Id10007 / constraint_message`
- **Item:** `question / Id10007 / constraint_message`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Respondent name can contain letters and spaces only`
- **Previous Text:** `පිළිතුරු දෙන පුද්ගලයාගේ නම සඳහා ඇතුළත් කළ හැක්කේ අකුරු සහ හිස්තැන් (spaces) පමණි`
- **Blind Back-Translation (Before):** `Only letters and empty spaces (spaces) can be entered for the respondent's name`
- **Corrected Text:** `පිළිතුරු දෙන පුද්ගලයාගේ නම සඳහා ඇතුළත් කළ හැක්කේ අකුරු සහ හිස්තැන් පමණි`
- **Verified Back-Translation (After):** `Only letters and spaces can be entered for the respondent's name`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `spaces` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical English `(spaces)`.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M194. `question / Id10007a / label`
- **Item:** `question / Id10007a / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10007a) [What is the sex of VA respondent?]`
- **Previous Text:** `(Id10007a) [වාචික මරණ පරීක්ෂණයට (VA) පිළිතුරු දෙන පුද්ගලයාගේ ස්ත්‍රී පුරුෂ භාවය කුමක්ද?]`
- **Blind Back-Translation (Before):** `(Id10007a) [What is the sex of the person responding to the Verbal Autopsy (VA)?]`
- **Corrected Text:** `(Id10007a) [වාචික විමසීමට පිළිතුරු දෙන පුද්ගලයාගේ ස්ත්‍රී පුරුෂ භාවය කුමක්ද?]`
- **Verified Back-Translation (After):** `(Id10007a) [What is the sex/gender of the respondent to the verbal autopsy?]`
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ (VA)'`) + raw Latin `'(VA)'`; use `'වාචික විමසීම්'`. (BT note: Parenthetical raw Latin '(VA)' retained.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M195. `question / Id10007b / label`
- **Item:** `question / Id10007b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10007b) What is the age of VA respondent?`
- **Previous Text:** `(Id10007b) වාචික මරණ පරීක්ෂණයට (VA) පිළිතුරු දෙන පුද්ගලයාගේ වයස කීයද?`
- **Blind Back-Translation (Before):** `(Id10007b) What is the age of the person responding to the Verbal Autopsy (VA)?`
- **Corrected Text:** `(Id10007b) වාචික විමසීමට පිළිතුරු දෙන පුද්ගලයාගේ වයස කීයද?`
- **Verified Back-Translation (After):** `(Id10007b) What is the age of the respondent to the verbal autopsy?`
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ (VA)'`) + raw Latin `'(VA)'`; use `'වාචික විමසීම්'`. (BT note: Parenthetical raw Latin '(VA)' retained.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M196. `question / Id10009 / label`
- **Item:** `question / Id10009 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10009) Did you/the respondent live with the deceased in the period leading to her/his death?`
- **Previous Text:** `(Id10009) මියගිය පුද්ගලයාගේ මරණයට හේතු වූ කාලසීමාව තුළ ඔබ/පිළිතුරු දෙන පුද්ගලයා ඔහු/ඇය සමඟ ජීවත් වූවාද?`
- **Blind Back-Translation (Before):** `(Id10009) Did you/the respondent live with the deceased person during the period leading to his/her death?`
- **Corrected Text:** `(Id10009) මියගිය පුද්ගලයාගේ මරණයට පෙර ආසන්න කාලසීමාව තුළ ඔබ/පිළිතුරු දෙන පුද්ගලයා ඔහු/ඇය සමඟ ජීවත් වූවාද?`
- **Verified Back-Translation (After):** `(Id10009) Did you/the respondent live with the deceased person during the period immediately before his/her death?`
- **Clinical / Verbal Autopsy Rationale:** Causal distortion of `'in the period leading to her/his death'`: `'මියගිය පුද්ගලයාගේ මරණයට හේතු වූ කාලසීමාව තුළ'` literally means 'during the period that CAUSED the deceased's death'; render naturally as `'මියගිය පුද්ගලයාගේ මරණයට පෙර ආසන්න කාලසීමාව තුළ'`. (BT note: මරණයට හේතු වූ කාලසීමාව තුළ literally = during the period that caused/led to death.) VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M197. `question / Id10009 / guidance_hint`
- **Item:** `question / Id10009 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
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
<span style="color:blue">සුදුසු පිළිතුර තෝරන්න. මළ දරු උපත් හෝ අලුත උපන් බිළිඳු මරණ සම්බන්ධයෙන් නම්, ඍජුවම පිළිතුරක් තෝරා ගැනීමට පෙර පිළිතුරු දෙන පුද්ගලයාගෙන් අමතර පැහැදිලි කිරීමක් අවශ්‍ය විය හැක.</span>
<span style="color:blue">● පිළිතුරු දෙන පුද්ගලයා මව වන අතර එය මළ දරු උපතක් නම්, "ඔව්" ලෙස සටහන් කරන්න.</span>
<span style="color:blue">● පිළිතුරු දෙන පුද්ගලයා මව වන අතර එය අලුත උපන් බිළිඳකුගේ මරණයක් නම්, පිළිතුර බොහෝ දුරට "ඔව්" විය හැක, නමුත් පිළිතුරු දෙන පුද්ගලයා තමා බිළිඳා සමඟ නොසිටි අවස්ථාවක් සඳහන් කරන්නේ නම් එය "නැත" විය හැක.</span>
<span style="color:blue">● පිළිතුරු දෙන පුද්ගලයා මව නොවන අතර එය මළ දරු උපතක් නම්, පිළිතුරු දෙන පුද්ගලයා මියගිය පුද්ගලයාගේ මව සමඟ ජීවත් වූ බව සඳහන් කරන්නේ නම් "ඔව්" ලෙස සටහන් කරන්න. </span>
<span style="color:blue">● පිළිතුරු දෙන පුද්ගලයා මව නොවන අතර එය අලුත උපන් බිළිඳකු නම්, පිළිතුරු දෙන පුද්ගලයා මව සමඟ ජීවත් වූයේ නම් පිළිතුර බොහෝ විට "ඔව්" විය හැක. කෙසේ වෙතත්, මෙය පවතින තත්ත්වය මත රඳා පවතී (උදා. පිළිතුරු දෙන පුද්ගලයා සහ මව බිළිඳා සමඟ නොසිටීම). එබැවින් පිළිතුරු දෙන පුද්ගලයාගෙන් වැඩිදුර පැහැදිලි කිරීමක් අවශ්‍ය විය හැක. </span>
<span style="color:blue">සටහන: නිශ්චිත කාල රාමුවක් සඳහන් කර නොමැති නම්, ප්‍රශ්න සාමාන්‍යයෙන් යොමු වන්නේ "මරණයට හේතු වූ අසනීපය පැවති කාලය" වෙතය. සමහර තත්ත්වයන් (උදා. COPD - කල් පවතින පෙනහළු රෝගය නිසා ඇතිවන හුස්ම ගැනීමේ අපහසුතා) දිගු කලක් තිස්සේ එක දිගට පැවතී අවසානයේ මරණයට හේතු විය හැක. වෙනත් තත්ත්වයන් හෝ අසනීප නිසා අතීතයේ රෝග ලක්ෂණ පෙන්වා තිබිය හැකි නමුත්, මරණයට පෙර එම පුද්ගලයා එම රෝග ලක්ෂණ වලින් සුවය ලබා ඇත්නම්, ඒවා මරණයට සම්බන්ධ වීමට ඇති ඉඩකඩ අඩුය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the appropriate answer. Regarding stillbirths or newborn infant deaths, additional clarification from the respondent may be needed before directly selecting an answer.</span>
<span style="color:blue">● If the respondent is the mother and it is a stillbirth, record as "Yes".</span>
<span style="color:blue">● If the respondent is the mother and it is a newborn infant's death, the answer will very likely be "Yes", handle/note that if the respondent mentions an instance where she was not with the infant, it may be "No".</span>
<span style="color:blue">● If the respondent is not the mother and it is a stillbirth, record as "Yes" if the respondent states that they lived with the deceased person's mother. </span>
<span style="color:blue">● If the respondent is not the mother and it is a newborn infant, if the respondent lived with the mother the answer will mostly be "Yes". However, this depends on the prevailing situation (e.g. respondent and mother not being with the infant). Therefore further clarification from the respondent may be required. </span>
<span style="color:blue">Note: Unless a specific time frame is mentioned, questions generally refer to "the period of illness that led to death". Some conditions (e.g. COPD - breathing difficulties caused by chronic lung disease) may persist continuously for a long time and eventually lead to death. Other conditions or illnesses may have shown symptoms in the past, but if the person recovered from those symptoms before death, they are unlikely to be related to the death.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">සුදුසු පිළිතුර තෝරන්න. මළ දරු උපත් හෝ අලුත උපන් බිළිඳු මරණ සම්බන්ධයෙන් නම්, ඍජුවම පිළිතුරක් තෝරා ගැනීමට පෙර පිළිතුරු දෙන පුද්ගලයාගෙන් අමතර පැහැදිලි කිරීමක් අවශ්‍ය විය හැක.</span>
<span style="color:blue">● පිළිතුරු දෙන පුද්ගලයා මව වන අතර එය මළ දරු උපතක් නම්, "ඔව්" ලෙස සටහන් කරන්න.</span>
<span style="color:blue">● පිළිතුරු දෙන පුද්ගලයා මව වන අතර එය අලුත උපන් බිළිඳකුගේ මරණයක් නම්, පිළිතුර බොහෝ දුරට "ඔව්" විය හැක, නමුත් පිළිතුරු දෙන පුද්ගලයා තමා බිළිඳා සමඟ නොසිටි අවස්ථාවක් සඳහන් කරන්නේ නම් එය "නැත" විය හැක.</span>
<span style="color:blue">● පිළිතුරු දෙන පුද්ගලයා මව නොවන අතර එය මළ දරු උපතක් නම්, පිළිතුරු දෙන පුද්ගලයා මියගිය පුද්ගලයාගේ මව සමඟ ජීවත් වූ බව සඳහන් කරන්නේ නම් "ඔව්" ලෙස සටහන් කරන්න. </span>
<span style="color:blue">● පිළිතුරු දෙන පුද්ගලයා මව නොවන අතර එය අලුත උපන් බිළිඳකු නම්, පිළිතුරු දෙන පුද්ගලයා මව සමඟ ජීවත් වූයේ නම් පිළිතුර බොහෝ විට "ඔව්" විය හැක. කෙසේ වෙතත්, මෙය පවතින තත්ත්වය මත රඳා පවතී (උදා. පිළිතුරු දෙන පුද්ගලයා සහ මව බිළිඳා සමඟ නොසිටීම). එබැවින් පිළිතුරු දෙන පුද්ගලයාගෙන් වැඩිදුර පැහැදිලි කිරීමක් අවශ්‍ය විය හැක. </span>
<span style="color:blue">සටහන: නිශ්චිත කාල රාමුවක් සඳහන් කර නොමැති නම්, ප්‍රශ්න සාමාන්‍යයෙන් යොමු වන්නේ "මරණයට හේතු වූ අසනීපය පැවති කාලය" වෙතය. සමහර තත්ත්වයන් (උදා. නිදන්ගත ශ්වසන අවහිරතා රෝගය හෙවත් කල් පවතින පෙනහළු රෝගය නිසා ඇතිවන හුස්ම ගැනීමේ අපහසුතා) දිගු කලක් තිස්සේ එක දිගට පැවතී අවසානයේ මරණයට හේතු විය හැක. වෙනත් තත්ත්වයන් හෝ අසනීප නිසා අතීතයේ රෝග ලක්ෂණ පෙන්වා තිබිය හැකි නමුත්, මරණයට පෙර එම පුද්ගලයා එම රෝග ලක්ෂණවලින් සුවය ලබා ඇත්නම්, ඒවා මරණයට සම්බන්ධ වීමට ඇති ඉඩකඩ අඩුය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the appropriate answer. Regarding stillbirths or newborn infant deaths, additional clarification from the respondent may be needed before directly selecting an answer.</span>
<span style="color:blue">● If the respondent is the mother and it is a stillbirth, record as "Yes".</span>
<span style="color:blue">● If the respondent is the mother and it is a newborn infant's death, the answer is very likely "Yes", but if the respondent mentions an instance where she was not with the infant, it could be "No".</span>
<span style="color:blue">● If the respondent is not the mother and it is a stillbirth, record as "Yes" if the respondent mentions that they lived with the deceased person's mother. </span>
<span style="color:blue">● If the respondent is not the mother and it is a newborn infant, if the respondent lived with the mother the answer is often "Yes". However, this depends on the situation (e.g. the respondent and the mother not being with the infant). Therefore, further clarification from the respondent may be required. </span>
<span style="color:blue">Note: Unless a specific timeframe is stated, questions generally refer to "the duration of the illness that led to death". Some conditions (e.g. breathing difficulties caused by chronic obstructive pulmonary disease, i.e., long-standing lung disease) may persist continuously for a long time and eventually cause death. Although symptoms may have been shown in the past due to other conditions or illnesses, if that person had recovered from those symptoms prior to death, they are less likely to be related to the death.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COPD` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains Latin 'COPD' with Sinhala gloss.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M198. `question / Id10013 / guidance_hint`
- **Item:** `question / Id10013 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Select the appropriate response. If the respondent did not give consent, close the interview here, and record the time the interview was completed.Consent is asked following Id10007-10009 as the minimum information needed for quality control of VA processes. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">සුදුසු පිළිතුර තෝරන්න. පිළිතුරු දෙන පුද්ගලයා කැමැත්ත ලබා නොදුන්නේ නම්, සම්මුඛ සාකච්ඡාව මෙතැනින් අවසන් කර, සම්මුඛ සාකච්ඡාව අවසන් වූ වේලාව සටහන් කරන්න. වාචික මරණ පරීක්ෂණ ක්‍රියාවලියේ තත්ත්ව පාලනය සඳහා අවශ්‍ය අවම තොරතුරු ලෙස Id10007-10009 න් පසුව කැමැත්ත විමසනු ලැබේ. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the appropriate answer. If the respondent did not give consent, end the interview right here, and record the time the interview ended. Consent is asked after Id10007-10009 as the minimum information required for quality control of the Verbal Autopsy process. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">සුදුසු පිළිතුර තෝරන්න. පිළිතුරු දෙන පුද්ගලයා කැමැත්ත ලබා නොදුන්නේ නම්, සම්මුඛ සාකච්ඡාව මෙතැනින් අවසන් කර, සම්මුඛ සාකච්ඡාව අවසන් වූ වේලාව සටහන් කරන්න. මරණයට හේතුව පිළිබඳ වාචික විමසීමේ ක්‍රියාවලියේ තත්ත්ව පාලනය සඳහා අවශ්‍ය අවම තොරතුරු ලෙස Id10007-10009 න් පසුව කැමැත්ත විමසනු ලැබේ. </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the appropriate answer. If the respondent did not give consent, end the interview right here and record the time the interview ended. Consent is asked after Id10007-10009 as the minimum information required for quality control of the cause-of-death verbal autopsy process. </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ සම්මුඛ සාකච්ඡාව'`) in consent guidance; use `'මරණයට හේතුව පිළිබඳ වාචික විමසීමේ සම්මුඛ සාකච්ඡාව'`. VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M199. `question / abha_number / label`
- **Item:** `question / abha_number / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `ABHA number of the deceased (14 digits), if known`
- **Previous Text:** `මියගිය පුද්ගලයාගේ ABHA (ආයුෂ්මාන් භාරත් සෞඛ්‍ය ගිණුම්) අංකය (ඉලක්කම් 14), දන්නේ නම්`
- **Blind Back-Translation (Before):** `Deceased person's ABHA (Ayushman Bharat Health Account) number (14 digits), if known`
- **Corrected Text:** `මියගිය පුද්ගලයාගේ ආයුෂ්මාන් භාරත් සෞඛ්‍ය ගිණුම් (ආභා) අංකය (ඉලක්කම් 14), දන්නේ නම්`
- **Verified Back-Translation (After):** `Deceased person's Ayushman Bharat Health Account (ABHA) number (14 digits), if known`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ABHA` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'ABHA' retained alongside Sinhala expansion.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M200. `question / abha_number / hint`
- **Item:** `question / abha_number / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Ayushman Bharat Health Account number, e.g. 12-3456-7890-1234`
- **Previous Text:** `ආයුෂ්මාන් භාරත් සෞඛ්‍ය ගිණුම් (ABHA) අංකය, උදා. 12-3456-7890-1234`
- **Blind Back-Translation (Before):** `Ayushman Bharat Health Account (ABHA) number, e.g. 12-3456-7890-1234`
- **Corrected Text:** `ආයුෂ්මාන් භාරත් සෞඛ්‍ය ගිණුම් (ආභා) අංකය, උදා. 12-3456-7890-1234`
- **Verified Back-Translation (After):** `Ayushman Bharat Health Account (ABHA) number, e.g. 12-3456-7890-1234`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ABHA` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin `(ABHA)`.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M201. `question / abha_address / label`
- **Item:** `question / abha_address / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `ABHA address of the deceased, if known`
- **Previous Text:** `දන්නේ නම්, මියගිය පුද්ගලයා ගේ ABHA ලිපිනය`
- **Blind Back-Translation (Before):** `If known, the deceased person's ABHA address`
- **Corrected Text:** `දන්නේ නම්, මියගිය පුද්ගලයාගේ ආභා (ආයුෂ්මාන් භාරත් සෞඛ්‍ය ගිණුම්) ලිපිනය`
- **Verified Back-Translation (After):** `If known, the deceased person's ABHA (Ayushman Bharat Health Account) address`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ABHA` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'ABHA' retained; minor spacing 'පුද්ගලයා ගේ'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M202. `question / Id10019 / guidance_hint`
- **Item:** `question / Id10019 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Verify the biological sex of the deceased in the paperwork/electronic list on the assigned verbal autopsy case with what is reported by the respondent. If it is inconsistent, report this to the supervisor. Make sure you select the correct response box. If you select the wrong box, the cause of death could be incorrect. If the biological sex is not typically male or female, select “ambiguous genitalia/intersex”. This selection may be the appropriate choice if the baby had a rare condition in which an infant's external genitals do not appear to be clearly either male or female. In such cases, the genitals may not be well-formed, or the baby may have characteristics of both sexes.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ඔබට පවරා ඇති වාචික මරණ පරීක්ෂණ සිද්ධියට අදාළ ලිපි ලේඛනවල/විද්‍යුත් ලැයිස්තුවේ ඇති මියගිය පුද්ගලයාගේ ජෛව විද්‍යාත්මක ස්ත්‍රී පුරුෂ භාවය, පිළිතුරු දෙන පුද්ගලයා පවසන දෙය සමඟ සසඳා තහවුරු කරගන්න. ඒවා නොගැළපේ නම්, ඒ බව අධීක්ෂකවරයාට දන්වන්න. නිවැරදි පිළිතුරු කොටුව තෝරාගැනීමට වගබලා ගන්න. ඔබ වැරදි කොටුවක් තේරුවහොත්, මරණයට හේතුව වැරදි විය හැක. ජෛව විද්‍යාත්මක ස්ත්‍රී පුරුෂ භාවය පැහැදිලිවම පිරිමි හෝ ගැහැණු නොවේ නම්, “පැහැදිලි නොවන ලිංගික අවයව/අන්තර්ලිංගික” යන්න තෝරන්න. බිළිඳෙකුගේ බාහිර ලිංගික අවයව පැහැදිලිවම පිරිමි හෝ ගැහැණු ලෙස නොපෙනෙන දුර්ලභ තත්ත්වයක් දරුවාට තිබුණේ නම් මෙම තේරීම සුදුසු විය හැක. එවැනි අවස්ථාවලදී, ලිංගික අවයව නිසි ලෙස සෑදී නොතිබිය හැක, නැතහොත් දරුවාට ස්ත්‍රී පුරුෂ දෙපාර්ශ්වයේම ලක්ෂණ තිබිය හැක.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Compare and confirm whether the biological sex of the deceased person in the documents/electronic list pertaining to the Verbal Autopsy case assigned to you matches what the respondent says. If they do not match, inform the supervisor about that. Take care to select the correct answer box. If you select a wrong box, the cause of death may be wrong. If the biological sex is not clearly male or female, select “Unclear genitalia/intersex”. This choice may be appropriate if the child had a rare condition where an infant's external genitalia do not clearly appear male or female. In such cases, the genitalia may not be properly formed, or the child may have characteristics of both sexes.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ඔබට පවරා ඇති මරණයට හේතුව පිළිබඳ වාචික විමසීමේ සිද්ධියට අදාළ ලිපි ලේඛනවල/විද්‍යුත් ලැයිස්තුවේ ඇති මියගිය පුද්ගලයාගේ ජෛව විද්‍යාත්මක ස්ත්‍රී පුරුෂ භාවය, පිළිතුරු දෙන පුද්ගලයා පවසන දෙය සමඟ සසඳා තහවුරු කරගන්න. ඒවා නොගැළපේ නම්, ඒ බව අධීක්ෂකවරයාට දන්වන්න. නිවැරදි පිළිතුරු කොටුව තෝරාගැනීමට වගබලා ගන්න. ඔබ වැරදි කොටුවක් තේරුවහොත්, මරණයට හේතුව වැරදි විය හැක. ජෛව විද්‍යාත්මක ස්ත්‍රී පුරුෂ භාවය පැහැදිලිවම පිරිමි හෝ ගැහැණු නොවේ නම්, “පැහැදිලි නොවන ලිංගික අවයව/අන්තර්ලිංගික” යන්න තෝරන්න. බිළිඳෙකුගේ බාහිර ලිංගික අවයව පැහැදිලිවම පිරිමි හෝ ගැහැණු ලෙස නොපෙනෙන දුර්ලභ තත්ත්වයක් දරුවාට තිබුණේ නම් මෙම තේරීම සුදුසු විය හැක. එවැනි අවස්ථාවලදී, ලිංගික අවයව නිසි ලෙස සෑදී නොතිබිය හැක, නැතහොත් දරුවාට ස්ත්‍රී පුරුෂ දෙපාර්ශ්වයේම ලක්ෂණ තිබිය හැක.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Compare and verify the deceased person's biological sex in the documents/electronic list pertaining to the cause-of-death verbal autopsy case assigned to you with what the respondent states. If they do not match, inform the supervisor. Make sure to select the correct answer box. If you select a wrong box, the cause of death may be wrong. If the biological sex is not clearly male or female, select “Ambiguous genitalia/intersex”. This choice may be appropriate if the child had a rare condition in which a baby's external genitalia do not appear clearly male or female. In such cases, the genitalia may not have formed properly, or the child may have characteristics of both sexes.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ සිද්ධියට'`); use `'වාචික විමසීමේ සිද්ධියට'`. VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M203. `question / Id10020 / guidance_hint`
- **Item:** `question / Id10020 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">If you do not know the full date of birth, select the option “NO”; you will then skip the next question on date of birth (Id10021) to specify the date – and jump to the question on knowing the date of death (Id10022). This happens automatically in ODK. In some cases, particularly for elderly adults, the use of community calendars of significant historical events may facilitate the approximation of a year of birth.If the response is “YES”, complete the date of birth</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ඔබ සම්පූර්ණ උපන් දිනය නොදන්නේ නම්, “නැත” යන විකල්පය තෝරන්න; එවිට ඔබ දිනය සඳහන් කිරීම සඳහා වන උපන් දිනය පිළිබඳ ඊළඟ ප්‍රශ්නය (Id10021) මඟහැර - මරණ දිනය දන්නේද යන්න පිළිබඳ ප්‍රශ්නයට (Id10022) යනු ඇත. ODK හි මෙය ස්වයංක්‍රීයව සිදු වේ. සමහර අවස්ථාවලදී, විශේෂයෙන් වැඩිහිටියන් සඳහා, වැදගත් ඓතිහාසික සිදුවීම් ඇතුළත් ප්‍රජා දින දර්ශන භාවිත කිරීමෙන් උපන් වර්ෂය ආසන්න වශයෙන් නිගමනය කරගැනීමට පහසු විය හැක. පිළිතුර “ඔව්” නම්, උපන් දිනය සම්පූර්ණ කරන්න</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">If you do not know the full date of birth, select the “No” option; then you will skip the next question on date of birth for specifying the date (Id10021) - and go to the question on whether the date of death is known (Id10022). In ODK this happens automatically. In some instances, especially for adults/elderly, using community calendars containing important historical events can make it easy to approximately deduce the year of birth. If the answer is “Yes”, complete the date of birth</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ඔබ සම්පූර්ණ උපන් දිනය නොදන්නේ නම්, “නැත” යන විකල්පය තෝරන්න; එවිට ඔබ දිනය සඳහන් කිරීම සඳහා වන උපන් දිනය පිළිබඳ ඊළඟ ප්‍රශ්නය (Id10021) මඟහැර - මරණ දිනය දන්නේද යන්න පිළිබඳ ප්‍රශ්නයට (Id10022) යනු ඇත. ඕ.ඩී.කේ. හි මෙය ස්වයංක්‍රීයව සිදු වේ. සමහර අවස්ථාවලදී, විශේෂයෙන් වැඩිහිටියන් සඳහා, වැදගත් ඓතිහාසික සිදුවීම් ඇතුළත් ප්‍රජා දින දර්ශන භාවිත කිරීමෙන් උපන් වර්ෂය ආසන්න වශයෙන් නිගමනය කරගැනීමට පහසු විය හැක. පිළිතුර “ඔව්” නම්, උපන් දිනය සම්පූර්ණ කරන්න</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">If you do not know the full date of birth, select the “No” option; then you will skip the next question on date of birth for specifying the date (Id10021) - and go to the question on whether the date of death is known (Id10022). In O.D.K. this happens automatically. In some cases, especially for older people/adults, using community calendars containing important historical events may make it easier to approximately deduce the year of birth. If the answer is “Yes”, complete the date of birth</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ODK` inside Sinhala text; transliterate or replace with natural Sinhala. VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M204. `question / Id10021 / guidance_hint`
- **Item:** `question / Id10021 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record the date of birth. The format for date is in day, month, year (dd/mm/yyyy). This will be a calendar format for ODK.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">උපන් දිනය සටහන් කරන්න. දිනය සඳහා ආකෘතිය වන්නේ දිනය, මාසය, වර්ෂය (දිනය/මාසය/වර්ෂය - dd/mm/yyyy) වේ. ODK සඳහා මෙය දින දර්ශන ආකාරයෙන් පවතිනු ඇත.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Record the date of birth. The format for the date is day, month, year (day/month/year - dd/mm/yyyy). For ODK this will be in calendar form.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">උපන් දිනය සටහන් කරන්න. දිනය සඳහා ආකෘතිය වන්නේ දිනය, මාසය, වර්ෂය (දිදි/මාමා/වවවව) වේ. ඕ.ඩී.කේ. සඳහා මෙය දින දර්ශන ආකාරයෙන් පවතිනු ඇත.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Record the date of birth. The format for the date is day, month, year (DD/MM/YYYY). For O.D.K. this will be in the form of a calendar.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `dd/mm/yyyy, ODK` inside Sinhala text; transliterate or replace with natural Sinhala. VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M205. `question / Id10022 / guidance_hint`
- **Item:** `question / Id10022 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The list of deaths in the paperwork on the assigned verbal autopsy case should have this information, but the question should also be asked of respondents. NOTE: For ODK you will need to have the full date of death to enter it. If you do not have the full date of death you should select “NO”. Then in ODK, you will be asked an additional question about the year of death. Fill in the year of death in four digits. For the paper version of the questionnaire, if they are unsure of the date enter the year of death if known. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">පවරා ඇති වාචික මරණ පරීක්ෂණ සිද්ධියට අදාළ ලිපි ලේඛනවල ඇති මරණ ලැයිස්තුවේ මෙම තොරතුරු තිබිය යුතු නමුත්, මෙම ප්‍රශ්නය පිළිතුරු දෙන පුද්ගලයාගෙන්ද ඇසිය යුතුය. සටහන: ODK සඳහා එය ඇතුළත් කිරීමට ඔබට සම්පූර්ණ මරණ දිනය තිබිය යුතුය. ඔබ සතුව සම්පූර්ණ මරණ දිනය නොමැති නම් ඔබ “නැත” යන්න තෝරාගත යුතුය. එවිට ODK හිදී, ඔබෙන් මරණය සිදු වූ වර්ෂය පිළිබඳව අමතර ප්‍රශ්නයක් අසනු ඇත. මරණය සිදු වූ වර්ෂය ඉලක්කම් හතරකින් ඇතුළත් කරන්න. ප්‍රශ්නාවලියේ මුද්‍රිත පිටපත සඳහා, ඔවුන්ට දිනය පිළිබඳව විශ්වාසයක් නැතිනම්, දන්නේ නම් මරණය සිදු වූ වර්ෂය ඇතුළත් කරන්න. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Although this information should be in the death list in the documents pertaining to the assigned Verbal Autopsy case, this question must also be asked of the respondent. Note: For ODK you must have the full date of death to enter it. If you do not have the full date of death in hand you must select “No”. Then in ODK, you will be asked an additional question about the year in which the death occurred. Enter the year the death occurred in four digits. For the printed copy of the questionnaire, if they are unsure about the date, enter the year the death occurred if known. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">පවරා ඇති මරණයට හේතුව පිළිබඳ වාචික විමසීමේ සිද්ධියට අදාළ ලිපි ලේඛනවල ඇති මරණ ලැයිස්තුවේ මෙම තොරතුරු තිබිය යුතු නමුත්, මෙම ප්‍රශ්නය පිළිතුරු දෙන පුද්ගලයාගෙන්ද ඇසිය යුතුය. සටහන: ඕ.ඩී.කේ. සඳහා එය ඇතුළත් කිරීමට ඔබට සම්පූර්ණ මරණ දිනය තිබිය යුතුය. ඔබ සතුව සම්පූර්ණ මරණ දිනය නොමැති නම් ඔබ “නැත” යන්න තෝරාගත යුතුය. එවිට ඕ.ඩී.කේ. හිදී, ඔබෙන් මරණය සිදු වූ වර්ෂය පිළිබඳව අමතර ප්‍රශ්නයක් අසනු ඇත. මරණය සිදු වූ වර්ෂය ඉලක්කම් හතරකින් ඇතුළත් කරන්න. ප්‍රශ්නාවලියේ මුද්‍රිත පිටපත සඳහා, ඔවුන්ට දිනය පිළිබඳව විශ්වාසයක් නැතිනම්, දන්නේ නම් මරණය සිදු වූ වර්ෂය ඇතුළත් කරන්න. </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Although this information should be in the list of deaths in the documents pertaining to the assigned cause-of-death verbal autopsy case, this question must also be asked of the respondent. Note: For O.D.K., you must have the full date of death in order to enter it. If you do not have the full date of death, you must select “No”. Then in O.D.K., you will be asked an additional question about the year in which the death occurred. Enter the year the death occurred in four digits. For the printed copy of the questionnaire, if they are unsure about the date, enter the year the death occurred if known. </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ'`) + raw Latin `'ODK'` twice. VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M206. `question / age_group / hint`
- **Item:** `question / age_group / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(1) Neonatal 0-27 completed days; (2) Child 28 days - through 11 years; (3) Adult - above 12 years.`
- **Previous Text:** `(1) අලුත උපන් විය සම්පූර්ණ කළ දින 0-27; (2) ළමයා දින 28 සිට අවුරුදු 11 දක්වා; (3) වැඩිහිටියා - අවුරුදු 12ට වැඩි.`
- **Blind Back-Translation (Before):** `(1) Neonatal age 0-27 completed days; (2) Child from 28 days up to 11 years; (3) Adult - more than 12 years.`
- **Corrected Text:** `(1) අලුත උපන් බිළිඳා: සම්පූර්ණ කළ දින 0-27; (2) දරුවා: දින 28 සිට අවුරුදු 11 දක්වා; (3) වැඩිහිටියා - අවුරුදු 12 හෝ ඊට වැඩි.`
- **Verified Back-Translation (After):** `(1) Newborn infant: 0-27 completed days; (2) Child: from 28 days up to 11 years; (3) Adult - 12 years or older.`
- **Clinical / Verbal Autopsy Rationale:** Age-group boundary gap at exact age 12: `'(2) දරුවා - දින 28 සිට අවුරුදු 11 දක්වා; (3) වැඩිහිටියා - අවුරුදු 12ට වැඩි.'` translates `'12 years and older'` as `'more than 12 years'` (`'අවුරුදු 12ට වැඩි'`), excluding a deceased 12-year-old! Must be `'අවුරුදු 12 හෝ ඊට වැඩි'`. VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M207. `question / age_child_days / constraint_message`
- **Item:** `question / age_child_days / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Child's age is above 28 days; If response was greater than 60 days, ask respondent to report time in another unit.`
- **Previous Text:** `දරුවාගේ වයස දින 28 ට වැඩි විය යුතුය; පිළිතුර දින 60 ට වඩා වැඩි නම්, වෙනත් ඒකකයකින් කාලය පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලන්න.`
- **Blind Back-Translation (Before):** `The child's age must be more than 28 days; if the answer is more than 60 days, ask the respondent to state the time in another unit.`
- **Corrected Text:** `දරුවාගේ වයස දින 28ක් හෝ ඊට වැඩි විය යුතුය; පිළිතුර දින 60කට වඩා වැඩි නම්, වෙනත් ඒකකයකින් කාලය පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න.`
- **Verified Back-Translation (After):** `The child's age must be 28 days or more; if the answer is more than 60 days, ask the respondent to state the duration in another unit.`
- **Clinical / Verbal Autopsy Rationale:** Strict 28-day neonatal/child boundary error: `'දරුවාගේ වයස දින 28 ට වැඩි විය යුතුය.'` says 'must be MORE THAN 28 days' (`> 28`), excluding exact day 28 (since neonate is `0–27` days). Must be `'දින 28ක් හෝ ඊට වැඩි විය යුතුය'` (`>= 28 days`). (BT note: BOUNDARY DEFECT: 'දින 28 ට වැඩි විය යුතුය' literally says 'must be MORE THAN 28 days' (excluding day 28 itself, instead of '28 days or more' / 'දින 28ක් හෝ ඊට වැඩි')!) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M208. `question / Id10487 / label`
- **Item:** `question / Id10487 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10487) In the two weeks before death, did (s)he live with, visit, or care for someone who had any COVID-19 symptoms or a positive COVID-19 test?`
- **Previous Text:**
~~~text
(Id10487) මරණයට පෙර සති දෙක තුළ, ඔහු/ඇය කොවිඩ්-19 රෝග ලක්ෂණ තිබූ හෝ කොවිඩ්-19 පරීක්ෂණයකින් රෝගය තහවුරු වූ (positive වූ) අයෙකු සමඟ ජීවත් වීම, හමුවීම හෝ රැකබලා ගැනීම සිදු කළාද?
~~~
- **Blind Back-Translation (Before):**
~~~text
(Id10487) During the two weeks before death, did he/she live with, meet/visit, or care for someone who had COVID-19 symptoms or whose disease was confirmed (was positive) by a COVID-19 test?
~~~
- **Corrected Text:**
~~~text
(Id10487) මරණයට පෙර සති දෙක තුළ, ඔහු/ඇය කොවිඩ්-19 රෝග ලක්ෂණ තිබූ හෝ කොවිඩ්-19 පරීක්ෂණයකින් රෝගය තහවුරු වූ (ධනාත්මක වූ) අයෙකු සමඟ ජීවත් වීම, හමුවීම හෝ රැකබලා ගැනීම සිදු කළාද?
~~~
- **Verified Back-Translation (After):**
~~~text
(Id10487) During the two weeks before death, did he/she live with, visit/meet, or care for someone who had COVID-19 symptoms or had COVID-19 confirmed (tested positive) by a COVID-19 test?
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `positive` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains raw Latin 'positive' inside parentheses '(positive වූ)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M209. `question / Id10487 / guidance_hint`
- **Item:** `question / Id10487 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Having a recent history of living with, visiting or caring for someone who had suffered from COVID-19 would suggest that the deceased, too, might have suffered from COVID 19. Please take note that in the case of neonates or young children, you should omit from the question “care for”. The respondent may not know whether the deceased had any contact with a person with COVID-19. However, you can probe gently. First ask whether anyone who lived with or visited the deceased tested positive for COVID-19. Sometimes people who had symptoms suggestive of COVID-19 may not have done a test to confirm COVID-19. In case the respondent says that no one whom the deceased lived with or visited the deceased had a COVID test, then gently probe whether anyone had the following symptoms: high fever, difficulty in breathing, cough, extreme fatigue and changes in smell and/or taste. If someone had tested positive or had at least 4 of these symptoms, then select the answer “YES”.</span>
<span style="color:blue">NOTE: The questions from Id10051 to Id10073 are related to citizenship, socio economics are not required for assessing causes of death.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">කොවිඩ්-19 වැළඳී සිටි අයෙකු සමඟ මෑතකදී ජීවත් වීම, හමුවීම හෝ රැකබලා ගැනීම සිදු කර තිබීමෙන් මියගිය පුද්ගලයා ට ද කොවිඩ්-19 වැළඳී තිබෙන්නට ඇති බව අනුමාන කළ හැක. අලුත උපන් බිළිඳුන් හෝ කුඩා දරුවන් සම්බන්ධයෙන් නම්, "රැකබලා ගැනීම" යන කොටස ප්‍රශ්නයෙන් ඉවත් කළ යුතු බව කරුණාවෙන් සලකන්න. මියගිය පුද්ගලයා කොවිඩ්-19 වැළඳුණු අයෙකු සමඟ සම්බන්ධතාවක් පැවැත්වූයේද යන්න පිළිතුරු දෙන පුද්ගලයා නොදන්නවා විය හැක. කෙසේ වෙතත්, ඔබට ඒ පිළිබඳව කාරුණිකව විමසා බැලිය හැක. පළමුව, මියගිය පුද්ගලයා සමඟ ජීවත් වූ හෝ ඔහුව/ඇයව හමුවීමට පැමිණි කිසිවෙකුට කොවිඩ්-19 පරීක්ෂණයකින් රෝගය වැළඳී ඇති බව තහවුරු වී තිබුණේදැයි (positive වී තිබුණේදැයි) අසන්න. සමහර විට කොවිඩ්-19 රෝග ලක්ෂණ තිබූ පුද්ගලයින් එය තහවුරු කර ගැනීමට පරීක්ෂණයක් කර නොතිබෙන්නට පුළුවන. මියගිය පුද්ගලයා සමඟ ජීවත් වූ හෝ ඔහුව/ඇයව හමුවීමට පැමිණි කිසිවෙකු කොවිඩ් පරීක්ෂණයක් සිදු කර නොමැති බව පිළිතුරු දෙන පුද්ගලයා පැවසුවහොත්, කිසිවෙකුට පහත රෝග ලක්ෂණ තිබුණේදැයි කාරුණිකව විමසන්න: තද උණ, හුස්ම ගැනීමේ අපහසුව, කැස්ස, දැඩි තෙහෙට්ටුව සහ සුවඳ සහ/හෝ රස වෙනස් වීම. යමෙකුට රෝගය තහවුරු වී ඇත්නම් හෝ මෙම රෝග ලක්ෂණ වලින් අවම වශයෙන් 4 ක් වත් තිබුණේ නම්, "ඔව්" යන පිළිතුර තෝරන්න.</span>
<span style="color:blue">සටහන: Id10051 සිට Id10073 දක්වා වූ ප්‍රශ්න පුරවැසිභාවය සහ සමාජ ආර්ථික කරුණු වලට අදාළ වන අතර, මරණයට හේතු තක්සේරු කිරීම සඳහා ඒවා අවශ්‍ය නොවේ.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Having recently lived with, met/visited, or cared for someone who had COVID-19 allows inferring that the deceased person too might have contracted COVID-19. Please note that with respect to newborn infants or young children, the "caring for" part should be omitted from the question. The respondent may not know whether the deceased person had contact with someone infected with COVID-19. However, you can kindly inquire about it. First, ask whether anyone who lived with the deceased person or came to visit him/her had been confirmed to have contracted the disease by a COVID-19 test (had been positive). Sometimes people who had COVID-19 symptoms might not have done a test to confirm it. If the respondent says that no one who lived with the deceased person or came to visit him/her did a COVID test, kindly ask whether anyone had the following symptoms: high fever, difficulty breathing, cough, severe fatigue, and change in smell and/or taste. If someone was confirmed to have the disease or had at least 4 of these symptoms, select the "Yes" answer.</span>
<span style="color:blue">Note: Questions from Id10051 to Id10073 pertain to citizenship and socioeconomic matters, and they are not required for assessing causes of death.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">කොවිඩ්-19 වැළඳී සිටි අයෙකු සමඟ මෑතකදී ජීවත් වීම, හමුවීම හෝ රැකබලා ගැනීම සිදු කර තිබීමෙන් මියගිය පුද්ගලයාටද කොවිඩ්-19 වැළඳී තිබෙන්නට ඇති බව අනුමාන කළ හැක. අලුත උපන් බිළිඳුන් හෝ කුඩා දරුවන් සම්බන්ධයෙන් නම්, "රැකබලා ගැනීම" යන කොටස ප්‍රශ්නයෙන් ඉවත් කළ යුතු බව කරුණාවෙන් සලකන්න. මියගිය පුද්ගලයා කොවිඩ්-19 වැළඳුණු අයෙකු සමඟ සම්බන්ධතාවක් පැවැත්වූයේද යන්න පිළිතුරු දෙන පුද්ගලයා නොදන්නවා විය හැක. කෙසේ වෙතත්, ඔබට ඒ පිළිබඳව කාරුණිකව විමසා බැලිය හැක. පළමුව, මියගිය පුද්ගලයා සමඟ ජීවත් වූ හෝ ඔහුව/ඇයව හමුවීමට පැමිණි කිසිවෙකුට කොවිඩ්-19 පරීක්ෂණයකින් රෝගය වැළඳී ඇති බව තහවුරු වී (ධනාත්මක වී) තිබුණේදැයි අසන්න. සමහර විට කොවිඩ්-19 රෝග ලක්ෂණ තිබූ පුද්ගලයින් එය තහවුරු කර ගැනීමට පරීක්ෂණයක් කර නොතිබෙන්නට පුළුවන. මියගිය පුද්ගලයා සමඟ ජීවත් වූ හෝ ඔහුව/ඇයව හමුවීමට පැමිණි කිසිවෙකු කොවිඩ් පරීක්ෂණයක් සිදු කර නොමැති බව පිළිතුරු දෙන පුද්ගලයා පැවසුවහොත්, කිසිවෙකුට පහත රෝග ලක්ෂණ තිබුණේදැයි කාරුණිකව විමසන්න: තද උණ, හුස්ම ගැනීමේ අපහසුව, කැස්ස, දැඩි තෙහෙට්ටුව සහ සුවඳ සහ/හෝ රස වෙනස් වීම. යමෙකුට රෝගය තහවුරු වී ඇත්නම් හෝ මෙම රෝග ලක්ෂණවලින් අවම වශයෙන් 4ක්වත් තිබුණේ නම්, "ඔව්" යන පිළිතුර තෝරන්න.</span>
<span style="color:blue">සටහන: Id10051 සිට Id10073 දක්වා වූ ප්‍රශ්න පුරවැසිභාවය සහ සමාජ ආර්ථික කරුණුවලට අදාළ වන අතර, මරණයට හේතු තක්සේරු කිරීම සඳහා ඒවා අවශ්‍ය නොවේ.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Having recently lived with, visited/met, or cared for someone who had COVID-19 may suggest that the deceased person also had COVID-19. Please note that in the case of newborn infants or young children, the "caring for" part should be omitted from the question. The respondent might not know whether the deceased person had contact with someone infected with COVID-19. However, you can kindly inquire about it. First, ask whether anyone who lived with or visited the deceased person had been confirmed (tested positive) to have COVID-19 by a COVID-19 test. Sometimes people who had COVID-19 symptoms may not have taken a test to confirm it. If the respondent says that no one who lived with or visited the deceased person took a COVID test, kindly ask whether anyone had the following symptoms: high fever, difficulty breathing, cough, extreme fatigue, and change in smell and/or taste. If someone was confirmed to have the disease or had at least 4 of these symptoms, select the answer "Yes".</span>
<span style="color:blue">Note: Questions from Id10051 to Id10073 relate to citizenship and socio-economic matters, and they are not required for assessing causes of death.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `positive` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: කොවිඩ්-19 is in Sinhala script, but contains parenthetical Latin '(positive වී තිබුණේදැයි)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M210. `question / Id10051 / guidance_hint`
- **Item:** `question / Id10051 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The project site will determine if this information should be collected. If you choose "NO", you will skip details about the place of residence, education, and family. If you select "YES", proceed with the next question. Site programmers may make this question hidden to the interviewers.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මෙම තොරතුරු රැස් කළ යුතුද යන්න ව්‍යාපෘති ස්ථානය මඟින් තීරණය කරනු ඇත. ඔබ "නැත" (NO) තෝරාගතහොත්, පදිංචි ස්ථානය, අධ්‍යාපනය සහ පවුල පිළිබඳ විස්තර මඟහැරෙනු ඇත. ඔබ "ඔව්" (YES) තෝරාගතහොත්, ඊළඟ ප්‍රශ්නයට යන්න. ක්ෂේත්‍ර ක්‍රමලේඛකයින් විසින් මෙම ප්‍රශ්නය සම්මුඛ පරීක්ෂකවරුන්ට නොපෙනෙන සේ සඟවා තිබිය හැක.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Whether this information should be collected will be decided by the project site. If you select "No" (NO), details on place of residence, education, and family will be skipped. If you select "Yes" (YES), go to the next question. Field programmers may have kept this question hidden so it is not visible to interviewers.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම තොරතුරු රැස් කළ යුතුද යන්න ව්‍යාපෘති ස්ථානය මඟින් තීරණය කරනු ඇත. ඔබ "නැත" තෝරාගතහොත්, පදිංචි ස්ථානය, අධ්‍යාපනය සහ පවුල පිළිබඳ විස්තර මඟහැරෙනු ඇත. ඔබ "ඔව්" තෝරාගතහොත්, ඊළඟ ප්‍රශ්නයට යන්න. ක්ෂේත්‍ර ක්‍රමලේඛකයින් විසින් මෙම ප්‍රශ්නය සම්මුඛ පරීක්ෂකවරුන්ට නොපෙනෙන සේ සඟවා තිබිය හැක.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Whether this information should be collected will be decided by the project site. If you select "No", details regarding place of residence, education, and family will be skipped. If you select "Yes", go to the next question. Field programmers may have hidden this question so it is not visible to interviewers.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `NO, YES` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(NO)' and '(YES)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M211. `question / Id10052 / guidance_hint`
- **Item:** `question / Id10052 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Select the appropriate response according to the local definitions for citizenship. A naturalized citizen is an individual that was born elsewhere but now has become a citizen of the country. A foreign national is an individual who is not a citizen of the host country in which (s)he is residing or temporarily staying.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">පුරවැසිභාවය පිළිබඳ දේශීය අර්ථ දැක්වීම් අනුව සුදුසු පිළිතුර තෝරන්න. ලියාපදිංචියෙන් පුරවැසිභාවය ලැබූ අයෙකු (naturalized citizen) යනු වෙනත් රටක ඉපිද දැන් මෙම රටේ පුරවැසිභාවය ලබාගත් පුද්ගලයෙකි. විදේශිකයෙකු යනු තමා පදිංචිව හෝ තාවකාලිකව රැඳී සිටින රටේ පුරවැසියෙකු නොවන පුද්ගලයෙකි.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the appropriate answer according to local definitions of citizenship. Someone who received citizenship by registration (naturalized citizen) is a person born in another country who has now obtained citizenship of this country. A foreigner is a person who is not a citizen of the country in which they reside or temporarily stay.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">පුරවැසිභාවය පිළිබඳ දේශීය අර්ථ දැක්වීම් අනුව සුදුසු පිළිතුර තෝරන්න. ලියාපදිංචියෙන් පුරවැසිභාවය ලැබූ අයෙකු යනු වෙනත් රටක ඉපිද දැන් මෙම රටේ පුරවැසිභාවය ලබාගත් පුද්ගලයෙකි. විදේශිකයෙකු යනු තමා පදිංචිව හෝ තාවකාලිකව රැඳී සිටින රටේ පුරවැසියෙකු නොවන පුද්ගලයෙකි.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the appropriate answer according to local definitions of citizenship. A person who obtained citizenship by registration (naturalized citizen) is a person born in another country who has now acquired citizenship of this country. A foreigner is a person who is not a citizen of the country in which they reside or are temporarily staying.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `naturalized, citizen` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(naturalized citizen)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M212. `question / Id10053 / guidance_hint`
- **Item:** `question / Id10053 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record the reported ethnicity. Do not probe too much if the respondent is uncomfortable. Enter “-“, if this information is not available or if the respondent is not happy to report the ethnicity. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ප්‍රකාශ කළ ජනවාර්ගිකත්වය සටහන් කරන්න. පිළිතුරු දෙන පුද්ගලයා අපහසුතාවට පත්වන්නේ නම් ඕනෑවට වඩා විමසන්න එපා. මෙම තොරතුරු ලබාගත නොහැකි නම් හෝ පිළිතුරු දෙන පුද්ගලයා ජනවාර්ගිකත්වය ප්‍රකාශ කිරීමට අකමැති නම් “-“ ඇතුළත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Record the stated ethnicity. Do not probe excessively if the respondent feels uncomfortable. If this information cannot be obtained or the respondent is unwilling to state ethnicity, enter “-“.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ප්‍රකාශ කළ ජනවාර්ගිකත්වය සටහන් කරන්න. පිළිතුරු දෙන පුද්ගලයා අපහසුතාවට පත්වන්නේ නම් ඕනෑවට වඩා විමසන්න එපා. මෙම තොරතුරු ලබාගත නොහැකි නම් හෝ පිළිතුරු දෙන පුද්ගලයා ජනවාර්ගිකත්වය ප්‍රකාශ කිරීමට අකමැති නම් "-" ඇතුළත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Record the stated ethnicity. Do not probe excessively if the respondent becomes uncomfortable. If this information is unavailable or if the respondent is unwilling to state ethnicity, enter "-".</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Malformed double-left smart quotes `'“-“'` (`U+201C` on both sides of hyphen); use ASCII `'"-"'`. VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M213. `choice / SOCIAL_GROUP/obc / label`
- **Item:** `choice / SOCIAL_GROUP/obc / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Other Backward Class (OBC)`
- **Previous Text:** `වෙනත් පසුගාමී පංතිය (OBC)`
- **Blind Back-Translation (Before):** `Other Backward Class (OBC)`
- **Corrected Text:** `වෙනත් පසුගාමී පංතිය (ඕ.බී.සී.)`
- **Verified Back-Translation (After):** `Other Backward Class (O.B.C.)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `OBC` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(OBC)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M214. `choice / SOCIAL_GROUP/sc / label`
- **Item:** `choice / SOCIAL_GROUP/sc / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Scheduled Caste (SC)`
- **Previous Text:** `ලැයිස්තුගත කුලය (SC)`
- **Blind Back-Translation (Before):** `Scheduled Caste (SC)`
- **Corrected Text:** `ලැයිස්තුගත කුලය (එස්.සී.)`
- **Verified Back-Translation (After):** `Scheduled Caste (S.C.)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `SC` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(SC)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M215. `choice / SOCIAL_GROUP/st / label`
- **Item:** `choice / SOCIAL_GROUP/st / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Scheduled Tribe (ST), including PVTG`
- **Previous Text:** `ලැයිස්තුගත ගෝත්‍රය (ST, PVTG ඇතුළුව)`
- **Blind Back-Translation (Before):** `Scheduled Tribe (ST, including PVTG)`
- **Corrected Text:** `ලැයිස්තුගත ගෝත්‍රය (එස්.ටී., විශේෂයෙන් අවදානමට ලක්වූ ගෝත්‍රික කණ්ඩායම් - පී.වී.ටී.ජී. ඇතුළුව)`
- **Verified Back-Translation (After):** `Scheduled Tribe (S.T., including Particularly Vulnerable Tribal Groups - P.V.T.G.)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ST, PVTG` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'ST, PVTG' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M216. `question / Id10054 / hint`
- **Item:** `question / Id10054 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Specify here village and district. A question on the facility and circumstances will be asked later. Enter a “-“ if this information is not available.`
- **Previous Text:** `ගම සහ දිස්ත්‍රික්කය මෙහි සඳහන් කරන්න. සෞඛ්‍ය මධ්‍යස්ථානය සහ අවට තත්ත්වයන් පිළිබඳ ප්‍රශ්නයක් පසුව අසනු ලැබේ. මෙම තොරතුරු ලබාගත නොහැකි නම් “-“ ඇතුළත් කරන්න.`
- **Blind Back-Translation (Before):**
~~~text
Specify the village and district here. A question about the health center and surrounding conditions/circumstances will be asked later. If this information cannot be obtained, enter “-“.
~~~
- **Corrected Text:** `ගම සහ දිස්ත්‍රික්කය මෙහි සඳහන් කරන්න. සෞඛ්‍ය මධ්‍යස්ථානය සහ අවට තත්ත්වයන් පිළිබඳ ප්‍රශ්නයක් පසුව අසනු ලැබේ. මෙම තොරතුරු ලබාගත නොහැකි නම් "-" ඇතුළත් කරන්න.`
- **Verified Back-Translation (After):**
~~~text
Mention the village and district here. A question about the health facility and surrounding circumstances will be asked later. If this information is unavailable, enter "-".
~~~
- **Clinical / Verbal Autopsy Rationale:** Malformed double-left smart quotes `'“-“'` (`U+201C` on both sides of hyphen); use ASCII `'"-"'`. (BT note: Uses two left smart quotes `“-“`.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M217. `question / Id10054 / guidance_hint`
- **Item:** `question / Id10054 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record the reported place of birth. Specify here village and district. A question on the facility and circumstances will be asked later. Enter a “-“ if this information is not available or unknown. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ප්‍රකාශ කළ උපත සිදු වූ ස්ථානය සටහන් කරන්න. ගම සහ දිස්ත්‍රික්කය මෙහි සඳහන් කරන්න. සෞඛ්‍ය මධ්‍යස්ථානය සහ අවට තත්ත්වයන් පිළිබඳ ප්‍රශ්නයක් පසුව අසනු ලැබේ. මෙම තොරතුරු ලබාගත නොහැකි නම් හෝ නොදන්නේ නම් “-“ ඇතුළත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Record the stated place where birth occurred. Mention the village and district here. A question about the health facility and surrounding circumstances will be asked later. If this information cannot be obtained or is unknown, enter “-“.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ප්‍රකාශ කළ උපත සිදු වූ ස්ථානය සටහන් කරන්න. ගම සහ දිස්ත්‍රික්කය මෙහි සඳහන් කරන්න. සෞඛ්‍ය මධ්‍යස්ථානය සහ අවට තත්ත්වයන් පිළිබඳ ප්‍රශ්නයක් පසුව අසනු ලැබේ. මෙම තොරතුරු ලබාගත නොහැකි නම් හෝ නොදන්නේ නම් "-" ඇතුළත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Record the stated place where the birth occurred. Mention the village and district here. A question about the health facility and surrounding circumstances will be asked later. If this information is unavailable or unknown, enter "-".</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Malformed double-left smart quotes `'“-“'` (`U+201C` on both sides of hyphen); use ASCII `'"-"'`. VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M218. `question / Id10055 / hint`
- **Item:** `question / Id10055 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `For perinatal cases, just ask for the address of the health facility or if released and at home, the home address.`
- **Previous Text:** `ප්‍රසව ආශ්‍රිත (perinatal) අවස්ථා සඳහා, සෞඛ්‍ය මධ්‍යස්ථානයේ ලිපිනය හෝ නිදහස් කර ගෙදර සිටියේ නම් නිවසේ ලිපිනය පමණක් අසන්න.`
- **Blind Back-Translation (Before):** `For birth-related (perinatal) cases, ask only the address of the health center or, if discharged and at home, the home address.`
- **Corrected Text:** `ප්‍රසව කාලයට ආසන්න අවස්ථා සඳහා, සෞඛ්‍ය මධ්‍යස්ථානයේ ලිපිනය හෝ රෝහලෙන් නිදහස් කර නිවසේ සිටියේ නම් නිවසේ ලිපිනය පමණක් අසන්න.`
- **Verified Back-Translation (After):**
~~~text
For perinatal cases (cases close to the time of delivery), ask only for the address of the health facility, or the home address if discharged from the hospital and staying at home.
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `perinatal` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical English `(perinatal)`.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M219. `question / Id10055 / guidance_hint`
- **Item:** `question / Id10055 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">For perinatal cases, just ask for the address of the health facility or if released and at home, the home address. For neonatal deaths, the place of residence will usually be the same location as where the death occurred.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ප්‍රසව ආශ්‍රිත (perinatal) අවස්ථා සඳහා, සෞඛ්‍ය මධ්‍යස්ථානයේ ලිපිනය හෝ නිදහස් කර ගෙදර සිටියේ නම් නිවසේ ලිපිනය පමණක් අසන්න. නවජන්ම මරණ සඳහා, පදිංචි ස්ථානය සාමාන්‍යයෙන් මරණය සිදු වූ ස්ථානයම වේ.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">For perinatal cases, ask only the address of the health facility or, if discharged and at home, the home address. For neonatal deaths, the place of residence is usually the same as the place where death occurred.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ප්‍රසව කාලයට ආසන්න අවස්ථා සඳහා, සෞඛ්‍ය මධ්‍යස්ථානයේ ලිපිනය හෝ රෝහලෙන් නිදහස් කර නිවසේ සිටියේ නම් නිවසේ ලිපිනය පමණක් අසන්න. නවජන්ම මරණ සඳහා, පදිංචි ස්ථානය සාමාන්‍යයෙන් මරණය සිදු වූ ස්ථානයම වේ.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">For perinatal cases (cases close to the time of delivery), ask only for the address of the health facility, or the home address if discharged from the hospital and staying at home. For neonatal deaths, the place of residence is usually the same as the place where the death occurred.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `perinatal` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(perinatal)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M220. `choice / VULNERABLE_GROUP/poverty_programme / label`
- **Item:** `choice / VULNERABLE_GROUP/poverty_programme / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enrolled in the national poverty or food-security programme (AAY or priority household ration card)`
- **Previous Text:** `ජාතික දරිද්‍රතා හෝ ආහාර සුරක්ෂිතතා වැඩසටහනෙහි ලියාපදිංචි වූ (AAY හෝ ප්‍රමුඛතා පවුල (නිවස) සලාක කාඩ්පත)`
- **Blind Back-Translation (Before):** `Registered in a national poverty or food security programme (AAY or priority family (household) ration card)`
- **Corrected Text:** `ජාතික දරිද්‍රතා හෝ ආහාර සුරක්ෂිතතා වැඩසටහනෙහි ලියාපදිංචි වූ (අන්ත්‍යෝදය අන්න යෝජනා - ඒ.ඒ.වයි. හෝ ප්‍රමුඛතා පවුල් සලාක කාඩ්පත)`
- **Verified Back-Translation (After):** `Registered in a national poverty or food security programme (Antyodaya Anna Yojana - A.A.Y. or Priority Household ration card)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `AAY` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'AAY' retained; nested parentheses '(AAY ... පවුල (නිවස) ...)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M221. `question / vulnerable_group_gender_minority / label`
- **Item:** `question / vulnerable_group_gender_minority / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Was the deceased a transgender or gender-diverse person?`
- **Previous Text:** `මියගිය පුද්ගලයා සංක්‍රාන්ති ලිංගික (transgender) හෝ වෙනත් සමාජභාවීය අනන්‍යතාවක් සහිත පුද්ගලයෙක්ද?`
- **Blind Back-Translation (Before):** `Was the deceased person a transgender (transgender) person or a person with another gender identity?`
- **Corrected Text:** `මියගිය පුද්ගලයා සංක්‍රාන්ති සමාජභාවී හෝ වෙනත් සමාජභාවීය අනන්‍යතාවක් සහිත පුද්ගලයෙක්ද?`
- **Verified Back-Translation (After):** `Was the deceased person a transgender person or a person with another gender identity?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `transgender` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(transgender)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M222. `choice / HEALTH_COVERAGE/government_scheme / label`
- **Item:** `choice / HEALTH_COVERAGE/government_scheme / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `A government health scheme (Ayushman Bharat PM-JAY or a state scheme)`
- **Previous Text:** `රජයේ සෞඛ්‍ය යෝජනා ක්‍රමයක් (ආයුෂ්මාන් භාරත් PM-JAY හෝ ප්‍රාන්ත යෝජනා ක්‍රමයක්)`
- **Blind Back-Translation (Before):** `A government health scheme (Ayushman Bharat PM-JAY or a state scheme)`
- **Corrected Text:** `රජයේ සෞඛ්‍ය යෝජනා ක්‍රමයක් (ආයුෂ්මාන් භාරත් පී.එම්.-ජේ හෝ ප්‍රාන්ත යෝජනා ක්‍රමයක්)`
- **Verified Back-Translation (After):** `A government health scheme (Ayushman Bharat PM-JAY or a state scheme)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `PM-JAY` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'PM-JAY' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M223. `question / noteon / guidance_hint`
- **Item:** `question / noteon / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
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
<span style="color:blue"> මරණයට හේතු වූ සිදුවීම් විස්තර කරන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න. ඔබ මෙසේ කියවිය යුතුය: “ඔබ ලබා දුන් තොරතුරුවලට ස්තූතියි. දැන් කරුණාකර මරණයට හේතු වූ සිදුවීම් පිළිබඳව ඔබේම වචනවලින් මට පැවසිය හැකිද?” පිළිතුර ලබා දෙන අතරතුර, සඳහන් වන දේ පිළිබඳ සවිස්තරාත්මක ලිඛිත සටහන් තබා ගන්න හෝ එම පහසුකම තිබේ නම් පිළිතුර ශ්‍රව්‍ය පටිගත කරන්න. රෝග ලක්ෂණ සහ සලකුණු, ප්‍රතිකාර ලබා ගැනීමට ගිය වේලාවන් සහ පැහැදිලි කරගත යුතු ඕනෑම කරුණක් වැනි ප්‍රධාන කරුණු සටහන් කර ගැනීමට වග බලා ගන්න. ඉලෙක්ට්‍රොනික දත්ත ලබා ගැනීමේ පද්ධතියක් (උදා. ODK) භාවිතා කරන්නේ නම්, සම්මුඛ සාකච්ඡාව අවසන් වූ පසු සටහන් ඉලෙක්ට්‍රොනික පද්ධතියට ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයා මූලික පිළිතුර ලබා දී අවසන් වූ පසු, අදාළ පරිදි අමතර තොරතුරු විමසන්න:</span>
<span style="color:blue"> ● රෝග ලක්ෂණය හඳුනා ගැනීම (පළමු රෝග ලක්ෂණ හඳුනාගත්තේ කවදාද, ඔහුට/ඇයට තිබූ වෙනත් රෝග ලක්ෂණ මොනවාද, එය බරපතල බව පිළිතුරු දෙන පුද්ගලයාට/පවුලේ අයට වැටහුණේ කවදාද, පළමු සහ වඩාත්ම බරපතල රෝග ලක්ෂණ හඳුනාගත්තේ කවුද);</span>
<span style="color:blue"> ● කාලය (පළමු රෝග ලක්ෂණවල සිට එය බරපතල බව වැටහෙන තෙක් කොපමණ කාලයක් ගතවූවාද); </span>
<span style="color:blue"> ● නිවසේදී සහ නිවසින් පිටතදී ගත් පියවර (පළමු රෝග ලක්ෂණයෙන් සහ බරපතල රෝග ලක්ෂණයෙන් කොපමණ වේලාවකට පසු කිසියම් පියවරක් ගත්තේද, ගත් පියවර මොනවාද, කිසියම් ප්‍රතිකාර ලබා දුන්නේද, කුමන ප්‍රතිකාරද, ප්‍රතිකාර ලබා ගැනීමට හෝ නොගැනීමට තීරණය කළේ කවුද, මෙම පියවරට හේතුව කුමක්ද, නිවසින් පිටත ප්‍රතිකාර ලබා නොගත්තේ නම් – ඒ මන්ද?)</span>
<span style="color:blue"> ● ප්‍රවාහනය (නිවසින් පිටත ප්‍රතිකාර ලබා ගැනීමට තීරණය කළ අවස්ථාවේ සිට ප්‍රවාහන පහසුකමක් සලසා ගැනීමට ගත වූ කාලය, පළමු මට්ටමේ ප්‍රතිකාර මධ්‍යස්ථානයට සහ වෙනත් රෝහලකට යොමු කිරීම (වෙනත් රෝහලකට යැවීම)ක් සිදුවූයේ නම් එම ස්ථානයට ළඟා වීමට භාවිතා කළ ප්‍රවාහන මාධ්‍යය, ප්‍රවාහනය අතරතුර ගත වූ කාලය, ප්‍රතිකාර වෙත ළඟා වීමට පෙර සිදු වූ යම් ප්‍රමාදයන්). </span>
<span style="color:blue"> ● සෞඛ්‍ය සේවා සපයන්නාගේ ක්‍රියාකලාපය (ලබා දුන් උපදෙස්, ලබා දුන් ප්‍රතිකාර, සෞඛ්‍ය සේවා මධ්‍යස්ථානයට ළඟා වීමෙන් පසු ප්‍රතිකාර ලබා ගැනීමට කොපමණ කාලයක් ගතවූවාද, සම්පූර්ණ යොමු කිරීම (වෙනත් රෝහලකට යැවීම) පිළිබඳ විස්තරය, යොමු කළ වේලාව, සෞඛ්‍ය මධ්‍යස්ථාන වෙත සහ ඒවා අතර ගමන් කිරීමට ගත වූ කාලය, නොයාමට හෝ යොමු කිරීම ප්‍රමාද වීමට හේතු, යොමු කිරීමේදී ලැබූ අත්දැකීම).</span>
<span style="color:blue"> සැක සහිත කොවිඩ්-19 (COVID-19) මරණ හඳුනා ගැනීමට උත්සාහ කිරීමේදී, VA ප්‍රශ්නාවලියේ සංවෘත ප්‍රශ්න කොටසෙහි ඇතුළත් නොවන වැදගත් විස්තර සහ තොරතුරු අනාවරණය කර ගැනීමට විවෘත විස්තරය ඉතා ප්‍රයෝජනවත් විය හැකිය. කොවිඩ්-19 (COVID-19) සඳහා අදාළ තොරතුරු පිළිබඳව පිළිතුරු දෙන පුද්ගලයාගෙන් විමසීමට භාවිතා කළ හැකි ප්‍රයෝජනවත් ප්‍රශ්න පිළිබඳ මඟපෙන්වීම සඳහා, PCVA මඟපෙන්වීම් අත්පොත බලන්න (WHO VA ප්‍රමිති වෙබ් පිටුවේ ලබා දෙනු ඇත). පහත පිරික්සුම් ලැයිස්තුව මඟින් සම්මුඛ සාකච්ඡාවේදී හඳුනාගතහොත් විවෘත විස්තරයට ඇතුළත් කළ හැකි අමතර කරුණු ලැයිස්තුවක් සපයයි. පිරික්සුම් ලැයිස්තුවේ ඇතුළත් කර නොමැති වුවද අමතර කරුණු සටහන් කිරීමට ඔබට නිදහස ඇත. </span>
<span style="color:blue"> විවෘත විස්තරය තැබීමේ ඉඩෙහි සටහන් කළ යුතු අමතර කරුණු වල පිරික්සුම් ලැයිස්තුව</span>
<span style="color:blue"> ● මරණයට හේතුව සම්බන්ධයෙන් ප්‍රාදේශීය බලධාරීන් විසින් ලබා දෙන ලද නිල පොලිස් හෝ අධිකරණ වෛද්‍ය නිගමනයක් තිබේ නම් (සාමාන්‍යයෙන් හදිසි අනතුරු හෝ තුවාල සඳහා). තුවාල පිළිබඳ අමතර තොරතුරු: පවුලේ අය තුවාලයක් වාර්තා කළේ නම්, තුවාලයේ නිශ්චිත තොරතුරු සටහන් කරන්න (තුවාලයේ ස්වභාවය, සිදුවූ ආකාරය, සිදුවීම වූ ස්ථානය සහ තුවාල වූ ශරීරයේ කොටස්);</span>
<span style="color:blue"> ● ඔබ නොවිමසූ විට පවා එය තමා විසින්ම සිදු කරගත් එකක්ද යන්න;</span>
<span style="color:blue"> ● එය මාර්ගයේ සිදුවූ අනතුරක් හැර වෙනත් ප්‍රවාහන හදිසි අනතුරක් නම්, උදා. දුම්රිය / බෝට්ටු / ගුවන් යානා මගින් සිදුවූ මාරාන්තික තුවාලය; </span>
<span style="color:blue"> ● ඇද වැටීමක් නම්, තුවාල වූ ශරීරයේ කොටස් සටහන් කරන්න; </span>
<span style="color:blue"> ● කෘමිනාශක, භූමිතෙල් හෝ වෙනත් රසායනික ද්‍රව්‍ය මගින් වස විෂ වීමක් නම්, විෂ වර්ගය සටහන් කරන්න;</span>
<span style="color:blue"> ● දියේ ගිලීමක් නම්, දියේ ගිලීම සිදු වූ ස්ථානය සටහන් කරන්න – ගඟ / වැව / මුහුද / පිහිනුම් තටාකය, ආදිය;</span>
<span style="color:blue"> ● පිළිස්සීම / ගින්නෙන් තුවාල සිදුවූයේ නම්, පිළිස්සීමෙන් බලපෑමට ලක් වූ සියලුම ශරීර කොටස් සහ පිළිස්සීම සිදු වූ ආකාරය සටහන් කරන්න;</span>
<span style="color:blue"> ● ස්වභාවික විපතකින් තුවාල සිදුවූයේ නම්, ස්වභාවික විපත් වර්ගය සටහන් කරන්න (අකුණු සැර වැදීම, ගංවතුර, භූමිකම්පාව, ආදිය). </span>
<span style="color:blue"> මියගිය පුද්ගලයා පිළිබඳ අමතර සොයාගැනීම්</span>
<span style="color:blue"> ● මියගිය පුද්ගලයාට කිසියම් උපත් ආබාධ තිබුනේ නම්, ශරීරයේ කොටස් සහ එය කෙබඳුද යන්න විස්තර කරන්න, සහ/හෝ මියගිය පුද්ගලයාට පැහැදිලි නොවන ලිංගික අවයව/ද්විලිංගික ලක්ෂණ තිබුනේ නම්. </span>
<span style="color:blue"> ● ඔබට ලබා දුන් උපතේදී බර ඔබ සටහන් කළේ නම් සහ එය තහවුරු නොකළ ස්වයං-වාර්තා කිරීමක් නම් (වාර්තාවලින් තහවුරු කර නොමැති නම්), එවිට උපතේදී බර පිළිතුරු දෙන පුද්ගලයා විසින් පවසන ලද්දක් බව මෙහි සටහන් කරන්න. </span>
<span style="color:blue"> ● මියගිය පුද්ගලයා නිරෝගීව සිට හදිසියේම මිය ගියේ නම් (සාමාන්‍ය සෞඛ්‍ය සම්පන්නව සිට පැය 24ක් ඇතුළත බලාපොරොත්තු නොවූ ලෙස) සහ මරණය පිළිබඳ වෙනත් විස්තර තිබේ නම්, ඒවා සටහන් කරන්න (උදා. නින්දේදී සිදු විය). සමහර අවස්ථාවලදී, මෙය පිළිතුරු දෙන පුද්ගලයා විසින් සපයනු ලබන ප්‍රධාන තොරතුර විය හැකිය. </span>
<span style="color:blue"> ● මියගිය පුද්ගලයා මෑතකදී සෞඛ්‍ය හමුවීමක් සිදු කර ඇත්නම්, රෝග විනිශ්චය, රසායනාගාර පරීක්ෂණ සහ ප්‍රතිකාර ආදී විස්තර ප්‍රශ්නාවලියේ විවෘත විස්තරය කොටසේ සටහන් කරන්න.</span>
<span style="color:blue"> ● මියගිය පුද්ගලයා තම මරණයට පෙර වෛද්‍ය ප්‍රතිකාර ලබාගෙන තිබිය හැකි නම්, සෞඛ්‍ය සේවා හෝ මරණයට හේතුව පිළිබඳව ලබා දුන් වෛද්‍ය නිගමන පිළිබඳ කිසියම් අමතර තොරතුරක් තිබේ නම්, එය මෙහි සටහන් කරන්න. </span>
<span style="color:blue"> ● මියගිය පුද්ගලයා නාසය හරහා ලබා දෙන ප්‍රතිකාර හෝ ආහාර ලබා ගත්තේ නම් හෝ අවශ්‍ය වූයේ නම්, නළය හරහා කොපමණ කාලයක් ආහාර ලබා දුන්නේද සහ මරණයට පෙර නළය සවි කර තිබුණේද යන්න විමසා අදාළ තොරතුරු මෙහි සටහන් කරන්න. </span>
<span style="color:blue"> ● මියගිය පුද්ගලයාගේ බෙල්ලේ කිසියම් ගෙඩි/ගැටිති තිබුනේ නම්, එම ගැටිත්තට වෛද්‍යමය හේතුව පිළිබඳ කිසියම් නිගමනයක් තිබුණේද සහ ඔහු/ඇය ප්‍රතිකාර ලබා ගත්තේ නම්, අදාළ තොරතුරු මෙහි සටහන් කරන්න. </span>
<span style="color:blue"> ● මියගිය පුද්ගලයා සැත්කම (ඔපරේෂන්)කට භාජනය වී ඇත්නම්, සැත්කම (ඔපරේෂන්) සඳහා හේතු වූ රෝගී තත්ත්වය (උදා. පිළිකාව, බඩේ වණය, හදවතේ රෝගය ආදිය) දන්නේ දැයි පිළිතුරු දෙන පුද්ගලයාගෙන් විමසන්න; අදාළ විස්තර මෙහි සටහන් කරන්න.</span>
<span style="color:blue"> මාතෘ සහ දරු ප්‍රසූතිය පිළිබඳ තොරතුරු</span>
<span style="color:blue"> ● මළ දරු උපත් සහ අලුත උපන් බිළිඳු මරණ සඳහා, ගර්භණීභාවය, ප්‍රසව වේදනාව සහ දරු ප්‍රසූතිය පිළිබඳ ඕනෑම විස්තරයක් සටහන් කරන්න. </span>
<span style="color:blue"> ● දරු ප්‍රසූතිය සඳහා දරුගැබේ වතුර බිඳී ගියේ නම් සහ එම වතුර අසාමාන්‍ය වූයේ නම්, ඕනෑම විස්තරයක් මෙහි සටහන් කරන්න. </span>
<span style="color:blue"> ● මව මිය ගියේ නම් සහ ඔබ යම් අමතර තොරතුරක් ලබා ගත්තේ නම්, මවගේ මරණය පිළිබඳව ඔබ දැනගත් දේ සටහන් කරන්න (උදා. දරු ප්‍රසූතියට සාපේක්ෂව මරණය සිදු වූ වේලාව, රෝග ලක්ෂණ ආදිය).</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue"> Ask the respondent to describe the events that led to the death. You should read as follows: “Thank you for the information you provided. Now could you please tell me in your own words about the events that led to the death?” While the answer is being given, take detailed written notes of what is mentioned or audio-record the answer if that facility is available. Make sure to note down key points such as symptoms and signs, times when they went to seek treatment, and any point that needs clarification. If using an electronic data capture system (e.g. ODK), enter the notes into the electronic system after the interview is finished. After the respondent finishes giving the initial answer, ask for additional information as applicable:</span>
<span style="color:blue"> ● Symptom recognition (when the first symptoms were recognized, what other symptoms he/she had, when the respondent/family realized it was serious, who recognized the first and most serious symptoms);</span>
<span style="color:blue"> ● Duration/Time (how much time elapsed from the first symptoms until realizing it was serious); </span>
<span style="color:blue"> ● Actions taken at home and outside the home (how long after the first symptom and serious symptom any action was taken, what actions were taken, whether any treatments were given, what treatments, who decided to seek or not seek treatment, what was the reason for this action, if treatment outside the home was not sought – why?)</span>
<span style="color:blue"> ● Transport (time taken to arrange transport from the moment it was decided to seek treatment outside the home, mode of transport used to reach the first-level treatment center and, if a referral (sending to another hospital) to another hospital occurred, to reach that place, time spent during transport, any delays before reaching treatment). </span>
<span style="color:blue"> ● Healthcare provider's actions (advice given, treatments given, how long it took to receive treatment after reaching the healthcare facility, full referral (sending to another hospital) details, time referred, time taken to travel to and between health facilities, reasons for not going or referral delay, experience during referral).</span>
<span style="color:blue"> When trying to identify suspected COVID-19 (COVID-19) deaths, the open narrative can be very useful to uncover important details and information not included in the closed questions section of the VA questionnaire. For guidance on useful questions that can be used to ask the respondent for information relevant to COVID-19 (COVID-19), see the PCVA guidance manual (will be provided on the WHO VA standards webpage). The checklist below provides a list of additional points that can be included in the open narrative if identified during the interview. You are free to record additional points even if not included in the checklist. </span>
<span style="color:blue"> Checklist of additional points to be recorded in the open narrative space</span>
<span style="color:blue"> ● If there is an official police or forensic medical conclusion provided by local authorities regarding the cause of death (usually for accidents or injuries). Additional information on injuries: if the family reported an injury, record specific details of the injury (nature of the injury, how it happened, place where the incident occurred, and injured body parts);</span>
<span style="color:blue"> ● Whether it was self-inflicted even when you did not ask;</span>
<span style="color:blue"> ● If it was a transport accident other than a road accident, e.g. fatal injury caused by train / boat / airplane; </span>
<span style="color:blue"> ● If a fall, record the injured body parts; </span>
<span style="color:blue"> ● If poisoning by insecticides, kerosene, or other chemicals, record the type of poison;</span>
<span style="color:blue"> ● If drowning, record the place where drowning occurred – river / lake / sea / swimming pool, etc.;</span>
<span style="color:blue"> ● If injuries occurred from burns / fire, record all body parts affected by the burn and how the burn occurred;</span>
<span style="color:blue"> ● If injuries occurred from a natural disaster, record the type of natural disaster (lightning strike, flood, earthquake, etc.). </span>
<span style="color:blue"> Additional findings about the deceased person</span>
<span style="color:blue"> ● If the deceased person had any birth defects, describe the body parts and what it looked like, and/or if the deceased person had unclear genitalia/intersex (bisexual/dual-sex) characteristics. </span>
<span style="color:blue"> ● If you recorded a birth weight given to you and it is an unverified self-report (not confirmed by records), then note here that the birth weight was stated by the respondent. </span>
<span style="color:blue"> ● If the deceased person was healthy and died suddenly (unexpectedly within 24 hours while in normal good health) and there are other details about the death, record them (e.g. occurred during sleep). In some instances, this may be the main information provided by the respondent. </span>
<span style="color:blue"> ● If the deceased person recently had a health encounter/visit, record details such as diagnosis, laboratory tests, and treatments in the open narrative section of the questionnaire.</span>
<span style="color:blue"> ● If the deceased person might have received medical treatment prior to their death, if there is any additional information on health services or medical conclusions given regarding the cause of death, record it here. </span>
<span style="color:blue"> ● If the deceased person received or needed treatment or feeding given through the nose, ask how long food was given through the tube and whether the tube was in place before death, and record the relevant information here. </span>
<span style="color:blue"> ● If there were any lumps/nodules on the deceased person's neck (බෙල්ලේ = external neck), whether there was any conclusion about the medical cause for that lump and if he/she received treatment, record the relevant information here. </span>
<span style="color:blue"> ● If the deceased person underwent a surgery (operation), ask the respondent whether they know the medical condition that caused the surgery (operation) (e.g. cancer, stomach ulcer, heart disease, etc.); record the relevant details here.</span>
<span style="color:blue"> Maternal and childbirth information</span>
<span style="color:blue"> ● For stillbirths and newborn infant deaths, record any detail regarding pregnancy, labor pains, and childbirth. </span>
<span style="color:blue"> ● If the waters of the womb broke for childbirth and that water was abnormal, record any detail here. </span>
<span style="color:blue"> ● If the mother died and you obtained some additional information, record what you learned about the mother's death (e.g. timing of death relative to childbirth, symptoms, etc.).</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue"> මරණයට හේතු වූ සිදුවීම් විස්තර කරන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලා සිටින්න. ඔබ මෙසේ කියවිය යුතුය: “ඔබ ලබා දුන් තොරතුරුවලට ස්තූතියි. දැන් කරුණාකර මරණයට හේතු වූ සිදුවීම් පිළිබඳව ඔබේම වචනවලින් මට පැවසිය හැකිද?” පිළිතුර ලබා දෙන අතරතුර, සඳහන් වන දේ පිළිබඳ සවිස්තරාත්මක ලිඛිත සටහන් තබා ගන්න හෝ එම පහසුකම තිබේ නම් පිළිතුර ශ්‍රව්‍ය පටිගත කරන්න. රෝග ලක්ෂණ සහ සලකුණු, ප්‍රතිකාර ලබා ගැනීමට ගිය වේලාවන් සහ පැහැදිලි කරගත යුතු ඕනෑම කරුණක් වැනි ප්‍රධාන කරුණු සටහන් කර ගැනීමට වග බලා ගන්න. ඉලෙක්ට්‍රොනික දත්ත ලබා ගැනීමේ පද්ධතියක් (උදා. ඕ.ඩී.කේ.) භාවිත කරන්නේ නම්, සම්මුඛ සාකච්ඡාව අවසන් වූ පසු සටහන් ඉලෙක්ට්‍රොනික පද්ධතියට ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයා මූලික පිළිතුර ලබා දී අවසන් වූ පසු, අදාළ පරිදි අමතර තොරතුරු විමසන්න:</span>
<span style="color:blue"> ● රෝග ලක්ෂණය හඳුනා ගැනීම (පළමු රෝග ලක්ෂණ හඳුනාගත්තේ කවදාද, ඔහුට/ඇයට තිබූ වෙනත් රෝග ලක්ෂණ මොනවාද, එය බරපතල බව පිළිතුරු දෙන පුද්ගලයාට/පවුලේ අයට වැටහුණේ කවදාද, පළමු සහ වඩාත්ම බරපතල රෝග ලක්ෂණ හඳුනාගත්තේ කවුද);</span>
<span style="color:blue"> ● කාලය (පළමු රෝග ලක්ෂණවල සිට එය බරපතල බව වැටහෙන තෙක් කොපමණ කාලයක් ගතවූවාද); </span>
<span style="color:blue"> ● නිවසේදී සහ නිවසින් පිටතදී ගත් පියවර (පළමු රෝග ලක්ෂණයෙන් සහ බරපතල රෝග ලක්ෂණයෙන් කොපමණ වේලාවකට පසු කිසියම් පියවරක් ගත්තේද, ගත් පියවර මොනවාද, කිසියම් ප්‍රතිකාර ලබා දුන්නේද, කුමන ප්‍රතිකාරද, ප්‍රතිකාර ලබා ගැනීමට හෝ නොගැනීමට තීරණය කළේ කවුද, මෙම පියවරට හේතුව කුමක්ද, නිවසින් පිටත ප්‍රතිකාර ලබා නොගත්තේ නම් – ඒ මන්ද?)</span>
<span style="color:blue"> ● ප්‍රවාහනය (නිවසින් පිටත ප්‍රතිකාර ලබා ගැනීමට තීරණය කළ අවස්ථාවේ සිට ප්‍රවාහන පහසුකමක් සලසා ගැනීමට ගත වූ කාලය, පළමු මට්ටමේ ප්‍රතිකාර මධ්‍යස්ථානයට සහ වෙනත් රෝහලකට යොමු කිරීමක් (වෙනත් රෝහලකට යැවීමක්) සිදුවූයේ නම් එම ස්ථානයට ළඟා වීමට භාවිත කළ ප්‍රවාහන මාධ්‍යය, ප්‍රවාහනය අතරතුර ගත වූ කාලය, ප්‍රතිකාර වෙත ළඟා වීමට පෙර සිදු වූ යම් ප්‍රමාදයන්). </span>
<span style="color:blue"> ● සෞඛ්‍ය සේවා සපයන්නාගේ ක්‍රියාකලාපය (ලබා දුන් උපදෙස්, ලබා දුන් ප්‍රතිකාර, සෞඛ්‍ය සේවා මධ්‍යස්ථානයට ළඟා වීමෙන් පසු ප්‍රතිකාර ලබා ගැනීමට කොපමණ කාලයක් ගතවූවාද, සම්පූර්ණ යොමු කිරීම (වෙනත් රෝහලකට යැවීම) පිළිබඳ විස්තරය, යොමු කළ වේලාව, සෞඛ්‍ය මධ්‍යස්ථාන වෙත සහ ඒවා අතර ගමන් කිරීමට ගත වූ කාලය, නොයාමට හෝ යොමු කිරීම ප්‍රමාද වීමට හේතු, යොමු කිරීමේදී ලැබූ අත්දැකීම).</span>
<span style="color:blue"> සැක සහිත කොවිඩ්-19 මරණ හඳුනා ගැනීමට උත්සාහ කිරීමේදී, මරණයට හේතුව පිළිබඳ වාචික විමසීම් ප්‍රශ්නාවලියේ සංවෘත ප්‍රශ්න කොටසෙහි ඇතුළත් නොවන වැදගත් විස්තර සහ තොරතුරු අනාවරණය කර ගැනීමට විවෘත විස්තරය ඉතා ප්‍රයෝජනවත් විය හැකිය. කොවිඩ්-19 සඳහා අදාළ තොරතුරු පිළිබඳව පිළිතුරු දෙන පුද්ගලයාගෙන් විමසීමට භාවිත කළ හැකි ප්‍රයෝජනවත් ප්‍රශ්න පිළිබඳ මඟපෙන්වීම සඳහා, වෛද්‍යවරුන් මගින් සිදුකරන මරණයට හේතු විමසීමේ (පී.සී.වී.ඒ.) මඟපෙන්වීම් අත්පොත බලන්න (ලෝක සෞඛ්‍ය සංවිධානයේ වාචික විමසීම් ප්‍රමිති වෙබ් පිටුවේ ලබා දෙනු ඇත). පහත පිරික්සුම් ලැයිස්තුව මඟින් සම්මුඛ සාකච්ඡාවේදී හඳුනාගතහොත් විවෘත විස්තරයට ඇතුළත් කළ හැකි අමතර කරුණු ලැයිස්තුවක් සපයයි. පිරික්සුම් ලැයිස්තුවේ ඇතුළත් කර නොමැති වුවද අමතර කරුණු සටහන් කිරීමට ඔබට නිදහස ඇත. </span>
<span style="color:blue"> විවෘත විස්තරය තැබීමේ ඉඩෙහි සටහන් කළ යුතු අමතර කරුණුවල පිරික්සුම් ලැයිස්තුව</span>
<span style="color:blue"> ● මරණයට හේතුව සම්බන්ධයෙන් ප්‍රාදේශීය බලධාරීන් විසින් ලබා දෙන ලද නිල පොලිස් හෝ අධිකරණ වෛද්‍ය නිගමනයක් තිබේ නම් (සාමාන්‍යයෙන් හදිසි අනතුරු හෝ තුවාල සඳහා). තුවාල පිළිබඳ අමතර තොරතුරු: පවුලේ අය තුවාලයක් වාර්තා කළේ නම්, තුවාලයේ නිශ්චිත තොරතුරු සටහන් කරන්න (තුවාලයේ ස්වභාවය, සිදුවූ ආකාරය, සිදුවීම වූ ස්ථානය සහ තුවාල වූ ශරීරයේ කොටස්);</span>
<span style="color:blue"> ● ඔබ නොවිමසූ විට පවා එය තමා විසින්ම සිදු කරගත් එකක්ද යන්න;</span>
<span style="color:blue"> ● එය මාර්ගයේ සිදුවූ අනතුරක් හැර වෙනත් ප්‍රවාහන හදිසි අනතුරක් නම්, උදා. දුම්රිය / බෝට්ටු / ගුවන් යානා මගින් සිදුවූ මාරාන්තික තුවාලය; </span>
<span style="color:blue"> ● ඇද වැටීමක් නම්, තුවාල වූ ශරීරයේ කොටස් සටහන් කරන්න; </span>
<span style="color:blue"> ● කෘමිනාශක, භූමිතෙල් හෝ වෙනත් රසායනික ද්‍රව්‍ය මගින් වස විෂ වීමක් නම්, විෂ වර්ගය සටහන් කරන්න;</span>
<span style="color:blue"> ● දියේ ගිලීමක් නම්, දියේ ගිලීම සිදු වූ ස්ථානය සටහන් කරන්න – ගඟ / වැව / මුහුද / පිහිනුම් තටාකය, ආදිය;</span>
<span style="color:blue"> ● පිළිස්සීම / ගින්නෙන් තුවාල සිදුවූයේ නම්, පිළිස්සීමෙන් බලපෑමට ලක් වූ සියලුම ශරීර කොටස් සහ පිළිස්සීම සිදු වූ ආකාරය සටහන් කරන්න;</span>
<span style="color:blue"> ● ස්වභාවික විපතකින් තුවාල සිදුවූයේ නම්, ස්වභාවික විපත් වර්ගය සටහන් කරන්න (අකුණු සැර වැදීම, ගංවතුර, භූමිකම්පාව, ආදිය). </span>
<span style="color:blue"> මියගිය පුද්ගලයා පිළිබඳ අමතර සොයාගැනීම්</span>
<span style="color:blue"> ● මියගිය පුද්ගලයාට කිසියම් උපත් ආබාධ තිබුණේ නම්, ශරීරයේ කොටස් සහ එය කෙබඳුද යන්න විස්තර කරන්න, සහ/හෝ මියගිය පුද්ගලයාට පැහැදිලි නොවන ලිංගික අවයව/ද්විලිංගික ලක්ෂණ තිබුණේ නම්. </span>
<span style="color:blue"> ● ඔබට ලබා දුන් උපතේදී බර ඔබ සටහන් කළේ නම් සහ එය තහවුරු නොකළ ස්වයං-වාර්තා කිරීමක් නම් (වාර්තාවලින් තහවුරු කර නොමැති නම්), එවිට උපතේදී බර පිළිතුරු දෙන පුද්ගලයා විසින් පවසන ලද්දක් බව මෙහි සටහන් කරන්න. </span>
<span style="color:blue"> ● මියගිය පුද්ගලයා නිරෝගීව සිට හදිසියේම මිය ගියේ නම් (සාමාන්‍ය සෞඛ්‍ය සම්පන්නව සිට පැය 24ක් ඇතුළත බලාපොරොත්තු නොවූ ලෙස) සහ මරණය පිළිබඳ වෙනත් විස්තර තිබේ නම්, ඒවා සටහන් කරන්න (උදා. නින්දේදී සිදු විය). සමහර අවස්ථාවලදී, මෙය පිළිතුරු දෙන පුද්ගලයා විසින් සපයනු ලබන ප්‍රධාන තොරතුර විය හැකිය. </span>
<span style="color:blue"> ● මියගිය පුද්ගලයා මෑතකදී සෞඛ්‍ය හමුවීමක් සිදු කර ඇත්නම්, රෝග විනිශ්චය, රසායනාගාර පරීක්ෂණ සහ ප්‍රතිකාර ආදී විස්තර ප්‍රශ්නාවලියේ විවෘත විස්තරය කොටසේ සටහන් කරන්න.</span>
<span style="color:blue"> ● මියගිය පුද්ගලයා තම මරණයට පෙර වෛද්‍ය ප්‍රතිකාර ලබාගෙන තිබිය හැකි නම්, සෞඛ්‍ය සේවා හෝ මරණයට හේතුව පිළිබඳව ලබා දුන් වෛද්‍ය නිගමන පිළිබඳ කිසියම් අමතර තොරතුරක් තිබේ නම්, එය මෙහි සටහන් කරන්න. </span>
<span style="color:blue"> ● මියගිය පුද්ගලයා නාසය හරහා ලබා දෙන ප්‍රතිකාර හෝ ආහාර ලබා ගත්තේ නම් හෝ අවශ්‍ය වූයේ නම්, නළය හරහා කොපමණ කාලයක් ආහාර ලබා දුන්නේද සහ මරණයට පෙර නළය සවි කර තිබුණේද යන්න විමසා අදාළ තොරතුරු මෙහි සටහන් කරන්න. </span>
<span style="color:blue"> ● මියගිය පුද්ගලයාගේ බෙල්ලේ කිසියම් ගෙඩි/ගැටිති තිබුණේ නම්, එම ගැටිත්තට වෛද්‍යමය හේතුව පිළිබඳ කිසියම් නිගමනයක් තිබුණේද සහ ඔහු/ඇය ප්‍රතිකාර ලබා ගත්තේ නම්, අදාළ තොරතුරු මෙහි සටහන් කරන්න. </span>
<span style="color:blue"> ● මියගිය පුද්ගලයා සැත්කමකට (ඔපරේෂණයකට) භාජනය වී ඇත්නම්, සැත්කම (ඔපරේෂණය) සඳහා හේතු වූ රෝගී තත්ත්වය (උදා. පිළිකාව, බඩේ වණය, හදවතේ රෝගය ආදිය) දන්නේ දැයි පිළිතුරු දෙන පුද්ගලයාගෙන් විමසන්න; අදාළ විස්තර මෙහි සටහන් කරන්න.</span>
<span style="color:blue"> මාතෘ සහ දරු ප්‍රසූතිය පිළිබඳ තොරතුරු</span>
<span style="color:blue"> ● මළ දරු උපත් සහ අලුත උපන් බිළිඳු මරණ සඳහා, ගර්භණීභාවය, ප්‍රසව වේදනාව සහ දරු ප්‍රසූතිය පිළිබඳ ඕනෑම විස්තරයක් සටහන් කරන්න. </span>
<span style="color:blue"> ● දරු ප්‍රසූතිය සඳහා දරුගැබේ වතුර බිඳී ගියේ නම් සහ එම වතුර අසාමාන්‍ය වූයේ නම්, ඕනෑම විස්තරයක් මෙහි සටහන් කරන්න. </span>
<span style="color:blue"> ● මව මිය ගියේ නම් සහ ඔබ යම් අමතර තොරතුරක් ලබා ගත්තේ නම්, මවගේ මරණය පිළිබඳව ඔබ දැනගත් දේ සටහන් කරන්න (උදා. දරු ප්‍රසූතියට සාපේක්ෂව මරණය සිදු වූ වේලාව, රෝග ලක්ෂණ ආදිය).</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue"> Ask the respondent to describe the events that led to the death. You should read as follows: “Thank you for the information you provided. Now could you please tell me in your own words about the events that led to the death?” While the response is being given, keep detailed written notes of what is mentioned or audio-record the response if that facility is available. Make sure to note down key points such as symptoms and signs, times when care/treatment was sought, and any point that needs clarification. If using an electronic data capture system (e.g. ODK), enter the notes into the electronic system after the interview is finished. Once the respondent finishes giving the initial response, ask for additional information as applicable:</span>
<span style="color:blue"> ● Symptom recognition (when the first symptoms were noticed, what other symptoms he/she had, when the respondent/family realized it was serious, who recognized the first and the most serious symptoms);</span>
<span style="color:blue"> ● Timing (how much time elapsed from the first symptoms until realizing it was serious); </span>
<span style="color:blue"> ● Actions taken at home and outside the home (how long after the first symptom and the serious symptom any action was taken, what actions were taken, whether any treatments were given, what treatments, who decided to seek or not seek treatment, what was the reason for this action, if treatment was not sought outside the home – why?)</span>
<span style="color:blue"> ● Transport (time taken to arrange transport from the moment it was decided to seek treatment outside the home, mode of transport used to reach the first-level care facility and, if a referral (sending to another hospital) occurred, to reach that place, time taken during transport, any delays that occurred before reaching treatment). </span>
<span style="color:blue"> ● Healthcare provider's actions (advice given, treatment given, how long it took to receive treatment after reaching the healthcare facility, full description of referral (sending to another hospital), time of referral, time taken to travel to and between health facilities, reasons for not going or for delay in referral, experience during referral).</span>
<span style="color:blue"> When trying to identify suspected COVID-19 deaths, the open narrative can be very useful to uncover important details and information not included in the closed-ended questions section of the verbal autopsy questionnaire. For guidance on useful questions that can be used to ask the respondent for information relevant to COVID-19, see the Physician-Certified Verbal Autopsy (PCVA) guidance manual (which will be provided on the World Health Organization's verbal autopsy standards web page). The checklist below provides a list of additional items that can be included in the open narrative if identified during the interview. You are free to record additional items even if they are not included in the checklist. </span>
<span style="color:blue"> Checklist of additional items to record in the open narrative space</span>
<span style="color:blue"> ● If there is an official police or forensic medical conclusion provided by local authorities regarding the cause of death (usually for accidents or injuries). Additional information on injuries: if the family reported an injury, record specific details of the injury (nature of the injury, how it happened, place where the incident occurred, and parts of the body injured);</span>
<span style="color:blue"> ● Whether it was self-inflicted, even when you did not ask;</span>
<span style="color:blue"> ● If it was a transport accident other than a road accident, e.g. fatal injury caused by train / boat / aeroplane; </span>
<span style="color:blue"> ● If a fall, record the injured parts of the body; </span>
<span style="color:blue"> ● If poisoning by pesticide/insecticide, kerosene, or other chemicals, record the type of poison;</span>
<span style="color:blue"> ● If drowning, record the place where the drowning occurred – river / lake / sea / swimming pool, etc.;</span>
<span style="color:blue"> ● If injury occurred from burns / fire, record all body parts affected by the burn and how the burn occurred;</span>
<span style="color:blue"> ● If injury occurred from a natural disaster, record the type of natural disaster (lightning strike, flood, earthquake, etc.). </span>
<span style="color:blue"> Additional findings regarding the deceased person</span>
<span style="color:blue"> ● If the deceased person had any birth defects, describe the body parts and what it looked like, and/or if the deceased person had ambiguous genitalia/intersex characteristics. </span>
<span style="color:blue"> ● If you recorded a birth weight given to you and it is an unverified self-report (not confirmed by records), then note here that the birth weight was stated by the respondent. </span>
<span style="color:blue"> ● If the deceased person was healthy and died suddenly (unexpectedly within 24 hours from being in normal good health) and there are other details about the death, record them (e.g. happened during sleep). In some cases, this may be the main information provided by the respondent. </span>
<span style="color:blue"> ● If the deceased person recently had a health encounter/visit, record details such as diagnosis, laboratory tests, and treatment in the open narrative section of the questionnaire.</span>
<span style="color:blue"> ● If the deceased person might have received medical care before their death, if there is any additional information regarding healthcare or medical conclusions given about the cause of death, record it here. </span>
<span style="color:blue"> ● If the deceased person received or needed treatment or feeding given through the nose, ask how long feeding was given through the tube and whether the tube was in place prior to death, and record the relevant information here. </span>
<span style="color:blue"> ● If the deceased person had any lumps/swellings in the neck, whether there was any conclusion about the medical cause of that lump and if he/she received treatment, record the relevant information here. </span>
<span style="color:blue"> ● If the deceased person underwent a surgery (operation), ask the respondent whether they know the medical condition that led to the surgery (operation) (e.g. cancer, stomach ulcer, heart disease, etc.); record the relevant details here.</span>
<span style="color:blue"> Maternal and childbirth information</span>
<span style="color:blue"> ● For stillbirths and newborn infant deaths, record any details about pregnancy, labour pains, and childbirth. </span>
<span style="color:blue"> ● If the waters of the womb broke for childbirth and those waters were abnormal, record any details here. </span>
<span style="color:blue"> ● If the mother died and you obtained some additional information, record what you learned about the mother's death (e.g. timing of death relative to childbirth, symptoms, etc.).</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Morphological suffix attached outside closing parenthesis (`'ලේඛනගත කිරීම (සටහන් කිරීම)ක්'` -> `'ලේඛනගත කිරීමක් (සටහන් කිරීමක්)'`) + raw Latin `'ODK'`, `'(COVID-19)'`, `'VA'`, `'PCVA'`, `'WHO VA'`. (BT note: Contains parenthetical Latin '(COVID-19)' twice; uses බෙල්ලේ (external neck) for neck lumps.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M224. `question / Id10478 / guidance_hint`
- **Item:** `question / Id10478 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question lists some of the key risks associated with mortality in the age group of the deceased. After the respondent has provided their description of the circumstances surrounding the death, read back through and record all of the key words which they may have mentioned that the deceased had. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නයෙන් මියගිය පුද්ගලයා අයත් වන වයස් කාණ්ඩයේ මරණයට හේතු විය හැකි ප්‍රධාන අවදානම් කිහිපයක් දක්වා ඇත. පිළිතුරු දෙන පුද්ගලයා මරණය සිදුවූ ආකාරය පිළිබඳ විස්තරය ලබා දුන් පසු, එය නැවත හොඳින් කියවා බලා, මියගිය පුද්ගලයාට තිබූ බව සඳහන් කළ සියලුම ප්‍රධාන වචන සටහන් කරගන්න. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This question sets out several key risks that could cause death in the age group to which the deceased person belongs. After the respondent gives the narrative on how the death occurred, read it back carefully and record all key words mentioned that the deceased person had. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නයේ මියගිය පුද්ගලයාගේ වයස් කාණ්ඩයේ මරණ සමඟ සම්බන්ධ ප්‍රධාන අවදානම් කිහිපයක් ලැයිස්තුගත කර ඇත. පිළිතුරු දෙන පුද්ගලයා මරණයට අදාළ තත්වයන් පිළිබඳ විස්තරය ලබා දුන් පසු, එය නැවත කියවා බලා මියගිය පුද්ගලයාට තිබූ බවට ඔවුන් සඳහන් කළ සියලුම ප්‍රධාන වචන සටහන් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question lists several key risks associated with deaths in the deceased person's age group. After the respondent provides the narrative of the circumstances relating to the death, read it back and record all the keywords they mentioned that the deceased person had.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Rule #33 multi-variant drift on repeated English string: converge to canonical Sinhala `'<span style="color:blue">මෙම ප්‍රශ්නයේ මියගිය පුද්ගලයාගේ වයස් කාණ්ඩයේ මරණ සමඟ සම්බන්ධ ප්‍රධාන අවදානම් කිහිපයක් ලැයිස්තුගත කර ඇත. පිළිතුරු දෙන පුද්ගලයා මරණයට අදාළ තත්වයන් පිළිබඳ විස්තරය ලබා දුන් පසු, එය නැවත කියවා බලා මියගිය පුද්ගලයාට තිබූ බවට ඔවුන් සඳහන් කළ සියලුම ප්‍රධාන වචන සටහන් කරන්න.</span>'`. VA impact: Unifies repeated choice labels and constraint/hint templates to one canonical Sinhala form (`distinct_variants == 1`).

### M225. `choice / select_512/asphyxia / label`
- **Item:** `choice / select_512/asphyxia / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Asphyxia`
- **Previous Text:** `හුස්ම හිරවීම (Asphyxia)`
- **Blind Back-Translation (Before):** `Suffocation / Choking of breath (Asphyxia)`
- **Corrected Text:** `හුස්ම හිරවීම`
- **Verified Back-Translation (After):** `Suffocation / choking of breath (asphyxia)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Asphyxia` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(Asphyxia)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M226. `choice / select_512/incubator / label`
- **Item:** `choice / select_512/incubator / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Incubator`
- **Previous Text:** `ඉන්කියුබේටරය (වීදුරු පෙට්ටිය / Incubator)`
- **Blind Back-Translation (Before):** `Incubator (glass box / Incubator)`
- **Corrected Text:** `ඉන්කියුබේටරය (ළදරු වීදුරු පෙට්ටිය)`
- **Verified Back-Translation (After):** `Incubator (infant glass box)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Incubator` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'Incubator' retained inside parentheses.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M227. `choice / select_512/respiratory_distress / label`
- **Item:** `choice / select_512/respiratory_distress / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Respiratory distress`
- **Previous Text:** `හුස්ම ගැනීමේ දැඩි අපහසුව (Respiratory distress)`
- **Blind Back-Translation (Before):** `Severe difficulty breathing (Respiratory distress)`
- **Corrected Text:** `හුස්ම ගැනීමේ දැඩි අපහසුව`
- **Verified Back-Translation (After):** `Severe difficulty in breathing`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Respiratory, distress` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(Respiratory distress)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M228. `question / Id10106 / label`
- **Item:** `question / Id10106 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10106) How many minutes after birth did the baby first cry?`
- **Previous Text:** `(Id10106) උපතින් කොපමණ මිනිත්තු ගණනකට පසු බබා මුලින්ම ඇඬුවාද?`
- **Blind Back-Translation (Before):** `(Id10106) How many minutes after birth did the baby first cry?`
- **Corrected Text:** `(Id10106) උපතින් කොපමණ මිනිත්තු ගණනකට පසු දරුවා මුලින්ම හැඬුවාද?`
- **Verified Back-Translation (After):** `(Id10106) How many minutes after birth did the baby first cry?`
- **Clinical / Verbal Autopsy Rationale:** Register & lexical inconsistency with sibling neonatal cry items (`Id10104`, `Id10105`, `Id10107`, `Id10106|constraint_message`): switches `'දරුවා'`/`'හැඬුවාද'` to colloquial `'බබා'`/`'ඇඬුවාද'`. Align to `'දරුවා'`/`'හැඬුවාද'`. VA impact: Improves spoken Sinhala naturalness, VA glossary consistency, and interviewer readability aloud.

### M229. `question / Id10106 / hint`
- **Item:** `question / Id10106 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the baby first cry within 5 minutes (interviewer to enter 4 minutes) or after more than 5 minutes (interviewer to enter 6 minutes)? For don't know, enter "99." For refused, enter "88." If the respondent says the baby never cried, go back and enter "No" to Id10104, "Did the baby ever cry?"
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ විමසන්න: බබා මුලින්ම ඇඬුවේ විනාඩි 5 ක් ඇතුළතද (සම්මුඛ පරීක්ෂක විසින් විනාඩි 4 ක් ලෙස ඇතුළත් කළ යුතුය) නැතහොත් විනාඩි 5 කට වඩා වැඩි කාලයකට පසුවද (සම්මුඛ පරීක්ෂක විසින් විනාඩි 6 ක් ලෙස ඇතුළත් කළ යුතුය)? නොදන්නේ නම්, "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න. බබා කිසි විටෙකත් ඇඬුවේ නැතැයි පිළිතුරු දෙන පුද්ගලයා පැවසුවහොත්, ආපසු ගොස් Id10104, "බබා කවදා හෝ ඇඬුවාද?" යන ප්‍රශ්නයට "නැත" ලෙස ඇතුළත් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent cannot answer, ask like this: Did the baby first cry within 5 minutes (interviewer should enter as 4 minutes) or after more than 5 minutes (interviewer should enter as 6 minutes)? If unknown, enter "99". If answering was refused, enter "88". If the respondent says the baby never cried, go back and enter "No" to the question Id10104, "Did the baby ever cry?".
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ විමසන්න: දරුවා මුලින්ම හැඬුවේ මිනිත්තු 5ක් ඇතුළතද (සම්මුඛ පරීක්ෂක විසින් මිනිත්තු 4ක් ලෙස ඇතුළත් කළ යුතුය) නැතහොත් මිනිත්තු 5කට වඩා වැඩි කාලයකට පසුවද (සම්මුඛ පරීක්ෂක විසින් මිනිත්තු 6ක් ලෙස ඇතුළත් කළ යුතුය)? නොදන්නේ නම්, "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න. දරුවා කිසි විටෙකත් නොහැඬූ බව පිළිතුරු දෙන පුද්ගලයා පැවසුවහොත්, ආපසු ගොස් Id10104, "දරුවා කිසි විටෙක හෝ හැඬුවාද?" යන ප්‍රශ්නයට "නැත" ලෙස ඇතුළත් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent is unable to answer, ask as follows: Did the baby first cry within 5 minutes (to be entered as 4 minutes by the interviewer) or after more than 5 minutes (to be entered as 6 minutes by the interviewer)? If unknown, enter "99". If refused to answer, enter "88". If the respondent says that the baby never cried, go back and enter "No" for question Id10104, "Did the baby ever cry?".
~~~
- **Clinical / Verbal Autopsy Rationale:** Quoted question mismatch with `Id10104|label`: quotes `'Id10104, "බබා කවදා හෝ ඇඬුවාද?"'` whereas `Id10104|label` actually reads `'"දරුවා කිසි විටෙක හෝ හැඬුවාද?"'`. Align quoted text and `'දරුවා'`/`'මිනිත්තු'` terminology. (BT note: Preserves ASCII `Id10104` cleanly; verify quoted question against Id10104|label.) VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M230. `question / Id10112 / guidance_hint`
- **Item:** `question / Id10112 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question clarifies whether there was a noticeable issue in regard to the breathing of he baby. The acknowledgement of a breathing problem at birth is an important indicator of conditions such as birth asphyxia. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නය මගින් දරුවාගේ හුස්ම ගැනීම සම්බන්ධයෙන් පැහැදිලි ගැටලුවක් තිබුණේද යන්න පැහැදිලි කර ගනී. උපතේදී හුස්ම ගැනීමේ ගැටලුවක් තිබූ බව පිළිගැනීම, උපතේදී හුස්ම හිරවීම (birth asphyxia) වැනි තත්ත්වයන් සඳහා වැදගත් දර්ශකයකි. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This question clarifies whether there was a clear problem regarding the child's breathing. Acknowledging that there was a breathing problem at birth is an important indicator for conditions such as suffocation/asphyxia at birth (birth asphyxia). </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නය මගින් දරුවාගේ හුස්ම ගැනීම සම්බන්ධයෙන් පැහැදිලි ගැටලුවක් තිබුණේද යන්න පැහැදිලි කර ගනී. උපතේදී හුස්ම ගැනීමේ ගැටලුවක් තිබූ බව පිළිගැනීම, උපතේදී දරුවාට හුස්ම ගැනීමට නොහැකි වීම වැනි තත්ත්වයන් සඳහා වැදගත් දර්ශකයකි. </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question clarifies whether there was a clear problem regarding the baby's breathing. Acknowledging that there was a breathing problem at birth is an important indicator for conditions such as the baby being unable to breathe at birth (birth asphyxia). </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `birth, asphyxia` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(birth asphyxia)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M231. `question / Id10113 / guidance_hint`
- **Item:** `question / Id10113 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The provision of special attention to assist with breathing at birth is indicative of there being a serious problem with the health of the newborn. Assistance could be in the form of stimulation/rubbing of the back/buttocks, chest compression, or oral resuscitation. This would be readily recalled by the respondent, and should be confirmed in there is a positive response. Assistance to breathe could have been provided for both stillbirths as well as live births with delayed/difficult breathing, so the response needs to be taken in conjunction with the responses to previous questions.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">උපතේදී හුස්ම ගැනීමට උපකාර කිරීම සඳහා විශේෂ අවධානයක් යොමු කිරීම, අලුත උපන් දරුවාගේ සෞඛ්‍යයේ බරපතල ගැටලුවක් පවතින බව පෙන්නුම් කරයි. මෙවැනි උපකාර පිටුපස/නිතඹ පිරිමැදීම හෝ උත්තේජනය කිරීම, පපුව තෙරපීම (chest compression), හෝ කටින් හුස්ම දීම වැනි ක්‍රම මගින් විය හැක. මෙය පිළිතුරු දෙන පුද්ගලයාට පහසුවෙන් මතක් කරගත හැකි කරුණක් වන අතර, ධනාත්මක පිළිතුරක් තිබේ නම් එය තහවුරු කරගත යුතුය. මළ දරු උපත් මෙන්ම හුස්ම ගැනීම ප්‍රමාද වූ හෝ අපහසු වූ සජීවී උපත් යන දෙවර්ගයටම හුස්ම ගැනීමට උපකාර ලබා දී තිබිය හැකි බැවින්, මෙම පිළිතුර පෙර ප්‍රශ්නවලට ලබාදුන් පිළිතුරු සමඟ සසඳා බැලිය යුතුය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Giving special attention to assist breathing at birth indicates that there is a serious problem in the newborn child's health. Such assistance can be through methods like rubbing or stimulating the back/buttocks, pressing the chest (chest compression), or mouth-to-mouth breathing. This is a point easily recalled by the respondent, and if there is a positive answer it should be confirmed. Because assistance to breathe could have been given to both stillbirths as well as live births with delayed or difficult breathing, this answer should be compared against the answers given to previous questions.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">උපතේදී හුස්ම ගැනීමට උපකාර කිරීම සඳහා විශේෂ අවධානයක් යොමු කිරීම, අලුත උපන් දරුවාගේ සෞඛ්‍යයේ බරපතල ගැටලුවක් පවතින බව පෙන්නුම් කරයි. මෙවැනි උපකාර පිටුපස/නිතඹ පිරිමැදීම හෝ උත්තේජනය කිරීම, පපුව තෙරපීම, හෝ කටින් හුස්ම දීම වැනි ක්‍රම මගින් විය හැක. මෙය පිළිතුරු දෙන පුද්ගලයාට පහසුවෙන් මතක් කරගත හැකි කරුණක් වන අතර, ධනාත්මක පිළිතුරක් තිබේ නම් එය තහවුරු කරගත යුතුය. මළ දරු උපත් මෙන්ම හුස්ම ගැනීම ප්‍රමාද වූ හෝ අපහසු වූ සජීවී උපත් යන දෙවර්ගයටම හුස්ම ගැනීමට උපකාර ලබා දී තිබිය හැකි බැවින්, මෙම පිළිතුර පෙර ප්‍රශ්නවලට ලබාදුන් පිළිතුරු සමඟ සසඳා බැලිය යුතුය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Paying special attention to help with breathing at birth indicates that there is a serious problem with the newborn baby's health. Such assistance may be through methods like rubbing or stimulating the back/buttocks, chest compressions, or giving mouth-to-mouth breath. This is a fact easily recalled by the respondent, and if there is a positive answer it should be verified. Since assistance to breathe may have been given to both stillbirths as well as live births where breathing was delayed or difficult, this answer should be cross-checked against the answers given to previous questions.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `chest, compression` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(chest compression)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M232. `question / Id10116 / hint`
- **Item:** `question / Id10116 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Macerated means the body was pulpy. This indicates that the baby has been dead inside the mother for some time.`
- **Previous Text:** `Macerated (සිරුර නරක් වීම) යන්නෙන් අදහස් වන්නේ සිරුර මෘදු වී බුරුල් වී තිබූ බවයි. මෙයින් පෙන්නුම් කරන්නේ දරුවා මවගේ කුස තුළ මියගොස් කලක් ගතවී ඇති බවයි.`
- **Blind Back-Translation (Before):**
~~~text
Macerated (deterioration/spoiling of the body) means that the body had become soft and loose/flabby. This indicates that some time has passed since the child died inside the mother's womb.
~~~
- **Corrected Text:** `සිරුර මෘදු වී බුරුල් වී, සමේ පැහැය වෙනස් වී ගැලවී යාම යන්නෙන් පෙන්නුම් කරන්නේ දරුවා මවගේ කුස තුළ මියගොස් කලක් ගතවී ඇති බවයි.`
- **Verified Back-Translation (After):**
~~~text
The body becoming soft and flaccid, and the skin changing color and peeling off indicates that some time had elapsed since the baby died inside the mother's womb.
~~~
- **Clinical / Verbal Autopsy Rationale:** Harsh bereavement gloss + raw Latin `'Macerated'`: starts with raw English `'Macerated'` and glosses stillbirth maceration as `'(සිරුර නරක් වීම)'` ('body spoiling/rotting'), which is distressing for bereaved parents. Use gentle plain Sinhala describing skin softening, discoloration, and peeling in the womb (`'සිරුර මෘදු වී සමේ පැහැය වෙනස් වී ගැලවී යාම'`). (BT note: RAW ENGLISH WORD & BLUNT GLOSS: starts with raw Latin `Macerated`, and '(සිරුර නරක් වීම)' ('body spoiling / rotting') can sound harsh in bereavement context compared to skin-softening/peeling.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M233. `question / Id10116 / guidance_hint`
- **Item:** `question / Id10116 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:**
~~~text
<span style="color:blue">Ask this question only if the response to Id10114 was "YES", i.e. it was a stillbirth. In this question we are looking to assess the integrity of the skin of a stillborn baby. Sometimes the term “macerated” is used to describe the skin of stillborn babies. When macerated is used to describe skin, it means that the skin, sometimes discoloured, has peeled or is peeling. Macerated means the body was pulpy. This indicates that the baby has been dead inside the mother or some time. If the term macerated is not used then listen for a similar description of skin integrity – peeling, pulpy, discoloured, etc.After Id10116, if this was a stillbirth, skip to Id10354.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නය අසන්න Id10114 සඳහා පිළිතුර "ඔව්" වූයේ නම් පමණි, එනම් එය මළ දරු උපතක් නම් පමණි. මෙම ප්‍රශ්නයේදී අප බලාපොරොත්තු වන්නේ මළ දරු උපතක් වූ දරුවාගේ සමෙහි ස්වභාවය පරීක්ෂා කිරීමයි. සමහර විට මියගොස් උපන් දරුවන්ගේ සම විස්තර කිරීමට "macerated" (නරක් වී පොතු ගැලවී ගිය) යන යෙදුම භාවිතා වේ. සම විස්තර කිරීමට macerated යන වචනය භාවිතා කරන විට, එයින් අදහස් වන්නේ සම, සමහර විට පැහැය වෙනස් වී, ගැලවී ගොස් ඇති බව හෝ ගැලවෙමින් පවතින බවයි. Macerated යන්නෙන් අදහස් වන්නේ සිරුර මෘදු වී බුරුල් වී තිබූ බවයි. මෙයින් පෙන්නුම් කරන්නේ දරුවා මවගේ කුස තුළ මියගොස් කලක් ගතවී ඇති බවයි. macerated යන යෙදුම භාවිතා නොකරන්නේ නම්, සමේ ස්වභාවය පිළිබඳ ඒ හා සමාන විස්තරයක් – සම ගැලවීම, මෘදු/බුරුල් වීම, පැහැය වෙනස් වීම ආදිය ගැන අවධානය යොමු කරන්න. Id10116 න් පසු, මෙය මළ දරු උපතක් නම්, Id10354 වෙත යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask this question only if the answer for Id10114 was "Yes", i.e. only if it is a stillbirth. In this question what we intend is to examine the nature of the skin of the child who was a stillbirth. Sometimes the term "macerated" (spoiled/decomposed and peeling off in flakes) is used to describe the skin of dead-born children. When the word macerated is used to describe the skin, what is meant by it is that the skin, sometimes discolored, has peeled off or is peeling off. By Macerated is meant that the body had become soft and loose/flaccid. What this indicates is that some time had elapsed since the child died in the mother's womb. If the term macerated is not used, pay attention to a similar description of the nature of the skin – skin peeling off, becoming soft/flaccid, discoloration, etc. After Id10116, if this is a stillbirth, go to Id10354.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නය අසන්නේ Id10114 සඳහා පිළිතුර "ඔව්" වූයේ නම් පමණි, එනම් එය මළ දරු උපතක් නම් පමණි. මෙම ප්‍රශ්නයේදී අප බලාපොරොත්තු වන්නේ මළ දරු උපතක් වූ දරුවාගේ සමෙහි ස්වභාවය පරීක්ෂා කිරීමයි. සමහර විට මියගොස් උපන් දරුවන්ගේ සම විස්තර කිරීමට "සිරුර මෘදු වී සම ගැලවී ගිය" යන අදහස ඇති වෛද්‍ය යෙදුමක් භාවිත වේ. එයින් අදහස් වන්නේ සමේ පැහැය වෙනස් වී, සම ගැලවී ගොස් ඇති බව හෝ ගැලවෙමින් පවතින බවත්, සිරුර මෘදු වී බුරුල් වී තිබූ බවත්ය. මෙයින් පෙන්නුම් කරන්නේ දරුවා මවගේ කුස තුළ මියගොස් කලක් ගතවී ඇති බවයි. එවැනි වෛද්‍ය වචනයක් භාවිත නොකරන්නේ නම්, සමේ ස්වභාවය පිළිබඳ ඒ හා සමාන විස්තරයක් – සම ගැලවීම, මෘදු/බුරුල් වීම, පැහැය වෙනස් වීම ආදිය ගැන අවධානය යොමු කරන්න. Id10116 න් පසු, මෙය මළ දරු උපතක් නම්, Id10354 වෙත යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question is asked only if the answer to Id10114 was "Yes", i.e., only if it is a stillbirth. In this question we aim to examine the condition of the skin of the stillborn baby. Sometimes a medical term meaning "body softened and skin peeled off" (macerated) is used to describe the skin of babies born dead. What it means is that the skin color had changed, the skin had peeled off or was peeling off, and the body had become soft and flaccid/loose. This indicates that some time had elapsed since the baby died inside the mother's womb. If such a medical term is not used, focus on a similar description of the condition of the skin – skin peeling, becoming soft/flaccid, discoloration, etc. After Id10116, if this is a stillbirth, go to Id10354.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English `'macerated'` / `'Macerated'` 4 times + harsh `'සිරුර නරක් වූ'` ('body spoiled/rotted') bereavement wording; replace with gentle clinical Sinhala (`'සිරුර මෘදු වී සම ගැලවී ගිය'`). (BT note: Contains raw Latin word 'macerated' / 'Macerated' 4 times.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M234. `question / note_s_s / label`
- **Item:** `question / note_s_s / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Explain to the respondent that the following section contains a series of questions on whether diagnosis from a health professional was obtained for a number of illnesses. Clarify that the aim of this series is on medical diagnosis of specific illnesses, and not on signs and symptoms or the perceived cause of death by the respondent.
~~~
- **Previous Text:**
~~~text
පහත කොටසේ විවිධ අසනීප ගණනාවක් සඳහා සෞඛ්‍ය වෘත්තිකයෙකුගෙන් රෝග විනිශ්චයක් ලබා ගත්තේද යන්න පිළිබඳ ප්‍රශ්න මාලාවක් අඩංගු බව පිළිතුරු දෙන පුද්ගලයාට පැහැදිලි කරන්න. මෙම ප්‍රශ්න මාලාවේ අරමුණ විශේෂිත අසනීප පිළිබඳ වෛද්‍ය රෝග විනිශ්චය බවත්, රෝග ලක්ෂණ හෝ පිළිතුරු දෙන පුද්ගලයා සිතන මරණයට හේතුව පිළිබඳව නොවන බවත් පැහැදිලි කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Explain to the respondent that the following section contains a series of questions on whether a diagnosis was obtained from a health professional for a number of different illnesses. Explain that the purpose of this series of questions is medical diagnosis of specific illnesses, and not symptoms or what the respondent thinks was the cause of death.
~~~
- **Corrected Text:**
~~~text
පහත කොටසේ මියගිය පුද්ගලයාට විවිධ අසනීප ගණනාවක් සඳහා සෞඛ්‍ය වෘත්තිකයෙකුගෙන් රෝග විනිශ්චයක් ලබා දී තිබුණේද යන්න පිළිබඳ ප්‍රශ්න මාලාවක් අඩංගු බව පිළිතුරු දෙන පුද්ගලයාට පැහැදිලි කරන්න. මෙම ප්‍රශ්න මාලාවේ අරමුණ විශේෂිත අසනීප පිළිබඳ වෛද්‍ය රෝග විනිශ්චය බවත්, රෝග ලක්ෂණ හෝ පිළිතුරු දෙන පුද්ගලයා සිතන මරණයට හේතුව පිළිබඳව නොවන බවත් පැහැදිලි කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Explain to the respondent that the following section contains a series of questions on whether the deceased person had been given a diagnosis by a health professional for a number of different illnesses. Explain that the purpose of this series of questions is medical diagnosis of specific illnesses, and not symptoms or what the respondent thinks was the cause of death.
~~~
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent: `'විවිධ අසනීප ගණනාවක් සඳහා සෞඛ්‍ය වෘත්තිකයෙකුගෙන් රෝග විනිශ්චයක් ලබා ගත්තේද'` omits *for the deceased* (`'මියගිය පුද්ගලයාට ... රෝග විනිශ්චයක් ලබා දී තිබුණේද'`), risking confusion with respondent's own diagnoses. (BT note: Omits explicit deceased referent ('whether the deceased had received a diagnosis').) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M235. `question / Id10125 / label`
- **Item:** `question / Id10125 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10125) Was there any diagnosis by a health professional of tuberculosis?`
- **Previous Text:** `(Id10125) සෞඛ්‍ය වෘත්තිකයෙකු විසින් ක්ෂය රෝගය (ටීබී) වැළඳී ඇති බවට කිසියම් රෝග විනිශ්චයක් කර තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10125) Had any diagnosis of tuberculosis (TB) been made by a health professional?`
- **Corrected Text:** `(Id10125) මියගිය පුද්ගලයාට ක්ෂය රෝගය (ටීබී) වැළඳී ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් කිසියම් රෝග විනිශ්චයක් කර තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10125) Had any diagnosis been made by a health professional that the deceased person had tuberculosis (TB)?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'` / `'ඔහුට/ඇයට'`): asks impersonally `'සෞඛ්‍ය වෘත්තිකයෙකු විසින් ක්ෂය රෝගය (ටීබී) වැළඳී ඇති බවට කිසියම් රෝග විනිශ්චයක් කර තිබුණාද?'` without specifying who was diagnosed. (BT note: Impersonal construction omitting explicit deceased referent (he/she/the deceased); omits explicit lifetime/ever ('or earlier') scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M236. `question / Id10125 / guidance_hint`
- **Item:** `question / Id10125 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), health worker, or other health professional during the final illness.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). (BT note: Note: 'during the final illness' (අවසාන අසනීපය අතරතුර) ONLY — omits 'or earlier' / lifetime diagnosis scope.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M237. `question / Id10126 / label`
- **Item:** `question / Id10126 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10126) Was an HIV test ever positive?`
- **Previous Text:** `(Id10126) HIV පරීක්ෂණයක ප්‍රතිඵලය කවදා හෝ පොසිටිව් (රෝගය ඇති බවට) වී තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10126) Had the result of an HIV test ever been positive (indicating having the disease)?`
- **Corrected Text:** `(Id10126) මියගිය පුද්ගලයාගේ එච්.අයි.වී. පරීක්ෂණයක ප්‍රතිඵලය කවදා හෝ ධනාත්මක (රෝගය ඇති බවට) වී තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10126) Had the result of an HIV test of the deceased person ever been positive (indicating presence of the disease)?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාගේ'`) + retains raw Latin `'HIV'`: `'HIV පරීක්ෂණයක ප්‍රතිඵලය කවදා හෝ පොසිටිව් (රෝගය ඇති බවට) වී තිබුණාද?'` fails to specify whose HIV test and leaves `'HIV'` in Latin script (`'එච්.අයි.වී.'`). (BT note: Raw Latin 'HIV' retained; omits explicit deceased referent (whose HIV test).) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M238. `question / Id10126 / guidance_hint`
- **Item:** `question / Id10126 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask if the deceased had ever been tested for HIV, and if so, whether the test was ever positive.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයා කවදා හෝ HIV සඳහා පරීක්ෂාවකට ලක් කර තිබේද යන්නත්, එසේ නම් එම පරීක්ෂණයේ ප්‍රතිඵලය කවදා හෝ පොසිටිව් (රෝගය ඇති බවට) වී තිබුණේද යන්නත් විමසන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether the deceased person had ever been tested for HIV, and if so whether the result of that test had ever been positive (indicating presence of the disease).</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයා කවදා හෝ එච්.අයි.වී. සඳහා පරීක්ෂාවකට ලක් කර තිබේද යන්නත්, එසේ නම් එම පරීක්ෂණයේ ප්‍රතිඵලය කවදා හෝ ධනාත්මක (රෝගය ඇති බවට) වී තිබුණේද යන්නත් විමසන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether the deceased person had ever been tested for HIV, and if so, whether the result of that test had ever been positive (indicating presence of the disease).</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIV` inside Sinhala text; transliterate or replace with natural Sinhala. VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M239. `question / Id10127 / label`
- **Item:** `question / Id10127 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10127) Was there any diagnosis by a health professional of AIDS?`
- **Previous Text:** `(Id10127) සෞඛ්‍ය වෘත්තිකයෙකු විසින් ඒඩ්ස් (AIDS) වැළඳී ඇති බවට රෝග විනිශ්චය කර තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10127) Had a diagnosis of AIDS (AIDS) been made by a health professional?`
- **Corrected Text:** `(Id10127) මියගිය පුද්ගලයාට ඒඩ්ස් රෝගය වැළඳී ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් රෝග විනිශ්චය කර තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10127) Had the deceased person been diagnosed with AIDS by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'`) + retains parenthetical raw Latin `'(AIDS)'`. (BT note: Parenthetical raw Latin '(AIDS)' retained; omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M240. `question / Id10127 / guidance_hint`
- **Item:** `question / Id10127 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was ever diagnosed to have AIDS, the final illness in HIV that leads to death. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට මරණයට මඟ පාදන HIV හි අවසාන අසනීපය වන ඒඩ්ස් (AIDS) වැළඳී ඇති බවට කවදා හෝ රෝග විනිශ්චය කර තිබුණේදැයි විමසන්න. අවසාන අසනීපය පැවති කාලය තුළ වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether the deceased person had ever been diagnosed as having AIDS (AIDS), which is the final illness of HIV leading to death. Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), health worker, or other health professional during the period of the final illness.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට මරණයට මඟ පාදන එච්.අයි.වී. හි අවසාන අසනීපය වන ඒඩ්ස් රෝගය වැළඳී ඇති බවට කවදා හෝ රෝග විනිශ්චය කර තිබුණේදැයි විමසන්න. අවසාන අසනීපය පැවති කාලය තුළ හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether the deceased person had ever been diagnosed with AIDS, which is the final illness of HIV leading to death. Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during the period of the final illness or prior to it.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). Also remove/transliterate raw Latin disease token (`AIDS`/`COVID-19`/`COPD`/`sickle cell disease`). (BT note: Reminder sentence restricts scope to 'during the period of the final illness' (omits 'or earlier'); includes parenthetical '(AIDS)'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M241. `question / Id10128 / guidance_hint`
- **Item:** `question / Id10128 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was done during the illness that led to death, and if “yes” whether the test was positive. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. If the response to this question is "YES", skip to Id10482.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණයට හේතු වූ අසනීපය අතරතුර මැලේරියාව සඳහා පරීක්ෂණයක් (ස්ට්‍රිප් පරීක්ෂණයක් හෝ ලේ (රුධිරය) ස්ලයිඩයක් මඟින්) සිදු කළේද යන්නත්, පිළිතුර “ඔව්” නම් එම පරීක්ෂණයේ ප්‍රතිඵලය පොසිටිව් (රෝගය ඇති බවට) වී තිබුණේද යන්නත් විමසන්න. අවසාන අසනීපය පැවති කාලය තුළ වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. මෙම ප්‍රශ්නයට පිළිතුර "ඔව්" නම්, Id10482 වෙත යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether a test for malaria (via a strip test or a blood slide) was performed during the illness that led to death, and if the answer is “Yes”, whether the result of that test had been positive (indicating presence of the disease). Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), health worker, or other health professional during the period of the final illness. If the answer to this question is "Yes", go to Id10482.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතු වූ අසනීපය අතරතුර මැලේරියාව සඳහා පරීක්ෂණයක් (ස්ට්‍රිප් පරීක්ෂණයක් හෝ ලේ ස්ලයිඩයක් මඟින්) සිදු කළේද යන්නත්, පිළිතුර “ඔව්” නම් එම පරීක්ෂණයේ ප්‍රතිඵලය ධනාත්මක (රෝගය ඇති බවට) වී තිබුණේද යන්නත් විමසන්න. අවසාන අසනීපය පැවති කාලය තුළ හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. මෙම ප්‍රශ්නයට පිළිතුර "ඔව්" නම්, Id10482 වෙත යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a test for malaria (by a strip test or a blood slide) was performed during the illness that led to death, and if the answer is “Yes”, whether the result of that test was positive (indicating presence of the disease). Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during the period of the final illness or prior to it. If the answer to this question is "Yes", go to Id10482.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). (BT note: Reminder restricts to 'during the period of the final illness' (omits 'or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M242. `question / Id10129 / guidance_hint`
- **Item:** `question / Id10129 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was done during the illness that led to death and if “yes” was it negative. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණයට හේතු වූ අසනීපය අතරතුර මැලේරියාව සඳහා පරීක්ෂණයක් (ස්ට්‍රිප් පරීක්ෂණයක් හෝ ලේ (රුධිරය) ස්ලයිඩයක් මඟින්) සිදු කළේද යන්නත්, පිළිතුර “ඔව්” නම් එම පරීක්ෂණයේ ප්‍රතිඵලය නෙගටිව් (රෝගය නොමැති බවට) වී තිබුණේද යන්නත් විමසන්න. අවසාන අසනීපය පැවති කාලය තුළ වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether a test for malaria (via a strip test or a blood slide) was performed during the illness that led to death, and if the answer is “Yes”, whether the result of that test had been negative (indicating absence of the disease). Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), health worker, or other health professional during the period of the final illness.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතු වූ අසනීපය අතරතුර මැලේරියාව සඳහා පරීක්ෂණයක් (ස්ට්‍රිප් පරීක්ෂණයක් හෝ ලේ ස්ලයිඩයක් මඟින්) සිදු කළේද යන්නත්, පිළිතුර “ඔව්” නම් එම පරීක්ෂණයේ ප්‍රතිඵලය ඍණාත්මක (රෝගය නොමැති බවට) වී තිබුණේද යන්නත් විමසන්න. අවසාන අසනීපය පැවති කාලය තුළ හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a test for malaria (by a strip test or a blood slide) was performed during the illness that led to death, and if the answer is “Yes”, whether the result of that test was negative (indicating absence of the disease). Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during the period of the final illness or prior to it.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). (BT note: Reminder restricts to 'during the period of the final illness' (omits 'or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M243. `question / Id10482 / label`
- **Item:** `question / Id10482 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10482) Was there any diagnosis by a health professional of COVID-19?`
- **Previous Text:** `(Id10482) සෞඛ්‍ය වෘත්තිකයෙකු විසින් කොවිඩ්-19 (COVID-19) වැළඳී ඇති බවට රෝග විනිශ්චයක් කර තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10482) Had a diagnosis of COVID-19 (COVID-19) been made by a health professional?`
- **Corrected Text:** `(Id10482) මියගිය පුද්ගලයාට කොවිඩ්-19 වැළඳී ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් රෝග විනිශ්චයක් කර තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10482) Had the deceased person been diagnosed with COVID-19 by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'`) + retains redundant parenthetical raw Latin `'(COVID-19)'` after `'කොවිඩ්-19'`. (BT note: Parenthetical raw Latin '(COVID-19)' retained; omits explicit deceased referent.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M244. `question / Id10482 / guidance_hint`
- **Item:** `question / Id10482 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was ever diagnosed to have COVID-19. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට කොවිඩ්-19 (COVID-19) වැළඳී ඇති බවට කවදා හෝ හඳුනාගෙන තිබුණේදැයි අසන්න. අප මෙහිදී විමසන්නේ අවසාන අසනීපය පැවති කාලයේදී වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් සිදුකළ රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether the deceased person had ever been diagnosed as having COVID-19 (COVID-19). Remind the respondent that what we are asking here is about a diagnosis made by a physician (doctor), health worker, or other health professional during the period of the final illness.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට කොවිඩ්-19 වැළඳී ඇති බවට කවදා හෝ හඳුනාගෙන තිබුණේදැයි අසන්න. අප මෙහිදී විමසන්නේ අවසාන අසනීපය පැවති කාලයේදී හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් සිදුකළ රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether the deceased person had ever been diagnosed with COVID-19. Remind the respondent that here we are asking about a diagnosis made by a doctor (physician), health worker, or other health professional during or prior to the final illness.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). Also remove/transliterate raw Latin disease token (`AIDS`/`COVID-19`/`COPD`/`sickle cell disease`). (BT note: Contains parenthetical Latin '(COVID-19)'; reminder restricts to 'during the period of the final illness'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M245. `question / Id10483 / label`
- **Item:** `question / Id10483 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10483) Did s(h)e have a recent test for COVID-19?`
- **Previous Text:** `(Id10483) මියගිය පුද්ගලයාට මෑතකදී කොවිඩ්-19 (COVID-19) පරීක්ෂණයක් සිදු කළාද?`
- **Blind Back-Translation (Before):** `(Id10483) Was a COVID-19 (COVID-19) test recently performed on the deceased person?`
- **Corrected Text:** `(Id10483) මියගිය පුද්ගලයාට මෑතකදී කොවිඩ්-19 පරීක්ෂණයක් සිදු කළාද?`
- **Verified Back-Translation (After):** `(Id10483) Had the deceased person had a recent COVID-19 test?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COVID-19` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(COVID-19)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M246. `question / Id10483 / guidance_hint`
- **Item:** `question / Id10483 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether a COVID-19 test (nasal/throat swab or dipstick; viral rapid tests or laboratory tests) was done during the illness that led to death. Note that rapid tests are performed or interpreted by a health professional at a health facility. Laboratory tests include RT-PCR and other types of nucleic acid amplification tests (NAATS). If the response to this question is "NO", skip to Id10130.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණයට හේතු වූ අසනීපය පැවති කාලය තුළ කොවිඩ්-19 (COVID-19) පරීක්ෂණයක් (නාසයෙන්/උගුරෙන් ලබාගත් තරල සාම්පල, ක්ෂණික ප්‍රතිදේහජනක පරීක්ෂණ හෝ රසායනාගාර පරීක්ෂණ) සිදු කළේදැයි අසන්න. ක්ෂණික පරීක්ෂණ සෞඛ්‍ය මධ්‍යස්ථානයකදී සෞඛ්‍ය වෘත්තිකයෙකු විසින් සිදුකරන හෝ පරීක්ෂා කර තහවුරු කරන බව සලකන්න. රසායනාගාර පරීක්ෂණ සඳහා RT-PCR සහ වෙනත් න්‍යෂ්ටික අම්ල වර්ධන පරීක්ෂණ (NAATS) ඇතුළත් වේ. මෙම ප්‍රශ්නයට පිළිතුර "නැත" (NO) නම්, Id10130 වෙත යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether a COVID-19 (COVID-19) test (fluid samples taken from nose/throat, rapid antigen tests, or laboratory tests) was performed during the period of the illness that led to death. Note that rapid tests are performed or checked and confirmed by a health professional at a health facility. Laboratory tests include RT-PCR and other nucleic acid amplification tests (NAATS). If the answer to this question is "No" (NO), go to Id10130.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතු වූ අසනීපය පැවති කාලය තුළ කොවිඩ්-19 පරීක්ෂණයක් (නාසයෙන්/උගුරෙන් ලබාගත් තරල සාම්පල, ක්ෂණික ප්‍රතිදේහජනක පරීක්ෂණ හෝ රසායනාගාර පරීක්ෂණ) සිදු කළේදැයි අසන්න. ක්ෂණික පරීක්ෂණ සෞඛ්‍ය මධ්‍යස්ථානයකදී සෞඛ්‍ය වෘත්තිකයෙකු විසින් සිදුකරන හෝ පරීක්ෂා කර තහවුරු කරන බව සලකන්න. රසායනාගාර පරීක්ෂණ සඳහා ආර්.ටී.-පී.සී.ආර්. සහ වෙනත් න්‍යෂ්ටික අම්ල වර්ධන පරීක්ෂණ (එන්.ඒ.ඒ.ටී.එස්.) ඇතුළත් වේ. මෙම ප්‍රශ්නයට පිළිතුර "නැත" නම්, Id10130 වෙත යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a COVID-19 test (fluid samples taken from the nose/throat, rapid antigen tests, or laboratory tests) was performed during the illness that led to death. Note that rapid tests are performed or checked and confirmed by a health professional at a health facility. Laboratory tests include RT-PCR and other nucleic acid amplification tests (NAATs). If the answer to this question is "No", go to Id10130.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COVID-19, RT-PCR, NAATS, NO` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(COVID-19)', 'RT-PCR', '(NAATS)', and '(NO)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M247. `question / Id10484 / guidance_hint`
- **Item:** `question / Id10484 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">If the deceased had been tested for COVID-19, probe gently about what was the result. In case someone had been tested more than once during the period of final illness, find out whether the LAST test was “positive”, “negative” or “unclear”.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයා කොවිඩ්-19 (COVID-19) පරීක්ෂණයකට භාජනය කර තිබුනේ නම්, එහි ප්‍රතිඵලය කුමක්දැයි කාරුණිකව විමසන්න. අවසාන අසනීපය පැවති කාලය තුළ එක් වතාවකට වඩා පරීක්ෂණ සිදු කර ඇත්නම්, අවසාන පරීක්ෂණයේ ප්‍රතිඵලය “ධනාත්මක” (positive), “ඍණාත්මක” (negative) හෝ “පැහැදිලි නැත” (unclear) යන්න සොයා බලන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">If the deceased person had undergone a COVID-19 (COVID-19) test, kindly ask what its result was. If tests were performed more than once during the period of the final illness, find out whether the result of the last test was “positive” (positive), “negative” (negative), or “unclear” (unclear).</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයා කොවිඩ්-19 පරීක්ෂණයකට භාජනය කර තිබුණේ නම්, එහි ප්‍රතිඵලය කුමක්දැයි කාරුණිකව විමසන්න. අවසාන අසනීපය පැවති කාලය තුළ එක් වතාවකට වඩා පරීක්ෂණ සිදු කර ඇත්නම්, අවසාන පරීක්ෂණයේ ප්‍රතිඵලය “ධනාත්මක”, “ඍණාත්මක” හෝ “පැහැදිලි නැත” යන්න සොයා බලන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">If the deceased person had undergone a COVID-19 test, kindly ask what its result was. If tests were performed more than once during the final illness, find out whether the result of the last test was “Positive”, “Negative”, or “Unclear”.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COVID-19, positive, negative, unclear` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(COVID-19)', '(positive)', '(negative)', '(unclear)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M248. `choice / select_531/positive / label`
- **Item:** `choice / select_531/positive / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Positive`
- **Previous Text:** `පොසිටිව් / ධනාත්මක (Positive)`
- **Blind Back-Translation (Before):** `Positive / Positive (Positive)`
- **Corrected Text:** `ධනාත්මක (පොසිටිව් - රෝගය ඇති බවට)`
- **Verified Back-Translation (After):** `Positive (positive - indicating presence of the disease)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Positive` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(Positive)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M249. `choice / select_531/negative / label`
- **Item:** `choice / select_531/negative / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Negative`
- **Previous Text:** `නෙගටිව් / ඍණාත්මක (Negative)`
- **Blind Back-Translation (Before):** `Negative / Negative (Negative)`
- **Corrected Text:** `ඍණාත්මක (නෙගටිව් - රෝගය නොමැති බවට)`
- **Verified Back-Translation (After):** `Negative (negative - indicating absence of the disease)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Negative` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(Negative)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M250. `question / Id10130 / label`
- **Item:** `question / Id10130 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10130) Was there any diagnosis by a health professional of dengue fever?`
- **Previous Text:** `(Id10130) සෞඛ්‍ය වෘත්තිකයෙකු විසින් ඩෙංගු උණ වැළඳී ඇති බවට රෝග විනිශ්චය කර තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10130) Had a diagnosis of dengue fever been made by a health professional?`
- **Corrected Text:** `(Id10130) මියගිය පුද්ගලයාට ඩෙංගු උණ වැළඳී ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් රෝග විනිශ්චය කර තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10130) Had the deceased person been diagnosed with dengue fever by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'` / `'ඔහුට/ඇයට'`) on dengue diagnosis question. (BT note: Omits explicit deceased referent.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M251. `question / Id10130 / guidance_hint`
- **Item:** `question / Id10130 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether a diagnosis of dengue was done during the illness that led to death. There may be a local term for dengue fever. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to ask about dengue fever. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණයට හේතු වූ අසනීපය අතරතුර ඩෙංගු රෝගය වැළඳී ඇති බවට රෝග විනිශ්චය කළේදැයි විමසන්න. ඩෙංගු උණ සඳහා සාමාන්‍ය ව්‍යවහාරයේ පවතින වචනයක් තිබිය හැක. එවැන්නක් තිබේ නම්, එය පරිවර්තනය කරන ලද ප්‍රශ්නාවලියෙහි සඳහන් කර ඇති බවට වග බලා ගන්න, එමෙන්ම ඩෙංගු උණ පිළිබඳව විමසීමට එම වචනය භාවිතා කරන්න. අවසාන අසනීපය පැවති කාලය තුළ වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether dengue disease was diagnosed during the illness that led to death. There may be a commonly used word for dengue fever. If there is such a one, make sure it is mentioned in the translated questionnaire, and also use that word to ask about dengue fever. Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), health worker, or other health professional during the period of the final illness.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතු වූ අසනීපය අතරතුර ඩෙංගු රෝගය වැළඳී ඇති බවට රෝග විනිශ්චය කළේදැයි විමසන්න. ඩෙංගු උණ සඳහා සාමාන්‍ය ව්‍යවහාරයේ පවතින වචනයක් තිබිය හැක. එවැන්නක් තිබේ නම්, එය පරිවර්තනය කරන ලද ප්‍රශ්නාවලියෙහි සඳහන් කර ඇති බවට වග බලා ගන්න, එමෙන්ම ඩෙංගු උණ පිළිබඳව විමසීමට එම වචනය භාවිත කරන්න. අවසාන අසනීපය පැවති කාලය තුළ හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව අප විමසන බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether dengue disease was diagnosed during the illness that led to death. There may be a word in common usage for dengue fever. If there is one, make sure it is mentioned in the translated questionnaire, and use that word to ask about dengue fever. Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during the period of the final illness or prior to it.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). (BT note: Reminder restricts to 'during the period of the final illness' (omits 'or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M252. `question / Id10131 / label`
- **Item:** `question / Id10131 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10131) Was there any diagnosis by a health professional of measles?`
- **Previous Text:** `(Id10131) සෞඛ්‍ය වෘත්තිකයෙකු විසින් සරම්ප වැළඳී ඇති බවට හඳුනාගෙන (රෝග විනිශ්චය කර) තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10131) Had measles been identified (diagnosed) by a health professional?`
- **Corrected Text:** `(Id10131) මියගිය පුද්ගලයාට සරම්ප වැළඳී ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන (රෝග විනිශ්චය කර) තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10131) Had the deceased person been identified (diagnosed) by a health professional as having measles?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'` / `'ඔහුට/ඇයට'`) on measles diagnosis question. (BT note: Omits explicit deceased referent.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M253. `question / Id10131 / guidance_hint`
- **Item:** `question / Id10131 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether a diagnosis of measles was done during the illness that led to death. There may be a local term for measles. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to ask about measles. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණයට හේතු වූ අසනීපය අතරතුර සරම්ප වැළඳී ඇති බවට හඳුනාගැනීමක් (රෝග විනිශ්චයක්) කළේදැයි අසන්න. සරම්ප සඳහා ප්‍රාදේශීය ව්‍යවහාරයක් තිබිය හැක. එවැන්නක් තිබේ නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට තහවුරු කරගෙන, සරම්ප ගැන ඇසීමට එම වචනය භාවිතා කරන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether measles was identified (diagnosed) during the illness that led to death. There may be a local expression for measles. If there is such a one, confirm that it is mentioned in the translated questionnaire and use that word to ask about measles. Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), health worker, or other health professional during the final illness.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතු වූ අසනීපය අතරතුර සරම්ප වැළඳී ඇති බවට හඳුනාගැනීමක් (රෝග විනිශ්චයක්) කළේදැයි අසන්න. සරම්ප සඳහා ප්‍රාදේශීය ව්‍යවහාරයක් තිබිය හැක. එවැන්නක් තිබේ නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට තහවුරු කරගෙන, සරම්ප ගැන ඇසීමට එම වචනය භාවිත කරන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether measles was identified (diagnosed) during the illness that led to death. There may be a local expression for measles. If there is one, confirm that it is mentioned in the translated questionnaire, and use that word to ask about measles. Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). (BT note: Reminder restricts to 'during the final illness' (omits 'or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M254. `question / Id10132 / label`
- **Item:** `question / Id10132 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10132) Was there any diagnosis by a health professional of high blood pressure?`
- **Previous Text:** `(Id10132) සෞඛ්‍ය වෘත්තිකයෙකු විසින් අධි රුධිර පීඩනය (ප්‍රෙෂර්) ඇති බවට හඳුනාගෙන (රෝග විනිශ්චය කර) තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10132) Had high blood pressure (pressure) been identified (diagnosed) by a health professional?`
- **Corrected Text:** `(Id10132) මියගිය පුද්ගලයාට අධි රුධිර පීඩනය (ප්‍රෙෂර්) ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන (රෝග විනිශ්චය කර) තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10132) Had the deceased person been identified (diagnosed) by a health professional as having high blood pressure ('pressure')?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'` / `'ඔහුට/ඇයට'`) on hypertension diagnosis question. (BT note: Omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M255. `question / Id10132 / guidance_hint`
- **Item:** `question / Id10132 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was ever diagnosed to have high blood pressure by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for hypertension. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට අධි රුධිර පීඩනය (ප්‍රෙෂර්) තිබූ බවට වෛද්‍යවරයෙකු හෝ වෙනත් සෞඛ්‍ය සේවකයෙකු විසින් කවදා හෝ හඳුනාගෙන තිබුණේදැයි අසන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. අධි රුධිර පීඩනය (ප්‍රෙෂර්) සඳහා ප්‍රාදේශීය ව්‍යවහාරයක් තිබිය හැක. එවැන්නක් තිබේ නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට තහවුරු කරගෙන, වැඩිදුර විමසීමට එම වචනය භාවිතා කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether the deceased person had ever been identified by a doctor or other health worker as having high blood pressure (pressure). Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), health worker, or other health professional during the final illness. There may be a local expression for high blood pressure (pressure). If there is such a one, confirm that it is mentioned in the translated questionnaire and use that word to probe further.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට අධි රුධිර පීඩනය (ප්‍රෙෂර්) තිබූ බවට වෛද්‍යවරයෙකු හෝ වෙනත් සෞඛ්‍ය සේවකයෙකු විසින් කවදා හෝ හඳුනාගෙන තිබුණේදැයි අසන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. අධි රුධිර පීඩනය (ප්‍රෙෂර්) සඳහා ප්‍රාදේශීය ව්‍යවහාරයක් තිබිය හැක. එවැන්නක් තිබේ නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට තහවුරු කරගෙන, වැඩිදුර විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether the deceased person had ever been identified by a doctor or another health worker as having high blood pressure ('pressure'). Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness. There may be a local expression for high blood pressure ('pressure'). If there is one, confirm that it is mentioned in the translated questionnaire, and use that word to probe further.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). (BT note: Reminder restricts to 'during the final illness' (omits 'or earlier'), contradicting 'ever' in sentence 1.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M256. `question / Id10133 / label`
- **Item:** `question / Id10133 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10133) Was there any diagnosis by a health professional of heart disease?`
- **Previous Text:** `(Id10133) සෞඛ්‍ය වෘත්තිකයෙකු විසින් හදවත ආශ්‍රිත රෝගය (හෘද රෝගයක්) ඇති බවට හඳුනාගෙන (රෝග විනිශ්චය කර) තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10133) Had heart-related disease (a heart disease) been identified (diagnosed) by a health professional?`
- **Corrected Text:** `(Id10133) මියගිය පුද්ගලයාට හදවත ආශ්‍රිත රෝගය (හෘද රෝගයක්) ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන (රෝග විනිශ්චය කර) තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10133) Had the deceased person been identified (diagnosed) by a health professional as having a heart-related disease (a heart disease)?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'` / `'ඔහුට/ඇයට'`) on heart-disease diagnosis question. (BT note: Omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M257. `question / Id10133 / guidance_hint`
- **Item:** `question / Id10133 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was ever diagnosed to have heart disease by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට හදවත ආශ්‍රිත රෝගය (හෘද රෝගයක්) තිබූ බවට වෛද්‍යවරයෙකු හෝ වෙනත් සෞඛ්‍ය සේවකයෙකු විසින් කවදා හෝ හඳුනාගෙන තිබුණේදැයි අසන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether the deceased person had ever been identified by a doctor or other health worker as having a heart-related disease (a heart disease). Remind the respondent that we are asking about a diagnosis confirmed by a physician (doctor), health worker, or other health professional during the final illness.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට හදවත ආශ්‍රිත රෝගය (හෘද රෝගයක්) තිබූ බවට වෛද්‍යවරයෙකු හෝ වෙනත් සෞඛ්‍ය සේවකයෙකු විසින් කවදා හෝ හඳුනාගෙන තිබුණේදැයි අසන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් තහවුරු කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether the deceased person had ever been identified by a doctor or another health worker as having a heart-related disease (a heart disease). Remind the respondent that we are asking about diagnoses confirmed by a doctor (physician), a health worker, or another health professional during or prior to the final illness.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). (BT note: Reminder restricts to 'during the final illness' (omits 'or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M258. `question / Id10134 / label`
- **Item:** `question / Id10134 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10134) Was there any diagnosis by a health professional of diabetes?`
- **Previous Text:** `(Id10134) දියවැඩියාව (සීනි) තිබූ බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තහවුරු කර තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10134) Had diabetes (sugar) been identified and confirmed by a health professional?`
- **Corrected Text:** `(Id10134) මියගිය පුද්ගලයාට දියවැඩියාව (සීනි) තිබූ බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තහවුරු කර තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10134) Had a health professional identified and confirmed that the deceased person had diabetes ('sugar')?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'` / `'ඔහුට/ඇයට'`) on diabetes diagnosis question. (BT note: Omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M259. `question / Id10134 / guidance_hint`
- **Item:** `question / Id10134 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was diagnosed to have diabetes by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for diabetes. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට දියවැඩියාව (සීනි) තිබූ බවට වෛද්‍යවරයකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් තහවුරු කර තිබුණේදැයි අසන්න. අප මෙහිදී අසන්නේ අවසන් අසනීපය පැවති කාලයේදී වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයකු විසින් තහවුරු කරන ලද රෝග තත්ත්වය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. දියවැඩියාව සඳහා භාවිත වන ප්‍රදේශයේ ව්‍යවහාරික වචනයක් තිබිය හැක. එවැන්නක් ඇත්නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට වග බලා ගෙන, තොරතුරු විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether it had been confirmed by a physician (doctor) or other health worker that the deceased person had diabetes (sugar). Remind the respondent that what we are asking here is about a medical condition confirmed by a physician (doctor), health worker, or other health professional during the period of the final illness. There may be a colloquial local word used for diabetes. If there is such a one, make sure it is mentioned in the translated questionnaire and use that word to ask for information.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට කවදා හෝ දියවැඩියාව (සීනි) තිබූ බවට වෛද්‍යවරයකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් තහවුරු කර තිබුණේදැයි අසන්න. අප මෙහිදී අසන්නේ අවසන් අසනීපය පැවති කාලයේදී හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයකු විසින් තහවුරු කරන ලද රෝග තත්ත්වය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. දියවැඩියාව සඳහා භාවිත වන ප්‍රදේශයේ ව්‍යවහාරික වචනයක් තිබිය හැක. එවැන්නක් ඇත්නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට වග බලා ගෙන, තොරතුරු විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a doctor (physician) or another health worker had ever confirmed that the deceased person had diabetes ('sugar'). Remind the respondent that here we are asking about a disease condition confirmed by a doctor (physician), a health worker, or another health professional during or prior to the period of the final illness. There may be a colloquial local word used for diabetes. If there is one, make sure it is mentioned in the translated questionnaire, and use that word to ask for information.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). Sentence 1 also omits `'ever'` (`'කවදා හෝ'`). (BT note: Sentence 1 omits 'ever', and sentence 2 restricts to 'during the period of the final illness' (omits 'or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M260. `question / Id10135 / label`
- **Item:** `question / Id10135 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10135) Was there any diagnosis by a health professional of asthma?`
- **Previous Text:** `(Id10135) ඇදුම රෝගය තිබූ බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තහවුරු කර තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10135) Had asthma been identified and confirmed by a health professional?`
- **Corrected Text:** `(Id10135) මියගිය පුද්ගලයාට ඇදුම රෝගය තිබූ බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තහවුරු කර තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10135) Had a health professional identified and confirmed that the deceased person had asthma?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'` / `'ඔහුට/ඇයට'`) on asthma diagnosis question. (BT note: Omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M261. `question / Id10135 / guidance_hint`
- **Item:** `question / Id10135 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was diagnosed to have asthma by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for asthma. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe. You may have to demonstrate how a patient with asthma will struggle to breath.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට ඇදුම රෝගය තිබූ බවට වෛද්‍යවරයකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් තහවුරු කර තිබුණේදැයි අසන්න. අප මෙහිදී අසන්නේ අවසන් අසනීපය පැවති කාලයේදී වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයකු විසින් තහවුරු කරන ලද රෝග තත්ත්වය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. ඇදුම සඳහා භාවිත වන ප්‍රදේශයේ ව්‍යවහාරික වචනයක් තිබිය හැක. එවැන්නක් ඇත්නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට වග බලා ගෙන, තොරතුරු විමසීමට එම වචනය භාවිත කරන්න. ඇදුම රෝගියකු හුස්ම ගැනීමට අපහසු වන ආකාරය ඔබට රඟපා පෙන්වීමට සිදුවිය හැක.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether it had been confirmed by a physician (doctor) or other health worker that the deceased person had asthma. Remind the respondent that what we are asking here is about a medical condition confirmed by a physician (doctor), health worker, or other health professional during the period of the final illness. There may be a colloquial local word used for asthma. If there is such a one, make sure it is mentioned in the translated questionnaire and use that word to ask for information. You may have to act out/demonstrate how an asthma patient has difficulty breathing.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට කවදා හෝ ඇදුම රෝගය තිබූ බවට වෛද්‍යවරයකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් තහවුරු කර තිබුණේදැයි අසන්න. අප මෙහිදී අසන්නේ අවසන් අසනීපය පැවති කාලයේදී හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයකු විසින් තහවුරු කරන ලද රෝග තත්ත්වය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. ඇදුම සඳහා භාවිත වන ප්‍රදේශයේ ව්‍යවහාරික වචනයක් තිබිය හැක. එවැන්නක් ඇත්නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට වග බලා ගෙන, තොරතුරු විමසීමට එම වචනය භාවිත කරන්න. ඇදුම රෝගියකු හුස්ම ගැනීමට අපහසු වන ආකාරය ඔබට රඟපා පෙන්වීමට සිදුවිය හැක.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a doctor (physician) or another health worker had ever confirmed that the deceased person had asthma. Remind the respondent that here we are asking about a disease condition confirmed by a doctor (physician), a health worker, or another health professional during or prior to the period of the final illness. There may be a colloquial local word used for asthma. If there is one, make sure it is mentioned in the translated questionnaire, and use that word to ask for information. You may have to act out how an asthma patient has difficulty breathing.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). Sentence 1 also omits `'ever'` (`'කවදා හෝ'`). (BT note: Sentence 1 omits 'ever', and sentence 2 restricts to 'during the period of the final illness' (omits 'or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M262. `question / Id10136 / label`
- **Item:** `question / Id10136 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10136) Was there any diagnosis by a health professional of epilepsy?`
- **Previous Text:** `(Id10136) අපස්මාරය (වලිප්පුව) තිබූ බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තහවුරු කර තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10136) Had epilepsy (fits/convulsions) been identified and confirmed by a health professional?`
- **Corrected Text:** `(Id10136) මියගිය පුද්ගලයාට අපස්මාරය (දිගුකාලීනව නිතර හැදෙන මීමැස්මොර / ෆිට් රෝගය) තිබූ බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තහවුරු කර තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10136) Had a health professional diagnosed and confirmed that the deceased person had epilepsy (long-standing frequently occurring fits / seizure disease)?`
- **Clinical / Verbal Autopsy Rationale:** Missing deceased referent + chronic epilepsy vs acute convulsions ambiguity: omits `'මියගිය පුද්ගලයාට'` ('whether the deceased was diagnosed...') AND glosses chronic `'අපස්මාරය'` as `'(වලිප්පුව)'` — `'වලිප්පුව'` is used across `Id10220/222/275/276/323/399` for a single acute febrile/neonatal/eclamptic fit! Clarify chronic epilepsy as `'මියගිය පුද්ගලයාට අපස්මාරය (දිගුකාලීනව නිතර හැදෙන මීමැස්මොර / ෆිට් රෝගය) තිබූ බවට...'`. (BT note: වලිප්පුව in parentheses can mean general convulsions/fits; omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M263. `question / Id10136 / guidance_hint`
- **Item:** `question / Id10136 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was diagnosed to have epilepsy by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for epilepsy. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe. You may have to demonstrate an episode of epilepsy.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට අපස්මාරය (වලිප්පුව) තිබූ බවට වෛද්‍යවරයකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් තහවුරු කර තිබුණේදැයි අසන්න. අප මෙහිදී අසන්නේ අවසන් අසනීපය පැවති කාලයේදී වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයකු විසින් තහවුරු කරන ලද රෝග තත්ත්වය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. අපස්මාරය සඳහා භාවිත වන ප්‍රදේශයේ ව්‍යවහාරික වචනයක් තිබිය හැක. එවැන්නක් ඇත්නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට වග බලා ගෙන, තොරතුරු විමසීමට එම වචනය භාවිත කරන්න. අපස්මාරය හෝ වලිප්පුව හැදෙන ආකාරය ඔබට රඟපා පෙන්වීමට සිදුවිය හැක.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether it had been confirmed by a physician (doctor) or other health worker that the deceased person had epilepsy (convulsions/fits). Remind the respondent that what we are asking here is about a medical condition confirmed by a physician (doctor), health worker, or other health professional during the period of the final illness. There may be a colloquial local word used for epilepsy. If there is such a one, make sure it is mentioned in the translated questionnaire and use that word to ask for information. You may have to act out/demonstrate how epilepsy or fits occur.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට කවදා හෝ අපස්මාරය (දිගුකාලීනව නිතර හැදෙන මීමැස්මොර / ෆිට් රෝගය) තිබූ බවට වෛද්‍යවරයකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් තහවුරු කර තිබුණේදැයි අසන්න. අප මෙහිදී අසන්නේ අවසන් අසනීපය පැවති කාලයේදී හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයකු විසින් තහවුරු කරන ලද රෝග තත්ත්වය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. අපස්මාරය සඳහා භාවිත වන ප්‍රදේශයේ ව්‍යවහාරික වචනයක් තිබිය හැක. එවැන්නක් ඇත්නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට වග බලා ගෙන, තොරතුරු විමසීමට එම වචනය භාවිත කරන්න. අපස්මාර රෝගයේදී ඇතිවන ගැස්ම හටගන්නා ආකාරය ඔබට රඟපා පෙන්වීමට සිදුවිය හැක.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a doctor or other health worker had ever confirmed that the deceased person had epilepsy (long-standing frequently occurring fits / seizure disease). Remind the respondent that here we are asking about a disease condition confirmed by a doctor, a health worker, or another health professional during the final illness or earlier. There may be a colloquial local word used for epilepsy. If there is one, make sure it is noted in the translated questionnaire, and use that word to probe for information. You may have to act out how the convulsions occurring in epilepsy happen.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). Sentence 1 also omits `'ever'` (`'කවදා හෝ'`). Also clarify `'අපස්මාරය'` as chronic recurring epilepsy rather than generic `'වලිප්පුව'` (acute fit). (BT note: Sentence 1 omits 'ever', and sentence 2 restricts to 'during the period of the final illness' (omits 'or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M264. `question / Id10137 / label`
- **Item:** `question / Id10137 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10137) Was there any diagnosis by a health professional of cancer?`
- **Previous Text:** `(Id10137) පිළිකාව තිබූ බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තහවුරු කර තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10137) Had cancer been identified and confirmed by a health professional?`
- **Corrected Text:** `(Id10137) මියගිය පුද්ගලයාට පිළිකාව තිබූ බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තහවුරු කර තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10137) Had a health professional diagnosed and confirmed that the deceased person had cancer?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'` / `'ඔහුට/ඇයට'`) on cancer diagnosis question. (BT note: Omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M265. `question / Id10137 / guidance_hint`
- **Item:** `question / Id10137 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was ever diagnosed to have cancer by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for cancer. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට පිළිකාව වැළඳී තිබූ බවට කවදා හෝ වෛද්‍යවරයකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් තහවුරු කර තිබුණේදැයි අසන්න. අප මෙහිදී අසන්නේ අවසන් අසනීපය පැවති කාලයේදී වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයකු විසින් තහවුරු කරන ලද රෝග තත්ත්වය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. පිළිකාව සඳහා භාවිත වන ප්‍රදේශයේ ව්‍යවහාරික වචනයක් තිබිය හැක. එවැන්නක් ඇත්නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට වග බලා ගෙන, තොරතුරු විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether it had ever been confirmed by a physician (doctor) or other health worker that the deceased person had cancer. Remind the respondent that what we are asking here is about a medical condition confirmed by a physician (doctor), health worker, or other health professional during the period of the final illness. There may be a colloquial local word used for cancer. If there is such a one, make sure it is mentioned in the translated questionnaire and use that word to ask for information.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට පිළිකාව වැළඳී තිබූ බවට කවදා හෝ වෛද්‍යවරයකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් තහවුරු කර තිබුණේදැයි අසන්න. අප මෙහිදී අසන්නේ අවසන් අසනීපය පැවති කාලයේදී හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයකු විසින් තහවුරු කරන ලද රෝග තත්ත්වය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. පිළිකාව සඳහා භාවිත වන ප්‍රදේශයේ ව්‍යවහාරික වචනයක් තිබිය හැක. එවැන්නක් ඇත්නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට වග බලා ගෙන, තොරතුරු විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a doctor or other health worker had ever confirmed that the deceased person had cancer. Remind the respondent that here we are asking about a disease condition confirmed by a doctor, a health worker, or another health professional during the final illness or earlier. There may be a colloquial local word used for cancer. If there is one, make sure it is noted in the translated questionnaire, and use that word to probe for information.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). (BT note: Reminder restricts to 'during the period of the final illness' (omits 'or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M266. `question / Id10138 / label`
- **Item:** `question / Id10138 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10138) Was there any diagnosis by a health professional of Chronic Obstructive Pulmonary Disease (COPD)?`
- **Previous Text:** `(Id10138) නිදන්ගත ශ්වසන අවහිරතා රෝගය (COPD / කල් පවතින පෙනහළු රෝගය) ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10138) Had chronic obstructive respiratory disease (COPD / long-standing lung disease) been identified by a health professional?`
- **Corrected Text:** `(Id10138) මියගිය පුද්ගලයාට නිදන්ගත ශ්වසන අවහිරතා රෝගය (කල් පවතින පෙනහළු රෝගය / සී.ඕ.පී.ඩී.) ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10138) Had a health professional diagnosed the deceased person as having chronic obstructive pulmonary disease (long-standing lung disease / COPD)?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'`) + retains raw Latin `'COPD'` inside parentheses. (BT note: Raw Latin 'COPD' retained; omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M267. `question / Id10138 / guidance_hint`
- **Item:** `question / Id10138 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was diagnosed to have COPD by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. Persons with COPD have frequent spells of breathlessness along with bouts of cough and sputum, often requiring medical attention for relief and treatment.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට නිදන්ගත ශ්වසන අවහිරතා රෝගය (COPD / කල් පවතින පෙනහළු අසනීපය) ඇති බවට වෛද්‍යවරයෙකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයෙකු විසින් හඳුනාගෙන තිබුණේදැයි විමසන්න. අප අසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. COPD රෝගය ඇති අයට කැස්ස සහ සෙම සමඟ නිතර හුස්ම ගැනීමේ අපහසුතා ඇති වන අතර, සහනය සහ ප්‍රතිකාර සඳහා බොහෝ විට වෛද්‍ය උපකාර අවශ්‍ය වේ.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether the deceased person had been identified by a physician (doctor) or other health worker as having chronic obstructive pulmonary disease (COPD / chronic lung illness). Remind the respondent that we are asking about a diagnosis made by a physician (doctor), health worker, or other health professional during the final illness. Those with COPD frequently experience breathing difficulties along with cough and phlegm, and often require medical help for relief and treatment.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට කවදා හෝ නිදන්ගත ශ්වසන අවහිරතා රෝගය (කල් පවතින පෙනහළු අසනීපය / සී.ඕ.පී.ඩී.) ඇති බවට වෛද්‍යවරයෙකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයෙකු විසින් හඳුනාගෙන තිබුණේදැයි විමසන්න. අප අසන්නේ අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. නිදන්ගත ශ්වසන අවහිරතා රෝගය ඇති අයට කැස්ස සහ සෙම සමඟ නිතර හුස්ම ගැනීමේ අපහසුතා ඇති වන අතර, සහනය සහ ප්‍රතිකාර සඳහා බොහෝ විට වෛද්‍ය උපකාර අවශ්‍ය වේ.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a doctor or other health worker had ever diagnosed the deceased person as having chronic obstructive pulmonary disease (long-standing lung illness / COPD). Remind the respondent that we are asking about a diagnosis made by a doctor, a health worker, or another health professional during the final illness or earlier. People with chronic obstructive pulmonary disease have frequent difficulty breathing with cough and phlegm, and often need medical help for relief and treatment.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). Sentence 1 also omits `'ever'` (`'කවදා හෝ'`). Also remove/transliterate raw Latin disease token (`AIDS`/`COVID-19`/`COPD`/`sickle cell disease`). (BT note: Sentence 1 omits 'ever', sentence 2 restricts to 'during the final illness' (omits 'or earlier'); contains Latin 'COPD'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M268. `question / Id10139 / label`
- **Item:** `question / Id10139 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10139) Was there any diagnosis by a health professional of dementia?`
- **Previous Text:** `(Id10139) ඩිමෙන්ශියාව (මතකය අඩුවීමේ හෝ අමතකවීමේ රෝගී තත්ත්වය) ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10139) Had dementia (disease condition of memory loss or forgetfulness) been identified by a health professional?`
- **Corrected Text:** `(Id10139) මියගිය පුද්ගලයාට ඩිමෙන්ශියාව (මතකය අඩුවීමේ හෝ අමතකවීමේ රෝගී තත්ත්වය) ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10139) Had a health professional diagnosed the deceased person as having dementia (condition of reduced memory or forgetfulness)?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'` / `'ඔහුට/ඇයට'`) on dementia diagnosis question. (BT note: Omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M269. `question / Id10139 / guidance_hint`
- **Item:** `question / Id10139 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was ever diagnosed to have dementia by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for dementia. This is a condition where the person becomes more forgetful usually this happens for old people. If there is a local term, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට ඩිමෙන්ශියාව (මතකය අඩුවීමේ හෝ අමතකවීමේ රෝගී තත්ත්වය) ඇති බවට වෛද්‍යවරයෙකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයෙකු විසින් කවදා හෝ හඳුනාගෙන තිබුණේදැයි විමසන්න. අප අසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. ඩිමෙන්ශියාව සඳහා භාවිත වන සාමාන්‍ය වචනය ඔබට සොයා ගැනීමට අවශ්‍ය විය හැක. මෙය පුද්ගලයෙකුට අමතක වීම වැඩි වන තත්ත්වයක් වන අතර සාමාන්‍යයෙන් මෙය වැඩිහිටි පුද්ගලයින්ට සිදු වේ. එවැනි සාමාන්‍ය වචනයක් තිබේ නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට වග බලා ගෙන, විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether the deceased person had ever been identified by a physician (doctor) or other health worker as having dementia (disease condition of memory decline or forgetfulness). Remind the respondent that we are asking about a diagnosis made by a physician (doctor), health worker, or other health professional during the final illness. You may need to find the common word used for dementia. This is a condition in which a person's forgetfulness increases and usually this happens to older people. If there is such a common word, make sure it is mentioned in the translated questionnaire and use that word to ask.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට ඩිමෙන්ශියාව (මතකය අඩුවීමේ හෝ අමතකවීමේ රෝගී තත්ත්වය) ඇති බවට වෛද්‍යවරයෙකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයෙකු විසින් කවදා හෝ හඳුනාගෙන තිබුණේදැයි විමසන්න. අප අසන්නේ අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. ඩිමෙන්ශියාව සඳහා භාවිත වන සාමාන්‍ය වචනය ඔබට සොයා ගැනීමට අවශ්‍ය විය හැක. මෙය පුද්ගලයෙකුට අමතක වීම වැඩි වන තත්ත්වයක් වන අතර සාමාන්‍යයෙන් මෙය වැඩිහිටි පුද්ගලයින්ට සිදු වේ. එවැනි සාමාන්‍ය වචනයක් තිබේ නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට වග බලා ගෙන, විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a doctor or other health worker had ever diagnosed the deceased person as having dementia (condition of reduced memory or forgetfulness). Remind the respondent that we are asking about a diagnosis made by a doctor, a health worker, or another health professional during the final illness or earlier. You may need to find out the common word used for dementia. This is a condition in which a person becomes increasingly forgetful and it usually happens to elderly people. If there is such a common word, make sure it is noted in the translated questionnaire, and use that word to probe.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). (BT note: Reminder restricts to 'during the final illness' (omits 'or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M270. `question / Id10140 / label`
- **Item:** `question / Id10140 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10140) Was there any diagnosis by a health professional of depression?`
- **Previous Text:** `(Id10140) විෂාදය (දැඩි මානසික අවපීඩනය / කලකිරීම) ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10140) Had depression (severe mental depression / discouragement) been identified by a health professional?`
- **Corrected Text:** `(Id10140) මියගිය පුද්ගලයාට විෂාදය (දැඩි මානසික අවපීඩනය / කලකිරීම) ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10140) Had a health professional diagnosed the deceased person as having depression (severe mental depression / discouragement)?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'` / `'ඔහුට/ඇයට'`) on depression diagnosis question. (BT note: Omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M271. `question / Id10140 / guidance_hint`
- **Item:** `question / Id10140 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was ever diagnosed to have depression by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for depression. This is a condition where the person becomes more withdrawn from the family and community, isolated, less communicative and unhappy. If there is a local term for depression, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට විෂාදය (දැඩි මානසික අවපීඩනය / කලකිරීම) ඇති බවට වෛද්‍යවරයෙකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයෙකු විසින් කවදා හෝ හඳුනාගෙන තිබුණේදැයි විමසන්න. අප අසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. විෂාදය සඳහා භාවිත වන සාමාන්‍ය වචනය ඔබට සොයා ගැනීමට අවශ්‍ය විය හැක. මෙය පුද්ගලයෙකු පවුලෙන් සහ සමාජයෙන් ඈත් වන, තනි වන, කතාබහ අඩු වන සහ අසතුටින් සිටින තත්ත්වයකි. විෂාදය සඳහා එවැනි සාමාන්‍ය වචනයක් තිබේ නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට වග බලා ගෙන, විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether the deceased person had ever been identified by a physician (doctor) or other health worker as having depression (severe mental depression / discouragement). Remind the respondent that we are asking about a diagnosis made by a physician (doctor), health worker, or other health professional during the final illness. You may need to find the common word used for depression. This is a condition where a person withdraws from family and society, becomes isolated, talks less, and is unhappy. If there is such a common word for depression, make sure it is mentioned in the translated questionnaire and use that word to ask.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට විෂාදය (දැඩි මානසික අවපීඩනය / කලකිරීම) ඇති බවට වෛද්‍යවරයෙකු (දොස්තර) හෝ වෙනත් සෞඛ්‍ය සේවකයෙකු විසින් කවදා හෝ හඳුනාගෙන තිබුණේදැයි විමසන්න. අප අසන්නේ අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. විෂාදය සඳහා භාවිත වන සාමාන්‍ය වචනය ඔබට සොයා ගැනීමට අවශ්‍ය විය හැක. මෙය පුද්ගලයෙකු පවුලෙන් සහ සමාජයෙන් ඈත් වන, තනි වන, කතාබහ අඩු වන සහ අසතුටින් සිටින තත්ත්වයකි. විෂාදය සඳහා එවැනි සාමාන්‍ය වචනයක් තිබේ නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියේ සඳහන් කර ඇති බවට වග බලා ගෙන, විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a doctor or other health worker had ever diagnosed the deceased person as having depression (severe mental depression / discouragement). Remind the respondent that we are asking about a diagnosis made by a doctor, a health worker, or another health professional during the final illness or earlier. You may need to find out the common word used for depression. This is a condition where a person withdraws from family and society, becomes isolated, talks less, and is unhappy. If there is such a common word for depression, make sure it is noted in the translated questionnaire, and use that word to probe.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). (BT note: Reminder restricts to 'during the final illness' (omits 'or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M272. `question / Id10141 / label`
- **Item:** `question / Id10141 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10141) Was there any diagnosis by a health professional of stroke?`
- **Previous Text:** `(Id10141) ආඝාතය (ස්ට්‍රෝක්) තත්ත්වයක් ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් රෝග විනිශ්චයක් කර තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10141) Had a stroke condition been diagnosed by a health professional?`
- **Corrected Text:** `(Id10141) මියගිය පුද්ගලයාට ආඝාතය (ස්ට්‍රෝක් / පැත්තක් පණ නැතිවීම) තත්ත්වයක් ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් රෝග විනිශ්චයක් කර තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10141) Had a health professional made a diagnosis that the deceased person had a stroke (paralysis of one side) condition?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'` / `'ඔහුට/ඇයට'`) on stroke diagnosis question. (BT note: Omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M273. `question / Id10141 / guidance_hint`
- **Item:** `question / Id10141 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was diagnosed to have a stroke by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for stroke. This is a condition where the person suddenly becomes unconscious and/or has paralysis of one side of the body. If there is a local term for stroke, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට ආඝාතය (ස්ට්‍රෝක්) තත්ත්වයක් ඇති බවට වෛද්‍යවරයකු හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් හඳුනාගෙන තිබුණේදැයි විමසන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චයක් පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. ආඝාතය (ස්ට්‍රෝක්) සඳහා ප්‍රදේශයේ භාවිත වන නමක් තිබිය හැකිය. මෙය පුද්ගලයෙකු එකවරම සිහිසුන් වන සහ/හෝ ශරීරයේ එක් පැත්තක අංශභාගය ඇතිවන තත්ත්වයකි. ආඝාතය (ස්ට්‍රෝක්) සඳහා ප්‍රදේශයේ භාවිත වන නමක් ඇත්නම්, පරිවර්තනය කරන ලද ප්‍රශ්නාවලියෙහි එය සඳහන් කර ඇති බවට වග බලා ගන්න, තවදුරටත් විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether the deceased person had been identified by a doctor or other health worker as having a stroke condition. Remind the respondent that we are asking about a diagnosis made by a physician (doctor), health worker, or other health professional during the final illness. There may be a locally used name for stroke. This is a condition in which a person suddenly loses consciousness and/or develops paralysis on one side of the body. If there is a locally used name for stroke, make sure it is mentioned in the translated questionnaire and use that word to probe further.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට කවදා හෝ ආඝාතය (ස්ට්‍රෝක්) තත්ත්වයක් ඇති බවට වෛද්‍යවරයකු හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් හඳුනාගෙන තිබුණේදැයි විමසන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චයක් පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. ආඝාතය (ස්ට්‍රෝක්) සඳහා ප්‍රදේශයේ භාවිත වන නමක් තිබිය හැකිය. මෙය පුද්ගලයෙකු එකවරම සිහිසුන් වන සහ/හෝ ශරීරයේ එක් පැත්තක අංශභාගය ඇතිවන තත්ත්වයකි. ආඝාතය (ස්ට්‍රෝක්) සඳහා ප්‍රදේශයේ භාවිත වන නමක් ඇත්නම්, පරිවර්තනය කරන ලද ප්‍රශ්නාවලියෙහි එය සඳහන් කර ඇති බවට වග බලා ගන්න, තවදුරටත් විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a doctor or other health worker had ever diagnosed the deceased person as having a stroke condition. Remind the respondent that we are asking about a diagnosis made by a doctor, a health worker, or another health professional during the final illness or earlier. There may be a locally used name for stroke. This is a condition in which a person suddenly loses consciousness and/or develops paralysis on one side of the body. If there is a locally used name for stroke, make sure it is noted in the translated questionnaire, and use that word to probe further.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). Sentence 1 also omits `'ever'` (`'කවදා හෝ'`). (BT note: Sentence 1 omits 'ever', sentence 2 restricts to 'during the final illness' (omits 'or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M274. `question / Id10142 / label`
- **Item:** `question / Id10142 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10142) Was there any diagnosis by a health professional of sickle cell disease?`
- **Previous Text:** `(Id10142) දෑකැති සෛල රෝගය (sickle cell disease) තිබූ බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් රෝග විනිශ්චයක් කර තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10142) Had sickle cell disease (sickle cell disease) been diagnosed by a health professional?`
- **Corrected Text:** `(Id10142) මියගිය පුද්ගලයාට දෑකැති සෛල රෝගය (රුධිරයේ සෛල ආබාධයක්) තිබූ බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් රෝග විනිශ්චයක් කර තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10142) Had a health professional made a diagnosis that the deceased person had sickle cell disease (a blood cell disorder)?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'`) + retains parenthetical raw Latin `'(sickle cell disease)'`. (BT note: Parenthetical raw Latin '(sickle cell disease)' retained; omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M275. `question / Id10142 / guidance_hint`
- **Item:** `question / Id10142 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was ever diagnosed to have sickle cell disease by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for sickle disease. This is a condition where the person has thinning of blood and becomes ill repeatedly and diagnosed by examining the blood. If there is a local term, ensure that it is mentioned in the translated questionnaire and use the local term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට කවදා හෝ දෑකැති සෛල රෝගය (sickle cell disease) තිබූ බවට වෛද්‍යවරයකු හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් හඳුනාගෙන තිබුණේදැයි විමසන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චයක් පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. දෑකැති සෛල රෝගය සඳහා ප්‍රදේශයේ භාවිත වන නමක් තිබිය හැකිය. මෙය පුද්ගලයෙකුගේ ලේ (රුධිරය) අඩු වී නැවත නැවතත් අසනීප වන, ලේ (රුධිරය) පරීක්ෂා කිරීමෙන් හඳුනාගන්නා තත්ත්වයකි. ප්‍රදේශයේ භාවිත වන නමක් ඇත්නම්, පරිවර්තනය කරන ලද ප්‍රශ්නාවලියෙහි එය සඳහන් කර ඇති බවට වග බලා ගන්න, තවදුරටත් විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether the deceased person had ever been identified by a doctor or other health worker as having sickle cell disease (sickle cell disease). Remind the respondent that we are asking about a diagnosis made by a physician (doctor), health worker, or other health professional during the final illness. There may be a locally used name for sickle cell disease. This is a condition identified by testing blood, in which a person's blood becomes low and they repeatedly fall ill. If there is a locally used name, make sure it is mentioned in the translated questionnaire and use that word to probe further.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට කවදා හෝ දෑකැති සෛල රෝගය (රුධිරයේ සෛල ආබාධයක්) තිබූ බවට වෛද්‍යවරයකු හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් හඳුනාගෙන තිබුණේදැයි විමසන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චයක් පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. දෑකැති සෛල රෝගය සඳහා ප්‍රදේශයේ භාවිත වන නමක් තිබිය හැකිය. මෙය පුද්ගලයෙකුගේ ලේ (රුධිරය) අඩු වී නැවත නැවතත් අසනීප වන, ලේ (රුධිරය) පරීක්ෂා කිරීමෙන් හඳුනාගන්නා තත්ත්වයකි. ප්‍රදේශයේ භාවිත වන නමක් ඇත්නම්, පරිවර්තනය කරන ලද ප්‍රශ්නාවලියෙහි එය සඳහන් කර ඇති බවට වග බලා ගන්න, තවදුරටත් විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a doctor or other health worker had ever diagnosed that the deceased person had sickle cell disease (a blood cell disorder). Remind the respondent that we are asking about a diagnosis made by a doctor, a health worker, or another health professional during the final illness or earlier. There may be a locally used name for sickle cell disease. This is a condition diagnosed by testing the blood, in which a person's blood decreases (becomes anaemic) and they repeatedly fall ill. If there is a locally used name, make sure it is noted in the translated questionnaire, and use that word to probe further.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). Also remove/transliterate raw Latin disease token (`AIDS`/`COVID-19`/`COPD`/`sickle cell disease`). (BT note: Contains parenthetical Latin '(sickle cell disease)'; reminder restricts to 'during the final illness' (omits 'or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M276. `question / Id10143 / label`
- **Item:** `question / Id10143 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10143) Was there any diagnosis by a health professional of kidney disease?`
- **Previous Text:** `(Id10143) වකුගඩු රෝගය තිබූ බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් රෝග විනිශ්චයක් කර තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10143) Had kidney disease been diagnosed by a health professional?`
- **Corrected Text:** `(Id10143) මියගිය පුද්ගලයාට වකුගඩු රෝගය තිබූ බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් රෝග විනිශ්චයක් කර තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10143) Had a health professional made a diagnosis that the deceased person had kidney disease?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'` / `'ඔහුට/ඇයට'`) on kidney-disease diagnosis question. (BT note: Omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M277. `question / Id10143 / guidance_hint`
- **Item:** `question / Id10143 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was diagnosed to have kidney disease by a physician or any other health worker recently or during the final illness. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for kidney disease. If there is one, ensure that it is mentioned in the translated questionnaire and use the local term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට මෑතකදී හෝ අවසාන අසනීපය අතරතුර වකුගඩු රෝගය තිබූ බවට වෛද්‍යවරයකු හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් හඳුනාගෙන තිබුණේදැයි විමසන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චයක් පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. වකුගඩු රෝගය සඳහා ප්‍රදේශයේ භාවිත වන නමක් තිබිය හැකිය. එවැන්නක් ඇත්නම්, පරිවර්තනය කරන ලද ප්‍රශ්නාවලියෙහි එය සඳහන් කර ඇති බවට වග බලා ගන්න, තවදුරටත් විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether the deceased person had been identified by a doctor or other health worker as having kidney disease recently or during the final illness. Remind the respondent that we are asking about a diagnosis made by a physician (doctor), health worker, or other health professional during the final illness. There may be a locally used name for kidney disease. If there is such a one, make sure it is mentioned in the translated questionnaire and use that word to probe further.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට කවදා හෝ (මෑතකදී හෝ අවසාන අසනීපය අතරතුර හෝ ඊට පෙර) වකුගඩු රෝගය තිබූ බවට වෛද්‍යවරයකු හෝ වෙනත් සෞඛ්‍ය සේවකයකු විසින් හඳුනාගෙන තිබුණේදැයි විමසන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කරන ලද රෝග විනිශ්චයක් පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. වකුගඩු රෝගය සඳහා ප්‍රදේශයේ භාවිත වන නමක් තිබිය හැකිය. එවැන්නක් ඇත්නම්, පරිවර්තනය කරන ලද ප්‍රශ්නාවලියෙහි එය සඳහන් කර ඇති බවට වග බලා ගන්න, තවදුරටත් විමසීමට එම වචනය භාවිත කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a doctor or other health worker had ever (recently or during the final illness or earlier) diagnosed that the deceased person had kidney disease. Remind the respondent that we are asking about a diagnosis made by a doctor, a health worker, or another health professional during the final illness or earlier. There may be a locally used name for kidney disease. If there is one, make sure it is noted in the translated questionnaire, and use that word to probe further.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). Sentence 1 also restricts diagnosis to `'මෑතකදී හෝ අවසාන අසනීපය අතරතුර'` ('recently or during the final illness'), excluding earlier lifetime diagnoses! (BT note: Both sentence 1 ('recently or during the final illness') and sentence 2 ('during the final illness') exclude earlier lifetime diagnosis ('ever / or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M278. `question / Id10144 / label`
- **Item:** `question / Id10144 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10144) Was there any diagnosis by a health professional of liver disease?`
- **Previous Text:** `(Id10144) සෞඛ්‍ය වෘත්තිකයෙකු විසින් අක්මාවේ රෝගයක් ඇති බවට හඳුනාගෙන තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10144) Had a liver disease been identified by a health professional?`
- **Corrected Text:** `(Id10144) මියගිය පුද්ගලයාට අක්මාවේ රෝගයක් ඇති බවට සෞඛ්‍ය වෘත්තිකයෙකු විසින් හඳුනාගෙන තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10144) Had a health professional diagnosed the deceased person as having a liver disease?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'මියගිය පුද්ගලයාට'` / `'ඔහුට/ඇයට'`) on liver-disease diagnosis question. (BT note: Omits explicit deceased referent and lifetime scope.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M279. `question / Id10144 / guidance_hint`
- **Item:** `question / Id10144 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was diagnosed to have liver disease by a physician or any other health worker recently or during the final illness. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for liver disease. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට මෑතකදී හෝ අවසාන අසනීපය අතරතුර වෛද්‍යවරයෙකු හෝ වෙනත් සෞඛ්‍ය සේවකයෙකු විසින් අක්මාවේ රෝගයක් ඇති බවට හඳුනාගෙන තිබුණේදැයි අසන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කළ රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. අක්මාවේ රෝගය සඳහා ප්‍රාදේශීය වචනයක් තිබිය හැක. එවැන්නක් තිබේ නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියෙහි සඳහන් කර ඇති බව සහතික කරගන්න, සහ වැඩිදුර විමසීමට එම ප්‍රාදේශීය වචනය භාවිතා කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask whether the deceased person had been identified by a doctor or other health worker as having a liver disease recently or during the final illness. Remind the respondent that we are asking about a diagnosis made by a physician (doctor), health worker, or other health professional during the final illness. There may be a local word for liver disease. If there is such a one, make sure it is mentioned in the translated questionnaire, and use that local word to probe further.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මියගිය පුද්ගලයාට කවදා හෝ (මෑතකදී හෝ අවසාන අසනීපය අතරතුර හෝ ඊට පෙර) වෛද්‍යවරයෙකු හෝ වෙනත් සෞඛ්‍ය සේවකයෙකු විසින් අක්මාවේ රෝගයක් ඇති බවට හඳුනාගෙන තිබුණේදැයි අසන්න. අප විමසන්නේ අවසාන අසනීපය අතරතුර හෝ ඊට පෙර වෛද්‍යවරයා (දොස්තර), සෞඛ්‍ය සේවකයෙකු හෝ වෙනත් සෞඛ්‍ය වෘත්තිකයෙකු විසින් කළ රෝග විනිශ්චය පිළිබඳව බව පිළිතුරු දෙන පුද්ගලයාට මතක් කරන්න. අක්මාවේ රෝගය සඳහා ප්‍රාදේශීය වචනයක් තිබිය හැක. එවැන්නක් තිබේ නම්, එය පරිවර්තනය කළ ප්‍රශ්නාවලියෙහි සඳහන් කර ඇති බව සහතික කරගන්න, සහ වැඩිදුර විමසීමට එම ප්‍රාදේශීය වචනය භාවිත කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask whether a doctor or other health worker had ever (recently or during the final illness or earlier) diagnosed the deceased person as having a liver disease. Remind the respondent that we are asking about a diagnosis made by a doctor, a health worker, or another health professional during the final illness or earlier. There may be a local word for liver disease. If there is one, ensure that it is noted in the translated questionnaire, and use that local word to probe further.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'අවසාන අසනීපය අතරතුර / පැවති කාලයේදී'` ('during the final illness ONLY'), omitting `'හෝ ඊට පෙර'` ('or earlier' / lifetime diagnosis history). Sentence 1 also restricts diagnosis to `'මෑතකදී හෝ අවසාන අසනීපය අතරතුර'` ('recently or during the final illness'), excluding earlier lifetime diagnoses! (BT note: Both sentence 1 ('recently or during the final illness') and sentence 2 ('during the final illness') exclude earlier lifetime diagnosis ('ever / or earlier').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M280. `question / Id10077 / guidance_hint`
- **Item:** `question / Id10077 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This is an opening question to check whether the death was associated with any injury or accident. If the response is “YES”, proceed with the following questions. These questions are generally straightforward and readily understood, with little potential for error in the response, except in the case of stigma or apprehension of involvement with police or other administration. Neonate: If the answer is "NO", then skip to Id10351. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. Children: If the answer is "NO", then skip to Id10408. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. Adult: If the answer is "NO", then skip to Id10120_unit. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions to Id10079.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මෙය මරණය කිසියම් තුවාලයක් හෝ හදිසි අනතුරක් හා සම්බන්ධ දැයි පරීක්ෂා කිරීම සඳහා වන ආරම්භක ප්‍රශ්නයකි. පිළිතුර “ඔව්” නම්, පහත ප්‍රශ්න සමඟ ඉදිරියට යන්න. සමාජ අපවාදය හෝ පොලිසිය හෝ වෙනත් පරිපාලනයක් සම්බන්ධ වේ යැයි ඇති බිය නිසා හැර, මෙම ප්‍රශ්න සාමාන්‍යයෙන් සරල සහ පහසුවෙන් තේරුම් ගත හැකි බැවින් පිළිතුරුවල වැරදි සිදුවීමේ සම්භාවිතාව ඉතා අඩුය. අලුත උපන් බිළිඳුන්: පිළිතුර "නැත" නම්, Id10351 වෙත මඟහැර යන්න. කෙසේ වෙතත්, පිළිතුර "නොදනී/ප්‍රතික්ෂේපයි" නම්, සම්මුඛ පරීක්ෂක තවදුරටත් විමසා බලා ඉන්පසු එන ප්‍රශ්න සමඟ ඉදිරියට යා යුතුය. ළමුන්: පිළිතුර "නැත" නම්, Id10408 වෙත මඟහැර යන්න. කෙසේ වෙතත්, පිළිතුර "නොදනී/ප්‍රතික්ෂේපයි" නම්, සම්මුඛ පරීක්ෂක තවදුරටත් විමසා බලා ඉන්පසු එන ප්‍රශ්න සමඟ ඉදිරියට යා යුතුය. වැඩිහිටියන්: පිළිතුර "නැත" නම්, Id10120_unit වෙත මඟහැර යන්න. කෙසේ වෙතත්, පිළිතුර "නොදනී/ප්‍රතික්ෂේපයි" නම්, සම්මුඛ පරීක්ෂක තවදුරටත් විමසා බලා Id10079 දක්වා ඇති ඊළඟ ප්‍රශ්න සමඟ ඉදිරියට යා යුතුය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This is an opening question to check whether the death is related to any injury or accident. If the answer is “Yes”, proceed forward with the questions below. Except for fear of social stigma or that police or another administration will become involved, because these questions are generally simple and easy to understand, the probability of errors occurring in the answers is very low. Newborn infants: If the answer is "No", skip to Id10351. However, if the answer is "Don't know/Refused", the interviewer must probe further and proceed forward with the subsequent questions. Children: If the answer is "No", skip to Id10408. However, if the answer is "Don't know/Refused", the interviewer must probe further and proceed forward with the subsequent questions. Adults: If the answer is "No", skip to Id10120_unit. However, if the answer is "Don't know/Refused", the interviewer must probe further and proceed forward with the next questions up to Id10079.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙය මරණය කිසියම් තුවාලයක් හෝ හදිසි අනතුරක් හා සම්බන්ධ දැයි පරීක්ෂා කිරීම සඳහා වන ආරම්භක ප්‍රශ්නයකි. පිළිතුර “ඔව්” නම්, පහත ප්‍රශ්න සමඟ ඉදිරියට යන්න. සමාජ අපවාදය හෝ පොලිසිය හෝ වෙනත් පරිපාලනයක් සම්බන්ධ වේ යැයි ඇති බිය නිසා හැර, මෙම ප්‍රශ්න සාමාන්‍යයෙන් සරල සහ පහසුවෙන් තේරුම් ගත හැකි බැවින් පිළිතුරුවල වැරදි සිදුවීමේ සම්භාවිතාව ඉතා අඩුය. අලුත උපන් බිළිඳුන්: පිළිතුර "නැත" නම්, Id10351 වෙත මඟහැර යන්න. කෙසේ වෙතත්, පිළිතුර "නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම්, සම්මුඛ පරීක්ෂක තවදුරටත් විමසා බලා ඉන්පසු එන ප්‍රශ්න සමඟ ඉදිරියට යා යුතුය. ළමුන්: පිළිතුර "නැත" නම්, Id10408 වෙත මඟහැර යන්න. කෙසේ වෙතත්, පිළිතුර "නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම්, සම්මුඛ පරීක්ෂක තවදුරටත් විමසා බලා ඉන්පසු එන ප්‍රශ්න සමඟ ඉදිරියට යා යුතුය. වැඩිහිටියන්: පිළිතුර "නැත" නම්, Id10120_unit වෙත මඟහැර යන්න. කෙසේ වෙතත්, පිළිතුර "නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම්, සම්මුඛ පරීක්ෂක තවදුරටත් විමසා බලා Id10079 සිට ඉදිරියට ඇති ප්‍රශ්න සමඟ ඉදිරියට යා යුතුය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This is an opening question to check whether the death is related to any injury or accident. If the answer is “Yes”, proceed with the following questions. Except due to social stigma or fear that the police or another administration might get involved, because these questions are generally simple and easy to understand, the likelihood of errors occurring in the answers is very low. Newborn infants: If the answer is "No", skip to Id10351. However, if the answer is "Don't know/Refused to answer", the interviewer must probe further and proceed with the subsequent questions. Children: If the answer is "No", skip to Id10408. However, if the answer is "Don't know/Refused to answer", the interviewer must probe further and proceed with the subsequent questions. Adults: If the answer is "No", skip to Id10120_unit. However, if the answer is "Don't know/Refused to answer", the interviewer must probe further and proceed with the questions from Id10079 onwards.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Skip-logic direction inversion on Adult `DK/Ref` branch: `'Id10079 දක්වා ඇති ඊළඟ ප්‍රශ්න සමඟ ඉදිරියට යා යුතුය'` says 'continue with the next questions UP TO Id10079' (whereas `Id10079` is the FIRST injury follow-up question — must be 'continue with the questions starting from Id10079 onward' `'Id10079 සිට ඉදිරියට ඇති ප්‍රශ්න සමඟ ඉදිරියට යා යුතුය'`). (BT note: CRITICAL SKIP DIRECTION DEFECT: 'Id10079 දක්වා ඇති ඊළඟ ප්‍රශ්න' literally means 'the next questions UP TO Id10079' instead of 'from Id10079 onward'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M281. `question / Id10077_a / hint`
- **Item:** `question / Id10077_a / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Establish whether the deceased died within 7 days or more of the accident or injury that led to death. This is important as it will determine the length of the VA interview. If within 7 days then the deceased likely died from the accident or injury and only maternal questions will be asked in addition to the injury section. If more than 7 days, the full VA interview will be conducted.
~~~
- **Previous Text:**
~~~text
මරණයට හේතු වූ හදිසි අනතුර හෝ තුවාලය සිදුවී දින 7ක් ඇතුළත හෝ ඊට වැඩි කාලයකදී මියගිය පුද්ගලයා මිය ගියේද යන්න තහවුරු කරගන්න. VA සම්මුඛ සාකච්ඡාවේ කාලසීමාව තීරණය වන බැවින් මෙය වැදගත් වේ. දින 7ක් ඇතුළත නම්, මියගිය පුද්ගලයා බොහෝ විට හදිසි අනතුර හෝ තුවාලය නිසා මිය ගොස් ඇති අතර තුවාල පිළිබඳ කොටසට අමතරව මාතෘ ප්‍රශ්න පමණක් අසනු ඇත. දින 7කට වඩා වැඩි නම්, සම්පූර්ණ VA සම්මුඛ සාකච්ඡාව පවත්වනු ඇත.
~~~
- **Blind Back-Translation (Before):**
~~~text
Confirm whether the deceased person died within 7 days or in a period of more than that after the accident or injury that caused death occurred. This is important because it determines the duration of the VA interview. If within 7 days, the deceased person has probably died due to the accident or injury and in addition to the injury section only maternal questions will be asked. If more than 7 days, the full VA interview will be conducted.
~~~
- **Corrected Text:**
~~~text
මරණයට හේතු වූ හදිසි අනතුර හෝ තුවාලය සිදුවී දින 7ක් ඇතුළත හෝ ඊට වැඩි කාලයකදී මියගිය පුද්ගලයා මිය ගියේද යන්න තහවුරු කරගන්න. වාචික විමසීමේ සම්මුඛ සාකච්ඡාවේ කාලසීමාව තීරණය වන බැවින් මෙය වැදගත් වේ. දින 7ක් ඇතුළත නම්, මියගිය පුද්ගලයා බොහෝ විට හදිසි අනතුර හෝ තුවාලය නිසා මිය ගොස් ඇති අතර තුවාල පිළිබඳ කොටසට අමතරව මාතෘ ප්‍රශ්න පමණක් අසනු ඇත. දින 7කට වඩා වැඩි නම්, සම්පූර්ණ වාචික විමසීමේ සම්මුඛ සාකච්ඡාව පවත්වනු ඇත.
~~~
- **Verified Back-Translation (After):**
~~~text
Confirm whether the deceased person died within 7 days or in a longer period after the accident or injury that caused the death occurred. This is important because it determines the duration of the verbal autopsy interview. If within 7 days, the deceased person most likely died due to the accident or injury, and in addition to the injury section only maternal questions will be asked. If more than 7 days, the full verbal autopsy interview will be conducted.
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains raw Latin `VA` twice.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M282. `question / Id10077_b / label`
- **Item:** `question / Id10077_b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10077_b) [Interviewer click "OK" to confirm the answer: She/died less than or equal to 7 days after the accident]`
- **Previous Text:** `(Id10077_b) [පිළිතුර තහවුරු කිරීමට සම්මුඛ පරීක්ෂක "OK" මත ක්ලික් කරන්න: හදිසි අනතුර සිදුවී දින 7ක් හෝ ඊට අඩු කාලයකදී ඔහු/ඇය මියගියේය]`
- **Blind Back-Translation (Before):** `(Id10077_b) [Interviewer click on "OK" to confirm the answer: He/she died within 7 days or less after the accident occurred]`
- **Corrected Text:** `(Id10077_b) [පිළිතුර තහවුරු කිරීමට සම්මුඛ පරීක්ෂක "හරි" මත ක්ලික් කරන්න: තුවාලය හෝ හදිසි අනතුර සිදුවී දින 7ක් හෝ ඊට අඩු කාලයකදී ඔහු/ඇය මියගියේය]`
- **Verified Back-Translation (After):** `(Id10077_b) [Interviewer click on "OK" to confirm the answer: He/she died in 7 days or less after the injury or accident occurred]`
- **Clinical / Verbal Autopsy Rationale:** Narrows `'injury or accident'` context to `'හදිසි අනතුර'` (omitting non-accidental injury `'තුවාලය හෝ හදිසි අනතුර'`) and retains raw English `'"OK"'`. (BT note: Raw Latin '"OK"' retained; says 'accident' (හදිසි අනතුර) omitting 'injury'.) VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M283. `question / Id10077_b / guidance_hint`
- **Item:** `question / Id10077_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Establish if the deceased died within 7 days or more of the accident or injury that led to death. This is important as it will determine the length of the VA interview. If within 7 days, then the deceased likely died from the accident or injury and only some maternal questions will be asked in addition to the injury section. If more than 7 days, the full VA interview will be conducted.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මරණයට හේතු වූ හදිසි අනතුර හෝ තුවාලය සිදුවී දින 7ක් ඇතුළත හෝ ඊට වැඩි කාලයකදී මියගිය පුද්ගලයා මියගියේදැයි තහවුරු කරගන්න. මෙය VA සම්මුඛ සාකච්ඡාවේ කාලසීමාව තීරණය කරන බැවින් වැදගත් වේ. දින 7ක් ඇතුළත නම්, මියගිය පුද්ගලයා මියගොස් ඇත්තේ එම හදිසි අනතුර හෝ තුවාලය නිසා විය හැකි අතර, තුවාල පිළිබඳ කොටසට අමතරව මාතෘ සෞඛ්‍යය පිළිබඳ ප්‍රශ්න කිහිපයක් පමණක් අසනු ඇත. දින 7කට වඩා වැඩි නම්, සම්පූර්ණ VA සම්මුඛ සාකච්ඡාව පවත්වනු ලැබේ.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Confirm whether the deceased person died within 7 days or in a longer period after the accident or injury that caused the death occurred. This is important because it determines the duration/length of the VA interview. If within 7 days, the deceased person likely died because of that accident or injury, and in addition to the injury section only a few questions on maternal health will be asked. If more than 7 days, the full VA interview is conducted.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට හේතු වූ හදිසි අනතුර හෝ තුවාලය සිදුවී දින 7ක් ඇතුළත හෝ ඊට වැඩි කාලයකදී මියගිය පුද්ගලයා මියගියේදැයි තහවුරු කරගන්න. මෙය වාචික විමසීමේ සම්මුඛ සාකච්ඡාවේ කාලසීමාව තීරණය කරන බැවින් වැදගත් වේ. දින 7ක් ඇතුළත නම්, මියගිය පුද්ගලයා මියගොස් ඇත්තේ එම හදිසි අනතුර හෝ තුවාලය නිසා විය හැකි අතර, තුවාල පිළිබඳ කොටසට අමතරව මාතෘ සෞඛ්‍යය පිළිබඳ ප්‍රශ්න කිහිපයක් පමණක් අසනු ඇත. දින 7කට වඩා වැඩි නම්, සම්පූර්ණ වාචික විමසීමේ සම්මුඛ සාකච්ඡාව පවත්වනු ලැබේ.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Confirm whether the deceased person died within 7 days or in a longer period after the accident or injury that caused the death occurred. This is important because it determines the duration of the verbal autopsy interview. If within 7 days, the deceased person may have died due to that accident or injury, and in addition to the injury section only a few questions on maternal health will be asked. If more than 7 days, the full verbal autopsy interview is conducted.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Sinhala text; transliterate or replace with natural Sinhala. VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M284. `question / Id10092 / label`
- **Item:** `question / Id10092 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10092) Was (s)he stabbed, cut or pierced?`
- **Previous Text:** `(Id10092) ඔහුට/ඇයට පිහියෙන් ඇනීමක්, කැපීමක් හෝ සිදුරු වීමක් සිදුවී තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10092) Had he/she suffered a stabbing with a knife, cutting, or piercing?`
- **Corrected Text:** `(Id10092) ඔහුට/ඇයට පිහියකින් හෝ තියුණු ආයුධයකින් ඇනීමක්, කැපීමක් හෝ සිදුරු වීමක් සිදුවී තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10092) Had he/she been stabbed, cut, or pierced with a knife or sharp weapon?`
- **Clinical / Verbal Autopsy Rationale:** Weapon over-specification: translates `'stabbed'` narrowly as `'පිහියෙන් ඇනීමක්'` ('stabbing with a knife'), excluding non-knife sharp/pointed weapons; broaden to `'පිහියකින් හෝ තියුණු ආයුධයකින් ඇනීමක්'`. (BT note: පිහියෙන් ඇනීමක් narrows stabbing specifically to stabbing with a knife.) VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M285. `question / id10120_unit / hint`
- **Item:** `question / id10120_unit / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Was s(h)e ill for less than 3 weeks (interviewer enter 14 days); or more that three weeks (interviewer to enter 1 month) before death?
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ විමසන්න: ඔහු/ඇය මරණයට පෙර සති 3කට වඩා අඩු කාලයක් (සම්මුඛ පරීක්ෂක දින 14ක් ලෙස ඇතුළත් කරන්න); නැතහොත් සති තුනකට වඩා වැඩි කාලයක් (සම්මුඛ පරීක්ෂක මාස 1ක් ලෙස ඇතුළත් කරන්න) අසනීපයෙන් සිටියාද?
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent cannot answer, ask like this: Was he/she ill before death for less than 3 weeks (interviewer enter as 14 days); or for more than three weeks (interviewer enter as 1 month)?
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ විමසන්න: ඔහු/ඇය මරණයට පෙර සති 3කට වඩා අඩු කාලයක් (සම්මුඛ පරීක්ෂක දින 14ක් ලෙස ඇතුළත් කරන්න); නැතහොත් අවම වශයෙන් සති 3ක් (සති 3ක් හෝ ඊට වැඩි කාලයක්) (සම්මුඛ පරීක්ෂක මාස 1ක් ලෙස ඇතුළත් කරන්න) අසනීපයෙන් සිටියාද?
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent is unable to answer, ask as follows: was he/she ill before death for less than 3 weeks (interviewer enter as 14 days); or for at least 3 weeks (3 weeks or more) (interviewer enter as 1 month)?
~~~
- **Clinical / Verbal Autopsy Rationale:** Fallback threshold boundary gap at exact 3 weeks: `'සති 3කට වඩා අඩු කාලයක්'` (`< 3 weeks`) vs `'සති තුනකට වඩා වැඩි කාලයක්'` (`> 3 weeks`) leaves exact `'3 weeks'` unmapped; second branch must be `'අවම වශයෙන් සති 3ක් (සති 3ක් හෝ ඊට වැඩි කාලයක්)'`. (BT note: 'සති 3කට වඩා අඩු' vs 'සති තුනකට වඩා වැඩි' omits exact 3 weeks.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M286. `question / id10120_unit / guidance_hint`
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
<span style="color:blue">පිළිතුර අනුව වඩාත් ගැලපෙන ඒකකය තෝරන්න – දින, මාස, හෝ අවුරුදු. පැය 24කට වඩා අඩු නම්, දින තෝරා “0” ඇතුළත් කරන්න. පිළිතුර දින 30කට වඩා වැඩි නම්, මාස හෝ අවුරුදු වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලන්න. පිළිතුර මාස 11කට වඩා වැඩි නම්, අවුරුදු වලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලන්න. වලංගු පිළිතුරක් විය යුත්තේ දරුවා මිය යන විට වයසට වඩා අඩු අගයකි. පිළිතුරු දෙන පුද්ගලයාට අසනීපයේ කාලසීමාව හරියටම මතක නැතිනම්, විමසා බලා වෛද්‍යමය වශයෙන් වැදගත් වන පරිදි සටහන් කරන්න:</span>
<span style="color:blue">● මියගිය පුද්ගලයා සති 3කට වඩා අඩු කාලයක් අසනීපයෙන් සිටියේ නම් - සම්මුඛ පරීක්ෂක දින 14ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● මියගිය පුද්ගලයා සති 3කට වඩා වැඩි කාලයක් අසනීපයෙන් සිටියේ නම් - සම්මුඛ පරීක්ෂක මාස 1ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the most suitable unit according to the answer – days, months, or years. If less than 24 hours, select days and enter “0”. If the answer is more than 30 days, ask the respondent to state in months or years. If the answer is more than 11 months, ask the respondent to state in years. A valid answer must be a value less than the child's age at the time of dying. If the respondent does not remember the exact duration of the illness, probe and record as medically important:</span>
<span style="color:blue">● If the deceased person was ill for less than 3 weeks - the interviewer should enter as 14 days;</span>
<span style="color:blue">● If the deceased person was ill for more than 3 weeks - the interviewer should enter as 1 month.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">පිළිතුර අනුව වඩාත් ගැලපෙන ඒකකය තෝරන්න – දින, මාස, හෝ අවුරුදු. පැය 24කට වඩා අඩු නම්, දින තෝරා “0” ඇතුළත් කරන්න. පිළිතුර දින 30කට වඩා වැඩි නම්, මාස හෝ අවුරුදුවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලන්න. පිළිතුර මාස 11කට වඩා වැඩි නම්, අවුරුදුවලින් පවසන ලෙස පිළිතුරු දෙන පුද්ගලයාගෙන් ඉල්ලන්න. වලංගු පිළිතුරක් විය යුත්තේ දරුවා මිය යන විට වයසට වඩා අඩු අගයකි. පිළිතුරු දෙන පුද්ගලයාට අසනීපයේ කාලසීමාව හරියටම මතක නැතිනම්, විමසා බලා වෛද්‍යමය වශයෙන් වැදගත් වන පරිදි සටහන් කරන්න:</span>
<span style="color:blue">● මියගිය පුද්ගලයා සති 3කට වඩා අඩු කාලයක් අසනීපයෙන් සිටියේ නම් - සම්මුඛ පරීක්ෂක දින 14ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● මියගිය පුද්ගලයා අවම වශයෙන් සති 3ක් (සති 3ක් හෝ ඊට වැඩි කාලයක්) අසනීපයෙන් සිටියේ නම් - සම්මුඛ පරීක්ෂක මාස 1ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the most suitable unit according to the answer – days, months, or years. If less than 24 hours, select days and enter “0”. If the answer is more than 30 days, ask the respondent to state it in months or years. If the answer is more than 11 months, ask the respondent to state it in years. A valid answer must be a value less than the child's age at the time of death. If the respondent does not remember the exact duration of the illness, probe and record according to what is medically important:</span>
<span style="color:blue">● If the deceased person was ill for less than 3 weeks - the interviewer should enter 14 days;</span>
<span style="color:blue">● If the deceased person was ill for at least 3 weeks (3 weeks or more) - the interviewer should enter 1 month.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Fallback threshold boundary gap at exact 3 weeks: `'සති 3කට වඩා අඩු කාලයක්'` (`< 3 weeks`) vs `'සති 3කට වඩා වැඩි කාලයක්'` (`> 3 weeks`) omits exact 3 weeks; use `'අවම වශයෙන් සති 3ක් (සති 3ක් හෝ ඊට වැඩි කාලයක්)'`. VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M287. `question / Id10148_units / hint`
- **Item:** `question / Id10148_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the fever last less than 1 week (interviewer to enter 6 days); less than two weeks (interviewer to enter 13 days); or more than 2 weeks( interviewer to enter 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ අසන්න: උණ සතියකට වඩා අඩු කාලයක් (සම්මුඛ පරීක්ෂක දින 6ක් ලෙස ඇතුළත් කළ යුතුය); සති දෙකකට වඩා අඩු කාලයක් (සම්මුඛ පරීක්ෂක දින 13ක් ලෙස ඇතුළත් කළ යුතුය); හෝ සති 2කට වඩා වැඩි කාලයක් (සම්මුඛ පරීක්ෂක දින 15ක් ලෙස ඇතුළත් කළ යුතුය) පැවතුණාද? 1 ඒකකයක් පමණක් ඇතුළත් කරන්න: දින 0-30 හෝ මාස 1-60. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent cannot answer, ask like this: Did the fever last less than a week (interviewer should enter as 6 days); less than two weeks (interviewer should enter as 13 days); or more than 2 weeks (interviewer should enter as 15 days)? Enter only 1 unit: 0-30 days or 1-60 months. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ අසන්න: උණ සතියකට වඩා අඩු කාලයක් (සම්මුඛ පරීක්ෂක දින 6ක් ලෙස ඇතුළත් කළ යුතුය); සති 1 සිට සති 2කට අඩු කාලයක් (සම්මුඛ පරීක්ෂක දින 13ක් ලෙස ඇතුළත් කළ යුතුය); හෝ සති 2ක් හෝ ඊට වැඩි කාලයක් (සම්මුඛ පරීක්ෂක දින 15ක් ලෙස ඇතුළත් කළ යුතුය) පැවතුණාද? එක් ඒකකයක් පමණක් ඇතුළත් කරන්න: දින 0-30 හෝ මාස 1-60. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent is unable to answer, ask as follows: Did the fever last for less than a week (interviewer should enter 6 days); from 1 week to less than 2 weeks (interviewer should enter 13 days); or 2 weeks or more (interviewer should enter 15 days)? Enter one unit only: 0-30 days or 1-60 months. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Overlapping `< 2 weeks` bucket + boundary gap at exact `2 weeks`: `'සතියකට වඩා අඩු කාලයක්'` (`< 1 week`), `'සති දෙකකට වඩා අඩු කාලයක්'` (overlaps `< 1 week`), `'හෝ සති 2කට වඩා වැඩි කාලයක්'` (`> 2 weeks`, omitting exact `2 weeks`). Clarify second branch as `'සති 1 සිට සති 2කට අඩු කාලයක්'` and third branch as `'සති 2ක් හෝ ඊට වැඩි කාලයක්'`. (BT note: 'සති දෙකකට වඩා අඩු' vs 'සති 2කට වඩා වැඩි' omits exact 2 weeks.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M288. `question / Id10158 / label`
- **Item:** `question / Id10158 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10158) Did (s)he make a whooping sound when coughing?`
- **Previous Text:** `(Id10158) ඔහුට/ඇයට කහින විට හූප් (whooping) ශබ්දයක් වැනි උස් හඬක් පිටවුණාද?`
- **Blind Back-Translation (Before):** `(Id10158) When he/she coughed, did a high-pitched sound like a whoop (whooping) sound come out?`
- **Corrected Text:** `(Id10158) ඔහුට/ඇයට කහින විට හූප් ශබ්දයක් වැනි උස් හඬක් පිටවුණාද?`
- **Verified Back-Translation (After):** `(Id10158) Did he/she make a high-pitched sound like a 'whoop' sound when coughing?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `whooping` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(whooping)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M289. `question / Id10158 / guidance_hint`
- **Item:** `question / Id10158 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">In some instances, the child may make a loud whooping sound while breathing in before a bout of coughing. This is a characteristic sound which may be recalled by the respondent, particularly when the cough was termed to be severe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">සමහර අවස්ථාවලදී, කැස්ස ඇතිවීමට පෙර දරුවා හුස්ම ගැනීමේදී හූප් (whooping) ශබ්දයක් වැනි උස් හඬක් නිකුත් කළ හැක. මෙය විශේෂිත ශබ්දයක් වන අතර, විශේෂයෙන් කැස්ස බරපතල යැයි පැවසූ විට, එය පිළිතුරු දෙන පුද්ගලයාට මතක තිබිය හැක.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">In some instances, before coughing occurs the child may emit a loud/high-pitched sound like a whoop (whooping) sound when breathing. This is a distinctive sound, and especially when the cough was said to be severe, the respondent may remember it.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">සමහර අවස්ථාවලදී, කැස්ස ඇතිවීමට පෙර දරුවා හුස්ම ගැනීමේදී හූප් ශබ්දයක් වැනි උස් හඬක් නිකුත් කළ හැක. මෙය විශේෂිත ශබ්දයක් වන අතර, විශේෂයෙන් කැස්ස බරපතල යැයි පැවසූ විට, එය පිළිතුරු දෙන පුද්ගලයාට මතක තිබිය හැක.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">In some cases, when breathing in before coughing, the child may make a high-pitched sound like a 'whoop' sound. This is a distinctive sound, and especially when the cough was said to be severe, the respondent may remember it.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `whooping` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(whooping)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M290. `question / Id10161 / label`
- **Item:** `question / Id10161 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10161) Calculated number of Days with illness`
- **Previous Text:** `(Id10161) අසනීපය පැවති ගණනය කළ දින ගණන`
- **Blind Back-Translation (Before):** `(Id10161) Calculated number of days the illness lasted`
- **Corrected Text:** `(Id10161) හුස්ම ගැනීමේ අපහසුතාව පැවති ගණනය කළ දින ගණන`
- **Verified Back-Translation (After):** `(Id10161) Calculated number of days difficulty breathing lasted`
- **Clinical / Verbal Autopsy Rationale:** Wrong clinical concept on calculated difficulty-breathing duration: translates `'(Id10161) Calculated days of difficulty breathing'` (WHO typo `'illness'` in source) as `'(Id10161) අසනීපය පැවති ගණනය කළ දින ගණන'` ('Calculated days of illness') instead of difficulty breathing (`'හුස්ම ගැනීමේ අපහසුතාව පැවති ගණනය කළ දින ගණන'`). (BT note: Says 'illness' (අසනීපය) rather than difficulty breathing.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M291. `question / Id10171 / guidance_hint`
- **Item:** `question / Id10171 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">In advanced stages of heart failure, or COPD, breathlessness even occurs when lying flat, and often interferes with sleep. In many instances, the person sleeps in a propped up position with several pillows to support the back and neck. Ask whether the deceased was breathless while lying flat during the final illness, and record the response.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">හදවත අකර්මණ්‍ය වීමේ හෝ COPD (නිදන්ගත පෙනහළු රෝගය) උත්සන්න වූ අවස්ථාවලදී, උඩුබැලි අතට වැතිර සිටින විට පවා හුස්ම ගැනීමේ අපහසුව ඇති වන අතර, බොහෝ විට නින්දට බාධා ඇති වේ. බොහෝ අවස්ථාවලදී, එම පුද්ගලයා පිටුපසට සහ බෙල්ලට ආධාරකයක් ලෙස කොට්ට කිහිපයක් තබා තරමක් කෙළින් වී නිදා ගනී. අවසාන අසනීපය අතරතුර මියගිය පුද්ගලයා උඩුබැලි අතට වැතිර සිටින විට හුස්ම ගැනීමේ අපහසුවක් තිබුණේදැයි අසා පිළිතුර සටහන් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">In exacerbated cases of heart failure or COPD (chronic lung disease), difficulty breathing occurs even when lying flat on the back, and sleep is often disturbed. In many cases, that person sleeps somewhat propped upright by placing several pillows to support the back and neck. Ask and record the answer as to whether the deceased person had difficulty breathing while lying flat on the back during the final illness.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">හදවත අකර්මණ්‍ය වීමේ හෝ නිදන්ගත ශ්වසන අවහිරතා රෝගයේ (කල් පවතින පෙනහළු රෝගය) උත්සන්න වූ අවස්ථාවලදී, උඩුබැලි අතට වැතිර සිටින විට පවා හුස්ම ගැනීමේ අපහසුව ඇති වන අතර, බොහෝ විට නින්දට බාධා ඇති වේ. බොහෝ අවස්ථාවලදී, එම පුද්ගලයා පිටුපසට සහ බෙල්ලට ආධාරකයක් ලෙස කොට්ට කිහිපයක් තබා තරමක් කෙළින් වී නිදා ගනී. අවසාන අසනීපය අතරතුර මියගිය පුද්ගලයා උඩුබැලි අතට වැතිර සිටින විට හුස්ම ගැනීමේ අපහසුවක් තිබුණේදැයි අසා පිළිතුර සටහන් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">In advanced stages of heart failure or chronic obstructive pulmonary disease (long-standing lung disease), difficulty breathing occurs even when lying flat on the back, often disturbing sleep. In many cases, the person sleeps somewhat upright using several pillows to support the back and neck. Ask whether the deceased person had difficulty breathing while lying flat on their back during the final illness and record the answer.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COPD` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains Latin 'COPD'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M292. `question / Id10167_units / hint`
- **Item:** `question / Id10167_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the difficulty breathing last for less than 2 weeks (interviewer to enter 13 days), or for at least 2 weeks (interviewer to enter 15 days)?
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ මතක් කරන්න: හුස්ම ගැනීමේ අපහසුව සති 2කට වඩා අඩු කාලයක් පැවතුණාද (සම්මුඛ පරීක්ෂක විසින් දින 13ක් ලෙස ඇතුළත් කළ යුතුය), නැතහොත් අවම වශයෙන් සති 2ක් පැවතුණාද (සම්මුඛ පරීක්ෂක විසින් දින 15ක් ලෙස ඇතුළත් කළ යුතුය)?
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent cannot answer, prompt like this: Did the difficulty breathing last less than 2 weeks (interviewer should enter as 13 days), or did it last at least 2 weeks (interviewer should enter as 15 days)?
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ මතක් කරන්න: වේගයෙන් හුස්ම ගැනීම සති 2කට වඩා අඩු කාලයක් පැවතුණාද (සම්මුඛ පරීක්ෂක විසින් දින 13ක් ලෙස ඇතුළත් කළ යුතුය), නැතහොත් අවම වශයෙන් සති 2ක් පැවතුණාද (සම්මුඛ පරීක්ෂක විසින් දින 15ක් ලෙස ඇතුළත් කළ යුතුය)?
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent is unable to answer, prompt as follows: Did the fast breathing last for less than 2 weeks (the interviewer should enter 13 days), or did it last for at least 2 weeks (the interviewer should enter 15 days)?
~~~
- **Clinical / Verbal Autopsy Rationale:** Wrong symptom in fallback prompt: `Id10167_units` asks how long *fast breathing* (`'වේගයෙන් හුස්ම ගැනීම'`) lasted, whereas the hint asks `'හුස්ම ගැනීමේ අපහසුව'` (*difficulty breathing*). Align to `'වේගයෙන් හුස්ම ගැනීම'`. (BT note: SYMPTOM MISMATCH: question is about 'වේගයෙන් හුස්ම ගැනීම' ('fast breathing'), whereas the hint asks about 'හුස්ම ගැනීමේ අපහසුව' ('difficulty breathing')!) VA impact: Purges legacy-font mojibake, separates acute fits from chronic epilepsy, restores exact symptom labels, and distinguishes MCCOD from civil registration.

### M293. `question / Id10167_units / guidance_hint`
- **Item:** `question / Id10167_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Usually the duration of fast breathing in the case of pneumonia will be similar to the duration of the final illness. If the respondent reports a longer duration of fast breathing 2022 WHO VA questionnaire for the death of a child aged under 4 weeks to 11 years than final illness clarify that you are asking about the fast breathing during the final illness. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 60 months. If the response given was greater than 60 months, confirm the response, and enter "60". If the respondent can’t recall exactly the duration of the fast breathing, prompt and record according to what is medically relevant to capture. If the fast breathing lasted:</span>
<span style="color:blue">● less than 2 weeks - interviewer to enter 13 days;</span>
<span style="color:blue">● at least weeks – interviewer to enter 15 days.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">නියුමෝනියාව ඇති අවස්ථාවකදී වේගයෙන් හුස්ම ගැනීමේ කාලසීමාව සාමාන්‍යයෙන් අවසාන අසනීපයේ කාලසීමාවට සමාන වේ. සති 4ට අඩු සිට අවුරුදු 11 දක්වා දරුවෙකුගේ මරණය සඳහා වන 2022 WHO VA ප්‍රශ්නාවලියේදී පිළිතුරු දෙන පුද්ගලයා අවසාන අසනීපයට වඩා දිගු කාලයක් වේගයෙන් හුස්ම ගත් බව පැවසුවහොත්, ඔබ විමසන්නේ අවසාන අසනීපය අතරතුර වේගයෙන් හුස්ම ගැනීම ගැන බව පැහැදිලි කරන්න. පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න - දින හෝ මාස. වලංගු පිළිතුරක් දින 0–30 හෝ මාස 1–60 අතර වේ. දින 1කට හෝ පැය 24කට වඩා අඩු කාලයක් සඳහා, දින “0” ලෙස ඇතුළත් කරන්න. සති 1 = දින 7 ලෙස භාවිත කරන්න. විය හැකි පිළිතුරක් මාස 60කට අඩුය. ලබා දුන් පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන, "60" ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට වේගයෙන් හුස්ම ගැනීමේ කාලසීමාව නිවැරදිව මතක් කරගත නොහැකි නම්, මතක් කර දී වෛද්‍යමය වශයෙන් අදාළ වන පරිදි සටහන් කරන්න. වේගයෙන් හුස්ම ගැනීම පැවතියේ නම්:</span>
<span style="color:blue">● සති 2කට වඩා අඩු කාලයක් නම් - සම්මුඛ පරීක්ෂක විසින් දින 13ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● අවම වශයෙන් සති 2ක් නම් – සම්මුඛ පරීක්ෂක විසින් දින 15ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">In a case of pneumonia, the duration of fast breathing is usually equal to the duration of the final illness. In the 2022 WHO VA questionnaire for the death of a child from under 4 weeks to 11 years, if the respondent states that they breathed fast for a duration longer than the final illness, clarify that you are asking about fast breathing during the final illness. Select the most appropriate unit according to the answer - days or months. A valid answer is between 0–30 days or 1–60 months. For a duration less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely answer is less than 60 months. If the given answer is more than 60 months, confirm the answer and enter "60". If the respondent cannot accurately remember the duration of fast breathing, prompt and record as medically relevant. If fast breathing persisted:</span>
<span style="color:blue">● For less than 2 weeks - the interviewer should enter as 13 days;</span>
<span style="color:blue">● For at least 2 weeks – the interviewer should enter as 15 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">නියුමෝනියාව ඇති අවස්ථාවකදී වේගයෙන් හුස්ම ගැනීමේ කාලසීමාව සාමාන්‍යයෙන් අවසාන අසනීපයේ කාලසීමාවට සමාන වේ. සති 4 සිට අවුරුදු 11 දක්වා දරුවෙකුගේ මරණය සඳහා වන 2022 ලෝක සෞඛ්‍ය සංවිධානයේ වාචික විමසීම් ප්‍රශ්නාවලියේදී පිළිතුරු දෙන පුද්ගලයා අවසාන අසනීපයට වඩා දිගු කාලයක් වේගයෙන් හුස්ම ගත් බව පැවසුවහොත්, ඔබ විමසන්නේ අවසාන අසනීපය අතරතුර වේගයෙන් හුස්ම ගැනීම ගැන බව පැහැදිලි කරන්න. පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න - දින හෝ මාස. වලංගු පිළිතුරක් දින 0–30 හෝ මාස 1–60 අතර වේ. දින 1කට හෝ පැය 24කට වඩා අඩු කාලයක් සඳහා, දින “0” ලෙස ඇතුළත් කරන්න. සති 1 = දින 7 ලෙස භාවිත කරන්න. විය හැකි පිළිතුරක් මාස 60කට අඩුය. ලබා දුන් පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන, "60" ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට වේගයෙන් හුස්ම ගැනීමේ කාලසීමාව නිවැරදිව මතක් කරගත නොහැකි නම්, මතක් කර දී වෛද්‍යමය වශයෙන් අදාළ වන පරිදි සටහන් කරන්න. වේගයෙන් හුස්ම ගැනීම පැවතියේ නම්:</span>
<span style="color:blue">● සති 2කට වඩා අඩු කාලයක් නම් - සම්මුඛ පරීක්ෂක විසින් දින 13ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● අවම වශයෙන් සති 2ක් නම් – සම්මුඛ පරීක්ෂක විසින් දින 15ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">In a case of pneumonia, the duration of fast breathing is usually similar to the duration of the final illness. In the 2022 World Health Organization verbal autopsy questionnaire for the death of a child aged 4 weeks to 11 years, if the respondent says fast breathing lasted longer than the final illness, clarify that you are asking about fast breathing during the final illness. Select the most appropriate unit according to the answer - days or months. A valid answer is between 0–30 days or 1–60 months. For a duration of less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A plausible answer is less than 60 months. If the answer given is more than 60 months, confirm the answer, and enter "60". If the respondent cannot accurately recall the duration of fast breathing, prompt and record as medically relevant. If fast breathing lasted:</span>
<span style="color:blue">● For less than 2 weeks - the interviewer should enter 13 days;</span>
<span style="color:blue">● For at least 2 weeks – the interviewer should enter 15 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Wrong child age lower bound + raw Latin `'WHO VA'`: `'සති 4ට අඩු සිට අවුරුදු 11 දක්වා දරුවෙකුගේ'` says 'a child aged from UNDER 4 weeks to 11 years' (conflating neonates `< 4 weeks` with the child module `4 weeks to 11 years` — must be `'සති 4 සිට අවුරුදු 11 දක්වා'`) and retains raw Latin `'WHO VA'`. (BT note: Says 'from under 4 weeks to 11 years' (සති 4ට අඩු සිට අවුරුදු 11 දක්වා) — check if original English was '4 weeks to 11 years' (child group) rather than 'under 4 weeks'!) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M294. `question / Id10173_nc / constraint_message`
- **Item:** `question / Id10173_nc / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select "Don't know" or "refuse" or "no" together with other options. Please go back and correct the selection.`
- **Previous Text:** `අනෙකුත් විකල්ප සමඟ "නොදනී" හෝ "ප්‍රතික්ෂේප කළා" හෝ "නැත" තෝරාගත නොහැක. කරුණාකර ආපසු ගොස් තේරීම නිවැරදි කරන්න.`
- **Blind Back-Translation (Before):** `"Don't know" or "Refused" or "No" cannot be selected together with other options. Please go back and correct the selection.`
- **Corrected Text:** `අනෙකුත් විකල්ප සමඟ "නොදනී" හෝ "පිළිතුරු දීම ප්‍රතික්ෂේප කළා" හෝ "ඉහත කිසිවක් නොවේ" තෝරාගත නොහැක. කරුණාකර ආපසු ගොස් තේරීම නිවැරදි කරන්න.`
- **Verified Back-Translation (After):** `"Don't know" or "Refused to answer" or "None of the above" cannot be selected along with other options. Please go back and correct the selection.`
- **Clinical / Verbal Autopsy Rationale:** Quoted UI choice label mismatch: quotes `'"ප්‍රතික්ෂේප කළා" හෝ "නැත"'` whereas `Id10173_nc`'s actual `select_501` choices are `'"පිළිතුරු දීම ප්‍රතික්ෂේප කළා"'` (`select_501/ref`) and `'"ඉහත කිසිවක් නොවේ"'` (`select_501/no`). Quote exact UI labels! (BT note: Verify exact parity of quoted `"නොදනී"`, `"ප්‍රතික්ෂේප කළා"`, `"නැත"` with actual choice labels.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M295. `question / Id10173_nc / guidance_hint`
- **Item:** `question / Id10173_nc / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">VA interviewers should be aware of and be able to describe and/or demonstrate these examples of difficulty in breathing which produce abnormal sounds, and record the response accordingly. These include a whistling sound (commonly called wheezing). Other abnormal sounds produced during difficult breathing in neonates with respiratory illness are stridor (noisy while breathing in) and grunting (noisy while breathing out). Use audio files if available. Demonstrate the three different types of breathing and ask whether (s)he had any of them. Select the relevant box.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">වාචික මරණ පරීක්ෂණ (VA) සම්මුඛ පරීක්ෂකවරුන් අසාමාන්‍ය ශබ්ද ඇති කරන මෙවැනි හුස්ම ගැනීමේ අපහසුතා පිළිබඳව දැනුවත්ව සිටිය යුතු අතර ඒවා විස්තර කිරීමට සහ/හෝ ආදර්ශනය කර පෙන්වීමට හැකි විය යුතුය, එමෙන්ම ඒ අනුව පිළිතුර සටහන් කළ යුතුය. මෙයට විසිල් ශබ්දය (සාමාන්‍යයෙන් වීසිං ලෙස හැඳින්වේ) ඇතුළත් වේ. ශ්වසන අසනීප සහිත අලුත උපන් බිළිඳුන්ගේ හුස්ම ගැනීමේ අපහසුවකදී ඇතිවන අනෙකුත් අසාමාන්‍ය ශබ්ද වන්නේ ස්ට්‍රයිඩර් (stridor - හුස්ම ඇතුළට ගන්නා විට ශබ්දයක් ඇසීම) සහ ග්‍රන්ටිං (grunting - හුස්ම පිට කරන විට ශබ්දයක් ඇසීම) ය. ශ්‍රව්‍ය ගොනු තිබේ නම් ඒවා භාවිතා කරන්න. මෙම විවිධ හුස්ම ගැනීමේ වර්ග තුන ආදර්ශනය කර පෙන්වා ඔහුට/ඇයට මින් කිසිවක් තිබුණේදැයි විමසන්න. අදාළ කොටුව තෝරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Verbal Autopsy (VA) interviewers should be aware of such breathing difficulties producing abnormal sounds and be able to describe and/or demonstrate them, and record the answer accordingly. This includes a whistling sound (commonly called wheezing). Other abnormal sounds occurring in breathing difficulty of newborn infants with respiratory illness are stridor (stridor - hearing a sound when breathing in) and grunting (grunting - hearing a sound when breathing out). Use audio files if available. Demonstrate these three different types of breathing and ask whether he/she had any of these. Select the relevant box.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">වාචික විමසීම් සම්මුඛ පරීක්ෂකවරුන් අසාමාන්‍ය ශබ්ද ඇති කරන මෙවැනි හුස්ම ගැනීමේ අපහසුතා පිළිබඳව දැනුවත්ව සිටිය යුතු අතර ඒවා විස්තර කිරීමට සහ/හෝ ආදර්ශනය කර පෙන්වීමට හැකි විය යුතුය, එමෙන්ම ඒ අනුව පිළිතුර සටහන් කළ යුතුය. මෙයට විසිල් ශබ්දය (හතිය හෝ පපුවේ රූං හඬ) ඇතුළත් වේ. ශ්වසන අසනීප සහිත අලුත උපන් බිළිඳුන්ගේ හුස්ම ගැනීමේ අපහසුවකදී ඇතිවන අනෙකුත් අසාමාන්‍ය ශබ්ද වන්නේ හුස්ම ඇතුළට ගන්නා විට ඇතිවන ගොරෝසු හඬ (ස්ට්‍රයිඩර්) සහ හුස්ම පිට කරන විට ඇතිවන කෙඳිරිලි හඬ (ග්‍රන්ටිං) ය. ශ්‍රව්‍ය ගොනු තිබේ නම් ඒවා භාවිත කරන්න. මෙම විවිධ හුස්ම ගැනීමේ වර්ග තුන ආදර්ශනය කර පෙන්වා ඔහුට/ඇයට මින් කිසිවක් තිබුණේදැයි විමසන්න. අදාළ කොටුව තෝරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Verbal autopsy interviewers must be aware of such breathing difficulties that produce abnormal sounds and be able to describe and/or demonstrate them, and record the answer accordingly. This includes a whistling sound (wheezing). Other abnormal sounds occurring during difficulty breathing in newborn babies with respiratory illnesses are a harsh/hoarse sound when breathing in (stridor) and a groaning/moaning sound when breathing out (grunting). Use audio files if available. Demonstrate these three different types of breathing and ask whether he/she had any of them. Select the relevant box.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ'`) + raw Latin `'VA'`, `'stridor'`, `'grunting'`. (BT note: Contains parenthetical Latin '(stridor - ...)' and '(grunting - ...)'.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M296. `question / Id10173_a / label`
- **Item:** `question / Id10173_a / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10173_a) Did (s)he have wheezing?`
- **Previous Text:** `(Id10173_a) ඔහුට/ඇයට වීසිං (wheezing - හුස්ම ගැනීමේදී විසිල් ශබ්දය) තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10173_a) Did he/she have wheezing (wheezing - whistling sound during breathing)?`
- **Corrected Text:** `(Id10173_a) ඔහුට/ඇයට හතිය හෝ පපුවේ රූං හඬ (හුස්ම ගැනීමේදී විසිල් ශබ්දය) තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10173_a) Did he/she have wheezing (whistling sound when breathing)?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `wheezing` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'wheezing' retained inside parentheses.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M297. `question / Id10173_a / guidance_hint`
- **Item:** `question / Id10173_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Wheezing is a whistling sound that comes from the chest while breathing out. The VA interviewer should be trained to demonstrate wheezing to the respondent. Play audio file if available. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">වීසිං (Wheezing) යනු හුස්ම පිට කරන විට පපුවෙන් එන විසිල් ශබ්දයකි. වාචික මරණ පරීක්ෂණ (VA) සම්මුඛ පරීක්ෂක විසින් පිළිතුරු දෙන පුද්ගලයාට වීසිං ශබ්දය ආදර්ශනය කර පෙන්වීමට පුහුණු වී සිටිය යුතුය. ශ්‍රව්‍ය ගොනුවක් තිබේ නම් එය වාදනය කරන්න. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Wheezing (Wheezing) is a whistling sound coming from the chest when breathing out. The Verbal Autopsy (VA) interviewer should be trained to demonstrate the wheezing sound to the respondent. Play an audio file if available. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">හතිය හෝ පපුවේ රූං හඬ (වීසිං) යනු හුස්ම පිට කරන විට පපුවෙන් එන විසිල් ශබ්දයකි. වාචික විමසීම් සම්මුඛ පරීක්ෂක විසින් පිළිතුරු දෙන පුද්ගලයාට එම ශබ්දය ආදර්ශනය කර පෙන්වීමට පුහුණු වී සිටිය යුතුය. ශ්‍රව්‍ය ගොනුවක් තිබේ නම් එය වාදනය කරන්න. </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Wheezing (panting or chest whistling sound) is a whistling sound coming from the chest when breathing out. The verbal autopsy interviewer should be trained to demonstrate that sound to the respondent. Play an audio file if available. </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ'`) + raw Latin `'Wheezing'`, `'VA'`. (BT note: Contains parenthetical Latin '(Wheezing)'.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M298. `question / Id10176 / hint`
- **Item:** `question / Id10176 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did s(h)e have chest paint for less than 3 days before death (interviewer to enter 2 days), or for at least more than 3 days before death (interviewer to enter 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. For don't know, enter "99." For refused, enter "88."
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයා හට පිළිතුරු දීමට නොහැකි නම්, විමසන්න: මියගිය අයට මරණයට දින 3 කට වඩා අඩු කාලයකට පෙර පපුවේ වේදනාව තිබුණාද (සම්මුඛ පරීක්ෂක දින 2 ක් ඇතුළත් කළ යුතුය), නැතහොත් මරණයට අවම වශයෙන් දින 3 කට වඩා වැඩි කාලයකට පෙර පපුවේ වේදනාව තිබුණාද (සම්මුඛ පරීක්ෂක දින 4 ක් ඇතුළත් කළ යුතුය)? දින 1 කට හෝ පැය 24 කට අඩු = දින 0; සති 1 = දින 7. නොදන්නේ නම්, "99" ඇතුළත් කරන්න. ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent cannot answer, ask: Did the deceased have chest pain less than 3 days before death (interviewer should enter 2 days), or did they have chest pain at least more than 3 days before death (interviewer should enter 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. If unknown, enter "99". If refused, enter "88".
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයා හට පිළිතුරු දීමට නොහැකි නම්, විමසන්න: මියගිය අයට මරණයට දින 3කට වඩා අඩු කාලයකට පෙර පපුවේ වේදනාව තිබුණාද (සම්මුඛ පරීක්ෂක දින 2ක් ඇතුළත් කළ යුතුය), නැතහොත් මරණයට අවම වශයෙන් දින 3කට පෙර සිට පපුවේ වේදනාව තිබුණාද (සම්මුඛ පරීක්ෂක දින 4ක් ඇතුළත් කළ යුතුය)? දින 1කට හෝ පැය 24කට අඩු = දින 0; සති 1 = දින 7. නොදන්නේ නම්, "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent is unable to answer, ask: Did the deceased have chest pain less than 3 days before death (interviewer should enter 2 days), or did they have chest pain starting at least 3 days before death (interviewer should enter 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. If unknown, enter "99". If refused to answer, enter "88".
~~~
- **Clinical / Verbal Autopsy Rationale:** Contradictory comparator blend from WHO source typo `'at least more than 3 days'`: `'අවම වශයෙන් දින 3 කට වඩා වැඩි කාලයකට පෙර'` blends `'at least'` (`>= 3`) + `'more than'` (`> 3`), leaving exact 3 days ambiguous. Render cleanly as `'මරණයට අවම වශයෙන් දින 3 කට පෙර'` (`>= 3 days before death`). (BT note: CONTRADICTORY BOUNDARY PHRASE: 'අවම වශයෙන් දින 3 කට වඩා වැඩි කාලයකට පෙර' blends 'at least 3 days' + 'more than 3 days' ('at least more than 3 days before death').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M299. `question / Id10176 / guidance_hint`
- **Item:** `question / Id10176 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Chest pain associated with cardiac disease is usually of acute onset and short duration. It often occurs within 24 hours before death. However, there may have been previous episodes of acute sudden chest pain, or chronic chest pain under medication, which may appear on exercise. If there were multiple episodes, record the duration since the last severe chest pain episode before death. On the other hand, however pain associated with chest disease such as pneumonia could have been present for several days, and is associated with breathing, and is not very severe. Record the response in number of days; if less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. If the respondent can’t recall exactly the duration of the chest pain, prompt and record according to what is medically relevant to capture. If the chest pain lasted: </span>
<span style="color:blue">● less than 3 days before death - interviewer to enter 2 days; </span>
<span style="color:blue">● at least more than 3 days before death – interviewer to enter 4 days. </span>
<span style="color:blue">For don't know, enter "99". For refused, enter "88". A valid response is between 0 and 99. If the answer happens to be 88 days, enter instead “87” so that the response is not automatically coded as refused to answer.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">හෘද රෝගය ආශ්‍රිත පපුවේ වේදනාව සාමාන්‍යයෙන් හදිසියේම ආරම්භ වන අතර කෙටි කාලයක් පවතී. එය බොහෝ විට මරණයට පැය 24 කට පෙර කාලය තුළ ඇති වේ. කෙසේ වෙතත්, මීට පෙර හදිසියේ ඇති වූ දැඩි පපුවේ වේදනාව හෝ ව්‍යායාම කිරීමේදී මතුවිය හැකි, ඖෂධ ලබාගන්නා කල්පවතින පපුවේ වේදනාව ඇතිවූ අවස්ථා තිබී තිබිය හැක. අවස්ථා කිහිපයක් තිබුණේ නම්, මරණයට පෙර අවසන් වරට ඇති වූ දැඩි පපුවේ වේදනාව පැවති කාලය සටහන් කරන්න. අනෙක් අතට, නියුමෝනියාව වැනි පපුවේ රෝගය ආශ්‍රිත වේදනාව දින කිහිපයක් පැවතිය හැකි අතර, එය හුස්ම ගැනීම සමඟ සම්බන්ධ වන අතර එතරම් දැඩි නොවේ. පිළිතුර දින ගණනින් සටහන් කරන්න; දින 1 කට හෝ පැය 24 කට අඩු නම්, දින 0 ක් ලෙස ඇතුළත් කරන්න. දින ගණන තීරණය කිරීමට සති 1 = දින 7 ලෙස භාවිත කරන්න. පිළිතුරු දෙන පුද්ගලයා හට පපුවේ වේදනාව පැවති නිශ්චිත කාලය මතක් කරගත නොහැකි නම්, විමසා බලා වෛද්‍යමය වශයෙන් වැදගත් වන කරුණු අනුව සටහන් කරන්න. පපුවේ වේදනාව පැවතියේ: </span>
<span style="color:blue">● මරණයට දින 3 කට වඩා අඩු කාලයකට පෙර නම් - සම්මුඛ පරීක්ෂක දින 2 ක් ලෙස ඇතුළත් කළ යුතුය; </span>
<span style="color:blue">● මරණයට අවම වශයෙන් දින 3 කට වඩා වැඩි කාලයකට පෙර නම් – සම්මුඛ පරීක්ෂක දින 4 ක් ලෙස ඇතුළත් කළ යුතුය. </span>
<span style="color:blue">නොදන්නේ නම්, "99" ඇතුළත් කරන්න. ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න. වලංගු පිළිතුරක් 0 සහ 99 අතර වේ. පිළිතුර දින 88 ක් වුවහොත්, එම පිළිතුර ස්වයංක්‍රීයව පිළිතුරු දීම ප්‍රතික්ෂේප කිරීමක් ලෙස කේතනය නොවීම සඳහා ඒ වෙනුවට “87” ඇතුළත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Chest pain related to heart disease usually starts suddenly and lasts a short time. It often occurs within the period 24 hours prior to death. However, there may have been previous episodes of sudden severe chest pain or chronic chest pain that may emerge during exercise for which medication is taken. If there were multiple episodes, record the duration/timing of the last episode of severe chest pain occurring before death. On the other hand, pain related to chest disease such as pneumonia may last several days, is associated with breathing, and is not as severe. Record the answer in number of days; if less than 1 day or 24 hours, enter as 0 days. Use 1 week = 7 days to determine the number of days. If the respondent cannot recall the exact time the chest pain occurred/lasted, probe and record according to medically important points. If the chest pain was present: </span>
<span style="color:blue">● Less than 3 days before death - the interviewer should enter as 2 days; </span>
<span style="color:blue">● More than at least 3 days before death – the interviewer should enter as 4 days. </span>
<span style="color:blue">If unknown, enter "99". If refused, enter "88". A valid answer is between 0 and 99. If the answer is 88 days, enter “87” instead so that answer is not automatically coded as a refusal to answer.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">හෘද රෝගය ආශ්‍රිත පපුවේ වේදනාව සාමාන්‍යයෙන් හදිසියේම ආරම්භ වන අතර කෙටි කාලයක් පවතී. එය බොහෝ විට මරණයට පැය 24කට පෙර කාලය තුළ ඇති වේ. කෙසේ වෙතත්, මීට පෙර හදිසියේ ඇති වූ දැඩි පපුවේ වේදනාව හෝ ව්‍යායාම කිරීමේදී මතුවිය හැකි, ඖෂධ ලබාගන්නා කල්පවතින පපුවේ වේදනාව ඇතිවූ අවස්ථා තිබී තිබිය හැක. අවස්ථා කිහිපයක් තිබුණේ නම්, මරණයට පෙර අවසන් වරට දැඩි පපුවේ වේදනාව ඇතිවූ කාලය සටහන් කරන්න. අනෙක් අතට, නියුමෝනියාව වැනි පපුවේ රෝගය ආශ්‍රිත වේදනාව දින කිහිපයක් පැවතිය හැකි අතර, එය හුස්ම ගැනීම සමඟ සම්බන්ධ වන අතර එතරම් දැඩි නොවේ. පිළිතුර දින ගණනින් සටහන් කරන්න; දින 1කට හෝ පැය 24කට අඩු නම්, දින 0ක් ලෙස ඇතුළත් කරන්න. දින ගණන තීරණය කිරීමට සති 1 = දින 7 ලෙස භාවිත කරන්න. පිළිතුරු දෙන පුද්ගලයා හට පපුවේ වේදනාව මරණයට කොපමණ දින ගණනකට පෙර ඇතිවූයේදැයි මතක් කරගත නොහැකි නම්, විමසා බලා වෛද්‍යමය වශයෙන් වැදගත් වන කරුණු අනුව සටහන් කරන්න. පපුවේ වේදනාව පැවතියේ: </span>
<span style="color:blue">● මරණයට දින 3කට වඩා අඩු කාලයකට පෙර නම් - සම්මුඛ පරීක්ෂක දින 2ක් ලෙස ඇතුළත් කළ යුතුය; </span>
<span style="color:blue">● මරණයට අවම වශයෙන් දින 3කට පෙර නම් – සම්මුඛ පරීක්ෂක දින 4ක් ලෙස ඇතුළත් කළ යුතුය. </span>
<span style="color:blue">නොදන්නේ නම්, "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න. වලංගු පිළිතුරක් 0 සහ 99 අතර වේ. පිළිතුර දින 88ක් වුවහොත්, එම පිළිතුර ස්වයංක්‍රීයව පිළිතුරු දීම ප්‍රතික්ෂේප කිරීමක් ලෙස කේතනය නොවීම සඳහා ඒ වෙනුවට “87” ඇතුළත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Chest pain associated with heart disease usually starts suddenly and lasts for a short duration. It often occurs within 24 hours before death. However, there may have been previous episodes of sudden severe chest pain, or long-standing chest pain for which medication is taken and which may appear during exercise. If there were multiple episodes, record the time of the last episode of severe chest pain before death. On the other hand, pain associated with a chest disease such as pneumonia may last for several days, is associated with breathing, and is not as severe. Record the answer in number of days; if less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. If the respondent cannot recall how many days before death the chest pain occurred, probe and record according to what is medically important. If the chest pain was present: </span>
<span style="color:blue">● Less than 3 days before death - the interviewer should enter 2 days; </span>
<span style="color:blue">● At least 3 days before death – the interviewer should enter 4 days. </span>
<span style="color:blue">If unknown, enter "99". If refused to answer, enter "88". A valid answer is between 0 and 99. If the answer is 88 days, enter “87” instead so that the answer is not automatically coded as a refusal to answer.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Contradictory comparator blend + duration-vs-onset mix: bullet 2 `'අවම වශයෙන් දින 3 කට වඩා වැඩි කාලයකට පෙර'` blends `'at least'` and `'more than 3 days'` (should be `'මරණයට අවම වශයෙන් දින 3 කට පෙර'`), and lead-in `'පපුවේ වේදනාව පැවති කාලය'` ('duration chest pain lasted') conflicts with `Id10176` onset ('how many days before death'). (BT note: Check onset vs duration phrasing: 'පපුවේ වේදනාව පැවති කාලය' says 'duration chest pain lasted' in text while bullets say 'before death' ('මරණයට දින 3 කට වඩා අඩු කාලයකට පෙර').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M300. `question / Id10182_units / guidance_hint`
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
<span style="color:blue">මෙම ප්‍රශ්නය අසනු ලබන්නේ මියගිය පුද්ගලයාට පාචනය (බඩ යාම) තිබූ බව සඳහන් කර ඇත්නම් පමණි. මෙය විවිධ කාලසීමාවන් තුළ සිදුවිය හැක; උදාහරණයක් ලෙස HIV/AIDS, නිදන්ගත මන්දපෝෂණය හෝ සීලියැක් රෝගය (coeliac disease - ආහාර ජීර්ණ පද්ධතියේ රෝගයකි) වැනි තත්ත්වයන් වලදී, බලපෑමට ලක් වූ පුද්ගලයාට සති හෝ මාස ගණනාවක් දික්ගැස්සුණු දිගු කාලයක් පාචනය (බඩ යාම) තිබිය හැක. අනෙක් අතට, එය මරණයට මොහොතකට පෙර ඇති වූ පාචනය (බඩ යාම) තත්ත්වයක් විය හැකිය. පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න - දින හෝ මාස. වලංගු පිළිතුරක් වන්නේ දින 0–30 හෝ මාස 1–60 අතර වේ. දින 1 කට හෝ පැය 24 කට වඩා අඩු නම්, දින “0” ලෙස ඇතුළත් කරන්න. සති 1 = දින 7 ලෙස සලකන්න. බොහෝ දුරට ඉඩ ඇති පිළිතුර මාස 60 ට වඩා අඩුය. ලබා දුන් පිළිතුර මාස 60 ට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන “60” ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට පාචනය (බඩ යාම) පැවති නිශ්චිත කාලසීමාව මතක් කරගත නොහැකි නම්, විමසා බලා වෛද්‍යමය වශයෙන් වැදගත් වන කරුණු සටහන් කරගන්න. පාචනය (බඩ යාම) පැවතියේ නම්: </span>
<span style="color:blue">● සති 2 කට වඩා අඩු නම් - සම්මුඛ පරීක්ෂක විසින් දින 13 ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● සති 2 සිට 4 දක්වා නම් – සම්මුඛ පරීක්ෂක විසින් දින 15 ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● සති 4 කට වඩා වැඩි නම් – සම්මුඛ පරීක්ෂක විසින් දින 29 ක් ලෙස ඇතුළත් කළ යුතුය. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This question is asked only if it has been mentioned that the deceased person had diarrhea. This can occur over varying durations; for example in conditions such as HIV/AIDS, chronic malnutrition, or coeliac disease (coeliac disease - a disease of the digestive system), the affected person may have prolonged diarrhea lasting weeks or months. On the other hand, it could be a diarrhea condition occurring shortly before death. Select the most appropriate unit according to the answer - days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter as “0” days. Treat 1 week = 7 days. The most likely answer is less than 60 months. If the given answer is more than 60 months, confirm the answer and enter “60”. If the respondent cannot recall the exact duration diarrhea persisted, probe and record medically important points. If diarrhea persisted: </span>
<span style="color:blue">● Less than 2 weeks - the interviewer should enter as 13 days;</span>
<span style="color:blue">● 2 to 4 weeks – the interviewer should enter as 15 days;</span>
<span style="color:blue">● More than 4 weeks – the interviewer should enter as 29 days. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නය අසනු ලබන්නේ මියගිය පුද්ගලයාට පාචනය (බඩ යාම) තිබූ බව සඳහන් කර ඇත්නම් පමණි. මෙය විවිධ කාලසීමාවන් තුළ සිදුවිය හැක; උදාහරණයක් ලෙස එච්.අයි.වී./ඒඩ්ස්, නිදන්ගත මන්දපෝෂණය හෝ සීලියැක් රෝගය (ආහාර ජීර්ණ පද්ධතියේ රෝගයකි) වැනි තත්ත්වයන්වලදී, බලපෑමට ලක් වූ පුද්ගලයාට සති හෝ මාස ගණනාවක් දික්ගැස්සුණු දිගු කාලයක් පාචනය (බඩ යාම) තිබිය හැක. අනෙක් අතට, එය මරණයට මොහොතකට පෙර ඇති වූ පාචනය (බඩ යාම) තත්ත්වයක් විය හැකිය. පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න - දින හෝ මාස. වලංගු පිළිතුරක් වන්නේ දින 0–30 හෝ මාස 1–60 අතර වේ. දින 1කට හෝ පැය 24කට වඩා අඩු නම්, දින “0” ලෙස ඇතුළත් කරන්න. සති 1 = දින 7 ලෙස සලකන්න. බොහෝ දුරට ඉඩ ඇති පිළිතුර මාස 60ට වඩා අඩුය. ලබා දුන් පිළිතුර මාස 60ට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන “60” ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට පාචනය (බඩ යාම) පැවති නිශ්චිත කාලසීමාව මතක් කරගත නොහැකි නම්, විමසා බලා වෛද්‍යමය වශයෙන් වැදගත් වන කරුණු සටහන් කරගන්න. පාචනය (බඩ යාම) පැවතියේ නම්: </span>
<span style="color:blue">● සති 2කට වඩා අඩු නම් - සම්මුඛ පරීක්ෂක විසින් දින 13ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● සති 2 සිට 4 දක්වා නම් – සම්මුඛ පරීක්ෂක විසින් දින 15ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● සති 4කට වඩා වැඩි නම් – සම්මුඛ පරීක්ෂක විසින් දින 29ක් ලෙස ඇතුළත් කළ යුතුය. </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question is asked only if it has been mentioned that the deceased person had diarrhoea (loose stools). This can occur over varying durations; for example, in conditions such as HIV/AIDS, chronic malnutrition, or coeliac disease (a disease of the digestive system), the affected person may have prolonged diarrhoea (loose stools) lasting weeks or months. On the other hand, it could be a condition of diarrhoea (loose stools) that occurred shortly before death. Select the most appropriate unit according to the answer - days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Treat 1 week = 7 days. The most likely answer is less than 60 months. If the answer given is more than 60 months, confirm the answer and enter “60”. If the respondent cannot recall the exact duration the diarrhoea (loose stools) lasted, probe and record the medically important facts. If diarrhoea (loose stools) lasted: </span>
<span style="color:blue">● Less than 2 weeks - the interviewer should enter 13 days;</span>
<span style="color:blue">● From 2 to 4 weeks – the interviewer should enter 15 days;</span>
<span style="color:blue">● More than 4 weeks – the interviewer should enter 29 days. </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIV/AIDS, coeliac, disease` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(coeliac disease - ...)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M301. `question / Id10184_units / hint`
- **Item:** `question / Id10184_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the diarrhoea start less than 3 days before death (interviewer to enter 2 days), or did it start at least 3 days before death (interviewer to enter 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දිය නොහැකි නම්, මෙසේ අසන්න: පාචනය (බඩ යාම) ආරම්භ වූයේ මරණයට දින 3කට පෙර ද (සම්මුඛ පරීක්ෂක විසින් දින 2ක් ලෙස ඇතුළත් කළ යුතුය), නැතහොත් එය මරණයට අවම වශයෙන් දින 3කට පෙර ආරම්භ වූයේ ද (සම්මුඛ පරීක්ෂක විසින් දින 4ක් ලෙස ඇතුළත් කළ යුතුය)? එක් ඒකකයක් පමණක් ඇතුළත් කරන්න: දින 0-30 හෝ මාස 1-60. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent cannot answer, ask like this: Did the diarrhoea (loose bowels) start 3 days before death (interviewer should enter as 2 days), or did it start at least 3 days before death (interviewer should enter as 4 days)? Enter only one unit: 0-30 days or 1-60 months. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දිය නොහැකි නම්, මෙසේ අසන්න: පාචනය (බඩ යාම) ආරම්භ වූයේ මරණයට දින 3කට වඩා අඩු කාලයකට පෙර ද (සම්මුඛ පරීක්ෂක විසින් දින 2ක් ලෙස ඇතුළත් කළ යුතුය), නැතහොත් එය මරණයට අවම වශයෙන් දින 3කට පෙර ආරම්භ වූයේ ද (සම්මුඛ පරීක්ෂක විසින් දින 4ක් ලෙස ඇතුළත් කළ යුතුය)? එක් ඒකකයක් පමණක් ඇතුළත් කරන්න: දින 0-30 හෝ මාස 1-60. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask as follows: Did the diarrhoea (loose stools) start less than 3 days before death (the interviewer should enter 2 days), or did it start at least 3 days before death (the interviewer should enter 4 days)? Enter one unit only: 0-30 days or 1-60 months. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Dropped `'less than'` (`<`) comparator: `'පාචනය (බඩ යාම) ආරම්භ වූයේ මරණයට දින 3කට පෙර ද'` literally asks 'Did diarrhoea start 3 days before death (enter 2 days)?', omitting `'වඩා අඩු කාලයකට පෙර'` ('LESS THAN 3 days before death') and colliding with the `'අවම වශයෙන් දින 3කට පෙර'` ('at least 3 days before death') branch. (BT note: CRITICAL DROPPED COMPARATOR ('LESS THAN'): 'මරණයට දින 3කට පෙර ද' literally asks 'Did the diarrhoea start 3 days before death (enter 2 days)?', dropping 'වඩා අඩුවෙන් / අඩු කාලයකට පෙර' ('LESS THAN 3 days before death')!) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M302. `question / Id10184_units / guidance_hint`
- **Item:** `question / Id10184_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question is asked to specifically relate the episode of diarrhoea to the death. If acute diarrhoea (only a few days), record the number of days from onset to death. If chronic diarrhoea (recurrent episodes over several weeks), record the duration of the final episode. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 60 months. If the response given was greater than 60 months, confirm the response, and enter “60”. If the respondent can’t recall exactly the number of days, prompt and record according to what is medically relevant to capture. If the diarrhoea started:</span>
<span style="color:blue">● less than 3 days before death - interviewer to enter 2 days; </span>
<span style="color:blue">● started at least 3 days before death – interviewer to enter 4 days.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නය අසනු ලබන්නේ පාචනය (බඩ යාම) තත්ත්වය මරණයට විශේෂයෙන් සම්බන්ධ කර බැලීමටයි. උග්‍ර පාචනය (බඩ යාම) නම් (දින කිහිපයක් පමණක් පැවතුණි නම්), එය ආරම්භ වූ දින සිට මරණය දක්වා වූ දින ගණන සටහන් කරන්න. නිදන්ගත පාචනය (බඩ යාම) නම් (සති කිහිපයක් පුරා නැවත නැවත ඇති වූ අවස්ථා), අවසාන වතාවේ එය පැවති කාලය සටහන් කරන්න. ලැබෙන පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න – දින හෝ මාස. වලංගු පිළිතුරක් වන්නේ දින 0–30 අතර හෝ මාස 1–60 අතර වේ. දින 1කට හෝ පැය 24කට අඩු නම්, දින “0”ක් ලෙස ඇතුළත් කරන්න. සති 1ක් = දින 7ක් ලෙස සලකන්න. බොහෝ දුරට ලැබිය හැකි පිළිතුර මාස 60කට වඩා අඩු විය හැක. ලබා දුන් පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන “60” ලෙස ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට නිශ්චිත දින ගණන මතක් කරගත නොහැකි නම්, මතක් කර දී වෛද්‍යමය වශයෙන් වැදගත් වන තොරතුරු අනුව සටහන් කරන්න. පාචනය (බඩ යාම) ආරම්භ වූයේ:</span>
<span style="color:blue">● මරණයට දින 3කට පෙර නම් - සම්මුඛ පරීක්ෂක විසින් දින 2ක් ලෙස ඇතුළත් කළ යුතුය; </span>
<span style="color:blue">● මරණයට අවම වශයෙන් දින 3කට පෙර ආරම්භ වූයේ නම් – සම්මුඛ පරීක්ෂක විසින් දින 4ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This question is asked in order to specifically relate the diarrhea condition to the death. If acute diarrhea (if it lasted only a few days), record the number of days from the day it started until death. If chronic diarrhea (episodes recurring over several weeks), record the duration it lasted in the final episode. Select the most appropriate unit according to the answer received – days or months. A valid answer is between 0–30 days or between 1–60 months. If less than 1 day or 24 hours, enter as “0” days. Treat 1 week = 7 days. The most likely answer is less than 60 months. If the given answer is more than 60 months, confirm the answer and enter as “60”. If the respondent cannot recall the exact number of days, prompt and record according to medically important information. If diarrhea started:</span>
<span style="color:blue">● 3 days before death [literally '3 days before death', missing 'less than'!] - the interviewer should enter as 2 days; </span>
<span style="color:blue">● Started at least 3 days before death – the interviewer should enter as 4 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නය අසනු ලබන්නේ පාචනය (බඩ යාම) තත්ත්වය මරණයට විශේෂයෙන් සම්බන්ධ කර බැලීමටයි. උග්‍ර පාචනය (බඩ යාම) නම් (දින කිහිපයක් පමණක් පැවතුණි නම්), එය ආරම්භ වූ දින සිට මරණය දක්වා වූ දින ගණන සටහන් කරන්න. නිදන්ගත පාචනය (බඩ යාම) නම් (සති කිහිපයක් පුරා නැවත නැවත ඇති වූ අවස්ථා), අවසාන වතාවේ එය පැවති කාලය සටහන් කරන්න. ලැබෙන පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න – දින හෝ මාස. වලංගු පිළිතුරක් වන්නේ දින 0–30 අතර හෝ මාස 1–60 අතර වේ. දින 1කට හෝ පැය 24කට අඩු නම්, දින “0”ක් ලෙස ඇතුළත් කරන්න. සති 1ක් = දින 7ක් ලෙස සලකන්න. බොහෝ දුරට ලැබිය හැකි පිළිතුර මාස 60කට වඩා අඩු විය හැක. ලබා දුන් පිළිතුර මාස 60කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන “60” ලෙස ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට නිශ්චිත දින ගණන මතක් කරගත නොහැකි නම්, මතක් කර දී වෛද්‍යමය වශයෙන් වැදගත් වන තොරතුරු අනුව සටහන් කරන්න. පාචනය (බඩ යාම) ආරම්භ වූයේ:</span>
<span style="color:blue">● මරණයට දින 3කට වඩා අඩු කාලයකට පෙර නම් - සම්මුඛ පරීක්ෂක විසින් දින 2ක් ලෙස ඇතුළත් කළ යුතුය; </span>
<span style="color:blue">● මරණයට අවම වශයෙන් දින 3කට පෙර ආරම්භ වූයේ නම් – සම්මුඛ පරීක්ෂක විසින් දින 4ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question is asked specifically to link the diarrhoea (loose stools) condition to the death. If it was acute diarrhoea (loose stools) (lasting only a few days), record the number of days from the day it started until death. If it was chronic diarrhoea (loose stools) (recurring episodes over several weeks), record the duration of the last episode. Select the most appropriate unit according to the answer received – days or months. A valid answer is between 0–30 days or between 1–60 months. If less than 1 day or 24 hours, enter “0” days. Treat 1 week = 7 days. The most likely answer is less than 60 months. If the answer given is more than 60 months, confirm the answer and enter “60”. If the respondent cannot recall the exact number of days, prompt and record according to the medically important information. If the diarrhoea (loose stools) started:</span>
<span style="color:blue">● Less than 3 days before death - the interviewer should enter 2 days; </span>
<span style="color:blue">● At least 3 days before death – the interviewer should enter 4 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Dropped `'less than'` (`<`) comparator in first bullet: `'● මරණයට දින 3කට පෙර නම් - සම්මුඛ පරීක්ෂක විසින් දින 2ක් ලෙස ඇතුළත් කළ යුතුය'` says 'if 3 days before death' instead of 'if LESS THAN 3 days before death' (`'මරණයට දින 3කට වඩා අඩු කාලයකට පෙර නම්'`), colliding with bullet 2 (`'අවම වශයෙන් දින 3කට පෙර'`). (BT note: THRESHOLD OMISSION in bullet 1: 'මරණයට දින 3කට පෙර නම්' literally says 'if 3 days before death' (omits 'less than' / 'වඩා අඩුවෙන්'!), conflicting with bullet 2 'at least 3 days before death'.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M303. `question / Id10190_units / hint`
- **Item:** `question / Id10190_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did s(h)e vomit for less than 3 days (interviewer to enter 2 days), or for more than 3 days (interviewer to enter 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ අසන්න: ඔහුට/ඇයට වමනය තිබුණේ දින 3 කට වඩා අඩුවෙන්ද (සම්මුඛ පරීක්ෂක දින 2 ක් ලෙස ඇතුළත් කළ යුතුය), නැතහොත් දින 3 කට වඩා වැඩියෙන්ද (සම්මුඛ පරීක්ෂක දින 4 ක් ලෙස ඇතුළත් කළ යුතුය)? එක් ඒකකයක් පමණක් ඇතුළත් කරන්න: දින 0-30 හෝ මාස 1-60. දින 1 කට හෝ පැය 24 කට අඩු නම් = දින 0; සති 1 = දින 7.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent cannot answer, ask like this: Did he/she have vomiting for less than 3 days (interviewer should enter as 2 days), or for more than 3 days (interviewer should enter as 4 days)? Enter only one unit: 0-30 days or 1-60 months. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ අසන්න: ඔහුට/ඇයට වමනය තිබුණේ දින 3කට වඩා අඩුවෙන්ද (සම්මුඛ පරීක්ෂක දින 2ක් ලෙස ඇතුළත් කළ යුතුය), නැතහොත් දින 3ක් හෝ ඊට වැඩියෙන්ද (සම්මුඛ පරීක්ෂක දින 4ක් ලෙස ඇතුළත් කළ යුතුය)? එක් ඒකකයක් පමණක් ඇතුළත් කරන්න: දින 0-30 හෝ මාස 1-60. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent is unable to answer, ask as follows: Did he/she have vomiting for less than 3 days (interviewer should enter 2 days), or for 3 days or more (interviewer should enter 4 days)? Enter one unit only: 0-30 days or 1-60 months. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Fallback threshold boundary gap at exact 3 days: `'දින 3 කට වඩා අඩුවෙන්ද'` (`< 3 days`) vs `'දින 3 කට වඩා වැඩියෙන්ද'` (`> 3 days`) omits exact 3 days; use `'අවම වශයෙන් දින 3 ක් (දින 3 ක් හෝ ඊට වැඩියෙන්)'`. (BT note: BOUNDARY GAP AT 3 DAYS: 'දින 3 කට වඩා අඩුවෙන්ද' vs 'දින 3 කට වඩා වැඩියෙන්ද' omits exact 3 days.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M304. `question / Id10190_units / guidance_hint`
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
<span style="color:blue">මෙම රෝග ලක්ෂණය ඇතිවීමට හේතුවක් සමඟ ඇති සම්බන්ධය තේරුම් ගැනීම සඳහා, වමනය පැවති කාල සීමාව දැනගැනීම ප්‍රයෝජනවත් වේ. පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න - දින හෝ මාස. වලංගු පිළිතුරක් වන්නේ දින 0–30 හෝ මාස 1–60 අතර වේ. දින 1 කට හෝ පැය 24 කට අඩු නම්, දින "0" ලෙස ඇතුළත් කරන්න. සති 1 = දින 7 ලෙස යොදා ගන්න. බලාපොරොත්තු වන පිළිතුර මාස 60 ට අඩුය. ලබා දුන් පිළිතුර මාස 60 ට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන, "60" ලෙස ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට දින ගණන නිශ්චිතව මතක් කරගත නොහැකි නම්, වෛද්‍යමය වශයෙන් වැදගත් වන පරිදි මතක් කරදී සටහන් කරන්න. වමනය පැවතියේ:</span>
<span style="color:blue">● දින 3 කට වඩා අඩුවෙන් නම් - සම්මුඛ පරීක්ෂක දින 2 ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● දින 3 කට වඩා වැඩියෙන් නම් – සම්මුඛ පරීක්ෂක දින 4 ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">To understand the relationship of this symptom with a cause, knowing the duration vomiting persisted is useful. Select the most appropriate unit according to the answer - days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter as "0" days. Use 1 week = 7 days. The expected answer is less than 60 months. If the given answer is more than 60 months, confirm the answer and enter as "60". If the respondent cannot recall the exact number of days, prompt and record as medically important. If vomiting persisted:</span>
<span style="color:blue">● For less than 3 days - the interviewer should enter as 2 days;</span>
<span style="color:blue">● For more than 3 days – the interviewer should enter as 4 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම රෝග ලක්ෂණය ඇතිවීමට හේතුවක් සමඟ ඇති සම්බන්ධය තේරුම් ගැනීම සඳහා, වමනය පැවති කාල සීමාව දැනගැනීම ප්‍රයෝජනවත් වේ. පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න - දින හෝ මාස. වලංගු පිළිතුරක් වන්නේ දින 0–30 හෝ මාස 1–60 අතර වේ. දින 1කට හෝ පැය 24කට අඩු නම්, දින "0" ලෙස ඇතුළත් කරන්න. සති 1 = දින 7 ලෙස යොදා ගන්න. බලාපොරොත්තු වන පිළිතුර මාස 60ට අඩුය. ලබා දුන් පිළිතුර මාස 60ට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන, "60" ලෙස ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට දින ගණන නිශ්චිතව මතක් කරගත නොහැකි නම්, වෛද්‍යමය වශයෙන් වැදගත් වන පරිදි මතක් කරදී සටහන් කරන්න. වමනය පැවතියේ:</span>
<span style="color:blue">● දින 3කට වඩා අඩුවෙන් නම් - සම්මුඛ පරීක්ෂක දින 2ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● දින 3ක් හෝ ඊට වැඩියෙන් නම් – සම්මුඛ පරීක්ෂක දින 4ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">To understand the relationship of this symptom with a cause, it is useful to know the duration that vomiting lasted. Select the most appropriate unit according to the answer - days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter "0" days. Use 1 week = 7 days. The expected answer is less than 60 months. If the answer given is more than 60 months, confirm the answer, and enter "60". If the respondent cannot recall the exact number of days, prompt and record as medically important. If vomiting lasted:</span>
<span style="color:blue">● Less than 3 days - the interviewer should enter 2 days;</span>
<span style="color:blue">● 3 days or more – the interviewer should enter 4 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Fallback threshold boundary gap at exact 3 days: `'දින 3 කට වඩා අඩුවෙන් නම්'` (`< 3 days`) vs `'දින 3 කට වඩා වැඩියෙන් නම්'` (`> 3 days`) omits exact 3 days; use `'දින 3 ක් හෝ ඊට වැඩියෙන් නම්'`. VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M305. `question / Id10190_a / label`
- **Item:** `question / Id10190_a / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10190_a) [Enter how long before death(s)he vomited in days]:`
- **Previous Text:** `(Id10190_a) [මරණයට කොපමණ කාලයකට පෙර ඔහුට/ඇයට වමනය ගියාද යන්න දින වලින් ඇතුළත් කරන්න]:`
- **Blind Back-Translation (Before):** `(Id10190_a) [Enter in days how long before death he/she vomited]:`
- **Corrected Text:** `(Id10190_a) [මරණයට පෙර ඔහුට/ඇයට කොපමණ කාලයක් වමනය පැවතුණාද යන්න දිනවලින් ඇතුළත් කරන්න]:`
- **Verified Back-Translation (After):** `(Id10190_a) [Enter in days how long he/she had vomiting before death]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10190_units` asks vomiting duration (`'කොපමණ කාලයක් වමනය පැවතුනේද?'`), whereas `Id10190_a` asks onset (`'මරණයට කොපමණ කාලයකට පෙර ඔහුට/ඇයට වමනය ගියාද'` = 'how long before death did s/he vomit'). Align to duration prior to death (`'මරණයට පෙර ඔහුට/ඇයට කොපමණ කාලයක් වමනය පැවතුණාද යන්න දින වලින් ඇතුළත් කරන්න'`). (BT note: Asks onset before death ('මරණයට කොපමණ කාලයකට පෙර ... වමනය ගියාද') whereas Id10190_units asks duration.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M306. `question / Id10190_b / label`
- **Item:** `question / Id10190_b / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10190_b) [Enter how long before death(s)he vomited in months]:`
- **Previous Text:** `(Id10190_b) [මරණයට කොපමණ කාලයකට පෙර ඔහුට/ඇයට වමනය ගියාද යන්න මාස වලින් ඇතුළත් කරන්න]:`
- **Blind Back-Translation (Before):** `(Id10190_b) [Enter in months how long before death he/she vomited]:`
- **Corrected Text:** `(Id10190_b) [මරණයට පෙර ඔහුට/ඇයට කොපමණ කාලයක් වමනය පැවතුණාද යන්න මාසවලින් ඇතුළත් කරන්න]:`
- **Verified Back-Translation (After):** `(Id10190_b) [Enter in months how long he/she had vomiting before death]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10190_units` asks vomiting duration, whereas `Id10190_b` asks onset (`'මරණයට කොපමණ කාලයකට පෙර ඔහුට/ඇයට වමනය ගියාද'`). Align to duration prior to death in months (`'මරණයට පෙර ඔහුට/ඇයට කොපමණ කාලයක් වමනය පැවතුණාද යන්න මාස වලින් ඇතුළත් කරන්න'`). (BT note: Asks onset before death ('මරණයට කොපමණ කාලයකට පෙර ... වමනය ගියාද') whereas Id10190_units asks duration.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M307. `question / Id10194 / guidance_hint`
- **Item:** `question / Id10194 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The presence of abdominal pain can give an indication as to the nature of the abdominal condition, and could also have led to an attempt to seek medical care or relief for the pain. In some instances, the pain of a heart attack may be felt or described as an acute pain in the upper abdomen. In general, this question focuses on the presence of a sudden onset  of abdominal pain. There may be a local term to describe it. Ensure that the local term is included in the ttranslated version of the questionnaire, and use the local term to probe. If the response is "NO/DK/Ref", skip to Id10200.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">බඩේ වේදනාව තිබීමෙන් බඩේ තත්ත්වය පිළිබඳ හෝඩුවාවක් ලබාගත හැකි අතර, වෛද්‍ය ප්‍රතිකාර හෝ වේදනාවට සහනයක් ලබාගැනීමට උත්සාහ කිරීමටද එය හේතු වන්නට ඇත. සමහර අවස්ථාවලදී, හදවතේ ආබාධයක (හෘදයාබාධයක) වේදනාව උඩු බඩේ ඇතිවන දැඩි වේදනාවක් ලෙස දැනෙන්නට හෝ විස්තර කෙරෙන්නට පුළුවන. සාමාන්‍යයෙන්, මෙම ප්‍රශ්නය අවධානය යොමු කරන්නේ හදිසියේ ඇතිවන බඩේ වේදනාව පිළිබඳවයි. එය විස්තර කිරීමට ප්‍රදේශයට ආවේණික වචනයක් තිබිය හැක. ප්‍රශ්නාවලියේ පරිවර්තනය කළ අනුවාදයට එම ප්‍රාදේශීය වචනය ඇතුළත් කර ඇති බවට වග බලා ගන්න, තවදුරටත් විමසීමට එම වචනය භාවිතා කරන්න. පිළිතුර "නැත/නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" (NO/DK/Ref) නම්, Id10200 වෙත යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Having belly/abdominal pain can give a clue about an abdominal condition, and it may also have led to seeking medical treatment or pain relief. In some instances, the pain of a heart disorder (heart attack) may be felt or described as severe pain in the upper belly. Generally, this question focuses on sudden/acute belly pain. There may be a word native to the area to describe it. Make sure that local word is included in the translated version of the questionnaire, and use that word to probe further. If the answer is "No/Don't know/Refused to answer" (NO/DK/Ref), go to Id10200.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">බඩේ වේදනාව තිබීමෙන් බඩේ තත්ත්වය පිළිබඳ හෝඩුවාවක් ලබාගත හැකි අතර, වෛද්‍ය ප්‍රතිකාර හෝ වේදනාවට සහනයක් ලබාගැනීමට උත්සාහ කිරීමටද එය හේතු වන්නට ඇත. සමහර අවස්ථාවලදී, හදවතේ ආබාධයක (හෘදයාබාධයක) වේදනාව උඩු බඩේ ඇතිවන දැඩි වේදනාවක් ලෙස දැනෙන්නට හෝ විස්තර කෙරෙන්නට පුළුවන. සාමාන්‍යයෙන්, මෙම ප්‍රශ්නය අවධානය යොමු කරන්නේ හදිසියේ ඇතිවන බඩේ වේදනාව පිළිබඳවයි. එය විස්තර කිරීමට ප්‍රදේශයට ආවේණික වචනයක් තිබිය හැක. ප්‍රශ්නාවලියේ පරිවර්තනය කළ අනුවාදයට එම ප්‍රාදේශීය වචනය ඇතුළත් කර ඇති බවට වග බලා ගන්න, තවදුරටත් විමසීමට එම වචනය භාවිත කරන්න. පිළිතුර "නැත/නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම්, Id10200 වෙත යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The presence of abdominal pain can provide a clue about an abdominal condition, and it may also have led to seeking medical treatment or relief for the pain. In some cases, the pain of a heart disorder (heart attack) may be felt or described as severe pain in the upper abdomen. Generally, this question focuses on sudden-onset abdominal pain. There may be a local word specific to the area to describe it. Make sure that local word is included in the translated version of the questionnaire, and use that word to probe further. If the answer is "No/Don't know/Refused to answer", go to Id10200.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `NO/DK/Ref` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(NO/DK/Ref)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M308. `question / Id10195 / guidance_hint`
- **Item:** `question / Id10195 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The severity of the pain can help formulating the diagnosis. Severe pain that resulted in collapse and required medical assistance would be recorded as a positive response. Probe carefully, and ensure that a negative response is recorded only if there was some non specific, transient pain. Any direct response from the respondent as a "YES" even without  qualification should be recorded as such, and proceed with the following questions.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">වේදනාවේ ප්‍රබලතාවය රෝග විනිශ්චය කිරීමට උපකාරී වේ. සිහිසුන් වීමට හේතු වූ සහ වෛද්‍ය ආධාර අවශ්‍ය වූ දැඩි වේදනාව ස්ථිර/පක්ෂ පිළිතුරක් ලෙස සටහන් කරනු ලැබේ. හොඳින් විමසා බලන්න, තාවකාලික වූ සුළු වේදනාවක් පමණක් තිබුණේ නම් පමණක් සෘණාත්මක/නැත යන පිළිතුරක් සටහන් කිරීමට වග බලා ගන්න. වැඩිදුර පැහැදිලි කිරීමකින් තොරව වුවද පිළිතුරු දෙන පුද්ගලයා සෘජුවම "ඔව්" (YES) යැයි පැවසුවහොත්, එය එලෙසම සටහන් කර ඊළඟ ප්‍රශ්න වෙත යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The intensity of the pain helps in making a diagnosis. Severe pain that caused incapacitation/unconsciousness and required medical aid is recorded as an affirmative/positive answer. Probe carefully, and take care to record a negative/no answer only if there was merely mild pain that was temporary. Even without further explanation, if the respondent directly says "Yes" (YES), record it as such and proceed to the next questions.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">වේදනාවේ ප්‍රබලතාවය රෝග විනිශ්චය කිරීමට උපකාරී වේ. එදිනෙදා කටයුතු කරගත නොහැකි තරමට දුර්වල වූ සහ වෛද්‍ය ආධාර අවශ්‍ය වූ දැඩි වේදනාව ධනාත්මක පිළිතුරක් ලෙස සටහන් කරනු ලැබේ. හොඳින් විමසා බලන්න, තාවකාලික වූ සුළු වේදනාවක් පමණක් තිබුණේ නම් පමණක් "නැත" යන පිළිතුරක් සටහන් කිරීමට වග බලා ගන්න. වැඩිදුර පැහැදිලි කිරීමකින් තොරව වුවද පිළිතුරු දෙන පුද්ගලයා සෘජුවම "ඔව්" යැයි පැවසුවහොත්, එය එලෙසම සටහන් කර ඊළඟ ප්‍රශ්න වෙත යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The severity of the pain helps in making a diagnosis. Severe pain that was debilitating enough to prevent daily activities and required medical assistance is recorded as a positive answer. Probe carefully, and make sure to record an answer of "No" only if there was merely a mild, temporary pain. Even without further explanation, if the respondent directly says "Yes", record it as such and proceed to the next questions.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `YES` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(YES)'; note 'සිහිසුන් වීමට හේතු වූ' literally says 'caused loss of consciousness' (check if original English was 'incapacitating').) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M309. `question / Id10200 / hint`
- **Item:** `question / Id10200 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
A more than usual protruding abdomen presents as an expansion of the whole abdomen. A protruding abdomen is different from an abdominal mass that shows as a localised enlargement in the abdomen.
~~~
- **Previous Text:**
~~~text
සාමාන්‍ය ප්‍රමාණයට වඩා ඉදිරියට නෙරා ආ බඩක් යනු මුළු බඩම එකවර විශාල වීමක් ලෙස පෙන්නුම් කරයි. නෙරා ආ බඩක් යනු බඩේ එක් තැනක පමණක් ඇතිවන ගෙඩියක් හෝ තද ගැටිත්තක් (abdominal mass) වැනි තත්ත්වයකට වඩා වෙනස් දෙයකි.
~~~
- **Blind Back-Translation (Before):**
~~~text
An abdomen protruding forward more than normal appears as an enlargement of the whole abdomen at once. A protruding abdomen is something different from a condition like a lump or hard mass (abdominal mass) occurring in only one place of the abdomen.
~~~
- **Corrected Text:**
~~~text
සාමාන්‍ය ප්‍රමාණයට වඩා ඉදිරියට නෙරා ආ බඩක් යනු මුළු බඩම එකවර විශාල වීමක් ලෙස පෙන්නුම් කරයි. නෙරා ආ බඩක් යනු බඩේ එක් තැනක පමණක් ඇතිවන ගෙඩියක් හෝ තද ගැටිත්තක් වැනි තත්ත්වයකට වඩා වෙනස් දෙයකි.
~~~
- **Verified Back-Translation (After):**
~~~text
A more than normal protruding abdomen appears as an enlargement of the entire abdomen all at once. A protruding abdomen is different from a condition such as a mass or hard lump occurring in only one spot of the abdomen.
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `abdominal, mass` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical English `(abdominal mass)`.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M310. `question / Id10202 / label`
- **Item:** `question / Id10202 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10202) [Enter how long before death (s)he had a more than usually protruding abdomen in months]:`
- **Previous Text:** `(Id10202) [මරණයට කොපමණ කාලයකට පෙර ඔහුට/ඇයට සාමාන්‍ය ප්‍රමාණයට වඩා ඉදිරියට නෙරා ආ බඩක් තිබුණේද යන්න මාස වලින් ඇතුළත් කරන්න]:`
- **Blind Back-Translation (Before):** `(Id10202) [Enter in months how long before death he/she had a belly protruding forward more than normal]:`
- **Corrected Text:** `(Id10202) [මරණයට පෙර ඔහුට/ඇයට සාමාන්‍ය ප්‍රමාණයට වඩා ඉදිරියට නෙරා ආ බඩක් කොපමණ කාලයක් තිබුණේද යන්න මාසවලින් ඇතුළත් කරන්න]:`
- **Verified Back-Translation (After):** `(Id10202) [Enter in months how long before death he/she had a more than normal protruding abdomen]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10201_unit` and `Id10201_a` ask duration (`'මරණයට පෙර ... කොපමණ කාලයක් තිබුණේද'`), whereas `Id10202` switches to onset (`'මරණයට කොපමණ කාලයකට පෙර ... තිබුණේද'`). Align to duration in months (`'මරණයට පෙර ඔහුට/ඇයට සාමාන්‍ය ප්‍රමාණයට වඩා ඉදිරියට නෙරා ආ බඩක් කොපමණ කාලයක් තිබුණේද යන්න මාස වලින් ඇතුළත් කරන්න'`). (BT note: මරණයට කොපමණ කාලයකට පෙර literally reads 'how long before death' (onset) rather than 'for how long' (duration, මරණයට පෙර කොපමණ කාලයක්).) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M311. `question / Id10204 / hint`
- **Item:** `question / Id10204 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Abdominal mass is a localized swelling or enlargement in one area of the abdomen.`
- **Previous Text:** `බඩේ ඇතිවන ගෙඩියක් (abdominal mass) යනු බඩේ එක් ප්‍රදේශයක ඇතිවන යම් ඉදිමීමක් හෝ විශාල වීමකි.`
- **Blind Back-Translation (Before):** `A lump occurring in the abdomen (abdominal mass) is some swelling or enlargement occurring in one area of the abdomen.`
- **Corrected Text:** `බඩේ ඇතිවන ගෙඩියක් (තද ගැටිත්තක්) යනු බඩේ එක් ප්‍රදේශයක ඇතිවන යම් ඉදිමීමක් හෝ විශාල වීමකි.`
- **Verified Back-Translation (After):** `A mass (hard lump) occurring in the abdomen is a certain swelling or enlargement occurring in one area of the abdomen.`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `abdominal, mass` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical English `(abdominal mass)`.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M312. `question / Id10204 / guidance_hint`
- **Item:** `question / Id10204 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Abdominal mass is a localized swelling or enlargement in one area of the abdomen. This may not be seen visibly by respondents, and may only be reported by the deceased to his relatives, as a sense of heaviness or discomfort. Often, there could have been an attempt to seek medical care, which could be recalled by relatives. In which case, there is potential for availability of a diagnosis which may be recalled by the respondent. If there is a positive response, probe carefully, and remember to come back to this issue during enquiry about health records in Section 9, and record all relevant details on health care access and diagnostic information in that section. If the answer is "NO/DK/Ref", skip to Id10207.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">බඩේ ඇතිවන ගෙඩියක් (abdominal mass) යනු බඩේ එක් ප්‍රදේශයක ඇතිවන යම් ඉදිමීමක් හෝ විශාල වීමකි. මෙය පිළිතුරු දෙන පුද්ගලයාට පිටතින් නොපෙනෙන්නට ඉඩ ඇති අතර, මියගිය පුද්ගලයා විසින් බර ගතියක් හෝ අපහසුතාවයක් ලෙස සිය ඥාතීන්ට පවසා තිබෙන්නට පමණක් පුළුවන. බොහෝවිට, වෛද්‍ය ප්‍රතිකාර ලබා ගැනීමට උත්සාහ කර තිබෙන්නට හැකි අතර, එය ඥාතීන්ට මතක තිබිය හැක. එවැනි අවස්ථාවකදී, පිළිතුරු දෙන පුද්ගලයාට මතක ඇති රෝග විනිශ්චයක් තිබීමේ හැකියාවක් පවතී. 'ඔව්' යනුවෙන් පිළිතුරක් ලැබුණහොත්, ප්‍රවේශමෙන් වැඩිදුර විමසන්න, තවද 9 වන කොටසේ සෞඛ්‍ය වාර්තා ගැන විමසීමේදී මෙම කරුණ වෙත නැවත පැමිණීමට මතක තබා ගන්න, එමෙන්ම සෞඛ්‍ය සේවා ලබා ගැනීම සහ රෝග විනිශ්චය පිළිබඳ තොරතුරු සම්බන්ධ සියලු අදාළ තොරතුරු එම කොටසේ සටහන් කරන්න. පිළිතුර "නැත/නොදනී/ප්‍රතික්ෂේප කළා" නම්, Id10207 වෙත යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">A lump/mass occurring in the belly (abdominal mass) is some swelling or enlargement occurring in one region of the belly. This may not be visible externally to the respondent, and might only have been told by the deceased person to their relatives as a feeling of heaviness or discomfort. Often, medical treatment may have been sought, which relatives might remember. In such a case, there is a possibility of a diagnosis existing that the respondent remembers. If a 'Yes' answer is received, probe further carefully, and remember to return to this point when asking about health records in Section 9, and record all relevant information regarding health service utilization and diagnostic information in that section. If the answer is "No/Don't know/Refused", go to Id10207.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">බඩේ ඇතිවන ගෙඩියක් (තද ගැටිත්තක්) යනු බඩේ එක් ප්‍රදේශයක ඇතිවන යම් ඉදිමීමක් හෝ විශාල වීමකි. මෙය පිළිතුරු දෙන පුද්ගලයාට පිටතින් නොපෙනෙන්නට ඉඩ ඇති අතර, මියගිය පුද්ගලයා විසින් බර ගතියක් හෝ අපහසුතාවයක් ලෙස සිය ඥාතීන්ට පවසා තිබෙන්නට පමණක් පුළුවන. බොහෝවිට, වෛද්‍ය ප්‍රතිකාර ලබා ගැනීමට උත්සාහ කර තිබෙන්නට හැකි අතර, එය ඥාතීන්ට මතක තිබිය හැක. එවැනි අවස්ථාවකදී, පිළිතුරු දෙන පුද්ගලයාට මතක ඇති රෝග විනිශ්චයක් තිබීමේ හැකියාවක් පවතී. "ඔව්" යනුවෙන් පිළිතුරක් ලැබුණහොත්, ප්‍රවේශමෙන් වැඩිදුර විමසන්න, තවද 9 වන කොටසේ සෞඛ්‍ය වාර්තා ගැන විමසීමේදී මෙම කරුණ වෙත නැවත පැමිණීමට මතක තබා ගන්න, එමෙන්ම සෞඛ්‍ය සේවා ලබා ගැනීම සහ රෝග විනිශ්චය පිළිබඳ තොරතුරු සම්බන්ධ සියලු අදාළ තොරතුරු එම කොටසේ සටහන් කරන්න. පිළිතුර "නැත/නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම්, Id10207 වෙත යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">A mass (hard lump) occurring in the abdomen is a certain swelling or enlargement occurring in one area of the abdomen. This may not be externally visible to the respondent, and may only have been mentioned by the deceased person to their relatives as a feeling of heaviness or discomfort. Often, medical treatment may have been sought, which relatives might remember. In such a case, it is possible that there is a diagnosis that the respondent remembers. If an answer of "Yes" is received, probe further carefully, and remember to come back to this point when asking about health records in Section 9, and record all relevant information regarding healthcare seeking and diagnostic information in that section. If the answer is "No/Don't know/Refused to answer", go to Id10207.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `abdominal, mass` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(abdominal mass)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M313. `question / Id10209_units / label`
- **Item:** `question / Id10209_units / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10209_units) How long before death did s/he have a stiff or painful neck?`
- **Previous Text:** `(Id10209_units) මරණයට කොපමණ කලකට පෙර ඔහුට/ඇයට බෙල්ල තද වීමක් හෝ බෙල්ලේ වේදනාවක් තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10209_units) How long before death did he/she have a stiff neck or neck pain?`
- **Corrected Text:** `(Id10209_units) මරණයට පෙර කොපමණ කාලයක් ඔහුට/ඇයට බෙල්ල තද වීමක් හෝ බෙල්ලේ වේදනාවක් තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10209_units) For how long before death did he/she have a stiff neck or neck pain?`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10209_units|hint`, `Id10209_a`, `Id10209_b`, and `Id10209` all measure duration of stiff/painful neck prior to death (`'මරණයට පෙර ... තිබූ කාලය / දින කීයක්'`), whereas `Id10209_units|label` asks onset (`'මරණයට කොපමණ කලකට පෙර'` = 'how long before death'). Align to `'මරණයට පෙර කොපමණ කාලයක් ඔහුට/ඇයට බෙල්ල තද වීමක් හෝ බෙල්ලේ වේදනාවක් තිබුණාද?'`. (BT note: මරණයට කොපමණ කලකට පෙර asks onset ('how long before death') whereas Id10209_a/b/Id10209 ask duration ('for how long before death').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M314. `question / Id10216_units / hint`
- **Item:** `question / Id10216_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the unconsciousness start less than 6 hours before death (interviewer to enter 5 hours), did it start between 6 and 23 hours (interviewer to enter 23 hours); or did it start at least 24 hours before death (interviewer to enter 1 day)?  Enter 1 unit only: 0-23 hours or 1-99 days. 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ මතක් කරන්න: සිහි නැති වීම ආරම්භ වූයේ මරණයට පැය 6 කට පෙරද (සම්මුඛ පරීක්ෂක පැය 5 ක් ලෙස ඇතුළත් කළ යුතුය), එය පැය 6 ත් 23 ත් අතර කාලයකදී ආරම්භ වූයේද (සම්මුඛ පරීක්ෂක පැය 23 ක් ලෙස ඇතුළත් කළ යුතුය); නැතහොත් එය මරණයට අවම වශයෙන් පැය 24 කට පෙර ආරම්භ වූයේද (සම්මුඛ පරීක්ෂක දින 1 ක් ලෙස ඇතුළත් කළ යුතුය)? එක් ඒකකයක් පමණක් ඇතුළත් කරන්න: පැය 0-23 හෝ දින 1-99. සති 1 = දින 7.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent cannot answer, prompt like this: Did loss of consciousness start 6 hours before death (interviewer should enter as 5 hours), did it start at a time between 6 and 23 hours (interviewer should enter as 23 hours); or did it start at least 24 hours before death (interviewer should enter as 1 day)? Enter only one unit: 0-23 hours or 1-99 days. 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ මතක් කරන්න: සිහි නැති වීම ආරම්භ වූයේ මරණයට පැය 6කට වඩා අඩු කාලයකට පෙරද (සම්මුඛ පරීක්ෂක පැය 5ක් ලෙස ඇතුළත් කළ යුතුය), එය පැය 6ත් 23ත් අතර කාලයකදී ආරම්භ වූයේද (සම්මුඛ පරීක්ෂක පැය 23ක් ලෙස ඇතුළත් කළ යුතුය); නැතහොත් එය මරණයට අවම වශයෙන් පැය 24කට පෙර ආරම්භ වූයේද (සම්මුඛ පරීක්ෂක දින 1ක් ලෙස ඇතුළත් කළ යුතුය)? එක් ඒකකයක් පමණක් ඇතුළත් කරන්න: පැය 0-23 හෝ දින 1-99. සති 1 = දින 7.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent is unable to answer, prompt as follows: Did unconsciousness start less than 6 hours before death (interviewer should enter 5 hours), did it start within a period between 6 and 23 hours (interviewer should enter 23 hours); or did it start at least 24 hours before death (interviewer should enter 1 day)? Enter one unit only: 0-23 hours or 1-99 days. 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Dropped `'less than'` (`<`) comparator: `'සිහි නැති වීම ආරම්භ වූයේ මරණයට පැය 6 කට පෙරද'` literally asks 'Did unconsciousness start 6 hours before death (enter 5 hours)?', omitting `'වඩා අඩු කාලයකට පෙර'` ('LESS THAN 6 hours before death') and colliding with `'පැය 6 ත් 23 ත් අතර'` ('between 6 and 23 hours'). VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M315. `question / Id10216_units / guidance_hint`
- **Item:** `question / Id10216_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Select the best unit according to the response – hours or days. A valid response is between 0–23 hours or 1–99 days. Use 1 week = 7 days. A likely response is less than 99 days. If the response given was greater than 99 days, confirm the response, and enter “99”. If the respondent can’t recall when the unconsciousness started, prompt and record according to what is medically relevant to capture. If the unconsciousness started: </span>
<span style="color:blue">● less than 6 hours before death - interviewer to enter 5 hours;</span>
<span style="color:blue">● between 6 and 23 hours before death – interviewer to enter 23 hours;</span>
<span style="color:blue">● at least 24 hours before death – interviewer to enter 1 day.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ලැබෙන පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න – පැය හෝ දින. වලංගු පිළිතුරක් වන්නේ පැය 0–23 හෝ දින 1–99 අතර වේ. සති 1 = දින 7 ලෙස යොදාගන්න. බොහෝ විට ලැබිය හැකි පිළිතුර දින 99 ට අඩු අගයකි. ලබා දුන් පිළිතුර දින 99 ට වඩා වැඩි නම්, එම පිළිතුර තහවුරු කරගෙන “99” ඇතුළත් කරන්න. සිහි නැති වීම ආරම්භ වූයේ කවදාදැයි පිළිතුරු දෙන පුද්ගලයාට මතක් කරගත නොහැකි නම්, මතක් කර දී වෛද්‍යමය වශයෙන් වැදගත් වන කරුණු සටහන් කරගන්න. සිහි නැති වීම ආරම්භ වූයේ: </span>
<span style="color:blue">● මරණයට පැය 6 කට පෙර නම් - සම්මුඛ පරීක්ෂක පැය 5 ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● මරණයට පැය 6 ත් 23 ත් අතර පෙර නම් – සම්මුඛ පරීක්ෂක පැය 23 ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● මරණයට අවම වශයෙන් පැය 24 කට පෙර නම් – සම්මුඛ පරීක්ෂක දින 1 ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the most appropriate unit according to the answer received – hours or days. A valid answer is between 0–23 hours or 1–99 days. Use 1 week = 7 days. Mostly a likely answer is a value less than 99 days. If the given answer is more than 99 days, confirm that answer and enter “99”. If the respondent cannot recall when unconsciousness started, prompt and record medically important points. If unconsciousness started: </span>
<span style="color:blue">● 6 hours before death [literally '6 hours before death', missing 'less than'!] - the interviewer should enter as 5 hours;</span>
<span style="color:blue">● Between 6 and 23 hours before death – the interviewer should enter as 23 hours;</span>
<span style="color:blue">● At least 24 hours before death – the interviewer should enter as 1 day.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ලැබෙන පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න – පැය හෝ දින. වලංගු පිළිතුරක් වන්නේ පැය 0–23 හෝ දින 1–99 අතර වේ. සති 1 = දින 7 ලෙස යොදාගන්න. බොහෝ විට ලැබිය හැකි පිළිතුර දින 99ට අඩු අගයකි. ලබා දුන් පිළිතුර දින 99ට වඩා වැඩි නම්, එම පිළිතුර තහවුරු කරගෙන “99” ඇතුළත් කරන්න. සිහි නැති වීම ආරම්භ වූයේ කවදාදැයි පිළිතුරු දෙන පුද්ගලයාට මතක් කරගත නොහැකි නම්, මතක් කර දී වෛද්‍යමය වශයෙන් වැදගත් වන කරුණු සටහන් කරගන්න. සිහි නැති වීම ආරම්භ වූයේ: </span>
<span style="color:blue">● මරණයට පැය 6කට වඩා අඩු කාලයකට පෙර නම් - සම්මුඛ පරීක්ෂක පැය 5ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● මරණයට පැය 6ත් 23ත් අතර පෙර නම් – සම්මුඛ පරීක්ෂක පැය 23ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● මරණයට අවම වශයෙන් පැය 24කට පෙර නම් – සම්මුඛ පරීක්ෂක දින 1ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the most appropriate unit according to the answer received – hours or days. A valid answer is between 0–23 hours or 1–99 days. Use 1 week = 7 days. Most likely the answer is less than 99 days. If the answer given is more than 99 days, confirm that answer and enter “99”. If the respondent cannot recall when unconsciousness started, prompt and record the medically important facts. If unconsciousness started: </span>
<span style="color:blue">● Less than 6 hours before death - the interviewer should enter 5 hours;</span>
<span style="color:blue">● Between 6 and 23 hours before death – the interviewer should enter 23 hours;</span>
<span style="color:blue">● At least 24 hours before death – the interviewer should enter 1 day.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Dropped `'less than'` (`<`) comparator in first bullet: `'● මරණයට පැය 6 කට පෙර නම්'` says 'if 6 hours before death (enter 5 hours)' instead of 'if LESS THAN 6 hours before death' (`'මරණයට පැය 6 කට වඩා අඩු කාලයකට පෙර නම්'`), colliding with bullet 2 (`'පැය 6 ත් 23 ත් අතර'`). (BT note: THRESHOLD OMISSION in bullet 1: 'මරණයට පැය 6 කට පෙර නම්' says 'if 6 hours before death' (omits 'less than' / 'වඩා අඩු කාලයකට පෙර'!).) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M316. `question / Id10216_a / guidance_hint`
- **Item:** `question / Id10216_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Select the best unit according to the response – hours or days. A valid response is between 0–23 hours or 1–99 days. Use 1 week = 7 days. A likely response is less than 99 days. If the response given was greater than 99 days, confirm the response, and enter “99”. If the respondent can’t recall when the unconsciousness started, prompt and record according to what is medically relevant to capture. If the unconsciousness started:</span>
<span style="color:blue">● less than 6 hours before death - interviewer to enter 5 hours;</span>
<span style="color:blue">● between 6 and 23 hours before death – interviewer to enter 23 hours;</span>
<span style="color:blue">● at least 24 hours before death – interviewer to enter 1 day.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න – පැය හෝ දින. වලංගු පිළිතුරක් වන්නේ පැය 0–23 හෝ දින 1–99 අතර වේ. සති 1 = දින 7 ලෙස සලකන්න. බොහෝ විට ලැබිය හැකි පිළිතුර දින 99කට අඩු අගයකි. ලබා දුන් පිළිතුර දින 99කට වඩා වැඩි නම්, එම පිළිතුර තහවුරු කරගෙන “99” ඇතුළත් කරන්න. සිහි නැති වීම ආරම්භ වූයේ කවදාදැයි පිළිතුරු දෙන පුද්ගලයාට මතක නැතිනම්, විමසා බලා වෛද්‍යමය වශයෙන් වැදගත් වන පරිදි සටහන් කරන්න. සිහි නැති වීම ආරම්භ වූයේ:</span>
<span style="color:blue">● මරණයට පැය 6කට පෙර නම් - සම්මුඛ පරීක්ෂක විසින් පැය 5ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● මරණයට පැය 6ත් 23ත් අතර කාලයකට පෙර නම් – සම්මුඛ පරීක්ෂක විසින් පැය 23ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● මරණයට අවම වශයෙන් පැය 24කට පෙර නම් – සම්මුඛ පරීක්ෂක විසින් දින 1ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the most appropriate unit according to the answer – hours or days. A valid answer is between 0–23 hours or 1–99 days. Treat 1 week = 7 days. Mostly a likely answer is a value less than 99 days. If the given answer is more than 99 days, confirm that answer and enter “99”. If the respondent does not remember when unconsciousness started, probe and record as medically important. If unconsciousness started:</span>
<span style="color:blue">● 6 hours before death [literally '6 hours before death', missing 'less than'!] - the interviewer should enter as 5 hours;</span>
<span style="color:blue">● Between 6 and 23 hours before death – the interviewer should enter as 23 hours;</span>
<span style="color:blue">● At least 24 hours before death – the interviewer should enter as 1 day.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න – පැය හෝ දින. වලංගු පිළිතුරක් වන්නේ පැය 0–23 හෝ දින 1–99 අතර වේ. සති 1 = දින 7 ලෙස සලකන්න. බොහෝ විට ලැබිය හැකි පිළිතුර දින 99කට අඩු අගයකි. ලබා දුන් පිළිතුර දින 99කට වඩා වැඩි නම්, එම පිළිතුර තහවුරු කරගෙන “99” ඇතුළත් කරන්න. සිහි නැති වීම ආරම්භ වූයේ කවදාදැයි පිළිතුරු දෙන පුද්ගලයාට මතක් කරගත නොහැකි නම්, විමසා බලා වෛද්‍යමය වශයෙන් වැදගත් වන පරිදි සටහන් කරන්න. සිහි නැති වීම ආරම්භ වූයේ:</span>
<span style="color:blue">● මරණයට පැය 6කට වඩා අඩු කාලයකට පෙර නම් - සම්මුඛ පරීක්ෂක විසින් පැය 5ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● මරණයට පැය 6ත් 23ත් අතර කාලයකට පෙර නම් – සම්මුඛ පරීක්ෂක විසින් පැය 23ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● මරණයට අවම වශයෙන් පැය 24කට පෙර නම් – සම්මුඛ පරීක්ෂක විසින් දින 1ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the most appropriate unit according to the answer – hours or days. A valid answer is between 0–23 hours or 1–99 days. Treat 1 week = 7 days. Most likely the answer is less than 99 days. If the answer given is more than 99 days, confirm that answer and enter “99”. If the respondent cannot recall when unconsciousness started, probe and record as medically important. If unconsciousness started:</span>
<span style="color:blue">● Less than 6 hours before death - the interviewer should enter 5 hours;</span>
<span style="color:blue">● Between 6 and 23 hours before death – the interviewer should enter 23 hours;</span>
<span style="color:blue">● At least 24 hours before death – the interviewer should enter 1 day.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Dropped `'less than'` (`<`) comparator in first bullet: `'● මරණයට පැය 6කට පෙර නම්'` says 'if 6 hours before death (enter 5 hours)' instead of 'if LESS THAN 6 hours before death' (`'මරණයට පැය 6කට වඩා අඩු කාලයකට පෙර නම්'`). (BT note: THRESHOLD OMISSION in bullet 1: 'මරණයට පැය 6කට පෙර නම්' omits 'less than' (< 6 hours).) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M317. `question / Id10217 / label`
- **Item:** `question / Id10217 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10217) Did the unconsciousness start suddenly, quickly (at least within a single day)?`
- **Previous Text:** `(Id10217) සිහි නැති වීම එකවරම, ඉක්මනින් (අවම වශයෙන් එකම දවසක් ඇතුළත) ආරම්භ වුණාද?`
- **Blind Back-Translation (Before):** `(Id10217) Did unconsciousness start all at once, quickly (at least within a single day)?`
- **Corrected Text:** `(Id10217) සිහි නැති වීම එකවරම, ඉක්මනින් (උපරිම වශයෙන් එක් දිනක් ඇතුළත) ආරම්භ වුණාද?`
- **Verified Back-Translation (After):** `(Id10217) Did unconsciousness start suddenly, quickly (within at most one day)?`
- **Clinical / Verbal Autopsy Rationale:** Comparator direction inversion from literal translation of WHO source typo `'at least within a single day'`: `'අවම වශයෙන් එකම දවසක් ඇතුළත'` ('AT LEAST within a single day') contradicts `'එකවරම, ඉක්මනින්'` ('suddenly, quickly') and `Id10217|guidance_hint` (`'උපරිම වශයෙන් දිනක් ඇතුළත'` = 'within at most a single day'). Use `'උපරිම වශයෙන් එක් දිනක් ඇතුළත'`. VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M318. `question / Id10220 / label`
- **Item:** `question / Id10220 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10220) Did (s)he experience any generalized convulsions?`
- **Previous Text:** `(Id10220) එතුමාට/එතුමියට මුළු සිරුරටම බලපාන වලිප්පුව (ගැස්ම) තත්ත්වයක් ඇති වුණාද?`
- **Blind Back-Translation (Before):** `(Id10220) Did he/she (honorific) develop convulsions/fits (jerking) affecting the whole body?`
- **Corrected Text:** `(Id10220) ඔහුට/ඇයට මුළු සිරුරටම බලපාන වලිප්පුව හෝ ඇඟ ගැස්සීමක් (ෆිට් එකක්) ඇති වුණාද?`
- **Verified Back-Translation (After):** `(Id10220) Did he/she have convulsions or body jerking (a fit) affecting the whole body?`
- **Clinical / Verbal Autopsy Rationale:** Inappropriate adult high-honorific pronoun on child-eligible question: switches from `'ඔහුට/ඇයට'` to high-status adult `'එතුමාට/එතුමියට'`, which is unnatural and jarring when asked about a deceased infant or young child! Use `'ඔහුට/ඇයට'` and clear acute generalized fits phrasing (`'මුළු සිරුරටම බලපාන වලිප්පුව හෝ ඇඟ ගැස්සීමක් (ෆිට් එකක්)'`). (BT note: Uses adult high-honorific 'එතුමාට/එතුමියට' (unnatural if asked about children/infants) and specifies 'affecting the whole body' (මුළු සිරුරටම බලපාන).) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M319. `question / Id10220 / hint`
- **Item:** `question / Id10220 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:**
~~~text
Convulsions are rapid twitching or jerking movements of the whole body (i.e. both arms and both legs), which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements.
~~~
- **Previous Text:**
~~~text
වලිප්පුව (ගැස්ම) යනු මුළු සිරුරේම (එනම් අත් දෙකේම සහ කකුල් දෙකේම) සිදුවන වේගවත් ගැස්මක් හෝ වෙව්ලීමක් වන අතර, එය බොහෝ විට සිහි නැති වීම සමඟ පහව යයි. වලිප්පුව (ගැස්ම) සඳහා සාමාන්‍ය ව්‍යවහාරයේදී 'ෆිට් එක' (fits) යැයි කියනු ලබන අතර, එවැනි ගැස්ම සඳහා ප්‍රදේශයට ආවේණික වචනයක්ද තිබිය හැක.
~~~
- **Blind Back-Translation (Before):**
~~~text
Convulsions (jerking) are a rapid jerking or trembling occurring in the whole body (that is, in both arms and both legs), and it often subsides/goes away with loss of consciousness. In common usage convulsions (jerking) are called 'a fit' (fits), and there may also be a word indigenous to the area for such jerking.
~~~
- **Corrected Text:**
~~~text
වලිප්පුව (ඇඟ ගැස්සීම) යනු මුළු සිරුරේම (එනම් අත් දෙකේම සහ කකුල් දෙකේම) සිදුවන වේගවත් ගැස්මක් හෝ වෙව්ලීමක් වන අතර, බොහෝ විට ඉන් අනතුරුව රෝගියා සිහි නැති තත්ත්වයකට පත් වෙමින් ගැස්ම නතර වේ. වලිප්පුව සඳහා සාමාන්‍ය ව්‍යවහාරයේදී 'ෆිට් එක' යැයි කියනු ලබන අතර, එවැනි ගැස්ම සඳහා ප්‍රදේශයට ආවේණික වචනයක්ද තිබිය හැක.
~~~
- **Verified Back-Translation (After):**
~~~text
Convulsions (body jerking) are rapid jerking or shaking occurring in the whole body (i.e., both arms and both legs), often stopping with the patient falling into an unconscious state afterwards. In common parlance, convulsions are called a 'fit', and there may also be a local word specific to the area for such jerking.
~~~
- **Clinical / Verbal Autopsy Rationale:** Clinical distortion of post-ictal unconsciousness + raw English `'(fits)'`: `'එය බොහෝ විට සිහි නැති වීම සමඟ පහව යයි'` ('it often subsides/passes away with loss of consciousness') sounds as if unconsciousness relieves the problem; clarify that convulsions often end with the person falling unconscious (`'බොහෝ විට ඉන් අනතුරුව රෝගියා සිහි නැති තත්ත්වයකට පත් වෙමින් ගැස්ම නතර වේ'`) and replace `'(fits)'` with `'ෆිට් එක'`. VA impact: Purges legacy-font mojibake, separates acute fits from chronic epilepsy, restores exact symptom labels, and distinguishes MCCOD from civil registration. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M320. `question / Id10220 / guidance_hint`
- **Item:** `question / Id10220 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question refers to convulsions that affect the whole body, i.e. both arms and both legs, with considerable jerking, and usually subsiding in unconsciousness. In other forms, convulsions affect only one or two limbs, or sometimes only affect the eyeballs/face/clenching or chattering of teeth etc. This question refers only to convulsions affecting the whole body, so clarify this aspect, and record the response accordingly. Convulsions are rapid twitching or jerking movements of parts of the limbs or sometimes entire limbs, which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements. Appearance of such fits is indicative of certain illnesses, including epilepsy, and other diseases which cause abnormal levels of chemicals in the blood which causes fits. If necessary, demonstrate the convulsive movements of limbs (and eyeballs), and record the response accordingly. If "NO/DK/Ref", skip to Id10223.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නයෙන් අදහස් කරන්නේ මුළු සිරුරටම, එනම් අත් දෙකට සහ කකුල් දෙකටම බලපාන, දැඩි ගැස්මක් සහිත සහ සාමාන්‍යයෙන් සිහි නැති වීම සමඟ නතර වන වලිප්පුව (ගැස්ම) තත්ත්වයයි. අනෙකුත් ආකාරවලදී, වලිප්පුව (ගැස්ම) බලපාන්නේ අතපය එකකට හෝ දෙකකට පමණක් වන අතර, සමහර විට ඇස්බෝල/මුහුණ/දත් පූට්ටු වීම හෝ දත් කිරි කෑම ආදියට පමණක් බලපායි. මෙම ප්‍රශ්නයෙන් අදහස් කරන්නේ මුළු සිරුරටම බලපාන වලිප්පුව (ගැස්ම) පමණක් බැවින්, එම කරුණ පැහැදිලි කරගෙන ඊට අදාළව පිළිතුර සටහන් කරන්න. වලිප්පුව (ගැස්ම) යනු අතපය කොටස්වල හෝ සමහර විට මුළු අතපයෙහිම සිදුවන වේගවත් ගැස්මක් හෝ වෙව්ලීමක් වන අතර, එය බොහෝ විට සිහි නැති වීම සමඟ පහව යයි. වලිප්පුව (ගැස්ම) සඳහා සාමාන්‍යයෙන් භාවිත වන වචනය 'ෆිට් එක' (fits) වන අතර, එවැනි ගැස්ම සඳහා ප්‍රදේශයට ආවේණික වචනද තිබිය හැක. මෙවැනි තත්ත්වයන් ඇතිවීම අපස්මාරය ඇතුළු ඇතැම් රෝග හෝ ලේ (රුධිරය) තුළ අසාමාන්‍ය රසායනික මට්ටම් ඇති කරන වෙනත් රෝග නිසා ඇති විය හැක. අවශ්‍ය නම්, අත් පා (සහ ඇස්බෝල) ගැහෙන ආකාරය පෙන්වා දී පිළිතුර සටහන් කරන්න. "නැත/නොදනී/ප්‍රතික්ෂේප කළේ නම්", Id10223 වෙත යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">What is meant by this question is a convulsion (seizure/jerk) condition affecting the whole body, i.e. both arms and both legs, with severe jerking and usually stopping with loss of consciousness. In other forms, convulsions affect only one or two limbs, and sometimes affect only eyeballs/face/lockjaw or teeth grinding, etc. Because this question means only generalized convulsions affecting the whole body, clarify that point and record the answer accordingly. Convulsions are rapid jerking or shaking occurring in parts of limbs or sometimes whole limbs, which often subside with loss of consciousness. A word commonly used for convulsions is 'fit eka' (fits), and there may also be words native to the area for such jerking. Occurrence of such conditions can be caused by certain diseases including epilepsy or other diseases causing abnormal chemical levels in the blood. If necessary, demonstrate how limbs (and eyeballs) shake and record the answer. If "No/Don't know/Refused", go to Id10223.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නයෙන් අදහස් කරන්නේ මුළු සිරුරටම, එනම් අත් දෙකට සහ කකුල් දෙකටම බලපාන, දැඩි ගැස්මක් සහිත සහ සාමාන්‍යයෙන් ඉන් අනතුරුව සිහි නැති තත්ත්වයකට පත් වෙමින් නතර වන වලිප්පුව (ඇඟ ගැස්සීම) තත්ත්වයයි. අනෙකුත් ආකාරවලදී, වලිප්පුව (ගැස්ම) බලපාන්නේ අතපය එකකට හෝ දෙකකට පමණක් වන අතර, සමහර විට ඇස්බෝල/මුහුණ/දත් පූට්ටු වීම හෝ දත් කිරි කෑම ආදියට පමණක් බලපායි. මෙම ප්‍රශ්නයෙන් අදහස් කරන්නේ මුළු සිරුරටම බලපාන වලිප්පුව (ගැස්ම) පමණක් බැවින්, එම කරුණ පැහැදිලි කරගෙන ඊට අදාළව පිළිතුර සටහන් කරන්න. වලිප්පුව (ගැස්ම) යනු අතපය කොටස්වල හෝ සමහර විට මුළු අතපයෙහිම සිදුවන වේගවත් ගැස්මක් හෝ වෙව්ලීමක් වන අතර, බොහෝ විට ඉන් අනතුරුව රෝගියා සිහි නැති තත්ත්වයකට පත් වෙමින් ගැස්ම නතර වේ. වලිප්පුව (ගැස්ම) සඳහා සාමාන්‍යයෙන් භාවිත වන වචනය 'ෆිට් එක' වන අතර, එවැනි ගැස්ම සඳහා ප්‍රදේශයට ආවේණික වචනද තිබිය හැක. මෙවැනි තත්ත්වයන් ඇතිවීම අපස්මාරය ඇතුළු ඇතැම් රෝග හෝ ලේ (රුධිරය) තුළ අසාමාන්‍ය රසායනික මට්ටම් ඇති කරන වෙනත් රෝග නිසා ඇති විය හැක. අවශ්‍ය නම්, අත් පා (සහ ඇස්බෝල) ගැහෙන ආකාරය පෙන්වා දී පිළිතුර සටහන් කරන්න. "නැත/නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම්, Id10223 වෙත යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question refers to convulsions (body jerking) affecting the whole body, i.e., both arms and both legs, with severe jerking and usually ending with falling into an unconscious state afterwards. In other forms, convulsions (jerking) affect only one or two limbs, and sometimes affect only eyeballs/face/jaw locking or teeth grinding, etc. Since this question refers only to convulsions (jerking) affecting the whole body, clarify that point and record the answer accordingly. Convulsions (jerking) are rapid jerking or shaking occurring in parts of limbs or sometimes whole limbs, often stopping with the patient falling into an unconscious state afterwards. The commonly used word for convulsions (jerking) is 'fit', and there may also be local words specific to the area for such jerking. Such conditions can be caused by certain diseases including epilepsy, or other diseases causing abnormal chemical levels in the blood. If necessary, demonstrate how the limbs (and eyeballs) shake and record the answer. If "No/Don't know/Refused to answer", go to Id10223.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Ambiguous post-ictal phrasing (`'සිහි නැති වීම සමඟ පහව යයි'` -> clarify convulsions stop as the patient falls unconscious) + raw parenthetical English `'(fits)'` (use Sinhala `'ෆිට් එක'`). (BT note: Contains parenthetical Latin '(fits)'; uses high honorific එතුමාට/එතුමියට in CTX.) VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M321. `question / Id10222 / label`
- **Item:** `question / Id10222 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10222) Did (s)he become unconscious immediately after the convulsion?`
- **Previous Text:** `(Id10222) වලිප්පුව (ගැස්ම) ඇති වූ වහාම එතුමාට/එතුමියට සිහි නැති වීමක් සිදු වුණාද?`
- **Blind Back-Translation (Before):** `(Id10222) Did he/she (honorific) become unconscious immediately after the convulsions/fits (jerking) occurred?`
- **Corrected Text:** `(Id10222) වලිප්පුව (ගැස්ම) ඇති වූ වහාම ඔහුට/ඇයට සිහි නැති වීමක් සිදු වුණාද?`
- **Verified Back-Translation (After):** `(Id10222) Did he/she become unconscious immediately after the convulsions (jerking) occurred?`
- **Clinical / Verbal Autopsy Rationale:** Inappropriate adult high-honorific pronoun on child-eligible question: uses `'එතුමාට/එතුමියට'` instead of standard `'ඔහුට/ඇයට'`. (BT note: Uses high-honorific 'එතුමාට/එතුමියට'.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M322. `question / Id10275 / label`
- **Item:** `question / Id10275 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10275) Did the baby have convulsions starting within the first 24 hours of life?`
- **Previous Text:** `(Id10275) දරුවා ඉපදී පළමු පැ඿ 24 ඇතුළත වලිප්පුව (ගැස්ම) ඇතිවීම ආරම්භ වුඎද?`
- **Blind Back-Translation (Before):** `(Id10275) Did convulsions/fits (jerking) start occurring within the first 24 hou[CORRUPTED_CHAR]s after the child was born [CORRUPTED_VERB]?`
- **Corrected Text:** `(Id10275) උපතින් පළමු පැය 24 ඇතුළත දරුවාට වලිප්පුව හෝ ඇඟ ගැස්සීම (ෆිට් එක) ආරම්භ වුණාද?`
- **Verified Back-Translation (After):** `(Id10275) Did convulsions or body jerking (a fit) start in the child within the first 24 hours of birth?`
- **Clinical / Verbal Autopsy Rationale:** Severe unassigned-Unicode mojibake corrupting key clinical words: `'පැ඿ 24'` contains unassigned `U+0DBF` instead of `'පැය 24'` ('24 hours') and `'වුඎද?'` contains unassigned `U+0D8E` instead of `'වුණාද?'` ('did [convulsions] start?'). Restore clean Unicode Sinhala `'උපතින් පළමු පැය 24 ඇතුළත දරුවාට වලිප්පුව හෝ ඇඟ ගැස්සීම (ෆිට් එක) ආරම්භ වුණාද?'`. (BT note: CRITICAL UNICODE CORRUPTION: 'පැ඿' contains unassigned U+0DBF instead of 'පැය' (hours), and 'වුඎද' contains unassigned U+0D8E instead of 'වුණාද'!) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M323. `question / Id10275 / guidance_hint`
- **Item:** `question / Id10275 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Questions Id10275 and Id10276 are to confirm the timing and to identify the onset of convulsions immediately after birth, within the first day of life, which are likely to be associated with some congenital disorders of the brain or other abnormalities of chemicals in the blood. Ask only for deceased who were < 1 year old. Neonates: If "YES", skip to Id10233. Children:  If "YES", skip to Id10223.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">Id10275 සහ Id10276 ඿න ප්රශ්න මගින් ඄පතින් පසු වහාම, එනම් ජීවිත඿ේ පළමු දින඿ ඇතුළත වලිප්පුව (ගැස්ම) ඇති වූ කාල඿ තහවුරු කිරීම සහ හඳුනා ගැනීම සිදු කෙරේ, මෙ඿ මොළ඿ේ ඄පතින් ඇතිවන ඿ම් ආබාධ හෟ ලේ (රුධිර඿) වල රසා඿නික ද්රව්඿වල වෙනත් අසාමාන්‍඿තා සමග සම්බන්ධ වීමට ඉඩ ඇත. ව඿ස අවුරුදු 1 ට අඩු මි඿ගි඿ පු˛ගල඿න් සඳහා පමණක් අසන්න. නවජ බිළිඳුන්: පිළිතුර "ඔව්" (YES) නම්, Id10233 වෙත යන්න. ළමුන්: පිළිතුර "ඔව්" (YES) නම්, Id10223 වෙත යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Questions Id10275 and Id10276 confirm and identify the timing when convulsions (seizures) occurred immediately after birth, i.e. within the first day of life; this may be associated with some congenital brain disorders or other abnormalities of chemicals in the blood. Ask only for deceased persons under 1 year of age. Newborn infants: If the answer is "Yes" (YES), go to Id10233. Children: If the answer is "Yes" (YES), go to Id10223.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Id10275 සහ Id10276 යන ප්‍රශ්න මගින් උපතින් පසු වහාම, එනම් ජීවිතයේ පළමු දිනය ඇතුළත වලිප්පුව (ඇඟ ගැස්සීම) ඇති වූ කාලය තහවුරු කිරීම සහ හඳුනා ගැනීම සිදු කෙරේ; මෙය මොළයේ උපතින් ඇතිවන යම් ආබාධ හෝ ලේ (රුධිරයේ) රසායනික ද්‍රව්‍යවල වෙනත් අසාමාන්‍යතා සමග සම්බන්ධ වීමට ඉඩ ඇත. වයස අවුරුදු 1ට අඩු මියගිය දරුවන් සඳහා පමණක් අසන්න. නවජ බිළිඳුන්: පිළිතුර "ඔව්" නම්, Id10233 වෙත යන්න. ළමුන්: පිළිතුර "ඔව්" නම්, Id10223 වෙත යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Questions Id10275 and Id10276 confirm and identify the timing of convulsions (body twitching/jerking) occurring immediately after birth, that is, within the first day of life; this may be associated with certain congenital brain disorders or other abnormalities in blood chemicals. Ask only for deceased children under 1 year of age. Neonates: if the answer is "Yes", go to Id10233. Children: if the answer is "Yes", go to Id10223.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Severe legacy-font Unicode mojibake + broken consonant conjuncts + raw English `'YES'`: contains unassigned `U+0D84` (`'඄පතින්'`), unassigned `U+0DBF` (`'඿න'`, `'ජීවිත඿ේ'`, `'දින඿'`, `'කාල඿'`, `'රසා඿නික'`, `'ද්රව්඿වල'`, `'පු˛ගල඿න්'`), misused `U+0DDF` (`'හෟ'`), Latin ogonek `U+02DB` (`'පු˛ගල඿න්'`), missing ZWJ on `'ප්රශ්න'`/`'ද්රව්඿වල'`, and parenthetical English `'(YES)'` twice. VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M324. `question / Id10276 / guidance_hint`
- **Item:** `question / Id10276 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Convulsions occurring after the first day of life could be associated with neonatal tetanus. Ask only for deceased who were <1 year old</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ජීවිත඿ේ පළමු දින඿න් පසුව ඇතිවන වලිප්පුව (ගැස්ම) නවජ පිටගැස්ම රේග඿ හා සම්බන්ධ වි඿ හැකි඿. ව඿ස අවුරුදු 1 ට අඩු මි඿ගි඿ පු˛ගල඿න් සඳහා පමණක් අසන්න</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Convulsions (seizures) occurring after the first day of life may be associated with neonatal tetanus disease. Ask only for deceased persons under 1 year of age</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ජීවිතයේ පළමු දිනයෙන් පසුව ඇතිවන වලිප්පුව (ඇඟ ගැස්සීම) නවජ පිටගැස්ම රෝගය හා සම්බන්ධ විය හැකිය. වයස අවුරුදු 1ට අඩු මියගිය දරුවන් සඳහා පමණක් අසන්න</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Convulsions (body jerking) occurring after the first day of life may be associated with neonatal tetanus. Ask only for deceased children under 1 year of age</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Severe legacy-font Unicode mojibake corrupting clinical guidance: `'ජීවිත඿ේ'`, `'දින඿න්'`, `'රේග඿'`, `'වි඿'`, `'හැකි඿'`, `'ව඿ස'`, `'මි඿ගි඿'`, `'පු˛ගල඿න්'` contain unassigned `U+0DBF` and Latin ogonek `U+02DB` (`'˛'`). Restore clean Unicode Sinhala. (BT note: SEVERE MOJIBAKE / LEGACY FONT CORRUPTION! Contains 'ජීවිත඿ේ', 'දින඿න්', 'රේග඿', 'වි඿', 'හැකි඿', 'ව඿ස', 'මි඿ගි඿', 'පු˛ගල඿න්' (corrupted U+0DBF ඿ and U+02DB ˛ ogonek).) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M325. `question / Id10223 / label`
- **Item:** `question / Id10223 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10223) Did (s)he have any urine problems?`
- **Previous Text:** `(Id10223) එතුමාට/එතුමියට කිසියම් මුත්‍රා ගැටලුවක් තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10223) Did he/she (honorific) have any urinary problem?`
- **Corrected Text:** `(Id10223) ඔහුට/ඇයට කිසියම් මුත්‍රා ගැටලුවක් තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10223) Did he/she have any urinary problem?`
- **Clinical / Verbal Autopsy Rationale:** Inappropriate adult high-honorific pronoun on child-eligible urinary retention/anuria question: uses `'එතුමාට/එතුමියට'` instead of standard `'ඔහුට/ඇයට'`. (BT note: Uses high-honorific 'එතුමාට/එතුමියට'.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M326. `question / Id10223 / guidance_hint`
- **Item:** `question / Id10223 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Explain to the respondent that urine problems refer to urinating a lot or not at all, and blood in the urine. This is a general question to identify if the deceased had any problems with urination. The key problems with urination that are related to specific causes of death are difficulty in passing urine, passing less or no urine for some period, increased frequency of urination, and passage of blood in the urine. Ask whether (s)he had any of these problems. If "NO/DK/Ref", skip to Id10230.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මුත්‍රා ගැටලු යනු අධික ලෙස මුත්‍රා පිටවීම හෝ මුත්‍රා පිට නොවීම සහ මුත්‍රා සමඟ ලේ (රුධිරය) පිටවීම බව පිළිතුරු දෙන පුද්ගලයාට පැහැදිලි කරන්න. මෙය මියගිය පුද්ගලයාට මුත්‍රා පිටකිරීමේ කිසියම් ගැටලුවක් තිබුණේදැයි හඳුනාගැනීම සඳහා වන පොදු ප්‍රශ්නයකි. නිශ්චිත මරණයට හේතු සමඟ සම්බන්ධ වන ප්‍රධාන මුත්‍රා ගැටලු වන්නේ මුත්‍රා පිටකිරීමේ අපහසුව, යම් කාලයක් මුත්‍රා අඩුවෙන් හෝ කොහෙත්ම පිටනොවීම, නිතර නිතර මුත්‍රා පිටවීම සහ මුත්‍රා සමඟ ලේ (රුධිරය) පිටවීමයි. එතුමාට/එතුමියට මෙවැනි ගැටලු තිබුණේදැයි විමසන්න. "නැත/නොදනී/ප්‍රතික්ෂේප කළේ නම්", Id10230 වෙත යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Explain to the respondent that urine problems are passing excessive urine or not passing urine and passing blood with urine. This is a general question to identify whether the deceased person had any problem passing urine. The main urine problems associated with specific causes of death are difficulty passing urine, passing little or no urine at all for some period, passing urine frequently, and passing blood with urine. Ask whether he/she (honorific එතුමාට/එතුමියට) had such problems. If "No/Don't know/Refused", go to Id10230.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මුත්‍රා ගැටලු යනු අධික ලෙස මුත්‍රා පිටවීම හෝ මුත්‍රා පිට නොවීම සහ මුත්‍රා සමඟ ලේ (රුධිරය) පිටවීම බව පිළිතුරු දෙන පුද්ගලයාට පැහැදිලි කරන්න. මෙය මියගිය පුද්ගලයාට මුත්‍රා පිටකිරීමේ කිසියම් ගැටලුවක් තිබුණේදැයි හඳුනාගැනීම සඳහා වන පොදු ප්‍රශ්නයකි. නිශ්චිත මරණයට හේතු සමඟ සම්බන්ධ වන ප්‍රධාන මුත්‍රා ගැටලු වන්නේ මුත්‍රා පිටකිරීමේ අපහසුව, යම් කාලයක් මුත්‍රා අඩුවෙන් හෝ කොහෙත්ම පිටනොවීම, නිතර නිතර මුත්‍රා පිටවීම සහ මුත්‍රා සමඟ ලේ (රුධිරය) පිටවීමයි. ඔහුට/ඇයට මෙවැනි ගැටලු තිබුණේදැයි විමසන්න. "නැත/නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම්, Id10230 වෙත යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Explain to the respondent that urinary problems mean passing excessive urine or not passing urine, and passing blood with urine. This is a general question to identify whether the deceased person had any problem passing urine. The main urinary problems associated with specific causes of death are difficulty passing urine, passing little or no urine at all for some period, frequent urination, and passing blood with urine. Ask whether he/she had such problems. If "No/Don't know/Refused to answer", go to Id10230.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Inappropriate adult high-honorific pronoun `'එතුමා/එතුමිය'` on child-eligible question guidance; use `'ඔහු/ඇය'` or `'රෝගියා'`. VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M327. `question / Id10237 / label`
- **Item:** `question / Id10237 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10237) Did (s)he ever have shingles or herpes zoster?`
- **Previous Text:** `(Id10237) ඔහුට/ඇයට කවදා හෝ ශින්ගල්ස් (shingles) හෝ හර්පීස් සොස්ටර් (herpes zoster) රෝගය තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10237) Did he/she ever have shingles (shingles) or herpes zoster (herpes zoster) disease?`
- **Corrected Text:** `(Id10237) ඔහුට/ඇයට කවදා හෝ සිරුරේ එක් පැත්තක වේදනාකාරී දියපට්ටා සහිත දදයක් (හර්පීස් සොස්ටර් / ශින්ගල්ස්) තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10237) Did he/she ever have a painful rash with blisters on one side of the body (herpes zoster / shingles)?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `shingles, herpes, zoster` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(shingles)' and '(herpes zoster)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M328. `question / Id10248_units / hint`
- **Item:** `question / Id10248_units / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the puffiness of the face last for less than 1 week (interviewer to enter 6 days), or for at least 1 week (interviewer to enter 8 days)?  Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ අසන්න: මුහුණේ ඉදිමීම සතිය 1 කට වඩා අඩු කාලයක් පැවතුණාද (සම්මුඛ පරීක්ෂක විසින් දින 6 ක් ඇතුළත් කළ යුතුය), නැතහොත් අවම වශයෙන් සතිය 1 ක් වත් පැවතුණාද (සම්මුඛ පරීක්ෂක විසින් දින 8 ක් ඇතුළත් කළ යුතුය)? එක් ඒකකයක් පමණක් ඇතුළත් කරන්න: දින 0-30 හෝ මාස 1-60. දින 1 කට හෝ පැය 24 කට අඩු = දින 0; සතිය 1 = දින 7.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent cannot answer, ask like this: Did the facial swelling last less than 1 week (interviewer should enter 6 days), or did it last at least 1 week (interviewer should enter 8 days)? Enter only one unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ අසන්න: මුහුණේ ඉදිමීම සති 1කට වඩා අඩු කාලයක් පැවතුණාද (සම්මුඛ පරීක්ෂක විසින් දින 6ක් ඇතුළත් කළ යුතුය), නැතහොත් අවම වශයෙන් සති 1ක් වත් පැවතුණාද (සම්මුඛ පරීක්ෂක විසින් දින 8ක් ඇතුළත් කළ යුතුය)? එක් ඒකකයක් පමණක් ඇතුළත් කරන්න: දින 0-30 හෝ මාස 1-60. දින 1කට හෝ පැය 24කට අඩු = දින 0; සති 1 = දින 7.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent is unable to answer, ask as follows: Did the facial swelling last for less than 1 week (the interviewer should enter 6 days), or did it last for at least 1 week (the interviewer should enter 8 days)? Enter one unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Ungrammatical Sinhala numeral-noun concord: `'සතිය 1 කට'` / `'සතිය 1'` ('the week 1') instead of `'සති 1 කට'` / `'සති 1'`. (BT note: Minor phrasing slip 'සතිය 1 කට' / 'සතිය 1' ('the week 1' instead of 'සති 1 කට' / 'සතියකට').) VA impact: Repairs mechanical formatting and XLSForm structural parity.

### M329. `question / Id10248_units / guidance_hint`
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
<span style="color:blue">දීර්ඝකාලීන වකුගඩු රෝගයක් පැවතියේදැයි තේරුම් ගැනීමට මරණයට පෙර මුහුණේ ඉදිමීම පැවති කාලය වැදගත් වේ. රෝගියා ප්‍රතිකාර ලබමින් සිටියා විය හැක, එවැනි අවස්ථාවක මාස කිහිපයක් පුරා ඉදිමීම විටින් විට ඇතිවී නැතිවී යාමට ඉඩ තිබුණි. අවසාන අසනීපය පැවති කාලයේදී මුහුණේ ඉදිමීම කොපමණ කාලයක් තිබුණේදැයි අසා සටහන් කරන්න. ලැබෙන පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න - දින හෝ මාස. වලංගු පිළිතුරක් වන්නේ දින 0–30 හෝ මාස 1–60 අතර වේ. දින 1 කට හෝ පැය 24 කට අඩු නම්, දින “0” ක් ලෙස ඇතුළත් කරන්න. සතිය 1 = දින 7 ලෙස සලකන්න. බොහෝ විට ලැබිය හැකි පිළිතුරක් වන්නේ මාස 60 කට අඩු කාලයකි. ලබා දුන් පිළිතුර මාස 60 ට වඩා වැඩි නම්, පිළිතුර තහවුරු කර “60” ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට කාලය මතක නැතිනම්, වෛද්‍යමය වශයෙන් වැදගත් වන තොරතුරු ලබා ගැනීමට මතක් කර දී සටහන් කරන්න. මුහුණේ ඉදිමීම පැවතියේ: </span>
<span style="color:blue">● සතිය 1 කට වඩා අඩු කාලයක් නම් - සම්මුඛ පරීක්ෂක විසින් දින 6 ක් ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● අවම වශයෙන් සතිය 1 ක් හෝ ඊට වැඩි නම් - සම්මුඛ පරීක්ෂක විසින් දින 8 ක් ඇතුළත් කළ යුතුය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The duration facial swelling persisted prior to death is important to understand whether chronic kidney disease existed. The patient may have been receiving treatment, in which case swelling could have come and gone intermittently over several months. Ask and record how long facial swelling was present during the period of the final illness. Select the most appropriate unit according to the answer received - days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter as “0” days. Treat 1 week = 7 days. Often a likely answer is a duration less than 60 months. If the given answer is more than 60 months, confirm the answer and enter “60”. If the respondent does not remember the duration, prompt and record to obtain medically important information. If facial swelling persisted: </span>
<span style="color:blue">● For less than 1 week - the interviewer should enter 6 days;</span>
<span style="color:blue">● For at least 1 week or longer - the interviewer should enter 8 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">දීර්ඝකාලීන වකුගඩු රෝගයක් පැවතියේදැයි තේරුම් ගැනීමට මරණයට පෙර මුහුණේ ඉදිමීම පැවති කාලය වැදගත් වේ. රෝගියා ප්‍රතිකාර ලබමින් සිටියා විය හැක, එවැනි අවස්ථාවක මාස කිහිපයක් පුරා ඉදිමීම විටින් විට ඇතිවී නැතිවී යාමට ඉඩ තිබුණි. අවසාන අසනීපය පැවති කාලයේදී මුහුණේ ඉදිමීම කොපමණ කාලයක් තිබුණේදැයි අසා සටහන් කරන්න. ලැබෙන පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න - දින හෝ මාස. වලංගු පිළිතුරක් වන්නේ දින 0–30 හෝ මාස 1–60 අතර වේ. දින 1කට හෝ පැය 24කට අඩු නම්, දින “0”ක් ලෙස ඇතුළත් කරන්න. සති 1 = දින 7 ලෙස සලකන්න. බොහෝ විට ලැබිය හැකි පිළිතුරක් වන්නේ මාස 60කට අඩු කාලයකි. ලබා දුන් පිළිතුර මාස 60ට වඩා වැඩි නම්, පිළිතුර තහවුරු කර “60” ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට කාලය මතක නැතිනම්, වෛද්‍යමය වශයෙන් වැදගත් වන තොරතුරු ලබා ගැනීමට මතක් කර දී සටහන් කරන්න. මුහුණේ ඉදිමීම පැවතියේ: </span>
<span style="color:blue">● සති 1කට වඩා අඩු කාලයක් නම් - සම්මුඛ පරීක්ෂක විසින් දින 6ක් ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● අවම වශයෙන් සති 1ක් හෝ ඊට වැඩි නම් - සම්මුඛ පරීක්ෂක විසින් දින 8ක් ඇතුළත් කළ යුතුය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The duration of facial swelling before death is important to understand whether a chronic kidney disease was present. The patient might have been receiving treatment, in which case the swelling could have come and gone intermittently over several months. Ask and record how long the facial swelling lasted during the final illness. Select the most appropriate unit according to the answer received - days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Treat 1 week = 7 days. The most likely answer is less than 60 months. If the answer given is more than 60 months, confirm the answer and enter “60”. If the respondent does not remember the duration, prompt to obtain the medically important information and record it. If facial swelling lasted: </span>
<span style="color:blue">● Less than 1 week - the interviewer should enter 6 days;</span>
<span style="color:blue">● At least 1 week or more - the interviewer should enter 8 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Ungrammatical Sinhala numeral-noun concord: `'සතිය 1'` / `'සතිය 1 කට'` ('the week 1') instead of `'සති 1'` / `'සති 1 කට'`. VA impact: Repairs mechanical formatting and XLSForm structural parity.

### M330. `question / Id10250_units / hint`
- **Item:** `question / Id10250_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the swelling last for less than 3 days (interviewer to enter 2 days), or for more than 3 days (interviewer to enter 4 days)?  Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ විමසන්න: ඉදිමීම පැවතියේ දින 3කට වඩා අඩු කාලයක්ද (සම්මුඛ පරීක්ෂක විසින් දින 2ක් ලෙස ඇතුළත් කළ යුතුය), නැතහොත් දින 3කට වඩා වැඩි කාලයක්ද (සම්මුඛ පරීක්ෂක විසින් දින 4ක් ලෙස ඇතුළත් කළ යුතුය)? එක් ඒකකයක් පමණක් ඇතුළත් කරන්න: දින 0-30 හෝ මාස 1-60. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent cannot answer, ask like this: Did the swelling last less than 3 days (interviewer should enter as 2 days), or more than 3 days (interviewer should enter as 4 days)? Enter only one unit: 0-30 days or 1-60 months. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ විමසන්න: ඉදිමීම පැවතියේ දින 3කට වඩා අඩු කාලයක්ද (සම්මුඛ පරීක්ෂක විසින් දින 2ක් ලෙස ඇතුළත් කළ යුතුය), නැතහොත් දින 3ක් හෝ ඊට වැඩි කාලයක්ද (සම්මුඛ පරීක්ෂක විසින් දින 4ක් ලෙස ඇතුළත් කළ යුතුය)? එක් ඒකකයක් පමණක් ඇතුළත් කරන්න: දින 0-30 හෝ මාස 1-60. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent is unable to answer, ask as follows: did the swelling last for less than 3 days (the interviewer should enter 2 days), or for 3 days or more (the interviewer should enter 4 days)? Enter only one unit: 0-30 days or 1-60 months. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Fallback threshold boundary gap at exact 3 days: `'දින 3කට වඩා අඩු කාලයක්ද'` (`< 3 days`) vs `'දින 3කට වඩා වැඩි කාලයක්ද'` (`> 3 days`) omits exact 3 days; use `'දින 3ක් හෝ ඊට වැඩි කාලයක්ද'`. (BT note: BOUNDARY GAP AT 3 DAYS: 'දින 3කට වඩා අඩු' vs 'දින 3කට වඩා වැඩි' omits exact 3 days.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M331. `question / Id10250_units / guidance_hint`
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
<span style="color:blue">දියර එකතු වී තිබූ කාලසීමාව තේරුම් ගැනීම මෙම තත්ත්වයේ කල්පැවැත්ම සහ බරපතලකම තේරුම් ගැනීමට වැදගත් වේ. විශේෂයෙන්ම රෝගියා එම තත්ත්වයට ප්‍රතිකාර ලබමින් සිටියේ නම්, එය විටින් විට ඇති විය හැකිය. හොඳින් විමසා බලා, අවසාන අසනීපය පැවති කාලය තුළ වළලුකර ඉදිමී තිබූ දින ගණන සටහන් කරන්න. ලැබෙන පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න – දින හෝ මාස. වලංගු පිළිතුරක් වන්නේ දින 0–30 හෝ මාස 1–60 අතර වේ. දින 1කට හෝ පැය 24කට අඩු කාලයක් සඳහා, දින “0” ලෙස ඇතුළත් කරන්න. සති 1 = දින 7 ලෙස සලකන්න. බොහෝ විට ලැබිය හැකි පිළිතුර මාස 60කට අඩු වේ. ලබා දුන් පිළිතුර මාස 60කට වැඩි නම්, එම පිළිතුර තහවුරු කරගෙන “60” ලෙස ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට නිශ්චිත කාලසීමාව මතක් කරගත නොහැකි නම්, විමසා බලා වෛද්‍යමය වශයෙන් වැදගත් වන පරිදි සටහන් කරන්න. ඉදිමීම පැවතියේ:</span>
<span style="color:blue">● දින 3කට වඩා අඩු කාලයක් නම් - සම්මුඛ පරීක්ෂක විසින් දින 2ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● දින 3කට වඩා වැඩි කාලයක් නම් – සම්මුඛ පරීක්ෂක විසින් දින 4ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Understanding the duration fluid had accumulated is important to understand the chronicity and severity of this condition. Especially if the patient was receiving treatment for that condition, it could have occurred intermittently. Probe carefully, and record the number of days the ankles were swollen during the period of the final illness. Select the most appropriate unit according to the answer received – days or months. A valid answer is between 0–30 days or 1–60 months. For a duration less than 1 day or 24 hours, enter as “0” days. Treat 1 week = 7 days. Often a likely answer is less than 60 months. If the given answer is more than 60 months, confirm that answer and enter as “60”. If the respondent cannot recall the exact duration, probe and record as medically important. If swelling persisted:</span>
<span style="color:blue">● For less than 3 days - the interviewer should enter as 2 days;</span>
<span style="color:blue">● For more than 3 days – the interviewer should enter as 4 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">දියර එකතු වී තිබූ කාලසීමාව තේරුම් ගැනීම මෙම තත්ත්වයේ කල්පැවැත්ම සහ බරපතලකම තේරුම් ගැනීමට වැදගත් වේ. විශේෂයෙන්ම රෝගියා එම තත්ත්වයට ප්‍රතිකාර ලබමින් සිටියේ නම්, එය විටින් විට ඇති විය හැකිය. හොඳින් විමසා බලා, අවසාන අසනීපය පැවති කාලය තුළ වළලුකර ඉදිමී තිබූ දින ගණන සටහන් කරන්න. ලැබෙන පිළිතුර අනුව වඩාත් සුදුසු ඒකකය තෝරන්න – දින හෝ මාස. වලංගු පිළිතුරක් වන්නේ දින 0–30 හෝ මාස 1–60 අතර වේ. දින 1කට හෝ පැය 24කට අඩු කාලයක් සඳහා, දින “0” ලෙස ඇතුළත් කරන්න. සති 1 = දින 7 ලෙස සලකන්න. බොහෝ විට ලැබිය හැකි පිළිතුර මාස 60කට අඩු වේ. ලබා දුන් පිළිතුර මාස 60කට වැඩි නම්, එම පිළිතුර තහවුරු කරගෙන “60” ලෙස ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට නිශ්චිත කාලසීමාව මතක් කරගත නොහැකි නම්, විමසා බලා වෛද්‍යමය වශයෙන් වැදගත් වන පරිදි සටහන් කරන්න. ඉදිමීම පැවතියේ:</span>
<span style="color:blue">● දින 3කට වඩා අඩු කාලයක් නම් - සම්මුඛ පරීක්ෂක විසින් දින 2ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● දින 3ක් හෝ ඊට වැඩි කාලයක් නම් – සම්මුඛ පරීක්ෂක විසින් දින 4ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Understanding the duration for which fluid had accumulated is important to understand the persistence and severity of this condition. Especially if the patient was receiving treatment for that condition, it can occur intermittently. Probe carefully, and record the number of days the ankles were swollen during the final illness. Select the most appropriate unit according to the response received – days or months. A valid response is between 0–30 days or 1–60 months. For a duration of less than 1 day or 24 hours, enter “0” days. Consider 1 week = 7 days. Most likely the possible response is less than 60 months. If the given response is more than 60 months, confirm that response and enter “60”. If the respondent cannot recall the exact duration, probe and record according to what is medically important. If the swelling lasted:</span>
<span style="color:blue">● Less than 3 days - the interviewer should enter 2 days;</span>
<span style="color:blue">● 3 days or more – the interviewer should enter 4 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Fallback threshold boundary gap at exact 3 days: `'දින 3කට වඩා අඩු කාලයක් නම්'` (`< 3 days`) vs `'දින 3කට වඩා වැඩි කාලයක් නම්'` (`> 3 days`) omits exact 3 days; use `'දින 3ක් හෝ ඊට වැඩි කාලයක් නම්'`. (BT note: Note boundary gap: bullet 1 says 'less than 3 days' (<3) and bullet 2 says 'more than 3 days' (>3), excluding exactly 3 days (compare 'at least 3 days').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M332. `question / Id10260 / label`
- **Item:** `question / Id10260 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10260) Did she have paralysis of both legs?`
- **Previous Text:** `(Id10260) ඇයට කකුල් දෙකෙහිම අංශභාගය තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10260) Did she have paralysis in both legs?`
- **Corrected Text:** `(Id10260) ඔහුගේ/ඇයගේ කකුල් දෙකෙහිම අංශභාගය තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10260) Did he/she have paralysis in both of his/her legs?`
- **Clinical / Verbal Autopsy Rationale:** Gender-restricted pronoun copied from WHO English typo `'Did she have paralysis of both legs?'`: uses female-only `'ඇයට'` on an all-sex adult/child paralysis question! Use gender-inclusive `'ඔහුට/ඇයට'` (`'(Id10260) ඔහුගේ/ඇයගේ කකුල් දෙකෙහිම අංශභාගය තිබුණාද?'`). (BT note: GENDER RESTRICTION DEFECT: Uses female-only 'ඇයට' ('she') instead of 'ඔහුට/ඇයට' ('he/she') or 'මියගිය පුද්ගලයාට'!) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M333. `question / Id10262 / label`
- **Item:** `question / Id10262 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262) For how many days before death did (s)he have difficulty swallowing?`
- **Previous Text:** `(Id10262) මරණයට පෙර දින කීයක් ඔහුට/ඇයට ගිලීමේ අපහසුව තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10262) For how many days before death did he/she have difficulty in swallowing?`
- **Corrected Text:** `(Id10262) මරණයට පෙර දින කීයක් ඔහුට/ඇයට ගිලීමේ අපහසුව හෝ වේදනාව තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10262) For how many days before death did he/she have difficulty or pain swallowing?`
- **Clinical / Verbal Autopsy Rationale:** Symptom narrowing: omits `'හෝ වේදනාව'` ('or pain') present in `Id10261`, `Id10262_units`, `Id10262_a`, and `Id10262_b` (`'ගිලීමේ අපහසුව හෝ වේදනාව'`). (BT note: Omits 'or pain' here.) VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M334. `question / Id10274_a / label`
- **Item:** `question / Id10274_a / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10274_a) How many days after birth did the baby stop suckling?`
- **Previous Text:** `(Id10274_a) දරුවා ඄පතින් දින කී඿කට පසු කිරි බීම නැවැත්තුවාද?`
- **Blind Back-Translation (Before):** `(Id10274_a) How man[CORRUPTED_CHAR] days after [CORRUPTED_CHAR]irth did the child stop drinking milk?`
- **Corrected Text:** `(Id10274_a) දරුවා උපතින් දින කීයකට පසු කිරි උරා බීම නතර කළාද?`
- **Verified Back-Translation (After):** `(Id10274_a) How many days after birth did the child stop suckling milk?`
- **Clinical / Verbal Autopsy Rationale:** Severe unassigned-Unicode mojibake corrupting core words: `'඄පතින්'` has unassigned `U+0D84` instead of `'උපතින්'` ('after birth') and `'කී඿කට'` has unassigned `U+0DBF` instead of `'කීයකට'` ('how many [days]'). Restore `'දරුවා උපතින් දින කීයකට පසු කිරි උරා බීම නතර කළාද?'`. (BT note: CRITICAL UNICODE CORRUPTION: '඄පතින්' has unassigned U+0D84 instead of 'උපතින්' (after birth), and 'කී඿කට' has unassigned U+0DBF instead of 'කීයකට' (how many)!) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M335. `question / Id10274_a / hint`
- **Item:** `question / Id10274_a / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the baby stop suckling within the first day of life (interviewer to enter 0 days), or at least by the second day of life (interviewer to enter 3 days)?
~~~
- **Previous Text:**
~~~text
(Id10274_a) පිළිතුරු දෙන පු˛ගල඿ාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ මතක් කර අසන්න: දරුවා ඉපදී පළමු දවස ඇතුළත කිරි බීම නැවැත්වූවාද (සම්මුඛ පරීක්ෂක දින 0 ක් ලෙස ඇතුළත් කල මුලුය), නැතහෟත් අවම වශ඿න් ජීවිත඿ේ දෙවන දින඿ වන විටද (සම්මුඛ පරීක්ෂක දින 3 ක් ලෙස ඇතුළත් කල මුලුය)?
~~~
- **Blind Back-Translation (Before):**
~~~text
(Id10274_a) If the respondent [corrupted font encoding: pu˛galరa] cannot answer, prompt and ask like this: Did the child stop drinking milk within the first day after birth (interviewer [corrupted: kala muluya] enter as 0 days), or [corrupted: nætahෟt] BY at least the second day of life (interviewer [corrupted: kala muluya] enter as 3 days)?
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ මතක් කර අසන්න: දරුවා ඉපදී පළමු දවස ඇතුළත කිරි උරා බීම නැවැත්වූවාද (සම්මුඛ පරීක්ෂක දින 0ක් ලෙස ඇතුළත් කළ යුතුය), නැතහොත් ජීවිතයේ දෙවන දිනයේ හෝ ඉන් පසුවද (සම්මුඛ පරීක්ෂක දින 3ක් ලෙස ඇතුළත් කළ යුතුය)?
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent is unable to answer, prompt and ask as follows: did the child stop suckling milk within the first day after birth (interviewer should enter 0 days), or on the second day of life or later (interviewer should enter 3 days)?
~~~
- **Clinical / Verbal Autopsy Rationale:** Triple defect — spurious `(Id10274_a)` ID prefix in a `.hint` field (`Rule #88` parity violation), severe legacy-font mojibake (`'පු˛ගල඿ාට'`, `'කල මුලුය'`, `'නැතහෟත්'`, `'වශ඿න්'`, `'ජීවිත඿ේ'`, `'දින඿'`), AND neonatal tetanus threshold inversion: `'අවම වශයෙන් ජීවිතයේ දෙවන දිනය වන විටද'` says 'BY at least the second day of life' (`<= day 2`) instead of 'on the second day of life or later' (`>= 2nd day`, `'ජීවිතයේ දෙවන දිනයේ හෝ ඉන් පසුවද'`). VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M336. `question / Id10274_a / guidance_hint`
- **Item:** `question / Id10274_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The number of days after birth the baby stopped sucking is an important indicator to diagnose neonatal tetanus. Probe carefully to get an accurate response. Less than 1 day = “0”. For don’t know, enter “99”. For refuse, enter “88”. Response should be no more than the neonatal age in days at death. If the respondent can’t recall exactly when the baby stopped suckling, prompt and record according to what is medically relevant to capture: if the baby stopped suckling within the first day of life - interviewer to enter 0 days; or if the baby stopped suckling at least by the second day of life – interviewer to enter 3 days</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">උපතින් දින කීයකට පසු දරුවා කිරි බීම නතර කළේද යන්න ළදරු පිටගැස්ම රෝගය හඳුනා ගැනීමට වැදගත් දර්ශකයකි. නිවැරදි පිළිතුරක් ලබා ගැනීමට ප්‍රවේශමෙන් විමසන්න. දින 1 ට අඩු නම් = “0”. නොදනී නම් “99” ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම් “88” ඇතුළත් කරන්න. පිළිතුර, මරණය සිදුවන විට දිනවලින් ගණනය කළ නවජන්ම වයසට වඩා වැඩි නොවිය යුතුය. දරුවා කිරි බීම නතර කළේ කවදාදැයි පිළිතුරු දෙන පුද්ගලයාට හරියටම මතක නැතිනම්, වෛද්‍ය විද්‍යාත්මකව වැදගත් කරුණු අනුව විමසා බලා සටහන් කරන්න: දරුවා ජීවිතයේ පළමු දිනය තුළ කිරි බීම නතර කළේ නම් - සම්මුඛ පරීක්ෂක විසින් දින 0 ක් ලෙස ඇතුළත් කළ යුතුය; නැතහොත් දරුවා අවම වශයෙන් ජීවිතයේ දෙවන දිනය වන විට කිරි බීම නතර කළේ නම් - සම්මුඛ පරීක්ෂක විසින් දින 3 ක් ලෙස ඇතුළත් කළ යුතුය</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">How many days after birth the child stopped drinking milk is an important indicator for identifying neonatal tetanus disease. Probe carefully to get an accurate answer. If less than 1 day = “0”. If unknown enter “99”. If refused to answer enter “88”. The answer must not be greater than the neonatal age calculated in days at the time death occurred. If the respondent does not remember exactly when the child stopped drinking milk, probe and record according to medically important points: if the child stopped drinking milk within the first day of life - the interviewer should enter as 0 days; or if the child stopped drinking milk at least by the second day of life [අවම වශයෙන් ජීවිතයේ දෙවන දිනය වන විට] - the interviewer should enter as 3 days</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">උපතින් දින කීයකට පසු දරුවා කිරි උරා බීම නතර කළේද යන්න ළදරු පිටගැස්ම රෝගය හඳුනා ගැනීමට වැදගත් දර්ශකයකි. නිවැරදි පිළිතුරක් ලබා ගැනීමට ප්‍රවේශමෙන් විමසන්න. දින 1ට අඩු නම් = “0”. නොදනී නම් “99” ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම් “88” ඇතුළත් කරන්න. පිළිතුර, මරණය සිදුවන විට දිනවලින් ගණනය කළ නවජන්ම වයසට වඩා වැඩි නොවිය යුතුය. දරුවා කිරි උරා බීම නතර කළේ කවදාදැයි පිළිතුරු දෙන පුද්ගලයාට හරියටම මතක නැතිනම්, වෛද්‍ය විද්‍යාත්මකව වැදගත් කරුණු අනුව විමසා බලා සටහන් කරන්න: දරුවා ජීවිතයේ පළමු දිනය තුළ කිරි උරා බීම නතර කළේ නම් - සම්මුඛ පරීක්ෂක විසින් දින 0ක් ලෙස ඇතුළත් කළ යුතුය; නැතහොත් දරුවා ජීවිතයේ දෙවන දිනයේ හෝ ඉන් පසුව කිරි උරා බීම නතර කළේ නම් - සම්මුඛ පරීක්ෂක විසින් දින 3ක් ලෙස ඇතුළත් කළ යුතුය</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">How many days after birth the child stopped suckling milk is an important indicator for identifying neonatal tetanus. Ask carefully to get an accurate answer. If less than 1 day = “0”. If unknown, enter “99”. If refused to answer, enter “88”. The answer must not exceed the neonatal age calculated in days at the time of death. If the respondent does not remember exactly when the child stopped suckling milk, probe and record according to medically important points: if the child stopped suckling milk within the first day of life - the interviewer should enter 0 days; or if the child stopped suckling milk on the second day of life or later - the interviewer should enter 3 days</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Neonatal tetanus threshold direction ambiguity/inversion: `'අවම වශයෙන් ජීවිතයේ දෙවන දිනය වන විට'` combines `'වන විට'` ('BY the second day of life', implying `<= day 2`) with `'අවම වශයෙන්'`; clarify explicitly as `'ජීවිතයේ දෙවන දිනයේ හෝ ඉන් පසුව'` ('on the second day of life or later', `>= 2nd day`). VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M337. `question / Id10274_units / label`
- **Item:** `question / Id10274_units / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10274_units) How long after birth did the baby stop suckling?`
- **Previous Text:** `(Id10274_units) දරුවා ඄පතින් ක්පමණ කලකට පසු කිරි බීම නැවැත්තුවාද?`
- **Blind Back-Translation (Before):** `(Id10274_units) How long after [CORRUPTED_CHAR]irth did the child stop drinking milk?`
- **Corrected Text:** `(Id10274_units) දරුවා උපතින් කොපමණ කලකට පසු කිරි උරා බීම නතර කළාද?`
- **Verified Back-Translation (After):** `(Id10274_units) How long after birth did the child stop suckling milk?`
- **Clinical / Verbal Autopsy Rationale:** Severe unassigned-Unicode mojibake + garbled interrogative: `'඄පතින්'` has unassigned `U+0D84` instead of `'උපතින්'` ('after birth') and `'ක්පමණ'` corrupts `'කොපමණ'` ('how long'). Restore `'දරුවා උපතින් කොපමණ කලකට පසු කිරි උරා බීම නතර කළාද?'`. (BT note: CRITICAL UNICODE/SPELLING CORRUPTION: '඄පතින්' (U+0D84 instead of 'උපතින්') and 'ක්පමණ' (typo/corrupted 'කොපමණ').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M338. `question / Id10274_units / hint`
- **Item:** `question / Id10274_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the baby stop suckling within the first day of life (interview to enter 0 days), or at least by the second day of life (interviewer to enter 3 days)? Enter 1 unit only: 0-30 days or 1-11 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පු˛ගල඿ාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ මතක් කර අසන්න: දරුවා ඉපදී පළමු දවස ඇතුළත කිරි බීම නැවැත්වූවාද (සම්මුඛ පරීක්ෂක දින 0 ක් ලෙස ඇතුළත් කල මුලුය), නැතහෟත් අවම වශ඿න් ජීවිත඿ේ දෙවන දින඿ වන විටද (සම්මුඛ පරීක්ෂක දින 3 ක් ලෙස ඇතුළත් කල මුලුය)? එක් ඒකක඿ක් පමණක් ඇතුළත් කරන්න: දින 0-30 හෟ මාස 1-11. දින 1 කට හෟ පැ඿ 24 කට අඩු නම් = දින 0; සති 1 = දින 7.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent [corrupted: pu˛galరa] cannot answer, prompt and ask like this: Did the child stop drinking milk within the first day after birth (interviewer [corrupted: kala muluya] enter as 0 days), or [corrupted: nætahෟt] BY at least the second day of life (interviewer [corrupted: kala muluya] enter as 3 days)? Enter only one unit [corrupted: ēkakaరk]: 0-30 days or [corrupted: hෟ] 1-11 months. If less than 1 day or [corrupted: hෟ] 24 hours [corrupted: pæర] = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ මතක් කර අසන්න: දරුවා ඉපදී පළමු දවස ඇතුළත කිරි උරා බීම නැවැත්වූවාද (සම්මුඛ පරීක්ෂක දින 0ක් ලෙස ඇතුළත් කළ යුතුය), නැතහොත් ජීවිතයේ දෙවන දිනයේ හෝ ඉන් පසුවද (සම්මුඛ පරීක්ෂක දින 3ක් ලෙස ඇතුළත් කළ යුතුය)? එක් ඒකකයක් පමණක් ඇතුළත් කරන්න: දින 0-30 හෝ මාස 1-11. දින 1කට හෝ පැය 24කට අඩු නම් = දින 0; සති 1 = දින 7.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent is unable to answer, prompt and ask as follows: did the child stop suckling milk within the first day after birth (interviewer should enter 0 days), or on the second day of life or later (interviewer should enter 3 days)? Enter only one unit: 0-30 days or 1-11 months. If less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Catastrophic legacy-font mojibake (`'පු˛ගල඿ාට'`, `'කල මුලුය'`, `'නැතහෟත්'`, `'වශ඿න්'`, `'ජීවිත඿ේ'`, `'දින඿'`, `'ඒකක඿ක්'`, `'හෟ'`, `'පැ඿'`) + neonatal tetanus threshold inversion (`'දෙවන දිනය වන විටද'` = 'BY the second day' instead of `'දෙවන දිනයේ හෝ ඉන් පසුවද'` = 'on the second day or later'). VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M339. `question / Id10274_units / guidance_hint`
- **Item:** `question / Id10274_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask only for deceased who were < 1 year old. The number of days after birth the baby stopped sucking is an important indicator to diagnose neonatal tetanus. Probe carefully to get an accurate response. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–11 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 12 months. If the response given was greater than 11 months, confirm the response, and enter “11”. If the respondent can’t recall exactly when the baby stopped suckling, prompt and record according to what is medically relevant to capture. If the baby stopped suckling:.</span>
<span style="color:blue">● within the first day of life - interviewer to enter 0 days;.</span>
<span style="color:blue">● at least by the second day of life – interviewer to enter 3 days.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ව඿ස අවුරුදු 1 ට අඩු මි඿ගි඿ පු˛ගල඿න් සඳහා පමණක් අසන්න. ඄පතින් පසු දරුවා කිරි උරා බීම නැවැත්වූ දින ගණන, නවජ පිටගැස්ම (නූපන් බිළිඳුන්ට වැළඳෙන පිටගැස්ම) රේග විනිශ්ච඿ සඳහා වැදගත් දර්ශක඿කි. නිවධරදි පිළිතුරක් ලබා ගැනීමට හොඳින් විමසා බලන්න. පිළිතුරට අනුව වඩාත් සුදුසු ඒකක඿ තේරන්න – දින හෟ මාස. වලංගු පිළිතුරක් දින 0–30 හෟ මාස 1–11 අතර වේ. දින 1 කට හෟ පැ඿ 24 කට අඩු නම්, දින “0” ක් ලෙස ඇතුළත් කරන්න. සති 1 = දින 7 ලෙස යොදා ගන්න. බොහේ විට ලැබි඿ හැකි පිළිතුර මාස 12 කට වඩා අඩුය. ලබා දුන් පිළිතුර මාස 11 ට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන “11” ඇතුළත් කරන්න. දරුවා කිරි බීම නැවැත්වූයේ කවදාදැ඿ පිළිතුරු දෙන පු˛ගල඿ාට හරි඿ටම මතක නැතිනම්, මතක් කර දී වෟද්඿ම඿ වශ඿න් වැදගත් වන ආකාර඿ට සටහන් කරන්න. දරුවා කිරි බීම නැවැත්වූයේ නම්:.</span>
<span style="color:blue">● ජීවිත඿ේ පළමු දින඿ ඇතුළත - සම්මුඛ පරීක්ෂක දින 0 ක් ලෙස ඇතුළත් කල මුලුය;.</span>
<span style="color:blue">● අවම වශ඿න් ජීවිත඿ේ දෙවන දින඿ වන විට – සම්මුඛ පරීක්ෂක දින 3 ක් ලෙස ඇතුළත් කල මුලුය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask only for deceased persons under 1 year of age. The number of days after birth the child stopped suckling milk is an important indicator for diagnosing neonatal tetanus (tetanus infecting UNBORN [නූපන්!] infants!). Probe carefully to get an accurate answer. Select the most appropriate unit according to the answer – days or months. A valid answer is between 0–30 days or 1–11 months. If less than 1 day or 24 hours, enter as “0” days. Use 1 week = 7 days. Mostly a likely answer is less than 12 months. If the given answer is more than 11 months, confirm the answer and enter “11”. If the respondent does not remember exactly when the child stopped drinking milk, prompt and record as medically important. If the child stopped drinking milk:.</span>
<span style="color:blue">● Within the first day of life - the interviewer 'කල මුලුය' [garbled for කළ යුතුය = should] enter as 0 days;.</span>
<span style="color:blue">● At least by the second day of life – the interviewer 'කල මුලුය' [garbled for කළ යුතුය = should] enter as 3 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">වයස අවුරුදු 1ට අඩු මියගිය දරුවන් සඳහා පමණක් අසන්න. උපතින් පසු දරුවා කිරි උරා බීම නැවැත්වූ දින ගණන, නවජ පිටගැස්ම (අලුත උපන් බිළිඳුන්ට වැළඳෙන පිටගැස්ම) රෝග විනිශ්චය සඳහා වැදගත් දර්ශකයකි. නිවැරදි පිළිතුරක් ලබා ගැනීමට හොඳින් විමසා බලන්න. පිළිතුරට අනුව වඩාත් සුදුසු ඒකකය තෝරන්න – දින හෝ මාස. වලංගු පිළිතුරක් දින 0–30 හෝ මාස 1–11 අතර වේ. දින 1කට හෝ පැය 24කට අඩු නම්, දින “0”ක් ලෙස ඇතුළත් කරන්න. සති 1 = දින 7 ලෙස යොදා ගන්න. බොහෝ විට ලැබිය හැකි පිළිතුර මාස 12කට වඩා අඩුය. ලබා දුන් පිළිතුර මාස 11ට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන “11” ඇතුළත් කරන්න. දරුවා කිරි උරා බීම නැවැත්වූයේ කවදාදැයි පිළිතුරු දෙන පුද්ගලයාට හරියටම මතක නැතිනම්, මතක් කර දී වෛද්‍යමය වශයෙන් වැදගත් වන ආකාරයට සටහන් කරන්න. දරුවා කිරි උරා බීම නැවැත්වූයේ නම්:</span>
<span style="color:blue">● ජීවිතයේ පළමු දිනය ඇතුළත - සම්මුඛ පරීක්ෂක දින 0ක් ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● ජීවිතයේ දෙවන දිනයේ හෝ ඉන් පසුව – සම්මුඛ පරීක්ෂක දින 3ක් ලෙස ඇතුළත් කළ යුතුය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask only for deceased children under 1 year of age. The number of days after birth when the child stopped suckling milk is an important indicator for diagnosing neonatal tetanus (tetanus affecting newborn babies). Probe carefully to obtain an accurate answer. Select the most appropriate unit according to the answer – days or months. A valid answer is between 0–30 days or 1–11 months. If less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. Most likely the possible answer is less than 12 months. If the given answer is more than 11 months, confirm the answer and enter “11”. If the respondent does not remember exactly when the child stopped suckling milk, prompt and record in a medically important manner. If the child stopped suckling milk:</span>
<span style="color:blue">● Within the first day of life - interviewer should enter 0 days;</span>
<span style="color:blue">● On the second day of life or later – interviewer should enter 3 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Triple critical defect: (1) catastrophic legacy-font mojibake throughout (`'ව඿ස'`, `'මි඿ගි඿'`, `'පු˛ගල඿න්'`, `'඄පතින්'`, `'රේග'`, `'විනිශ්ච඿'`, `'නිවධරදි'`, `'තේරන්න'`, `'හෟ'`, `'පැ඿'`, `'වෟද්඿ම඿'`, `'කල මුලුය'`); (2) clinical inversion `'නූපන් බිළිඳුන්ට වැළඳෙන පිටගැස්ම'` ('tetanus infecting UNBORN infants' instead of 'newborn infants' `'අලුත උපන් බිළිඳුන්ට'`); (3) threshold inversion `'දෙවන දින඿ වන විට'` ('by the second day' instead of 'on the second day or later'). VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M340. `question / Id10274_b / label`
- **Item:** `question / Id10274_b / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10274_b) [Enter how long after birth  the baby stopped suckling in days]:`
- **Previous Text:** `(Id10274_b) [දරුවා ඄පතින් ක්පමණ කලකට පසු කිරි බීම නැවැත්තුවාද ඿න්න දින වලින් ඇතුළත් කරන්න]:`
- **Blind Back-Translation (Before):** `(Id10274_b) [Enter in days how long after [CORRUPTED_CHAR]irth the child stopped drinking milk [CORRUPTED_CHAR]]:`
- **Corrected Text:** `(Id10274_b) [දරුවා උපතින් කොපමණ කලකට පසු කිරි උරා බීම නැවැත්තුවාද යන්න දිනවලින් ඇතුළත් කරන්න]:`
- **Verified Back-Translation (After):** `(Id10274_b) [Enter in days how long after birth the child stopped suckling milk]:`
- **Clinical / Verbal Autopsy Rationale:** Severe unassigned-Unicode mojibake + garbled interrogative: `'඄පතින්'` (`U+0D84` for `'උපතින්'`), `'ක්පමණ'` (for `'කොපමණ'`), and `'඿න්න'` (`U+0DBF` for `'යන්න'`). Restore clean Unicode Sinhala. (BT note: CRITICAL UNICODE/SPELLING CORRUPTION: '඄පතින්' (U+0D84), 'ක්පමණ' (typo for 'කොපමණ'), and '඿න්න' (U+0DBF instead of 'යන්න').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M341. `question / Id10274_c / label`
- **Item:** `question / Id10274_c / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10274_c) [Enter how long after birth  the baby stopped suckling in months]:`
- **Previous Text:** `(Id10274_c) [දරුවා ඄පතින් ක්පමණ කලකට පසු කිරි බීම නැවැත්තුවාද ඿න්න මාස වලින් ඇතුළත් කරන්න]:`
- **Blind Back-Translation (Before):** `(Id10274_c) [Enter in months how long after [CORRUPTED_CHAR]irth the child stopped drinking milk [CORRUPTED_CHAR]]:`
- **Corrected Text:** `(Id10274_c) [දරුවා උපතින් කොපමණ කලකට පසු කිරි උරා බීම නැවැත්තුවාද යන්න මාසවලින් ඇතුළත් කරන්න]:`
- **Verified Back-Translation (After):** `(Id10274_c) [Enter in months how long after birth the child stopped suckling milk]:`
- **Clinical / Verbal Autopsy Rationale:** Severe unassigned-Unicode mojibake + garbled interrogative: `'඄පතින්'` (`U+0D84` for `'උපතින්'`), `'ක්පමණ'` (for `'කොපමණ'`), and `'඿න්න'` (`U+0DBF` for `'යන්න'`). Restore clean Unicode Sinhala. (BT note: CRITICAL UNICODE/SPELLING CORRUPTION: '඄පතින්' (U+0D84), 'ක්පමණ' (typo for 'කොපමණ'), and '඿න්න' (U+0DBF instead of 'යන්න').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M342. `question / Id10278 / label`
- **Item:** `question / Id10278 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10278) Did the baby have a bulging or raised fontanelle?`
- **Previous Text:** `(Id10278) දරුවාගේ හිසේ මෘදු තැන (කරුමුදුන) නෙරා ඒමක් හෝ ඉහළට එසවීමක් තිබුණාද?`
- **Blind Back-Translation (Before):** `(Id10278) Was the soft spot on the child's head (fontanelle) bulging or raised?`
- **Corrected Text:** `(Id10278) දරුවාගේ හිස් මුදුනේ මෘදු ස්ථානය (මුදුන් මෝල) නෙරා ඒමක් හෝ ඉහළට එසවීමක් තිබුණාද?`
- **Verified Back-Translation (After):** `(Id10278) Was there a bulging or raising upward of the soft spot on the top of the child's head (fontanelle)?`
- **Clinical / Verbal Autopsy Rationale:** Inconsistent Sinhala fontanelle terminology vs `Id10279`: `Id10278` uses `'කරුමුදුන'` whereas `Id10279` uses `'මුදුන් මෝල'`. Align both fontanelle items to include `'මුදුන් මෝල (හිසේ ඉදිරිපස මෘදු තැන)'`. VA impact: Improves spoken Sinhala naturalness, VA glossary consistency, and interviewer readability aloud. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M343. `question / Id10278 / guidance_hint`
- **Item:** `question / Id10278 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Fontanelle is the soft spot toward the front of an baby/infant's head which can get swollen and raised when there is an infection of the brain. Bulging means that it was swollen and pushed out and tense when the infant was in a sitting position. Mothers can recognise and report this correctly if it was present. Probe carefully in order to get an accurate response.  Ask only for deceased who were < 1 year old. For Children: If "YES", skip to Id10354. For Neonate: If "YES", skip to id10281.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">Fontanelle (කරුමුදුන/හිසේ මෘදු තැන) යනු මොළයේ ආසාදනයක් ඇති වූ විට ඉදිමී ඉහළට එසවිය හැකි ළදරුවාගේ හිස ඉදිරිපස ඇති මෘදු ප්‍රදේශයයි. නෙරා ඒම යනු ළදරුවා වාඩි කරවා ඇති විට එය ඉදිමී, පිටතට නෙරා තද වී තිබීමයි. මෙය තිබුණේ නම් මව්වරුන්ට එය නිවැරදිව හඳුනාගෙන ප්‍රකාශ කළ හැක. නිවැරදි ප්‍රතිචාරයක් ලබා ගැනීම සඳහා හොඳින් විමසන්න. මියගිය පුද්ගලයා වයස අවුරුදු < 1 ක් වූ විට පමණක් අසන්න. ළමුන් සඳහා: "ඔව්" නම්, Id10354 වෙත යන්න. නවජන්ම බිළිඳුන් සඳහා: "ඔව්" නම්, id10281 වෙත යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Fontanelle (කරුමුදුන/soft spot on the head) is the soft area at the front of the infant's head that can swell and rise upward when a brain infection occurs. Bulging means that when the infant is held sitting upright, it is swollen, protruding outward, and tense/firm. If this was present, mothers can accurately recognize and state it. Probe carefully to get an accurate response. Ask only when the deceased person was < 1 year of age. For children: If "Yes", go to Id10354. For newborn infants: If "Yes", go to id10281.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මුදුන් මෝල (හිසේ ඉදිරිපස ඇති මෘදු ස්ථානය) යනු මොළයේ ආසාදනයක් ඇති වූ විට ඉදිමී ඉහළට එසවිය හැකි ළදරුවාගේ හිස ඉදිරිපස ඇති මෘදු ප්‍රදේශයයි. නෙරා ඒම යනු ළදරුවා වාඩි කරවා ඇති විට එය ඉදිමී, පිටතට නෙරා තද වී තිබීමයි. මෙය තිබුණේ නම් මව්වරුන්ට එය නිවැරදිව හඳුනාගෙන ප්‍රකාශ කළ හැක. නිවැරදි ප්‍රතිචාරයක් ලබා ගැනීම සඳහා හොඳින් විමසන්න. මියගිය දරුවා වයස අවුරුදු < 1ක් වූ විට පමණක් අසන්න. ළමුන් සඳහා: "ඔව්" නම්, Id10354 වෙත යන්න. නවජන්ම බිළිඳුන් සඳහා: "ඔව්" නම්, Id10281 වෙත යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The fontanelle (the soft spot on the front of the head) is the soft area on the front of the infant's head that can swell and become raised when there is a brain infection. Bulging means that when the infant is held in a sitting position, it is swollen, protruding outward, and tense/firm. If this was present, mothers can accurately recognize and report it. Probe carefully to get an accurate response. Ask only when the deceased child was < 1 year of age. For children: if "Yes", go to Id10354. For newborn infants: if "Yes", go to Id10281.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Fontanelle` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Starts with raw Latin 'Fontanelle'; note lowercase 'id10281' in skip target.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M344. `question / Id10301 / guidance_hint`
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
<span style="color:blue">මරණයට පෙර සතිය තුළ යෝනි මාර්ගයෙන් අධික ලෙස ලේ ගැලීම අවසාන අසනීපයට සම්බන්ධ විය හැක. මෙම අධික ලේ ගැලීම ගර්භණීභාවය, ප්‍රසව වේදනාව, දරු ප්‍රසූතිය සමඟ සම්බන්ධ විය හැක හෝ මෙයින් කිසිවකට සම්බන්ධ නොවූවක් විය හැක. කෙසේ වෙතත්, මරණයට පෙර සතිය තුළ යෝනි මාර්ගයෙන් ලේ ගැලීම පිළිබඳ පිළිතුර මෙහි සටහන් කරන්න. දරු ප්‍රසූතිය අතරතුර සහ ඉන් පසු වහාම යම් ප්‍රමාණයක ලේ ගැලීමක් ස්වභාවිකව සිදු වන අතර, එය සාමාන්‍යයෙන් දරු ප්‍රසූතියට සහාය වන්නන් විසින් සම්මත ක්‍රම මගින් පාලනය කරනු ලැබේ. පහසුවෙන් පාලනය කරගත නොහැකි, පැය කිහිපයක් පුරා නොකඩවා දිගටම පවතින ලේ ගැලීම අධික ලේ ගැලීමක් ලෙස සැලකිය හැකි අතර, දරු උපකාරක කණ්ඩායම විසින් පවුලේ (නිවසේ) සාමාජිකයන්ට ඒ බව දන්වා තිබිය හැක; විශේෂයෙන්ම දරු ප්‍රසූතියෙන් පසු සතිය තුළ මෙය සිදු වූයේ නම් ඔවුන්ට එය මතක තිබිය හැක. අනෙක් අතට, ඕනෑම වයසකදී ගර්භණීභාවය හෝ දරු ප්‍රසූතියට සම්බන්ධ නොවන අධික ලේ ගැලීමක් ද තිබිය හැක. ඔසප් වීමේදී ලේ ගැලීම සම්බන්ධයෙන් ගත් කල, කාන්තාවකට දින 7 කට (සතියකට) වඩා වැඩි කාලයක් ලේ ගැලීමක් සිදුවන්නේ නම්, හෝ දිනකට හොඳින් පෙඟුණු සනීපාරක්ෂක තුවා (පෑඩ්) හයකට වඩා භාවිතා කරන්නේ නම් එය අධික ලේ ගැලීමක් ලෙස සැලකිය හැක. “අධික” යන වචනය මෙන්ම මරණයට පෙර දින කිහිපය තුළ එය සිදුවූයේද යන්න පැහැදිලි කරගෙන, ඒ අනුව පිළිතුර සටහන් කරන්න.</span>
<span style="color:blue">සටහන:</span>
<span style="color:blue">● ඔසප් වීම කිසිදා සිදු නොවූ බව වාර්තා වූ කාන්තාවන් සඳහා (එනම්, Id10296=නැත [NO]), Id10305 වෙත යන්න. Id10305-10308 ප්‍රශ්න අසනු ලබන්නේ මෙය මාතෘ මරණයක් නොවන බව තහවුරු කර ගැනීමට සහ Id10296 සඳහා වැරදි සෘණාත්මක පිළිතුරු වළක්වා ගැනීමටයි.</span>
<span style="color:blue">● ආර්තවහරණයට පත් වූ (ඔසප් වීම නැවතුණු) බව වාර්තා වූ අවුරුදු 50 හෝ ඊට වැඩි කාන්තාවන් සඳහා (එනම්, Id10299=ඔව් [YES]), Id10301 න් පසුව Id10340 වෙත යන්න.</span>
<span style="color:blue">● ආර්තවහරණයට පත් වූ බව වාර්තා වූ අවුරුදු 40 සිට 50 දක්වා කාන්තාවන් සඳහා (එනම්, Id10299=ඔව් [YES]), Id10305 වෙත යන්න. Id10305-10308 ප්‍රශ්න අසනු ලබන්නේ මෙය මාතෘ මරණයක් නොවන බව තහවුරු කර ගැනීමට සහ Id10299 සඳහා වැරදි ධනාත්මක පිළිතුරු වළක්වා ගැනීමටයි.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Excessive vaginal bleeding during the week prior to death may be related to the final illness. This excessive bleeding may be related to pregnancy, labor pains, childbirth, or unrelated to any of these. Nevertheless, record the answer here regarding vaginal bleeding during the week prior to death. During childbirth and immediately afterward, a certain amount of bleeding occurs naturally, which is usually controlled by standard methods by birth attendants. Bleeding that cannot be easily controlled and continues uninterrupted for hours can be considered excessive bleeding, and the birth assistance team may have informed family (household) members about that; especially if this occurred within the week after childbirth, they may remember it. On the other hand, at any age there can also be excessive bleeding unrelated to pregnancy or childbirth. With respect to menstrual bleeding, if a woman bleeds for more than 7 days (a week), or uses more than six well-soaked sanitary pads per day, it can be considered excessive bleeding. Clarify the word “excessive” as well as whether it occurred within the few days prior to death, and record the answer accordingly.</span>
<span style="color:blue">Note:</span>
<span style="color:blue">● For women reported to have never menstruated (i.e., Id10296=No [NO]), go to Id10305. Questions Id10305-10308 are asked to confirm that this is not a maternal death and to avoid false negative answers for Id10296.</span>
<span style="color:blue">● For women aged 50 or older reported to have reached menopause (menstruation stopped) (i.e., Id10299=Yes [YES]), after Id10301 go to Id10340.</span>
<span style="color:blue">● For women aged 40 to 50 reported to have reached menopause (i.e., Id10299=Yes [YES]), go to Id10305. Questions Id10305-10308 are asked to confirm that this is not a maternal death and to avoid false positive answers for Id10299.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මරණයට පෙර සතිය තුළ යෝනි මාර්ගයෙන් අධික ලෙස ලේ ගැලීම අවසාන අසනීපයට සම්බන්ධ විය හැක. මෙම අධික ලේ ගැලීම ගර්භණීභාවය, ප්‍රසව වේදනාව, දරු ප්‍රසූතිය සමඟ සම්බන්ධ විය හැක හෝ මෙයින් කිසිවකට සම්බන්ධ නොවූවක් විය හැක. කෙසේ වෙතත්, මරණයට පෙර සතිය තුළ යෝනි මාර්ගයෙන් ලේ ගැලීම පිළිබඳ පිළිතුර මෙහි සටහන් කරන්න. දරු ප්‍රසූතිය අතරතුර සහ ඉන් පසු වහාම යම් ප්‍රමාණයක ලේ ගැලීමක් ස්වභාවිකව සිදු වන අතර, එය සාමාන්‍යයෙන් දරු ප්‍රසූතියට සහාය වන්නන් විසින් සම්මත ක්‍රම මගින් පාලනය කරනු ලැබේ. පහසුවෙන් පාලනය කරගත නොහැකි, පැය කිහිපයක් පුරා නොකඩවා දිගටම පවතින ලේ ගැලීම අධික ලේ ගැලීමක් ලෙස සැලකිය හැකි අතර, දරු උපකාරක කණ්ඩායම විසින් පවුලේ (නිවසේ) සාමාජිකයන්ට ඒ බව දන්වා තිබිය හැක; විශේෂයෙන්ම දරු ප්‍රසූතියෙන් පසු සතිය තුළ මෙය සිදු වූයේ නම් ඔවුන්ට එය මතක තිබිය හැක. අනෙක් අතට, ඕනෑම වයසකදී ගර්භණීභාවය හෝ දරු ප්‍රසූතියට සම්බන්ධ නොවන අධික ලේ ගැලීමක් ද තිබිය හැක. ඔසප් වීමේදී ලේ ගැලීම සම්බන්ධයෙන් ගත් කල, කාන්තාවකට දින 7කට (සතියකට) වඩා වැඩි කාලයක් ලේ ගැලීමක් සිදුවන්නේ නම්, හෝ දිනකට හොඳින් පෙඟුණු සනීපාරක්ෂක තුවා (පෑඩ්) හයකට වඩා භාවිත කරන්නේ නම් එය අධික ලේ ගැලීමක් ලෙස සැලකිය හැක. “අධික” යන වචනය මෙන්ම මරණයට පෙර දින කිහිපය තුළ එය සිදුවූයේද යන්න පැහැදිලි කරගෙන, ඒ අනුව පිළිතුර සටහන් කරන්න.</span>
<span style="color:blue">සටහන:</span>
<span style="color:blue">● ඔසප් වීම කිසිදා සිදු නොවූ බව වාර්තා වූ කාන්තාවන් සඳහා (එනම්, Id10296="නැත"), Id10305 වෙත යන්න. Id10305-10308 ප්‍රශ්න අසනු ලබන්නේ මෙය මාතෘ මරණයක් නොවන බව තහවුරු කර ගැනීමට සහ Id10296 සඳහා වැරදි ඍණාත්මක පිළිතුරු වළක්වා ගැනීමටයි.</span>
<span style="color:blue">● ආර්තවහරණයට පත් වූ (ඔසප් වීම නැවතුණු) බව වාර්තා වූ අවුරුදු 50 හෝ ඊට වැඩි කාන්තාවන් සඳහා (එනම්, Id10299="ඔව්"), Id10301 න් පසුව Id10340 වෙත යන්න.</span>
<span style="color:blue">● ආර්තවහරණයට පත් වූ බව වාර්තා වූ අවුරුදු 40 සිට 50 දක්වා කාන්තාවන් සඳහා (එනම්, Id10299="ඔව්"), Id10305 වෙත යන්න. Id10305-10308 ප්‍රශ්න අසනු ලබන්නේ මෙය මාතෘ මරණයක් නොවන බව තහවුරු කර ගැනීමට සහ Id10299 සඳහා වැරදි ධනාත්මක පිළිතුරු වළක්වා ගැනීමටයි.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Excessive vaginal bleeding during the week before death may be related to the final illness. This excessive bleeding may be associated with pregnancy, labour pains, childbirth, or unrelated to any of these. Regardless, record the response regarding vaginal bleeding during the week before death here. Some amount of bleeding naturally occurs during and immediately after childbirth, and it is usually controlled by birth attendants using standard methods. Bleeding that cannot be easily controlled and continues uninterrupted for several hours can be considered excessive bleeding, and the birth assistance team may have informed family (household) members about it; especially if this occurred within the week after childbirth, they may remember it. On the other hand, at any age there can also be excessive bleeding unrelated to pregnancy or childbirth. With respect to menstrual bleeding, if a woman bleeds for more than 7 days (a week), or uses more than six well-soaked sanitary towels (pads) per day, it can be considered excessive bleeding. Clarify the word “excessive” as well as whether it occurred during the few days before death, and record the answer accordingly.</span>
<span style="color:blue">Note:</span>
<span style="color:blue">● For women reported to have never menstruated (i.e., Id10296="No"), go to Id10305. Questions Id10305-10308 are asked to confirm that this is not a maternal death and to avoid false negative responses for Id10296.</span>
<span style="color:blue">● For women aged 50 years or older reported to have reached menopause (menstruation stopped) (i.e., Id10299="Yes"), after Id10301 go to Id10340.</span>
<span style="color:blue">● For women aged 40 to 50 years reported to have reached menopause (i.e., Id10299="Yes"), go to Id10305. Questions Id10305-10308 are asked to confirm that this is not a maternal death and to avoid false positive responses for Id10299.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `NO, YES` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains bracketed Latin '[NO]' and '[YES]'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M345. `question / Id10302 / guidance_hint`
- **Item:** `question / Id10302 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question is to identify if the deceased was known to be pregnant or could have potentially been pregnant at the time of death. In some instances of early pregnancy, the overdue period may not be known even to close female relatives. However, in more advanced pregnancies, beyond 2–3 months, this is generally known by members of the household. Probe carefully and record the response. If the woman was known to be pregnant at death or died during labour or delivery, then the answer to the question should be “YES”. If "NO/DK/Ref", skip to Id10305.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නය අසන්නේ මියගිය පුද්ගලයා ගැබිනියක් බව දැන සිටියේද නැතහොත් මරණය සිදුවන අවස්ථාවේදී ඇය ගැබ්ගෙන සිටින්නට ඉඩ තිබුණේද යන්න හඳුනා ගැනීමටයි. ගර්භණීභාවයේ මුල් අවධියේ සමහර අවස්ථාවලදී, ඔසප් වීම ප්‍රමාද වීම (ඔසප් දිනය පසුවීම) සමීපතම කාන්තා ඥාතීන්ට පවා නොදැනී තිබිය හැක. කෙසේ වෙතත්, මාස 2–3 ඉක්මවූ පසු ගර්භණීභාවය සාමාන්‍යයෙන් පවුලේ (නිවසේ) සාමාජිකයන් දනී. හොඳින් විමසා බලා පිළිතුර සටහන් කරන්න. මරණය සිදුවන විට එම කාන්තාව ගැබිනියක් බව දැන සිටියේ නම් හෝ ප්‍රසව වේදනාව හෝ දරු ප්‍රසූතිය අතරතුර මියගියේ නම්, ප්‍රශ්නයට පිළිතුර “ඔව්” (YES) විය යුතුය. "නැත/නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" (NO/DK/Ref) නම්, Id10305 වෙත යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This question is asked to identify whether the deceased person was known to be pregnant or could possibly have been pregnant at the time death occurred. In some instances in the early stage of pregnancy, delayed menstruation (missing the menstrual date) may have gone unnoticed even by the closest female relatives. However, after exceeding 2–3 months, pregnancy is usually known to family (household) members. Probe carefully and record the answer. If that woman was known to be pregnant at the time death occurred or died during labor pains or childbirth, the answer to the question must be “Yes” (YES). If "No/Don't know/Refused to answer" (NO/DK/Ref), go to Id10305.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නය අසන්නේ මියගිය පුද්ගලයා ගැබිනියක් බව දැන සිටියේද නැතහොත් මරණය සිදුවන අවස්ථාවේදී ඇය ගැබ්ගෙන සිටින්නට ඉඩ තිබුණේද යන්න හඳුනා ගැනීමටයි. ගර්භණීභාවයේ මුල් අවධියේ සමහර අවස්ථාවලදී, ඔසප් වීම ප්‍රමාද වීම (ඔසප් දිනය පසුවීම) සමීපතම කාන්තා ඥාතීන්ට පවා නොදැනී තිබිය හැක. කෙසේ වෙතත්, මාස 2–3 ඉක්මවූ පසු ගර්භණීභාවය සාමාන්‍යයෙන් පවුලේ (නිවසේ) සාමාජිකයන් දනී. හොඳින් විමසා බලා පිළිතුර සටහන් කරන්න. මරණය සිදුවන විට එම කාන්තාව ගැබිනියක් බව දැන සිටියේ නම් හෝ ප්‍රසව වේදනාව හෝ දරු ප්‍රසූතිය අතරතුර මියගියේ නම්, ප්‍රශ්නයට පිළිතුර “ඔව්” විය යුතුය. "නැත/නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම්, Id10305 වෙත යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question is asked to identify whether the deceased person was known to be pregnant or might have been pregnant at the time of death. In some cases in the early stages of pregnancy, a delayed menstruation (passing the menstrual date) might not be known even to the closest female relatives. However, once past 2–3 months, pregnancy is usually known to family (household) members. Probe carefully and record the answer. If the woman was known to be pregnant at the time of death, or died during labour pains or childbirth, the answer to the question should be “Yes”. If "No/Don't know/Refused to answer", go to Id10305.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `YES, NO/DK/Ref` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Correctly translates delayed menstruation ('ඔසප් වීම ප්‍රමාද වීම'); contains parenthetical Latin '(YES)' and '(NO/DK/Ref)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M346. `question / Id10304 / guidance_hint`
- **Item:** `question / Id10304 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The abdomen is part of the body below the rib cage and above the pelvic bones. It is important to know whether the deceased complained of abdominal pain during the first 3 months of the pregnancy, and the severity of pain. Certain maternal causes, including ectopic pregnancy, are associated with acute, intense pain in the abdomen, and if really intense, such pain is usually brought to the notice of near relatives. Such acute pain could be experienced in the first 3 months of pregnancy, even when the deceased or relatives may not be aware of the pregnancy. If the response is “NO/DK/Ref” skip to Id10309. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">බඩ යනු ඉළඇට කූඩුවට පහළින් සහ උකුල් ඇටවලට ඉහළින් පිහිටි ශරීරයේ කොටසයි. ගර්භණීභාවයේ මුල් මාස 3 තුළ මියගිය පුද්ගලයා බඩේ වේදනාව ගැන පැමිණිලි කළේද සහ එම වේදනාවේ බරපතලකම දැන ගැනීම වැදගත් වේ. ගර්භාෂයෙන් පිටත පිළිසිඳ ගැනීම (ectopic pregnancy) ඇතුළු සමහර මාතෘ හේතු නිසා බඩේ දැඩි වේදනාවක් ඇති විය හැකි අතර, එය ඉතා තදබල නම් එවැනි වේදනාවක් සාමාන්‍යයෙන් ළඟම ඥාතීන්ට පවසනු ලැබේ. මියගිය පුද්ගලයා හෝ ඥාතීන් ගර්භණීභාවය ගැන නොදැන සිටියද, ගර්භණීභාවයේ මුල් මාස 3 තුළ මෙවැනි තදබල වේදනාවක් ඇති විය හැක. පිළිතුර “නැත/නොදනී/ප්‍රතික්ෂේප කළා” නම් Id10309 වෙත මඟහැර යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The belly is the part of the body located below the rib cage and above the hip bones. It is important to know whether the deceased person complained of belly pain during the first 3 months of pregnancy and the severity of that pain. Some maternal causes including conception outside the uterus (ectopic pregnancy) can cause severe belly pain, and if very intense, such pain is usually told to closest relatives. Even if the deceased person or relatives did not know about the pregnancy, such intense pain can occur within the first 3 months of pregnancy. If the answer is “No/Don't know/Refused” skip to Id10309.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">බඩ යනු ඉළඇට කූඩුවට පහළින් සහ උකුල් ඇටවලට ඉහළින් පිහිටි ශරීරයේ කොටසයි. ගර්භණීභාවයේ මුල් මාස 3 තුළ මියගිය පුද්ගලයා බඩේ වේදනාව ගැන පැමිණිලි කළේද සහ එම වේදනාවේ බරපතලකම දැන ගැනීම වැදගත් වේ. ගර්භාෂයෙන් පිටත පිළිසිඳ ගැනීම ඇතුළු සමහර මාතෘ හේතු නිසා බඩේ දැඩි වේදනාවක් ඇති විය හැකි අතර, එය ඉතා තදබල නම් එවැනි වේදනාවක් සාමාන්‍යයෙන් ළඟම ඥාතීන්ට පවසනු ලැබේ. මියගිය පුද්ගලයා හෝ ඥාතීන් ගර්භණීභාවය ගැන නොදැන සිටියද, ගර්භණීභාවයේ මුල් මාස 3 තුළ මෙවැනි තදබල වේදනාවක් ඇති විය හැක. පිළිතුර “නැත/නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා” නම් Id10309 වෙත මඟහැර යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The abdomen (belly) is the part of the body located below the rib cage and above the hip bones. It is important to know whether the deceased person complained of abdominal pain during the first 3 months of pregnancy and the severity of that pain. Some maternal causes, including ectopic pregnancy (conception outside the uterus), can cause severe abdominal pain, and if it is very intense, such pain is usually mentioned to the closest relatives. Even if the deceased person or relatives did not know about the pregnancy, such severe pain can occur during the first 3 months of pregnancy. If the answer is “No/Don't know/Refused to answer”, skip to Id10309.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ectopic, pregnancy` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(ectopic pregnancy)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M347. `question / Id10309 / hint`
- **Item:** `question / Id10309 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Was she pregnant for less than 6 months (interviewer to enter 5 months) or for more than 6 months (interviewer to enter 7 months)?.  For don't know, enter "99." For refused, enter "88."
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ විමසන්න: ඇය ගැබිනිව සිටියේ මාස 6කට වඩා අඩු කාලයක්ද (සම්මුඛ පරීක්ෂක මාස 5ක් ඇතුළත් කළ යුතුය) නැතහොත් මාස 6කට වඩා වැඩි කාලයක්ද (සම්මුඛ පරීක්ෂක මාස 7ක් ඇතුළත් කළ යුතුය)? නොදන්නේ නම්, "99" ඇතුළත් කරන්න. ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent cannot answer, ask like this: Was she pregnant for less than 6 months (interviewer should enter 5 months) or for more than 6 months (interviewer should enter 7 months)? If unknown, enter "99". If refused, enter "88".
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ විමසන්න: ඇය ගැබිනිව සිටියේ මාස 6කට වඩා අඩු කාලයක්ද (සම්මුඛ පරීක්ෂක මාස 5ක් ඇතුළත් කළ යුතුය) නැතහොත් මාස 6ක් හෝ ඊට වැඩි කාලයක්ද (සම්මුඛ පරීක්ෂක මාස 7ක් ඇතුළත් කළ යුතුය)? නොදන්නේ නම්, "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent is unable to answer, ask as follows: was she pregnant for less than 6 months (interviewer should enter 5 months) or 6 months or more (interviewer should enter 7 months)? If unknown, enter "99". If refused to answer, enter "88".
~~~
- **Clinical / Verbal Autopsy Rationale:** Fallback threshold boundary gap at exact 6 months: `'මාස 6කට වඩා අඩු කාලයක්ද'` (`< 6 months`) vs `'මාස 6කට වඩා වැඩි කාලයක්ද'` (`> 6 months`) leaves exact 6 months unmapped (critical because 6 months is the 3rd-trimester skip cut-off for `Id10327/323/324`!). Use `'මාස 6ක් හෝ ඊට වැඩි කාලයක්ද'`. (BT note: 'මාස 6කට වඩා අඩු' vs 'මාස 6කට වඩා වැඩි' omits exact 6 months.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M348. `question / Id10309 / guidance_hint`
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
<span style="color:blue">මෙම ප්‍රශ්නය අසනු ලබන්නේ මරණය සිදු වූ අවස්ථාවේ ගර්භණීභාවයේ සැබෑ කාලසීමාව මාසවලින් සටහන් කර ගැනීමටයි. ගර්භණීභාවයේ සම්පූර්ණ වූ මාස ගණන ලියන්න, උදාහරණයක් ලෙස මාස 7.5 යනු මාස 7 ලෙස ලියනු ලැබේ. වලංගු පිළිතුරක් 0 සහ 11 අතර වේ. පිළිතුර මාස 11කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන “11” ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට නිශ්චිත කාලසීමාව මතක් කරගත නොහැකි නම්, විමසා බලා වෛද්‍යමය වශයෙන් වැදගත් වන පරිදි සටහන් කරන්න. ගර්භණීභාවය පැවතියේ:</span>
<span style="color:blue">● මාස 6කට වඩා අඩු කාලයක් නම් - සම්මුඛ පරීක්ෂක මාස 5 ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● හෝ මාස 6කට වඩා වැඩි කාලයක් නම් – සම්මුඛ පරීක්ෂක මාස 7 ලෙස ඇතුළත් කළ යුතුය.</span>
<span style="color:blue">නොදන්නේ නම්, “99” ඇතුළත් කරන්න. ප්‍රතික්ෂේප කළේ නම්, “88” ඇතුළත් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This question is asked to record in months the actual duration of pregnancy at the time death occurred. Write the number of completed months of pregnancy, for example 7.5 months is written as 7 months. A valid answer is between 0 and 11. If the answer is more than 11 months, confirm the answer and enter “11”. If the respondent cannot recall the exact duration, probe and record as medically important. If the pregnancy lasted:</span>
<span style="color:blue">● Less than 6 months - the interviewer should enter as 5 months;</span>
<span style="color:blue">● Or more than 6 months – the interviewer should enter as 7 months.</span>
<span style="color:blue">If unknown, enter “99”. If refused, enter “88”.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මෙම ප්‍රශ්නය අසනු ලබන්නේ මරණය සිදු වූ අවස්ථාවේ ගර්භණීභාවයේ සැබෑ කාලසීමාව මාසවලින් සටහන් කර ගැනීමටයි. ගර්භණීභාවයේ සම්පූර්ණ වූ මාස ගණන ලියන්න, උදාහරණයක් ලෙස මාස 7.5 යනු මාස 7 ලෙස ලියනු ලැබේ. වලංගු පිළිතුරක් 0 සහ 11 අතර වේ. පිළිතුර මාස 11කට වඩා වැඩි නම්, පිළිතුර තහවුරු කරගෙන “11” ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට නිශ්චිත කාලසීමාව මතක් කරගත නොහැකි නම්, විමසා බලා වෛද්‍යමය වශයෙන් වැදගත් වන පරිදි සටහන් කරන්න. ගර්භණීභාවය පැවතියේ:</span>
<span style="color:blue">● මාස 6කට වඩා අඩු කාලයක් නම් - සම්මුඛ පරීක්ෂක මාස 5 ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● හෝ මාස 6ක් හෝ ඊට වැඩි කාලයක් නම් – සම්මුඛ පරීක්ෂක මාස 7 ලෙස ඇතුළත් කළ යුතුය.</span>
<span style="color:blue">නොදන්නේ නම්, “99” ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, “88” ඇතුළත් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question is asked to record the actual duration of pregnancy in months at the time of death. Write the number of completed months of pregnancy, for example 7.5 months is written as 7 months. A valid answer is between 0 and 11. If the answer is more than 11 months, confirm the answer and enter “11”. If the respondent cannot recall the exact duration, probe and record according to what is medically important. If the pregnancy lasted:</span>
<span style="color:blue">● Less than 6 months - the interviewer should enter 5 months;</span>
<span style="color:blue">● Or 6 months or more – the interviewer should enter 7 months.</span>
<span style="color:blue">If unknown, enter “99”. If refused to answer, enter “88”.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Fallback threshold boundary gap at exact 6 months: `'මාස 6කට වඩා අඩු කාලයක් නම්'` (`< 6 months`) vs `'මාස 6කට වඩා වැඩි කාලයක් නම්'` (`> 6 months`) omits exact 6 months; use `'මාස 6ක් හෝ ඊට වැඩි කාලයක් නම්'`. (BT note: Note boundary gap: <6 months vs >6 months (excludes exactly 6 months if respondent says '6 months or more').) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M349. `question / Id10323 / guidance_hint`
- **Item:** `question / Id10323 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Convulsions are rapid twitching or jerking movements of parts of the limbs or sometimes the entire limbs which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements. Convulsions are a serious sign, and are usually remembered by observers, and hence reported by respondents. Confirm the definition of convulsions carefully, if necessary with a demonstration, and record the response accordingly. Convulsions can indicate eclampsia (toxaemia of pregnancy), epilepsy, or several other serious medical conditions. The timing of the onset of these convulsions is important to distinguish the condition. Note that the last 3 months of pregnancy refers to the 7th-9th months of a full-term pregnancy.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">වලිප්පුව (ගැස්ම) යනු අත් පාවල කොටස්වල හෝ ඇතැම් විට මුළු අත් පාවලම වේගවත් ගැස්මක් හෝ වෙව්ලීමක් වන අතර, බොහෝ විට සිහිසුන් වීමත් සමඟ එය පහව යයි. වලිප්පුව (ගැස්ම) යනු බරපතල ලක්ෂණයක් වන අතර, සාමාන්‍යයෙන් එය දුටු අයට හොඳින් මතක ඇති බැවින් තොරතුරු සපයන්නන් විසින් ඒ ගැන පවසනු ඇත. අවශ්‍ය නම් ආදර්ශනයක් මඟින් පෙන්වා වලිප්පුව පිළිබඳ අර්ථ දැක්වීම හොඳින් තහවුරු කරගෙන, ඒ අනුව පිළිතුර සටහන් කරන්න. වලිප්පුව මඟින් ඉක්ලැම්ප්සියාව (ගර්භණී සමයේ විෂවීම), අපස්මාරය හෝ වෙනත් බරපතල සෞඛ්‍ය තත්ත්වයන් කිහිපයක් පෙන්නුම් කළ හැකිය. එම තත්ත්වය නිවැරදිව වෙන්කර හඳුනා ගැනීමට මෙම වලිප්පුව (ගැස්ම) ආරම්භ වූ කාලය වැදගත් වේ. ගර්භණීභාවයේ අවසාන මාස 3 යනු සම්පූර්ණ කාලීන ගැබ්ගැනීමක 7 වන සිට 9 වන මාසය දක්වා කාලය බව සලකන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Convulsions (seizures) are rapid jerking or shaking of parts of limbs or sometimes whole limbs, which often subside along with loss of consciousness. Convulsions are a serious sign, and because those who saw it usually remember it well, informants will tell about it. Confirm the definition of convulsions well, demonstrating if necessary, and record the answer accordingly. Convulsions can indicate eclampsia (toxemia during pregnancy), epilepsy, or several other serious health conditions. The timing when these convulsions started is important to accurately distinguish that condition. Note that the last 3 months of pregnancy is the period from the 7th to the 9th month of a full-term pregnancy.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">වලිප්පුව (ඇඟ ගැස්සීම) යනු අත් පාවල කොටස්වල හෝ ඇතැම් විට මුළු අත් පාවලම වේගවත් ගැස්මක් හෝ වෙව්ලීමක් වන අතර, බොහෝ විට ඉන් අනතුරුව සිහිසුන් තත්ත්වයකට පත් වෙමින් ගැස්ම නතර වේ. වලිප්පුව (ගැස්ම) යනු බරපතල ලක්ෂණයක් වන අතර, සාමාන්‍යයෙන් එය දුටු අයට හොඳින් මතක ඇති බැවින් තොරතුරු සපයන්නන් විසින් ඒ ගැන පවසනු ඇත. අවශ්‍ය නම් ආදර්ශනයක් මඟින් පෙන්වා වලිප්පුව පිළිබඳ අර්ථ දැක්වීම හොඳින් තහවුරු කරගෙන, ඒ අනුව පිළිතුර සටහන් කරන්න. වලිප්පුව මඟින් ඉක්ලැම්ප්සියාව (ගර්භණී සමයේ විෂවීම), අපස්මාරය හෝ වෙනත් බරපතල සෞඛ්‍ය තත්ත්වයන් කිහිපයක් පෙන්නුම් කළ හැකිය. එම තත්ත්වය නිවැරදිව වෙන්කර හඳුනා ගැනීමට මෙම වලිප්පුව (ගැස්ම) ආරම්භ වූ කාලය වැදගත් වේ. ගර්භණීභාවයේ අවසාන මාස 3 යනු සම්පූර්ණ කාලීන ගැබ්ගැනීමක 7 වන සිට 9 වන මාසය දක්වා කාලය බව සලකන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Convulsions (body jerking) are rapid twitching or shaking of parts of the limbs or sometimes the entire limbs, and often thereafter the twitching stops as the person falls into an unconscious state. Convulsions (twitching) are a serious sign, and because those who witnessed it usually remember it well, respondents will report it. Confirm the definition of convulsions well, demonstrating if necessary, and record the answer accordingly. Convulsions may indicate eclampsia (toxaemia of pregnancy), epilepsy, or several other serious health conditions. To accurately distinguish that condition, the timing of when these convulsions (twitching) started is important. Note that the last 3 months of pregnancy are from the 7th to the 9th month of a full-term pregnancy.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Awkward post-ictal phrasing: `'බොහෝ විට සිහිසුන් වීමත් සමඟ එය පහව යයි'` ('often passes away/subsides with unconsciousness'); clarify clinically that convulsions stop as the woman falls unconscious (`'බොහෝ විට ඉන් අනතුරුව සිහිසුන් වීමකට පත් වෙමින් ගැස්ම නතර වේ'`). VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M350. `question / Id10329_b / hint`
- **Item:** `question / Id10329_b / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Here the excessive quantity of blood AFTER abortion or misscarriage is what we ask for`
- **Previous Text:** `මෙහිදී අප අසන්නේ ගබ්සාවකට හෝ ගබ්සා වීම (අහම්බෙන්) සිදුවීමකට පසු පිටවූ අධික ලේ (රුධිරය) ප්‍රමාණය පිළිබඳවයි`
- **Blind Back-Translation (Before):** `Here we are asking about an excessive amount of blood passing after an abortion or miscarriage (accidental/spontaneous) event`
- **Corrected Text:** `මෙහිදී අප අසන්නේ ගබ්සාවක් හෝ අහම්බෙන් ගබ්සා වීමක් අතරතුර හෝ ඉන් පසුව පිටවූ අධික ලේ (රුධිරය) ප්‍රමාණය පිළිබඳවයි.`
- **Verified Back-Translation (After):** `Here we are asking about heavy bleeding (excessive amount of blood) passed during or after an abortion or miscarriage (accidental abortion).`
- **Clinical / Verbal Autopsy Rationale:** Temporal narrowing vs `Id10329_b|label`: `Id10329_b|label` asks about excessive bleeding *during or after* abortion/miscarriage (`'අතරතුර හෝ ඉන් පසුව'`), whereas the hint says only *after* (`'පසු'`). Align to `'අතරතුර හෝ ඉන් පසුව'`. (BT note: Says only 'පසු' ('after') whereas question label says 'අතරතුර හෝ ඉන් පසුව' ('during or after'); missing trailing period '.'.) VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M351. `question / Id10332 / hint`
- **Item:** `question / Id10332 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Was she in labour for less than 24 hours (interviewer to enter 23 hours), or for more than 24 hours (interviewer to enter 25 hours). Less than 60 minutes = 0 hours. 1 day=24 hours. Enter "99" for "don't know." Enter "88" for "refuse."
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දිය නොහැකි නම්, මතක් කර දෙන්න: ඇයට ප්‍රසව වේදනාව පැවතියේ පැය 24කට වඩා අඩු කාලයක්ද (සම්මුඛ පරීක්ෂක විසින් පැය 23ක් ඇතුළත් කළ යුතුය), නැතහොත් පැය 24කට වඩා වැඩි කාලයක්ද (සම්මුඛ පරීක්ෂක විසින් පැය 25ක් ඇතුළත් කළ යුතුය). මිනිත්තු 60කට අඩු = පැය 0. දින 1=පැය 24. "නොදනී" නම් "99" ඇතුළත් කරන්න. "ප්‍රතික්ෂේප කළේ නම්" "88" ඇතුළත් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent cannot answer, prompt: Did labor pain last for her for less than 24 hours (interviewer should enter 23 hours), or for more than 24 hours (interviewer should enter 25 hours). Less than 60 minutes = 0 hours. 1 day=24 hours. Enter "99" if "Don't know". Enter "88" "if refused".
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දිය නොහැකි නම්, මතක් කර දෙන්න: ඇයට ප්‍රසව වේදනාව පැවතියේ පැය 24කට වඩා අඩු කාලයක්ද (සම්මුඛ පරීක්ෂක විසින් පැය 23ක් ඇතුළත් කළ යුතුය), නැතහොත් පැය 24ක් හෝ ඊට වැඩි කාලයක්ද (සම්මුඛ පරීක්ෂක විසින් පැය 25ක් ඇතුළත් කළ යුතුය)? මිනිත්තු 60කට අඩු = පැය 0. දින 1 = පැය 24. "නොදනී" නම් "99" ඇතුළත් කරන්න. "පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම් "88" ඇතුළත් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, prompt: did she have labour pains for less than 24 hours (the interviewer should enter 23 hours), or for 24 hours or more (the interviewer should enter 25 hours)? Less than 60 minutes = 0 hours. 1 day = 24 hours. If "Don't know", enter "99". If "Refused to answer", enter "88".
~~~
- **Clinical / Verbal Autopsy Rationale:** Fallback threshold boundary gap at exact 24 hours: `'පැය 24කට වඩා අඩු කාලයක්ද'` (`< 24h`) vs `'පැය 24කට වඩා වැඩි කාලයක්ද'` (`> 24h`) omits exact 24 hours (`1 day = 24 hours`); use `'පැය 24ක් හෝ ඊට වැඩි කාලයක්ද'`, and fix quote placement on `"ප්‍රතික්ෂේප කළේ නම්"`. (BT note: 'පැය 24කට වඩා අඩු' vs 'පැය 24කට වඩා වැඩි' omits exact 24 hours; quote placement `"ප්‍රතික්ෂේප කළේ නම්"`.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M352. `question / Id10332 / guidance_hint`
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
<span style="color:blue">ප්‍රසව වේදනාව ආරම්භ වූ අවස්ථාවේ සිට දරු ප්‍රසූතිය දක්වා ගත වූ කාලය මරණයට හේතුව විය හැකි කරුණ පිළිබඳ වැදගත් දර්ශකයකි. පළමු ගර්භණීභාවයේදී, මෙය පැය 6–12ක් ඇතුළත (සාමාන්‍යයෙන් පැය 8ක්) විය හැකි අතර, ඉන්පසු ගැබ්ගැනීම් වලදී එය කෙටි වේ. පැය 12කට වඩා වැඩි දීර්ඝ ප්‍රසව වේදනාවක් ඥාතීන්ට මතක තිබීමට ඉඩ ඇත. පිළිතුර වෙනත් ඒකකයකින් ලබා දිය හැකි නමුත්, දත්ත ඇතුළත් කිරීම සඳහා පැය භාවිත කරන්න. මිනිත්තු 60කට අඩු = පැය 0. දින 1 = පැය 24. නොදන්නේ නම් "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම් "88" ඇතුළත් කරන්න. වලංගු පිළිතුරක් 0 සහ 99 අතර වේ. පිළිතුර පැය 98කට වඩා වැඩි නම්, පිළිතුර තහවුරු කර “98” ඇතුළත් කරන්න. කාලසීමාවට අදාළ පිළිතුර පැය 88ක් ලෙස ලැබුණහොත්, එම පිළිතුර ස්වයංක්‍රීයව පිළිතුරු දීම ප්‍රතික්ෂේප කිරීමක් ලෙස කේතනය නොවීමට ඒ වෙනුවට “87” ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට කාලසීමාව නිවැරදිව මතක් කරගත නොහැකි නම්, මතක් කර දී වෛද්‍යමය වශයෙන් වැදගත් වන කරුණු අනුව සටහන් කරන්න. ප්‍රසව වේදනාව පැවතියේ නම්:</span>
<span style="color:blue">● පැය 24කට වඩා අඩු කාලයක් නම් - සම්මුඛ පරීක්ෂක විසින් පැය 23ක් ඇතුළත් කළ යුතුය; </span>
<span style="color:blue">● පැය 24කට වඩා වැඩි කාලයක් නම් – සම්මුඛ පරීක්ෂක විසින් පැය 25ක් ඇතුළත් කළ යුතුය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The time elapsed from the moment labor pains started until childbirth is an important indicator of the possible cause of death. In a first pregnancy, this can be within 6–12 hours (average 8 hours), while in subsequent pregnancies it is shorter. Prolonged labor pains of more than 12 hours are likely to be remembered by relatives. Although the answer may be given in another unit, use hours for data entry. Less than 60 minutes = 0 hours. 1 day = 24 hours. If unknown enter "99". If refused to answer enter "88". A valid answer is between 0 and 99. If the answer is more than 98 hours, confirm the answer and enter “98”. If the answer pertaining to duration is received as 88 hours, enter “87” instead so that answer is not automatically coded as a refusal to answer. If the respondent cannot recall the duration accurately, prompt and record according to medically important points. If labor pains persisted:</span>
<span style="color:blue">● For less than 24 hours - the interviewer should enter 23 hours; </span>
<span style="color:blue">● For more than 24 hours – the interviewer should enter 25 hours.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ප්‍රසව වේදනාව ආරම්භ වූ අවස්ථාවේ සිට දරු ප්‍රසූතිය දක්වා ගත වූ කාලය මරණයට හේතුව විය හැකි කරුණ පිළිබඳ වැදගත් දර්ශකයකි. පළමු ගර්භණීභාවයේදී, මෙය පැය 6–12ක් ඇතුළත (සාමාන්‍යයෙන් පැය 8ක්) විය හැකි අතර, ඉන්පසු ගැබ්ගැනීම්වලදී එය කෙටි වේ. පැය 12කට වඩා වැඩි දීර්ඝ ප්‍රසව වේදනාවක් ඥාතීන්ට මතක තිබීමට ඉඩ ඇත. පිළිතුර වෙනත් ඒකකයකින් ලබා දිය හැකි නමුත්, දත්ත ඇතුළත් කිරීම සඳහා පැය භාවිත කරන්න. මිනිත්තු 60කට අඩු = පැය 0. දින 1 = පැය 24. නොදන්නේ නම් "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම් "88" ඇතුළත් කරන්න. වලංගු පිළිතුරක් 0 සහ 99 අතර වේ. පිළිතුර පැය 98කට වඩා වැඩි නම්, පිළිතුර තහවුරු කර “98” ඇතුළත් කරන්න. කාලසීමාවට අදාළ පිළිතුර පැය 88ක් ලෙස ලැබුණහොත්, එම පිළිතුර ස්වයංක්‍රීයව පිළිතුරු දීම ප්‍රතික්ෂේප කිරීමක් ලෙස කේතනය නොවීමට ඒ වෙනුවට “87” ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට කාලසීමාව නිවැරදිව මතක් කරගත නොහැකි නම්, මතක් කර දී වෛද්‍යමය වශයෙන් වැදගත් වන කරුණු අනුව සටහන් කරන්න. ප්‍රසව වේදනාව පැවතියේ නම්:</span>
<span style="color:blue">● පැය 24කට වඩා අඩු කාලයක් නම් - සම්මුඛ පරීක්ෂක විසින් පැය 23ක් ඇතුළත් කළ යුතුය; </span>
<span style="color:blue">● පැය 24ක් හෝ ඊට වැඩි කාලයක් නම් – සම්මුඛ පරීක්ෂක විසින් පැය 25ක් ඇතුළත් කළ යුතුය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The time elapsed from the onset of labour pains until childbirth is an important indicator of the possible cause of death. In a first pregnancy, this may be within 6–12 hours (usually 8 hours), and in subsequent pregnancies it is shorter. Prolonged labour pains of more than 12 hours are likely to be remembered by relatives. Although the answer may be given in another unit, use hours for data entry. Less than 60 minutes = 0 hours. 1 day = 24 hours. If unknown, enter "99". If refused to answer, enter "88". A valid answer is between 0 and 99. If the answer is more than 98 hours, confirm the answer and enter “98”. If the answer for the duration is received as 88 hours, enter “87” instead so that the answer is not automatically coded as a refusal to answer. If the respondent cannot accurately recall the duration, prompt and record according to medically important points. If labour pains lasted:</span>
<span style="color:blue">● Less than 24 hours - the interviewer should enter 23 hours; </span>
<span style="color:blue">● 24 hours or more – the interviewer should enter 25 hours.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Fallback threshold boundary gap at exact 24 hours: `'පැය 24කට වඩා අඩු කාලයක් නම්'` (`< 24h`) vs `'පැය 24කට වඩා වැඩි කාලයක් නම්'` (`> 24h`) omits exact 24 hours; use `'පැය 24ක් හෝ ඊට වැඩි කාලයක් නම්'`. VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M353. `question / Id10342 / label`
- **Item:** `question / Id10342 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10342) Was the delivery normal vaginal, without forceps or vacuum?`
- **Previous Text:** `(Id10342) දරු ප්‍රසූතිය ෆෝසෙප්ස් (forceps - අඬු) හෝ වැකියුම් (vacuum) භාවිත නොකර සාමාන්‍ය යෝනි මාර්ගයෙන් සිදු වූවක්ද?`
- **Blind Back-Translation (Before):** `(Id10342) Was the childbirth a normal vaginal delivery without using forceps (forceps - tongs) or vacuum (vacuum)?`
- **Corrected Text:** `(Id10342) දරු ප්‍රසූතිය අඬු (ෆෝසෙප්ස්) හෝ වැකියුම් (උරා ගැනීමේ උපකරණය) භාවිත නොකර සාමාන්‍ය යෝනි මාර්ගයෙන් සිදු වූවක්ද?`
- **Verified Back-Translation (After):** `(Id10342) Was the childbirth a normal vaginal delivery without using tongs (forceps) or vacuum (suction device)?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `forceps, vacuum` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'forceps' and 'vacuum' retained inside parentheses.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M354. `question / Id10342 / guidance_hint`
- **Item:** `question / Id10342 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">A normal vaginal delivery is one in which the head of the baby is delivered first; and there is no support or assistance to the process through use of instruments. Instrumental deliveries, using forceps or a vacuum, are only conducted in health facilities, and the family members are usually informed if this was conducted. Confirm the mode of delivery, and record the response accordingly. If the response is "YES", skip to Id10330. If the response is "NO/DK/Ref", proceed to the next question.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">සාමාන්‍ය යෝනි මාර්ගික දරු ප්‍රසූතියක් යනු දරුවාගේ හිස මුලින්ම බිහිවන සහ උපකරණ භාවිතයෙන් කිසිදු ආධාරයක් ලබා නොගන්නා ප්‍රසූතියකි. ෆෝසෙප්ස් (forceps - අඬු) හෝ වැකියුම් (vacuum) භාවිතයෙන් සිදු කරන උපකරණ ආධාරක දරු ප්‍රසූති සිදු කරනු ලබන්නේ සෞඛ්‍ය මධ්‍යස්ථානවල පමණක් වන අතර, මෙය සිදු කළේ නම් සාමාන්‍යයෙන් පවුලේ සාමාජිකයන්ව ඒ පිළිබඳව දැනුවත් කරනු ලැබේ. දරු ප්‍රසූතිය සිදු වූ ආකාරය තහවුරු කරගෙන ඒ අනුව පිළිතුර සටහන් කරන්න. පිළිතුර "ඔව්" නම්, Id10330 වෙත යන්න. පිළිතුර "නැත/නොදනී/ප්‍රතික්ෂේප කළා" නම්, ඊළඟ ප්‍රශ්නයට යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">A normal vaginal childbirth is a delivery where the child's head delivers first and no assistance using instruments is taken. Instrument-assisted childbirths performed using forceps (forceps - tongs/forceps) or vacuum (vacuum) are performed only at health facilities, and if this was done family members are usually informed about it. Confirm how childbirth occurred and record the answer accordingly. If the answer is "Yes", go to Id10330. If the answer is "No/Don't know/Refused", go to the next question.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">සාමාන්‍ය යෝනි මාර්ගික දරු ප්‍රසූතියක් යනු දරුවාගේ හිස මුලින්ම බිහිවන සහ උපකරණ භාවිතයෙන් කිසිදු ආධාරයක් ලබා නොගන්නා ප්‍රසූතියකි. අඬු (ෆෝසෙප්ස්) හෝ වැකියුම් (උරා ගැනීමේ උපකරණය) භාවිතයෙන් සිදු කරන උපකරණ ආධාරක දරු ප්‍රසූති සිදු කරනු ලබන්නේ සෞඛ්‍ය මධ්‍යස්ථානවල පමණක් වන අතර, මෙය සිදු කළේ නම් සාමාන්‍යයෙන් පවුලේ සාමාජිකයන් දැනුවත් කරනු ලැබේ. දරු ප්‍රසූතිය සිදු කළ ආකාරය තහවුරු කරගෙන, ඒ අනුව පිළිතුර සටහන් කරන්න. පිළිතුර "ඔව්" නම්, Id10330 වෙත යන්න. පිළිතුර "නැත/නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම්, ඊළඟ ප්‍රශ්නයට යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">A normal vaginal delivery is a delivery in which the baby's head is born first and no assistance using instruments is taken. Assisted instrumental deliveries using tongs (forceps) or vacuum (suction device) are performed only in health facilities, and family members are usually informed if this was done. Confirm how the delivery was conducted, and record the answer accordingly. If the answer is "Yes", go to Id10330. If the answer is "No/Don't know/Refused to answer", go to the next question.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `forceps, vacuum` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(forceps - අඬු)' and '(vacuum)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M355. `question / Id10343 / label`
- **Item:** `question / Id10343 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10343) Was the delivery vaginal, with forceps or vacuum?`
- **Previous Text:** `(Id10343) දරු ප්‍රසූතිය ෆෝසෙප්ස් (forceps - අඬු) හෝ වැකියුම් (vacuum) ආධාරයෙන් යෝනි මාර්ගය හරහා සිදු වූවක්ද?`
- **Blind Back-Translation (Before):** `(Id10343) Was the childbirth a delivery through the vagina assisted by forceps (forceps - tongs) or vacuum (vacuum)?`
- **Corrected Text:** `(Id10343) දරු ප්‍රසූතිය අඬු (ෆෝසෙප්ස්) හෝ වැකියුම් (උරා ගැනීමේ උපකරණය) ආධාරයෙන් යෝනි මාර්ගය හරහා සිදු වූවක්ද?`
- **Verified Back-Translation (After):** `(Id10343) Was the childbirth through the vagina assisted by tongs (forceps) or vacuum (suction device)?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `forceps, vacuum` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'forceps' and 'vacuum' retained inside parentheses.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M356. `question / Id10343 / guidance_hint`
- **Item:** `question / Id10343 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">If instrumentation was used to assist the delivery, record “YES” here, and skip to Id10330. These instruments (forceps or vacuum) may be placed on the baby’s head or in some cases used to assist with a breech delivery (forceps). If the response is "NO/DK/Ref", proceed with the next question.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">දරු ප්‍රසූතිය සඳහා ආධාරක උපකරණ භාවිත කළේ නම්, මෙහි "ඔව්" ලෙස සටහන් කර Id10330 වෙත යන්න. මෙම උපකරණ (ෆෝසෙප්ස් හෝ වැකියුම්) දරුවාගේ හිස මත තැබිය හැකි අතර සමහර අවස්ථාවලදී දරුවාගේ තට්ටම් පෙදෙස මුලින් බිහිවන ප්‍රසූතියකට (breech delivery) ආධාර කිරීමට (ෆෝසෙප්ස්) භාවිත කළ හැක. පිළිතුර "නැත/නොදනී/ප්‍රතික්ෂේප කළා" නම්, ඊළඟ ප්‍රශ්නයට යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">If assistive instruments were used for childbirth, record as "Yes" here and go to Id10330. These instruments (forceps or vacuum) can be placed on the child's head and in some instances (forceps) can be used to assist a delivery where the child's buttocks region delivers first (breech delivery). If the answer is "No/Don't know/Refused", go to the next question.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">දරු ප්‍රසූතිය සඳහා ආධාරක උපකරණ භාවිත කළේ නම්, මෙහි "ඔව්" ලෙස සටහන් කර Id10330 වෙත යන්න. මෙම උපකරණ (ෆෝසෙප්ස් අඬු හෝ වැකියුම් උරා ගැනීමේ උපකරණය) දරුවාගේ හිස මත තැබිය හැකි අතර සමහර අවස්ථාවලදී දරුවාගේ තට්ටම් පෙදෙස මුලින් බිහිවන ප්‍රසූතියකට ආධාර කිරීමට (ෆෝසෙප්ස් අඬු) භාවිත කළ හැක. පිළිතුර "නැත/නොදනී/පිළිතුරු දීම ප්‍රතික්ෂේප කළා" නම්, ඊළඟ ප්‍රශ්නයට යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">If assistive instruments were used for childbirth, record "Yes" here and go to Id10330. These instruments (forceps tongs or vacuum suction device) can be placed on the baby's head and in some cases (forceps tongs) can be used to assist a breech delivery where the baby's buttocks area is born first. If the answer is "No/Don't know/Refused to answer", go to the next question.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `breech, delivery` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(breech delivery)' in guidance (and '(forceps - අඬු)' / '(vacuum)' in CTX).) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M357. `question / Id10344 / label`
- **Item:** `question / Id10344 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10344) Was the delivery a Caesarean section?`
- **Previous Text:** `(Id10344) දරු ප්‍රසූතිය සිසේරියන් සැත්කමක් (Caesarean section) මගින් සිදු කළ එකක්ද?`
- **Blind Back-Translation (Before):** `(Id10344) Was the childbirth performed by a Caesarean operation (Caesarean section)?`
- **Corrected Text:** `(Id10344) දරු ප්‍රසූතිය සිසේරියන් සැත්කමක් මගින් සිදු කළ එකක්ද?`
- **Verified Back-Translation (After):** `(Id10344) Was the childbirth performed by a Caesarean section?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Caesarean, section` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(Caesarean section)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M358. `question / Id10344 / guidance_hint`
- **Item:** `question / Id10344 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Difficult deliveries and pregnancy in women with other medical problems is often managed by conducting an operative delivery known as Caesarean section. Again, family members would be well aware if such an operation had been conducted to deliver the baby, and will be reported by the respondent.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">අපහසු දරු ප්‍රසූති සහ වෙනත් වෛද්‍ය ගැටලු ඇති කාන්තාවන්ගේ ගර්භණීභාවය බොහෝ විට කළමනාකරණය කරනු ලබන්නේ සිසේරියන් සැත්කම (Caesarean section) ලෙස හඳුන්වන දරු ප්‍රසූති සැත්කමක් (ඔපරේෂන්) මගිනි. දරුවා බිහි කිරීම සඳහා එවැනි සැත්කමක් (ඔපරේෂන්) සිදු කළේ නම් ඒ පිළිබඳව පවුලේ සාමාජිකයන් හොඳින් දන්නා අතර, එය පිළිතුරු දෙන පුද්ගලයා විසින් වාර්තා කරනු ඇත.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Difficult childbirths and pregnancies of women with other medical problems are often managed through a delivery surgery (operation) called Caesarean surgery (Caesarean section). If such a surgery (operation) was performed to deliver the child, family members know well about it, and it will be reported by the respondent.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">අපහසු දරු ප්‍රසූති සහ වෙනත් වෛද්‍ය ගැටලු ඇති කාන්තාවන්ගේ ගර්භණීභාවය බොහෝ විට කළමනාකරණය කරනු ලබන්නේ සිසේරියන් සැත්කම ලෙස හඳුන්වන දරු ප්‍රසූති සැත්කමක් (ඔපරේෂන්) මගිනි. දරුවා බිහි කිරීම සඳහා එවැනි සැත්කමක් (ඔපරේෂන්) සිදු කළේ නම් ඒ පිළිබඳව පවුලේ සාමාජිකයන් හොඳින් දන්නා අතර, එය පිළිතුරු දෙන පුද්ගලයා විසින් වාර්තා කරනු ඇත.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Difficult deliveries and pregnancies of women with other medical problems are often managed by a childbirth surgery (operation) called a Caesarean section. If such a surgery (operation) was performed to deliver the baby, family members know well about it, and it will be reported by the respondent.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Caesarean, section` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(Caesarean section)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M359. `question / Id10382 / hint`
- **Item:** `question / Id10382 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the labour last for less than 24 hours (interviewer to enter 23 hours), or for more than 24 hours (interviewer to enter 25 hours)? If less than one hour enter 0. For don't know, enter "99." For refused, enter "88."
~~~
- **Previous Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ මතක් කරන්න: ප්‍රසව වේදනාව පැය 24කට වඩා අඩුවෙන් පැවතුණාද (සම්මුඛ පරීක්ෂක පැය 23 ලෙස ඇතුළත් කළ යුතුය), නැතහොත් පැය 24කට වඩා වැඩියෙන් පැවතුණාද (සම්මුඛ පරීක්ෂක පැය 25 ලෙස ඇතුළත් කළ යුතුය)? පැය එකකට වඩා අඩු නම් 0 ඇතුළත් කරන්න. නොදන්නේ නම්, "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent cannot answer, prompt like this: Did labor pain last less than 24 hours (interviewer should enter as 23 hours), or did it last more than 24 hours (interviewer should enter as 25 hours)? If less than one hour, enter 0. If unknown, enter "99". If answering was refused, enter "88".
~~~
- **Corrected Text:**
~~~text
පිළිතුරු දෙන පුද්ගලයාට පිළිතුරු දීමට නොහැකි නම්, මෙසේ මතක් කරන්න: ප්‍රසව වේදනාව පැය 24කට වඩා අඩුවෙන් පැවතුණාද (සම්මුඛ පරීක්ෂක පැය 23 ලෙස ඇතුළත් කළ යුතුය), නැතහොත් පැය 24ක් හෝ ඊට වැඩියෙන් පැවතුණාද (සම්මුඛ පරීක්ෂක පැය 25 ලෙස ඇතුළත් කළ යුතුය)? පැය එකකට වඩා අඩු නම් 0 ඇතුළත් කරන්න. නොදන්නේ නම්, "99" ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, "88" ඇතුළත් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent is unable to answer, prompt as follows: did labour pains last for less than 24 hours (interviewer should enter 23 hours), or for 24 hours or more (interviewer should enter 25 hours)? If less than one hour, enter 0. If unknown, enter "99". If refused to answer, enter "88".
~~~
- **Clinical / Verbal Autopsy Rationale:** Fallback threshold boundary gap at exact 24 hours: `'පැය 24කට වඩා අඩුවෙන්'` (`< 24h`) vs `'පැය 24කට වඩා වැඩියෙන්'` (`> 24h`) omits exact 24 hours; use `'පැය 24ක් හෝ ඊට වැඩියෙන්'`. (BT note: 'පැය 24කට වඩා අඩුවෙන්' vs 'පැය 24කට වඩා වැඩියෙන්' omits exact 24 hours.) VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M360. `question / Id10382 / guidance_hint`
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
<span style="color:blue">ප්‍රසව වේදනාව පැවති කාලය අලුත උපන් දරුවාගේ මෙන්ම මවගේද සුවසෙත සඳහා වැදගත් බලපෑමක් ඇති කරයි. වේදනාව ආරම්භ වූ අවස්ථාවේ සිට වැදෑමහ පිටවීම දක්වා ගත වූ සම්පූර්ණ ප්‍රසව වේදනාව පැය වලින් අසා සටහන් කරන්න. මෙම පිළිතුර බොහෝ දුරට නිශ්චිත මිණුමක් නොව ආසන්න අගයක් වනු ඇතැයි අපේක්ෂා කෙරේ. පැය 1කට වඩා අඩු නම් "0" පැය ලෙස ඇතුළත් කරන්න. වලංගු පිළිතුරක් 0 සහ 99 අතර වේ. පිළිතුර පැය 98කට වඩා වැඩි නම්, එය තහවුරු කරගෙන “98” ලෙස ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට නිශ්චිත කාලය මතක නැතිනම්, වෛද්‍යමය වශයෙන් වැදගත් වන දේ ලබා ගැනීමට මතක් කර දී සටහන් කරන්න: ප්‍රසව වේදනාව සහ දරු ප්‍රසූතිය පැවතුණේ:</span>
<span style="color:blue">● පැය 24කට වඩා අඩුවෙන් නම් - සම්මුඛ පරීක්ෂක පැය 23 ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● පැය 24කට වඩා වැඩියෙන් නම් – සම්මුඛ පරීක්ෂක පැය 25 ලෙස ඇතුළත් කළ යුතුය.</span>
<span style="color:blue">නොදන්නේ නම්, “99” ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, “88” ඇතුළත් කරන්න. ලබා දුන් කාලය පැය 88ක් ලෙස සඳහන් වුවහොත්, එම පිළිතුර පිළිතුරු දීම ප්‍රතික්ෂේප කිරීමක් ලෙස ස්වයංක්‍රීයව සටහන් වීම වැළැක්වීම සඳහා "87" ලෙස ඇතුළත් කරන්න. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The duration labor pains lasted has an important impact on the wellbeing of the newborn child as well as of the mother. Ask and record in hours the total labor pains elapsed from the time pains started until expulsion of the placenta. This answer is expected mostly to be an approximation rather than an exact measurement. If less than 1 hour enter as "0" hours. A valid answer is between 0 and 99. If the answer is more than 98 hours, confirm it and enter as “98”. If the respondent does not remember the exact duration, prompt and record to obtain what is medically important: if labor pains and childbirth lasted:</span>
<span style="color:blue">● Less than 24 hours - the interviewer should enter as 23 hours;</span>
<span style="color:blue">● More than 24 hours – the interviewer should enter as 25 hours.</span>
<span style="color:blue">If unknown, enter “99”. If refused to answer, enter “88”. If the given duration is stated as 88 hours, enter as "87" to prevent that answer from being automatically recorded as a refusal to answer. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ප්‍රසව වේදනාව පැවති කාලය අලුත උපන් දරුවාගේ මෙන්ම මවගේද සුවසෙත සඳහා වැදගත් බලපෑමක් ඇති කරයි. වේදනාව ආරම්භ වූ අවස්ථාවේ සිට වැදෑමහ පිටවීම දක්වා ගත වූ සම්පූර්ණ ප්‍රසව වේදනාව පැයවලින් අසා සටහන් කරන්න. මෙම පිළිතුර බොහෝ දුරට නිශ්චිත මිණුමක් නොව ආසන්න අගයක් වනු ඇතැයි අපේක්ෂා කෙරේ. පැය 1කට වඩා අඩු නම් "0" පැය ලෙස ඇතුළත් කරන්න. වලංගු පිළිතුරක් 0 සහ 99 අතර වේ. පිළිතුර පැය 98කට වඩා වැඩි නම්, එය තහවුරු කරගෙන “98” ලෙස ඇතුළත් කරන්න. පිළිතුරු දෙන පුද්ගලයාට නිශ්චිත කාලය මතක නැතිනම්, වෛද්‍යමය වශයෙන් වැදගත් වන දේ ලබා ගැනීමට මතක් කර දී සටහන් කරන්න: ප්‍රසව වේදනාව සහ දරු ප්‍රසූතිය පැවතුණේ:</span>
<span style="color:blue">● පැය 24කට වඩා අඩුවෙන් නම් - සම්මුඛ පරීක්ෂක පැය 23 ලෙස ඇතුළත් කළ යුතුය;</span>
<span style="color:blue">● පැය 24ක් හෝ ඊට වැඩියෙන් නම් – සම්මුඛ පරීක්ෂක පැය 25 ලෙස ඇතුළත් කළ යුතුය.</span>
<span style="color:blue">නොදන්නේ නම්, “99” ඇතුළත් කරන්න. පිළිතුරු දීම ප්‍රතික්ෂේප කළේ නම්, “88” ඇතුළත් කරන්න. ලබා දුන් කාලය පැය 88ක් ලෙස සඳහන් වුවහොත්, එම පිළිතුර පිළිතුරු දීම ප්‍රතික්ෂේප කිරීමක් ලෙස ස්වයංක්‍රීයව සටහන් වීම වැළැක්වීම සඳහා "87" ලෙස ඇතුළත් කරන්න. </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The duration of labour pains has an important impact on the well-being of the newborn baby as well as the mother. Ask and record in hours the total labour pains elapsed from the onset of pain until the expulsion of the placenta. It is expected that this answer will mostly be an approximate value rather than an exact measurement. If less than 1 hour, enter "0" hours. A valid answer is between 0 and 99. If the answer is more than 98 hours, confirm it and enter “98”. If the respondent does not remember the exact time, prompt and record to obtain what is medically important: if labour pains and childbirth lasted:</span>
<span style="color:blue">● Less than 24 hours - interviewer should enter 23 hours;</span>
<span style="color:blue">● 24 hours or more – interviewer should enter 25 hours.</span>
<span style="color:blue">If unknown, enter “99”. If refused to answer, enter “88”. If the given duration is stated as 88 hours, enter "87" to prevent that answer from being automatically recorded as a refusal to answer. </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Fallback threshold boundary gap at exact 24 hours: `'පැය 24කට වඩා අඩුවෙන් නම්'` (`< 24h`) vs `'පැය 24කට වඩා වැඩියෙන් නම්'` (`> 24h`) omits exact 24 hours; use `'පැය 24ක් හෝ ඊට වැඩියෙන් නම්'`. VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M361. `question / Id10387 / label`
- **Item:** `question / Id10387 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10387) Was the delivery normal vaginal, without forceps or vacuum?`
- **Previous Text:** `(Id10387) දරු ප්‍රසූතිය අඬු (forceps) හෝ වැකියුම් (vacuum) ආධාරයක් නොමැති සාමාන්‍ය යෝනි මාර්ගික දරු ප්‍රසූතියක්ද?`
- **Blind Back-Translation (Before):** `(Id10387) Was the childbirth a normal vaginal delivery without assistance of tongs (forceps) or vacuum (vacuum)?`
- **Corrected Text:** `(Id10387) දරු ප්‍රසූතිය අඬු (ෆෝසෙප්ස්) හෝ වැකියුම් (උරා ගැනීමේ උපකරණය) ආධාරයක් නොමැති සාමාන්‍ය යෝනි මාර්ගික දරු ප්‍රසූතියක්ද?`
- **Verified Back-Translation (After):** `(Id10387) Was the delivery a normal vaginal delivery without the assistance of tongs (forceps) or vacuum (suction device)?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `forceps, vacuum` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(forceps)' and '(vacuum)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M362. `question / Id10388 / label`
- **Item:** `question / Id10388 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10388) Was the delivery vaginal, with forceps or vacuum?`
- **Previous Text:** `(Id10388) දරු ප්‍රසූතිය අඬු (forceps) හෝ වැකියුම් (vacuum) ආධාරයෙන් සිදුකළ යෝනි මාර්ගික දරු ප්‍රසූතියක්ද?`
- **Blind Back-Translation (Before):** `(Id10388) Was the childbirth a vaginal delivery performed with the assistance of tongs (forceps) or vacuum (vacuum)?`
- **Corrected Text:** `(Id10388) දරු ප්‍රසූතිය අඬු (ෆෝසෙප්ස්) හෝ වැකියුම් (උරා ගැනීමේ උපකරණය) ආධාරයෙන් සිදුකළ යෝනි මාර්ගික දරු ප්‍රසූතියක්ද?`
- **Verified Back-Translation (After):** `(Id10388) Was the delivery a vaginal delivery performed with the assistance of tongs (forceps) or vacuum (suction device)?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `forceps, vacuum` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(forceps)' and '(vacuum)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M363. `question / Id10393 / label`
- **Item:** `question / Id10393 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10393) Did you/the baby's mother receive tetanus toxoid (TT) vaccine?`
- **Previous Text:** `(Id10393) ඔබ/දරුවාගේ මව පිටගැස්ම එන්නත (TT එන්නත) ලබාගත්තාද?`
- **Blind Back-Translation (Before):** `(Id10393) Did you/the child's mother receive the tetanus vaccine (TT vaccine)?`
- **Corrected Text:** `(Id10393) ඔබ/දරුවාගේ මව පිටගැස්ම එන්නත (ටී.ටී. එන්නත) ලබාගත්තාද?`
- **Verified Back-Translation (After):** `(Id10393) Did you/the baby's mother receive the tetanus vaccine (TT vaccine)?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `TT` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'TT' retained inside parentheses.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M364. `question / Id10413_a / hint`
- **Item:** `question / Id10413_a / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `[ If deceased smoked for less than 1 month, enter 1 month as duration for the VA interview. ]`
- **Previous Text:** `[ මියගිය පුද්ගලයා මාස 1කට වඩා අඩු කාලයක් දුම්බී ඇත්නම්, වාචික මරණ පරීක්ෂණ සම්මුඛ සාකච්ඡාව සඳහා කාලය මාස 1ක් ලෙස ඇතුළත් කරන්න. ]`
- **Blind Back-Translation (Before):** `[ If the deceased person has smoked for less than 1 month, enter the duration for the verbal autopsy interview as 1 month. ]`
- **Corrected Text:** `[ මියගිය පුද්ගලයා මාස 1කට වඩා අඩු කාලයක් දුම්බී ඇත්නම්, මරණයට හේතුව පිළිබඳ වාචික විමසීම් සම්මුඛ සාකච්ඡාව සඳහා දුම්බිව් කාලය මාස 1ක් ලෙස ඇතුළත් කරන්න. ]`
- **Verified Back-Translation (After):** `[ If the deceased person smoked for less than 1 month, enter the duration of smoking as 1 month for the verbal autopsy interview. ]`
- **Clinical / Verbal Autopsy Rationale:** Ambiguous duration referent + forensic `'මරණ පරීක්ෂණ'` calque: `'වාචික මරණ පරීක්ෂණ සම්මුඛ සාකච්ඡාව සඳහා කාලය මාස 1ක් ලෙස ඇතුළත් කරන්න'` reads as 'enter the duration FOR/OF the verbal autopsy interview as 1 month' instead of specifying *smoking duration* (`'මෙම සම්මුඛ සාකච්ඡාව සඳහා දුම්බිව් කාලය මාස 1ක් ලෙස ඇතුළත් කරන්න'`), and uses forensic `'මරණ පරීක්ෂණ'`. VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M365. `question / Id10419 / label`
- **Item:** `question / Id10419 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10419) Did (s)he receive oral rehydration salts?`
- **Previous Text:** `(Id10419) ඔහුට/ඇයට මුඛ ප්‍රතිජලන ලවණ (ඕ.ආර්.එස්. / ජීවන ලවණ) ලැබුණාද?`
- **Blind Back-Translation (Before):** `(Id10419) Did he/she receive oral rehydration salts (O.R.S. / Jeewana Lawana [life salts])?`
- **Corrected Text:** `(Id10419) ඔහුට/ඇයට මුඛ ප්‍රතිජලන ලවණ — ඕ.ආර්.එස්. / ජීවනී (ලුණු-සීනි දියර පැකට්) ලැබුණාද?`
- **Verified Back-Translation (After):** `(Id10419) Did he/she receive Oral Rehydration Salts — ORS / Jeewani (salt-sugar solution packets)?`
- **Clinical / Verbal Autopsy Rationale:** Literal `'ජීවන ලවණ'` ('life salts') calque without everyday Sri Lankan ORS explanation: in Sri Lanka, ORS packets are universally known as `'ජීවනී (ඕ.ආර්.එස්. / ලුණු-සීනි දියර පැකට්)'`, not `'ජීවන ලවණ'`. Add recognizable everyday Sinhala gloss. (BT note: Uses 'ජීවන ලවණ' (life salts / Jeewani-style calque) alongside 'ඕ.ආර්.එස්.'; no salt-sugar water explanation in label.) VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M366. `question / Id10419 / guidance_hint`
- **Item:** `question / Id10419 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Oral rehydration salts are supplied as a packet of powder which is to be dissolved in water and given to individuals suffering from diarrhoea, particularly children. This is an effective remedy which is known to prevent death. This question only refers to packets supplied by health professionals, and not home-made solutions. This question is directed to assess the availability and access to health services.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">මුඛ ප්‍රතිජලන ලවණ (ඕ.ආර්.එස්. / ජීවන ලවණ) ලබා දෙන්නේ කුඩු පැකට්ටුවක් ලෙස වන අතර එය වතුරේ දියකර පාචනය (බඩ යාම) වැළඳී ඇති පුද්ගලයින්ට, විශේෂයෙන් ළමයින්ට ලබා දිය යුතුය. මෙය මරණය වළක්වා ගැනීමට උපකාරී වන ඵලදායී ප්‍රතිකර්මයකි. මෙම ප්‍රශ්නය අදාළ වන්නේ සෞඛ්‍ය වෘත්තිකයන් විසින් ලබා දෙන පැකට් සඳහා පමණක් වන අතර ගෙදරදී සාදන දියර සඳහා නොවේ. මෙම ප්‍රශ්නය යොමු කර ඇත්තේ සෞඛ්‍ය සේවා ලබා ගැනීමේ හැකියාව සහ ප්‍රවේශය තක්සේරු කිරීමටයි.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Oral rehydration salts (O.R.S. / Jeevani salts [ඕ.ආර්.එස්. / ජීවන ලවණ]) are given as a powder packet, which should be dissolved in water and given to people suffering from diarrhea (loose bowels), especially children. This is an effective remedy helping to prevent death. This question applies only to packets provided by health professionals and not to homemade fluids. This question is directed at assessing availability of and access to health services.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">මුඛ ප්‍රතිජලන ලවණ — ඕ.ආර්.එස්. / ජීවනී (ලුණු-සීනි දියර පැකට්) ලබා දෙන්නේ කුඩු පැකට්ටුවක් ලෙස වන අතර එය වතුරේ දියකර පාචනය (බඩ යාම) වැළඳී ඇති පුද්ගලයින්ට, විශේෂයෙන් ළමයින්ට ලබා දිය යුතුය. මෙය මරණය වළක්වා ගැනීමට උපකාරී වන ඵලදායී ප්‍රතිකර්මයකි. මෙම ප්‍රශ්නය අදාළ වන්නේ සෞඛ්‍ය වෘත්තිකයන් විසින් ලබා දෙන පැකට් සඳහා පමණක් වන අතර ගෙදරදී සාදන දියර සඳහා නොවේ. මෙම ප්‍රශ්නය යොමු කර ඇත්තේ සෞඛ්‍ය සේවා ලබා ගැනීමේ හැකියාව සහ ප්‍රවේශය තක්සේරු කිරීමටයි.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Oral Rehydration Salts — ORS / Jeewani (salt-sugar solution packets) are given as a powder packet which should be dissolved in water and given to people suffering from diarrhoea (loose stools), especially children. This is an effective remedy that helps prevent death. This question applies only to packets provided by health professionals and not to solutions made at home. This question is aimed at assessing availability of and access to healthcare services.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Literal `'ජීවන ලවණ'` ('life salts') calque; update parenthetical to Sri Lankan clinical/everyday `'ඕ.ආර්.එස්. / ජීවනී (ලුණු-සීනි දියර පැකට්)'`. (BT note: Uses native Sinhala script 'ඕ.ආර්.එස්. / ජීවන ලවණ' (note: ජීවන ලවණ literally 'life salts', check against Sri Lankan clinical brand Jeevani / simple salt-sugar solution glossary rule).) VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M367. `question / Id10421 / guidance_hint`
- **Item:** `question / Id10421 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">A blood transfusion is also an indication of the severity of the illness, and can be suggestive of causes of death associated with acute blood loss.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ලේ (රුධිරය) ලබා දීම (blood transfusion) මගින්ද අසනීපයේ බරපතලකම පෙන්නුම් කරන අතර, අධික ලෙස ලේ (රුධිරය) වහනය වීම හා සම්බන්ධ මරණයට හේතු පෙන්නුම් කළ හැකිය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Giving blood (blood transfusion) also indicates the severity of the illness, and can indicate causes of death associated with excessive blood loss.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ලේ (රුධිරය) පිටතින් ලබා දීම මගින්ද අසනීපයේ බරපතලකම පෙන්නුම් කරන අතර, අධික ලෙස ලේ (රුධිරය) වහනය වීම හා සම්බන්ධ මරණයට හේතු පෙන්නුම් කළ හැකිය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Giving blood externally (blood transfusion) also indicates the severity of the illness, and may indicate causes of death associated with heavy blood loss (bleeding).</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `blood, transfusion` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(blood transfusion)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M368. `question / Id10423 / label`
- **Item:** `question / Id10423 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10423) Did (s)he receive (or need) injectable antibiotics?`
- **Previous Text:** `(Id10423) ඔහුට/ඇයට එන්නත් මගින් ලබා දෙන ප්‍රතිජීවක (antibiotics) ලැබුණාද (හෝ අවශ්‍ය වූවාද)?`
- **Blind Back-Translation (Before):** `(Id10423) Did he/she receive (or need) injectable antibiotics (antibiotics)?`
- **Corrected Text:** `(Id10423) ඔහුට/ඇයට එන්නත් මගින් ලබා දෙන ප්‍රතිජීවක (බැක්ටීරියා ආසාදනවලට දෙන බෙහෙත්) ලැබුණාද (හෝ අවශ්‍ය වූවාද)?`
- **Verified Back-Translation (After):** `(Id10423) Did he/she receive (or need) injectable antibiotics (medicines given for bacterial infections)?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `antibiotics` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(antibiotics)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M369. `question / Id10423 / hint`
- **Item:** `question / Id10423 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Injectable antibiotics exclude immunisations, vaccines and pain killers. Antibiotics are given against infection (i.e., germs).`
- **Previous Text:** `එන්නත් මගින් ලබා දෙන ප්‍රතිජීවක (antibiotics) වලට ප්‍රතිශක්තිකරණ, එන්නත් සහ වේදනා නාශක ඇතුළත් නොවේ. ප්‍රතිජීවක ලබා දෙන්නේ ආසාදනවලට (එනම් විෂබීජවලට) එරෙහිවය.`
- **Blind Back-Translation (Before):** `Injectable antibiotics (antibiotics) do not include immunizations, vaccines, and painkillers. Antibiotics are given against infections (that is, germs).`
- **Corrected Text:** `එන්නත් මගින් ලබා දෙන ප්‍රතිජීවකවලට ප්‍රතිශක්තිකරණ, එන්නත් සහ වේදනා නාශක ඇතුළත් නොවේ. ප්‍රතිජීවක ලබා දෙන්නේ ආසාදනවලට (එනම් විෂබීජවලට) එරෙහිවය.`
- **Verified Back-Translation (After):** `Injectable antibiotics do not include immunizations, vaccines, and painkillers. Antibiotics are given against infections (i.e., germs).`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `antibiotics` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical English `(antibiotics)`.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M370. `question / Id10423 / guidance_hint`
- **Item:** `question / Id10423 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Injectable antibiotics exclude immunizations, vaccines and pain killers. Injectable antibiotics are medications against bacterial infections administered by needle. They are indicative of serious infection of any part or parts of the body, and are administered almost always only in health facilities. However, details of such treatment may or may not be shared with family members.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">එන්නත් මගින් ලබා දෙන ප්‍රතිජීවක (antibiotics) වලට ප්‍රතිශක්තිකරණ, එන්නත් සහ වේදනා නාශක ඇතුළත් නොවේ. එන්නත් මගින් ලබා දෙන ප්‍රතිජීවක යනු ඉඳිකටුවක් මගින් ශරීරගත කරන බැක්ටීරියා ආසාදනවලට එරෙහි ඖෂධ වේ. ඒවායින් ශරීරයේ යම් කොටසක හෝ කොටස් කිහිපයක ඇති බරපතල ආසාදනයක් පෙන්නුම් කරන අතර, ඒවා සෑම විටම පාහේ ලබා දෙන්නේ සෞඛ්‍ය පහසුකම් මධ්‍යස්ථාන තුළදී පමණි. කෙසේ වෙතත්, එවැනි ප්‍රතිකාර පිළිබඳ විස්තර පවුලේ සාමාජිකයන් සමඟ බෙදාගෙන තිබිය හැකිය හෝ නොතිබිය හැකිය.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Injectable antibiotics (antibiotics) do not include immunizations, vaccines, and painkillers. Injectable antibiotics are medicines against bacterial infections introduced into the body via a needle. They indicate a serious infection in one or several parts of the body, and are almost always given only within health facilities. However, details of such treatments might or might not have been shared with family members.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">එන්නත් මගින් ලබා දෙන ප්‍රතිජීවකවලට ප්‍රතිශක්තිකරණ, එන්නත් සහ වේදනා නාශක ඇතුළත් නොවේ. එන්නත් මගින් ලබා දෙන ප්‍රතිජීවක යනු ඉඳිකටුවක් මගින් ශරීරගත කරන බැක්ටීරියා ආසාදනවලට එරෙහි ඖෂධ වේ. ඒවායින් ශරීරයේ යම් කොටසක හෝ කොටස් කිහිපයක ඇති බරපතල ආසාදනයක් පෙන්නුම් කරන අතර, ඒවා සෑම විටම පාහේ ලබා දෙන්නේ සෞඛ්‍ය පහසුකම් මධ්‍යස්ථාන තුළදී පමණි. කෙසේ වෙතත්, එවැනි ප්‍රතිකාර පිළිබඳ විස්තර පවුලේ සාමාජිකයන් සමඟ බෙදාගෙන තිබිය හැකිය හෝ නොතිබිය හැකිය.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Injectable antibiotics do not include immunizations, vaccines, and painkillers. Injectable antibiotics are medicines against bacterial infections administered into the body via a needle. They indicate a serious infection in one or several parts of the body, and they are almost always administered only within health facilities. However, details of such treatment may or may not have been shared with family members.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `antibiotics` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(antibiotics)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M371. `question / Id10424 / label`
- **Item:** `question / Id10424 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10424) Did (s)he receive (or need) antiretroviral therapy (ART)?`
- **Previous Text:** `(Id10424) ඔහුට/ඇයට ප්‍රති-ප්‍රතිවෛරස් ඖෂධ ප්‍රතිකාර (ART) ලැබුණාද (හෝ ඒ සඳහා අවශ්‍යතාවක් තිබුණාද)?`
- **Blind Back-Translation (Before):** `(Id10424) Did he/she receive (or was there a need for) antiretroviral drug therapy (ART)?`
- **Corrected Text:** `(Id10424) ඔහුට/ඇයට එච්.අයි.වී. රෝගය සඳහා දෙන ප්‍රතිවෛරස් ඖෂධ ප්‍රතිකාර (ඒ.ආර්.ටී.) ලැබුණාද (හෝ ඒ සඳහා අවශ්‍යතාවක් තිබුණාද)?`
- **Verified Back-Translation (After):** `(Id10424) Did he/she receive (or have a need for) antiretroviral drug therapy (ART) given for HIV disease?`
- **Clinical / Verbal Autopsy Rationale:** Opaque technical calque + raw Latin `'(ART)'`: `'ප්‍රති-ප්‍රතිවෛරස් ඖෂධ ප්‍රතිකාර (ART)'` ('anti-antiviral drug therapy (ART)') fails the Say-It-Aloud patient-sentence test and retains raw Latin `'ART'`. Gloss plainly in Sinhala as `'එච්.අයි.වී. රෝගය සඳහා දෙන ප්‍රතිවෛරස් ඖෂධ ප්‍රතිකාර (ඒ.ආර්.ටී.)'`. (BT note: Parenthetical raw Latin '(ART)' retained; 'ප්‍රති-ප්‍රතිවෛරස්' literally 'anti-antiviral' (technical calque for antiretroviral, without everyday HIV medicine gloss).) VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M372. `question / Id10424 / guidance_hint`
- **Item:** `question / Id10424 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">ART drug therapy is given to patients with HIV. This therapy consists of pills for adults and often liquid suspensions (syrups) for children that are taken usually on a daily and a long term basis. This question may or may not be relevant, given the epidemiological profile of the country or region of the country where this questionnaire is being administered. Also, the patient’s relatives may not know these details. Explain the question carefully, and record the response accordingly.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ART ඖෂධ ප්‍රතිකාර (HIV සඳහා ලබා දෙන ඖෂධ) ලබා දෙන්නේ HIV ආසාදිත රෝගීන්ට ය. මෙම ප්‍රතිකාරය වැඩිහිටියන් සඳහා පෙති සහ ළමුන් සඳහා බොහෝ විට දියර බෙහෙත් (සිරප්) ලෙස සාමාන්‍යයෙන් දිනපතා සහ දිගුකාලීනව ලබා දෙනු ලැබේ. මෙම ප්‍රශ්නාවලිය ක්‍රියාත්මක වන රටේ හෝ කලාපයේ රෝග තත්ත්වය අනුව මෙම ප්‍රශ්නය අදාළ විය හැකිය හෝ නොවීමටද ඉඩ ඇත. එසේම, රෝගියාගේ ඥාතීන් මෙම තොරතුරු නොදැන සිටිය හැකිය. ප්‍රශ්නය හොඳින් පැහැදිලි කර, ඒ අනුව පිළිතුර සටහන් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">ART drug therapy (medicines given for HIV) is given to HIV-infected patients. This treatment is usually given daily and long-term as pills for adults and often liquid medicine (syrup) for children. Depending on the disease situation in the country or region where this questionnaire is implemented, this question may or may not apply. Also, relatives of the patient might not know this information. Explain the question well, and record the answer accordingly.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ඒ.ආර්.ටී. ඖෂධ ප්‍රතිකාර (එච්.අයි.වී. සඳහා ලබා දෙන ඖෂධ) ලබා දෙන්නේ එච්.අයි.වී. ආසාදිත රෝගීන්ට ය. මෙම ප්‍රතිකාරය වැඩිහිටියන් සඳහා පෙති සහ ළමුන් සඳහා බොහෝ විට දියර බෙහෙත් (සිරප්) ලෙස සාමාන්‍යයෙන් දිනපතා සහ දිගුකාලීනව ලබා දෙනු ලැබේ. මෙම ප්‍රශ්නාවලිය ක්‍රියාත්මක වන රටේ හෝ කලාපයේ රෝග තත්ත්වය අනුව මෙම ප්‍රශ්නය අදාළ විය හැකිය හෝ නොවීමටද ඉඩ ඇත. එසේම, රෝගියාගේ ඥාතීන් මෙම තොරතුරු නොදැන සිටිය හැකිය. ප්‍රශ්නය හොඳින් පැහැදිලි කර, ඒ අනුව පිළිතුර සටහන් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">ART drug therapy (medicines given for HIV) is given to HIV-infected patients. This treatment is usually given daily and long-term, as pills for adults and often as liquid medicine (syrup) for children. Depending on the disease situation in the country or region where this questionnaire is implemented, this question may or may not be relevant. Also, the patient's relatives might not know this information. Explain the question well, and record the answer accordingly.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ART, HIV` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains Latin 'ART' and 'HIV'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M373. `question / Id10446 / label`
- **Item:** `question / Id10446 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10446) Has the deceased’s (biological) mother ever been told she had HIV/AIDS by a health worker?`
- **Previous Text:** `(Id10446) මියගිය පුද්ගලයාගේ (වැදූ) මවට ඇයට HIV/AIDS ඇති බවට සෞඛ්‍ය සේවකයෙකු කවදා හෝ පවසා තිබේද?`
- **Blind Back-Translation (Before):** `(Id10446) Has a health worker ever told the deceased person's (biological/birth) mother that she had HIV/AIDS?`
- **Corrected Text:** `(Id10446) මියගිය පුද්ගලයාගේ (වැදූ) මවට ඇයට එච්.අයි.වී./ඒඩ්ස් ඇති බවට සෞඛ්‍ය සේවකයෙකු කවදා හෝ පවසා තිබේද?`
- **Verified Back-Translation (After):** `(Id10446) Has a health worker ever told the deceased person's (biological/birth) mother that she has HIV/AIDS?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIV/AIDS` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'HIV/AIDS' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M374. `question / botecrn / label`
- **Item:** `question / botecrn / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Civil registration: "This refers to the legal death certificate obtained from the civil registration authorities (show image of local death certificate if available)."
~~~
- **Previous Text:**
~~~text
උප්පැන්න හා මරණ ලියාපදිංචි කිරීමේ කාර්යාලය (Civil registration): "මෙහිදී අදහස් කරන්නේ උප්පැන්න හා මරණ ලියාපදිංචි කිරීමේ බලධාරීන්ගෙන් ලබාගත් නිල මරණ සහතිකයයි (තිබේ නම් ප්‍රාදේශීය මරණ සහතිකයේ ඡායාරූපයක් පෙන්වන්න)."
~~~
- **Blind Back-Translation (Before):**
~~~text
Birth and Death Registration Office (Civil registration): "What is meant here is the official death certificate obtained from the birth and death registration authorities (if available, show a photograph of the local death certificate)."
~~~
- **Corrected Text:**
~~~text
උප්පැන්න හා මරණ ලියාපදිංචි කිරීමේ කාර්යාලය (සිවිල් ලියාපදිංචිය): "මෙහිදී අදහස් කරන්නේ උප්පැන්න හා මරණ ලියාපදිංචි කිරීමේ බලධාරීන්ගෙන් ලබාගත් නිල මරණ සහතිකයයි (තිබේ නම් ප්‍රාදේශීය මරණ සහතිකයේ ඡායාරූපයක් පෙන්වන්න)."
~~~
- **Verified Back-Translation (After):**
~~~text
Birth and Death Registration Office (Civil Registration): "Here what is meant is the official death certificate obtained from the birth and death registration authorities (show a photograph of a local death certificate if available)."
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Civil, registration` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(Civil registration)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M375. `question / Id10069_a / guidance_hint`
- **Item:** `question / Id10069_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask to see the certificate or death registration paperwork. Interviewers should be familiarized with the local civil registry authority and the appropriate death registration form(s) that contain the relevant death registration information as requested in this section. If "YES" and the paperwork is available, continue with Id10070–Id10073. If the paperworkis not available, skip to Id10462.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">සහතිකය හෝ මරණ ලියාපදිංචිය පිළිබඳ ලිපි ලේඛන බැලීමට ඉල්ලන්න. සම්මුඛ පරීක්ෂකවරුන් ප්‍රාදේශීය උප්පැන්න සහ මරණ ලියාපදිංචි කාර්යාලය (රෙජිස්ට්‍රාර් කාර්යාලය) සහ මෙම කොටසේ ඉල්ලා ඇති පරිදි අදාළ මරණ ලියාපදිංචි තොරතුරු අඩංගු නිවැරදි මරණ ලියාපදිංචි පෝරමය (හෝ පෝරම) පිළිබඳව දැනුවත් විය යුතුය. පිළිතුර "ඔව්" (YES) වී ලිපි ලේඛන තිබේ නම්, Id10070–Id10073 වෙත ඉදිරියට යන්න. ලිපි ලේඛන නොමැති නම්, Id10462 වෙත මඟහැර යන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask to see the certificate or death registration documents. Interviewers should be familiar with the local Birth and Death Registration Office (Registrar's Office) and the proper death registration form (or forms) containing the relevant death registration information as requested in this section. If the answer is "Yes" (YES) and documents are available, proceed forward to Id10070–Id10073. If documents are not available, skip to Id10462.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">සහතිකය හෝ මරණ ලියාපදිංචිය පිළිබඳ ලිපි ලේඛන බැලීමට ඉල්ලන්න. සම්මුඛ පරීක්ෂකවරුන් ප්‍රාදේශීය උප්පැන්න සහ මරණ ලියාපදිංචි කාර්යාලය (රෙජිස්ට්‍රාර් කාර්යාලය) සහ මෙම කොටසේ ඉල්ලා ඇති පරිදි අදාළ මරණ ලියාපදිංචි තොරතුරු අඩංගු නිවැරදි මරණ ලියාපදිංචි පෝරමය (හෝ පෝරම) පිළිබඳව දැනුවත් විය යුතුය. පිළිතුර "ඔව්" වී ලිපි ලේඛන තිබේ නම්, Id10070–Id10073 වෙත ඉදිරියට යන්න. ලිපි ලේඛන නොමැති නම්, Id10462 වෙත මඟහැර යන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask to see the certificate or documents regarding death registration. Interviewers should be aware of the local births and deaths registration office (Registrar's Office) and the correct death registration form (or forms) containing the relevant death registration information as requested in this section. If the answer is "Yes" and documents are available, proceed to Id10070–Id10073. If documents are not available, skip to Id10462.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `YES` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Contains parenthetical Latin '(YES)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M376. `question / Id10072 / guidance_hint`
- **Item:** `question / Id10072 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record the full details of place of registration. This may include the name of the village/town/municipality where the death was registered. Enter “-“, if this information is not available. The project site may add a drop-down list of location options.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ලියාපදිංචි කළ ස්ථානය පිළිබඳ සම්පූර්ණ තොරතුරු සටහන් කරන්න. මරණය ලියාපදිංචි කළ ගම/නගරය/මහනගර සභාවේ නම මෙයට ඇතුළත් විය හැක. මෙම තොරතුරු නොමැති නම් “-“ ඇතුළත් කරන්න. ව්‍යාපෘති අඩවිය මඟින් ස්ථාන විකල්ප සහිත ඩ්‍රොප්-ඩවුන් (drop-down) ලැයිස්තුවක් එක් කළ හැක.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Record complete information on the place registered. This may include the name of the village/town/municipal council where the death was registered. If this information is unavailable enter “-“. The project site can add a drop-down (drop-down) list with location options.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ලියාපදිංචි කළ ස්ථානය පිළිබඳ සම්පූර්ණ තොරතුරු සටහන් කරන්න. මරණය ලියාපදිංචි කළ ගම/නගරය/මහනගර සභාවේ නම මෙයට ඇතුළත් විය හැක. මෙම තොරතුරු නොමැති නම් "-" ඇතුළත් කරන්න. ව්‍යාපෘති අඩවිය මඟින් ස්ථාන විකල්ප සහිත පහළට විහිදෙන ලැයිස්තුවක් එක් කළ හැක.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Record complete details regarding the place of registration. This may include the name of the village/town/municipal council where the death was registered. If this information is not available, enter "-". The project site may add a drop-down list with location options.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Malformed double-left smart quotes `'“-“'` + raw parenthetical English `'(drop-down)'`; use ASCII `'"-"'` and pure Sinhala. (BT note: Contains parenthetical Latin '(drop-down)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M377. `question / Id10073 / hint`
- **Item:** `question / Id10073 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Record the National Identification Number. For newborns that have no ID number, use the mother’s ID. If the mother’s ID is not available, use the father’s ID. If this information is unknown or not available, enter “-“. Note whose ID was entered in the blank after the ID has been recorded.
~~~
- **Previous Text:**
~~~text
ජාතික හැඳුනුම්පත් අංකය සටහන් කරන්න. හැඳුනුම්පත් අංකයක් නොමැති අලුත උපන් බිළිඳුන් සඳහා, මවගේ හැඳුනුම්පත් අංකය භාවිතා කරන්න. මවගේ හැඳුනුම්පත් අංකය නොමැති නම්, පියාගේ හැඳුනුම්පත් අංකය භාවිතා කරන්න. මෙම තොරතුරු නොදන්නේ නම් හෝ නොමැති නම් “-“ ඇතුළත් කරන්න. හැඳුනුම්පත් අංකය සටහන් කිරීමෙන් පසු එය කාගේ හැඳුනුම්පතක්ද යන්න හිස්තැනේ සටහන් කරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Record the National Identity Card number. For newborn infants without an identity card number, use the mother's identity card number. If the mother's identity card number is not available, use the father's identity card number. If this information is unknown or not available, enter “-“. After recording the identity card number, note in the blank space whose identity card it is.
~~~
- **Corrected Text:**
~~~text
ජාතික හැඳුනුම්පත් අංකය සටහන් කරන්න. හැඳුනුම්පත් අංකයක් නොමැති අලුත උපන් බිළිඳුන් සඳහා, මවගේ හැඳුනුම්පත් අංකය භාවිත කරන්න. මවගේ හැඳුනුම්පත් අංකය නොමැති නම්, පියාගේ හැඳුනුම්පත් අංකය භාවිත කරන්න. මෙම තොරතුරු නොදන්නේ නම් හෝ නොමැති නම් "-" ඇතුළත් කරන්න. හැඳුනුම්පත් අංකය සටහන් කිරීමෙන් පසු එය කාගේ හැඳුනුම්පතක්ද යන්න හිස්තැනේ සටහන් කරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Record the National Identity Card number. For newborn infants without an ID number, use the mother's ID number. If there is no mother's ID number, use the father's ID number. If this information is unknown or not available, enter "-". After recording the ID number, note whose ID card it is in the space.
~~~
- **Clinical / Verbal Autopsy Rationale:** Malformed double-left smart quotes `'“-“'` (`U+201C` on both sides of hyphen); use ASCII `'"-"'`. (BT note: Uses two left smart quotes `“-“`.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M378. `question / Id10073 / guidance_hint`
- **Item:** `question / Id10073 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record the National Identification Number. For new-borns that have no ID number, use the mother’s ID. If the mother’s ID is not available, use the father’s ID. If this information is unknown or not available, enter “-“. Note whose ID was entered in the blank after the ID has been recorded.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ජාතික හැඳුනුම්පත් අංකය සටහන් කරන්න. හැඳුනුම්පත් අංකයක් නොමැති අලුත උපන් බිළිඳුන් සඳහා, මවගේ හැඳුනුම්පත් අංකය භාවිතා කරන්න. මවගේ හැඳුනුම්පත් අංකය නොමැති නම්, පියාගේ හැඳුනුම්පත් අංකය භාවිතා කරන්න. මෙම තොරතුරු නොදන්නේ නම් හෝ නොමැති නම් “-“ ඇතුළත් කරන්න. හැඳුනුම්පත් අංකය සටහන් කිරීමෙන් පසු එය කාගේ හැඳුනුම්පතක්ද යන්න හිස්තැනේ සටහන් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Record the National Identity Card number. For newborn infants who do not have an identity card number, use the mother's identity card number. If the mother's identity card number is unavailable, use the father's identity card number. If this information is unknown or unavailable enter “-“. After recording the identity card number, note in the space whose identity card it is.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ජාතික හැඳුනුම්පත් අංකය සටහන් කරන්න. හැඳුනුම්පත් අංකයක් නොමැති අලුත උපන් බිළිඳුන් සඳහා, මවගේ හැඳුනුම්පත් අංකය භාවිත කරන්න. මවගේ හැඳුනුම්පත් අංකය නොමැති නම්, පියාගේ හැඳුනුම්පත් අංකය භාවිත කරන්න. මෙම තොරතුරු නොදන්නේ නම් හෝ නොමැති නම් "-" ඇතුළත් කරන්න. හැඳුනුම්පත් අංකය සටහන් කිරීමෙන් පසු එය කාගේ හැඳුනුම්පතක්ද යන්න හිස්තැනේ සටහන් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Record the National Identity Card number. For newborn infants without an ID number, use the mother's ID number. If there is no mother's ID number, use the father's ID number. If this information is unknown or not available, enter "-". After recording the ID number, note whose ID card it is in the space.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Malformed double-left smart quotes `'“-“'` (`U+201C` on both sides of hyphen); use ASCII `'"-"'`. VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M379. `question / Id10462 / hint`
- **Item:** `question / Id10462 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
The following information serves only to complete cause of death information in some environments. In routine CRVS this information could be skipped in the interview, and information be collected from other sources, if available.
~~~
- **Previous Text:**
~~~text
පහත තොරතුරු යොදාගනු ලබන්නේ ඇතැම් පරිසරයන්හි මරණයට හේතුව පිළිබඳ තොරතුරු සම්පූර්ණ කිරීමට පමණි. සාමාන්‍ය උප්පැන්න සහ මරණ ලියාපදිංචි කිරීමේ ක්‍රියාවලියේදී (CRVS) මෙම තොරතුරු සම්මුඛ සාකච්ඡාව මඟහැරිය හැකි අතර, ලබාගත හැක්කේ නම් වෙනත් මූලාශ්‍රවලින් එම තොරතුරු රැස්කරගත හැක.
~~~
- **Blind Back-Translation (Before):**
~~~text
The information below is used only in some environments/settings to complete cause-of-death information. In routine birth and death registration processes (CRVS), this information may skip the interview, and if obtainable, that information may be collected from other sources.
~~~
- **Corrected Text:**
~~~text
පහත තොරතුරු යොදාගනු ලබන්නේ ඇතැම් පරිසරයන්හි මරණයට හේතුව පිළිබඳ තොරතුරු සම්පූර්ණ කිරීමට පමණි. සාමාන්‍ය උප්පැන්න සහ මරණ ලියාපදිංචි කිරීමේ ක්‍රියාවලියේදී මෙම තොරතුරු සම්මුඛ සාකච්ඡාවේදී මඟහැරිය හැකි අතර, ලබාගත හැක්කේ නම් වෙනත් මූලාශ්‍රවලින් එම තොරතුරු රැස්කරගත හැක.
~~~
- **Verified Back-Translation (After):**
~~~text
The following information is used only to supplement cause-of-death information in certain settings. In routine birth and death registration processes, this information can be skipped during the interview and, if available, gathered from other sources.
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains parenthetical raw Latin `'(CRVS)'` + missing locative case on `'සම්මුඛ සාකච්ඡාව මඟහැරිය හැකි'` ('this information can skip the interview' -> `'සම්මුඛ සාකච්ඡාවේදී මඟහැරිය හැකි'`). (BT note: Contains parenthetical Latin `(CRVS)`; 'මෙම තොරතුරු සම්මුඛ සාකච්ඡාව මඟහැරිය හැකි අතර' ('this information can skip the interview' — missing locative '-හිදී' 'during the interview').) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M380. `question / Id10464 / label`
- **Item:** `question / Id10464 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10464) [Record the immediate cause of death from the certificate (line 1a)]`
- **Previous Text:** `(Id10464) [සහතිකයෙන් මරණයට ආසන්නතම හේතුව සටහන් කරන්න (පේළිය 1a)]`
- **Blind Back-Translation (Before):** `(Id10464) [Record the immediate cause of death from the certificate (line 1a)]`
- **Corrected Text:** `(Id10464) [මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයෙන් මරණයට ආසන්නතම හේතුව සටහන් කරන්න (1a පේළිය)]`
- **Verified Back-Translation (After):** `(Id10464) [Record the immediate cause of death from the Medical Certificate of Cause of Death (line 1a)]`
- **Clinical / Verbal Autopsy Rationale:** MCCOD line-label inconsistency & certificate specificity: uses `'(පේළිය 1a)'` whereas `Id10466/468/470` use `'(1b පේළිය)'`, `'(1c පේළිය)'`, `'(1d පේළිය)'`, and says generic `'සහතිකයෙන්'` instead of `'වෛද්‍ය සහතිකයෙන්'`. Align to `'(1a පේළිය)'` and `'වෛද්‍ය සහතිකයෙන්'`. (BT note: Uses '(පේළිය 1a)' whereas Id10466..10470 put number before පේළිය ('(1b පේළිය)').) VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M381. `question / Id10466 / label`
- **Item:** `question / Id10466 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10466) [Record the first antecedent cause of death from the certificate  (line 1b)]`
- **Previous Text:** `(Id10466) [මරණ සහතිකයෙන් පළමු පූර්ව මරණයට හේතුව සටහන් කරන්න (1b පේළිය)]`
- **Blind Back-Translation (Before):** `(Id10466) [Record the first antecedent cause of death from the death certificate (line 1b)]`
- **Corrected Text:** `(Id10466) [මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයෙන් පළමු පූර්ව මරණයට හේතුව සටහන් කරන්න (1b පේළිය)]`
- **Verified Back-Translation (After):** `(Id10466) [Record the first antecedent cause of death from the Medical Certificate of Cause of Death (line 1b)]`
- **Clinical / Verbal Autopsy Rationale:** Conflates MCCOD with civil death certificate: translates `'from the certificate (line 1b)'` as `'මරණ සහතිකයෙන්'` ('from the [civil] death certificate') instead of `'මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයෙන්'`. VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M382. `question / Id10468 / label`
- **Item:** `question / Id10468 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10468) [Record the second antecedent cause of death from the certificate (line 1c)]`
- **Previous Text:** `(Id10468) [මරණ සහතිකයේ සඳහන් දෙවන පූර්ව මරණයට හේතුව සටහන් කරන්න (1c පේළිය)]`
- **Blind Back-Translation (Before):** `(Id10468) [Record the second antecedent cause of death stated on the death certificate (line 1c)]`
- **Corrected Text:** `(Id10468) [මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ සඳහන් දෙවන පූර්ව මරණයට හේතුව සටහන් කරන්න (1c පේළිය)]`
- **Verified Back-Translation (After):** `(Id10468) [Record the second antecedent cause of death stated on the Medical Certificate of Cause of Death (line 1c)]`
- **Clinical / Verbal Autopsy Rationale:** Conflates MCCOD with civil death certificate (`'මරණ සහතිකයේ'` -> `'මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ'`). VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M383. `question / Id10470 / label`
- **Item:** `question / Id10470 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10470) [Record the third antecedent cause of death from the certificate (line 1d)]`
- **Previous Text:** `(Id10470) [මරණ සහතිකයේ සඳහන් තෙවන පූර්ව මරණයට හේතුව සටහන් කරන්න (1d පේළිය)]`
- **Blind Back-Translation (Before):** `(Id10470) [Record the third antecedent cause of death stated on the death certificate (line 1d)]`
- **Corrected Text:** `(Id10470) [මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ සඳහන් තෙවන පූර්ව මරණයට හේතුව සටහන් කරන්න (1d පේළිය)]`
- **Verified Back-Translation (After):** `(Id10470) [Record the third antecedent cause of death stated on the Medical Certificate of Cause of Death (line 1d)]`
- **Clinical / Verbal Autopsy Rationale:** Conflates MCCOD with civil death certificate (`'මරණ සහතිකයේ'` -> `'මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ'`). VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M384. `question / Id10472 / label`
- **Item:** `question / Id10472 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10472) [Record the contributing cause(s) of death from the certificate (part 2)]`
- **Previous Text:** `(Id10472) [මරණ සහතිකයේ සඳහන් මරණයට දායක වූ හේතුව/හේතු සටහන් කරන්න (2 වන කොටස)]`
- **Blind Back-Translation (Before):** `(Id10472) [Record the contributory cause(s) of death stated on the death certificate (Part 2)]`
- **Corrected Text:** `(Id10472) [මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ සඳහන් මරණයට දායක වූ හේතුව/හේතු සටහන් කරන්න (2 වන කොටස)]`
- **Verified Back-Translation (After):** `(Id10472) [Record the contributing cause/causes of death stated on the Medical Certificate of Cause of Death (Part 2)]`
- **Clinical / Verbal Autopsy Rationale:** Conflates MCCOD with civil death certificate (`'මරණ සහතිකයේ'` -> `'මරණයට හේතුව දැක්වෙන වෛද්‍ය සහතිකයේ'`). VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M385. `question / noteend / label`
- **Item:** `question / noteend / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
[ Inform the respondent that the VA interview has come to an end. Thank the respondent for their time and answers, and ask if the respondent has any question(s) or comment(s) to make. Use this section to record any additional details you and/or the respondent have about the interview. ]
~~~
- **Previous Text:**
~~~text
[ වාචික මරණ පරීක්ෂණ සම්මුඛ සාකච්ඡාව අවසන් බව පිළිතුරු දෙන පුද්ගලයාට දන්වන්න. ඔවුන්ගේ කාලය සහ පිළිතුරු සඳහා පිළිතුරු දෙන පුද්ගලයාට ස්තූති කර, පිළිතුරු දෙන පුද්ගලයාට ඇසීමට කිසියම් ප්‍රශ්නයක් හෝ අදහස් දැක්වීමක් තිබේදැයි විමසන්න. සම්මුඛ සාකච්ඡාව පිළිබඳව ඔබට සහ/හෝ පිළිතුරු දෙන පුද්ගලයාට ඇති ඕනෑම අමතර විස්තරයක් සටහන් කිරීමට මෙම කොටස භාවිතා කරන්න. ]
~~~
- **Blind Back-Translation (Before):**
~~~text
[ Inform the respondent that the Verbal Autopsy interview is finished. Thank the respondent for their time and answers, and ask whether the respondent has any questions to ask or comments to make. Use this section to record any additional details that you and/or the respondent have about the interview. ]
~~~
- **Corrected Text:**
~~~text
[ මරණයට හේතුව පිළිබඳ වාචික විමසීමේ සම්මුඛ සාකච්ඡාව අවසන් බව පිළිතුරු දෙන පුද්ගලයාට දන්වන්න. ඔවුන්ගේ කාලය සහ පිළිතුරු සඳහා පිළිතුරු දෙන පුද්ගලයාට ස්තූති කර, පිළිතුරු දෙන පුද්ගලයාට ඇසීමට කිසියම් ප්‍රශ්නයක් හෝ අදහස් දැක්වීමක් තිබේදැයි විමසන්න. සම්මුඛ සාකච්ඡාව පිළිබඳව ඔබට සහ/හෝ පිළිතුරු දෙන පුද්ගලයාට ඇති ඕනෑම අමතර විස්තරයක් සටහන් කිරීමට මෙම කොටස භාවිත කරන්න. ]
~~~
- **Verified Back-Translation (After):**
~~~text
[ Inform the respondent that the verbal autopsy interview on cause of death is finished. Thank the respondent for their time and answers, and ask whether the respondent has any questions to ask or comments to make. Use this section to record any additional details that you and/or the respondent have regarding the interview. ]
~~~
- **Clinical / Verbal Autopsy Rationale:** Forensic post-mortem calque (`'වාචික මරණ පරීක්ෂණ සම්මුඛ සාකච්ඡාව'`) in closing respondent prompt; use respectful `'මරණයට හේතුව පිළිබඳ වාචික විමසීමේ සම්මුඛ සාකච්ඡාව'`. VA impact: Replaces distressing forensic/post-mortem wording with respectful VA inquiry phrasing, adds missing deceased referents, and enforces Say-It-Aloud clinical idioms.

### M386. `question / noteend / guidance_hint`
- **Item:** `question / noteend / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Record any additional details about the interviewer here.`
- **Previous Text:** `සම්මුඛ පරීක්ෂක පිළිබඳ ඕනෑම අමතර විස්තරයක් මෙහි සටහන් කරන්න.`
- **Blind Back-Translation (Before):** `Record any additional details ABOUT the interviewer [සම්මුඛ පරීක්ෂක පිළිබඳ] here.`
- **Corrected Text:** `සම්මුඛ සාකච්ඡාව පිළිබඳ සම්මුඛ පරීක්ෂකගේ ඕනෑම අමතර නිරීක්ෂණයක් හෝ විස්තරයක් මෙහි සටහන් කරන්න.`
- **Verified Back-Translation (After):** `Record here any additional observation or detail from the interviewer regarding the interview.`
- **Clinical / Verbal Autopsy Rationale:** Role/referent mistranslation (from WHO source typo `'about the interviewer'`): `'සම්මුඛ පරීක්ෂක පිළිබඳ ඕනෑම අමතර විස්තරයක් මෙහි සටහන් කරන්න.'` instructs recording details ABOUT the interviewer instead of additional observations/notes BY the interviewer about the interview (`'සම්මුඛ සාකච්ඡාව පිළිබඳ සම්මුඛ පරීක්ෂකගේ ඕනෑම අමතර නිරීක්ෂණයක් හෝ විස්තරයක් මෙහි සටහන් කරන්න.'`). VA impact: Eliminates a critical semantic distortion that would bias respondent comprehension and VA data quality.

### M387. `question / comment / label`
- **Item:** `question / comment / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(comment) Comment`
- **Previous Text:** `(අදහස්) අදහස්`
- **Blind Back-Translation (Before):** `(Comments) Comments`
- **Corrected Text:** `(comment) අදහස්`
- **Verified Back-Translation (After):** `(comment) Comments`
- **Clinical / Verbal Autopsy Rationale:** Translated leading code identifier `(comment)`: `'(අදහස්) අදහස්'` translates the leading parenthetical variable tag `(comment)` into Sinhala; restore `'(comment) අදහස්'`. (BT note: Translated '(comment)' prefix into Sinhala '(අදහස්)'.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M388. `question / comment / guidance_hint`
- **Item:** `question / comment / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record any additional details about the interviewer here.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">සම්මුඛ පරීක්ෂක පිළිබඳ අමතර විස්තර තිබේ නම් මෙහි සටහන් කරන්න.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">If there are additional details ABOUT the interviewer [සම්මුඛ පරීක්ෂක පිළිබඳ], record here.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">සම්මුඛ සාකච්ඡාව පිළිබඳ සම්මුඛ පරීක්ෂකගේ අමතර නිරීක්ෂණ හෝ විස්තර තිබේ නම් මෙහි සටහන් කරන්න.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Record here if there are any additional observations or details from the interviewer regarding the interview.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Role/referent mistranslation: `'සම්මුඛ පරීක්ෂක පිළිබඳ අමතර විස්තර තිබේ නම් මෙහි සටහන් කරන්න.'` instructs recording details ABOUT the interviewer instead of additional observations/comments BY the interviewer about the interview. VA impact: Eliminates a critical semantic distortion that would bias respondent comprehension and VA data quality.

### M389. `question / md_im1 / label`
- **Item:** `question / md_im1 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 01`
- **Previous Text:** `වෛද්‍ය ලියකියවිලි ඡායාරූපය 01`
- **Blind Back-Translation (Before):** `Medical documents photograph 01`
- **Corrected Text:** `වෛද්‍ය ලේඛන ඡායාරූපය 01`
- **Verified Back-Translation (After):** `Medical Document Photograph 01`
- **Clinical / Verbal Autopsy Rationale:** Series terminology drift across `Medical Document Image 01..30`: `md_im1` uses `'වෛද්‍ය ලියකියවිලි ඡායාරූපය 01'` whereas `md_im2`..`md_im30` all use `'වෛද්‍ය ලේඛන ඡායාරූපය 02..30'`. Align `md_im1` to `'වෛද්‍ය ලේඛන ඡායාරූපය 01'`. (BT note: Uses 'වෛද්‍ය ලියකියවිලි' whereas md_im2..25 use 'වෛද්‍ය ලේඛන'.) VA impact: Improves spoken Sinhala naturalness, VA glossary consistency, and interviewer readability aloud.

### M390. `choice / sas01/5 / label`
- **Item:** `choice / sas01/5 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Employee based(ESI/CGHS/Others)`
- **Previous Text:** `සේවක පාදක (ESI/CGHS/වෙනත්)`
- **Blind Back-Translation (Before):** `Employee-based (ESI/CGHS/other)`
- **Corrected Text:** `සේවක පාදක (ඊ.එස්.අයි./සී.ජී.එච්.එස්./වෙනත්)`
- **Verified Back-Translation (After):** `Employee-based (E.S.I./C.G.H.S./other)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ESI/CGHS/` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'ESI/CGHS' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M391. `choice / sas04/2 / label`
- **Item:** `choice / sas04/2 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `HCF`
- **Previous Text:** `රෝහල හෝ සෞඛ්‍ය මධ්‍යස්ථානය (HCF)`
- **Blind Back-Translation (Before):** `Hospital or health center (HCF)`
- **Corrected Text:** `රෝහල හෝ සෞඛ්‍ය මධ්‍යස්ථානය`
- **Verified Back-Translation (After):** `Hospital or health centre`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HCF` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(HCF)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M392. `question / sa07 / label`
- **Item:** `question / sa07 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `6. What transport was used to reach HCF from home`
- **Previous Text:** `6. නිවසේ සිට රෝහල හෝ සෞඛ්‍ය මධ්‍යස්ථානය (HCF) වෙත ළඟාවීමට භාවිතා කළ ප්‍රවාහන මාධ්‍යය කුමක්ද?`
- **Blind Back-Translation (Before):** `6. What mode of transport was used to reach the hospital or health center (HCF) from home?`
- **Corrected Text:** `6. නිවසේ සිට රෝහල හෝ සෞඛ්‍ය මධ්‍යස්ථානය වෙත ළඟාවීමට භාවිත කළ ප්‍රවාහන මාධ්‍යය කුමක්ද?`
- **Verified Back-Translation (After):** `6. What was the mode of transport used to reach the hospital or health facility from home?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HCF` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(HCF)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M393. `question / sa10 / label`
- **Item:** `question / sa10 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `8. Was the patient referred to another health facility?`
- **Previous Text:** `8. රෝගියාව වෙනත් සෞඛ්‍ය මධ්‍යස්ථානයකට යොමු කිරීම (වෙනත් රෝහලකට යැවීම)ක් සිදු කළාද?`
- **Blind Back-Translation (Before):** `8. Was a referral (sending to another hospital) of the patient to another health center made?`
- **Corrected Text:** `8. රෝගියාව වෙනත් සෞඛ්‍ය මධ්‍යස්ථානයකට යොමු කිරීමක් (වෙනත් රෝහලකට යැවීමක්) සිදු කළාද?`
- **Verified Back-Translation (After):** `8. Was the patient referred (sent to another hospital) to another health facility?`
- **Clinical / Verbal Autopsy Rationale:** Morphological suffix attached outside closing parenthesis: `'යොමු කිරීම (වෙනත් රෝහලකට යැවීම)ක්'` -> `'යොමු කිරීමක් (වෙනත් රෝහලකට යැවීමක්)'`. (BT note: Awkward suffix 'ක්' attached right after closing parenthesis: 'යොමු කිරීම (වෙනත් රෝහලකට යැවීම)ක්'.) VA impact: Repairs mechanical formatting and XLSForm structural parity.

### M394. `choice / sas07/1 / label`
- **Item:** `choice / sas07/1 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Lack of facility`
- **Previous Text:** `සෞඛ්‍ය මධ්‍යස්ථානයක් නොමැතිකම`
- **Blind Back-Translation (Before):** `Lack of a health center/facility`
- **Corrected Text:** `ප්‍රතිකාර පහසුකම් නොමැතිකම`
- **Verified Back-Translation (After):** `Lack of treatment facilities`
- **Clinical / Verbal Autopsy Rationale:** Isolated-homonym sense error on hospital referral reason `'Lack of facility'`: `'සෞඛ්‍ය මධ්‍යස්ථානයක් නොමැතිකම'` means 'lack of a health center' (impossible when the patient is ALREADY at a health center being referred to another institution!). Must mean lack of treatment facilities/equipment (`'ප්‍රතිකාර පහසුකම් නොමැතිකම'`). (BT note: සෞඛ්‍ය මධ්‍යස්ථානයක් නොමැතිකම = lack of a health center (check if source means lack of facility/equipment).) VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M395. `question / interview_outcome / hint`
- **Item:** `question / interview_outcome / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Set on submit: Refused when consent was not given, Completed when every required question is answered. Otherwise choose Partially completed or Respondent unavailable.
~~~
- **Previous Text:**
~~~text
ඉදිරිපත් කිරීමේදී තෝරන්න: කැමැත්ත ලබා නොදුන් විට 'ප්‍රතික්ෂේප විය' (Refused), අවශ්‍ය සියලුම ප්‍රශ්නවලට පිළිතුරු ලබාදුන් විට 'සම්පූර්ණ විය' (Completed) ලෙස තෝරන්න. එසේ නොමැති නම් 'අර්ධ වශයෙන් සම්පූර්ණ විය' (Partially completed) හෝ 'පිළිතුරු දෙන පුද්ගලයා ලබාගත නොහැක' (Respondent unavailable) ලෙස තෝරන්න.
~~~
- **Blind Back-Translation (Before):**
~~~text
Select when submitting: Select as 'Refused' (Refused) when consent was not given, 'Completed' (Completed) when answers were given to all required questions. Otherwise select as 'Partially completed' (Partially completed) or 'Respondent unavailable' (Respondent unavailable).
~~~
- **Corrected Text:**
~~~text
ඉදිරිපත් කිරීමේදී ස්වයංක්‍රීයව සැකසේ: කැමැත්ත ලබා නොදුන් විට 'ප්‍රතික්ෂේප කළා', අවශ්‍ය සියලුම ප්‍රශ්නවලට පිළිතුරු ලබාදුන් විට 'සම්පූර්ණ කරන ලදී' ලෙස සැකසේ. එසේ නොමැති නම් 'අර්ධ වශයෙන් සම්පූර්ණ කරන ලදී' හෝ 'පිළිතුරු දෙන පුද්ගලයා නොමැත' තෝරන්න.
~~~
- **Verified Back-Translation (After):**
~~~text
Automatically set upon submission: set to 'Refused' when consent is not given, and 'Completed' when all required questions are answered. Otherwise select 'Partially completed' or 'Respondent unavailable'.
~~~
- **Clinical / Verbal Autopsy Rationale:** Triple defect: (1) turns passive `'Set on submit:'` into imperative `'ඉදිරිපත් කිරීමේදී තෝරන්න: ... ලෙස තෝරන්න'` (telling the interviewer to manually select auto-computed outcomes instead of `'ඉදිරිපත් කිරීමේදී ස්වයංක්‍රීයව සැකසේ:'`); (2) all 4 quoted Sinhala option names (`'ප්‍රතික්ෂේප විය'`, `'සම්පූර්ණ විය'`, `'අර්ධ වශයෙන් සම්පූර්ණ විය'`, `'පිළිතුරු දෙන පුද්ගලයා ලබාගත නොහැක'`) mismatch actual `INTERVIEW_OUTCOME/*` labels (`'ප්‍රතික්ෂේප කළා'`, `'සම්පූර්ණ කරන ලදී'`, `'අර්ධ වශයෙන් සම්පූර්ණ කරන ලදී'`, `'පිළිතුරු දෙන පුද්ගලයා නොමැත'`); (3) retains 4 parenthetical raw English strings. Retains raw English/Latin token(s) `Refused, Completed, Partially, completed, Respondent, unavailable` inside Sinhala text; transliterate or replace with natural Sinhala. VA impact: Restores dropped comparators (`<`), exact age/duration bounds, lifetime diagnosis scope, skip directions, and constraint quote parity to prevent COD misclassification.

### M396. `choice / select_530/Midwife / label`
- **Item:** `choice / select_530/Midwife / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Midwife`
- **Previous Text:** `පවුල් සෞඛ්‍ය සේවා නිලධාරිනිය (වින්නඹු මාතාව / Midwife)`
- **Blind Back-Translation (Before):** `Family Health Service Officer (midwife / Midwife)`
- **Corrected Text:** `පවුල් සෞඛ්‍ය සේවා නිලධාරිනිය (වින්නඹු මාතාව)`
- **Verified Back-Translation (After):** `Family Health Service Officer (midwife)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Midwife` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Raw Latin 'Midwife' retained inside parentheses.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation. [Flagged `needs_native_clinician_check=true` for native Sinhala clinician sign-off.]

### M397. `choice / select_530/Traditional_birth_attendant / label`
- **Item:** `choice / select_530/Traditional_birth_attendant / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Traditional birth attendant`
- **Previous Text:** `සාම්ප්‍රදායික උපත් සහායක (Traditional birth attendant)`
- **Blind Back-Translation (Before):** `Traditional birth attendant (Traditional birth attendant)`
- **Corrected Text:** `සාම්ප්‍රදායික උපත් සහායක`
- **Verified Back-Translation (After):** `Traditional birth attendant`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Traditional, birth, attendant` inside Sinhala text; transliterate or replace with natural Sinhala. (BT note: Parenthetical raw Latin '(Traditional birth attendant)' retained.) VA impact: Purges disallowed Latin/English tokens, standardizes `කොවිඩ්-19`, restores exact ASCII `Id######` codes, and repairs punctuation.

### M398. `question / Id10413 / hint`
- **Item:** `question / Id10413 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `To clarify, the series inquires about tobacco consumption about any period during life (i.e. not only the current status before death).`
- **Previous Text:** `පැහැදිලි කිරීමක් ලෙස, මෙම ප්‍රශ්න මාලාව මඟින් ජීවිතයේ ඕනෑම කාලයකදී දුම්කොළ භාවිතය පිළිබඳව විමසයි (එනම් මරණයට පෙර පැවති තත්ත්වය පමණක් නොවේ).`
- **Blind Back-Translation (Before):** `As a clarification, this question series asks about tobacco use at any time in life (that is, not just the status existing before death).`
- **Corrected Text:** `පැහැදිලි කිරීමක් ලෙස, මෙම ප්‍රශ්න මාලාවෙන් විමසන්නේ ජීවිතයේ ඕනෑම කාලයකදී දුම්කොළ දුම්බීම පිළිබඳවයි (එනම් මරණයට පෙර පැවති තත්ත්වය පමණක් නොවේ).`
- **Verified Back-Translation (After):** `As a clarification, this series of questions asks about smoking tobacco at any time in life (i.e. not only the state prior to death).`
- **Clinical / Verbal Autopsy Rationale:** Blurs smoking-only `Id10413` with smokeless tobacco `Id10414` + Rule #33 drift: uses generic `'දුම්කොළ භාවිතය'` ('tobacco consumption/use') on smoking-only `Id10413` (contradicting `Id10413|guidance_hint`, which explicitly excludes chewing tobacco!). Keep `Id10413|hint` smoking-specific or align cleanly without blurring smoking vs chewing. VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

### M399. `question / Id10414 / hint`
- **Item:** `question / Id10414 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `To clarify, the series inquires about tobacco consumption about any period during life (i.e. not only the current status before death).`
- **Previous Text:** `පැහැදිලි කරන්නේ නම්, මෙම ප්‍රශ්න මාලාවෙන් විමසන්නේ ජීවිතයේ ඕනෑම කාලයකදී සිදුකළ දුම්කොළ භාවිතය පිළිබඳවයි (එනම් මරණයට පෙර පැවති තත්ත්වය පමණක් නොවේ).`
- **Blind Back-Translation (Before):** `To clarify, this question series asks about tobacco use done at any time in life (that is, not just the status existing before death).`
- **Corrected Text:**
~~~text
පැහැදිලි කිරීමක් ලෙස, මෙම ප්‍රශ්න මාලාවෙන් විමසන්නේ ජීවිතයේ ඕනෑම කාලයකදී දුම්කොළ සැපීම හෝ නස්‍ය කිරීම (නාසයෙන් ඉරීම) පිළිබඳවයි (එනම් මරණයට පෙර පැවති තත්ත්වය පමණක් නොවේ).
~~~
- **Verified Back-Translation (After):**
~~~text
As a clarification, this series of questions asks about chewing or inhaling through the nose (snuffing) tobacco at any time in life (i.e. not only the state prior to death).
~~~
- **Clinical / Verbal Autopsy Rationale:** Generic `'දුම්කොළ භාවිතය'` + Rule #33 divergence vs `Id10413|hint` on smokeless tobacco series. (BT note: Generic 'දුම්කොළ භාවිතය' rather than specifically chewing/snuffing smokeless tobacco.) VA impact: Aligns clinical register and respectful Sinhala VA phrasing for aloud delivery.

## Part 2: Queued Human/Site Corrections (`source = imported / edited`, 0 items)

No `imported` or `edited` human rows exist for Sinhala (`si`) in `MapInstrumentTranslations` (`0 / 1,633`). All `1,633` rows are `machine`-sourced (`MasInstrumentLocales` remains `draft`, `is_active=False`, `version=0`), and [`si_human_corrections.json`](./si_human_corrections.json) is intentionally `[]` (`apply-corrections` dry-run: `would apply 0, already 0, skipped (changed since) 0, failed 0`).
