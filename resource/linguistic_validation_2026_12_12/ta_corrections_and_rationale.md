# Tamil (`ta`) WHO 2022 VA Linguistic Validation — Corrections & Rationale

- **Instrument:** `WHO_2022_VA`
- **Locale:** `ta` (Tamil)
- **Validation Date:** `2026-12-12`
- **Scope:** Complete row-by-row audit record of all **364** discrepant items out of **1,633** reference items (100.0% blinded back-translation coverage before and after fixes; **0** missing items).
- **Source Separation & DB State:**
  - **Part 1 — Machine Draft Fixes Applied (`source = machine`):** **93** items updated directly in dev DB `MapInstrumentTranslations` (backed up in `scratch/lv_ta/db_backup_ta.json`; verified 643/643 machine rows pass mechanical and script checks; source manifest: [`ta_machine_fixes.json`](./ta_machine_fixes.json)).
  - **Part 2 — Queued Human/Site Corrections (`source = imported`):** **271** items queued for controlled import (untouched in dev DB; all 990 human/edited DB rows preserved; `apply-corrections WHO_2022_VA` dry-run passes: `would apply 271, already 0, skipped (changed since) 0, failed 0`; source manifest: [`ta_human_corrections.json`](./ta_human_corrections.json)).
- **Post-Fix Verification:** **364 / 364** items verified `PASS` in blinded post-fix back-translation (`0` items flagged `needs_native_clinician_check`).

## Summary Counts

| Group | Total Items | Pass (Pre-Fix) | Defects | `CRITICAL_SEMANTIC` | `CLINICAL_VA_CONTEXT` | `MECHANICAL_DEFECT` | `GLOSSARY_REGISTER` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Machine (`machine`) — Applied in Dev DB | 643 | 550 (85.54%) | 93 | 8 | 0 | 2 | 83 |
| Human (`imported` 988 + `edited` 2) — Queued | 990 | 719 (72.63%) | 271 | 99 | 68 | 54 | 50 |
| **Total (`ta`)** | **1,633** | **1,269 (77.71%)** | **364** | **107** | **68** | **56** | **133** |

## Part 1: Machine Draft Fixes Applied (`source = machine`, 93 items)

### M1. `question / injuries_accidents_yes / guidance_hint`
- **Item:** `question / injuries_accidents_yes / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This is an opening question to check whether the death was associated with any injury or accident. If the response is “YES”, proceed with the following questions. These questions are generally straightforward and readily understood, with little potential for error in the response, except in the case of stigma or apprehension of involvement with police or other administration.If the answer is "NO", then skip to Id10351. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இறப்பு ஏதேனும் காயம் அல்லது விபத்தினால் ஏற்பட்டதா என்பதைக் கண்டறியும் முதல் கேள்வி இதுவாகும். பதில் “ஆம்” என்றால், அடுத்தடுத்த கேள்விகளுக்குச் செல்லவும். இந்தக் கேள்விகள் பொதுவாக நேரடியானவை மற்றும் எளிதில் புரியக்கூடியவை. காவல்துறை அல்லது பிற அதிகாரிகளுடன் ஏற்படும் சிக்கல்கள் குறித்த பயம் அல்லது சமூகத் தயக்கம் இருந்தால் தவிர, இதில் தவறான பதில்கள் வர வாய்ப்பு குறைவு. பதில் "இல்லை" என்றால், Id10351-க்குத் தாவவும். ஆனால், பதில் "தெரியாது / கூற மறுக்கிறார் (DK/Ref)" என்று இருந்தால், நேர்காணல் செய்பவர் மேலும் விசாரித்து, அடுத்தடுத்த கேள்விகளைத் தொடர வேண்டும். </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
This is the first question to find out whether the death occurred due to any injury or accident. If the answer is 'Yes', proceed to the subsequent questions. These questions are generally straightforward and easy to understand. Unless there is fear of complications with police or other authorities, or social hesitation, false answers are unlikely here. If the answer is 'No', skip to Id10351. However, if the answer is 'Don't know / Refuses to tell (DK/Ref)', the interviewer must probe further and continue with the subsequent questions.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இறப்பு ஏதேனும் காயம் அல்லது விபத்தினால் ஏற்பட்டதா என்பதைக் கண்டறியும் முதல் கேள்வி இதுவாகும். பதில் “ஆம்” என்றால், அடுத்தடுத்த கேள்விகளுக்குச் செல்லவும். இந்தக் கேள்விகள் பொதுவாக நேரடியானவை மற்றும் எளிதில் புரியக்கூடியவை. காவல்துறை அல்லது பிற அதிகாரிகளுடன் ஏற்படும் சிக்கல்கள் குறித்த பயம் அல்லது சமூகத் தயக்கம் இருந்தால் தவிர, இதில் தவறான பதில்கள் வர வாய்ப்பு குறைவு. பதில் "இல்லை" என்றால், Id10351-க்குத் தாவவும். ஆனால், பதில் "தெரியாது / பதிலளிக்க மறுத்தார்" என்று இருந்தால், நேர்காணல் செய்பவர் மேலும் விசாரித்து, அடுத்தடுத்த கேள்விகளைத் தொடர வேண்டும். </span>
~~~
- **Verified Back-Translation (After):**
~~~text
This is the first question to determine whether the death occurred due to any injury or accident. If the answer is 'Yes', proceed to the subsequent questions. These questions are generally straightforward and easy to understand. Unless there is fear of complications with police or other authorities or social hesitation, wrong answers are unlikely. If the answer is 'No', skip to Id10351. However, if the answer is 'Don't know / Refused to answer', the interviewer must probe further and continue with the subsequent questions.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains unexpanded Latin '(DK/Ref)' — write purely in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M2. `question / reachinghealthcare / label`
- **Item:** `question / reachinghealthcare / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Reaching health care facility (HCF)`
- **Previous Text:** `சுகாதார நிலையத்தை (HCF) அணுகுதல்`
- **Blind Back-Translation (Before):** `Accessing health facility (HCF)`
- **Corrected Text:** `மருத்துவமனை / சுகாதார நிலையத்தைச் சென்றடைதல்`
- **Verified Back-Translation (After):** `Reaching the hospital / health centre`
- **Clinical / Verbal Autopsy Rationale:** Leaves English acronym '(HCF)' in section header; expand cleanly in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M3. `question / Id10010b / guidance_hint`
- **Item:** `question / Id10010b / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record the sex of the main VA interviewer as female, male or ambiguous/intersex. Once filled in ODK Collect, the answer to the field becomes pre-filled.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">முதன்மை வாய்மொழி மரணப் பரிசோதனை (VA) நேர்காணல் செய்பவரின் பாலினத்தைப் பெண், ஆண் அல்லது தெளிவற்ற/மாற்றுப் பாலினம் எனப் பதிவு செய்யவும். ODK Collect செயலியில் ஒருமுறை நிரப்பியவுடன், இந்த இடத்திற்கான பதில் தானாகவே நிரப்பப்பட்டுவிடும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Record the sex/gender of the primary Verbal Autopsy (VA) interviewer as female, male, or ambiguous/transgender. Once filled in the ODK Collect app, the answer for this field will be automatically populated.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">முதன்மை வாய்மொழி மரணப் பரிசோதனை நேர்காணல் செய்பவரின் பாலினத்தைப் பெண், ஆண் அல்லது தெளிவற்ற/இடைபாலினம் எனப் பதிவு செய்யவும். செயலியில் ஒருமுறை நிரப்பியவுடன், இந்த இடத்திற்கான பதில் தானாகவே நிரப்பப்பட்டுவிடும்.</span>
~~~
- **Verified Back-Translation (After):** `Record the sex of the primary verbal autopsy interviewer as female, male, or ambiguous/intersex. Once filled in the app, this field will be auto-populated.`
- **Clinical / Verbal Autopsy Rationale:** Option mismatch: translates 'ambiguous/intersex' as 'தெளிவற்ற/மாற்றுப் பாலினம்' ('ambiguous/transgender'), mismatching choice `select_2/undetermined` ('தெளிவற்ற/இடைபாலினம்') and conflating intersex with transgender. (BT note: 'தெளிவற்ற/மாற்றுப் பாலினம்' combines 'ambiguous/indeterminate' and 'transgender/other gender'.) VA impact: Harmonizes guidance/hint quoted wording with exact on-screen choice labels so interviewers can follow probing instructions seamlessly.

### M4. `question / Id10007a / guidance_hint`
- **Item:** `question / Id10007a / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record the sex of the respondent as female, male or ambiguous/intersex.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">பதிலளிப்பவரின் பாலினத்தைப் பெண், ஆண் அல்லது தெளிவற்ற/மாற்றுப் பாலினம் எனப் பதிவு செய்யவும்.</span>
~~~
- **Blind Back-Translation (Before):** `Record the sex/gender of the respondent as female, male, or ambiguous/transgender.`
- **Corrected Text:**
~~~text
<span style="color:blue">பதிலளிப்பவரின் பாலினத்தைப் பெண், ஆண் அல்லது தெளிவற்ற/இடைபாலினம் எனப் பதிவு செய்யவும்.</span>
~~~
- **Verified Back-Translation (After):** `Record the sex of the respondent as female, male, or ambiguous/intersex.`
- **Clinical / Verbal Autopsy Rationale:** Option mismatch: translates 'ambiguous/intersex' as 'தெளிவற்ற/மாற்றுப் பாலினம்' ('ambiguous/transgender') instead of 'தெளிவற்ற/இடைபாலினம்'. VA impact: Harmonizes guidance/hint quoted wording with exact on-screen choice labels so interviewers can follow probing instructions seamlessly.

### M5. `question / Id10008 / guidance_hint`
- **Item:** `question / Id10008 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">First verify if the respondent is a family member, and only if it is not a family member choose from the other response categories, like “health worker”, “public official” or “another relationship”. Only one response box can be selected. Select the appropriate box which represents the relationship reported by the respondent.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">முதலில் பதிலளிப்பவர் குடும்ப உறுப்பினரா என்பதை உறுதிப்படுத்தவும், அவர் குடும்ப உறுப்பினர் இல்லை என்றால் மட்டுமே “சுகாதாரப் பணியாளர்”, “அரசு அதிகாரி” அல்லது “இதர உறவுமுறை” போன்ற பிற பதில்களில் இருந்து தேர்ந்தெடுக்கவும். ஒரு பதில் கட்டத்தை மட்டுமே தேர்ந்தெடுக்க முடியும். பதிலளிப்பவர் தெரிவிக்கும் உறவுமுறையைக் குறிக்கும் சரியான கட்டத்தைத் தேர்ந்தெடுக்கவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
First confirm whether the respondent is a family member, and only if they are not a family member select from other answers such as 'Health worker', 'Government official', or 'Other relationship'. Only one answer box can be selected. Select the appropriate box indicating the relationship reported by the respondent.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">முதலில் பதிலளிப்பவர் குடும்ப உறுப்பினரா என்பதை உறுதிப்படுத்தவும்; அவர் குடும்ப உறுப்பினர் இல்லை என்றால் மட்டுமே “சுகாதார ஊழியர்”, “பொது அதிகாரி” அல்லது “வேறொரு உறவு” போன்ற பிற பதில்களில் இருந்து தேர்ந்தெடுக்கவும். ஒரு பதில் கட்டத்தை மட்டுமே தேர்ந்தெடுக்க முடியும். பதிலளிப்பவர் தெரிவிக்கும் உறவுமுறையைக் குறிக்கும் சரியான கட்டத்தைத் தேர்ந்தெடுக்கவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
First confirm whether the respondent is a family member; only if they are not a family member select from other responses such as 'health worker', 'public official', or 'another relationship'. Only one response box can be selected. Select the appropriate box indicating the relationship reported by the respondent.
~~~
- **Clinical / Verbal Autopsy Rationale:** Quoted option mismatch: quotes Id10008 option 'public official' as '“அரசு அதிகாரி”' and 'another relationship' as '“இதர உறவுமுறை”', whereas actual choices (`select_32`) are '“பொது அதிகாரி”' and '“வேறொரு உறவு”'. (BT note: 'அரசு அதிகாரி' translates 'public/government official' (verify against option wording for Id10008).) VA impact: Harmonizes guidance/hint quoted wording with exact on-screen choice labels so interviewers can follow probing instructions seamlessly.

### M6. `choice / REFUSAL_AGE_GROUP/child / label`
- **Item:** `choice / REFUSAL_AGE_GROUP/child / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Child (28 days to 14 years)`
- **Previous Text:** `குழந்தை (28 நாட்கள் முதல் 14 வயதுவரை)`
- **Blind Back-Translation (Before):** `Child (28 days to 14 years of age)`
- **Corrected Text:** `குழந்தை (28 நாட்கள் முதல் 14 வயது வரை)`
- **Verified Back-Translation (After):** `Child (28 days to 14 years)`
- **Clinical / Verbal Autopsy Rationale:** Missing space in 'வயதுவரை' ('வயது வரை'). (BT note: Missing space in வயதுவரை.) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### M7. `question / Id10019 / guidance_hint`
- **Item:** `question / Id10019 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Verify the biological sex of the deceased in the paperwork/electronic list on the assigned verbal autopsy case with what is reported by the respondent. If it is inconsistent, report this to the supervisor. Make sure you select the correct response box. If you select the wrong box, the cause of death could be incorrect. If the biological sex is not typically male or female, select “ambiguous genitalia/intersex”. This selection may be the appropriate choice if the baby had a rare condition in which an infant's external genitals do not appear to be clearly either male or female. In such cases, the genitals may not be well-formed, or the baby may have characteristics of both sexes.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">உங்களுக்கு ஒதுக்கப்பட்ட வாய்மொழி மரணப் பரிசோதனை (VA) கேஸின் ஆவணங்கள்/மின்னணுப் பட்டியலில் உள்ள காலமானவரின் பிறப்புப் பாலினத்தை, பதிலளிப்பவர் தெரிவிக்கும் பாலினத்துடன் ஒப்பிட்டுச் சரிபார்க்கவும். இதில் ஏதேனும் முரண்பாடு இருந்தால், அதை மேற்பார்வையாளரிடம் தெரிவிக்கவும். சரியான பதில் கட்டத்தைத் தேர்ந்தெடுப்பதை உறுதிசெய்து கொள்ளவும். தவறான கட்டத்தைத் தேர்ந்தெடுத்தால், இறப்புக்கான காரணம் தவறாகக் கணிக்கப்படலாம். பிறப்புப் பாலினம் பொதுவாக ஆண் அல்லது பெண் என்று தெளிவாக இல்லாதபோது, “தெளிவற்ற பிறப்புறுப்பு/மாற்றுப் பாலினம்” என்பதைத் தேர்ந்தெடுக்கவும். குழந்தையின் வெளிப்புறப் பிறப்புறுப்பு ஆண் அல்லது பெண் என்று தெளிவாகத் தெரியாத ஒரு அரிய குறைபாடு குழந்தைக்கு இருக்கும்போது இந்தத் தேர்வு பொருத்தமானதாக இருக்கலாம். அத்தகைய சூழ்நிலைகளில், பிறப்புறுப்புகள் முழுமையாக வளர்ச்சி அடையாமல் இருக்கலாம் அல்லது குழந்தைக்கு இரு பாலினத்தின் தன்மைகளும் இருக்கலாம்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Check and compare the biological/birth sex of the deceased in the documents/electronic list of your assigned Verbal Autopsy (VA) case against the sex reported by the respondent. If there is any discrepancy, report it to the supervisor. Make sure to select the correct answer box. Selecting the wrong box may result in an incorrect prediction of the cause of death. When the birth sex is not clearly male or female as usual, select 'Ambiguous genitalia/transgender'. This choice may be appropriate when a child has a rare defect where the child's external genitalia are not clearly male or female. In such circumstances, the genitalia may not be fully developed or the child may have characteristics of both sexes.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">உங்களுக்கு ஒதுக்கப்பட்ட வாய்மொழி மரணப் பரிசோதனை கேஸின் ஆவணங்கள் அல்லது மின்னணுப் பட்டியலில் உள்ள இறந்தவரின் பிறப்புப் பாலினத்தை, பதிலளிப்பவர் தெரிவிக்கும் பாலினத்துடன் ஒப்பிட்டுச் சரிபார்க்கவும். இதில் ஏதேனும் முரண்பாடு இருந்தால், அதை மேற்பார்வையாளரிடம் தெரிவிக்கவும். சரியான பதில் கட்டத்தைத் தேர்ந்தெடுப்பதை உறுதிசெய்து கொள்ளவும். தவறான கட்டத்தைத் தேர்ந்தெடுத்தால், இறப்புக்கான காரணம் தவறாகக் கணிக்கப்படலாம். பிறப்புப் பாலினம் பொதுவாக ஆண் அல்லது பெண் என்று தெளிவாக இல்லாதபோது, “தெளிவற்ற/இடைபாலினம்” என்பதைத் தேர்ந்தெடுக்கவும். குழந்தையின் வெளிப்புறப் பிறப்புறுப்பு ஆண் அல்லது பெண் என்று தெளிவாகத் தெரியாத ஒரு அரிய குறைபாடு குழந்தைக்கு இருக்கும்போது இந்தத் தேர்வு பொருத்தமானதாக இருக்கலாம். அத்தகைய சூழ்நிலைகளில், பிறப்புறுப்புகள் முழுமையாக வளர்ச்சி அடையாமல் இருக்கலாம் அல்லது குழந்தைக்கு இரு பாலினத்தின் தன்மைகளும் இருக்கலாம்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Verify the sex at birth of the deceased in the documents or electronic list of the verbal autopsy case assigned to you by comparing it with the sex reported by the respondent. If there is any discrepancy, report it to the supervisor. Make sure to select the correct response box. Selecting the wrong box may cause the cause of death to be misclassified. When sex at birth is not clearly male or female, select 'ambiguous/intersex'. This choice may be appropriate when a baby has a rare condition where external genitalia are not clearly male or female. In such circumstances, the genitalia may not be fully developed or the baby may have characteristics of both sexes.
~~~
- **Clinical / Verbal Autopsy Rationale:** Conflates biological 'intersex' with 'மாற்றுப் பாலினம்' ('transgender') instead of 'இடைபாலினம்' matching `select_2/undetermined`. (BT note: Uses transliterated 'கேஸின்' (case's) and 'தெளிவற்ற பிறப்புறுப்பு/மாற்றுப் பாலினம்' (ambiguous genitalia/transgender).) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M8. `question / Id10023_b / guidance_hint`
- **Item:** `question / Id10023_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The death information from the paperwork on the assigned verbal autopsy should have this information. You should still ask the respondent and then record their response for the date of death using the day/month/year (dd/mm/yyyy) format. This will be a calendar format for ODK, so you will need to put in the full date. For the paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, record the year of death. If the deceased was a stillborn baby, enter the date of delivery as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate, child or adult. Therefore, be very careful in completing the date of birth and date of death. If you make a mistake in the date of birth or death you will fill in a wrong questionnaire. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ஒதுக்கப்பட்ட வாய்மொழி இறப்பு விசாரணை ஆவணங்களில் இந்த இறப்பு விவரங்கள் இருக்க வேண்டும். இருந்தாலும், நீங்கள் பதிலளிப்பவரிடம் கேட்டு, அவர் கூறும் இறப்புத் தேதியை நாள்/மாதம்/வருடம் (dd/mm/yyyy) என்ற வடிவத்தில் பதிவு செய்ய வேண்டும். இது ODK செயலியில் ஒரு காலண்டர் வடிவத்தில் இருக்கும், எனவே நீங்கள் முழு தேதியையும் உள்ளிட வேண்டும். காகிதக் கேள்வித்தாளுக்கு, கொடுக்கப்பட்டுள்ள கட்டங்களில் நிரப்ப வேண்டும். அவர்களுக்குத் துல்லியமான தேதி தெரியவில்லை என்றால், அவர் இறந்த வருடத்தைப் பதிவு செய்யவும். இறந்த குழந்தை பிறக்கும்போதே இறந்திருந்தால், பிரசவித்த தேதியை இறப்புத் தேதியாக உள்ளிடவும். நீங்கள் முழு பிறந்த தேதியையும் முழு இறப்புத் தேதியையும் பதிவு செய்திருந்தால், இந்த மின்னணு சாதனம் தானாகவே மூன்று வயதுப் பிரிவுகளில் (புதிதாகப் பிறந்த குழந்தை, சிறு குழந்தை அல்லது பெரியவர்) பொருத்தமான கேள்வித்தாளைத் தேர்ந்தெடுக்கும். எனவே, பிறந்த தேதி மற்றும் இறப்புத் தேதியை நிரப்பும்போது மிகவும் கவனமாக இருக்கவும். பிறந்த தேதியிலோ அல்லது இறப்புத் தேதியிலோ நீங்கள் தவறு செய்தால், தவறான கேள்வித்தாளை நிரப்ப நேரிடும். </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
These death details should be in the assigned verbal death inquiry documents. Even so, you must ask the respondent and record the date of death they report in day/month/year (dd/mm/yyyy) format. This will be in a calendar format in the ODK app, so you must enter the full date. For a paper questionnaire, fill in the boxes provided. If they do not know the exact date, record the year they died. If the deceased baby was dead at birth (stillborn), enter the date of delivery as the date of death. If you have recorded the full date of birth and full date of death, this electronic device will automatically select the appropriate questionnaire among the three age groups (newborn baby, young child, or adult). Therefore, be very careful when filling in the date of birth and date of death. If you make a mistake in the date of birth or date of death, you may end up filling out the wrong questionnaire.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ஒதுக்கப்பட்ட வாய்மொழி மரணப் பரிசோதனை ஆவணங்களில் இந்த இறப்பு விவரங்கள் இருக்க வேண்டும். இருந்தாலும், நீங்கள் பதிலளிப்பவரிடம் கேட்டு, அவர் கூறும் இறப்புத் தேதியை நாள்/மாதம்/வருடம் என்ற வடிவத்தில் பதிவு செய்ய வேண்டும். மின்னணுச் செயலியில் இது நாட்காட்டி (காலண்டர்) வடிவத்தில் இருக்கும், எனவே நீங்கள் முழுத் தேதியையும் உள்ளிட வேண்டும். காகிதக் கேள்வித்தாளுக்கு, கொடுக்கப்பட்டுள்ள கட்டங்களில் நிரப்ப வேண்டும். அவர்களுக்குத் துல்லியமான தேதி தெரியவில்லை என்றால், இறந்த வருடத்தைப் பதிவு செய்யவும். இறந்த குழந்தை இறந்தே பிறந்த குழந்தையாக இருந்தால், பிரசவம் நடந்த தேதியை இறப்புத் தேதியாக உள்ளிடவும். நீங்கள் முழுப் பிறந்த தேதியையும் முழு இறப்புத் தேதியையும் பதிவு செய்திருந்தால், இந்த மின்னணுச் சாதனம் தானாகவே மூன்று வயதுப் பிரிவுகளில் (புதிதாகப் பிறந்த குழந்தை, குழந்தை அல்லது பெரியவர்) பொருத்தமான கேள்வித்தாளைத் தேர்ந்தெடுக்கும். எனவே, பிறந்த தேதி மற்றும் இறப்புத் தேதியை நிரப்பும்போது மிகவும் கவனமாக இருக்கவும். பிறந்த தேதியிலோ அல்லது இறப்புத் தேதியிலோ நீங்கள் தவறு செய்தால், தவறான கேள்வித்தாளை நிரப்ப நேரிடும். </span>
~~~
- **Verified Back-Translation (After):**
~~~text
These death details should be in the assigned verbal autopsy documents. Nevertheless, you must ask the respondent and record the date of death they report in day/month/year format. In the electronic app this will be in calendar format, so you must enter the full date. For a paper questionnaire, fill in the boxes provided. If they do not know the exact date, record the year of death. If the deceased baby was a stillborn baby, enter the date of delivery as the date of death. If you have recorded both the full date of birth and full date of death, this electronic device will automatically select the appropriate questionnaire among the three age groups (newborn, child, or adult). Therefore, be very careful when filling in the date of birth and date of death. If you make a mistake in date of birth or date of death, the wrong questionnaire may end up being filled.
~~~
- **Clinical / Verbal Autopsy Rationale:** Glossary drift & Latin format leak: uses 'வாய்மொழி இறப்பு விசாரணை' ('verbal death inquiry/investigation') instead of glossary term 'வாய்மொழி மரணப் பரிசோதனை', and leaves '(dd/mm/yyyy)' in Latin. (BT note: Uses 'வாய்மொழி இறப்பு விசாரணை' ('verbal death inquiry/investigation') for VA and transliterated 'காலண்டர்' (calendar).) VA impact: Replaces legalistic/unnatural calques ('case' as court lawsuit; 'oral death inquiry') with natural Tamil healthcare and verbal autopsy terminology.

### M9. `question / Id10052 / guidance_hint`
- **Item:** `question / Id10052 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Select the appropriate response according to the local definitions for citizenship. A naturalized citizen is an individual that was born elsewhere but now has become a citizen of the country. A foreign national is an individual who is not a citizen of the host country in which (s)he is residing or temporarily staying.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">குடியுரிமைக்கான உள்ளூர் வரையறைகளின்படி பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும். குடியுரிமை பெற்றவர் (naturalized citizen) என்பவர் வேறு இடத்தில் பிறந்து, இப்போது இந்த நாட்டின் குடிமகனாக மாறியவர் ஆவார். வெளிநாட்டவர் (foreign national) என்பவர் தான் வசிக்கும் அல்லது தற்காலிகமாகத் தங்கியிருக்கும் நாட்டின் குடிமகனாக இல்லாதவர் ஆவார்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Select the appropriate answer according to local definitions of citizenship. A naturalized citizen is someone born elsewhere who has now become a citizen of this country. A foreign national is someone who is not a citizen of the country in which they reside or are temporarily staying.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">குடியுரிமைக்கான உள்ளூர் வரையறைகளின்படி பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும். இயல்புரிமை பெற்ற குடிமகன் (பதிவு வழி குடியுரிமை பெற்றவர்) என்பவர் வேறு நாட்டில் பிறந்து, இப்போது இந்த நாட்டின் குடிமகனாக மாறியவர் ஆவார். வெளிநாட்டுக் குடிமகன் என்பவர் தான் வசிக்கும் அல்லது தற்காலிகமாகத் தங்கியிருக்கும் நாட்டின் குடிமகனாக இல்லாதவர் ஆவார்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Select the appropriate answer according to local definitions of citizenship. A naturalized citizen (citizen by registration) is someone born in another country who has now become a citizen of this country. A foreign national is someone who is not a citizen of the country in which they reside or are temporarily staying.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains unnecessary English parentheticals '(naturalized citizen)' and '(foreign national)' — keep in clean Tamil. (BT note: Includes English terms '(naturalized citizen)' and '(foreign national)' in parentheses.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M10. `question / Id10053 / guidance_hint`
- **Item:** `question / Id10053 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record the reported ethnicity. Do not probe too much if the respondent is uncomfortable. Enter “-“, if this information is not available or if the respondent is not happy to report the ethnicity. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">தெரிவிக்கப்பட்ட இனக்குழுவைப் பதிவு செய்யவும். பதிலளிப்பவர் சங்கடப்பட்டால் அதிகமாகத் துருவித் துருவிக் கேட்க வேண்டாம். இந்தத் தகவல் கிடைக்கவில்லை என்றாலோ அல்லது பதிலளிப்பவர் தனது இனக்குழுவைத் தெரிவிக்க விரும்பவில்லை என்றாலோ “-” என்று உள்ளிடவும். </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Record the reported ethnic group. Do not probe excessively if the respondent feels uncomfortable. If this information is unavailable or if the respondent does not wish to state their ethnic group, enter '-'.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">தெரிவிக்கப்பட்ட இனக்குழுவைப் பதிவு செய்யவும். பதிலளிப்பவர் சங்கடப்பட்டால் அதிகமாகத் துருவித் துருவிக் கேட்க வேண்டாம். இந்தத் தகவல் கிடைக்கவில்லை என்றாலோ அல்லது இறந்தவரின் இனக்குழுவைத் தெரிவிக்கப் பதிலளிப்பவர் விரும்பவில்லை என்றாலோ “-” என்று உள்ளிடவும். </span>
~~~
- **Verified Back-Translation (After):**
~~~text
Record the reported ethnic group. Do not probe excessively if the respondent feels uncomfortable. If this information is unavailable or the respondent does not wish to state the ethnic group of the deceased, enter '-'.
~~~
- **Clinical / Verbal Autopsy Rationale:** Subject shift: 'பதிலளிப்பவர் தனது இனக்குழுவைத் தெரிவிக்க விரும்பவில்லை என்றாலோ' says 'if the respondent does not wish to state HIS/HER OWN ethnic group' instead of the deceased's ethnicity. (BT note: Says 'தனது இனக்குழுவை' ('their own ethnic group', referring to respondent instead of deceased, though often same).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### M11. `choice / SOCIAL_GROUP/st / label`
- **Item:** `choice / SOCIAL_GROUP/st / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Scheduled Tribe (ST), including PVTG`
- **Previous Text:** `பட்டியல் பழங்குடியினர் (ST - PVTG உட்பட)`
- **Blind Back-Translation (Before):** `Scheduled Tribe (ST - including PVTG)`
- **Corrected Text:** `பட்டியல் பழங்குடியினர் (ST - குறிப்பாகப் பின்தங்கிய பழங்குடியினர் உட்பட)`
- **Verified Back-Translation (After):** `Scheduled Tribe (ST - including particularly vulnerable tribal groups)`
- **Clinical / Verbal Autopsy Rationale:** Unexpanded abbreviation 'PVTG' ('குறிப்பாகப் பின்தங்கிய பழங்குடியினர் உட்பட') — expand in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M12. `question / Id10055 / guidance_hint`
- **Item:** `question / Id10055 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">For perinatal cases, just ask for the address of the health facility or if released and at home, the home address. For neonatal deaths, the place of residence will usually be the same location as where the death occurred.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">பிரசவ கால மரணங்களுக்கு (perinatal cases), சுகாதார நிலையத்தின் முகவரியைக் கேட்கவும் அல்லது மருத்துவமனையிலிருந்து வீடு திரும்பியிருந்தால், வீட்டு முகவரியைக் கேட்கவும். புதிதாகப் பிறந்த குழந்தை இறப்புகளுக்கு (neonatal deaths), வசிப்பிடம் என்பது பொதுவாக குழந்தை இறந்த இடமாகவே இருக்கும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
For perinatal deaths (perinatal cases), ask for the address of the health facility, or if returned home from the hospital, ask for the home address. For neonatal deaths (neonatal deaths), the place of residence will generally be the place where the baby died.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">பிறப்பை ஒட்டிய இறப்புகளுக்கு, மருத்துவமனை / சுகாதார நிலையத்தின் முகவரியைக் கேட்கவும்; அல்லது மருத்துவமனையிலிருந்து வீடு திரும்பியிருந்தால், வீட்டு முகவரியைக் கேட்கவும். புதிதாகப் பிறந்த குழந்தை இறப்புகளுக்கு, வசிப்பிடம் என்பது பொதுவாகக் குழந்தை இறந்த இடமாகவே இருக்கும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
For perinatal deaths, ask for the address of the hospital / health centre; or if they had returned home from the hospital, ask for the home address. For newborn deaths, the place of residence will usually be the place where the baby died.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains unnecessary English parentheticals '(perinatal cases)' and '(neonatal deaths)' — keep in clean Tamil. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M13. `question / Id10059 / guidance_hint`
- **Item:** `question / Id10059 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Select the appropriate response. A life partner is similar to a common law partner. These terms indicate a partnership where people are living together continuously in a relationship equivalent to marriage. The response options provided are used by the algorithms. Note that setting specific terms may be relevant and where possible use local terminology to ascertain marital status as long as original meaning has not been altered. Response options should be customized specifically for the local context by the project team.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும். வாழ்க்கைத்துணை (life partner) என்பது முறைசாரா திருமணத் துணை போன்றதாகும். இந்த வார்த்தைகள், திருமணத்திற்கு இணையான உறவில் தொடர்ந்து ஒன்றாக வாழும் இணையரைக் குறிக்கின்றன. வழங்கப்பட்டுள்ள பதில் தேர்வுகள் கணினி வழிமுறைகளால் (algorithms) பயன்படுத்தப்படுகின்றன. குறிப்பிட்ட வார்த்தைகளை அமைப்பது அவசியமாக இருக்கலாம், அசல் பொருள் மாறாத வரை திருமண நிலையை உறுதிப்படுத்த முடிந்தவரை உள்ளூர் வார்த்தைகளைப் பயன்படுத்தவும். பதில் தேர்வுகள் திட்டக் குழுவினரால் உள்ளூர் சூழலுக்கு ஏற்ப மாற்றியமைக்கப்பட வேண்டும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Select the appropriate answer. A life partner (life partner) is like an informal marital partner. These terms refer to partners living together continuously in a marriage-like relationship. The provided answer choices are used by computer algorithms (algorithms). Specific wording may be necessary; as long as the original meaning does not change, use local terms as much as possible to confirm marital status. Answer choices should be adapted to the local context by the project team.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும். வாழ்க்கைத் துணைவர் என்பது முறைசாரா திருமணத் துணை போன்றதாகும். இந்த வார்த்தைகள், திருமணத்திற்கு இணையான உறவில் தொடர்ந்து ஒன்றாக வாழும் இணையரைக் குறிக்கின்றன. வழங்கப்பட்டுள்ள பதில் தேர்வுகள் கணினி வழிமுறைகளால் பயன்படுத்தப்படுகின்றன. உள்ளூர்ச் சூழலுக்கு ஏற்ற வார்த்தைகள் பொருத்தமாக இருக்கலாம்; மூலப் பொருள் மாறாத வரை திருமண நிலையை அறிய முடிந்தவரை உள்ளூர் வார்த்தைகளைப் பயன்படுத்தவும். பதில் தேர்வுகள் திட்டக் குழுவினரால் உள்ளூர்ச் சூழலுக்கு ஏற்ப மாற்றியமைக்கப்பட வேண்டும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Select the appropriate answer. Life partner is similar to an informal marital partner (common-law/cohabiting partner). These terms refer to partners living together continuously in a marriage-like relationship. The response options provided are used by computer algorithms. Locally appropriate terms may be suitable; use local terms as far as possible to ascertain marital status so long as the original meaning does not change. Response choices should be adapted to the local context by the project team.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains unnecessary English parentheticals '(life partner)' and '(algorithms)' — keep in clean Tamil. (BT note: Includes English '(life partner)' and '(algorithms)' in parentheses.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M14. `question / Id10065 / guidance_hint`
- **Item:** `question / Id10065 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The deceased might have had several activities. Choose the one that was probably true for most of the year preceding illness and death. Select appropriate response. If the response is “Mainly employed”, proceed with the next question. Otherwise, skip to Id10476</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இறந்தவர் பல வேலைகளைச் செய்திருக்கலாம். நோய்வாய்ப்படுவதற்கும் இறப்பதற்கும் முந்தைய ஒரு வருடத்தில் பெரும்பாலான நாட்கள் அவர் செய்த வேலையைத் தேர்ந்தெடுக்கவும். பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும். பதில் “முக்கியமாக வேலைக்குச் சென்றார்” எனில், அடுத்த கேள்விக்குச் செல்லவும். இல்லையெனில், Id10476 கேள்விக்குத் தாவவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
The deceased may have done multiple jobs. Select the work they did on most days during the one year prior to falling ill and dying. Select the appropriate answer. If the answer is 'Mainly employed / went to work', go to the next question. Otherwise, skip to question Id10476.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இறந்தவர் பல வேலைகளைச் செய்திருக்கலாம். நோய்வாய்ப்படுவதற்கும் இறப்பதற்கும் முந்தைய ஒரு வருடத்தில் பெரும்பாலான நாட்கள் அவர் செய்த வேலையைத் தேர்ந்தெடுக்கவும். பொருத்தமான பதிலைத் தேர்ந்தெடுக்கவும். பதில் “முக்கியமாக வேலை செய்பவர்” எனில், அடுத்த கேள்விக்குச் செல்லவும். இல்லையெனில், Id10476 கேள்விக்குத் தாவவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
The deceased may have done multiple jobs. Select the work they did on most days in the one year prior to falling ill and dying. Select the appropriate answer. If the answer is 'Mainly employed/working', proceed to the next question. Otherwise, skip to question Id10476.
~~~
- **Clinical / Verbal Autopsy Rationale:** Quoted option mismatch: quotes Id10065 option 'Mainly employed' as '“முக்கியமாக வேலைக்குச் சென்றார்”' whereas the actual Tamil choice label (`select_25/mainly_employed`) is '“முக்கியமாக வேலை செய்பவர்”'. (BT note: Option quoted as 'முக்கியமாக வேலைக்குச் சென்றார்' ('Mainly went to work') — check exact option label consistency with Id10065 choices.) VA impact: Harmonizes guidance/hint quoted wording with exact on-screen choice labels so interviewers can follow probing instructions seamlessly.

### M15. `question / Id10066 / guidance_hint`
- **Item:** `question / Id10066 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question will only be asked if the response to Id10065 is “Mainly employed”. Record the appropriate response.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">Id10065 கேள்விக்கான பதில் “முக்கியமாக வேலைக்குச் சென்றார்” என்று இருந்தால் மட்டுமே இந்தக் கேள்வி கேட்கப்படும். பொருத்தமான பதிலைப் பதிவு செய்யவும்.</span>
~~~
- **Blind Back-Translation (Before):** `This question is asked only if the answer to question Id10065 is 'Mainly employed / went to work'. Record the appropriate answer.`
- **Corrected Text:**
~~~text
<span style="color:blue">Id10065 கேள்விக்கான பதில் “முக்கியமாக வேலை செய்பவர்” என்று இருந்தால் மட்டுமே இந்தக் கேள்வி கேட்கப்படும். பொருத்தமான பதிலைப் பதிவு செய்யவும்.</span>
~~~
- **Verified Back-Translation (After):** `This question is asked only if the answer to question Id10065 is 'Mainly employed/working'. Record the appropriate answer.`
- **Clinical / Verbal Autopsy Rationale:** Quoted option mismatch: quotes Id10065 option 'Mainly employed' as '“முக்கியமாக வேலைக்குச் சென்றார்”' whereas the actual Tamil choice label is '“முக்கியமாக வேலை செய்பவர்”'. (BT note: Check exact option label consistency with Id10065 choices.) VA impact: Harmonizes guidance/hint quoted wording with exact on-screen choice labels so interviewers can follow probing instructions seamlessly.

### M16. `choice / VULNERABLE_GROUP/displaced / label`
- **Item:** `choice / VULNERABLE_GROUP/displaced / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Internally displaced person, refugee, asylum seeker or stateless`
- **Previous Text:** `உள்ளகமாக இடம்பெயர்ந்த நபர், அகதி, அகதி கோருபவர் அல்லது குடியுரிமையற்றவர்`
- **Blind Back-Translation (Before):** `Internally displaced person, refugee, refugee-seeker [asylum seeker], or person without citizenship [stateless]`
- **Corrected Text:** `உள்நாட்டிலேயே இடம்பெயர்ந்த நபர், அகதி, தஞ்சம் கோருபவர் (அடைக்கலம் தேடுபவர்) அல்லது நாடற்றவர் (குடியுரிமையற்றவர்)`
- **Verified Back-Translation (After):** `Internally displaced person, refugee, asylum seeker (person seeking refuge), or stateless person (person without citizenship)`
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'asylum seeker' as 'அகதி கோருபவர்' ('person demanding a refugee') instead of 'தஞ்சம் கோருபவர் / அடைக்கலம் தேடுபவர்'. (BT note: அகதி கோருபவர் literally 'refugee-seeker' (for asylum seeker).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### M17. `choice / VULNERABLE_GROUP/poverty_programme / label`
- **Item:** `choice / VULNERABLE_GROUP/poverty_programme / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enrolled in the national poverty or food-security programme (AAY or priority household ration card)`
- **Previous Text:** `தேசிய வறுமை அல்லது உணவு பாதுகாப்பு திட்டத்தில் (AAY அல்லது முன்னுரிமை குடும்ப ரேஷன் கார்டு) பதிவு செய்யப்பட்டவர்கள்`
- **Blind Back-Translation (Before):** `Those registered in a national poverty or food security scheme (AAY or priority household ration card)`
- **Corrected Text:** `தேசிய வறுமை ஒழிப்பு அல்லது உணவுப் பாதுகாப்புத் திட்டத்தில் (அந்தியோதயா அன்ன யோஜனா அல்லது முன்னுரிமை குடும்ப ரேஷன் அட்டை) பதிவு செய்யப்பட்டவர்`
- **Verified Back-Translation (After):** `Enrolled in a national poverty alleviation or food security programme (Antyodaya Anna Yojana or priority household ration card)`
- **Clinical / Verbal Autopsy Rationale:** Unexpanded abbreviation 'AAY' ('அந்தியோதயா அன்ன யோஜனா') — expand in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M18. `question / Id10377 / guidance_hint`
- **Item:** `question / Id10377 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Reduced movements leading to complete absence of movement, particularly in the days to hours before the delivery, may be a sign that death occurred prior to delivery. At a minimum, it is a warning sign that there may be a problem with the health of the foetus. Mothers are usually aware of such changes, and can recall and report this sign. If the response is "NO/DK/Ref" skip to Id10109.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">குழந்தையின் அசைவு குறைந்து, பிறகு அசைவே இல்லாமல் போவது, குறிப்பாக பிரசவத்திற்கு சில நாட்கள் அல்லது சில மணிநேரங்களுக்கு முன்பு இப்படி நடப்பது, பிரசவத்திற்கு முன்பே குழந்தையின் உயிர் பிரிந்துவிட்டது என்பதற்கான அறிகுறியாக இருக்கலாம். குறைந்தபட்சம், வயிற்றில் இருக்கும் குழந்தையின் ஆரோக்கியத்தில் ஏதோ பிரச்சனை இருக்கலாம் என்பதற்கான எச்சரிக்கை அறிகுறியாகும். தாய்மார்கள் பொதுவாக இதுபோன்ற மாற்றங்களை உணர்ந்திருப்பார்கள் என்பதால், இந்த அறிகுறியை நினைவு கூர்ந்து சொல்ல முடியும். பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுப்பு" (NO/DK/Ref) என இருந்தால், Id10109-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Decreased movement of the baby followed by complete cessation of movement, especially happening a few days or a few hours before delivery, may be a sign that the baby's life had ended before delivery. At a minimum, it is a warning sign that there may be some problem with the health of the fetus in the womb. Since mothers generally perceive such changes, they can recall and report this sign. If the answer is 'No / Don't know / Refused to answer' (NO/DK/Ref), go to Id10109.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">குழந்தையின் அசைவு குறைந்து, பிறகு அசைவே இல்லாமல் போவது, குறிப்பாக பிரசவத்திற்கு சில நாட்கள் அல்லது சில மணிநேரங்களுக்கு முன்பு இப்படி நடப்பது, பிரசவத்திற்கு முன்பே குழந்தையின் உயிர் பிரிந்துவிட்டது என்பதற்கான அறிகுறியாக இருக்கலாம். குறைந்தபட்சம், வயிற்றில் இருக்கும் குழந்தையின் ஆரோக்கியத்தில் ஏதோ பிரச்சனை இருக்கலாம் என்பதற்கான எச்சரிக்கை அறிகுறியாகும். தாய்மார்கள் பொதுவாக இதுபோன்ற மாற்றங்களை உணர்ந்திருப்பார்கள் என்பதால், இந்த அறிகுறியை நினைவு கூர்ந்து சொல்ல முடியும். பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" என இருந்தால், Id10109-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
The baby's movement decreasing and then stopping altogether, especially happening a few days or a few hours before delivery, may be a sign that the baby's life had ended before delivery. At the very least, it is a warning sign that there may be some problem with the health of the baby in the womb. Since mothers generally feel such changes, they can recall and report this sign. If the answer is 'No / Don't know / Refused to answer', go to Id10109.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains unexpanded Latin '(NO/DK/Ref)' — write in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M19. `question / Id10114 / guidance_hint`
- **Item:** `question / Id10114 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question serves to finally determine if the baby was born alive or dead. This question is to be asked only if the responses to Id10104; Id10109; and Id10110 are any combination of "NO/DK/Ref". A "YES" response to this question would indicate that the baby was born dead. In which case, the "YES" response would need to be followed up with questions Id10115 and Id10116; and subsequent instructions after Id10116.On the other hand, there may be a possibility that despite the nature of answers to previous questions, the respondent may say "NO", (i.e. the baby was not born dead), in this case, proceed to the next question i.e. Id10115.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">குழந்தை உயிருடன் பிறந்ததா அல்லது இறந்து பிறந்ததா என்பதை இறுதியாகத் தீர்மானிக்க இந்தக் கேள்வி உதவுகிறது. Id10104; Id10109; மற்றும் Id10110 ஆகிய கேள்விகளுக்கான பதில்கள் "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" (NO/DK/Ref) ஆகியவற்றின் ஏதேனும் ஒரு கலவையாக இருந்தால் மட்டுமே இந்தக் கேள்வியைக் கேட்க வேண்டும். இந்தக் கேள்விக்கு "ஆம்" என்று பதிலளித்தால், குழந்தை இறந்து பிறந்தது என்பதைக் குறிக்கும். அவ்வாறான நிலையில், "ஆம்" என்ற பதிலைத் தொடர்ந்து Id10115 மற்றும் Id10116 ஆகிய கேள்விகளையும், Id10116-க்குப் பிந்தைய அறிவுறுத்தல்களையும் கேட்க வேண்டும். மற்றொரு புறம், முந்தைய கேள்விகளுக்கான பதில்கள் எப்படி இருந்தாலும், பதிலளிப்பவர் "இல்லை" (அதாவது, குழந்தை இறந்து பிறக்கவில்லை) என்று கூற வாய்ப்புள்ளது, இந்தச் சூழ்நிலையில், அடுத்த கேள்வியான Id10115-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
This question helps finally determine whether the baby was born alive or stillborn. Ask this question only if the answers to questions Id10104; Id10109; and Id10110 are any combination of 'No/Don't know/Refused to answer' (NO/DK/Ref). Answering 'Yes' to this question indicates that the baby was stillborn. In that case, following the 'Yes' answer, questions Id10115 and Id10116, as well as the instructions following Id10116, should be asked. On the other hand, regardless of the answers to the previous questions, the respondent might say 'No' (that is, the baby was not stillborn); in this situation, proceed to the next question, Id10115.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">குழந்தை உயிருடன் பிறந்ததா அல்லது இறந்து பிறந்ததா என்பதை இறுதியாகத் தீர்மானிக்க இந்தக் கேள்வி உதவுகிறது. Id10104; Id10109; மற்றும் Id10110 ஆகிய கேள்விகளுக்கான பதில்கள் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" ஆகியவற்றின் ஏதேனும் ஒரு கலவையாக இருந்தால் மட்டுமே இந்தக் கேள்வியைக் கேட்க வேண்டும். இந்தக் கேள்விக்கு "ஆம்" என்று பதிலளித்தால், குழந்தை இறந்து பிறந்தது என்பதைக் குறிக்கும். அவ்வாறான நிலையில், "ஆம்" என்ற பதிலைத் தொடர்ந்து Id10115 மற்றும் Id10116 ஆகிய கேள்விகளையும், Id10116-க்குப் பிந்தைய அறிவுறுத்தல்களையும் கேட்க வேண்டும். மற்றொரு புறம், முந்தைய கேள்விகளுக்கான பதில்கள் எப்படி இருந்தாலும், பதிலளிப்பவர் "இல்லை" (அதாவது, குழந்தை இறந்து பிறக்கவில்லை) என்று கூற வாய்ப்புள்ளது, இந்தச் சூழ்நிலையில், அடுத்த கேள்வியான Id10115-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
This question helps make a final determination of whether the baby was born alive or stillborn. This question should be asked only if the answers to questions Id10104, Id10109, and Id10110 are any combination of 'No / Don't know / Refused to answer'. Answering 'Yes' to this question indicates that the baby was stillborn. In that case, following 'Yes', questions Id10115 and Id10116 as well as the instructions after Id10116 must be followed. On the other hand, regardless of the answers to previous questions, the respondent might say 'No' (meaning the baby was not stillborn); in this situation, proceed to the next question, Id10115.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains unexpanded Latin '(NO/DK/Ref)' — write in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M20. `question / Id10115 / guidance_hint`
- **Item:** `question / Id10115 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Birth injury means an injury that occurred during birth, such as a large bruise, swelling on the head, or broken bone which may lead to death of the child. After asking and recording the response to Id10115, apply the following instructions,  which are based on the response to Id10114. If the response to Id10114 was "YES" (i.e. stillborn child); then proceed to Id10116. If the response to Id10114 was "NO/DK/Ref" (i.e. live born); then proceed to Id10077</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">பிரசவத்தின் போது ஏற்படும் காயம் (birth injury) என்பது பிரசவத்தின் போது ஏற்படும் காயத்தைக் குறிக்கிறது, அதாவது பெரிய காயம்/இரத்தக் கட்டு, தலையில் வீக்கம் அல்லது எலும்பு முறிவு போன்ற குழந்தைக்கு இறப்பை ஏற்படுத்தக்கூடிய காயங்கள் ஆகும். Id10115-க்கான பதிலைக் கேட்டுப் பதிவு செய்த பிறகு, Id10114-க்கான பதிலின் அடிப்படையில் பின்வரும் அறிவுறுத்தல்களைப் பின்பற்றவும். Id10114-க்கான பதில் "ஆம்" (அதாவது, இறந்து பிறந்த குழந்தை) எனில்; Id10116-க்குச் செல்லவும். Id10114-க்கான பதில் "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" (அதாவது, உயிருடன் பிறந்த குழந்தை) எனில்; Id10077-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Birth injury (birth injury) refers to injury occurring during delivery, namely injuries that could cause death to the baby, such as major wounds/bruises (blood clots), swelling on the head, or bone fractures. After asking and recording the answer for Id10115, follow the instructions below based on the answer to Id10114. If the answer to Id10114 is 'Yes' (i.e., stillborn baby); go to Id10116. If the answer to Id10114 is 'No/Don't know/Refused to answer' (i.e., baby born alive); go to Id10077.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">பிரசவக் காயம் என்பது குழந்தை பிறக்கும்போது ஏற்படும் காயத்தைக் குறிக்கிறது; அதாவது பெரிய இரத்தக் கட்டு (கன்றிய காயம்), தலையில் வீக்கம் அல்லது எலும்பு முறிவு போன்ற குழந்தையின் இறப்புக்குக் காரணமாக அமையக்கூடிய காயங்கள் ஆகும். Id10115-க்கான பதிலைக் கேட்டுப் பதிவு செய்த பிறகு, Id10114-க்கான பதிலின் அடிப்படையில் பின்வரும் அறிவுறுத்தல்களைப் பின்பற்றவும். Id10114-க்கான பதில் "ஆம்" (அதாவது, இறந்து பிறந்த குழந்தை) எனில், Id10116-க்குச் செல்லவும். Id10114-க்கான பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" (அதாவது, உயிருடன் பிறந்த குழந்தை) எனில், Id10077-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Birth injury refers to an injury sustained when the baby is being born, such as a large blood clot (bruise), swelling on the head, or bone fracture that could cause the baby's death. After asking and recording the answer to Id10115, follow the instructions below based on the answer to Id10114. If the answer to Id10114 is 'Yes' (i.e., stillborn baby), go to Id10116. If the answer to Id10114 is 'No / Don't know / Refused to answer' (i.e., live-born baby), go to Id10077.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains unnecessary English '(birth injury)' and tautological definition 'பிரசவத்தின் போது ஏற்படும் காயம் என்பது பிரசவத்தின் போது ஏற்படும் காயத்தைக் குறிக்கிறது'. (BT note: Includes English '(birth injury)' in parentheses.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M21. `question / Id10116 / guidance_hint`
- **Item:** `question / Id10116 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask this question only if the response to Id10114 was "YES", i.e. it was a stillbirth. In this question we are looking to assess the integrity of the skin of a stillborn baby. Sometimes the term “macerated” is used to describe the skin of stillborn babies. When macerated is used to describe skin, it means that the skin, sometimes discoloured, has peeled or is peeling. Macerated means the body was pulpy. This indicates that the baby has been dead inside the mother or some time. If the term macerated is not used then listen for a similar description of skin integrity – peeling, pulpy, discoloured, etc.After Id10116, if this was a stillbirth, skip to Id10354.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">Id10114-க்கான பதில் "ஆம்" (அதாவது, குழந்தை இறந்து பிறந்தது) என்று இருந்தால் மட்டுமே இந்தக் கேள்வியைக் கேட்கவும். இந்தக் கேள்வியில், இறந்து பிறந்த குழந்தையின் தோலின் தன்மையை மதிப்பிட முயற்சிக்கிறோம். சில நேரங்களில் இறந்து பிறந்த குழந்தைகளின் தோலை விவரிக்க "மேசரேட்டட்" (macerated - அழுகிய அல்லது சிதைந்த தோல்) என்ற சொல் பயன்படுத்தப்படுகிறது. தோலை விவரிக்க இந்தச் சொல் பயன்படுத்தப்படும்போது, அதன் நிறம் மாறி, தோல் உரிந்து போயிருக்கிறது அல்லது உரிந்து கொண்டிருக்கிறது என்று அர்த்தம். "மேசரேட்டட்" என்றால் உடல் மென்மையாக, கூழ் போலக் குழைந்து போயிருந்தது என்று பொருள். இது குழந்தை தாயின் வயிற்றிலேயே இறந்து சில காலம் ஆகிவிட்டது என்பதைக் குறிக்கிறது. "மேசரேட்டட்" என்ற சொல் பயன்படுத்தப்படாவிட்டால், தோலின் தன்மை குறித்த இதே போன்ற பிற விவரிப்புகளைக் கவனியுங்கள் - அதாவது தோல் உரிதல், கூழ் போலக் குழைந்து போதல், நிறம் மாறுதல் போன்றவை. Id10116-க்குப் பிறகு, இது இறந்து பிறந்த குழந்தையாக இருந்தால், Id10354-க்குத் தாவவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Ask this question only if the answer to Id10114 is 'Yes' (i.e., the baby was stillborn). In this question, we try to assess the condition of the stillborn baby's skin. Sometimes the term 'macerated' (macerated - decayed or deteriorated skin) is used to describe the skin of stillborn babies. When this word is used to describe the skin, it means its colour has changed and the skin has peeled off or is peeling. 'Macerated' means the body was soft and pulpy/mushy. This indicates that some time has passed since the baby died inside the mother's womb. If the word 'macerated' is not used, watch for other similar descriptions of skin condition - such as peeling skin, becoming soft/pulpy like mash, discolouration, etc. After Id10116, if this is a stillborn baby, skip to Id10354.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Id10114-க்கான பதில் "ஆம்" (அதாவது, குழந்தை இறந்தே பிறந்தது) என்று இருந்தால் மட்டுமே இந்தக் கேள்வியைக் கேட்கவும். இந்தக் கேள்வியில், இறந்து பிறந்த குழந்தையின் தோலின் தன்மையை மதிப்பிட முயற்சிக்கிறோம். சில நேரங்களில் இறந்து பிறந்த குழந்தைகளின் தோலை விவரிக்க "தோல் ஊறிப்போய் உரிதல்" (நிறம் மாறி சிதைந்த தோல்) என்ற சொல் பயன்படுத்தப்படுகிறது. தோலை விவரிக்க இந்தச் சொல் பயன்படுத்தப்படும்போது, அதன் நிறம் மாறி, தோல் உரிந்து போயிருக்கிறது அல்லது உரிந்து கொண்டிருக்கிறது என்று பொருள். குழந்தையின் உடல் மென்மையாக, கூழ் போலக் குழைந்து போயிருந்தது என்பதை இது குறிக்கிறது. குழந்தை தாயின் வயிற்றிலேயே இறந்து சிறிது காலம் ஆகிவிட்டது என்பதை இது காட்டுகிறது. இந்தச் சொல் பயன்படுத்தப்படாவிட்டாலும், தோல் உரிதல், உடல் மென்மையாகக் குழைந்து போதல், நிறம் மாறுதல் போன்ற தோலின் தன்மை குறித்த விவரிப்புகளைக் கவனியுங்கள். Id10116-க்குப் பிறகு, இது இறந்து பிறந்த குழந்தையாக இருந்தால், Id10354-க்குத் தாவவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Ask this question only if the answer to Id10114 is 'Yes' (i.e., the baby was stillborn). In this question, we try to assess the condition of the stillborn baby's skin. Sometimes the phrase 'skin soaked and peeling' (discoloured and macerated/degraded skin) is used to describe the skin of stillborn babies. When this term is used to describe the skin, it means its colour has changed and the skin has peeled off or is peeling. It indicates the baby's body had become soft and pulpy/mushy. This shows that some time had passed since the baby died in the mother's womb. Even if this exact term is not used, listen for descriptions of the skin's condition such as skin peeling, body becoming soft and pulpy, and discolouration. After Id10116, if this is a stillborn baby, skip to Id10354.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains English '(macerated - ...)' in Latin script; keep explanation in Tamil script. (BT note: Includes transliterated 'மேசரேட்டட்' and English 'macerated' with plain Tamil explanation ('அழுகிய அல்லது சிதைந்த தோல்').) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M22. `question / Id10483 / guidance_hint`
- **Item:** `question / Id10483 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether a COVID-19 test (nasal/throat swab or dipstick; viral rapid tests or laboratory tests) was done during the illness that led to death. Note that rapid tests are performed or interpreted by a health professional at a health facility. Laboratory tests include RT-PCR and other types of nucleic acid amplification tests (NAATS). If the response to this question is "NO", skip to Id10130.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இறப்புக்குக் காரணமான உடல்நலக் குறைவின் போது கோவிட்-19 (கொரோனா) பரிசோதனை (மூக்கு அல்லது தொண்டை சளி மாதிரி எடுத்தல் அல்லது குச்சிப் பரிசோதனை [டிப்ஸ்டிக்]; உடனடியாக முடிவு தரும் ரேபிட் டெஸ்ட் அல்லது ஆய்வகப் பரிசோதனைகள்) செய்யப்பட்டதா என்று கேளுங்கள். ரேபிட் டெஸ்ட் (விரைவுப் பரிசோதனை) என்பது ஒரு சுகாதார மையத்தில் மருத்துவ நிபுணரால் செய்யப்பட்டு முடிவு சொல்லப்படுவதாகும் என்பதைக் கவனத்தில் கொள்ளவும். ஆய்வகப் பரிசோதனைகளில் ஆர்.டி-பி.சி.ஆர் (RT-PCR) மற்றும் பிற வகையான மரபணுப் பெருக்கப் பரிசோதனைகள் (NAATs - சளி மாதிரியில் வைரஸின் மரபணுவைக் கண்டறியும் துல்லியமான பரிசோதனை) அடங்கும். இந்தக் கேள்விக்குப் பதில் "இல்லை" என்றால், Id10130-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Ask whether a COVID-19 (Corona) test (nasal or throat swab sample collection or dipstick test [dipstick]; rapid test giving immediate results or laboratory tests) was performed during the illness that caused death. Note that a rapid test (quick test) is one performed and reported by a medical professional at a health centre. Laboratory tests include RT-PCR (RT-PCR) and other types of nucleic acid amplification tests (NAATs - accurate tests detecting viral genetics in a swab/mucus sample). If the answer to this question is 'No', go to Id10130.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இறப்புக்குக் காரணமான உடல்நலக் குறைவின் போது கோவிட்-19 பரிசோதனை (மூக்கு அல்லது தொண்டை சளி மாதிரி எடுத்தல் அல்லது குச்சிப் பரிசோதனை; உடனடியாக முடிவு தரும் விரைவுப் பரிசோதனை அல்லது ஆய்வகப் பரிசோதனைகள்) செய்யப்பட்டதா என்று கேளுங்கள். விரைவுப் பரிசோதனை என்பது ஒரு சுகாதார மையத்தில் மருத்துவ நிபுணரால் செய்யப்பட்டு முடிவு சொல்லப்படுவதாகும் என்பதைக் கவனத்தில் கொள்ளவும். ஆய்வகப் பரிசோதனைகளில் ஆர்.டி-பி.சி.ஆர் மற்றும் பிற வகையான மரபணுப் பெருக்கப் பரிசோதனைகள் (சளி மாதிரியில் கிருமியின் மரபணுவைக் கண்டறியும் துல்லியமான பரிசோதனைகள்) அடங்கும். இந்தக் கேள்விக்குப் பதில் "இல்லை" என்றால், Id10130-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Ask whether a COVID-19 test (taking a nasal or throat mucus/swab sample; a rapid test giving immediate results or laboratory tests) was done during the illness that led to death. Note that a rapid test is one performed and reported by a healthcare professional at a health centre. Laboratory tests include RT-PCR and other types of nucleic acid/gene amplification tests (accurate tests that detect the germ's genetic material in a swab sample). If the answer to this question is 'No', go to Id10130.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains unexpanded Latin 'RT-PCR' and 'NAATs' — expand/transliterate cleanly into Tamil script per owner rule #18. (BT note: Includes transliterated 'டிப்ஸ்டிக்' (dipstick), 'ரேபிட் டெஸ்ட்' (rapid test), and English 'RT-PCR', 'NAATs' with clear Tamil explanations.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M23. `question / Id10138 / guidance_hint`
- **Item:** `question / Id10138 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was diagnosed to have COPD by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. Persons with COPD have frequent spells of breathlessness along with bouts of cough and sputum, often requiring medical attention for relief and treatment.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">காலமானவருக்கு COPD [நாள்பட்ட நுரையீரல் அடைப்பு நோய் - நுரையீரலில் காற்று செல்வது தடைபடுவதால் ஏற்படும் தொடர் மூச்சுத்திணறல் மற்றும் இருமல்] இருப்பதாக மருத்துவர் அல்லது வேறு ஏதேனும் சுகாதாரப் பணியாளரால் கண்டறியப்பட்டதா என்று கேளுங்கள். இறுதி நோய்வாய்ப்பட்டிருந்த காலத்தில் மருத்துவர், சுகாதாரப் பணியாளர் அல்லது பிற சுகாதார நிபுணரால் கண்டறியப்பட்டதையே நாம் கேட்கிறோம் என்பதை பதிலளிப்பவருக்கு நினைவூட்டுங்கள். COPD உள்ளவர்களுக்கு அடிக்கடி மூச்சுத்திணறல் ஏற்படுவதோடு, தொடர் இருமலும் சளியும் இருக்கும்; இதிலிருந்து நிவாரணம் பெறவும் சிகிச்சைக்காகவும் அவர்கள் அடிக்கடி மருத்துவ உதவியை நாட வேண்டியிருக்கும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Ask whether the deceased was diagnosed by a doctor or any other health worker as having COPD [chronic obstructive pulmonary disease - persistent breathlessness and cough caused by obstruction of airflow in the lungs]. Remind the respondent that we are asking about what was diagnosed by a doctor, health worker, or other health professional during the final illness period. People with COPD frequently experience breathlessness along with persistent cough and phlegm; they often have to seek medical help for relief and treatment.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இறந்தவருக்கு நாள்பட்ட நுரையீரல் அடைப்பு நோய் (ஆஸ்துமா / இளைப்பு போன்ற நீண்டகால மூச்சுத்திணறல் மற்றும் தொடர் இருமல் நோய்) இருப்பதாக மருத்துவர் அல்லது வேறு ஏதேனும் சுகாதாரப் பணியாளரால் கண்டறியப்பட்டதா என்று கேளுங்கள். இறுதி நோய்வாய்ப்பட்டிருந்த காலத்தில் மருத்துவர், சுகாதாரப் பணியாளர் அல்லது பிற சுகாதார நிபுணரால் கண்டறியப்பட்டதையே நாம் கேட்கிறோம் என்பதைப் பதிலளிப்பவருக்கு நினைவூட்டுங்கள். நாள்பட்ட நுரையீரல் அடைப்பு நோய் உள்ளவர்களுக்கு அடிக்கடி மூச்சுத்திணறல் ஏற்படுவதோடு, தொடர் இருமலும் சளியும் இருக்கும்; இதிலிருந்து நிவாரணம் பெறவும் சிகிச்சைக்காகவும் அவர்கள் அடிக்கடி மருத்துவ உதவியை நாட வேண்டியிருக்கும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Ask whether the deceased was diagnosed by a doctor or any other health worker with chronic obstructive lung disease (a long-term breathlessness and persistent cough illness like asthma/wheezing). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness. People with chronic obstructive lung disease frequently experience breathlessness along with persistent cough and phlegm, and often have to seek medical help for relief and treatment.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves unexpanded acronym 'COPD' twice in Latin script without Tamil primary term — expand in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M24. `question / Id10139 / guidance_hint`
- **Item:** `question / Id10139 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was ever diagnosed to have dementia by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for dementia. This is a condition where the person becomes more forgetful usually this happens for old people. If there is a local term, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">காலமானவருக்கு ஞாபகமறதி நோய் (dementia - பொதுவாக முதியவர்களுக்கு ஏற்படும் தீவிர மறதி நிலை) இருப்பதாக மருத்துவர் அல்லது வேறு ஏதேனும் சுகாதாரப் பணியாளரால் எப்போதாவது கண்டறியப்பட்டதா என்று கேளுங்கள். இறுதி நோய்வாய்ப்பட்டிருந்த காலத்தில் மருத்துவர், சுகாதாரப் பணியாளர் அல்லது பிற மருத்துவ நிபுணரால் கண்டறியப்பட்ட நோயறிதலைப் பற்றித்தான் நாம் கேட்கிறோம் என்பதை பதிலளிப்பவருக்கு நினைவூட்டுங்கள். ஞாபகமறதி நோய்க்கான உள்ளூர் சொல்லை நீங்கள் கண்டறிய வேண்டியிருக்கலாம். இது பொதுவாக முதியவர்களுக்கு அதிக மறதி ஏற்படும் ஒரு நிலையாகும். இதற்கு ஏதேனும் உள்ளூர் சொல் இருந்தால், அது மொழிபெயர்க்கப்பட்ட கேள்வித்தாளில் குறிப்பிடப்பட்டிருப்பதை உறுதிசெய்து, கேட்டுத் தெரிந்துகொள்ள அந்த உள்ளூர் சொல்லைப் பயன்படுத்துங்கள்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Ask whether the deceased was ever diagnosed by a doctor or any other health worker as having memory-loss disease (dementia - a state of severe forgetfulness generally occurring in older adults). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other medical professional during the final illness period. You may need to identify a local term for dementia. This is generally a condition in which older adults experience severe forgetfulness. If there is any local term for this, ensure it is included in the translated questionnaire and use that local term to inquire.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இறந்தவருக்கு தீவிர ஞாபகமறதி நோய் (பொதுவாக முதியவர்களுக்கு ஏற்படும் முதுமைக்கால மறதி நோய்) இருப்பதாக மருத்துவர் அல்லது வேறு ஏதேனும் சுகாதாரப் பணியாளரால் எப்போதாவது கண்டறியப்பட்டதா என்று கேளுங்கள். இறுதி நோய்வாய்ப்பட்டிருந்த காலத்தில் மருத்துவர், சுகாதாரப் பணியாளர் அல்லது பிற மருத்துவ நிபுணரால் கண்டறியப்பட்ட நோயறிதலைப் பற்றித்தான் நாம் கேட்கிறோம் என்பதைப் பதிலளிப்பவருக்கு நினைவூட்டுங்கள். ஞாபகமறதி நோய்க்கான உள்ளூர் சொல்லை நீங்கள் கண்டறிய வேண்டியிருக்கலாம். இது பொதுவாக முதியவர்களுக்கு அதிக மறதி ஏற்படும் ஒரு நிலையாகும். இதற்கு ஏதேனும் உள்ளூர் சொல் இருந்தால், அது மொழிபெயர்க்கப்பட்ட கேள்வித்தாளில் குறிப்பிடப்பட்டிருப்பதை உறுதிசெய்து, கேட்டுத் தெரிந்துகொள்ள அந்த உள்ளூர் சொல்லைப் பயன்படுத்துங்கள்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Ask whether the deceased was ever diagnosed by a doctor or any other health worker with severe memory-loss illness (old-age forgetfulness/dementia illness usually occurring in the elderly). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other medical professional during the final illness. You may need to identify a local term for dementia/memory-loss illness. This is generally a condition of severe forgetfulness in older people. If there is a local term for it, ensure it is included in the translated questionnaire and use that local term when probing.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin 'dementia' in parentheses — keep in Tamil script. (BT note: Includes English 'dementia' in parentheses alongside Tamil explanation.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M25. `question / Id10140 / guidance_hint`
- **Item:** `question / Id10140 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was ever diagnosed to have depression by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for depression. This is a condition where the person becomes more withdrawn from the family and community, isolated, less communicative and unhappy. If there is a local term for depression, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">காலமானவருக்கு மனச்சோர்வு (depression - ஒருவர் குடும்பம் மற்றும் சமூகத்திலிருந்து விலகி, தனிமையாக, குறைவாகப் பேசி, மகிழ்ச்சியின்றி இருக்கும் நிலை) இருப்பதாக மருத்துவர் அல்லது வேறு ஏதேனும் சுகாதாரப் பணியாளரால் எப்போதாவது கண்டறியப்பட்டதா என்று கேளுங்கள். இறுதி நோய்வாய்ப்பட்டிருந்த காலத்தில் மருத்துவர், சுகாதாரப் பணியாளர் அல்லது பிற மருத்துவ நிபுணரால் கண்டறியப்பட்ட நோயறிதலைப் பற்றித்தான் நாம் கேட்கிறோம் என்பதை பதிலளிப்பவருக்கு நினைவூட்டுங்கள். மனச்சோர்வுக்கான உள்ளூர் சொல்லை நீங்கள் கண்டறிய வேண்டியிருக்கலாம். இது ஒருவர் குடும்பம் மற்றும் சமூகத்திலிருந்து விலகி, தனிமையாக, குறைவாகப் பேசி, மகிழ்ச்சியின்றி இருக்கும் ஒரு நிலையாகும். மனச்சோர்வுக்கு ஏதேனும் உள்ளூர் சொல் இருந்தால், அது மொழிபெயர்க்கப்பட்ட கேள்வித்தாளில் குறிப்பிடப்பட்டிருப்பதை உறுதிசெய்து, கேட்டுத் தெரிந்துகொள்ள அந்த உள்ளூர் சொல்லைப் பயன்படுத்துங்கள்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Ask whether the deceased was ever diagnosed by a doctor or any other health worker as having depression (depression - a state in which a person withdraws from family and society, stays isolated, speaks little, and is joyless). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other medical professional during the final illness period. You may need to identify a local term for depression. This is a condition in which a person withdraws from family and society, stays isolated, speaks little, and is joyless. If there is any local term for depression, ensure it is included in the translated questionnaire and use that local term to inquire.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இறந்தவருக்கு மனச்சோர்வு (ஒருவர் குடும்பம் மற்றும் சமூகத்திலிருந்து விலகி, தனிமையாக, குறைவாகப் பேசி, மகிழ்ச்சியின்றி இருக்கும் நிலை) இருப்பதாக மருத்துவர் அல்லது வேறு ஏதேனும் சுகாதாரப் பணியாளரால் எப்போதாவது கண்டறியப்பட்டதா என்று கேளுங்கள். இறுதி நோய்வாய்ப்பட்டிருந்த காலத்தில் மருத்துவர், சுகாதாரப் பணியாளர் அல்லது பிற மருத்துவ நிபுணரால் கண்டறியப்பட்ட நோயறிதலைப் பற்றித்தான் நாம் கேட்கிறோம் என்பதைப் பதிலளிப்பவருக்கு நினைவூட்டுங்கள். மனச்சோர்வுக்கான உள்ளூர் சொல்லை நீங்கள் கண்டறிய வேண்டியிருக்கலாம். இது ஒருவர் குடும்பம் மற்றும் சமூகத்திலிருந்து விலகி, தனிமையாக, குறைவாகப் பேசி, மகிழ்ச்சியின்றி இருக்கும் ஒரு நிலையாகும். மனச்சோர்வுக்கு ஏதேனும் உள்ளூர் சொல் இருந்தால், அது மொழிபெயர்க்கப்பட்ட கேள்வித்தாளில் குறிப்பிடப்பட்டிருப்பதை உறுதிசெய்து, கேட்டுத் தெரிந்துகொள்ள அந்த உள்ளூர் சொல்லைப் பயன்படுத்துங்கள்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Ask whether the deceased was ever diagnosed by a doctor or any other health worker with depression (a state where a person withdraws from family and society, stays isolated, speaks little, and is unhappy). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other medical professional during the final illness. You may need to identify a local term for depression. This is a condition in which a person withdraws from family and society, stays isolated, speaks little, and is unhappy. If there is any local term for depression, ensure it is included in the translated questionnaire and use that local term when probing.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin 'depression' in parentheses — keep in Tamil script. (BT note: Includes English 'depression' in parentheses alongside Tamil explanation.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M26. `question / Id10141 / guidance_hint`
- **Item:** `question / Id10141 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was diagnosed to have a stroke by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for stroke. This is a condition where the person suddenly becomes unconscious and/or has paralysis of one side of the body. If there is a local term for stroke, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">காலமானவருக்கு பக்கவாதம் (stroke - ஒருவருக்கு திடீரென மயக்கம் ஏற்படுவது மற்றும்/அல்லது உடலின் ஒரு பக்கம் செயலிழந்து போவது) இருப்பதாக மருத்துவர் அல்லது வேறு ஏதேனும் சுகாதாரப் பணியாளரால் கண்டறியப்பட்டதா என்று கேளுங்கள். இறுதி நோய்வாய்ப்பட்டிருந்த காலத்தில் மருத்துவர், சுகாதாரப் பணியாளர் அல்லது பிற மருத்துவ நிபுணரால் கண்டறியப்பட்ட நோயறிதலைப் பற்றித்தான் நாம் கேட்கிறோம் என்பதை பதிலளிப்பவருக்கு நினைவூட்டுங்கள். பக்கவாதத்திற்கு உள்ளூர் சொல் இருக்கலாம். இது ஒரு நபர் திடீரென நினைவிழந்த நிலைக்குச் செல்வது மற்றும்/அல்லது உடலின் ஒரு பக்கம் செயலிழந்து போகும் ஒரு நிலையாகும். பக்கவாதத்திற்கு ஏதேனும் உள்ளூர் சொல் இருந்தால், அது மொழிபெயர்க்கப்பட்ட கேள்வித்தாளில் குறிப்பிடப்பட்டிருப்பதை உறுதிசெய்து, கேட்டுத் தெரிந்துகொள்ள அந்த உள்ளூர் சொல்லைப் பயன்படுத்துங்கள்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Ask whether the deceased was diagnosed by a doctor or any other health worker as having stroke (stroke - a person suddenly fainting/losing consciousness and/or one side of the body becoming paralysed). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other medical professional during the final illness period. There may be a local term for stroke. This is a condition in which a person suddenly becomes unconscious and/or one side of the body becomes paralysed. If there is any local term for stroke, ensure it is included in the translated questionnaire and use that local term to inquire.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இறந்தவருக்குப் பக்கவாதம் (ஒருவருக்குத் திடீரென மயக்கம் ஏற்படுவது மற்றும்/அல்லது உடலின் ஒரு பக்கம் செயலிழந்து போவது) இருப்பதாக மருத்துவர் அல்லது வேறு ஏதேனும் சுகாதாரப் பணியாளரால் கண்டறியப்பட்டதா என்று கேளுங்கள். இறுதி நோய்வாய்ப்பட்டிருந்த காலத்தில் மருத்துவர், சுகாதாரப் பணியாளர் அல்லது பிற மருத்துவ நிபுணரால் கண்டறியப்பட்ட நோயறிதலைப் பற்றித்தான் நாம் கேட்கிறோம் என்பதைப் பதிலளிப்பவருக்கு நினைவூட்டுங்கள். பக்கவாதத்திற்கு உள்ளூர் சொல் இருக்கலாம். இது ஒரு நபர் திடீரென நினைவிழந்த நிலைக்குச் செல்வது மற்றும்/அல்லது உடலின் ஒரு பக்கம் செயலிழந்து போகும் ஒரு நிலையாகும். பக்கவாதத்திற்கு ஏதேனும் உள்ளூர் சொல் இருந்தால், அது மொழிபெயர்க்கப்பட்ட கேள்வித்தாளில் குறிப்பிடப்பட்டிருப்பதை உறுதிசெய்து, கேட்டுத் தெரிந்துகொள்ள அந்த உள்ளூர் சொல்லைப் பயன்படுத்துங்கள்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Ask whether the deceased was diagnosed by a doctor or any other health worker with stroke (a person suddenly losing consciousness and/or one side of the body becoming paralysed). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other medical professional during the final illness. There may be a local term for stroke. This is a condition where a person suddenly loses consciousness and/or one side of the body becomes paralysed. If there is a local term for stroke, ensure it is included in the translated questionnaire and use that local term when probing.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin 'stroke' in parentheses — keep in Tamil script. (BT note: Includes English 'stroke' in parentheses alongside Tamil explanation.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M27. `question / Id10142 / guidance_hint`
- **Item:** `question / Id10142 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask whether the deceased was ever diagnosed to have sickle cell disease by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for sickle disease. This is a condition where the person has thinning of blood and becomes ill repeatedly and diagnosed by examining the blood. If there is a local term, ensure that it is mentioned in the translated questionnaire and use the local term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">காலமானவருக்கு அரிவாள் செல் இரத்த சோகை நோய் (sickle cell disease - இரத்த சோகை ஏற்பட்டு, அடிக்கடி உடல்நலம் பாதிக்கப்பட்டு, இரத்தப் பரிசோதனை மூலம் கண்டறியப்படும் ஒரு நோய்) இருப்பதாக மருத்துவர் அல்லது வேறு ஏதேனும் சுகாதாரப் பணியாளரால் எப்போதாவது கண்டறியப்பட்டதா என்று கேளுங்கள். இறுதி நோய்வாய்ப்பட்டிருந்த காலத்தில் மருத்துவர், சுகாதாரப் பணியாளர் அல்லது பிற மருத்துவ நிபுணரால் கண்டறியப்பட்ட நோயறிதலைப் பற்றித்தான் நாம் கேட்கிறோம் என்பதை பதிலளிப்பவருக்கு நினைவூட்டுங்கள். அரிவாள் செல் நோய்க்கு உள்ளூர் சொல் இருக்கலாம். இது ஒருவருக்கு இரத்தம் குறைந்து (இரத்த சோகை ஏற்பட்டு), அடிக்கடி உடல்நலம் பாதிக்கப்பட்டு, இரத்தப் பரிசோதனை மூலம் கண்டறியப்படும் ஒரு நிலையாகும். இதற்கு ஏதேனும் உள்ளூர் சொல் இருந்தால், அது மொழிபெயர்க்கப்பட்ட கேள்வித்தாளில் குறிப்பிடப்பட்டிருப்பதை உறுதிசெய்து, கேட்டுத் தெரிந்துகொள்ள அந்த உள்ளூர் சொல்லைப் பயன்படுத்துங்கள்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Ask whether the deceased was ever diagnosed by a doctor or any other health worker as having sickle cell anaemia disease (sickle cell disease - a disease causing anaemia, frequent illness, and diagnosed via a blood test). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other medical professional during the final illness period. There may be a local term for sickle cell disease. This is a condition in which a person has low blood (anaemia), frequently falls ill, and is diagnosed via a blood test. If there is any local term for this, ensure it is included in the translated questionnaire and use that local term to inquire.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இறந்தவருக்கு அரிவாள் செல் இரத்த சோகை நோய் (சிக்கில் செல் நோய் - இரத்த சோகை ஏற்பட்டு, அடிக்கடி உடல்நலம் பாதிக்கப்பட்டு, இரத்தப் பரிசோதனை மூலம் கண்டறியப்படும் பிறவி இரத்தக் குறைபாட்டு நோய்) இருப்பதாக மருத்துவர் அல்லது வேறு ஏதேனும் சுகாதாரப் பணியாளரால் எப்போதாவது கண்டறியப்பட்டதா என்று கேளுங்கள். இறுதி நோய்வாய்ப்பட்டிருந்த காலத்தில் மருத்துவர், சுகாதாரப் பணியாளர் அல்லது பிற மருத்துவ நிபுணரால் கண்டறியப்பட்ட நோயறிதலைப் பற்றித்தான் நாம் கேட்கிறோம் என்பதைப் பதிலளிப்பவருக்கு நினைவூட்டுங்கள். அரிவாள் செல் நோய்க்கு உள்ளூர் சொல் இருக்கலாம். இது ஒருவருக்கு இரத்தம் குறைந்து (இரத்த சோகை ஏற்பட்டு), அடிக்கடி உடல்நலம் பாதிக்கப்பட்டு, இரத்தப் பரிசோதனை மூலம் கண்டறியப்படும் ஒரு நிலையாகும். இதற்கு ஏதேனும் உள்ளூர் சொல் இருந்தால், அது மொழிபெயர்க்கப்பட்ட கேள்வித்தாளில் குறிப்பிடப்பட்டிருப்பதை உறுதிசெய்து, கேட்டுத் தெரிந்துகொள்ள அந்த உள்ளூர் சொல்லைப் பயன்படுத்துங்கள்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Ask whether the deceased was ever diagnosed by a doctor or any other health worker with sickle cell anaemia (sickle cell disease - an inherited blood disorder diagnosed via a blood test where anaemia occurs and health is frequently affected). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other medical professional during the final illness. There may be a local term for sickle cell disease. This is a condition diagnosed by blood test where a person has low blood (anaemia) and falls ill frequently. If there is a local term for it, ensure it is included in the translated questionnaire and use that local term when probing.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin 'sickle cell disease' in parentheses — keep in Tamil script. (BT note: Includes English 'sickle cell disease' in parentheses alongside Tamil explanation.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M28. `question / Id10077 / guidance_hint`
- **Item:** `question / Id10077 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This is an opening question to check whether the death was associated with any injury or accident. If the response is “YES”, proceed with the following questions. These questions are generally straightforward and readily understood, with little potential for error in the response, except in the case of stigma or apprehension of involvement with police or other administration. Neonate: If the answer is "NO", then skip to Id10351. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. Children: If the answer is "NO", then skip to Id10408. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. Adult: If the answer is "NO", then skip to Id10120_unit. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions to Id10079.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இறப்பானது ஏதேனும் காயம் அல்லது விபத்துடன் தொடர்புடையதா என்பதைச் சரிபார்ப்பதற்கான தொடக்கக் கேள்வி இதுவாகும். பதில் “ஆம்” எனில், அடுத்த கேள்விகளுக்குச் செல்லவும். இந்தக் கேள்விகள் பொதுவாக எளிமையானவை மற்றும் எளிதில் புரிந்து கொள்ளக்கூடியவை, சமூக அவமானம் அல்லது காவல்துறை அல்லது பிற நிர்வாக நடவடிக்கைகளில் சிக்கிக் கொள்வோமோ என்ற பயம் தவிர, பதிலில் தவறு ஏற்படுவதற்கான வாய்ப்புகள் மிகக் குறைவு. புதிதாகப் பிறந்த குழந்தை (Neonate): பதில் "இல்லை" எனில், Id10351 கேள்விக்குத் தாவவும். ஆனால், பதில் "தெரியாது/பதிலளிக்க மறுப்பு" (DK/Ref) எனில், நேர்காணல் செய்பவர் மேலும் விசாரித்து அடுத்தடுத்த கேள்விகளைத் தொடர வேண்டும். சிறு குழந்தைகள் (Children): பதில் "இல்லை" எனில், Id10408 கேள்விக்குத் தாவவும். ஆனால், பதில் "தெரியாது/பதிலளிக்க மறுப்பு" (DK/Ref) எனில், நேர்காணல் செய்பவர் மேலும் விசாரித்து அடுத்தடுத்த கேள்விகளைத் தொடர வேண்டும். பெரியவர்கள் (Adult): பதில் "இல்லை" எனில், Id10120_unit கேள்விக்குத் தாவவும். ஆனால், பதில் "தெரியாது/பதிலளிக்க மறுப்பு" (DK/Ref) எனில், நேர்காணல் செய்பவர் மேலும் விசாரித்து Id10079 வரையிலான அடுத்தடுத்த கேள்விகளைத் தொடர வேண்டும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
This is the opening question to check whether the death was associated with any injury or accident. If the answer is 'Yes', proceed to the next questions. These questions are generally simple and easy to understand; apart from social stigma or fear of getting entangled in police or other administrative actions, the chances of error in the answer are very low. Newborn baby (Neonate): If the answer is 'No', skip to question Id10351. However, if the answer is 'Don't know/Refused to answer' (DK/Ref), the interviewer must probe further and continue with the subsequent questions. Young children (Children): If the answer is 'No', skip to question Id10408. However, if the answer is 'Don't know/Refused to answer' (DK/Ref), the interviewer must probe further and continue with the subsequent questions. Adults (Adult): If the answer is 'No', skip to question Id10120_unit. However, if the answer is 'Don't know/Refused to answer' (DK/Ref), the interviewer must probe further and continue with the subsequent questions up to Id10079.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இறப்பானது ஏதேனும் காயம் அல்லது விபத்துடன் தொடர்புடையதா என்பதைச் சரிபார்ப்பதற்கான தொடக்கக் கேள்வி இதுவாகும். பதில் “ஆம்” எனில், அடுத்த கேள்விகளுக்குச் செல்லவும். இந்தக் கேள்விகள் பொதுவாக எளிமையானவை மற்றும் எளிதில் புரிந்து கொள்ளக்கூடியவை; சமூகத் தயக்கம் அல்லது காவல்துறை அல்லது பிற நிர்வாக நடவடிக்கைகளில் சிக்கிக் கொள்வோமோ என்ற பயம் தவிர, பதிலில் தவறு ஏற்படுவதற்கான வாய்ப்புகள் மிகக் குறைவு. புதிதாகப் பிறந்த குழந்தை: பதில் "இல்லை" எனில், Id10351 கேள்விக்குத் தாவவும். ஆனால், பதில் "தெரியாது / பதிலளிக்க மறுத்தார்" எனில், நேர்காணல் செய்பவர் மேலும் விசாரித்து அடுத்தடுத்த கேள்விகளைத் தொடர வேண்டும். குழந்தைகள்: பதில் "இல்லை" எனில், Id10408 கேள்விக்குத் தாவவும். ஆனால், பதில் "தெரியாது / பதிலளிக்க மறுத்தார்" எனில், நேர்காணல் செய்பவர் மேலும் விசாரித்து அடுத்தடுத்த கேள்விகளைத் தொடர வேண்டும். பெரியவர்கள்: பதில் "இல்லை" எனில், Id10120_unit கேள்விக்குத் தாவவும். ஆனால், பதில் "தெரியாது / பதிலளிக்க மறுத்தார்" எனில், நேர்காணல் செய்பவர் மேலும் விசாரித்து Id10079 முதலான அடுத்தடுத்த கேள்விகளைத் தொடர வேண்டும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
This is the opening question to check whether the death was related to any injury or accident. If the answer is 'Yes', proceed to the next questions. These questions are generally simple and easy to understand; apart from social hesitation or fear of getting entangled in police or other administrative action, errors in the response are very unlikely. Newborn: if the answer is 'No', skip to question Id10351. However, if the answer is 'Don't know / Refused to answer', the interviewer must probe further and continue with the subsequent questions. Children: if the answer is 'No', skip to question Id10408. However, if the answer is 'Don't know / Refused to answer', the interviewer must probe further and continue with the subsequent questions. Adults: if the answer is 'No', skip to question Id10120_unit. However, if the answer is 'Don't know / Refused to answer', the interviewer must probe further and continue with the subsequent questions starting from Id10079.
~~~
- **Clinical / Verbal Autopsy Rationale:** Wrong skip-range direction for Adult DK/Ref: 'Id10079 வரையிலான அடுத்தடுத்த கேள்விகளைத் தொடர வேண்டும்' means 'continue questions UP TO Id10079' (stopping at Id10079!), whereas Id10079 is the first injury-type question to continue INTO; also leaves Latin '(Neonate)/(Children)/(Adult)' and '(DK/Ref)'. VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### M29. `question / Id10077_b / guidance_hint`
- **Item:** `question / Id10077_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Establish if the deceased died within 7 days or more of the accident or injury that led to death. This is important as it will determine the length of the VA interview. If within 7 days, then the deceased likely died from the accident or injury and only some maternal questions will be asked in addition to the injury section. If more than 7 days, the full VA interview will be conducted.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இறப்புக்குக் காரணமான விபத்து அல்லது காயம் ஏற்பட்ட 7 நாட்களுக்குள் அல்லது அதற்குப் பிறகு அவர் இறந்தாரா என்பதை உறுதிப்படுத்தவும். இது வாய்மொழி இறப்பு விசாரணை (VA) நேர்காணலின் நேரத்தைத் தீர்மானிக்கும் என்பதால் முக்கியமானது. 7 நாட்களுக்குள் என்றால், அவர் விபத்து அல்லது காயத்தினால் தான் இறந்திருக்க வாய்ப்புள்ளது, எனவே காயம் தொடர்பான பிரிவோடு சேர்த்து தாய்வழி ஆரோக்கியம் சார்ந்த சில கேள்விகள் மட்டுமே கேட்கப்படும். 7 நாட்களுக்கு மேல் என்றால், முழுமையான வாய்மொழி இறப்பு விசாரணை நேர்காணல் நடத்தப்படும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Confirm whether he/she died within 7 days of or after the accident or injury that caused death. This is important because it determines the length/duration of the Verbal Autopsy (VA) interview. If within 7 days, they are likely to have died due to the accident or injury itself, so only a few maternal health-related questions will be asked along with the injury section. If more than 7 days, the full Verbal Autopsy interview will be conducted.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இறப்புக்குக் காரணமான விபத்து அல்லது காயம் ஏற்பட்ட 7 நாட்களுக்குள் அல்லது 7 நாட்களுக்குப் பிறகு அவர் இறந்தாரா என்பதை உறுதிப்படுத்தவும். இது வாய்மொழி மரணப் பரிசோதனை நேர்காணலின் நேரத்தைத் தீர்மானிக்கும் என்பதால் முக்கியமானது. 7 நாட்களுக்குள் என்றால், அவர் விபத்து அல்லது காயத்தினால் தான் இறந்திருக்க வாய்ப்புள்ளது; எனவே காயம் தொடர்பான பிரிவோடு சேர்த்து தாய்வழி நலம் சார்ந்த சில கேள்விகள் மட்டுமே கேட்கப்படும். 7 நாட்களுக்கு மேல் என்றால், முழுமையான வாய்மொழி மரணப் பரிசோதனை நேர்காணல் நடத்தப்படும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Confirm whether they died within 7 days or after 7 days of the accident or injury that caused death. This is important because it determines the length/duration of the verbal autopsy interview. If within 7 days, they are likely to have died due to the accident or injury itself; so only the injury section along with certain maternal health questions will be asked. If more than 7 days, the full verbal autopsy interview will be conducted.
~~~
- **Clinical / Verbal Autopsy Rationale:** Glossary drift: uses 'வாய்மொழி இறப்பு விசாரணை' ('verbal death inquiry/investigation') instead of glossary term 'வாய்மொழி மரணப் பரிசோதனை'. (BT note: Uses 'வாய்மொழி இறப்பு விசாரணை' ('verbal death inquiry') for VA.) VA impact: Replaces legalistic/unnatural calques ('case' as court lawsuit; 'oral death inquiry') with natural Tamil healthcare and verbal autopsy terminology.

### M30. `question / Id10079 / guidance_hint`
- **Item:** `question / Id10079 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Road transport injuries are the most common causes of deaths from injuries in developing countries. You do not need to have been in a vehicle to have suffered a road transport injury, for example for deaths of pedestrians. If the response to Id10079 is "YES", questions Id10082–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10082.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">வளரும் நாடுகளில் காயங்களால் ஏற்படும் மரணங்களுக்கு சாலைப் போக்குவரத்து விபத்துக் காயங்களே மிக முக்கியமான காரணமாகும். சாலைப் போக்குவரத்து விபத்துக் காயத்தால் பாதிக்கப்பட ஒருவர் வாகனத்திற்குள் இருந்திருக்க வேண்டும் என்ற அவசியமில்லை, உதாரணமாக பாதசாரிகள் இறப்பது போல. Id10079 கேள்விக்கான பதில் "ஆம்" எனில், Id10082–Id10097 வரையிலான கேள்விகளைத் தவிர்த்துவிட வேண்டும். பதில் "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" (NO/DK/Ref) எனில், Id10082 கேள்விக்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Road traffic accident injuries are the most important cause of injury-related deaths in developing countries. One need not have been inside a vehicle to suffer a road traffic accident injury, for example when pedestrians die. If the answer to question Id10079 is 'Yes', questions from Id10082–Id10097 must be skipped. If the answer is 'No/Don't know/Refused to answer' (NO/DK/Ref), go to question Id10082.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">வளரும் நாடுகளில் காயங்களால் ஏற்படும் மரணங்களுக்கு சாலைப் போக்குவரத்து விபத்துக் காயங்களே மிக முக்கியமான காரணமாகும். சாலைப் போக்குவரத்து விபத்துக் காயத்தால் பாதிக்கப்பட ஒருவர் வாகனத்திற்குள் இருந்திருக்க வேண்டும் என்ற அவசியமில்லை, உதாரணமாக பாதசாரிகள் இறப்பது போல. Id10079 கேள்விக்கான பதில் "ஆம்" எனில், Id10082–Id10097 வரையிலான கேள்விகளைத் தவிர்த்துவிட வேண்டும். பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" எனில், Id10082 கேள்விக்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Road traffic accident injuries are a major cause of deaths from injuries in developing countries. A person need not have been inside a vehicle to suffer a road traffic accident injury, for example pedestrians dying. If the answer to question Id10079 is 'Yes', questions Id10082–Id10097 must be skipped. If the answer is 'No / Don't know / Refused to answer', go to question Id10082.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains unexpanded Latin '(NO/DK/Ref)' — write in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M31. `question / Id10082 / guidance_hint`
- **Item:** `question / Id10082 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Enquire and record if the death was due to an injury in transport other than on the road. These include fatal injuries involving air (e.g. plane), rail (e.g. train), sea or river (e.g. boat, canoe) transportation. If "YES", record the nature of the accident and the injuries sustained in the free text section of the questionnaire. If the response to Id10082 is "YES", questions Id10083–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10083.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">சாலைப் போக்குவரத்து அல்லாத பிற போக்குவரத்து விபத்துக் காயத்தால் இந்த இறப்பு ஏற்பட்டதா என்று விசாரித்துப் பதிவு செய்யவும். இதில் வான்வழி (உதாரணமாக விமானம்), இரயில்வே (உதாரணமாக இரயில்), கடல் அல்லது ஆறு (உதாரணமாக படகு, தோணி) போன்ற போக்குவரத்துகளில் ஏற்படும் உயிருக்கு ஆபத்தான காயங்கள் அடங்கும். பதில் "ஆம்" எனில், விபத்தின் தன்மை மற்றும் ஏற்பட்ட காயங்களை கேள்வித்தாளின் காலிப் பகுதியில் (free text section) பதிவு செய்யவும். Id10082 கேள்விக்கான பதில் "ஆம்" எனில், Id10083–Id10097 வரையிலான கேள்விகளைத் தவிர்த்துவிட வேண்டும். பதில் "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" (NO/DK/Ref) எனில், Id10083 கேள்விக்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Inquire and record whether this death occurred due to another transport accident injury other than road traffic. This includes life-threatening/fatal injuries occurring in transport modes such as air (e.g., airplane), railway (e.g., train), sea or river (e.g., boat, canoe). If the answer is 'Yes', record the nature of the accident and the injuries sustained in the blank/free text section (free text section) of the questionnaire. If the answer to question Id10082 is 'Yes', questions from Id10083–Id10097 must be skipped. If the answer is 'No/Don't know/Refused to answer' (NO/DK/Ref), go to question Id10083.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">சாலைப் போக்குவரத்து அல்லாத பிற போக்குவரத்து விபத்துக் காயத்தால் இந்த இறப்பு ஏற்பட்டதா என்று விசாரித்துப் பதிவு செய்யவும். இதில் வான்வழி (உதாரணமாக விமானம்), இரயில்வே (உதாரணமாக இரயில்), கடல் அல்லது ஆறு (உதாரணமாக படகு, தோணி) போன்ற போக்குவரத்துகளில் ஏற்படும் உயிருக்கு ஆபத்தான காயங்கள் அடங்கும். பதில் "ஆம்" எனில், விபத்தின் தன்மை மற்றும் ஏற்பட்ட காயங்களைக் கேள்வித்தாளின் விவரிப்புப் பகுதியில் பதிவு செய்யவும். Id10082 கேள்விக்கான பதில் "ஆம்" எனில், Id10083–Id10097 வரையிலான கேள்விகளைத் தவிர்த்துவிட வேண்டும். பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" எனில், Id10083 கேள்விக்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Inquire and record whether this death was caused by a transport accident injury other than road traffic. This includes life-threatening injuries in air (e.g., airplane), railway (e.g., train), or sea or river (e.g., boat, canoe) transport. If the answer is 'Yes', record the nature of the accident and injuries sustained in the narrative section of the questionnaire. If the answer to question Id10082 is 'Yes', questions Id10083–Id10097 must be skipped. If the answer is 'No / Don't know / Refused to answer', go to question Id10083.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(free text section)' and '(NO/DK/Ref)', and translates narrative section as 'காலிப் பகுதியில்' ('blank section') instead of glossary term 'விவரிப்புப் பகுதியில்'. (BT note: Includes English '(free text section)' in parentheses.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M32. `question / Id10083 / guidance_hint`
- **Item:** `question / Id10083 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">If the response is "YES", then record the body parts that were injured in the narrative section of the questionnaire. This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.If the response to Id10083 is "YES", questions Id10084–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10084.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">பதில் "ஆம்" எனில், காயமடைந்த உடற்பாகங்களைக் கேள்வித்தாளின் விவரிப்புப் பகுதியில் பதிவு செய்யவும். விபத்துகள் மற்றும் அது விபத்தா அல்லது திட்டமிட்ட வன்முறையா என்று தெரியாத வழக்குகளும் இதில் அடங்கும். Id10083-க்கான பதில் "ஆம்" எனில், Id10084–Id10097 ஆகிய கேள்விகளைத் தவிர்க்க வேண்டும். பதில் "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" எனில், Id10084-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
If the answer is 'Yes', record the injured body parts in the narrative section of the questionnaire. This includes accidents as well as cases where it is unknown whether it was an accident or intentional violence. If the answer to Id10083 is 'Yes', questions Id10084–Id10097 must be skipped. If the answer is 'No/Don't know/Refused to answer', go to Id10084.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">பதில் "ஆம்" எனில், காயமடைந்த உடற்பாகங்களைக் கேள்வித்தாளின் விவரிப்புப் பகுதியில் பதிவு செய்யவும். விபத்துகள் மற்றும் அது விபத்தா அல்லது திட்டமிட்ட வன்முறையா என்று தெரியாத நிகழ்வுகளும் இதில் அடங்கும். Id10083-க்கான பதில் "ஆம்" எனில், Id10084–Id10097 ஆகிய கேள்விகளைத் தவிர்க்க வேண்டும். பதில் "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" எனில், Id10084-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
If the answer is 'Yes', record the injured body parts in the narrative section of the questionnaire. This includes accidents as well as events where it is unknown whether it was an accident or intentional violence. If the answer to Id10083 is 'Yes', questions Id10084–Id10097 must be skipped. If the answer is 'No/Don't know/Refused to answer', go to Id10084.
~~~
- **Clinical / Verbal Autopsy Rationale:** Glossary violation: translates VA 'cases' as 'வழக்குகளும்' ('court lawsuits / police cases', explicitly rejected in glossary-ta.md) instead of 'நிகழ்வுகளும்'. (BT note: Uses 'வழக்குகளும்' ('cases/lawsuits') for VA cases.) VA impact: Replaces legalistic/unnatural calques ('case' as court lawsuit; 'oral death inquiry') with natural Tamil healthcare and verbal autopsy terminology.

### M33. `question / Id10084 / guidance_hint`
- **Item:** `question / Id10084 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">If the death was due to poisoning from pesticides, kerosene, or any other chemicals, record "YES" here, and note the nature of the poison in the narrative section. This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence. Poisoning from snakebite or animal sting etc. is not to be included here. If the response to Id10084 is "YES", questions Id10085–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10085.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">பூச்சிக்கொல்லி மருந்து, மண்ணெண்ணெய் அல்லது வேறு ஏதேனும் இரசாயனங்கள் மூலம் விஷம் ஏறியதால் இறப்பு ஏற்பட்டிருந்தால், இங்கே "ஆம்" என்று பதிவு செய்து, விஷத்தின் தன்மையைக் கேள்வித்தாளின் விவரிப்புப் பகுதியில் குறிப்பிடவும். விபத்துகள் மற்றும் அது விபத்தா அல்லது திட்டமிட்ட வன்முறையா என்று தெரியாத வழக்குகளும் இதில் அடங்கும். பாம்புக்கடி அல்லது பூச்சி/விலங்கு கடிப்பதால் ஏற்படும் விஷம் இதில் சேர்க்கப்படக்கூடாது. Id10084-க்கான பதில் "ஆம்" எனில், Id10085–Id10097 ஆகிய கேள்விகளைத் தவிர்க்க வேண்டும். பதில் "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" எனில், Id10085-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
If the death occurred due to poisoning via pesticide, kerosene, or any other chemicals, record 'Yes' here and mention the nature of the poison in the narrative section of the questionnaire. This includes accidents as well as cases where it is unknown whether it was an accident or intentional violence. Venom/poisoning caused by snakebite or insect/animal bite must not be included here. If the answer to Id10084 is 'Yes', questions Id10085–Id10097 must be skipped. If the answer is 'No/Don't know/Refused to answer', go to Id10085.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">பூச்சிக்கொல்லி மருந்து, மண்ணெண்ணெய் அல்லது வேறு ஏதேனும் இரசாயனங்கள் மூலம் விஷம் ஏறியதால் இறப்பு ஏற்பட்டிருந்தால், இங்கே "ஆம்" என்று பதிவு செய்து, விஷத்தின் தன்மையைக் கேள்வித்தாளின் விவரிப்புப் பகுதியில் குறிப்பிடவும். விபத்துகள் மற்றும் அது விபத்தா அல்லது திட்டமிட்ட வன்முறையா என்று தெரியாத நிகழ்வுகளும் இதில் அடங்கும். பாம்புக்கடி அல்லது பூச்சி/விலங்கு கடிப்பதால் ஏற்படும் விஷம் இதில் சேர்க்கப்படக்கூடாது. Id10084-க்கான பதில் "ஆம்" எனில், Id10085–Id10097 ஆகிய கேள்விகளைத் தவிர்க்க வேண்டும். பதில் "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" எனில், Id10085-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
If death occurred due to poisoning by pesticide, kerosene, or any other chemicals, record 'Yes' here and note the nature of the poison in the narrative section of the questionnaire. This includes accidents as well as events where it is unknown whether it was an accident or intentional violence. Poisoning/venom from snakebite or insect/animal bite should not be included here. If the answer to Id10084 is 'Yes', questions Id10085–Id10097 must be skipped. If the answer is 'No/Don't know/Refused to answer', go to Id10085.
~~~
- **Clinical / Verbal Autopsy Rationale:** Glossary violation: uses 'வழக்குகளும்' ('lawsuits/police cases') instead of 'நிகழ்வுகளும்'. (BT note: Uses 'வழக்குகளும்' ('cases/lawsuits').) VA impact: Replaces legalistic/unnatural calques ('case' as court lawsuit; 'oral death inquiry') with natural Tamil healthcare and verbal autopsy terminology.

### M34. `question / Id10085 / guidance_hint`
- **Item:** `question / Id10085 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">If the response is "YES", record the location where the drowning occurred –river/lake/sea/swimming pool – in the narrative section of the questionnaire. This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.If the response to Id10085 is "YES", questions Id10086–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10086.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">பதில் "ஆம்" எனில், நீரில் மூழ்கிய இடத்தை – ஆறு/ஏரி/கடல்/நீச்சல் குளம் – கேள்வித்தாளின் விவரிப்புப் பகுதியில் பதிவு செய்யவும். விபத்துகள் மற்றும் அது விபத்தா அல்லது திட்டமிட்ட வன்முறையா என்று தெரியாத வழக்குகளும் இதில் அடங்கும். Id10085-க்கான பதில் "ஆம்" எனில், Id10086–Id10097 ஆகிய கேள்விகளைத் தவிர்க்க வேண்டும். பதில் "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" எனில், Id10086-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
If the answer is 'Yes', record the place of drowning – river/lake/sea/swimming pool – in the narrative section of the questionnaire. This includes accidents as well as cases where it is unknown whether it was an accident or intentional violence. If the answer to Id10085 is 'Yes', questions Id10086–Id10097 must be skipped. If the answer is 'No/Don't know/Refused to answer', go to Id10086.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">பதில் "ஆம்" எனில், நீரில் மூழ்கிய இடத்தை – ஆறு/ஏரி/கடல்/நீச்சல் குளம் – கேள்வித்தாளின் விவரிப்புப் பகுதியில் பதிவு செய்யவும். விபத்துகள் மற்றும் அது விபத்தா அல்லது திட்டமிட்ட வன்முறையா என்று தெரியாத நிகழ்வுகளும் இதில் அடங்கும். Id10085-க்கான பதில் "ஆம்" எனில், Id10086–Id10097 ஆகிய கேள்விகளைத் தவிர்க்க வேண்டும். பதில் "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" எனில், Id10086-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
If the answer is 'Yes', record the place of drowning – river/lake/sea/swimming pool – in the narrative section of the questionnaire. This includes accidents as well as events where it is unknown whether it was an accident or intentional violence. If the answer to Id10085 is 'Yes', questions Id10086–Id10097 must be skipped. If the answer is 'No/Don't know/Refused to answer', go to Id10086.
~~~
- **Clinical / Verbal Autopsy Rationale:** Glossary violation: uses 'வழக்குகளும்' ('lawsuits/police cases') instead of 'நிகழ்வுகளும்'. (BT note: Uses 'வழக்குகளும்' ('cases/lawsuits').) VA impact: Replaces legalistic/unnatural calques ('case' as court lawsuit; 'oral death inquiry') with natural Tamil healthcare and verbal autopsy terminology.

### M35. `question / Id10086 / guidance_hint`
- **Item:** `question / Id10086 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record "YES", if the injury was due to snake bite or any other poisonous insect. This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence. If "YES", skip to Id10088.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">பாம்புக்கடி அல்லது வேறு ஏதேனும் விஷப்பூச்சி கடித்ததால் காயம் ஏற்பட்டிருந்தால், "ஆம்" என்று பதிவு செய்யவும். விபத்துகள் மற்றும் அது விபத்தா அல்லது திட்டமிட்ட வன்முறையா என்று தெரியாத வழக்குகளும் இதில் அடங்கும். "ஆம்" எனில், Id10088-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
If the injury occurred due to a snakebite or bite of any other venomous insect/creature, record 'Yes'. This includes accidents as well as cases where it is unknown whether it was an accident or intentional violence. If 'Yes', go to Id10088.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">பாம்புக்கடி அல்லது வேறு ஏதேனும் விஷப்பூச்சி கடித்ததால் காயம் ஏற்பட்டிருந்தால், "ஆம்" என்று பதிவு செய்யவும். விபத்துகள் மற்றும் அது விபத்தா அல்லது திட்டமிட்ட வன்முறையா என்று தெரியாத நிகழ்வுகளும் இதில் அடங்கும். "ஆம்" எனில், Id10088-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
If the injury occurred due to snakebite or bite of any other venomous insect/creature, record 'Yes'. This includes accidents as well as events where it is unknown whether it was an accident or intentional violence. If 'Yes', go to Id10088.
~~~
- **Clinical / Verbal Autopsy Rationale:** Glossary violation: uses 'வழக்குகளும்' ('lawsuits/police cases') instead of 'நிகழ்வுகளும்'. (BT note: Uses 'வழக்குகளும்' ('cases/lawsuits'). Note 'விஷப்பூச்சி' literally 'venomous insect/creature' (check whether English says venomous animal or insect).) VA impact: Replaces legalistic/unnatural calques ('case' as court lawsuit; 'oral death inquiry') with natural Tamil healthcare and verbal autopsy terminology.

### M36. `question / Id10096 / guidance_hint`
- **Item:** `question / Id10096 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">If the death was due to electric shock, record "YES" here. This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence. If the response to Id10096 is "YES", questions Id10094–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10094.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">மின்சாரம் தாக்கியதால் இறப்பு ஏற்பட்டிருந்தால், இங்கே "ஆம்" என்று பதிவு செய்யவும். விபத்துகள் மற்றும் அது விபத்தா அல்லது திட்டமிட்ட வன்முறையா என்று தெரியாத வழக்குகளும் இதில் அடங்கும். Id10096-க்கான பதில் "ஆம்" எனில், Id10094–Id10097 ஆகிய கேள்விகளைத் தவிர்க்க வேண்டும். பதில் "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" எனில், Id10094-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
If death occurred due to electric shock/electrocution, record 'Yes' here. This includes accidents as well as cases where it is unknown whether it was an accident or intentional violence. If the answer to Id10096 is 'Yes', questions Id10094–Id10097 must be skipped. If the answer is 'No/Don't know/Refused to answer', go to Id10094.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">மின்சாரம் தாக்கியதால் இறப்பு ஏற்பட்டிருந்தால், இங்கே "ஆம்" என்று பதிவு செய்யவும். விபத்துகள் மற்றும் அது விபத்தா அல்லது திட்டமிட்ட வன்முறையா என்று தெரியாத நிகழ்வுகளும் இதில் அடங்கும். Id10096-க்கான பதில் "ஆம்" எனில், Id10094–Id10097 ஆகிய கேள்விகளைத் தவிர்க்க வேண்டும். பதில் "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" எனில், Id10094-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
If death occurred due to electric shock/electrocution, record 'Yes' here. This includes accidents as well as events where it is unknown whether it was an accident or intentional violence. If the answer to Id10096 is 'Yes', questions Id10094–Id10097 must be skipped. If the answer is 'No/Don't know/Refused to answer', go to Id10094.
~~~
- **Clinical / Verbal Autopsy Rationale:** Glossary violation: uses 'வழக்குகளும்' ('lawsuits/police cases') instead of 'நிகழ்வுகளும்'. (BT note: Uses 'வழக்குகளும்' ('cases/lawsuits').) VA impact: Replaces legalistic/unnatural calques ('case' as court lawsuit; 'oral death inquiry') with natural Tamil healthcare and verbal autopsy terminology.

### M37. `question / Id10147 / guidance_hint`
- **Item:** `question / Id10147 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Fever is a term used when the body feels abnormally warm or hot to touch, and/or when a thermometer records an abnormally high temperature. Fever is a common symptom of infections, and is often present in combination with other symptoms. Fever is a subtle sign in newborn infants, and may not be noticed by the mother or relatives. Most communities / languages have a local term for fever, which should be included in the local language translated version of the questionnaire.If the response is "NO/DK/Ref", skip to Id10153.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">தொடுவதற்கு உடல் வழக்கத்திற்கு மாறாக வெதுவெதுப்பாக அல்லது சூடாக இருக்கும்போது, மற்றும்/அல்லது வெப்பமானி (தெர்மாமீட்டர்) வழக்கத்திற்கு மாறான அதிக வெப்பநிலையைக் காட்டும்போது 'காய்ச்சல்' என்ற சொல் பயன்படுத்தப்படுகிறது. காய்ச்சல் என்பது கிருமித் தொற்றுகளின் பொதுவான அறிகுறியாகும், மேலும் இது பெரும்பாலும் பிற அறிகுறிகளுடன் சேர்ந்தே காணப்படும். பிறந்த குழந்தைகளிடம் காய்ச்சல் என்பது எளிதில் கண்டறிய முடியாத ஒரு லேசான அறிகுறியாக இருக்கலாம், இதனால் தாய் அல்லது உறவினர்கள் அதை கவனிக்காமல் போகலாம். பெரும்பாலான சமூகங்களில்/மொழிகளில் காய்ச்சலுக்கு உள்ளூர் வழக்குச் சொல் இருக்கும், அது கேள்வித்தாளின் உள்ளூர் மொழிபெயர்ப்பில் சேர்க்கப்பட வேண்டும். பதில் "NO/DK/Ref" ஆக இருந்தால், Id10153-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
The word 'fever' is used when the body feels unusually warm or hot to the touch, and/or when a thermometer shows an abnormally high temperature. Fever is a common symptom of infections, and it is often seen together with other symptoms. In newborn babies, fever may be a subtle sign that is not easily detected, so the mother or relatives might overlook it. Most communities/languages have a local colloquial term for fever, which should be included in the local translation of the questionnaire. If the answer is 'NO/DK/Ref', go to Id10153.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">தொடுவதற்கு உடல் வழக்கத்திற்கு மாறாக வெதுவெதுப்பாக அல்லது சூடாக இருக்கும்போது, மற்றும்/அல்லது வெப்பமானி (தெர்மாமீட்டர்) வழக்கத்திற்கு மாறான அதிக வெப்பநிலையைக் காட்டும்போது 'காய்ச்சல்' என்ற சொல் பயன்படுத்தப்படுகிறது. காய்ச்சல் என்பது கிருமித் தொற்றுகளின் பொதுவான அறிகுறியாகும், மேலும் இது பெரும்பாலும் பிற அறிகுறிகளுடன் சேர்ந்தே காணப்படும். பிறந்த குழந்தைகளிடம் காய்ச்சல் என்பது எளிதில் கண்டறிய முடியாத ஒரு லேசான அறிகுறியாக இருக்கலாம், இதனால் தாய் அல்லது உறவினர்கள் அதை கவனிக்காமல் போகலாம். பெரும்பாலான சமூகங்களில்/மொழிகளில் காய்ச்சலுக்கு உள்ளூர் வழக்குச் சொல் இருக்கும், அது கேள்வித்தாளின் உள்ளூர் மொழிபெயர்ப்பில் சேர்க்கப்பட வேண்டும். பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" ஆக இருந்தால், Id10153-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
The term 'fever' is used when the body feels unusually warm or hot to the touch, and/or when a thermometer shows an unusually high temperature. Fever is a common symptom of infections and is often seen along with other symptoms. In newborns, fever may be a subtle symptom not easily detected, so the mother or relatives might miss it. Most communities/languages have a local colloquial term for fever, which should be included in the local translation of the questionnaire. If the answer is 'No / Don't know / Refused to answer', go to Id10153.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated English 'NO/DK/Ref' ('பதில் "NO/DK/Ref" ஆக இருந்தால்') without Tamil words — expand to 'இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்' per owner rule #18! (BT note: Retains 'NO/DK/Ref' in English without Tamil translation in the skip sentence.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M38. `question / Id10153 / guidance_hint`
- **Item:** `question / Id10153 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Cough is a common symptom and very important sign of infections and other conditions of the respiratory system. Respiratory conditions such as pneumonia are sometimes present during terminal stages of other illnesses especially in the elderly, hence a positive response to this question can be found. Ask this question with care and double check a negative response, as this will lead to a skip of all other questions on cough. If there is a positive response for cough, care should be taken in following up closely with the subsequent questions characterising the cough.for Nenonates:this is asked because cough can be a sign of a lung infection or other health problem related to the throat or chest. Although cough may not be a prominent sign of disease in newborn infants, it can be recalled by the mother, and is a useful diagnostic sign.  If "NO/DK/Ref", skip to Id10159.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இருமல் என்பது ஒரு பொதுவான அறிகுறியாகும், மேலும் இது கிருமித் தொற்றுகள் மற்றும் சுவாசப் பாதை சார்ந்த பிற பாதிப்புகளின் மிக முக்கியமான அறிகுறியாகும். குறிப்பாக முதியவர்களுக்கு, மற்ற நோய்களின் இறுதி நிலைகளில் நிமோனியா [நுரையீரலில் சளி தேங்கி ஏற்படும் தீவிர காய்ச்சல் மற்றும் மூச்சுத்திணறல் பாதிப்பு] போன்ற சுவாசப் பாதிப்புகள் ஏற்படலாம், எனவே இந்தக் கேள்விக்கு 'ஆம்' என்ற பதில் கிடைக்க வாய்ப்புள்ளது. இந்தக் கேள்வியைக் கவனமாகக் கேட்கவும், 'இல்லை' என்று பதில் கூறினால் அதை மீண்டும் ஒருமுறை உறுதிப்படுத்திக் கொள்ளவும், ஏனெனில் 'இல்லை' என்று கூறினால் இருமல் பற்றிய மற்ற அனைத்துக் கேள்விகளும் தவிர்க்கப்படும். இருமல் இருந்ததாகப் பதில் அளித்தால், இருமலின் தன்மையை விவரிக்கும் அடுத்தடுத்த கேள்விகளைத் தொடர்ந்து கவனமாகக் கேட்க வேண்டும். பிறந்த குழந்தைகளைப் பொறுத்தவரை: நுரையீரல் தொற்று அல்லது தொண்டை அல்லது நெஞ்சு தொடர்பான பிற உடல்நலப் பிரச்சினைகளின் அறிகுறியாக இருமல் இருக்கக்கூடும் என்பதால் இது கேட்கப்படுகிறது. பிறந்த குழந்தைகளிடம் இருமல் என்பது நோய்க்கான ஒரு முக்கிய அறிகுறியாகத் தெரியாவிட்டாலும், தாயால் அதை நினைவுகூர முடியும், மேலும் இது நோயைக் கண்டறிய உதவும் ஒரு பயனுள்ள அறிகுறியாகும். ஒருவேளை பதில் "NO/DK/Ref" எனில், Id10159 கேள்விக்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Cough is a common symptom, and it is a very important symptom of infections and other conditions of the respiratory tract. Especially in older adults, respiratory conditions such as pneumonia [severe fever and breathlessness caused by phlegm accumulation in the lungs] may occur in the final stages of other illnesses, so a 'Yes' answer is likely for this question. Ask this question carefully, and if they answer 'No', confirm it once again, because answering 'No' will skip all other questions about cough. If they answer that cough was present, the subsequent questions describing the nature of the cough must be asked carefully in sequence. Regarding newborn babies: this is asked because cough could be a sign of lung infection or other health problems related to the throat or chest. Even if cough does not appear to be a prominent sign of illness in newborn babies, the mother can recall it, and it is a useful sign to help identify the disease. If the answer is 'NO/DK/Ref', go to question Id10159.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இருமல் என்பது ஒரு பொதுவான அறிகுறியாகும், மேலும் இது கிருமித் தொற்றுகள் மற்றும் சுவாசப் பாதை சார்ந்த பிற பாதிப்புகளின் மிக முக்கியமான அறிகுறியாகும். குறிப்பாக முதியவர்களுக்கு, மற்ற நோய்களின் இறுதி நிலைகளில் நிமோனியா [நுரையீரலில் சளி தேங்கி ஏற்படும் தீவிர காய்ச்சல் மற்றும் மூச்சுத்திணறல் பாதிப்பு] போன்ற சுவாசப் பாதிப்புகள் ஏற்படலாம், எனவே இந்தக் கேள்விக்கு 'ஆம்' என்ற பதில் கிடைக்க வாய்ப்புள்ளது. இந்தக் கேள்வியைக் கவனமாகக் கேட்கவும், 'இல்லை' என்று பதில் கூறினால் அதை மீண்டும் ஒருமுறை உறுதிப்படுத்திக் கொள்ளவும், ஏனெனில் 'இல்லை' என்று கூறினால் இருமல் பற்றிய மற்ற அனைத்துக் கேள்விகளும் தவிர்க்கப்படும். இருமல் இருந்ததாகப் பதில் அளித்தால், இருமலின் தன்மையை விவரிக்கும் அடுத்தடுத்த கேள்விகளைத் தொடர்ந்து கவனமாகக் கேட்க வேண்டும். பிறந்த குழந்தைகளைப் பொறுத்தவரை: நுரையீரல் தொற்று அல்லது தொண்டை அல்லது நெஞ்சு தொடர்பான பிற உடல்நலப் பிரச்சினைகளின் அறிகுறியாக இருமல் இருக்கக்கூடும் என்பதால் இது கேட்கப்படுகிறது. பிறந்த குழந்தைகளிடம் இருமல் என்பது நோய்க்கான ஒரு முக்கிய அறிகுறியாகத் தெரியாவிட்டாலும், தாயால் அதை நினைவுகூர முடியும், மேலும் இது நோயைக் கண்டறிய உதவும் ஒரு பயனுள்ள அறிகுறியாகும். ஒருவேளை பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" எனில், Id10159 கேள்விக்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Cough is a common symptom and is a very important sign of infections and other conditions of the respiratory tract. Especially in the elderly, respiratory conditions such as pneumonia [severe fever and breathing difficulty caused by phlegm accumulation in the lungs] may occur in the final stages of other illnesses, so a 'Yes' answer is likely for this question. Ask this question carefully, and if they answer 'No', confirm once more, because saying 'No' skips all other questions about cough. If cough is reported, continue asking the subsequent questions describing the nature of the cough carefully. For newborns: this is asked because cough may be a sign of lung infection or other throat or chest health problems. Even if cough in newborns may not appear as a major sign of illness, the mother can recall it and it is a useful diagnostic sign. If the answer is 'No / Don't know / Refused to answer', go to question Id10159.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated English 'NO/DK/Ref' without Tamil words — expand to 'இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்' per owner rule #18! (BT note: Retains 'NO/DK/Ref' in English.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M39. `question / Id10159 / guidance_hint`
- **Item:** `question / Id10159 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Breathing difficulties are an important feature that aid identification of the cause of death, and can be observed in the form of abnormally noisy breathing, as if created by some sort of obstruction in the airways (windpipe).Breathlessness is defined as taking deep breaths, or having a feeling of or observed to be making an excessive or extra effort to breathe. A short period of breathlessness can occur in association with pneumonia as part of the terminal illness in neonates.If the deceased was reported to have difficulty breathing and/or breathlessness, record “Yes”. If the response is "NO/DK/Ref", skip to Id10166.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">மூச்சு விடுவதில் ஏற்படும் சிரமங்கள் இறப்பிற்கான காரணத்தைக் கண்டறிய உதவும் ஒரு முக்கியமான அறிகுறியாகும். மூச்சுக்குழாயில் ஏதோ அடைப்பு இருப்பது போல, வழக்கத்திற்கு மாறான சத்தத்துடன் மூச்சு விடுவதை வைத்து இதை கவனிக்கலாம். மூச்சுத் திணறல் என்பது ஆழமாக மூச்சு விடுவது அல்லது மூச்சு விடுவதற்கு அதிக சிரமப்படுவது அல்லது சிரமப்படுவது போல் தோன்றுவது என வரையறுக்கப்படுகிறது. பிறந்த குழந்தைகளுக்கு ஏற்படும் இறுதி நேர நோயின் ஒரு பகுதியாக, நிமோனியாவுடன் (நுரையீரல் சளி காய்ச்சல்) சேர்ந்து குறுகிய கால மூச்சுத் திணறல் ஏற்படலாம். காலமானவருக்கு மூச்சு விடுவதில் சிரமம் மற்றும்/அல்லது மூச்சுத் திணறல் இருந்ததாகக் கூறப்பட்டால், “ஆம்” எனப் பதிவு செய்யவும். பதில் "NO/DK/Ref" ஆக இருந்தால், Id10166-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Breathing difficulties are an important sign helping to identify the cause of death. This can be noticed by breathing with an unusual sound, as though there is some blockage in the airway. Breathlessness (shortness of breath) is defined as breathing deeply or struggling hard to breathe or appearing to struggle. As part of the terminal illness occurring in newborn babies, short-term breathlessness may occur together with pneumonia (lung phlegm fever). If the deceased is reported to have had difficulty breathing and/or breathlessness, record 'Yes'. If the answer is 'NO/DK/Ref', go to Id10166.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">மூச்சு விடுவதில் ஏற்படும் சிரமங்கள் இறப்பிற்கான காரணத்தைக் கண்டறிய உதவும் ஒரு முக்கியமான அறிகுறியாகும். மூச்சுக்குழாயில் ஏதோ அடைப்பு இருப்பது போல, வழக்கத்திற்கு மாறான சத்தத்துடன் மூச்சு விடுவதை வைத்து இதை கவனிக்கலாம். மூச்சுத் திணறல் என்பது ஆழமாக மூச்சு விடுவது அல்லது மூச்சு விடுவதற்கு அதிக சிரமப்படுவது அல்லது சிரமப்படுவது போல் தோன்றுவது என வரையறுக்கப்படுகிறது. பிறந்த குழந்தைகளுக்கு ஏற்படும் இறுதி நேர நோயின் ஒரு பகுதியாக, நிமோனியாவுடன் (நுரையீரல் சளி காய்ச்சல்) சேர்ந்து குறுகிய கால மூச்சுத் திணறல் ஏற்படலாம். காலமானவருக்கு மூச்சு விடுவதில் சிரமம் மற்றும்/அல்லது மூச்சுத் திணறல் இருந்ததாகக் கூறப்பட்டால், “ஆம்” எனப் பதிவு செய்யவும். பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" ஆக இருந்தால், Id10166-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Difficulty in breathing is an important symptom helping identify the cause of death. It may be noticed by breathing with an unusual sound, as if there is an obstruction in the airway. Breathlessness is defined as breathing deeply or struggling hard to breathe or appearing to struggle. As part of the terminal illness in newborns, short-term breathlessness may occur along with pneumonia (lung phlegm fever). If the deceased is reported to have had difficulty breathing and/or breathlessness, record 'Yes'. If the answer is 'No / Don't know / Refused to answer', go to Id10166.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated English 'NO/DK/Ref' without Tamil words — expand to 'இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்' per owner rule #18! (BT note: Retains 'NO/DK/Ref' in English.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M40. `question / Id10171 / guidance_hint`
- **Item:** `question / Id10171 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">In advanced stages of heart failure, or COPD, breathlessness even occurs when lying flat, and often interferes with sleep. In many instances, the person sleeps in a propped up position with several pillows to support the back and neck. Ask whether the deceased was breathless while lying flat during the final illness, and record the response.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இதயச் செயலிழப்பு (இதயம் பலவீனமடைதல்) அல்லது சிஓபிடி (COPD - நீண்டகால நுரையீரல் அடைப்பு நோய்) ஆகியவற்றின் தீவிர நிலைகளில், மல்லாந்து படுக்கும் போது கூட மூச்சுத் திணறல் ஏற்படும், மேலும் இது பெரும்பாலும் தூக்கத்தைக் கெடுக்கும். பல சந்தர்ப்பங்களில், அந்த நபர் முதுகு மற்றும் கழுத்திற்கு முட்டுக் கொடுக்க பல தலையணைகளை வைத்து, சாய்ந்த நிலையில் தூங்குவார். இறுதி நோயின் போது காலமானவர் மல்லாந்து படுத்திருந்தபோது மூச்சுத் திணறல் ஏற்பட்டதா என்று கேட்டு, பதிலைப் பதிவு செய்யவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
In severe stages of heart failure (weakening of the heart) or COPD (COPD - chronic obstructive lung disease), breathlessness occurs even when lying flat on the back, and this often disturbs sleep. In many cases, the person sleeps in a reclined/propped-up position using multiple pillows to support the back and neck. Ask whether breathlessness occurred when the deceased lay flat on their back during the final illness, and record the answer.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இதயச் செயலிழப்பு (இதயம் பலவீனமடைதல்) அல்லது நாள்பட்ட நுரையீரல் அடைப்பு நோய் (ஆஸ்துமா / இளைப்பு போன்ற நீண்டகால மூச்சுத்திணறல் நோய்) ஆகியவற்றின் தீவிர நிலைகளில், மல்லாந்து படுக்கும் போது கூட மூச்சுத் திணறல் ஏற்படும்; மேலும் இது பெரும்பாலும் தூக்கத்தைக் கெடுக்கும். பல சந்தர்ப்பங்களில், அந்த நபர் முதுகு மற்றும் கழுத்திற்கு முட்டுக் கொடுக்கப் பல தலையணைகளை வைத்து, சாய்ந்த நிலையில் தூங்குவார். இறுதி நோயின் போது இறந்தவர் மல்லாந்து படுத்திருந்தபோது மூச்சுத் திணறல் ஏற்பட்டதா என்று கேட்டு, பதிலைப் பதிவு செய்யவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
In severe stages of heart failure (weakening of the heart) or chronic obstructive lung disease (long-term breathlessness illness like asthma/wheezing), breathlessness occurs even when lying flat on one's back, and often disturbs sleep. In many cases, the person sleeps in a propped-up/inclined position using several pillows to support the back and neck. Ask whether the deceased had breathlessness when lying flat on their back during the final illness and record the answer.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(COPD - ...)' — keep in Tamil script per owner rule #18. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M41. `question / Id10166 / guidance_hint`
- **Item:** `question / Id10166 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Fast breathing usually accompanies fever, and is one of the signs of pneumonia in neonates and children. This is a subtle sign, and may not be noticed to be independent of breathlessness or noisy breathing. This is usually a subjective observation of the respondent, so record the response as told, without further probing. Neonates and children if the response is "NO/DK/Ref", skip to Id10172. For ADULTS ONLY - if "NO/DK/Ref" skips to Id10173_a</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">வேகமாக மூச்சு விடுவது பொதுவாக காய்ச்சலுடன் சேர்ந்து வரும், மேலும் இது பிறந்த குழந்தைகள் மற்றும் சிறு பிள்ளைகளுக்கு ஏற்படும் நிமோனியாவின் (நுரையீரல் சளி காய்ச்சல்) அறிகுறிகளில் ஒன்றாகும். இது ஒரு நுட்பமான அறிகுறியாகும், மேலும் இது மூச்சுத் திணறல் அல்லது சத்தத்துடன் மூச்சு விடுவதிலிருந்து தனித்து இருப்பதை கவனிக்காமல் போகலாம். இது பொதுவாக பதிலளிப்பவரின் சொந்தக் கணிப்பாகும், எனவே மேலும் துருவித் துருவி விசாரிக்காமல், அவர் கூறுவது போலவே பதிலைப் பதிவு செய்யவும். பிறந்த குழந்தைகள் மற்றும் சிறு பிள்ளைகளுக்கு பதில் "NO/DK/Ref" ஆக இருந்தால், Id10172-க்குச் செல்லவும். பெரியவர்களுக்கு மட்டும் - "NO/DK/Ref" ஆக இருந்தால் Id10173_a-க்குச் செல்லவும்</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Fast breathing usually accompanies fever, and it is one of the signs of pneumonia (lung phlegm fever) in newborn babies and young children. This is a subtle sign, and its distinction from breathlessness or noisy breathing may go unnoticed. This is generally the respondent's own impression, so without probing excessively, record the answer just as they report it. For newborn babies and young children, if the answer is 'NO/DK/Ref', go to Id10172. For adults only - if 'NO/DK/Ref', go to Id10173_a.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">வேகமாக மூச்சு விடுவது பொதுவாக காய்ச்சலுடன் சேர்ந்து வரும், மேலும் இது பிறந்த குழந்தைகள் மற்றும் சிறு பிள்ளைகளுக்கு ஏற்படும் நிமோனியாவின் (நுரையீரல் சளி காய்ச்சல்) அறிகுறிகளில் ஒன்றாகும். இது ஒரு நுட்பமான அறிகுறியாகும், மேலும் இது மூச்சுத் திணறல் அல்லது சத்தத்துடன் மூச்சு விடுவதிலிருந்து தனித்து இருப்பதை கவனிக்காமல் போகலாம். இது பொதுவாக பதிலளிப்பவரின் சொந்தக் கணிப்பாகும், எனவே மேலும் துருவித் துருவி விசாரிக்காமல், அவர் கூறுவது போலவே பதிலைப் பதிவு செய்யவும். பிறந்த குழந்தைகள் மற்றும் சிறு பிள்ளைகளுக்கு பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" ஆக இருந்தால், Id10172-க்குச் செல்லவும். பெரியவர்களுக்கு மட்டும் - "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" ஆக இருந்தால் Id10173_a-க்குச் செல்லவும்</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Fast breathing usually comes along with fever and is one of the signs of pneumonia (lung phlegm fever) in newborns and young children. It is a subtle sign and its distinction from breathlessness or noisy breathing may go unnoticed. This is generally the respondent's own perception, so record the answer as they state it without probing excessively. For newborns and young children, if the answer is 'No / Don't know / Refused to answer', go to Id10172. For adults only - if 'No / Don't know / Refused to answer', go to Id10173_a.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated English 'NO/DK/Ref' twice without Tamil words — expand to 'இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்' per owner rule #18! (BT note: Retains 'NO/DK/Ref' in English.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M42. `question / Id10167_units / guidance_hint`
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
<span style="color:blue">பொதுவாக நிமோனியா (நுரையீரல் சளித் தொற்று) பாதிப்பின் போது வேகமாக மூச்சு விடும் காலம், இறுதி நோயின் காலத்தைப் போலவே இருக்கும். 4 வாரங்கள் முதல் 11 வயதுக்குட்பட்ட ஒரு குழந்தையின் இறப்புக்கான 2022 WHO VA வினாத்தாளில், இறுதி நோயின் காலத்தை விட வேகமாக மூச்சு விட்ட காலம் அதிகம் என்று பதிலளிப்பவர் கூறினால், நீங்கள் இறுதி நோயின் போது ஏற்பட்ட வேகமான மூச்சு விடுதலைப் பற்றித் தான் கேட்கிறீர்கள் என்பதைத் தெளிவுபடுத்துங்கள். பதிலுக்கு ஏற்ப சிறந்த அலகைத் தேர்ந்தெடுக்கவும் – நாட்கள் அல்லது மாதங்கள். சரியான பதில் 0–30 நாட்கள் அல்லது 1–60 மாதங்களுக்குள் இருக்க வேண்டும். 1 நாள் அல்லது 24 மணி நேரத்திற்கும் குறைவாக இருந்தால், “0” நாட்கள் எனப் பதிவு செய்யவும். 1 வாரம் = 7 நாட்கள் என்பதைப் பயன்படுத்தவும். சாத்தியமான பதில் 60 மாதங்களுக்கும் குறைவாக இருக்கும். அளிக்கப்பட்ட பதில் 60 மாதங்களுக்கும் அதிகமாக இருந்தால், அதை உறுதிசெய்து, "60" எனப் பதிவு செய்யவும். பதிலளிப்பவரால் வேகமான மூச்சு விட்ட காலத்தைத் துல்லியமாக நினைவுகூர முடியாவிட்டால், மருத்துவ ரீதியாகப் பொருத்தமானதைப் பதிவு செய்யும்படி கேட்டுப் பதிவு செய்யவும். வேகமாக மூச்சு விடுதல் நீடித்த காலம்:</span>
<span style="color:blue">● 2 வாரங்களுக்கும் குறைவாக - நேர்காணல் செய்பவர் 13 நாட்கள் எனப் பதிவு செய்ய வேண்டும்;</span>
<span style="color:blue">● குறைந்தபட்சம் வாரங்கள் – நேர்காணல் செய்பவர் 15 நாட்கள் எனப் பதிவு செய்ய வேண்டும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Generally during pneumonia (lung phlegm infection), the duration of fast breathing will be similar to the duration of the final illness. In the 2022 WHO VA questionnaire for the death of a child aged 4 weeks to under 11 years, if the respondent states that the duration of fast breathing was longer than the duration of the final illness, clarify that you are asking about fast breathing occurring during the final illness. Select the best unit according to the response – days or months. A valid answer must be within 0–30 days or 1–60 months. If less than 1 day or 24 hours, record '0' days. Use 1 week = 7 days. A plausible answer will be less than 60 months. If the given answer is more than 60 months, confirm it and record '60'. If the respondent cannot accurately recall the duration of fast breathing, prompt and record what is clinically relevant. Duration of fast breathing: ● Less than 2 weeks - interviewer should record 13 days; ● At least [MISSING NUMBER] weeks – interviewer should record 15 days.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">பொதுவாக நிமோனியா (நுரையீரல் சளித் தொற்று) பாதிப்பின் போது வேகமாக மூச்சு விடும் காலம், இறுதி நோயின் கால அளவைப் போலவே இருக்கும். 4 வாரங்களுக்குக் குறைவான வயது முதல் 11 வயது வரையிலான குழந்தையின் இறப்புக்கான வினாத்தாளில், இறுதி நோயின் காலத்தை விட வேகமாக மூச்சு விட்ட காலம் அதிகம் என்று பதிலளிப்பவர் கூறினால், நீங்கள் இறுதி நோயின் போது ஏற்பட்ட வேகமான மூச்சு விடுதலைப் பற்றித் தான் கேட்கிறீர்கள் என்பதைத் தெளிவுபடுத்துங்கள். பதிலுக்கு ஏற்ப சிறந்த அலகைத் தேர்ந்தெடுக்கவும் – நாட்கள் அல்லது மாதங்கள். சரியான பதில் 0–30 நாட்கள் அல்லது 1–60 மாதங்களுக்குள் இருக்க வேண்டும். 1 நாள் அல்லது 24 மணி நேரத்திற்கும் குறைவாக இருந்தால், “0” நாட்கள் எனப் பதிவு செய்யவும். 1 வாரம் = 7 நாட்கள் என்பதைப் பயன்படுத்தவும். சாத்தியமான பதில் 60 மாதங்களுக்கும் குறைவாக இருக்கும். அளிக்கப்பட்ட பதில் 60 மாதங்களுக்கும் அதிகமாக இருந்தால், அதை உறுதிசெய்து, "60" எனப் பதிவு செய்யவும். பதிலளிப்பவரால் வேகமான மூச்சு விட்ட காலத்தைத் துல்லியமாக நினைவுகூர முடியாவிட்டால், மருத்துவ ரீதியாகப் பொருத்தமானதைப் பதிவு செய்யும்படி கேட்டுப் பதிவு செய்யவும். வேகமாக மூச்சு விடுதல் நீடித்த காலம்:</span>
<span style="color:blue">● 2 வாரங்களுக்கும் குறைவாக - நேர்காணல் செய்பவர் 13 நாட்கள் எனப் பதிவு செய்ய வேண்டும்;</span>
<span style="color:blue">● குறைந்தபட்சம் 2 வாரங்கள் – நேர்காணல் செய்பவர் 15 நாட்கள் எனப் பதிவு செய்ய வேண்டும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Usually during pneumonia (lung phlegm infection), the duration of fast breathing is similar to the duration of the final illness. In the questionnaire for death of a child aged under 4 weeks to 11 years, if the respondent says the duration of fast breathing was longer than the duration of the final illness, clarify that you are asking about fast breathing during the final illness. Select the best unit according to the answer – days or months. A valid answer should be within 0–30 days or 1–60 months. If less than 1 day or 24 hours, record '0' days. Use 1 week = 7 days. A plausible answer will be less than 60 months. If the given answer is more than 60 months, confirm it and record '60'. If the respondent cannot recall the exact duration of fast breathing, ask to record what is clinically appropriate and record: Duration of fast breathing: ● Less than 2 weeks - interviewer should record 13 days; ● At least 2 weeks – interviewer should record 15 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Dropped critical threshold number '2' in second probing bullet ('குறைந்தபட்சம் வாரங்கள்' = 'at least weeks' instead of 'குறைந்தபட்சம் 2 வாரங்கள்' = 'at least 2 weeks'), and scrambled '4 weeks to 11 years'. VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### M43. `question / Id10174 / guidance_hint`
- **Item:** `question / Id10174 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Chest pain has many possible causes that fall into two major categories: cardiac and non-cardiac causes. This question aims to identify whether chest pain occurred during the illness preceding death, and to identify cardiac chest pain related to heart attack. Cardiac chest pain starts suddenly, is often very severe, lasts for about 30 minutes to an hour, and usually subsides only with medical attention. On the other hand, non-cardiac chest pain is less severe, is usually aggravated by breathing or coughing; and lasts several days. If necessary, clarify what is meant by chest pain according to the types above, and record the response accordingly. If "NO/DK/Ref", skip to Id10181.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">நெஞ்சு வலிக்கு பல காரணங்கள் இருக்கலாம். அவை இரண்டு முக்கிய வகைகளாகப் பிரிக்கப்படுகின்றன: இதயம் தொடர்பான காரணங்கள் மற்றும் இதயம் தொடர்பில்லாத காரணங்கள். இறப்பதற்கு முந்தைய நோய்வாய்ப்பட்ட காலத்தில் நெஞ்சு வலி இருந்ததா என்பதைக் கண்டறிவதும், மாரடைப்பு தொடர்பான இதய நெஞ்சு வலியை அடையாளம் காண்பதும் இந்தக் கேள்வியின் நோக்கமாகும். இதயம் தொடர்பான நெஞ்சு வலி திடீரென்று தொடங்கும், பெரும்பாலும் மிகக் கடுமையானதாக இருக்கும், சுமார் 30 நிமிடங்கள் முதல் ஒரு மணி நேரம் வரை நீடிக்கும், மேலும் பொதுவாக மருத்துவச் சிகிச்சைக்குப் பிறகே குறையும். மற்றொரு புறம், இதயம் தொடர்பில்லாத நெஞ்சு வலி அவ்வளவு கடுமையானதாக இருக்காது, பொதுவாக மூச்சுவிடும்போதோ அல்லது இருமும்போதோ அதிகமாகும்; மேலும் சில நாட்களுக்கு நீடிக்கும். தேவைப்பட்டால், மேலே உள்ள வகைகளின்படி நெஞ்சு வலி என்றால் என்ன என்பதைத் தெளிவுபடுத்தி, அதற்கேற்ப பதிலைப் பதிவு செய்யவும். "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" (NO/DK/Ref) என்றால், Id10181-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
There can be many causes of chest pain. They are divided into two main categories: heart-related (cardiac) causes and non-heart-related (non-cardiac) causes. The purpose of this question is to find out whether chest pain was present during the illness period prior to death, and to identify cardiac chest pain associated with a heart attack. Cardiac chest pain starts suddenly, is often very severe, lasts about 30 minutes to an hour, and usually subsides only after medical treatment. On the other hand, non-cardiac chest pain is not as severe, usually worsens when breathing or coughing, and lasts for several days. If necessary, clarify what chest pain means according to the categories above, and record the answer accordingly. If 'No/Don't know/Refused to answer' (NO/DK/Ref), go to Id10181.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">நெஞ்சு வலிக்கு பல காரணங்கள் இருக்கலாம். அவை இரண்டு முக்கிய வகைகளாகப் பிரிக்கப்படுகின்றன: இதயம் தொடர்பான காரணங்கள் மற்றும் இதயம் தொடர்பில்லாத காரணங்கள். இறப்பதற்கு முந்தைய நோய்வாய்ப்பட்ட காலத்தில் நெஞ்சு வலி இருந்ததா என்பதைக் கண்டறிவதும், மாரடைப்பு தொடர்பான இதய நெஞ்சு வலியை அடையாளம் காண்பதும் இந்தக் கேள்வியின் நோக்கமாகும். இதயம் தொடர்பான நெஞ்சு வலி திடீரென்று தொடங்கும், பெரும்பாலும் மிகக் கடுமையானதாக இருக்கும், சுமார் 30 நிமிடங்கள் முதல் ஒரு மணி நேரம் வரை நீடிக்கும், மேலும் பொதுவாக மருத்துவச் சிகிச்சைக்குப் பிறகே குறையும். மற்றொரு புறம், இதயம் தொடர்பில்லாத நெஞ்சு வலி அவ்வளவு கடுமையானதாக இருக்காது, பொதுவாக மூச்சுவிடும்போதோ அல்லது இருமும்போதோ அதிகமாகும்; மேலும் சில நாட்களுக்கு நீடிக்கும். தேவைப்பட்டால், மேலே உள்ள வகைகளின்படி நெஞ்சு வலி என்றால் என்ன என்பதைத் தெளிவுபடுத்தி, அதற்கேற்ப பதிலைப் பதிவு செய்யவும். "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" என்றால், Id10181-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
There can be many causes of chest pain. They are divided into two main categories: heart-related causes and non-heart-related causes. The purpose of this question is to determine whether there was chest pain during the illness prior to death and to identify cardiac chest pain related to heart attack. Heart-related chest pain starts suddenly, is often very severe, lasts about 30 minutes to an hour, and usually subsides only after medical treatment. On the other hand, non-heart-related chest pain is not as severe, usually worsens when breathing or coughing, and lasts for a few days. If needed, clarify what chest pain means according to the above categories and record the answer accordingly. If 'No / Don't know / Refused to answer', go to Id10181.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(NO/DK/Ref)' — keep in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M44. `question / Id10181 / guidance_hint`
- **Item:** `question / Id10181 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask the respondent about her/his understanding of what is diarrhoea (having more frequent loose or liquid stools than usual); if unclear or wrong, explain to the respondent that diarrhoea is the frequent passage of loose or watery stools, with or without blood. There may be local terms to describe it, if so include them in the local translated version of the questionnaire. If "NO/DK/Ref", skip to Id10186.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">பதிலளிப்பவரிடம் வயிற்றுப்போக்கு (வழக்கத்தை விட அதிகமாக தளர்வான அல்லது நீர் போன்ற மலம் கழிப்பது) என்றால் என்ன என்பது குறித்து அவருக்கு உள்ள புரிதலைக் கேளுங்கள்; அவருக்குத் தெளிவாகத் தெரியவில்லை என்றாலோ அல்லது தவறாகப் புரிந்திருந்தாலோ, வயிற்றுப்போக்கு என்பது இரத்தத்துடனோ அல்லது இரத்தம் இல்லாமலோ அடிக்கடி தளர்வான அல்லது நீர் போன்ற மலம் கழிப்பதாகும் என்று பதிலளிப்பவருக்கு விளக்குங்கள். இதனை விவரிக்க உள்ளூர் வார்த்தைகள் இருக்கலாம், அவ்வாறு இருந்தால் அவற்றை வினாத்தாளினுடைய உள்ளூர் மொழிபெயர்ப்புப் பதிப்பில் சேர்த்துக் கொள்ளவும். "NO/DK/Ref" என்றால், Id10186-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Ask the respondent about their understanding of what diarrhoea (passing loose or watery stools more frequently than usual) means; if they are unclear or misunderstand, explain to the respondent that diarrhoea is passing loose or watery stools frequently, with or without blood. There may be local words to describe this; if so, include them in the local translated version of the questionnaire. If 'NO/DK/Ref', go to Id10186.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">பதிலளிப்பவரிடம் வயிற்றுப்போக்கு (வழக்கத்தை விட அதிகமாக தளர்வான அல்லது நீர் போன்ற மலம் கழிப்பது) என்றால் என்ன என்பது குறித்து அவருக்கு உள்ள புரிதலைக் கேளுங்கள்; அவருக்குத் தெளிவாகத் தெரியவில்லை என்றாலோ அல்லது தவறாகப் புரிந்திருந்தாலோ, வயிற்றுப்போக்கு என்பது இரத்தத்துடனோ அல்லது இரத்தம் இல்லாமலோ அடிக்கடி தளர்வான அல்லது நீர் போன்ற மலம் கழிப்பதாகும் என்று பதிலளிப்பவருக்கு விளக்குங்கள். இதனை விவரிக்க உள்ளூர் வார்த்தைகள் இருக்கலாம், அவ்வாறு இருந்தால் அவற்றை வினாத்தாளினுடைய உள்ளூர் மொழிபெயர்ப்புப் பதிப்பில் சேர்த்துக் கொள்ளவும். "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" என்றால், Id10186-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Ask the respondent about their understanding of what diarrhoea (passing loose or watery stools more than usual) means; if they are unclear or have misunderstood, explain to the respondent that diarrhoea is passing loose or watery stools frequently, with or without blood. There may be local words to describe this; if so, include them in the local translation of the questionnaire. If 'No / Don't know / Refused to answer', go to Id10186.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated English 'NO/DK/Ref' without Tamil words — expand to 'இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்' per owner rule #18! (BT note: Retains 'NO/DK/Ref' in English.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M45. `question / Id10188 / guidance_hint`
- **Item:** `question / Id10188 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Vomiting is a well-recognised symptom common to abdominal disease, but can occur in other conditions such as meningitis, urinary tract infection or other systemic infections. Its association with other symptoms can assist with identification of the cause of death. Neonates: if "NO/DK/Ref", skip to Id10275. For ADULTS and CHILDREN ONLY - if "NO/DK/Ref", skip to Id10194 </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">வாந்தி என்பது வயிற்று நோய்களில் பொதுவாகக் காணப்படும் ஒரு அறிகுறியாகும், ஆனால் இது மூளைக்காய்ச்சல், சிறுநீர் பாதை தொற்று அல்லது உடலின் பிற தொற்று நோய்களினாலும் ஏற்படலாம். மற்ற அறிகுறிகளுடன் இது எவ்வாறு தொடர்புடையது என்பதை அறிவது இறப்புக்கான காரணத்தைக் கண்டறிய உதவும். பிறந்த குழந்தைகள்: "NO/DK/Ref" என்றால், Id10275-க்குச் செல்லவும். பெரியவர்கள் மற்றும் குழந்தைகளுக்கு மட்டும் - "NO/DK/Ref" என்றால், Id10194-க்குச் செல்லவும் </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Vomiting is a symptom commonly seen in abdominal/gastrointestinal illnesses, though it can also be caused by meningitis (brain fever), urinary tract infection, or other systemic infections of the body. Knowing how this relates to other symptoms will help identify the cause of death. Newborn babies: if 'NO/DK/Ref', go to Id10275. For adults and children only - if 'NO/DK/Ref', go to Id10194.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">வாந்தி என்பது வயிற்று நோய்களில் பொதுவாகக் காணப்படும் ஒரு அறிகுறியாகும், ஆனால் இது மூளைக்காய்ச்சல், சிறுநீர் பாதை தொற்று அல்லது உடலின் பிற தொற்று நோய்களினாலும் ஏற்படலாம். மற்ற அறிகுறிகளுடன் இது எவ்வாறு தொடர்புடையது என்பதை அறிவது இறப்புக்கான காரணத்தைக் கண்டறிய உதவும். பிறந்த குழந்தைகள்: "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" என்றால், Id10275-க்குச் செல்லவும். பெரியவர்கள் மற்றும் குழந்தைகளுக்கு மட்டும் - "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" என்றால், Id10194-க்குச் செல்லவும் </span>
~~~
- **Verified Back-Translation (After):**
~~~text
Vomiting is a symptom commonly seen in abdominal/stomach illnesses, but it can also be caused by meningitis (brain fever), urinary tract infection, or other infections in the body. Knowing how this relates to other symptoms will help identify the cause of death. Newborns: if 'No / Don't know / Refused to answer', go to Id10275. Adults and children only - if 'No / Don't know / Refused to answer', go to Id10194.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated English 'NO/DK/Ref' twice without Tamil words — expand to 'இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்' per owner rule #18! (BT note: Retains 'NO/DK/Ref' in English.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M46. `question / Id10204 / guidance_hint`
- **Item:** `question / Id10204 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Abdominal mass is a localized swelling or enlargement in one area of the abdomen. This may not be seen visibly by respondents, and may only be reported by the deceased to his relatives, as a sense of heaviness or discomfort. Often, there could have been an attempt to seek medical care, which could be recalled by relatives. In which case, there is potential for availability of a diagnosis which may be recalled by the respondent. If there is a positive response, probe carefully, and remember to come back to this issue during enquiry about health records in Section 9, and record all relevant details on health care access and diagnostic information in that section. If the answer is "NO/DK/Ref", skip to Id10207.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">வயிற்றில் கட்டி என்பது வயிற்றின் ஒரு குறிப்பிட்ட பகுதியில் ஏற்படும் வீக்கம் அல்லது தடிப்பு ஆகும். இது பதிலளிப்பவர்களுக்கு வெளியில் தெரியாமல் இருக்கலாம், மேலும் காலமானவர் தனது உறவினர்களிடம் வயிறு கனமாக இருப்பது போன்ற உணர்வு அல்லது அசௌகரியம் என்று மட்டுமே கூறியிருக்கலாம். பெரும்பாலும், மருத்துவ சிகிச்சை பெற முயற்சி செய்திருக்கலாம், அதை உறவினர்கள் நினைவுகூர முடியும். அத்தகைய சூழ்நிலையில், நோய் கண்டறிதல் (மருத்துவர் கண்டறிந்த நோய் விவரம்) கிடைத்திருக்க வாய்ப்புள்ளது, அதை பதிலளிப்பவர் நினைவுகூரலாம். ஆம் என்று பதில் அளிக்கப்பட்டால், கவனமாக விசாரித்து அறியவும், மேலும் பிரிவு 9-இல் உள்ள சுகாதாரப் பதிவுகள் பற்றிய விசாரணையின் போது இந்த விஷயத்திற்கு மீண்டும் வர நினைவில் கொள்ளவும், அந்தப் பிரிவில் மருத்துவ அணுகல் மற்றும் நோய் கண்டறிதல் தகவல்கள் குறித்த அனைத்துப் பொருத்தமான விவரங்களையும் பதிவு செய்யவும். பதில் "NO/DK/Ref" எனில், Id10207-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
A mass/lump in the abdomen is a swelling or thickening occurring in a specific area of the abdomen. This might not be externally visible to respondents, and the deceased might only have told their relatives of a feeling of heaviness or discomfort in the abdomen. Often, efforts may have been made to obtain medical treatment, which relatives can recall. In such a situation, a diagnosis (details of the illness identified by a doctor) is likely to have been obtained, which the respondent may recall. If answered 'Yes', probe carefully, and remember to return to this matter during the inquiry on health records in Section 9, recording all relevant details regarding healthcare access and diagnostic information in that section. If the answer is 'NO/DK/Ref', go to Id10207.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">வயிற்றில் கட்டி என்பது வயிற்றின் ஒரு குறிப்பிட்ட பகுதியில் ஏற்படும் வீக்கம் அல்லது தடிப்பு ஆகும். இது பதிலளிப்பவர்களுக்கு வெளியில் தெரியாமல் இருக்கலாம், மேலும் காலமானவர் தனது உறவினர்களிடம் வயிறு கனமாக இருப்பது போன்ற உணர்வு அல்லது அசௌகரியம் என்று மட்டுமே கூறியிருக்கலாம். பெரும்பாலும், மருத்துவ சிகிச்சை பெற முயற்சி செய்திருக்கலாம், அதை உறவினர்கள் நினைவுகூர முடியும். அத்தகைய சூழ்நிலையில், நோய் கண்டறிதல் (மருத்துவர் கண்டறிந்த நோய் விவரம்) கிடைத்திருக்க வாய்ப்புள்ளது, அதை பதிலளிப்பவர் நினைவுகூரலாம். ஆம் என்று பதில் அளிக்கப்பட்டால், கவனமாக விசாரித்து அறியவும், மேலும் பிரிவு 9-இல் உள்ள சுகாதாரப் பதிவுகள் பற்றிய விசாரணையின் போது இந்த விஷயத்திற்கு மீண்டும் வர நினைவில் கொள்ளவும், அந்தப் பிரிவில் மருத்துவ அணுகல் மற்றும் நோய் கண்டறிதல் தகவல்கள் குறித்த அனைத்துப் பொருத்தமான விவரங்களையும் பதிவு செய்யவும். பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" எனில், Id10207-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
An abdominal lump/mass is a swelling or mass in a specific area of the abdomen. It may not be externally visible to respondents, and the deceased might have only told relatives about a feeling of heaviness or discomfort in the abdomen. Often, medical treatment may have been sought, which relatives can recall. In such a situation, a medical diagnosis (details of the illness identified by a doctor) may have been available, which the respondent can recall. If answered Yes, probe carefully, and remember to return to this matter when inquiring about health records in Section 9, recording all relevant details regarding health care access and diagnosis information there. If the answer is 'No / Don't know / Refused to answer', go to Id10207.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated English 'NO/DK/Ref' without Tamil words — expand to 'இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்' per owner rule #18! (BT note: Retains 'NO/DK/Ref' in English.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M47. `question / Id10207 / guidance_hint`
- **Item:** `question / Id10207 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Headache is a common and relatively minor symptom. It is important for the interviewer to stress on the word “severe”, in order to relate the headache to the potential cause of death. Clarify the importance of severity to the respondent, and record the response accordingly. Severe headache can be reported in many conditions including meningitis and malaria. Sudden, severe headache followed by unconsciousness is sometimes observed in cerebrovascular disease/stroke. There may be a local term to describe it. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to probe.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">தலைவலி என்பது ஒரு பொதுவான மற்றும் சாதாரணமான அறிகுறியாகும். தலைவலியை இறப்புக்கான சாத்தியமான காரணத்தோடு தொடர்புபடுத்துவதற்கு, "கடுமையான" என்ற வார்த்தையை நேர்காணல் செய்பவர் வலியுறுத்திக் கேட்பது முக்கியம். தலைவலியின் தீவிரத்தன்மை எவ்வளவு முக்கியம் என்பதைப் பதிலளிப்பவருக்கு விளக்கி, அதற்கு ஏற்ப பதிலைப் பதிவு செய்யவும். மூளைக்காய்ச்சல் மற்றும் மலேரியா உள்ளிட்ட பல நோய்களில் கடுமையான தலைவலி ஏற்படலாம். திடீரென கடுமையான தலைவலி ஏற்பட்டு, அதைத் தொடர்ந்து மயக்கமடைவது பக்கவாதம் (stroke - மூளைக்குச் செல்லும் இரத்த ஓட்டம் பாதிக்கப்படுதல்) போன்ற நோய்களில் சில நேரங்களில் காணப்படுகிறது. இதை விவரிக்க வட்டார வழக்குச் சொல் ஏதேனும் இருக்கலாம். வினாத்தாளின் மொழிபெயர்க்கப்பட்ட பதிப்பில் அந்த வட்டார வழக்குச் சொல் சேர்க்கப்பட்டுள்ளதை உறுதிசெய்து, அதைப் பயன்படுத்தி விவரங்களைக் கேட்டுப் பெறவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Headache is a common and ordinary symptom. In order to relate headache to a possible cause of death, it is important for the interviewer to emphasize the word 'severe' when asking. Explain to the respondent how important the severity of the headache is, and record the answer accordingly. Severe headache can occur in many illnesses, including meningitis (brain fever) and malaria. Sudden onset of severe headache followed by fainting/unconsciousness is sometimes seen in conditions such as stroke (stroke - disruption of blood flow to the brain). There may be some local colloquial term to describe this. Ensure that local colloquial term is included in the translated version of the questionnaire, and use it to probe for details.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">தலைவலி என்பது ஒரு பொதுவான மற்றும் சாதாரணமான அறிகுறியாகும். தலைவலியை இறப்புக்கான சாத்தியமான காரணத்தோடு தொடர்புபடுத்துவதற்கு, "கடுமையான" என்ற வார்த்தையை நேர்காணல் செய்பவர் வலியுறுத்திக் கேட்பது முக்கியம். தலைவலியின் தீவிரத்தன்மை எவ்வளவு முக்கியம் என்பதைப் பதிலளிப்பவருக்கு விளக்கி, அதற்கு ஏற்ப பதிலைப் பதிவு செய்யவும். மூளைக்காய்ச்சல் மற்றும் மலேரியா உள்ளிட்ட பல நோய்களில் கடுமையான தலைவலி ஏற்படலாம். திடீரென கடுமையான தலைவலி ஏற்பட்டு, அதைத் தொடர்ந்து மயக்கமடைவது பக்கவாதம் (மூளைக்குச் செல்லும் இரத்த ஓட்டம் பாதிக்கப்படுதல்) போன்ற நோய்களில் சில நேரங்களில் காணப்படுகிறது. இதை விவரிக்க வட்டார வழக்குச் சொல் ஏதேனும் இருக்கலாம். வினாத்தாளின் மொழிபெயர்க்கப்பட்ட பதிப்பில் அந்த வட்டார வழக்குச் சொல் சேர்க்கப்பட்டுள்ளதை உறுதிசெய்து, அதைப் பயன்படுத்தி விவரங்களைக் கேட்டுப் பெறவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Headache is a common and ordinary symptom. To link headache to a possible cause of death, it is important for the interviewer to emphasize the word 'severe' when asking. Explain to the respondent how important the severity of the headache is and record the answer accordingly. Severe headache can occur in many illnesses including meningitis and malaria. A sudden severe headache followed by loss of consciousness is sometimes seen in illnesses like stroke (disruption of blood flow to the brain). There may be a local colloquial term to describe this. Ensure that local term is included in the translated version of the questionnaire and use it to probe.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(stroke - ...)' — keep in Tamil script. (BT note: Includes English 'stroke' in parentheses alongside Tamil explanation.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M48. `question / Id10208 / guidance_hint`
- **Item:** `question / Id10208 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">A stiff neck is generally identified by the inability to bend the neck forward to touch the chin to the chest, or in difficulty in raising head from the pillow. It is an important feature of meningitis (a brain infection), particularly in children. This sign may not be easily observed or recalled by the respondent. For some, a stiff neck can also be reported as a painful neck. If required, clarify to the respondent the description as provided above, and record the response. If "NO/DK/Ref", skip to Id10212.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">கழுத்து விறைப்பு என்பது பொதுவாக கழுத்தை முன்னோக்கி வளைத்து தாடையை நெஞ்சில் தொட முடியாமல் போவது அல்லது தலையணையிலிருந்து தலையைத் தூக்குவதில் சிரமம் ஏற்படுவதைக் குறிக்கும். இது மூளைக்காய்ச்சலின் (மூளையில் ஏற்படும் ஒரு தொற்று) முக்கிய அறிகுறியாகும், குறிப்பாக குழந்தைகளிடம் இது காணப்படும். இந்த அறிகுறியை பதிலளிப்பவர் எளிதாகக் கவனித்திருக்கவோ அல்லது நினைவுகூரவோ முடியாமல் போகலாம். சிலருக்கு, கழுத்து விறைப்பானது கழுத்து வலியாகவும் தெரிவிக்கப்படலாம். தேவைப்பட்டால், மேலே குறிப்பிட்டுள்ள விளக்கத்தை பதிலளிப்பவருக்குத் தெளிவுபடுத்தி, அவரது பதிலைப் பதிவு செய்யவும். "இல்லை/தெரியாது/பதில் கூற மறுப்பு" (NO/DK/Ref) என்றால், Id10212-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Stiff neck generally refers to an inability to bend the neck forward to touch the chin to the chest, or difficulty lifting the head off a pillow. This is a key sign of meningitis (an infection in the brain), seen especially in children. The respondent might not have easily noticed or remembered this sign. In some people, neck stiffness may also be reported as neck pain. If necessary, clarify the above explanation to the respondent and record their answer. If 'No/Don't know/Refused to answer' (NO/DK/Ref), go to Id10212.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">கழுத்து விறைப்பு என்பது பொதுவாக கழுத்தை முன்னோக்கி வளைத்து தாடையை நெஞ்சில் தொட முடியாமல் போவது அல்லது தலையணையிலிருந்து தலையைத் தூக்குவதில் சிரமம் ஏற்படுவதைக் குறிக்கும். இது மூளைக்காய்ச்சலின் (மூளையில் ஏற்படும் ஒரு தொற்று) முக்கிய அறிகுறியாகும், குறிப்பாக குழந்தைகளிடம் இது காணப்படும். இந்த அறிகுறியை பதிலளிப்பவர் எளிதாகக் கவனித்திருக்கவோ அல்லது நினைவுகூரவோ முடியாமல் போகலாம். சிலருக்கு, கழுத்து விறைப்பானது கழுத்து வலியாகவும் தெரிவிக்கப்படலாம். தேவைப்பட்டால், மேலே குறிப்பிட்டுள்ள விளக்கத்தை பதிலளிப்பவருக்குத் தெளிவுபடுத்தி, அவரது பதிலைப் பதிவு செய்யவும். "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" என்றால், Id10212-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Stiff neck generally refers to inability to bend the neck forward to touch the chin to the chest or difficulty lifting the head off a pillow. It is a key sign of meningitis (an infection in the brain), especially seen in children. The respondent may not have easily noticed or recalled this sign. In some people, a stiff neck may also be reported as neck pain. If needed, clarify the explanation above to the respondent and record their answer. If 'No / Don't know / Refused to answer', go to Id10212.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(NO/DK/Ref)' — keep in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M49. `question / Id10209_units / guidance_hint`
- **Item:** `question / Id10209_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">A stiff neck is generally identified by the inability to bend the neck forward to touch the chin to the chest, or in difficulty in raising head from the pillow. It is an important feature of meningitis (a brain infection), particularly in children. This sign may not be easily observed or recalled by the respondent. For some, a stiff neck can also be reported as a painful neck. If required, clarify to the respondent the description as provided above, and record the response. If "NO/DK/Ref", skip to Id10212.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">கழுத்து விறைப்பு என்பது பொதுவாக கழுத்தை முன்னோக்கி வளைத்து தாடையை நெஞ்சில் தொட முடியாமல் போவது அல்லது தலையணையிலிருந்து தலையைத் தூக்குவதில் சிரமம் ஏற்படுவதைக் குறிக்கும். இது மூளைக்காய்ச்சலின் (மூளையில் ஏற்படும் ஒரு தொற்று) முக்கிய அறிகுறியாகும், குறிப்பாக குழந்தைகளிடம் இது காணப்படும். இந்த அறிகுறியை பதிலளிப்பவர் எளிதாகக் கவனித்திருக்கவோ அல்லது நினைவுகூரவோ முடியாமல் போகலாம். சிலருக்கு, கழுத்து விறைப்பானது கழுத்து வலியாகவும் தெரிவிக்கப்படலாம். தேவைப்பட்டால், மேலே குறிப்பிட்டுள்ள விளக்கத்தை பதிலளிப்பவருக்குத் தெளிவுபடுத்தி, அவரது பதிலைப் பதிவு செய்யவும். "இல்லை/தெரியாது/பதில் கூற மறுப்பு" (NO/DK/Ref) என்றால், Id10212-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Stiff neck generally refers to an inability to bend the neck forward to touch the chin to the chest, or difficulty lifting the head off a pillow. This is a key sign of meningitis (an infection in the brain), seen especially in children. The respondent might not have easily noticed or remembered this sign. In some people, neck stiffness may also be reported as neck pain. If necessary, clarify the above explanation to the respondent and record their answer. If 'No/Don't know/Refused to answer' (NO/DK/Ref), go to Id10212.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">கழுத்து விறைப்பு என்பது பொதுவாக கழுத்தை முன்னோக்கி வளைத்து தாடையை நெஞ்சில் தொட முடியாமல் போவது அல்லது தலையணையிலிருந்து தலையைத் தூக்குவதில் சிரமம் ஏற்படுவதைக் குறிக்கும். இது மூளைக்காய்ச்சலின் (மூளையில் ஏற்படும் ஒரு தொற்று) முக்கிய அறிகுறியாகும், குறிப்பாக குழந்தைகளிடம் இது காணப்படும். இந்த அறிகுறியை பதிலளிப்பவர் எளிதாகக் கவனித்திருக்கவோ அல்லது நினைவுகூரவோ முடியாமல் போகலாம். சிலருக்கு, கழுத்து விறைப்பானது கழுத்து வலியாகவும் தெரிவிக்கப்படலாம். தேவைப்பட்டால், மேலே குறிப்பிட்டுள்ள விளக்கத்தை பதிலளிப்பவருக்குத் தெளிவுபடுத்தி, அவரது பதிலைப் பதிவு செய்யவும். "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" என்றால், Id10212-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Stiff neck generally refers to inability to bend the neck forward to touch the chin to the chest or difficulty lifting the head off a pillow. It is a key sign of meningitis (an infection in the brain), especially seen in children. The respondent may not have easily noticed or recalled this sign. In some people, a stiff neck may also be reported as neck pain. If needed, clarify the explanation above to the respondent and record their answer. If 'No / Don't know / Refused to answer', go to Id10212.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(NO/DK/Ref)' — keep in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M50. `question / Id10212 / guidance_hint`
- **Item:** `question / Id10212 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">“Confusion” implies disorientation in person, time and space. During the terminal illness, the person may have episodes when they do not recognise people, or are unaware of their location (in hospital or at home); or may not be aware of the time, part of day, month etc. “Confusion” is sometimes associated with periodic agitated or restless behaviour, with no obvious reason. It is not the same as losing consciousness. In fact, there is no associated impairment of consciousness. “Confusion” is an important sign of chronic conditions causing dementia (e.g. Alzheimer’s disease; long term effect following paralysis; etc.). This question only pertains to long standing mental confusion lasting several months or years. Clarify these points with the respondent, and record the response accordingly. If "NO/DK/Ref", skip to Id10214.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">“மனக்குழப்பம்” என்பது நபர், நேரம் மற்றும் இடம் பற்றிய தெளிவில்லாமல் இருப்பதைக் குறிக்கிறது. அவர் இறுதி நாட்களின் நோய்வாய்ப்பட்டிருந்த காலத்தில், மனிதர்களை அடையாளம் காண முடியாமல் போவது, தாங்கள் இருக்கும் இடத்தை (மருத்துவமனையா அல்லது வீடா என்று) அறியாமல் இருப்பது, அல்லது நேரம், நாளின் பகுதி, மாதம் போன்றவற்றை அறியாமல் இருப்பது போன்ற நிலைகள் அவருக்கு ஏற்பட்டிருக்கலாம். “மனக்குழப்பம்” என்பது சில நேரங்களில் தகுந்த காரணமின்றி அவ்வப்போது பதற்றமடைவது அல்லது அமைதியற்ற முறையில் நடந்துகொள்வதோடும் தொடர்புடையதாக இருக்கலாம். இது மயக்கமடைவது (நினைவிழப்பது) போன்றது அல்ல. உண்மையில், இதில் நினைவு இழப்பு ஏற்படுவதில்லை. “மனக்குழப்பம்” என்பது ஞாபகமறதி நோயை (உதாரணமாக, அல்சைமர் நோய்; பக்கவாதத்திற்குப் பிந்தைய நீண்ட காலப் பாதிப்புகள் போன்றவற்றை) ஏற்படுத்தும் நாள்பட்ட நோய்களின் முக்கிய அறிகுறியாகும். இக்கேள்வி பல மாதங்கள் அல்லது வருடங்கள் நீடிக்கும் நீண்ட கால மனக்குழப்பத்தை மட்டுமே குறிக்கிறது. இக்கருத்துகளை பதிலளிப்பவருக்குத் தெளிவுபடுத்தி, அதற்கேற்ப பதிலைப் பதிவு செய்யவும். "இல்லை/தெரியாது/பதில் கூற மறுப்பு" (NO/DK/Ref) என்றால், Id10214-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
'Mental confusion' refers to lacking clarity regarding person, time, and place. During their final illness period, they may have experienced states such as inability to recognize people, not knowing where they were (whether hospital or home), or not knowing the time, part of the day, month, etc. 'Mental confusion' may sometimes also be associated with occasional agitation without apparent cause or restless behaviour. This is not the same as fainting (unconsciousness). In fact, there is no loss of consciousness here. 'Mental confusion' is a key sign of chronic diseases that cause dementia/memory-loss disease (for example, Alzheimer's disease; long-term effects after a stroke, etc.). This question refers only to long-term mental confusion lasting many months or years. Clarify these points to the respondent and record the answer accordingly. If 'No/Don't know/Refused to answer' (NO/DK/Ref), go to Id10214.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">“மனக்குழப்பம்” என்பது நபர், நேரம் மற்றும் இடம் பற்றிய தெளிவில்லாமல் இருப்பதைக் குறிக்கிறது. அவர் இறுதி நாட்களின் நோய்வாய்ப்பட்டிருந்த காலத்தில், மனிதர்களை அடையாளம் காண முடியாமல் போவது, தாங்கள் இருக்கும் இடத்தை (மருத்துவமனையா அல்லது வீடா என்று) அறியாமல் இருப்பது, அல்லது நேரம், நாளின் பகுதி, மாதம் போன்றவற்றை அறியாமல் இருப்பது போன்ற நிலைகள் அவருக்கு ஏற்பட்டிருக்கலாம். “மனக்குழப்பம்” என்பது சில நேரங்களில் தகுந்த காரணமின்றி அவ்வப்போது பதற்றமடைவது அல்லது அமைதியற்ற முறையில் நடந்துகொள்வதோடும் தொடர்புடையதாக இருக்கலாம். இது மயக்கமடைவது (நினைவிழப்பது) போன்றது அல்ல. உண்மையில், இதில் நினைவு இழப்பு ஏற்படுவதில்லை. “மனக்குழப்பம்” என்பது ஞாபகமறதி நோயை (உதாரணமாக, அல்சைமர் நோய்; பக்கவாதத்திற்குப் பிந்தைய நீண்ட காலப் பாதிப்புகள் போன்றவற்றை) ஏற்படுத்தும் நாள்பட்ட நோய்களின் முக்கிய அறிகுறியாகும். இக்கேள்வி பல மாதங்கள் அல்லது வருடங்கள் நீடிக்கும் நீண்ட கால மனக்குழப்பத்தை மட்டுமே குறிக்கிறது. இக்கருத்துகளை பதிலளிப்பவருக்குத் தெளிவுபடுத்தி, அதற்கேற்ப பதிலைப் பதிவு செய்யவும். "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" என்றால், Id10214-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
'Confusion' refers to lack of clarity about person, time, and place. During the illness in their final days, they may have had conditions such as inability to recognize people, not knowing where they were (whether hospital or home), or not knowing the time, part of the day, month, etc. 'Confusion' may sometimes also be associated with occasional agitation or restless behaviour without a clear reason. This is not like fainting (loss of consciousness). In fact, there is no loss of consciousness in this. 'Confusion' is a major symptom of chronic diseases causing dementia/memory-loss illness (for example, Alzheimer's disease; long-term effects after stroke). This question refers only to long-term confusion lasting several months or years. Clarify these points to the respondent and record the answer accordingly. If 'No / Don't know / Refused to answer', go to Id10214.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(NO/DK/Ref)' — keep in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M51. `question / Id10233 / guidance_hint`
- **Item:** `question / Id10233 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">"Rash" is a skin abnormality that is not a cut or bruise. It usually appears as a collection of red spots on the skin, or sometimes as a red blotch or a patch on the skin. It is sometimes associated with irritation, itching or pain. There may be a local term to describe skin rash. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to probe. For Adult if "NO/DK/Ref", skip to Id10237. For Children if "NO/DK/Ref", skip to Id10238.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">"தடிப்பு" (Rash) என்பது வெட்டுக்காயமோ அல்லது சிராய்ப்போ இல்லாத, தோலில் ஏற்படும் ஒரு அசாதாரண மாற்றமாகும். இது பொதுவாக தோலில் சிவப்புப் புள்ளிகளாகவோ, அல்லது சில நேரங்களில் சிவந்த திட்டுக்களாகவோ காணப்படும். சில சமயங்களில் இதனுடன் எரிச்சல், அரிப்பு அல்லது வலி இருக்கலாம். தோலில் ஏற்படும் இந்தத் தடிப்பைக் குறிக்க வட்டார வழக்குச் சொற்கள் (உதாரணமாக: சொறி, அலர்ஜி) இருக்கலாம். மொழிபெயர்க்கப்பட்ட வினாத்தாளில் அந்த வட்டார வழக்குச் சொல் சேர்க்கப்பட்டுள்ளதை உறுதிசெய்து, அதைப் பயன்படுத்தி விசாரித்து அறியவும். பெரியவர்களுக்கு "NO/DK/Ref" (இல்லை/தெரியாது/பதிலளிக்க மறுப்பு) என்றால், Id10237-க்குச் செல்லவும். குழந்தைகளுக்கு "NO/DK/Ref" என்றால், Id10238-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
A 'rash' (Rash) is an abnormal change on the skin without a cut or abrasion. It usually appears as red spots on the skin, or sometimes as red patches. Sometimes burning sensation, itching, or pain may accompany it. There may be local colloquial terms (for example: itch/rash, allergy) to refer to this skin rash. Ensure that local colloquial term is included in the translated questionnaire, and use it to probe and find out. For adults, if 'NO/DK/Ref' (No/Don't know/Refused to answer), go to Id10237. For children, if 'NO/DK/Ref', go to Id10238.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">"தோல் தடிப்பு" என்பது வெட்டுக்காயமோ அல்லது சிராய்ப்போ இல்லாத, தோலில் ஏற்படும் ஒரு அசாதாரண மாற்றமாகும். இது பொதுவாகத் தோலில் சிவப்புப் புள்ளிகளாகவோ, அல்லது சில நேரங்களில் சிவந்த திட்டுக்களாகவோ காணப்படும். சில சமயங்களில் இதனுடன் எரிச்சல், அரிப்பு அல்லது வலி இருக்கலாம். தோலில் ஏற்படும் இந்தத் தடிப்பைக் குறிக்க வட்டார வழக்குச் சொற்கள் (உதாரணமாக: சொறி, அலர்ஜி) இருக்கலாம். மொழிபெயர்க்கப்பட்ட வினாத்தாளில் அந்த வட்டார வழக்குச் சொல் சேர்க்கப்பட்டுள்ளதை உறுதிசெய்து, அதைப் பயன்படுத்தி விசாரித்து அறியவும். பெரியவர்களுக்குப் பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" என்றால், Id10237-க்குச் செல்லவும். குழந்தைகளுக்குப் பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" என்றால், Id10238-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
'Skin rash' is an abnormal change on the skin without a cut or abrasion. It usually appears as red spots or sometimes red patches on the skin. Sometimes it may be accompanied by burning, itching, or pain. There may be local terms to refer to this skin rash (for example: itch/eruption, allergy). Ensure that local term is included in the translated questionnaire and use it to inquire. For adults, if the answer is 'No / Don't know / Refused to answer', go to Id10237. For children, if the answer is 'No / Don't know / Refused to answer', go to Id10238.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(Rash)' and untranslated 'NO/DK/Ref' — expand in Tamil per owner rule #18. (BT note: Includes English '(Rash)' and 'NO/DK/Ref'.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M52. `question / Id10268 / guidance_hint`
- **Item:** `question / Id10268 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Long term deficiency of the blood results in a pale, whitish appearance of the lips, tongue, and eye sac. Sometimes it is referred to as thinning of blood. This can be due to chronic blood loss, destruction or decreased production of blood due to infection of cancer. Pale appearance could be recognized and recalled by respondents.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">நீண்ட கால இரத்தக் குறைபாடு (இரத்த சோகை) காரணமாக உதடுகள், நாக்கு மற்றும் கண்ணின் கீழ் பகுதி ஆகியவை வெளுத்து, வெண்மையாகக் காணப்படும். சில நேரங்களில் இது இரத்தம் நீர்த்துப்போதல் என்றும் குறிப்பிடப்படுகிறது. இது தொடர்ச்சியான இரத்த இழப்பு, அல்லது புற்றுநோய் தொற்று காரணமாக இரத்தம் அழிவது அல்லது இரத்தம் உற்பத்தி குறைவது ஆகியவற்றால் ஏற்படலாம். இந்த வெளுத்த தோற்றத்தை பதிலளிப்பவர்களால் எளிதாக அடையாளம் கண்டு நினைவுகூர முடியும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Due to chronic blood deficiency (anaemia), the lips, tongue, and lower part of the eye appear pale and whitish. Sometimes this is also referred to as thinning of the blood. This can be caused by continuous blood loss, or destruction of blood or reduced blood production due to cancer [or] infection. Respondents can easily recognize and recall this pale appearance.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">நீண்ட கால இரத்தக் குறைபாடு (இரத்த சோகை) காரணமாக உதடுகள், நாக்கு மற்றும் கண்ணின் கீழ் இமைப் பகுதி ஆகியவை வெளுத்து, வெண்மையாகக் காணப்படும். சில நேரங்களில் இது இரத்தம் நீர்த்துப்போதல் என்றும் குறிப்பிடப்படுகிறது. இது தொடர்ச்சியான இரத்த இழப்பு, அல்லது கிருமித் தொற்று அல்லது புற்றுநோய் காரணமாக இரத்தம் அழிவது அல்லது இரத்தம் உற்பத்தி குறைவது ஆகியவற்றால் ஏற்படலாம். இந்த வெளுத்த தோற்றத்தைப் பதிலளிப்பவர்களால் எளிதாக அடையாளம் கண்டு நினைவுகூர முடியும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Due to chronic lack of blood (anaemia), the lips, tongue, and lower eyelid area appear pale and whitish. Sometimes this is also referred to as thinning of the blood. This can be caused by continuous blood loss, or destruction of blood or reduced blood production due to infection or cancer. Respondents can easily recognize and recall this pale appearance.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated WHO source typo 'infection of cancer' literally as 'புற்றுநோய் தொற்று காரணமாக' ('due to cancer infection', implying cancer is an infectious disease) instead of 'கிருமித் தொற்று அல்லது புற்றுநோய் காரணமாக' ('due to infection or cancer')! (BT note: Minor missing punctuation/conjunction in 'புற்றுநோய் தொற்று காரணமாக' ('due to cancer infection' instead of 'cancer, infection' or 'cancer or infection').) VA impact: Restores exact clinical symptom/anatomical meaning so lay respondents report accurate clinical signs for physician/algorithmic COD coding.

### M53. `question / Id10273 / guidance_hint`
- **Item:** `question / Id10273 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">In certain infections such as tetanus, the baby loses the ability to suckle. The mother can recognise this and is able to report such a stoppage if asked carefully. Ask only for deceased who were <1 year. If "NO/DK/Ref", skip to Id10277.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ரணஜன்னி (டெட்டனஸ் - தசை இறுக்கத்தை ஏற்படுத்தும் ஒரு தொற்றுநோய்) போன்ற சில கிருமித் தொற்றுகளின் போது, குழந்தை பால் குடிக்கும் திறனை இழந்துவிடுகிறது. தாயால் இதை அடையாளம் காண முடியும், மேலும் கவனமாகக் கேட்டால் பால் குடிப்பதை நிறுத்தியது குறித்து அவரால் கூற முடியும். 1 வயதுக்கும் குறைவாக இருக்கும்போது காலமான குழந்தைகளைப் பற்றி மட்டும் இதைக் கேட்கவும். பதில் "NO/DK/Ref" (இல்லை/தெரியாது/மறுப்பு) எனில், Id10277 கேள்விக்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
During certain infections such as tetanus (tetanus - an infectious disease causing muscle stiffness), the baby loses the ability to suckle/drink milk. The mother can recognize this, and if asked carefully, she can report when feeding stopped. Ask this only about children who died under 1 year of age. If the answer is 'NO/DK/Ref' (No/Don't know/Refusal), go to question Id10277.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ரணஜன்னி (டெட்டனஸ் - தசை இறுக்கத்தை ஏற்படுத்தும் ஒரு தொற்றுநோய்) போன்ற சில கிருமித் தொற்றுகளின் போது, குழந்தை பால் குடிக்கும் திறனை இழந்துவிடுகிறது. தாயால் இதை அடையாளம் காண முடியும், மேலும் கவனமாகக் கேட்டால் பால் குடிப்பதை நிறுத்தியது குறித்து அவரால் கூற முடியும். 1 வயதுக்கும் குறைவாக இருக்கும்போது காலமான குழந்தைகளைப் பற்றி மட்டும் இதைக் கேட்கவும். பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" எனில், Id10277 கேள்விக்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
During certain infections such as tetanus (an infectious disease causing muscle stiffness), the baby loses the ability to suckle milk. The mother can recognize this, and if asked carefully, she can report that the baby stopped suckling milk. Ask this only about babies who died under 1 year of age. If the answer is 'No / Don't know / Refused to answer', go to question Id10277.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '"NO/DK/Ref"' — write in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M54. `question / Id10274_a / guidance_hint`
- **Item:** `question / Id10274_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The number of days after birth the baby stopped sucking is an important indicator to diagnose neonatal tetanus. Probe carefully to get an accurate response. Less than 1 day = “0”. For don’t know, enter “99”. For refuse, enter “88”. Response should be no more than the neonatal age in days at death. If the respondent can’t recall exactly when the baby stopped suckling, prompt and record according to what is medically relevant to capture: if the baby stopped suckling within the first day of life - interviewer to enter 0 days; or if the baby stopped suckling at least by the second day of life – interviewer to enter 3 days</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">குழந்தை பிறந்த எத்தனை நாட்களுக்குப் பிறகு பால் குடிப்பதை நிறுத்தியது என்பது, பிறந்த குழந்தைக்கான ரணஜன்னியைக் (டெட்டனஸ்) கண்டறிவதற்கான ஒரு முக்கியமான அறிகுறியாகும். துல்லியமான பதிலைப் பெற கவனமாக விசாரித்து அறியவும். 1 நாளுக்கும் குறைவு = “0”. தெரியாது என்றால், “99” என உள்ளிடவும். பதிலளிக்க மறுத்தால், “88” என உள்ளிடவும். பதில், குழந்தை காலமானபோது அதற்கு இருந்த நாட்களின் எண்ணிக்கையை விட அதிகமாக இருக்கக்கூடாது. குழந்தை எப்போது பால் குடிப்பதை நிறுத்தியது என்பதை பதிலளிப்பவரால் சரியாக நினைவுகூர முடியாவிட்டால், மருத்துவ ரீதியாகப் பொருத்தமான தகவலைப் பதிவு செய்யுமாறு அவரிடம் கேட்டுப் பதிவு செய்யவும்: குழந்தை பிறந்த முதல் நாளுக்குள்ளேயே பால் குடிப்பதை நிறுத்தியிருந்தால் - நேர்காணல் செய்பவர் 0 நாட்கள் என உள்ளிட வேண்டும்; அல்லது குழந்தை பிறந்த இரண்டாவது நாளுக்குள் பால் குடிப்பதை நிறுத்தியிருந்தால் - நேர்காணல் செய்பவர் 3 நாட்கள் என உள்ளிட வேண்டும்</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
How many days after birth the baby stopped drinking milk is an important indicator for identifying neonatal tetanus. Probe carefully to obtain an accurate answer. Less than 1 day = '0'. If don't know, enter '99'. If refused to answer, enter '88'. The answer must not exceed the number of days old the baby was when it died. If the respondent cannot accurately recall when the baby stopped drinking milk, prompt them and record clinically relevant information: if the baby stopped drinking milk within the first day of birth - interviewer should enter 0 days; or if the baby stopped drinking milk within the second day of birth - interviewer should enter 3 days.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">குழந்தை பிறந்த எத்தனை நாட்களுக்குப் பிறகு தாய்ப்பால் குடிப்பதை நிறுத்தியது என்பது, பிறந்த குழந்தைக்கான ரணஜன்னியைக் (டெட்டனஸ்) கண்டறிவதற்கான ஒரு முக்கியமான அறிகுறியாகும். துல்லியமான பதிலைப் பெற கவனமாக விசாரித்து அறியவும். 1 நாளுக்கும் குறைவு = “0”. தெரியாது என்றால், “99” என உள்ளிடவும். பதிலளிக்க மறுத்தால், “88” என உள்ளிடவும். பதில், குழந்தை இறந்தபோது அதற்கு இருந்த நாட்களின் எண்ணிக்கையை விட அதிகமாக இருக்கக்கூடாது. குழந்தை எப்போது தாய்ப்பால் குடிப்பதை நிறுத்தியது என்பதைப் பதிலளிப்பவரால் சரியாக நினைவுகூர முடியாவிட்டால், மருத்துவ ரீதியாகப் பொருத்தமான தகவலைப் பதிவு செய்யுமாறு அவரிடம் கேட்டுப் பதிவு செய்யவும்: குழந்தை பிறந்த முதல் நாளுக்குள்ளேயே தாய்ப்பால் குடிப்பதை நிறுத்தியிருந்தால் - நேர்காணல் செய்பவர் 0 நாட்கள் என உள்ளிட வேண்டும்; அல்லது குழந்தை பிறந்த இரண்டாவது நாள் அல்லது அதற்குப் பிறகு தாய்ப்பால் குடிப்பதை நிறுத்தியிருந்தால் - நேர்காணல் செய்பவர் 3 நாட்கள் என உள்ளிட வேண்டும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
How many days after birth the baby stopped breastfeeding is an important sign for identifying neonatal tetanus. Probe carefully to obtain an accurate answer. Less than 1 day = '0'. If don't know, enter '99'. If refused to answer, enter '88'. The answer must not exceed the baby's age in days at death. If the respondent cannot accurately recall when the baby stopped breastfeeding, ask them and record what is clinically appropriate: if the baby stopped breastfeeding within the first day of birth - the interviewer should enter 0 days; or if the baby stopped breastfeeding on the second day after birth or later - the interviewer should enter 3 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Clinical threshold error for neonatal tetanus: translated 'at least by the second day of life – enter 3 days' as 'பிறந்த இரண்டாவது நாளுக்குள்' ('WITHIN the second day of birth'), reversing '>= 2nd day of life (2ம் நாள் அல்லது அதற்குப் பிறகு)' into '<= 2nd day'! VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### M55. `question / Id10274_units / guidance_hint`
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
<span style="color:blue">1 வயதுக்கும் குறைவாக இருக்கும்போது காலமான குழந்தைகளைப் பற்றி மட்டும் இதைக் கேட்கவும். குழந்தை பிறந்த எத்தனை நாட்களுக்குப் பிறகு பால் குடிப்பதை நிறுத்தியது என்பது, பிறந்த குழந்தைக்கான ரணஜன்னியைக் (டெட்டனஸ்) கண்டறிவதற்கான ஒரு முக்கியமான அறிகுறியாகும். துல்லியமான பதிலைப் பெற கவனமாக விசாரித்து அறியவும். பதிலுக்கு ஏற்ப சிறந்த அலகைத் தேர்ந்தெடுக்கவும் - நாட்கள் அல்லது மாதங்கள். சரியான பதில் 0-30 நாட்கள் அல்லது 1-11 மாதங்களுக்குள் இருக்க வேண்டும். 1 நாளுக்கும் குறைவாக அல்லது 24 மணிநேரத்திற்கும் குறைவாக இருந்தால், “0” நாட்கள் என உள்ளிடவும். 1 வாரம் = 7 நாட்கள் எனப் பயன்படுத்தவும். பெரும்பாலும் பதில் 12 மாதங்களுக்கும் குறைவாகவே இருக்கும். அளிக்கப்பட்ட பதில் 11 மாதங்களுக்கும் அதிகமாக இருந்தால், அந்தப் பதிலை உறுதிசெய்து, “11” என உள்ளிடவும். குழந்தை எப்போது பால் குடிப்பதை நிறுத்தியது என்பதை பதிலளிப்பவரால் சரியாக நினைவுகூர முடியாவிட்டால், மருத்துவ ரீதியாகப் பொருத்தமான தகவலைப் பதிவு செய்யுமாறு அவரிடம் கேட்டுப் பதிவு செய்யவும். குழந்தை பால் குடிப்பதை நிறுத்தியது:.</span>
<span style="color:blue">● பிறந்த முதல் நாளுக்குள்ளேயே என்றால் - நேர்காணல் செய்பவர் 0 நாட்கள் என உள்ளிட வேண்டும்;.</span>
<span style="color:blue">● குறைந்தபட்சம் பிறந்த இரண்டாவது நாளுக்குள் என்றால் - நேர்காணல் செய்பவர் 3 நாட்கள் என உள்ளிட வேண்டும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Ask this only about children who died under 1 year of age. How many days after birth the baby stopped drinking milk is an important indicator for identifying neonatal tetanus. Probe carefully to obtain an accurate answer. Select the best unit according to the response - days or months. A valid answer must be within 0-30 days or 1-11 months. If less than 1 day or less than 24 hours, enter '0' days. Use 1 week = 7 days. Mostly the answer will be less than 12 months. If the given answer is more than 11 months, confirm that answer and enter '11'. If the respondent cannot accurately recall when the baby stopped drinking milk, prompt them and record clinically relevant information. The baby stopped drinking milk: ● If within the first day of birth - interviewer should enter 0 days; ● If at least within the second day of birth - interviewer should enter 3 days.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">1 வயதுக்கும் குறைவாக இருக்கும்போது இறந்த குழந்தைகளைப் பற்றி மட்டும் இதைக் கேட்கவும். குழந்தை பிறந்த எத்தனை நாட்களுக்குப் பிறகு தாய்ப்பால் குடிப்பதை நிறுத்தியது என்பது, பிறந்த குழந்தைக்கான ரணஜன்னியைக் (டெட்டனஸ்) கண்டறிவதற்கான ஒரு முக்கியமான அறிகுறியாகும். துல்லியமான பதிலைப் பெற கவனமாக விசாரித்து அறியவும். பதிலுக்கு ஏற்ப சிறந்த அலகைத் தேர்ந்தெடுக்கவும் - நாட்கள் அல்லது மாதங்கள். சரியான பதில் 0-30 நாட்கள் அல்லது 1-11 மாதங்களுக்குள் இருக்க வேண்டும். 1 நாளுக்கும் குறைவாக அல்லது 24 மணிநேரத்திற்கும் குறைவாக இருந்தால், “0” நாட்கள் என உள்ளிடவும். 1 வாரம் = 7 நாட்கள் எனப் பயன்படுத்தவும். பெரும்பாலும் பதில் 12 மாதங்களுக்கும் குறைவாகவே இருக்கும். அளிக்கப்பட்ட பதில் 11 மாதங்களுக்கும் அதிகமாக இருந்தால், அந்தப் பதிலை உறுதிசெய்து, “11” என உள்ளிடவும். குழந்தை எப்போது தாய்ப்பால் குடிப்பதை நிறுத்தியது என்பதைப் பதிலளிப்பவரால் சரியாக நினைவுகூர முடியாவிட்டால், மருத்துவ ரீதியாகப் பொருத்தமான தகவலைப் பதிவு செய்யுமாறு அவரிடம் கேட்டுப் பதிவு செய்யவும். குழந்தை தாய்ப்பால் குடிப்பதை நிறுத்தியது:</span>
<span style="color:blue">● பிறந்த முதல் நாளுக்குள்ளேயே என்றால் - நேர்காணல் செய்பவர் 0 நாட்கள் என உள்ளிட வேண்டும்;</span>
<span style="color:blue">● பிறந்த இரண்டாவது நாள் அல்லது அதற்குப் பிறகு என்றால் - நேர்காணல் செய்பவர் 3 நாட்கள் என உள்ளிட வேண்டும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Ask this only about babies who died under 1 year of age. How many days after birth the baby stopped breastfeeding is an important sign for identifying neonatal tetanus. Probe carefully to obtain an accurate answer. Select the best unit according to the answer - days or months. A valid answer should be within 0-30 days or 1-11 months. If less than 1 day or less than 24 hours, enter '0' days. Use 1 week = 7 days. Usually the answer will be less than 12 months. If the given answer is more than 11 months, confirm the answer and enter '11'. If the respondent cannot accurately recall when the baby stopped breastfeeding, ask them and record what is clinically appropriate. The baby stopped breastfeeding: ● Within the first day of birth - interviewer should enter 0 days; ● On the second day of birth or later - interviewer should enter 3 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contradictory clinical threshold: 'குறைந்தபட்சம் பிறந்த இரண்டாவது நாளுக்குள்' ('at least within the second day') instead of 'இரண்டாம் நாள் அல்லது அதற்குப் பிறகு' ('on or after the second day of life -> enter 3 days'), plus doubled punctuation ':.' / ';.'. VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### M56. `question / Id10281 / guidance_hint`
- **Item:** `question / Id10281 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Unconsciousness means the complete inability to arouse the neonate with no movement except for breathing. The child does not respond even to physical stimuli including pain. Sick neonates could be sleeping for long periods, but need to check if they could not be aroused even for feeding. The identification of unconsciousness is largely in regard to its suggestion of brain or central nervous system disease or disorder. A short period of unconsciousness usually precedes death. In the case of neonates, delineating unconsciousness as a specific symptom of brain or nervous system involvement is difficult. If "NO/DK/Ref" to Id10281, skip to Id10284</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">சுயநினைவற்ற நிலை என்பது மூச்சு விடுவதைத் தவிர வேறு எந்த அசைவும் இல்லாமல், பிறந்த குழந்தையை எழுப்பவே முடியாத நிலையைக் குறிக்கிறது. வலி உள்ளிட்ட உடலைத் தொட்டு எழுப்பும் முயற்சிகளுக்குக் கூட குழந்தை எதிர்வினை ஆற்றாது. உடல்நலம் சரியில்லாத பச்சிளம் குழந்தைகள் நீண்ட நேரம் தூங்கக்கூடும், ஆனால் பால் கொடுப்பதற்காகக் கூட அவர்களை எழுப்ப முடியவில்லையா என்பதைச் சரிபார்க்க வேண்டும். சுயநினைவற்ற நிலையைக் கண்டறிவது என்பது பெரும்பாலும் மூளை அல்லது நரம்பு மண்டல நோய் அல்லது பாதிப்பைக் குறிப்பதாக அமைகிறது. பொதுவாக இறப்பதற்கு முன் சிறிது நேரம் சுயநினைவற்ற நிலை ஏற்படும். பச்சிளம் குழந்தைகளைப் பொறுத்தவரை, சுயநினைவற்ற நிலையை மூளை அல்லது நரம்பு மண்டலப் பாதிப்பின் குறிப்பிட்ட அறிகுறியாகத் தனியாகப் பிரித்துக் காட்டுவது கடினம். Id10281-க்கு "NO/DK/Ref" (இல்லை/தெரியாது/பதிலளிக்க மறுப்பு) எனப் பதிலளித்தால், Id10284-க்குச் செல்லவும்</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Unconsciousness refers to a state where the newborn baby cannot be awakened at all, with no movement other than breathing. The baby will not respond even to physical attempts to wake it, including pain. Unwell neonates may sleep for long periods, so one must check whether they could not be awakened even for feeding milk. Identifying unconsciousness mostly points to brain or nervous system disease or damage. Generally, unconsciousness occurs shortly before death. For neonates, it is difficult to isolate unconsciousness as a specific sign of brain or nervous system damage. If answered 'NO/DK/Ref' (No/Don't know/Refused to answer) to Id10281, go to Id10284.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">சுயநினைவற்ற நிலை என்பது மூச்சு விடுவதைத் தவிர வேறு எந்த அசைவும் இல்லாமல், பிறந்த குழந்தையை எழுப்பவே முடியாத நிலையைக் குறிக்கிறது. வலி உள்ளிட்ட உடலைத் தொட்டு எழுப்பும் முயற்சிகளுக்குக் கூட குழந்தை எதிர்வினை ஆற்றாது. உடல்நலம் சரியில்லாத பச்சிளம் குழந்தைகள் நீண்ட நேரம் தூங்கக்கூடும், ஆனால் பால் கொடுப்பதற்காகக் கூட அவர்களை எழுப்ப முடியவில்லையா என்பதைச் சரிபார்க்க வேண்டும். சுயநினைவற்ற நிலையைக் கண்டறிவது என்பது பெரும்பாலும் மூளை அல்லது நரம்பு மண்டல நோய் அல்லது பாதிப்பைக் குறிப்பதாக அமைகிறது. பொதுவாக இறப்பதற்கு முன் சிறிது நேரம் சுயநினைவற்ற நிலை ஏற்படும். பச்சிளம் குழந்தைகளைப் பொறுத்தவரை, சுயநினைவற்ற நிலையை மூளை அல்லது நரம்பு மண்டலப் பாதிப்பின் குறிப்பிட்ட அறிகுறியாகத் தனியாகப் பிரித்துக் காட்டுவது கடினம். Id10281-க்கு "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" எனப் பதிலளித்தால், Id10284-க்குச் செல்லவும்</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Unconsciousness/unresponsiveness refers to a state in which a newborn cannot be woken up at all, with no movement other than breathing. The baby does not respond even to attempts to wake them by touching the body, including painful stimuli. Sick newborns may sleep for long periods, so check whether they could not be woken up even for feeding. Identifying unconsciousness often points to brain or nervous system disease or damage. Usually unconsciousness occurs shortly before death. In newborns, it is difficult to isolate unconsciousness as a specific symptom of brain or nervous system damage. If answered 'No / Don't know / Refused to answer' to Id10281, go to Id10284.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '"NO/DK/Ref"' — write in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M57. `question / Id10282 / guidance_hint`
- **Item:** `question / Id10282 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Unconsciousness means the complete inability to arouse the neonate with no movement except for breathing. The child does not respond even to physical stimuli including pain. Sick neonates could be sleeping for long periods, but need to check if they could not be aroused even for feeding. The identification of unconsciousness is largely in regard to its suggestion of brain or central nervous system disease or disorder. A short period of unconsciousness usually precedes death. In the case of neonates, delineating unconsciousness as a specific symptom of brain or nervous system involvement is difficult. If "YES" to Id10282, skip to Id10284.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">சுயநினைவற்ற நிலை என்பது மூச்சு விடுவதைத் தவிர வேறு எந்த அசைவும் இல்லாமல், பிறந்த குழந்தையை எழுப்பவே முடியாத நிலையைக் குறிக்கிறது. வலி உள்ளிட்ட உடலைத் தொட்டு எழுப்பும் முயற்சிகளுக்குக் கூட குழந்தை எதிர்வினை ஆற்றாது. உடல்நலம் சரியில்லாத பச்சிளம் குழந்தைகள் நீண்ட நேரம் தூங்கக்கூடும், ஆனால் பால் கொடுப்பதற்காகக் கூட அவர்களை எழுப்ப முடியவில்லையா என்பதைச் சரிபார்க்க வேண்டும். சுயநினைவற்ற நிலையைக் கண்டறிவது என்பது பெரும்பாலும் மூளை அல்லது நரம்பு மண்டல நோய் அல்லது பாதிப்பைக் குறிப்பதாக அமைகிறது. பொதுவாக இறப்பதற்கு முன் சிறிது நேரம் சுயநினைவற்ற நிலை ஏற்படும். பச்சிளம் குழந்தைகளைப் பொறுத்தவரை, சுயநினைவற்ற நிலையை மூளை அல்லது நரம்பு மண்டலப் பாதிப்பின் குறிப்பிட்ட அறிகுறியாகத் தனியாகப் பிரித்துக் காட்டுவது கடினம். Id10282-க்கு "YES" (ஆம்) எனப் பதிலளித்தால், Id10284-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Unconsciousness refers to a state where the newborn baby cannot be awakened at all, with no movement other than breathing. The baby will not respond even to physical attempts to wake it, including pain. Unwell neonates may sleep for long periods, so one must check whether they could not be awakened even for feeding milk. Identifying unconsciousness mostly points to brain or nervous system disease or damage. Generally, unconsciousness occurs shortly before death. For neonates, it is difficult to isolate unconsciousness as a specific sign of brain or nervous system damage. If answered 'YES' (Yes) to Id10282, go to Id10284.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">சுயநினைவற்ற நிலை என்பது மூச்சு விடுவதைத் தவிர வேறு எந்த அசைவும் இல்லாமல், பிறந்த குழந்தையை எழுப்பவே முடியாத நிலையைக் குறிக்கிறது. வலி உள்ளிட்ட உடலைத் தொட்டு எழுப்பும் முயற்சிகளுக்குக் கூட குழந்தை எதிர்வினை ஆற்றாது. உடல்நலம் சரியில்லாத பச்சிளம் குழந்தைகள் நீண்ட நேரம் தூங்கக்கூடும், ஆனால் பால் கொடுப்பதற்காகக் கூட அவர்களை எழுப்ப முடியவில்லையா என்பதைச் சரிபார்க்க வேண்டும். சுயநினைவற்ற நிலையைக் கண்டறிவது என்பது பெரும்பாலும் மூளை அல்லது நரம்பு மண்டல நோய் அல்லது பாதிப்பைக் குறிப்பதாக அமைகிறது. பொதுவாக இறப்பதற்கு முன் சிறிது நேரம் சுயநினைவற்ற நிலை ஏற்படும். பச்சிளம் குழந்தைகளைப் பொறுத்தவரை, சுயநினைவற்ற நிலையை மூளை அல்லது நரம்பு மண்டலப் பாதிப்பின் குறிப்பிட்ட அறிகுறியாகத் தனியாகப் பிரித்துக் காட்டுவது கடினம். Id10282-க்கு "ஆம்" எனப் பதிலளித்தால், Id10284-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Unconsciousness/unresponsiveness refers to a state in which a newborn cannot be woken up at all, with no movement other than breathing. The baby does not respond even to attempts to wake them by touching the body, including painful stimuli. Sick newborns may sleep for long periods, so check whether they could not be woken up even for feeding. Identifying unconsciousness often points to brain or nervous system disease or damage. Usually unconsciousness occurs shortly before death. In newborns, it is difficult to isolate unconsciousness as a specific symptom of brain or nervous system damage. If answered 'Yes' to Id10282, go to Id10284.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '"YES"' — write in Tamil per owner rule #18. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M58. `question / Id10283 / guidance_hint`
- **Item:** `question / Id10283 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Unconsciousness means the complete inability to arouse the neonate with no movement except for breathing. The child does not respond even to physical stimuli including pain. Sick neonates could be sleeping for long periods, but need to check if they could not be aroused even for feeding. The identification of unconsciousness is largely in regard to its suggestion of brain or central nervous system disease or disorder. A short period of unconsciousness usually precedes death. In the case of neonates, delineating unconsciousness as a specific symptom of brain or nervous system involvement is difficult. If "NO/DK/Ref" to Id10281, skip to Id10284. If "YES" to Id10282, skip to Id10284.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">சுயநினைவற்ற நிலை என்பது மூச்சு விடுவதைத் தவிர வேறு எந்த அசைவும் இல்லாமல், பிறந்த குழந்தையை எழுப்பவே முடியாத நிலையைக் குறிக்கிறது. வலி உள்ளிட்ட உடலைத் தொட்டு எழுப்பும் முயற்சிகளுக்குக் கூட குழந்தை எதிர்வினை ஆற்றாது. உடல்நலம் சரியில்லாத பச்சிளம் குழந்தைகள் நீண்ட நேரம் தூங்கக்கூடும், ஆனால் பால் கொடுப்பதற்காகக் கூட அவர்களை எழுப்ப முடியவில்லையா என்பதைச் சரிபார்க்க வேண்டும். சுயநினைவற்ற நிலையைக் கண்டறிவது என்பது பெரும்பாலும் மூளை அல்லது நரம்பு மண்டல நோய் அல்லது பாதிப்பைக் குறிப்பதாக அமைகிறது. பொதுவாக இறப்பதற்கு முன் சிறிது நேரம் சுயநினைவற்ற நிலை ஏற்படும். பச்சிளம் குழந்தைகளைப் பொறுத்தவரை, சுயநினைவற்ற நிலையை மூளை அல்லது நரம்பு மண்டலப் பாதிப்பின் குறிப்பிட்ட அறிகுறியாகத் தனியாகப் பிரித்துக் காட்டுவது கடினம். Id10281-க்கு "NO/DK/Ref" (இல்லை/தெரியாது/பதிலளிக்க மறுப்பு) எனப் பதிலளித்தால், Id10284-க்குச் செல்லவும். Id10282-க்கு "YES" (ஆம்) எனப் பதிலளித்தால், Id10284-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Unconsciousness refers to a state where the newborn baby cannot be awakened at all, with no movement other than breathing. The baby will not respond even to physical attempts to wake it, including pain. Unwell neonates may sleep for long periods, so one must check whether they could not be awakened even for feeding milk. Identifying unconsciousness mostly points to brain or nervous system disease or damage. Generally, unconsciousness occurs shortly before death. For neonates, it is difficult to isolate unconsciousness as a specific sign of brain or nervous system damage. If answered 'NO/DK/Ref' (No/Don't know/Refused to answer) to Id10281, go to Id10284. If answered 'YES' (Yes) to Id10282, go to Id10284.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">சுயநினைவற்ற நிலை என்பது மூச்சு விடுவதைத் தவிர வேறு எந்த அசைவும் இல்லாமல், பிறந்த குழந்தையை எழுப்பவே முடியாத நிலையைக் குறிக்கிறது. வலி உள்ளிட்ட உடலைத் தொட்டு எழுப்பும் முயற்சிகளுக்குக் கூட குழந்தை எதிர்வினை ஆற்றாது. உடல்நலம் சரியில்லாத பச்சிளம் குழந்தைகள் நீண்ட நேரம் தூங்கக்கூடும், ஆனால் பால் கொடுப்பதற்காகக் கூட அவர்களை எழுப்ப முடியவில்லையா என்பதைச் சரிபார்க்க வேண்டும். சுயநினைவற்ற நிலையைக் கண்டறிவது என்பது பெரும்பாலும் மூளை அல்லது நரம்பு மண்டல நோய் அல்லது பாதிப்பைக் குறிப்பதாக அமைகிறது. பொதுவாக இறப்பதற்கு முன் சிறிது நேரம் சுயநினைவற்ற நிலை ஏற்படும். பச்சிளம் குழந்தைகளைப் பொறுத்தவரை, சுயநினைவற்ற நிலையை மூளை அல்லது நரம்பு மண்டலப் பாதிப்பின் குறிப்பிட்ட அறிகுறியாகத் தனியாகப் பிரித்துக் காட்டுவது கடினம். Id10281-க்கு "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" எனப் பதிலளித்தால், Id10284-க்குச் செல்லவும். Id10282-க்கு "ஆம்" எனப் பதிலளித்தால், Id10284-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Unconsciousness/unresponsiveness refers to a state in which a newborn cannot be woken up at all, with no movement other than breathing. The baby does not respond even to attempts to wake them by touching the body, including painful stimuli. Sick newborns may sleep for long periods, so check whether they could not be woken up even for feeding. Identifying unconsciousness often points to brain or nervous system disease or damage. Usually unconsciousness occurs shortly before death. In newborns, it is difficult to isolate unconsciousness as a specific symptom of brain or nervous system damage. If answered 'No / Don't know / Refused to answer' to Id10281, go to Id10284. If answered 'Yes' to Id10282, go to Id10284.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '"NO/DK/Ref"' and '"YES"' — write in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M59. `question / Id10296 / guidance_hint`
- **Item:** `question / Id10296 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question is to confirm whether the deceased had attained puberty/menarche, with monthly cycles of bleeding from the womb. If “yes”, the cause of her death could potentially be linked to pregnancy-related conditions. Some probing or clarification may be necessary if the deceased was very young (e.g. 12–15 years); otherwise in most instances, this question would be straightforward with a straightforward response. If the answer is “NO”, please ensure that there was no chance that the deceased had recently been pregnant. If "NO/DK/Ref", then skip to Id10301.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">காலமானவர் கருப்பையிலிருந்து மாதாந்திர இரத்தப்போக்குடன் (மாதவிடாய்) பூப்படைந்தாரா/வயதுக்கு வந்தாரா என்பதை உறுதிப்படுத்துவதே இக்கேள்வியின் நோக்கமாகும். பதில் “ஆம்” எனில், அவரது இறப்புக்கான காரணம் கர்ப்பம் தொடர்பான பிரச்சனைகளுடன் தொடர்புடையதாக இருக்க வாய்ப்புள்ளது. காலமானவர் மிகவும் சிறிய வயதினராக (உதாரணமாக 12-15 வயது) இருந்தால், கூடுதல் கேள்விகள் கேட்டு தெளிவுபடுத்த வேண்டியிருக்கலாம்; மற்றபடி பெரும்பாலான சந்தர்ப்பங்களில், இக்கேள்விக்கு நேரடியான பதிலே கிடைக்கும். பதில் “இல்லை” எனில், காலமானவர் சமீபத்தில் கர்ப்பமாக இருந்திருக்க வாய்ப்பே இல்லை என்பதை தயவுசெய்து உறுதிப்படுத்திக் கொள்ளவும். பதில் "NO/DK/Ref" ஆக இருந்தால், Id10301-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
The purpose of this question is to confirm whether the deceased had reached menarche/puberty with monthly bleeding from the uterus (menstruation). If the answer is 'Yes', her cause of death could potentially be related to pregnancy-related complications. If the deceased was very young (for example 12-15 years old), additional probing questions may be needed for clarification; otherwise in most cases, a direct answer will be obtained for this question. If the answer is 'No', please make sure that there is no possibility that the deceased was recently pregnant. If the answer is 'NO/DK/Ref', go to Id10301.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">காலமானவர் கருப்பையிலிருந்து மாதாந்திர இரத்தப்போக்குடன் (மாதவிடாய்) பூப்படைந்தாரா/வயதுக்கு வந்தாரா என்பதை உறுதிப்படுத்துவதே இக்கேள்வியின் நோக்கமாகும். பதில் “ஆம்” எனில், அவரது இறப்புக்கான காரணம் கர்ப்பம் தொடர்பான பிரச்சனைகளுடன் தொடர்புடையதாக இருக்க வாய்ப்புள்ளது. காலமானவர் மிகவும் சிறிய வயதினராக (உதாரணமாக 12-15 வயது) இருந்தால், கூடுதல் கேள்விகள் கேட்டு தெளிவுபடுத்த வேண்டியிருக்கலாம்; மற்றபடி பெரும்பாலான சந்தர்ப்பங்களில், இக்கேள்விக்கு நேரடியான பதிலே கிடைக்கும். பதில் “இல்லை” எனில், காலமானவர் சமீபத்தில் கர்ப்பமாக இருந்திருக்க வாய்ப்பே இல்லை என்பதை தயவுசெய்து உறுதிப்படுத்திக் கொள்ளவும். பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" ஆக இருந்தால், Id10301-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
The purpose of this question is to confirm whether the deceased had reached puberty/menarche with monthly bleeding from the uterus (menstruation). If the answer is 'Yes', her cause of death could potentially be related to pregnancy-related complications. If the deceased was very young (e.g., 12-15 years old), extra probing may be required to clarify; otherwise in most cases a straightforward answer will be obtained. If the answer is 'No', please confirm that there is no chance the deceased was recently pregnant. If the answer is 'No / Don't know / Refused to answer', go to Id10301.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated English '"NO/DK/Ref"' without Tamil words — expand in Tamil per owner rule #18! (BT note: Retains 'NO/DK/Ref' in English.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M60. `question / Id10299 / guidance_hint`
- **Item:** `question / Id10299 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question is relevant for women who may have experienced the natural menopause, or stoppage of regular monthly cycles of bleeding that happens during late adulthood. There may be a local language term or phrase for menopause, which should be used in the translated version of the questionnaire, and use the local term to probe. If the deceased has attained menopause, one could exclude the possibility of pregnancy related deaths. If the response is "YES", go to Id10300. If "NO/DK/Ref", go to Id10301.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">வயதான காலத்தில் இயற்கையாகவே மாதாந்திர இரத்தப்போக்கு (மாதவிடாய்) முற்றிலும் நின்றுபோன பெண்களுக்கு இக்கேள்வி பொருத்தமானதாகும். மாதவிடாய் முற்றிலும் நின்றுபோவதற்கு (மெனோபாஸ்) உள்ளூர் வழக்குச் சொல் ஏதேனும் இருக்கலாம், அதை மொழிபெயர்ப்பில் பயன்படுத்தி, விசாரித்து தெளிவுபெறவும். காலமானவருக்கு மாதவிடாய் முற்றிலும் நின்றுபோயிருந்தால், கர்ப்பம் தொடர்பான இறப்புக்கான வாய்ப்பை நாம் தவிர்த்துவிடலாம். பதில் "YES" எனில், Id10300-க்குச் செல்லவும். "NO/DK/Ref" எனில், Id10301-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
This question applies to women whose monthly bleeding (menstruation) stopped completely and naturally in older age. There may be some local colloquial term for complete cessation of menstruation (menopause); use it in the translation and probe for clarity. If menstruation had completely stopped in the deceased, we can rule out the possibility of a pregnancy-related death. If the answer is 'YES', go to Id10300. If 'NO/DK/Ref', go to Id10301.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">வயதான காலத்தில் இயற்கையாகவே மாதாந்திர இரத்தப்போக்கு (மாதவிடாய்) முற்றிலும் நின்றுபோன பெண்களுக்கு இக்கேள்வி பொருத்தமானதாகும். மாதவிடாய் முற்றிலும் நின்றுபோவதற்கு (மெனோபாஸ்) உள்ளூர் வழக்குச் சொல் ஏதேனும் இருக்கலாம், அதை மொழிபெயர்ப்பில் பயன்படுத்தி, விசாரித்து தெளிவுபெறவும். காலமானவருக்கு மாதவிடாய் முற்றிலும் நின்றுபோயிருந்தால், கர்ப்பம் தொடர்பான இறப்புக்கான வாய்ப்பை நாம் தவிர்த்துவிடலாம். பதில் "ஆம்" எனில், Id10300-க்குச் செல்லவும். "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" எனில், Id10301-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
This question applies to women whose monthly bleeding (menstruation) stopped completely and naturally in older age. There may be a local term for menstruation stopping completely (menopause); use it in the translation and probe to clarify. If the deceased's menstruation had stopped completely, we can rule out pregnancy-related death. If the answer is 'Yes', go to Id10300. If 'No / Don't know / Refused to answer', go to Id10301.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated English '"YES"' and '"NO/DK/Ref"' without Tamil words — expand in Tamil per owner rule #18! (BT note: Includes transliterated '(மெனோபாஸ்)' (menopause) and retains 'YES' / 'NO/DK/Ref' in English.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M61. `question / Id10301 / guidance_hint`
- **Item:** `question / Id10301 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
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
<span style="color:blue">அவர் இறப்பதற்கு முந்தைய வாரத்தில் பிறப்புறுப்பிலிருந்து ஏற்பட்ட அதிக இரத்தப்போக்கு, அவரது இறுதி நோயோடு தொடர்புடையதாக இருக்கலாம். இந்த அதிக இரத்தப்போக்கு கர்ப்பம், பிரசவ வலி, பிரசவம் ஆகியவற்றோடு தொடர்புடையதாக இருக்கலாம் அல்லது இவற்றில் எதனுடனும் தொடர்பு இல்லாததாகவும் இருக்கலாம். எதுவாக இருந்தாலும், அவர் இறப்பதற்கு முந்தைய வாரத்தில் ஏற்பட்ட பிறப்புறுப்பு இரத்தப்போக்கு குறித்த பதிலை இங்கே பதிவு செய்யவும். பிரசவத்தின் போதும் அதற்குப் பிறகும் இயற்கையாகவே ஓரளவுக்கு இரத்தப்போக்கு ஏற்படும், இது பொதுவாக பிரசவம் பார்ப்பவர்களால் நிலையான வழிமுறைகள் மூலம் கட்டுப்படுத்தப்படுகிறது. எளிதில் கட்டுப்படுத்தப்படாமல், தொடர்ந்து பல மணிநேரம் நீடிக்கும் இரத்தப்போக்கு அதிகப்படியானதாகக் கருதப்படலாம். பிரசவம் பார்த்த மருத்துவக் குழுவினர் இதைப்பற்றி குடும்ப உறுப்பினர்களிடம் குறிப்பிட்டிருக்கலாம், குறிப்பாக பிரசவத்திற்குப் பிந்தைய வாரத்தில் இது நிகழ்ந்ததை அவர்கள் நினைவுகூர வாய்ப்புள்ளது. மற்றொரு புறம், எந்த வயதிலும் கர்ப்பம் அல்லது பிரசவத்துடன் தொடர்பு இல்லாத அதிக இரத்தப்போக்கும் ஏற்படலாம். மாதவிடாய் இரத்தப்போக்கைப் பொறுத்தவரை, ஒரு பெண்ணுக்கு 7 நாட்களுக்கு மேல் (1 வாரம்) இரத்தப்போக்கு இருந்தால் அல்லது ஒரு நாளைக்கு ஆறுக்கும் மேற்பட்ட சானிட்டரி பேடுகள் (இரத்தத்தை உறிஞ்சும் பஞ்சுகள்) முழுமையாக நனையும் அளவுக்குப் பயன்படுத்தினால் அது அதிகப்படியானதாகக் கருதப்படலாம். "அதிகப்படியானது" என்ற வார்த்தையையும், அவர் இறப்பதற்கு முந்தைய சில நாட்களில் இது நிகழ்ந்ததா என்பதையும் தெளிவுபடுத்தி, அதற்கேற்ப பதிலைப் பதிவு செய்யவும்.</span>
<span style="color:blue">குறிப்பு:</span>
<span style="color:blue">● ஒருபோதும் மாதவிடாய் ஏற்பட்டதில்லை என்று கூறப்பட்ட பெண்களுக்கு (அதாவது, Id10296=NO), Id10305-க்குச் செல்லவும். இது பிரசவ கால இறப்பு அல்ல என்பதை உறுதிப்படுத்தவும், Id10296 கேள்விக்குத் தவறான எதிர்மறைப் பதில்கள் வருவதைத் தவிர்க்கவும் Id10305-10308 வரையிலான கேள்விகள் கேட்கப்படுகின்றன.</span>
<span style="color:blue">● மாதவிடாய் நின்றுவிட்டதாகக் கூறப்பட்ட 50 வயது அல்லது அதற்கு மேற்பட்ட பெண்களுக்கு (அதாவது, Id10299=YES), Id10301-ஐத் தொடர்ந்து Id10340-க்குச் செல்லவும்.</span>
<span style="color:blue">● மாதவிடாய் நின்றுவிட்டதாகக் கூறப்பட்ட 40 முதல் 50 வயது வரையிலான பெண்களுக்கு (அதாவது, Id10299=YES), Id10305-க்குச் செல்லவும். இது பிரசவ கால இறப்பு அல்ல என்பதை உறுதிப்படுத்தவும், Id10299 கேள்விக்குத் தவறான நேர்மறைப் பதில்கள் வருவதைத் தவிர்க்கவும் Id10305-10308 வரையிலான கேள்விகள் கேட்கப்படுகின்றன.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Excessive bleeding from the genital tract during the week prior to her death may be related to her final illness. This heavy bleeding may be related to pregnancy, labour pain, or delivery, or may be unrelated to any of these. Either way, record the answer here regarding vaginal bleeding occurring in the week prior to her death. Some degree of bleeding occurs naturally during and after delivery, which is normally controlled by birth attendants using standard procedures. Bleeding that is not easily controlled and continues for many hours can be considered excessive. The medical team attending the delivery may have mentioned this to family members, and they are likely to remember it especially if it occurred in the week after delivery. On the other hand, excessive bleeding unrelated to pregnancy or delivery can also occur at any age. Regarding menstrual bleeding, if a woman bleeds for more than 7 days (1 week) or uses more than six fully soaked sanitary pads (blood-absorbing cotton pads) per day, it can be considered excessive. Clarify the word 'excessive' and whether this occurred in the few days prior to her death, and record the answer accordingly. Note: ● For women reported never to have menstruated (i.e., Id10296=NO), go to Id10305. Questions Id10305-10308 are asked to confirm that this is not a maternal/pregnancy-related death and to avoid false-negative answers to question Id10296. ● For women aged 50 years or older reported to have reached menopause (i.e., Id10299=YES), following Id10301 go to Id10340. ● For women aged 40 to 50 years reported to have reached menopause (i.e., Id10299=YES), go to Id10305. Questions Id10305-10308 are asked to confirm that this is not a maternal/pregnancy-related death and to avoid false-positive answers to question Id10299.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">அவர் இறப்பதற்கு முந்தைய வாரத்தில் பிறப்புறுப்பிலிருந்து ஏற்பட்ட அதிக இரத்தப்போக்கு, அவரது இறுதி நோயோடு தொடர்புடையதாக இருக்கலாம். இந்த அதிக இரத்தப்போக்கு கர்ப்பம், பிரசவ வலி, பிரசவம் ஆகியவற்றோடு தொடர்புடையதாக இருக்கலாம் அல்லது இவற்றில் எதனுடனும் தொடர்பு இல்லாததாகவும் இருக்கலாம். எதுவாக இருந்தாலும், அவர் இறப்பதற்கு முந்தைய வாரத்தில் ஏற்பட்ட பிறப்புறுப்பு இரத்தப்போக்கு குறித்த பதிலை இங்கே பதிவு செய்யவும். பிரசவத்தின் போதும் அதற்குப் பிறகும் இயற்கையாகவே ஓரளவுக்கு இரத்தப்போக்கு ஏற்படும், இது பொதுவாக பிரசவம் பார்ப்பவர்களால் நிலையான வழிமுறைகள் மூலம் கட்டுப்படுத்தப்படுகிறது. எளிதில் கட்டுப்படுத்தப்படாமல், தொடர்ந்து பல மணிநேரம் நீடிக்கும் இரத்தப்போக்கு அதிகப்படியானதாகக் கருதப்படலாம். பிரசவம் பார்த்த மருத்துவக் குழுவினர் இதைப்பற்றி குடும்ப உறுப்பினர்களிடம் குறிப்பிட்டிருக்கலாம், குறிப்பாக பிரசவத்திற்குப் பிந்தைய வாரத்தில் இது நிகழ்ந்ததை அவர்கள் நினைவுகூர வாய்ப்புள்ளது. மற்றொரு புறம், எந்த வயதிலும் கர்ப்பம் அல்லது பிரசவத்துடன் தொடர்பு இல்லாத அதிக இரத்தப்போக்கும் ஏற்படலாம். மாதவிடாய் இரத்தப்போக்கைப் பொறுத்தவரை, ஒரு பெண்ணுக்கு 7 நாட்களுக்கு மேல் (1 வாரம்) இரத்தப்போக்கு இருந்தால் அல்லது ஒரு நாளைக்கு ஆறுக்கும் மேற்பட்ட சானிட்டரி பேடுகள் (இரத்தத்தை உறிஞ்சும் பஞ்சுகள்) முழுமையாக நனையும் அளவுக்குப் பயன்படுத்தினால் அது அதிகப்படியானதாகக் கருதப்படலாம். "அதிகப்படியானது" என்ற வார்த்தையையும், அவர் இறப்பதற்கு முந்தைய சில நாட்களில் இது நிகழ்ந்ததா என்பதையும் தெளிவுபடுத்தி, அதற்கேற்ப பதிலைப் பதிவு செய்யவும்.</span>
<span style="color:blue">குறிப்பு:</span>
<span style="color:blue">● ஒருபோதும் மாதவிடாய் ஏற்பட்டதில்லை என்று கூறப்பட்ட பெண்களுக்கு (அதாவது, Id10296=இல்லை), Id10305-க்குச் செல்லவும். இது பிரசவ கால இறப்பு அல்ல என்பதை உறுதிப்படுத்தவும், Id10296 கேள்விக்குத் தவறான எதிர்மறைப் பதில்கள் வருவதைத் தவிர்க்கவும் Id10305-10308 வரையிலான கேள்விகள் கேட்கப்படுகின்றன.</span>
<span style="color:blue">● மாதவிடாய் நின்றுவிட்டதாகக் கூறப்பட்ட 50 வயது அல்லது அதற்கு மேற்பட்ட பெண்களுக்கு (அதாவது, Id10299=ஆம்), Id10301-ஐத் தொடர்ந்து Id10340-க்குச் செல்லவும்.</span>
<span style="color:blue">● மாதவிடாய் நின்றுவிட்டதாகக் கூறப்பட்ட 40 முதல் 50 வயது வரையிலான பெண்களுக்கு (அதாவது, Id10299=ஆம்), Id10305-க்குச் செல்லவும். இது பிரசவ கால இறப்பு அல்ல என்பதை உறுதிப்படுத்தவும், Id10299 கேள்விக்குத் தவறான நேர்மறைப் பதில்கள் வருவதைத் தவிர்க்கவும் Id10305-10308 வரையிலான கேள்விகள் கேட்கப்படுகின்றன.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Heavy vaginal bleeding in the week before she died may be related to her final illness. This heavy bleeding could be related to pregnancy, labour pain, or delivery, or unrelated to any of these. Either way, record here the answer regarding vaginal bleeding in the week before she died. Some bleeding naturally occurs during and after delivery, which is normally controlled by birth attendants through standard measures. Bleeding that is not easily controlled and continues for several hours can be considered excessive. The medical team attending the birth may have mentioned this to family members, and they are likely to recall it especially if it happened in the week after delivery. On the other hand, excessive bleeding unrelated to pregnancy or delivery can also occur at any age. For menstrual bleeding, if a woman bleeds for more than 7 days (1 week) or uses more than six fully soaked sanitary pads (absorbent cotton pads) per day, it can be considered excessive. Clarify the word 'excessive' and whether it happened in the few days before she died, and record the answer accordingly. Note: ● For women reported never to have menstruated (i.e., Id10296=No), go to Id10305. Questions Id10305-10308 are asked to confirm it is not a maternal death and to avoid false negatives on Id10296. ● For women aged 50 or above whose menstruation stopped (i.e., Id10299=Yes), after Id10301 go to Id10340. ● For women aged 40 to 50 whose menstruation stopped (i.e., Id10299=Yes), go to Id10305. Questions Id10305-10308 are asked to confirm it is not a maternal death and to avoid false positives on Id10299.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated English '=NO' and '=YES' — write 'ஆம்' / 'இல்லை' in Tamil per owner rule #18. (BT note: Includes transliterated 'சானிட்டரி பேடுகள்' (sanitary pads) with plain explanation in parentheses, and English '=NO'/'=YES'.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M62. `question / Id10302 / guidance_hint`
- **Item:** `question / Id10302 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question is to identify if the deceased was known to be pregnant or could have potentially been pregnant at the time of death. In some instances of early pregnancy, the overdue period may not be known even to close female relatives. However, in more advanced pregnancies, beyond 2–3 months, this is generally known by members of the household. Probe carefully and record the response. If the woman was known to be pregnant at death or died during labour or delivery, then the answer to the question should be “YES”. If "NO/DK/Ref", skip to Id10305.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இறந்தவர் காலமான நேரத்தில் கர்ப்பமாக இருந்தது தெரிந்திருந்ததா அல்லது கர்ப்பமாக இருந்திருக்க வாய்ப்புள்ளதா என்பதைக் கண்டறிவதே இக்கேள்வியின் நோக்கமாகும். ஆரம்பகால கர்ப்பத்தின் சில சந்தர்ப்பங்களில், மாதவிடாய் தள்ளிப்போனது நெருங்கிய பெண் உறவினர்களுக்குக் கூடத் தெரியாமல் இருக்கலாம். இருப்பினும், 2-3 மாதங்களுக்கு மேற்பட்ட முதிர்ந்த கர்ப்பமாக இருந்தால், அது பொதுவாக குடும்ப உறுப்பினர்களுக்குத் தெரிந்திருக்கும். கவனமாக விசாரித்து பதிலைப் பதிவு செய்யவும். அவர் காலமான போது கர்ப்பமாக இருந்தது தெரிந்திருந்தாலோ அல்லது பிரசவ வலி அல்லது பிரசவத்தின் போது அவர் காலமானாலோ, இக்கேள்விக்கான பதில் "YES" என்று இருக்க வேண்டும். பதில் "NO/DK/Ref" ஆக இருந்தால், Id10305-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
The purpose of this question is to find out whether the deceased was known to be pregnant or might have been pregnant at the time of death. In some cases of early pregnancy, even close female relatives might not know that her period was overdue/delayed. However, if it was a more advanced pregnancy of more than 2-3 months, family members will generally know. Probe carefully and record the answer. If she was known to be pregnant when she died, or if she died during labour pain or delivery, the answer to this question must be 'YES'. If the answer is 'NO/DK/Ref', go to Id10305.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இறந்தவர் காலமான நேரத்தில் கர்ப்பமாக இருந்தது தெரிந்திருந்ததா அல்லது கர்ப்பமாக இருந்திருக்க வாய்ப்புள்ளதா என்பதைக் கண்டறிவதே இக்கேள்வியின் நோக்கமாகும். ஆரம்பகால கர்ப்பத்தின் சில சந்தர்ப்பங்களில், மாதவிடாய் தள்ளிப்போனது நெருங்கிய பெண் உறவினர்களுக்குக் கூடத் தெரியாமல் இருக்கலாம். இருப்பினும், 2-3 மாதங்களுக்கு மேற்பட்ட முதிர்ந்த கர்ப்பமாக இருந்தால், அது பொதுவாக குடும்ப உறுப்பினர்களுக்குத் தெரிந்திருக்கும். கவனமாக விசாரித்து பதிலைப் பதிவு செய்யவும். அவர் காலமான போது கர்ப்பமாக இருந்தது தெரிந்திருந்தாலோ அல்லது பிரசவ வலி அல்லது பிரசவத்தின் போது அவர் காலமானாலோ, இக்கேள்விக்கான பதில் "ஆம்" என்று இருக்க வேண்டும். பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" ஆக இருந்தால், Id10305-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
The purpose of this question is to determine whether the deceased was known to be pregnant or might possibly have been pregnant at the time of death. In some cases of early pregnancy, even close female relatives might not know about a missed period. However, if it was a more advanced pregnancy beyond 2-3 months, family members would usually know. Probe carefully and record the answer. If she was known to be pregnant at death or died during labour pain or delivery, the answer to this question must be 'Yes'. If the answer is 'No / Don't know / Refused to answer', go to Id10305.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated English '"YES"' and '"NO/DK/Ref"' without Tamil words — expand in Tamil per owner rule #18! (BT note: Retains 'YES' and 'NO/DK/Ref' in English.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M63. `question / Id10334 / guidance_hint`
- **Item:** `question / Id10334 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question is specifically targeted to identify if the death was associated with an abortion. The word “spontaneous” implies that the abortion occurred naturally (by itself); and the word “induced” means that the abortion was specifically caused by some external action. Miscarriage is broadly defined for the purpose of this interview as a natural, spontaneous failure of pregnancy, usually in the first or second trimester. Spontaneous abortion may overlap somewhat with miscarriage but usually captures later second trimester abortions. Most resource-limited countries use a 28 week cut-off for determination of stillbirth. This means that those that died before 28 weeks in utero are intrauterine fetal deaths, and when expelled are abortions. An induced abortion refers to an intervention used to terminate the pregnancy. Where necessary, clarify the terms miscarriage and abortion. A “YES” response to this question means that a foetus or baby was lost or removed or delivered (vaginally or by C-section) within 6 weeks before she died. If "NO/DK/Ref", then skip to question Id10337. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இந்த இறப்பு கருக்கலைப்புடன் தொடர்புடையதா என்பதைக் கண்டறிவதே இக்கேள்வியின் முக்கிய நோக்கமாகும். “தானாகவே நிகழ்ந்தது” (spontaneous) என்பது கருக்கலைப்பு இயற்கையாகவே (தானாகவே) நடந்ததைக் குறிக்கிறது; மற்றும் “தூண்டப்பட்டது” (induced) என்பது ஏதேனும் வெளிப்புறச் செயல் மூலம் திட்டமிட்டுச் செய்யப்பட்ட கருக்கலைப்பைக் குறிக்கிறது. இந்த நேர்காணலின் நோக்கத்திற்காக, பொதுவாக முதல் அல்லது இரண்டாவது மூன்று மாதங்களில் (ட்ரைமெஸ்டர்) இயற்கையாகவே கர்ப்பம் கலைந்து போவது “கருச்சிதைவு” (miscarriage) எனப் பரவலாக வரையறுக்கப்படுகிறது. தானாக நிகழும் கருக்கலைப்பு என்பது கருச்சிதைவோடு ஓரளவு ஒத்துப்போகலாம், ஆனால் இது பொதுவாக இரண்டாவது மூன்று மாதங்களின் பிற்பகுதியில் ஏற்படும் கருக்கலைப்புகளைக் குறிக்கிறது. வசதிகள் குறைவாக உள்ள பெரும்பாலான நாடுகள், இறந்தே பிறக்கும் குழந்தையை (stillbirth) தீர்மானிக்க 28 வாரங்களை எல்லையாகப் பயன்படுத்துகின்றன. அதாவது, கருப்பையில் 28 வாரங்களுக்கு முன்பே இறந்து, பின்னர் வெளியேற்றப்படும் குழந்தைகள் கருக்கலைப்பாகக் கருதப்படுகின்றன. தூண்டப்பட்ட கருக்கலைப்பு என்பது கர்ப்பத்தைக் கலைக்கச் செய்யப்படும் ஒரு செயல்முறையைக் குறிக்கிறது. தேவைப்படும் இடங்களில், கருச்சிதைவு மற்றும் கருக்கலைப்பு ஆகிய சொற்களைத் தெளிவுபடுத்தவும். இக்கேள்விக்கு “YES” (ஆம்) என்று பதிலளித்தால், அவர் இறப்பதற்கு 6 வாரங்களுக்குள் ஒரு கரு அல்லது குழந்தை இழக்கப்பட்டது அல்லது அகற்றப்பட்டது அல்லது பிரசவிக்கப்பட்டது (சாதாரணப் பிரசவம் அல்லது சிசேரியன் அறுவை சிகிச்சை மூலம்) என்று அர்த்தம். ஒருவேளை பதில் "NO/DK/Ref" எனில், கேள்வி Id10337-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
The main purpose of this question is to determine whether this death was related to an abortion. 'Spontaneous' (spontaneous) refers to an abortion occurring naturally (on its own); and 'induced' (induced) refers to an abortion deliberately performed through some external action. For the purpose of this interview, natural pregnancy loss generally in the first or second three months (trimester) is broadly defined as 'miscarriage' (miscarriage). Spontaneous abortion may overlap somewhat with miscarriage, though it generally refers to pregnancy losses occurring later in the second trimester. Most low-resource countries use 28 weeks as the threshold to define a stillbirth (stillbirth). That is, fetuses that die in the womb before 28 weeks and are subsequently expelled are considered abortions. Induced abortion refers to a procedure performed to terminate a pregnancy. Clarify the terms miscarriage and abortion where needed. Answering 'YES' (Yes) to this question means that within 6 weeks prior to her death a fetus or baby was lost, removed, or delivered (via normal delivery or caesarean surgery). If the answer is 'NO/DK/Ref', go to question Id10337.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இந்த இறப்பு கருக்கலைப்புடன் தொடர்புடையதா என்பதைக் கண்டறிவதே இக்கேள்வியின் முக்கிய நோக்கமாகும். “தானாகவே நிகழ்ந்தது” என்பது கருக்கலைப்பு இயற்கையாகவே (தானாகவே) நடந்ததைக் குறிக்கிறது; மற்றும் “தூண்டப்பட்டது” என்பது ஏதேனும் வெளிப்புறச் செயல் மூலம் திட்டமிட்டுச் செய்யப்பட்ட கருக்கலைப்பைக் குறிக்கிறது. இந்த நேர்காணலின் நோக்கத்திற்காக, பொதுவாக முதல் அல்லது இரண்டாவது மூன்று மாதங்களில் (முதல் அல்லது இரண்டாம் முப்பருவத்தில்) இயற்கையாகவே கர்ப்பம் கலைந்து போவது “கருச்சிதைவு” எனப் பரவலாக வரையறுக்கப்படுகிறது. தானாக நிகழும் கருக்கலைப்பு என்பது கருச்சிதைவோடு ஓரளவு ஒத்துப்போகலாம், ஆனால் இது பொதுவாக இரண்டாவது மூன்று மாதங்களின் பிற்பகுதியில் ஏற்படும் கருக்கலைப்புகளைக் குறிக்கிறது. வசதிகள் குறைவாக உள்ள பெரும்பாலான நாடுகள், இறந்தே பிறக்கும் குழந்தையைத் தீர்மானிக்க 28 வாரங்களை எல்லையாகப் பயன்படுத்துகின்றன. அதாவது, கருப்பையில் 28 வாரங்களுக்கு முன்பே இறந்து, பின்னர் வெளியேற்றப்படும் கருக்கள் கருக்கலைப்பாகக் கருதப்படுகின்றன. தூண்டப்பட்ட கருக்கலைப்பு என்பது கர்ப்பத்தைக் கலைக்கச் செய்யப்படும் ஒரு செயல்முறையைக் குறிக்கிறது. தேவைப்படும் இடங்களில், கருச்சிதைவு மற்றும் கருக்கலைப்பு ஆகிய சொற்களைத் தெளிவுபடுத்தவும். இக்கேள்விக்கு “ஆம்” என்று பதிலளித்தால், அவர் இறப்பதற்கு 6 வாரங்களுக்குள் ஒரு கரு அல்லது குழந்தை இழக்கப்பட்டது அல்லது அகற்றப்பட்டது அல்லது பிரசவிக்கப்பட்டது (சாதாரணப் பிரசவம் அல்லது சிசேரியன் அறுவை சிகிச்சை மூலம்) என்று பொருள். பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" எனில், கேள்வி Id10337-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
The main purpose of this question is to determine whether this death was related to an abortion. 'Spontaneous' means the abortion happened naturally (on its own); and 'induced' means an abortion done intentionally through some external action. For the purpose of this interview, a pregnancy ending naturally in the first or second three months (first or second trimester) is broadly defined as 'miscarriage'. Spontaneous abortion may overlap somewhat with miscarriage, though it generally refers to pregnancy losses in the later part of the second trimester. Most low-resource countries use 28 weeks as the threshold for defining a stillbirth. That is, fetuses that die in the womb before 28 weeks and are subsequently expelled are considered abortions/miscarriages. Induced abortion refers to a procedure performed to terminate a pregnancy. Clarify the terms miscarriage and abortion where needed. Answering 'Yes' to this question means a fetus or baby was lost, removed, or delivered (via normal delivery or caesarean surgery) within 6 weeks before she died. If the answer is 'No / Don't know / Refused to answer', go to question Id10337.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(spontaneous)', '(induced)', '(miscarriage)', '(stillbirth)', '"YES"', and '"NO/DK/Ref"' — write in clean Tamil per owner rule #18. (BT note: Includes English '(spontaneous)', '(induced)', '(miscarriage)', '(stillbirth)' and transliterated '(ட்ரைமெஸ்டர்)'.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M64. `question / Id10333 / guidance_hint`
- **Item:** `question / Id10333 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question is to identify if the deceased had attempted to end the pregnancy due to any reason, and whether through medical attention or using other means. In some instances, such non-professional attempts can have adverse consequences including excessive bleeding or infection. Close family relatives may be aware of such intentions or attempts, but may not be forthcoming in the response, owing to social circumstances and stigma. Hence, ask the question carefully, and explain the meaning of “attempt to terminate”; as required. If there are culturally acceptable terms that could be used to probe for this answer, they should be used. NOTE: Id10334 and Id10336 should NOT be asked if there was a live birth (i.e. Id10316 =” YES”).</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">காலமானவர் ஏதேனும் ஒரு காரணத்திற்காகத் தனது கர்ப்பத்தைக் கலைக்க முயன்றாரா, அது மருத்துவ உதவி மூலமாகவா அல்லது வேறு வழிகளிலா என்பதைக் கண்டறிவதே இக்கேள்வியின் நோக்கமாகும். சில சமயங்களில், முறையான மருத்துவர்கள் அல்லாதவர்கள் மூலம் செய்யப்படும் இத்தகைய முயற்சிகள், அதிக இரத்தப்போக்கு அல்லது கிருமித்தொற்று (இன்பெக்ஷன்) போன்ற மோசமான விளைவுகளை ஏற்படுத்தக்கூடும். நெருங்கிய குடும்ப உறவினர்களுக்கு இத்தகைய எண்ணங்கள் அல்லது முயற்சிகள் பற்றித் தெரிந்திருக்கலாம், ஆனால் சமூகச் சூழ்நிலைகள் மற்றும் கூச்சம் காரணமாக அவர்கள் அதை வெளிப்படையாகச் சொல்லத் தயங்கலாம். எனவே, இக்கேள்வியைக் கவனமாகக் கேட்கவும், தேவைப்பட்டால் “கர்ப்பத்தைக் கலைக்க முயலுதல்” என்பதன் பொருளை விளக்கவும். இதைப் பற்றிக் கேட்டுத் தெரிந்துகொள்ளப் பண்பாட்டு ரீதியாக ஏற்றுக்கொள்ளக்கூடிய வார்த்தைகள் ஏதேனும் இருந்தால், அவற்றைப் பயன்படுத்த வேண்டும். குறிப்பு: குழந்தை உயிருடன் பிறந்திருந்தால் (அதாவது Id10316 = ”YES” எனில்), Id10334 மற்றும் Id10336 ஆகிய கேள்விகளைக் கேட்கக் கூடாது.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
The purpose of this question is to find out whether the deceased tried to terminate her pregnancy for any reason, whether through medical assistance or by other means. Sometimes, such attempts performed by unqualified/non-medical practitioners can cause serious complications such as heavy bleeding or infection (infection). Close family relatives may know about such intentions or attempts, yet due to social circumstances and stigma/shyness they may hesitate to speak openly about it. Therefore, ask this question carefully, and if necessary explain the meaning of 'attempting to terminate a pregnancy'. If there are any culturally acceptable terms to inquire about this, they should be used. Note: If the baby was born alive (i.e., Id10316 = 'YES'), questions Id10334 and Id10336 must not be asked.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இறந்தவர் ஏதேனும் ஒரு காரணத்திற்காகத் தனது கர்ப்பத்தைக் கலைக்க முயன்றாரா, அது மருத்துவ உதவி மூலமாகவா அல்லது வேறு வழிகளிலா என்பதைக் கண்டறிவதே இக்கேள்வியின் நோக்கமாகும். சில சமயங்களில், முறையான மருத்துவர்கள் அல்லாதவர்கள் மூலம் செய்யப்படும் இத்தகைய முயற்சிகள், அதிக இரத்தப்போக்கு அல்லது கிருமித்தொற்று போன்ற மோசமான விளைவுகளை ஏற்படுத்தக்கூடும். நெருங்கிய குடும்ப உறவினர்களுக்கு இத்தகைய எண்ணங்கள் அல்லது முயற்சிகள் பற்றித் தெரிந்திருக்கலாம், ஆனால் சமூகச் சூழ்நிலைகள் மற்றும் தயக்கம் காரணமாக அவர்கள் அதை வெளிப்படையாகச் சொல்லத் தயங்கலாம். எனவே, இக்கேள்வியைக் கவனமாகக் கேட்கவும், தேவைப்பட்டால் “கர்ப்பத்தைக் கலைக்க முயலுதல்” என்பதன் பொருளை விளக்கவும். இதைப் பற்றிக் கேட்டுத் தெரிந்துகொள்ளப் பண்பாட்டு ரீதியாக ஏற்றுக்கொள்ளக்கூடிய வார்த்தைகள் ஏதேனும் இருந்தால், அவற்றைப் பயன்படுத்த வேண்டும். குறிப்பு: குழந்தை உயிருடன் பிறந்திருந்தால் (அதாவது Id10316 = “ஆம்” எனில்), Id10334 மற்றும் Id10336 ஆகிய கேள்விகளைக் கேட்கக் கூடாது.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
The purpose of this question is to determine whether the deceased tried to terminate her pregnancy for any reason, whether with medical assistance or by other means. Sometimes, such attempts carried out by non-qualified providers can cause severe complications like heavy bleeding or infection. Close family relatives may know about such intentions or attempts, but due to social circumstances and hesitation they may be reluctant to speak openly. Therefore, ask this question carefully and explain the meaning of 'attempting to terminate pregnancy' if necessary. Culturally acceptable terms should be used if available when probing. Note: If the baby was born alive (i.e., Id10316 = 'Yes'), questions Id10334 and Id10336 must not be asked.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated English '= ”YES”' and unnecessary loanword '(இன்பெக்ஷன்)' — write in clean Tamil per owner rule #18. (BT note: Includes transliterated '(இன்பெக்ஷன்)' (infection).) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M65. `question / Id10325 / guidance_hint`
- **Item:** `question / Id10325 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question enquires about bleeding from the birth canal during the duration of pregnancy BEFORE the onset of birth pains or delivery. During pregnancy, the presence and timing of the bleeding is indicative of specific conditions. Note that the bleeding occurs while the deceased was still carrying the pregnancy. If bleeding was present, there will be following questions attempting to clarify more specific details of the timing of the bleeding during pregnancy. If "NO/DK/Ref", then skip to Id10323. NOTE: Questions Id10327, Id10323 and Id10324 are only relevant in the third trimester of pregnancy (and/or after delivery for Id10323-10324). It is important to cross check responses to these questions against the length of the pregnancy (Id10309). In the electronic version of the instrument, the questions will be skipped if pregnancy duration is below 6 months. In case of a “DK/Ref” answer to Id10309, questions Id10327, Id10323 and Id10324 should be asked as lack of exact awareness of pregnancy duration occurs not infrequently and these questions may have useful pertinent positive responses.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இந்தக் கேள்வி, பிரசவ வலி தொடங்குவதற்கு அல்லது பிரசவத்திற்கு முன்பாக, கர்ப்ப காலத்தில் பிரசவப் பாதையிலிருந்து ஏற்பட்ட இரத்தப்போக்கு பற்றி கேட்கிறது. கர்ப்ப காலத்தில் இரத்தப்போக்கு ஏற்படுவதும் அது எப்போது ஏற்படுகிறது என்பதும் குறிப்பிட்ட சில உடல்நலப் பாதிப்புகளைக் குறிக்கும். காலமானவர் கர்ப்பமாக இருந்தபோதே இந்த இரத்தப்போக்கு ஏற்பட்டது என்பதைக் கவனத்தில் கொள்ளவும். இரத்தப்போக்கு இருந்திருந்தால், கர்ப்ப காலத்தில் அது எப்போது ஏற்பட்டது என்பது பற்றிய கூடுதல் விவரங்களைத் தெளிவுபடுத்துவதற்கான கேள்விகள் அடுத்து வரும். "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" (NO/DK/Ref) என்றால், Id10323-க்குச் செல்லவும். குறிப்பு: கேள்விகள் Id10327, Id10323 மற்றும் Id10324 ஆகியவை கர்ப்பத்தின் மூன்றாவது முப்பருவத்தில் (கடைசி மூன்று மாதங்கள்) மட்டுமே கேட்கப்பட வேண்டும் (மற்றும் Id10323-10324 கேள்விகளுக்கு பிரசவத்திற்குப் பிறகும் கேட்கலாம்). இந்தக் கேள்விகளுக்கான பதில்களை கர்ப்ப காலத்தின் நீளத்துடன் (Id10309) ஒப்பிட்டுச் சரிபார்ப்பது முக்கியம். இந்தச் செயலியின் மின்னணு பதிப்பில், கர்ப்ப காலம் 6 மாதங்களுக்கும் குறைவாக இருந்தால் இந்தக் கேள்விகள் தவிர்க்கப்படும். Id10309 கேள்விக்கு “தெரியாது/பதிலளிக்க மறுப்பு” (DK/Ref) என்று பதிலளித்தால், Id10327, Id10323 மற்றும் Id10324 ஆகிய கேள்விகளைக் கேட்க வேண்டும், ஏனெனில் கர்ப்ப காலத்தின் சரியான அளவு பலருக்குத் தெரிந்திருக்க வாய்ப்பில்லை, மேலும் இந்தக் கேள்விகள் பயனுள்ள தகவல்களைத் தரக்கூடும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
This question asks about bleeding from the birth canal during pregnancy, prior to the onset of labour pain or delivery. Occurrence and timing of bleeding during pregnancy point to specific health conditions. Note that this bleeding occurred while the deceased was pregnant. If bleeding was present, subsequent questions will clarify further details about when during pregnancy it occurred. If 'No/Don't know/Refused to answer' (NO/DK/Ref), go to Id10323. Note: Questions Id10327, Id10323, and Id10324 must be asked only in the third trimester (last three months) of pregnancy (and for questions Id10323-10324, may also be asked after delivery). It is important to cross-check the answers to these questions against the duration of pregnancy (Id10309). In the electronic version of this app, if pregnancy duration is less than 6 months, these questions will be skipped. If question Id10309 is answered 'Don't know/Refused to answer' (DK/Ref), questions Id10327, Id10323, and Id10324 must be asked, because many people may not know the exact duration of pregnancy, and these questions may yield useful information.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இந்தக் கேள்வி, பிரசவ வலி தொடங்குவதற்கு அல்லது பிரசவத்திற்கு முன்பாக, கர்ப்ப காலத்தில் பிரசவப் பாதையிலிருந்து ஏற்பட்ட இரத்தப்போக்கு பற்றி கேட்கிறது. கர்ப்ப காலத்தில் இரத்தப்போக்கு ஏற்படுவதும் அது எப்போது ஏற்படுகிறது என்பதும் குறிப்பிட்ட சில உடல்நலப் பாதிப்புகளைக் குறிக்கும். காலமானவர் கர்ப்பமாக இருந்தபோதே இந்த இரத்தப்போக்கு ஏற்பட்டது என்பதைக் கவனத்தில் கொள்ளவும். இரத்தப்போக்கு இருந்திருந்தால், கர்ப்ப காலத்தில் அது எப்போது ஏற்பட்டது என்பது பற்றிய கூடுதல் விவரங்களைத் தெளிவுபடுத்துவதற்கான கேள்விகள் அடுத்து வரும். "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" என்றால், Id10323-க்குச் செல்லவும். குறிப்பு: கேள்விகள் Id10327, Id10323 மற்றும் Id10324 ஆகியவை கர்ப்பத்தின் மூன்றாவது முப்பருவத்தில் (கடைசி மூன்று மாதங்கள்) மட்டுமே கேட்கப்பட வேண்டும் (மற்றும் Id10323-10324 கேள்விகளுக்கு பிரசவத்திற்குப் பிறகும் கேட்கலாம்). இந்தக் கேள்விகளுக்கான பதில்களை கர்ப்ப காலத்தின் நீளத்துடன் (Id10309) ஒப்பிட்டுச் சரிபார்ப்பது முக்கியம். இந்தச் செயலியின் மின்னணு பதிப்பில், கர்ப்ப காலம் 6 மாதங்களுக்கும் குறைவாக இருந்தால் இந்தக் கேள்விகள் தவிர்க்கப்படும். Id10309 கேள்விக்கு “தெரியாது / பதிலளிக்க மறுத்தார்” என்று பதிலளித்தால், Id10327, Id10323 மற்றும் Id10324 ஆகிய கேள்விகளைக் கேட்க வேண்டும், ஏனெனில் கர்ப்ப காலத்தின் சரியான அளவு பலருக்குத் தெரிந்திருக்க வாய்ப்பில்லை, மேலும் இந்தக் கேள்விகள் பயனுள்ள தகவல்களைத் தரக்கூடும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
This question asks about bleeding from the birth canal during pregnancy, prior to the onset of labour pain or delivery. Bleeding during pregnancy and its timing can indicate specific health complications. Note that this bleeding occurred while the deceased was pregnant. If there was bleeding, follow-up questions will clarify when during pregnancy it occurred. If 'No / Don't know / Refused to answer', go to Id10323. Note: Questions Id10327, Id10323, and Id10324 should only be asked in the third trimester (last three months) of pregnancy (and Id10323-10324 may also be asked postpartum). It is important to cross-check answers to these questions against the duration of pregnancy (Id10309). In the electronic version of this app, these questions will be skipped if pregnancy duration is less than 6 months. If Id10309 is answered 'Don't know / Refused to answer', questions Id10327, Id10323, and Id10324 must be asked because many people may not know the exact pregnancy duration and these questions may yield useful information.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(NO/DK/Ref)' and '(DK/Ref)' — write in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M66. `question / Id10324 / guidance_hint`
- **Item:** `question / Id10324 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Blurred vision means dimness of sight in normal light. This may or may not be accompanied by convulsions. Blurred vision is a subjective symptom, and may not be reported by the patient to her relatives. Explain the meaning of blurred vision, and record the response accordingly. The last 3 months of pregnancy refers to the 7th-9th months of a full-term pregnancy. For women that died during pregnancy (i.e., Id10305=YES), skip to Id10319. For women that had an abortion or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) skip to Id10329_b. For women that died during or post-delivery (i.e.,  Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES), continue to Id10328.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">மங்கலான பார்வை என்பது சாதாரண வெளிச்சத்தில் கண் பார்வை மங்குவதைக் குறிக்கிறது. இதனுடன் வலிப்பு வரலாம் அல்லது வராமலும் போகலாம். மங்கலான பார்வை என்பது அவராகவே உணரும் ஒரு அறிகுறியாகும், எனவே அவர் இதைத் தன் உறவினர்களிடம் சொல்லாமல் இருந்திருக்கலாம். மங்கலான பார்வை என்பதன் பொருளை விளக்கி, அதற்கேற்ப பதிலைப் பதிவு செய்யவும். கர்ப்பத்தின் கடைசி 3 மாதங்கள் என்பது முழுமையான கர்ப்ப காலத்தின் 7 முதல் 9 வது மாதங்களைக் குறிக்கிறது. கர்ப்ப காலத்தில் காலமான பெண்களுக்கு (அதாவது, Id10305=YES), Id10319-க்குச் செல்லவும். கருக்கலைப்பு அல்லது கருச்சிதைவு ஏற்பட்ட பெண்களுக்கு (அதாவது, Id10334=YES; (Id10313=NO மற்றும் Id10308=YES)) Id10329_b-க்குச் செல்லவும். பிரசவத்தின் போதோ அல்லது பிரசவத்திற்குப் பிறகோ காலமான பெண்களுக்கு (அதாவது, Id10312=YES; Id10313=YES; Id10313=YES மற்றும் Id10308=YES), Id10328-க்குத் தொடரவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Blurred vision refers to dimming/blurring of eyesight in normal light. Convulsions may or may not accompany this. Blurred vision is a subjective symptom felt by herself, so she might not have told her relatives about it. Explain the meaning of blurred vision and record the answer accordingly. The last 3 months of pregnancy refer to the 7th to 9th months of a full-term pregnancy. For women who died during pregnancy (i.e., Id10305=YES), go to Id10319. For women who had an abortion or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) go to Id10329_b. For women who died during or after delivery (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES), continue to Id10328.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">மங்கலான பார்வை என்பது சாதாரண வெளிச்சத்தில் கண் பார்வை மங்குவதைக் குறிக்கிறது. இதனுடன் வலிப்பு வரலாம் அல்லது வராமலும் போகலாம். மங்கலான பார்வை என்பது அவராகவே உணரும் ஒரு அறிகுறியாகும், எனவே அவர் இதைத் தன் உறவினர்களிடம் சொல்லாமல் இருந்திருக்கலாம். மங்கலான பார்வை என்பதன் பொருளை விளக்கி, அதற்கேற்ப பதிலைப் பதிவு செய்யவும். கர்ப்பத்தின் கடைசி 3 மாதங்கள் என்பது முழுமையான கர்ப்ப காலத்தின் 7 முதல் 9 வது மாதங்களைக் குறிக்கிறது. கர்ப்ப காலத்தில் காலமான பெண்களுக்கு (அதாவது, Id10305=ஆம்), Id10319-க்குச் செல்லவும். கருக்கலைப்பு அல்லது கருச்சிதைவு ஏற்பட்ட பெண்களுக்கு (அதாவது, Id10334=ஆம்; (Id10313=இல்லை மற்றும் Id10308=ஆம்)) Id10329_b-க்குச் செல்லவும். பிரசவத்தின் போதோ அல்லது பிரசவத்திற்குப் பிறகோ காலமான பெண்களுக்கு (அதாவது, Id10312=ஆம்; Id10313=ஆம்; Id10313=ஆம் மற்றும் Id10308=ஆம்), Id10328-க்குத் தொடரவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Blurred vision refers to blurring of eyesight in normal light. This may or may not be accompanied by convulsions. Blurred vision is a subjective symptom she feels herself, so she might not have told her relatives. Explain the meaning of blurred vision and record the answer accordingly. The last 3 months of pregnancy refers to months 7 to 9 of a full-term pregnancy. For women who died during pregnancy (i.e., Id10305=Yes), go to Id10319. For women who had an abortion or miscarriage (i.e., Id10334=Yes; (Id10313=No and Id10308=Yes)), go to Id10329_b. For women who died during or after delivery (i.e., Id10312=Yes; Id10313=Yes; Id10313=Yes and Id10308=Yes), continue to Id10328.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated '=YES' / '=NO' in skip logic — write 'ஆம்' / 'இல்லை' in Tamil per owner rule #18. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M67. `question / Id10328 / guidance_hint`
- **Item:** `question / Id10328 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question refers to bleeding during the birth process AFTER the onset of labour pains but before the complete delivery of the birth. Excessive bleeding during labour and delivery could be due to injury to the uterus (use local term) or birth canal. Confirm the timing of the bleeding as having started AFTER the onset of birth pains, and during labour before delivering the baby, and record the response accordingly. For women that died during labour or delivery (i.e., Id10312=YES), skip to Id10331. For women that died post-delivery (i.e., Id10313=YES and Id10308=YES), continue to Id10329_a. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இந்தக் கேள்வி, பிரசவ வலி தொடங்கிய பிறகு, ஆனால் குழந்தை முழுமையாகப் பிறப்பதற்கு முன்பு பிரசவத்தின் போது ஏற்படும் இரத்தப்போக்கைக் குறிக்கிறது. பிரசவ வலியின் போதும் பிரசவத்தின் போதும் ஏற்படும் அதிகப்படியான இரத்தப்போக்கு, கர்ப்பப்பை அல்லது பிறப்புறுப்புப் பாதையில் ஏற்பட்ட காயம் காரணமாக இருக்கலாம். இரத்தப்போக்கு பிரசவ வலி தொடங்கிய பிறகும், குழந்தை பிறப்பதற்கு முன்பும் பிரசவத்தின் போதுதான் தொடங்கியது என்பதை உறுதிசெய்து, அதற்கேற்ப பதிலைப் பதிவு செய்யவும். பிரசவ வலியின் போது அல்லது பிரசவத்தின் போது காலமான பெண்களுக்கு (அதாவது, Id10312=YES), Id10331-க்குச் செல்லவும். பிரசவத்திற்குப் பிறகு காலமான பெண்களுக்கு (அதாவது, Id10313=YES மற்றும் Id10308=YES), Id10329_a-க்குத் தொடரவும். </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
This question refers to bleeding occurring during delivery after labour pain has started, but before the baby is completely born. Excessive bleeding occurring during labour pain and delivery may be due to injury/rupture in the uterus or birth canal. Confirm that bleeding started during delivery after labour pain began and before the baby was born, and record the answer accordingly. For women who died during labour pain or delivery (i.e., Id10312=YES), go to Id10331. For women who died after delivery (i.e., Id10313=YES and Id10308=YES), continue to Id10329_a.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இந்தக் கேள்வி, பிரசவ வலி தொடங்கிய பிறகு, ஆனால் குழந்தை முழுமையாகப் பிறப்பதற்கு முன்பு பிரசவத்தின் போது ஏற்படும் இரத்தப்போக்கைக் குறிக்கிறது. பிரசவ வலியின் போதும் பிரசவத்தின் போதும் ஏற்படும் அதிகப்படியான இரத்தப்போக்கு, கர்ப்பப்பை அல்லது பிறப்புறுப்புப் பாதையில் ஏற்பட்ட காயம் காரணமாக இருக்கலாம். இரத்தப்போக்கு பிரசவ வலி தொடங்கிய பிறகும், குழந்தை பிறப்பதற்கு முன்பும் பிரசவத்தின் போதுதான் தொடங்கியது என்பதை உறுதிசெய்து, அதற்கேற்ப பதிலைப் பதிவு செய்யவும். பிரசவ வலியின் போது அல்லது பிரசவத்தின் போது காலமான பெண்களுக்கு (அதாவது, Id10312=ஆம்), Id10331-க்குச் செல்லவும். பிரசவத்திற்குப் பிறகு காலமான பெண்களுக்கு (அதாவது, Id10313=ஆம் மற்றும் Id10308=ஆம்), Id10329_a-க்குத் தொடரவும். </span>
~~~
- **Verified Back-Translation (After):**
~~~text
This question refers to bleeding occurring during delivery after labour pain started, but before the baby was completely born. Excessive bleeding during labour pain and delivery may be due to injury/rupture in the uterus or birth canal. Confirm that the bleeding started during delivery after labour pain began and before the baby was born, and record the answer accordingly. For women who died during labour pain or delivery (i.e., Id10312=Yes), go to Id10331. For women who died after delivery (i.e., Id10313=Yes and Id10308=Yes), continue to Id10329_a.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated '=YES' in skip logic — write 'ஆம்' in Tamil per owner rule #18. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M68. `question / Id10329_a / guidance_hint`
- **Item:** `question / Id10329_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Some bleeding is normal immediately (up to 1–2 hours) after the delivery. However, excessive bleeding (more than the normal expectation of up to 500 ml in addition to the placenta (afterbirth) leading to death within 1–2 days of delivery is usually distinctly remembered and reported as such by family respondents. In such cases, even if the delivery were at home, the excessive bleeding would be reported by the attending midwife, and would have led to an attempt to seek health care, which would also be recalled. Use these probes to confirm excessive bleeding. For women that died post-delivery (i.e., Id10313=YES; Id10313=YES and Id10308=YES), skip to Id10322_b.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">பிரசவத்திற்குப் பிறகு உடனடியாக (1-2 மணிநேரம் வரை) சிறிதளவு இரத்தப்போக்கு ஏற்படுவது இயல்பானது. இருப்பினும், நஞ்சுக்கொடி வெளியேறியதுடன், சாதாரணமாக எதிர்பார்க்கப்படும் அளவை விட (500 மிலி-க்கு மேல்) அதிகப்படியான இரத்தப்போக்கு ஏற்பட்டு, பிரசவித்த 1-2 நாட்களுக்குள் இறப்பு நிகழ்ந்தால், அதை குடும்பத்தைச் சேர்ந்த பதிலளிப்பவர்கள் பொதுவாகத் தெளிவாக நினைவில் வைத்திருந்து கூறுவார்கள். இதுபோன்ற சந்தர்ப்பங்களில், பிரசவம் வீட்டில் நடந்திருந்தாலும் கூட, பிரசவம் பார்த்த மருத்துவத் தாய் (தாய்மா) இந்த அதிகப்படியான இரத்தப்போக்கைப் பற்றிக் குறிப்பிட்டிருப்பார், மேலும் மருத்துவ உதவியை நாட முயற்சித்திருப்பார்கள், அதுவும் நினைவில் இருக்கும். அதிகப்படியான இரத்தப்போக்கை உறுதிப்படுத்த இந்தத் துணைக் கேள்விகளைப் பயன்படுத்தவும். பிரசவத்திற்குப் பிறகு காலமான பெண்களுக்கு (அதாவது, Id10313=YES; Id10313=YES மற்றும் Id10308=YES), Id10322_b-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
A small amount of bleeding immediately after delivery (for up to 1-2 hours) is normal. However, if upon expulsion of the placenta, excessive bleeding beyond what is normally expected (more than 500 ml) occurs and death happens within 1-2 days of delivery, family respondents generally remember and report it clearly. In such cases, even if delivery took place at home, the traditional birth attendant / midwife (daima) who attended the delivery will have mentioned this excessive bleeding, and efforts will have been made to seek medical help, which will also be remembered. Use these probing questions to confirm excessive bleeding. For women who died after delivery (i.e., Id10313=YES; Id10313=YES and Id10308=YES), go to Id10322_b.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">பிரசவத்திற்குப் பிறகு உடனடியாக (1-2 மணிநேரம் வரை) சிறிதளவு இரத்தப்போக்கு ஏற்படுவது இயல்பானது. இருப்பினும், நஞ்சுக்கொடி வெளியேறியதுடன், சாதாரணமாக எதிர்பார்க்கப்படும் அளவை விட (500 மிலி-க்கு மேல்) அதிகப்படியான இரத்தப்போக்கு ஏற்பட்டு, பிரசவித்த 1-2 நாட்களுக்குள் இறப்பு நிகழ்ந்தால், அதை குடும்பத்தைச் சேர்ந்த பதிலளிப்பவர்கள் பொதுவாகத் தெளிவாக நினைவில் வைத்திருந்து கூறுவார்கள். இதுபோன்ற சந்தர்ப்பங்களில், பிரசவம் வீட்டில் நடந்திருந்தாலும் கூட, பிரசவம் பார்த்த மருத்துவத் தாய் (தாய்மா) இந்த அதிகப்படியான இரத்தப்போக்கைப் பற்றிக் குறிப்பிட்டிருப்பார், மேலும் மருத்துவ உதவியை நாட முயற்சித்திருப்பார்கள், அதுவும் நினைவில் இருக்கும். அதிகப்படியான இரத்தப்போக்கை உறுதிப்படுத்த இந்தத் துணைக் கேள்விகளைப் பயன்படுத்தவும். பிரசவத்திற்குப் பிறகு காலமான பெண்களுக்கு (அதாவது, Id10313=ஆம்; Id10313=ஆம் மற்றும் Id10308=ஆம்), Id10322_b-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
A small amount of bleeding immediately after delivery (up to 1-2 hours) is normal. However, once the placenta is delivered, if excessive bleeding beyond what is normally expected (more than 500 ml) occurs and death takes place within 1-2 days of delivery, family respondents usually remember and report it clearly. In such cases, even if delivery happened at home, the traditional birth attendant (midwife/daima) who attended the birth would have mentioned this excessive bleeding, and efforts to seek medical help would also be remembered. Use these probing questions to confirm excessive bleeding. For women who died after delivery (i.e., Id10313=Yes; Id10313=Yes and Id10308=Yes), go to Id10322_b.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated '=YES' in skip logic — write 'ஆம்' in Tamil per owner rule #18. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M69. `question / Id10322_b / guidance_hint`
- **Item:** `question / Id10322_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Foul smelling vaginal discharge is indicative of infection of the birth canal, and can be noticed after delivery or abortion. There may be accompanying signs of pain in the lower abdomen and fever. Probe carefully and record the responses. For women that had an abortion or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) skip to Id10319. Otherwise, continue to Id10331. NOTE: The following questions Id10331-Id10337 are only relevant for women that died during or post-delivery (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES).</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">யோனியிலிருந்து துர்நாற்றத்துடன் திரவம் வெளியேறுவது (கெட்ட வாடையுடன் வெள்ளைப்படுவது) பிறப்புறுப்புப் பாதையில் தொற்று இருப்பதைக் குறிக்கிறது, இது பிரசவத்திற்குப் பிறகு அல்லது கருக்கலைப்புக்குப் பிறகு கவனிக்கப்படலாம். இதனுடன் அடிவயிற்று வலி மற்றும் காய்ச்சல் போன்ற அறிகுறிகளும் இருக்கலாம். கவனமாக விசாரித்து பதில்களைப் பதிவு செய்யவும். கருக்கலைப்பு அல்லது கருச்சிதைவு ஏற்பட்ட பெண்களுக்கு (அதாவது, Id10334=YES; (Id10313=NO மற்றும் Id10308=YES)) Id10319 கேள்விக்குச் செல்லவும். இல்லையெனில், Id10331 கேள்விக்குத் தொடரவும். குறிப்பு: பின்வரும் கேள்விகள் Id10331-Id10337 பிரசவத்தின் போதோ அல்லது பிரசவத்திற்குப் பிறகோ இறந்த பெண்களுக்கு மட்டுமே (அதாவது, Id10312=YES; Id10313=YES; Id10313=YES மற்றும் Id10308=YES) பொருந்தும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Foul-smelling fluid discharge from the vagina (foul-smelling white discharge) indicates an infection in the genital tract, which may be noticed after delivery or after an abortion. Symptoms such as lower abdominal pain and fever may also accompany this. Probe carefully and record the answers. For women who had an abortion or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) go to question Id10319. Otherwise, continue to question Id10331. Note: The following questions Id10331-Id10337 apply only to women who died during or after delivery (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES).
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">யோனியிலிருந்து துர்நாற்றத்துடன் திரவம் வெளியேறுவது (கெட்ட வாடையுடன் வெள்ளைப்படுவது) பிறப்புறுப்புப் பாதையில் தொற்று இருப்பதைக் குறிக்கிறது, இது பிரசவத்திற்குப் பிறகு அல்லது கருக்கலைப்புக்குப் பிறகு கவனிக்கப்படலாம். இதனுடன் அடிவயிற்று வலி மற்றும் காய்ச்சல் போன்ற அறிகுறிகளும் இருக்கலாம். கவனமாக விசாரித்து பதில்களைப் பதிவு செய்யவும். கருக்கலைப்பு அல்லது கருச்சிதைவு ஏற்பட்ட பெண்களுக்கு (அதாவது, Id10334=ஆம்; (Id10313=இல்லை மற்றும் Id10308=ஆம்)) Id10319 கேள்விக்குச் செல்லவும். இல்லையெனில், Id10331 கேள்விக்குத் தொடரவும். குறிப்பு: பின்வரும் கேள்விகள் Id10331-Id10337 பிரசவத்தின் போதோ அல்லது பிரசவத்திற்குப் பிறகோ இறந்த பெண்களுக்கு மட்டுமே (அதாவது, Id10312=ஆம்; Id10313=ஆம்; Id10313=ஆம் மற்றும் Id10308=ஆம்) பொருந்தும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Foul-smelling fluid discharge from the vagina (bad-smelling vaginal discharge) indicates infection in the genital tract, which may be noticed after delivery or after an abortion. Symptoms such as lower abdominal pain and fever may accompany this. Probe carefully and record the answers. For women who had an abortion or miscarriage (i.e., Id10334=Yes; (Id10313=No and Id10308=Yes)), go to question Id10319. Otherwise, continue to question Id10331. Note: The following questions Id10331-Id10337 apply only to women who died during or after delivery (i.e., Id10312=Yes; Id10313=Yes; Id10313=Yes and Id10308=Yes).
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated '=YES' / '=NO' in skip logic — write 'ஆம்' / 'இல்லை' in Tamil per owner rule #18. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M70. `question / Id10319 / guidance_hint`
- **Item:** `question / Id10319 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask and record the obstetric history prior to this birth. Note that births do not include abortions (spontaneous or induced) and miscarriages that occurred in the first 6 months of pregnancy. Multiple births should be counted as separate events. For example, delivering twins is equal to 2 births. A valid response is between 0 and 20. If the response is more than 20 births, confirm the response and enter “20”. For don’t know, enter “99”. For refused, enter “88”. If the answer to this question is "ZERO (0)"i.e. this is the first delivery (including stillbirth, and the woman died during pregnancy (i.e., Id10305=YES) - then skip to Id10411. Otherwise, skip to Id10340. If the answer is "ONE or any number greater than ONE", then proceed to the next question.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இந்த பிரசவத்திற்கு முந்தைய பிரசவ வரலாற்றைக் (முன்பு எத்தனை முறை குழந்தை பிறந்தது என்ற விவரத்தை) கேட்டுப் பதிவு செய்யவும். கர்ப்பத்தின் முதல் 6 மாதங்களில் ஏற்பட்ட கருக்கலைப்புகள் (தானாகவோ அல்லது செயற்கையாகவோ செய்யப்பட்டது) மற்றும் கருச்சிதைவுகள் இதில் அடங்காது என்பதை நினைவில் கொள்ளவும். ஒன்றுக்கு மேற்பட்ட குழந்தைகள் பிறந்தால், அவை தனித்தனி பிரசவங்களாகக் கணக்கிடப்பட வேண்டும். உதாரணமாக, இரட்டைக்குழந்தைகள் பிறப்பது 2 பிரசவங்களுக்குச் சமம். சரியான பதில் 0 முதல் 20 வரை இருக்க வேண்டும். பதில் 20 பிரசவங்களுக்கு மேல் இருந்தால், அதை உறுதிப்படுத்தி '20' எனப் பதிவு செய்யவும். தெரியவில்லை என்றால் '99' என்றும், பதிலளிக்க மறுத்தால் '88' என்றும் பதிவு செய்யவும். இந்தக் கேள்விக்கான பதில் 'பூஜ்ஜியம் (0)' ஆக இருந்து, அதாவது இதுவே முதல் பிரசவமாக இருந்து (இறந்தே பிறக்கும் குழந்தையும் இதில் அடங்கும்), அந்தப் பெண் கர்ப்பமாக இருந்தபோதே இறந்திருந்தால் (அதாவது, Id10305=YES) - Id10411-க்குச் செல்லவும். இல்லையெனில், Id10340-க்குச் செல்லவும். பதில் 'ஒன்று அல்லது ஒன்றை விட அதிகமான எந்த எண்ணும்' ஆக இருந்தால், அடுத்த கேள்விக்குத் தொடரவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Ask and record the delivery history prior to this pregnancy/delivery (details of how many times childbirth occurred previously). Note that abortions (spontaneous or induced) and miscarriages occurring in the first 6 months of pregnancy are not included in this. If multiple babies were born, they must be counted as separate births. For example, giving birth to twins equals 2 births. A valid answer must be from 0 to 20. If the answer is more than 20 births, confirm it and record '20'. If unknown, record '99', and if refused to answer, record '88'. If the answer to this question is 'Zero (0)', meaning this was the first pregnancy/birth (stillbirth is also included here), and the woman died while pregnant (i.e., Id10305=YES) - go to Id10411. Otherwise, go to Id10340. If the answer is 'one or any number greater than one', continue to the next question.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இந்த பிரசவத்திற்கு முந்தைய பிரசவ வரலாற்றைக் (முன்பு எத்தனை முறை குழந்தை பிறந்தது என்ற விவரத்தை) கேட்டுப் பதிவு செய்யவும். கர்ப்பத்தின் முதல் 6 மாதங்களில் ஏற்பட்ட கருக்கலைப்புகள் (தானாகவோ அல்லது செயற்கையாகவோ செய்யப்பட்டது) மற்றும் கருச்சிதைவுகள் இதில் அடங்காது என்பதை நினைவில் கொள்ளவும். ஒன்றுக்கு மேற்பட்ட குழந்தைகள் பிறந்தால், அவை தனித்தனி பிரசவங்களாகக் கணக்கிடப்பட வேண்டும். உதாரணமாக, இரட்டைக்குழந்தைகள் பிறப்பது 2 பிரசவங்களுக்குச் சமம். சரியான பதில் 0 முதல் 20 வரை இருக்க வேண்டும். பதில் 20 பிரசவங்களுக்கு மேல் இருந்தால், அதை உறுதிப்படுத்தி '20' எனப் பதிவு செய்யவும். தெரியவில்லை என்றால் '99' என்றும், பதிலளிக்க மறுத்தால் '88' என்றும் பதிவு செய்யவும். இந்தக் கேள்விக்கான பதில் 'பூஜ்ஜியம் (0)' ஆக இருந்து, அதாவது இதுவே முதல் பிரசவமாக இருந்து (இறந்தே பிறக்கும் குழந்தையும் இதில் அடங்கும்), அந்தப் பெண் கர்ப்பமாக இருந்தபோதே இறந்திருந்தால் (அதாவது, Id10305=ஆம்) - Id10411-க்குச் செல்லவும். இல்லையெனில், Id10340-க்குச் செல்லவும். பதில் 'ஒன்று அல்லது ஒன்றை விட அதிகமான எந்த எண்ணும்' ஆக இருந்தால், அடுத்த கேள்விக்குத் தொடரவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Ask and record the history of deliveries prior to this delivery (details of how many times a baby was born previously). Remember that abortions (spontaneous or induced) and miscarriages in the first 6 months of pregnancy are not included here. If more than one baby is born, they should be counted as separate deliveries/births. For example, twins being born equals 2 births. A valid answer should be from 0 to 20. If the answer exceeds 20 births, confirm it and record '20'. Record '99' if unknown and '88' if refused to answer. If the answer to this question is 'Zero (0)', meaning this was the first pregnancy/delivery (including stillbirth), and the woman died while pregnant (i.e., Id10305=Yes) - go to Id10411. Otherwise, go to Id10340. If the answer is 'one or any number greater than one', continue to the next question.
~~~
- **Clinical / Verbal Autopsy Rationale:** Leaves untranslated '=YES' in skip logic — write 'ஆம்' in Tamil per owner rule #18. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M71. `question / Id10389 / constraint_message`
- **Item:** `question / Id10389 / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select "No" to all three previous questions. Please go back and review the answers.`
- **Previous Text:** `முந்தைய மூன்று கேள்விகளுக்கும் "இல்லை" என்பதை தேர்வு செய்ய முடியாது. தயவுசெய்து பதில்களை மீண்டும் பரிசீலிக்கவும்.`
- **Blind Back-Translation (Before):** `"No" cannot be selected for all three previous questions. Please reconsider the answers.`
- **Corrected Text:**
~~~text
பிரசவ முறை குறித்த இந்த மூன்று கேள்விகளுக்கும் (Id10387, Id10388 மற்றும் Id10389) "இல்லை" என்பதைத் தேர்வு செய்ய முடியாது. தயவுசெய்து திரும்பிச் சென்று பதில்களைச் சரிபார்க்கவும்.
~~~
- **Verified Back-Translation (After):** `You cannot select 'No' for all three of these questions on mode of delivery (Id10387, Id10388, and Id10389). Please go back and check the answers.`
- **Clinical / Verbal Autopsy Rationale:** Misleading reference: 'முந்தைய மூன்று கேள்விகளுக்கும்' ('to the three PREVIOUS questions') makes the interviewer look before Id10387 instead of the three delivery-type questions (Id10387, Id10388, and current Id10389). (BT note: Says 'முந்தைய மூன்று கேள்விகளுக்கும்' ('for the previous three questions'), which may exclude the current question if 3 delivery-mode questions total include Id10389 itself.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### M72. `question / Id10391 / guidance_hint`
- **Item:** `question / Id10391 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Pregnant women are given vaccine injections to prevent the occurrence of a serious infection to newborn infants. Vaccination during previous pregnancies can also provide some degree of protection, hence this question asks for any such vaccinations after reaching adulthood. If the response is "NO/DK/Ref", then skip to Id10395.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">புதிதாகப் பிறக்கும் குழந்தைகளுக்கு மோசமான கிருமித்தொற்று ஏற்படுவதைத் தடுக்க, கர்ப்பிணிப் பெண்களுக்கு தடுப்பூசி போடப்படுகிறது. முந்தைய கர்ப்பக் காலங்களில் போடப்பட்ட தடுப்பூசிகளும் ஓரளவுக்குப் பாதுகாப்பைத் தரும் என்பதால், பெரியவரான பிறகு எப்போதாவது இத்தகைய தடுப்பூசிகள் போடப்பட்டதா என்று இந்தக் கேள்வி கேட்கிறது. பதில் "இல்லை/தெரியாது/மறுப்பு" (NO/DK/Ref) எனில், Id10395-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Vaccines are given to pregnant women to prevent serious infections in newborn babies. Because vaccines given during previous pregnancies also provide some degree of protection, this question asks whether such vaccines were ever given after reaching adulthood. If the answer is 'No/Don't know/Refusal' (NO/DK/Ref), go to Id10395.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">புதிதாகப் பிறக்கும் குழந்தைகளுக்கு மோசமான கிருமித்தொற்று ஏற்படுவதைத் தடுக்க, கர்ப்பிணிப் பெண்களுக்கு தடுப்பூசி போடப்படுகிறது. முந்தைய கர்ப்பக் காலங்களில் போடப்பட்ட தடுப்பூசிகளும் ஓரளவுக்குப் பாதுகாப்பைத் தரும் என்பதால், பெரியவரான பிறகு எப்போதாவது இத்தகைய தடுப்பூசிகள் போடப்பட்டதா என்று இந்தக் கேள்வி கேட்கிறது. பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" எனில், Id10395-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Pregnant women are vaccinated to prevent newborn babies from getting severe infections. Since vaccines given during previous pregnancies also provide some protection, this question asks whether such vaccines were ever given after becoming an adult. If the answer is 'No / Don't know / Refused to answer', go to Id10395.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(NO/DK/Ref)' — write in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M73. `question / Id10413 / guidance_hint`
- **Item:** `question / Id10413 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The term “smoke” is used in this question to specifically capture kinds of tobacco that are smoked. Smoking tobacco is related to lung cancer, oral cancer, and chronic asthma, among others. This question does not aim to capture use or consumption of chewing tobacco. The series inquires about smoking tobacco about any period during life (i.e. not only the current status before death). If the response is "NO/DK/Ref", skip to Id10414.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">புகைபிடிக்கும் வகையைச் சேர்ந்த புகையிலைப் பொருட்களைக் கண்டறியவே இந்தக் கேள்வியில் “புகைபிடித்தல்” என்ற சொல் குறிப்பாகப் பயன்படுத்தப்பட்டுள்ளது. புகையிலை புகைப்பது நுரையீரல் புற்றுநோய், வாய் புற்றுநோய் மற்றும் நாள்பட்ட ஆஸ்துமா (மூச்சுத்திணறல் நோய்) போன்ற பல நோய்களுடன் தொடர்புடையது. மெல்லும் புகையிலைப் பயன்பாட்டைக் கண்டறிவது இந்தக் கேள்வியின் நோக்கமல்ல. இந்தக் கேள்விகள் அவர் தன் வாழ்நாளில் எந்தவொரு காலகட்டத்திலாவது புகைபிடித்தாரா என்பதைப் பற்றிக் கேட்கிறது (அதாவது இறப்பிற்கு முன்பு இருந்த நிலையைப் பற்றி மட்டும் அல்ல). பதில் "இல்லை/தெரியாது/மறுப்பு" (NO/DK/Ref) என இருந்தால், Id10414-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
The word 'smoking' is used specifically in this question to identify smoked tobacco products. Smoking tobacco is associated with many diseases such as lung cancer, oral cancer, and chronic asthma (breathlessness disease). Identifying chewing tobacco use is not the purpose of this question. These questions ask whether he/she smoked at any period in their lifetime (i.e., not just about their status immediately prior to death). If the answer is 'No/Don't know/Refusal' (NO/DK/Ref), go to Id10414.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">புகைபிடிக்கும் வகையைச் சேர்ந்த புகையிலைப் பொருட்களைக் கண்டறியவே இந்தக் கேள்வியில் “புகைபிடித்தல்” என்ற சொல் குறிப்பாகப் பயன்படுத்தப்பட்டுள்ளது. புகையிலை புகைப்பது நுரையீரல் புற்றுநோய், வாய் புற்றுநோய் மற்றும் நாள்பட்ட ஆஸ்துமா (மூச்சுத்திணறல் நோய்) போன்ற பல நோய்களுடன் தொடர்புடையது. மெல்லும் புகையிலைப் பயன்பாட்டைக் கண்டறிவது இந்தக் கேள்வியின் நோக்கமல்ல. இந்தக் கேள்விகள் அவர் தன் வாழ்நாளில் எந்தவொரு காலகட்டத்திலாவது புகைபிடித்தாரா என்பதைப் பற்றிக் கேட்கிறது (அதாவது இறப்பிற்கு முன்பு இருந்த நிலையைப் பற்றி மட்டும் அல்ல). பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" என இருந்தால், Id10414-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
The word 'smoking' is specifically used in this question to identify smoked tobacco products. Smoking tobacco is linked to many diseases such as lung cancer, oral cancer, and chronic asthma (breathlessness disease). Identifying chewing tobacco use is not the aim of this question. These questions ask whether they smoked at any period in their lifetime (not just right before death). If the answer is 'No / Don't know / Refused to answer', go to Id10414.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(NO/DK/Ref)' — write in Tamil per owner rule #18. (BT note: Note 'நாள்பட்ட ஆஸ்துமா (மூச்சுத்திணறல் நோய்)' ('chronic asthma') — check whether original English says 'chronic bronchitis / COPD' or 'chronic asthma'.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M74. `question / Id10414 / constraint_message`
- **Item:** `question / Id10414 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:**
~~~text
"அவர் எப்போதாவது புகைபிடித்தாரா?" என்பதற்கு "இல்லை" எனத் தேர்ந்தெடுத்துவிட்டு, சிகரெட் அல்லது புகைக்குழாயைத் (pipe) தேர்ந்தெடுக்க முடியாது. தயவுசெய்து திரும்பிச் சென்று தேர்வுகளைத் திருத்தவும்.
~~~
- **Blind Back-Translation (Before):** `Having selected "No" for "Did he/they ever smoke?", one cannot select cigarette or pipe. Please go back and correct the selections.`
- **Corrected Text:**
~~~text
"அவர் எப்போதாவது புகைபிடித்தாரா?" என்பதற்கு "இல்லை" எனத் தேர்ந்தெடுத்துவிட்டு, சிகரெட் அல்லது புகைக்குழாய் என்பதைத் தேர்ந்தெடுக்க முடியாது. தயவுசெய்து திரும்பிச் சென்று தேர்வுகளைத் திருத்தவும்.
~~~
- **Verified Back-Translation (After):** `You cannot select cigarette or pipe after selecting 'No' to 'Did they ever smoke?'. Please go back and correct the selections.`
- **Clinical / Verbal Autopsy Rationale:** Quoted option mismatch & Latin leak: leaves English '(pipe)' and translates 'पुகைக்குழாயைத் (pipe)' whereas choice `select_306/pipe` in the form was 'குழாய்' (should match corrected smoking pipe label without Latin 'pipe'). VA impact: Harmonizes guidance/hint quoted wording with exact on-screen choice labels so interviewers can follow probing instructions seamlessly.

### M75. `question / Id10414 / guidance_hint`
- **Item:** `question / Id10414 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The question aims to capture consumption of smokeless tobacco products in the form of chewing and/or sniffing. If the response is "NO/DK/Ref", skip to Id10418.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">மெல்லும் புகையிலை மற்றும்/அல்லது மூக்குப்பொடி போன்ற புகையில்லாத புகையிலைப் பொருட்களைப் பயன்படுத்தும் பழக்கத்தைக் கண்டறிவதே இந்தக் கேள்வியின் நோக்கமாகும். பதில் "இல்லை/தெரியாது/மறுப்பு" (NO/DK/Ref) என இருந்தால், Id10418-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
The purpose of this question is to identify the habit of using smokeless tobacco products such as chewing tobacco and/or nasal snuff. If the answer is 'No/Don't know/Refusal' (NO/DK/Ref), go to Id10418.
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">மெல்லும் புகையிலை மற்றும்/அல்லது மூக்குப்பொடி போன்ற புகையில்லாத புகையிலைப் பொருட்களைப் பயன்படுத்தும் பழக்கத்தைக் கண்டறிவதே இந்தக் கேள்வியின் நோக்கமாகும். பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" என இருந்தால், Id10418-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
The purpose of this question is to identify the habit of using smokeless tobacco products such as chewing tobacco and/or snuff. If the answer is 'No / Don't know / Refused to answer', go to Id10418.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(NO/DK/Ref)' — write in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M76. `question / Id10414_a / constraint_message`
- **Item:** `question / Id10414_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:**
~~~text
"அவர் எப்போதாவது புகைபிடித்தாரா?" என்பதற்கு "இல்லை" எனத் தேர்ந்தெடுத்துவிட்டு, சிகரெட் அல்லது புகைக்குழாயைத் (pipe) தேர்ந்தெடுக்க முடியாது. தயவுசெய்து திரும்பிச் சென்று தேர்வுகளைத் திருத்தவும்.
~~~
- **Blind Back-Translation (Before):** `Having selected "No" for "Did he/they ever smoke?", one cannot select cigarette or pipe. Please go back and correct the selections.`
- **Corrected Text:**
~~~text
"அவர் எப்போதாவது புகைபிடித்தாரா?" என்பதற்கு "இல்லை" எனத் தேர்ந்தெடுத்துவிட்டு, சிகரெட் அல்லது புகைக்குழாய் என்பதைத் தேர்ந்தெடுக்க முடியாது. தயவுசெய்து திரும்பிச் சென்று தேர்வுகளைத் திருத்தவும்.
~~~
- **Verified Back-Translation (After):** `You cannot select cigarette or pipe after selecting 'No' to 'Did they ever smoke?'. Please go back and correct the selections.`
- **Clinical / Verbal Autopsy Rationale:** Leaves English '(pipe)' in constraint message; align with Tamil choice label without Latin script. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M77. `question / Id10414_b / constraint_message`
- **Item:** `question / Id10414_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:**
~~~text
"அவர் எப்போதாவது புகைபிடித்தாரா?" என்பதற்கு "இல்லை" எனத் தேர்ந்தெடுத்துவிட்டு, சிகரெட் அல்லது புகைக்குழாயைத் (pipe) தேர்ந்தெடுக்க முடியாது. தயவுசெய்து திரும்பிச் சென்று தேர்வுகளைத் திருத்தவும்.
~~~
- **Blind Back-Translation (Before):** `Having selected "No" for "Did he/they ever smoke?", one cannot select cigarette or pipe. Please go back and correct the selections.`
- **Corrected Text:**
~~~text
"அவர் எப்போதாவது புகைபிடித்தாரா?" என்பதற்கு "இல்லை" எனத் தேர்ந்தெடுத்துவிட்டு, சிகரெட் அல்லது புகைக்குழாய் என்பதைத் தேர்ந்தெடுக்க முடியாது. தயவுசெய்து திரும்பிச் சென்று தேர்வுகளைத் திருத்தவும்.
~~~
- **Verified Back-Translation (After):** `You cannot select cigarette or pipe after selecting 'No' to 'Did they ever smoke?'. Please go back and correct the selections.`
- **Clinical / Verbal Autopsy Rationale:** Leaves English '(pipe)' in constraint message; align with Tamil choice label without Latin script. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M78. `question / Id10435 / guidance_hint`
- **Item:** `question / Id10435 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">If the response is "NO/DK/Ref", then skip to Id10446.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">பதில் "இல்லை/தெரியாது/பதிலளிக்க மறுப்பு" (NO/DK/Ref) எனில், Id10446-க்குச் செல்லவும்.</span>
~~~
- **Blind Back-Translation (Before):** `If the answer is 'No/Don't know/Refused to answer' (NO/DK/Ref), go to Id10446.`
- **Corrected Text:**
~~~text
<span style="color:blue">பதில் "இல்லை / தெரியாது / பதிலளிக்க மறுத்தார்" எனில், Id10446-க்குச் செல்லவும்.</span>
~~~
- **Verified Back-Translation (After):** `If the answer is 'No / Don't know / Refused to answer', go to Id10446.`
- **Clinical / Verbal Autopsy Rationale:** Contains Latin '(NO/DK/Ref)' — write in Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M79. `question / Id10072 / guidance_hint`
- **Item:** `question / Id10072 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Record the full details of place of registration. This may include the name of the village/town/municipality where the death was registered. Enter “-“, if this information is not available. The project site may add a drop-down list of location options.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">பதிவு செய்யப்பட்ட இடத்தின் முழு விவரங்களையும் பதிவு செய்யவும். இதில் இறப்பு பதிவு செய்யப்பட்ட கிராமம்/நகரம்/நகராட்சியின் பெயர் அடங்கலாம். இந்தத் தகவல் கிடைக்கவில்லை என்றால் “-” என்று உள்ளிடவும். திட்டக் குழுவினர் இடங்களின் பட்டியலைத் தேர்வு செய்யும் வகையில் (drop-down list) வழங்கலாம்.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Record the full details of the place of registration. This may include the name of the village/city/municipality where the death was registered. If this information is unavailable, enter '-'. The project team may provide a selectable list of places (drop-down list).
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">பதிவு செய்யப்பட்ட இடத்தின் முழு விவரங்களையும் பதிவு செய்யவும். இதில் இறப்பு பதிவு செய்யப்பட்ட கிராமம்/நகரம்/நகராட்சியின் பெயர் அடங்கலாம். இந்தத் தகவல் கிடைக்கவில்லை என்றால் “-” என்று உள்ளிடவும். திட்டக் குழுவினர் இடங்களின் பட்டியலைத் தேர்ந்தெடுக்கும் பட்டியலாக வழங்கலாம்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
Record full details of the place of registration. This may include the name of the village/town/municipality where the death was registered. If this information is unavailable, enter '-'. The project team may provide a list of places as a dropdown/selection list.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains English '(drop-down list)' — keep in Tamil. (BT note: Includes English '(drop-down list)'.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M80. `question / Id10463 / guidance_hint`
- **Item:** `question / Id10463 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Ask if you can see the medical certificate of cause of death in order to record information about the cause of death. During country adaptation, countries should specify the specific name of the local civil registration authority that issues the Death Certificates; country adaptation should also indicate if there are other “certificates” such as the burial permit that this question may be confused with. Fill in the following questions only if you are shown the copy of the certificate. Do not fill in just based on oral statements. Record “NO” if medical information about the cause of death is not available. </span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இறப்புக்கான காரணம் பற்றிய தகவல்களைப் பதிவு செய்வதற்காக, இறப்புக்கான காரணத்திற்கான மருத்துவச் சான்றிதழைப் பார்க்க முடியுமா என்று கேட்கவும். நாட்டிற்கு ஏற்ப மாற்றியமைக்கும் போது, இறப்புச் சான்றிதழ்களை வழங்கும் உள்ளூர் பிறப்பு-இறப்பு பதிவுத் துறையின் குறிப்பிட்ட பெயரைக் குறிப்பிட வேண்டும்; அடக்கம் செய்வதற்கான அனுமதிச் சீட்டு போன்ற வேறு ஏதேனும் “சான்றிதழ்களுடன்” இந்தக் கேள்வி குழப்பிக்கொள்ளப்பட வாய்ப்புள்ளதா என்பதையும் குறிப்பிட வேண்டும். சான்றிதழின் நகல் உங்களிடம் காட்டப்பட்டால் மட்டுமே பின்வரும் கேள்விகளை நிரப்பவும். வாய்மொழியாகக் கூறப்படும் தகவல்களின் அடிப்படையில் மட்டும் நிரப்ப வேண்டாம். இறப்புக்கான காரணம் குறித்த மருத்துவத் தகவல் இல்லை என்றால் “இல்லை” (NO) எனப் பதிவு செய்யவும். </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
Ask whether you can see the medical certificate of cause of death in order to record information about the cause of death. When adapting to a country, the specific name of the local birth-death registration department issuing death certificates should be mentioned; whether this question might be confused with any other 'certificates' such as a burial permit should also be mentioned. Fill in the following questions only if a copy of the certificate is shown to you. Do not fill them in based solely on verbally reported information. If there is no medical information on the cause of death, record 'No' (NO).
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">இறப்புக்கான காரணம் பற்றிய தகவல்களைப் பதிவு செய்வதற்காக, இறப்புக்கான காரணத்திற்கான மருத்துவச் சான்றிதழைப் பார்க்க முடியுமா என்று கேட்கவும். நாட்டிற்கு ஏற்ப மாற்றியமைக்கும் போது, இறப்புச் சான்றிதழ்களை வழங்கும் உள்ளூர் பிறப்பு-இறப்புப் பதிவுத் துறையின் குறிப்பிட்ட பெயரைக் குறிப்பிட வேண்டும்; அடக்கம் செய்வதற்கான அனுமதிச் சீட்டு போன்ற வேறு ஏதேனும் “சான்றிதழ்களுடன்” இந்தக் கேள்வி குழப்பிக்கொள்ளப்பட வாய்ப்புள்ளதா என்பதையும் குறிப்பிட வேண்டும். சான்றிதழின் நகல் உங்களிடம் காட்டப்பட்டால் மட்டுமே பின்வரும் கேள்விகளை நிரப்பவும். வாய்மொழியாகக் கூறப்படும் தகவல்களின் அடிப்படையில் மட்டும் நிரப்ப வேண்டாம். இறப்புக்கான காரணம் குறித்த மருத்துவத் தகவல் இல்லை என்றால் “இல்லை” எனப் பதிவு செய்யவும். </span>
~~~
- **Verified Back-Translation (After):**
~~~text
Ask if you can see the medical certificate of cause of death in order to record cause-of-death information. When adapting for a country, specify the name of the local birth-and-death registration department that issues death certificates, and note whether this question might be confused with any other 'certificates' such as a burial permit. Fill in the following questions only if a copy of the certificate is shown to you. Do not fill based on verbal information alone. If medical cause-of-death information is unavailable, record 'No'.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains English '(NO)' — keep in Tamil. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M81. `question / Id10472 / guidance_hint`
- **Item:** `question / Id10472 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">List any contributing causes recorded in Part II of the death certificate.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இறப்புச் சான்றிதழின் பகுதி II-ல் (Part II) இறப்புக்குத் துணைக் காரணங்களாக ஏதேனும் பதிவு செய்யப்பட்டிருந்தால் அவற்றை எழுதவும்.</span>
~~~
- **Blind Back-Translation (Before):** `If any contributory causes of death are recorded in Part II (Part II) of the death certificate, write them down.`
- **Corrected Text:**
~~~text
<span style="color:blue">இறப்புச் சான்றிதழின் பகுதி 2-ல் இறப்புக்குத் துணைக் காரணங்களாக ஏதேனும் பதிவு செய்யப்பட்டிருந்தால் அவற்றை எழுதவும்.</span>
~~~
- **Verified Back-Translation (After):** `Write down any contributory causes of death recorded in Part 2 of the death certificate.`
- **Clinical / Verbal Autopsy Rationale:** Contains redundant English '(Part II)' — keep in Tamil. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M82. `question / Id10473 / guidance_hint`
- **Item:** `question / Id10473 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">List any contributing causes recorded in Part II of the death certificate.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">இறப்புச் சான்றிதழின் பகுதி II-ல் (Part II) இறப்புக்குத் துணைக் காரணங்களாக ஏதேனும் பதிவு செய்யப்பட்டிருந்தால் அவற்றை எழுதவும்.</span>
~~~
- **Blind Back-Translation (Before):** `If any contributory causes of death are recorded in Part II (Part II) of the death certificate, write them down.`
- **Corrected Text:**
~~~text
<span style="color:blue">இறப்புச் சான்றிதழின் பகுதி 2-ல் இறப்புக்குத் துணைக் காரணங்களாக ஏதேனும் பதிவு செய்யப்பட்டிருந்தால் அவற்றை எழுதவும்.</span>
~~~
- **Verified Back-Translation (After):** `Write down any contributory causes of death recorded in Part 2 of the death certificate.`
- **Clinical / Verbal Autopsy Rationale:** Contains redundant English '(Part II)' — keep in Tamil. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M83. `choice / sas01/1 / label`
- **Item:** `choice / sas01/1 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Private Cashless`
- **Previous Text:** `தனியார் பணமில்லா மருத்துவக் காப்பீடு (Cashless)`
- **Blind Back-Translation (Before):** `Private cashless medical insurance (Cashless)`
- **Corrected Text:** `தனியார் பணமில்லா மருத்துவக் காப்பீடு`
- **Verified Back-Translation (After):** `Private cashless medical insurance`
- **Clinical / Verbal Autopsy Rationale:** Leaves Latin '(Cashless)' in choice label; write purely in Tamil script. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M84. `choice / sas01/2 / label`
- **Item:** `choice / sas01/2 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Private Reimbursement`
- **Previous Text:** `தனியார் செலவுத் திரும்பப்பெறும் காப்பீடு (Reimbursement)`
- **Blind Back-Translation (Before):** `Private expense-reimbursement insurance (Reimbursement)`
- **Corrected Text:** `தனியார் மருத்துவச் செலவுத் திரும்பப்பெறும் காப்பீடு`
- **Verified Back-Translation (After):** `Private medical expense reimbursement insurance`
- **Clinical / Verbal Autopsy Rationale:** Leaves Latin '(Reimbursement)' in choice label; write purely in Tamil script. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### M85. `choice / sas01/5 / label`
- **Item:** `choice / sas01/5 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Employee based(ESI/CGHS/Others)`
- **Previous Text:** `ஊழியர் அடிப்படையிலான (ESI/CGHS/பிற)`
- **Blind Back-Translation (Before):** `Employee-based (ESI/CGHS/other)`
- **Corrected Text:** `தொழிலாளர் / அரசு ஊழியர் மருத்துவக் காப்பீடு (தொழிலாளர் அரசு காப்பீடு - ESI / மத்திய அரசு சுகாதாரத் திட்டம் - CGHS / பிற)`
- **Verified Back-Translation (After):** `Worker / government employee medical insurance (Employees' State Insurance - ESI / Central Government Health Scheme - CGHS / other)`
- **Clinical / Verbal Autopsy Rationale:** Expand abbreviations ESI/CGHS into clear Tamil ('தொழிலாளர் அரசு காப்பீடு / மத்திய அரசு சுகாதாரத் திட்டம் / பிற') per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M86. `choice / sas04/2 / label`
- **Item:** `choice / sas04/2 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `HCF`
- **Previous Text:** `HCF`
- **Blind Back-Translation (Before):** `HCF`
- **Corrected Text:** `மருத்துவமனை / சுகாதார நிலையம்`
- **Verified Back-Translation (After):** `Hospital / health centre`
- **Clinical / Verbal Autopsy Rationale:** Untranslated English copy (`en_copy`) and unexpanded abbreviation 'HCF' — must be plain Tamil 'மருத்துவமனை / சுகாதார நிலையம்' (per owner rule #18). (BT note: Raw English acronym 'HCF' with no Tamil translation (சுகாதார நிலையம் / மருத்துவமனை)!) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### M87. `question / sa07 / label`
- **Item:** `question / sa07 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `6. What transport was used to reach HCF from home`
- **Previous Text:** `6. வீட்டிலிருந்து மருத்துவமனை / சுகாதார நிலையத்திற்குச் (HCF) செல்ல எந்தப் போக்குவரத்து பயன்படுத்தப்பட்டது?`
- **Blind Back-Translation (Before):** `6. Which transport was used to go from home to the hospital / health facility (HCF)?`
- **Corrected Text:** `6. வீட்டிலிருந்து மருத்துவமனை / சுகாதார நிலையத்திற்குச் செல்ல எந்தப் போக்குவரத்து பயன்படுத்தப்பட்டது?`
- **Verified Back-Translation (After):** `6. What transport was used to go from home to the hospital / health centre?`
- **Clinical / Verbal Autopsy Rationale:** Contains Latin acronym '(HCF)'; expand cleanly in Tamil without raw English acronym per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M88. `question / sa07_a / label`
- **Item:** `question / sa07_a / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `6.1 Please specify the other transport used to reach HCF from home`
- **Previous Text:** `6.1 வீட்டிலிருந்து மருத்துவமனை / சுகாதார நிலையத்திற்குச் (HCF) செல்லப் பயன்படுத்தப்பட்ட பிற போக்குவரத்தைக் குறிப்பிடவும்`
- **Blind Back-Translation (Before):** `6.1 Specify the other transport used to go from home to the hospital / health facility (HCF)`
- **Corrected Text:** `6.1 வீட்டிலிருந்து மருத்துவமனை / சுகாதார நிலையத்திற்குச் செல்லப் பயன்படுத்தப்பட்ட பிற போக்குவரத்தைக் குறிப்பிடவும்`
- **Verified Back-Translation (After):** `6.1 Specify other transport used to go from home to the hospital / health centre`
- **Clinical / Verbal Autopsy Rationale:** Contains Latin acronym '(HCF)'; expand cleanly in Tamil without raw English acronym per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M89. `question / sa09 / label`
- **Item:** `question / sa09 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `7. How many HCF did you take the patient`
- **Previous Text:** `7. நோயாளியை எத்தனை மருத்துவமனைகளுக்கு / சுகாதார நிலையங்களுக்கு (HCF) அழைத்துச் சென்றீர்கள்?`
- **Blind Back-Translation (Before):** `7. To how many hospitals / health facilities (HCF) did you take the patient?`
- **Corrected Text:** `7. நோயாளியை எத்தனை மருத்துவமனைகளுக்கு / சுகாதார நிலையங்களுக்கு அழைத்துச் சென்றீர்கள்?`
- **Verified Back-Translation (After):** `7. To how many hospitals / health centres did you take the patient?`
- **Clinical / Verbal Autopsy Rationale:** Contains Latin acronym '(HCF)'; expand cleanly in Tamil without raw English acronym per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M90. `question / sa_tu15 / label`
- **Item:** `question / sa_tu15 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `14. Time taken to reach first HCF/physician consultant`
- **Previous Text:** `14. முதல் மருத்துவமனை (HCF) / மருத்துவரைச் சென்றடைய எடுத்த நேரம்`
- **Blind Back-Translation (Before):** `14. Time taken to reach the first hospital (HCF) / doctor`
- **Corrected Text:** `14. முதல் மருத்துவமனை / சுகாதார நிலையத்தை அல்லது மருத்துவர் ஆலோசனையைப் பெறச் சென்றடைய எடுத்த நேரம்`
- **Verified Back-Translation (After):** `14. Time taken to reach the first hospital / health centre or obtain a doctor's consultation`
- **Clinical / Verbal Autopsy Rationale:** Contains Latin acronym '(HCF)' and drops 'consultant/consultation' nuance; write in clean Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M91. `question / sa15 / label`
- **Item:** `question / sa15 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `14.1. Enter the time taken to reach first HCF/physician consultation (in ${sa_tu15})`
- **Previous Text:** `14.1. முதல் மருத்துவமனை (HCF) / மருத்துவர் ஆலோசனையை அடைய எடுத்த நேரத்தை உள்ளிடவும் (${sa_tu15}-இல்)`
- **Blind Back-Translation (Before):** `14.1. Enter the time taken to reach the first hospital (HCF) / doctor consultation (in ${sa_tu15})`
- **Corrected Text:** `14.1. முதல் மருத்துவமனை / சுகாதார நிலையத்தை அல்லது மருத்துவர் ஆலோசனையைப் பெறச் சென்றடைய எடுத்த நேரத்தை உள்ளிடவும் (${sa_tu15}-இல்)`
- **Verified Back-Translation (After):** `14.1. Enter the time taken to reach the first hospital / health centre or obtain a doctor's consultation (in ${sa_tu15})`
- **Clinical / Verbal Autopsy Rationale:** Contains Latin acronym '(HCF)'; write in clean Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M92. `question / sa_tu18 / label`
- **Item:** `question / sa_tu18 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `17. Time taken to reach the HCF where he/she died`
- **Previous Text:** `17. அவர் இறந்த மருத்துவமனையை (HCF) சென்றடைய எடுத்த நேரம்`
- **Blind Back-Translation (Before):** `17. Time taken to reach the hospital (HCF) where he/she died`
- **Corrected Text:** `17. அவர் இறந்த மருத்துவமனை / சுகாதார நிலையத்தைச் சென்றடைய எடுத்த நேரம்`
- **Verified Back-Translation (After):** `17. Time taken to reach the hospital / health centre where they died`
- **Clinical / Verbal Autopsy Rationale:** Contains Latin acronym '(HCF)'; write in clean Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### M93. `question / sa18 / label`
- **Item:** `question / sa18 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `17.1. Enter the time taken to reach the HCF where he/she died  (in ${sa_tu18})`
- **Previous Text:** `17.1. அவர் இறந்த மருத்துவமனையை (HCF) சென்றடைய எடுத்த நேரத்தை உள்ளிடவும் (${sa_tu18}-இல்)`
- **Blind Back-Translation (Before):** `17.1. Enter the time taken to reach the hospital (HCF) where he/she died (in ${sa_tu18})`
- **Corrected Text:** `17.1. அவர் இறந்த மருத்துவமனை / சுகாதார நிலையத்தைச் சென்றடைய எடுத்த நேரத்தை உள்ளிடவும் (${sa_tu18}-இல்)`
- **Verified Back-Translation (After):** `17.1. Enter the time taken to reach the hospital / health centre where they died (in ${sa_tu18})`
- **Clinical / Verbal Autopsy Rationale:** Contains Latin acronym '(HCF)'; write in clean Tamil per owner rule #18. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

## Part 2: Queued Human/Site Corrections (`source = imported`, 271 items)

### H1. `question / respondent_backgr / label`
- **Item:** `question / respondent_backgr / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Information on the respondent and background about interview`
- **Previous Text:** `பதிலளிப்பவர் மற்றும் நேர்காணல் பற்றிய பின்னணி பற்றிய தகவல்`
- **Blind Back-Translation (Before):** `Information about background about the respondent and the interview`
- **Corrected Text:** `பதிலளிப்பவர் பற்றிய தகவலும் நேர்காணலின் பின்னணி விவரமும்`
- **Verified Back-Translation (After):** `Information about the respondent and background details of the interview`
- **Clinical / Verbal Autopsy Rationale:** Awkward doubled postposition 'பதிலளிப்பவர் மற்றும் நேர்காணல் பற்றிய பின்னணி பற்றிய தகவல்' ('information about background about...'). (BT note: Double 'பற்றிய' ('about background about...').) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H2. `question / deceased_CRVS / label`
- **Item:** `question / deceased_CRVS / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Information about the deceased and vital registration`
- **Previous Text:** `இறந்தவர் மற்றும் முக்கிய புள்ளிவிவரங்கள்  பற்றிய தகவல்கள்`
- **Blind Back-Translation (Before):** `Information about the deceased and key statistics`
- **Corrected Text:** `இறந்தவர் மற்றும் பிறப்பு-இறப்புப் பதிவு பற்றிய தகவல்கள்`
- **Verified Back-Translation (After):** `Information about the deceased and birth-and-death registration`
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'vital registration' (civil birth/death registration) as 'முக்கிய புள்ளிவிவரங்கள்' ('key statistics'). (BT note: முக்கிய புள்ளிவிவரங்கள் literally 'key/vital statistics'; double space before பற்றிய.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H3. `question / narrat / label`
- **Item:** `question / narrat / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Open narrative`
- **Previous Text:** `விவரிப்பைத் திறக்கவும்`
- **Blind Back-Translation (Before):** `Open the narrative`
- **Corrected Text:** `திறந்த விவரிப்பு (பதிலளிப்பவரின் சொந்த வார்த்தைகளில் விவரிப்பு)`
- **Verified Back-Translation (After):** `Open narrative (description in the respondent's own words)`
- **Clinical / Verbal Autopsy Rationale:** Homonym error: translated adjective 'Open' in 'Open narrative' as imperative verb 'விவரிப்பைத் திறக்கவும்' ('Open the narrative!'). (BT note: Homonym/syntax error: 'Open' translated as imperative verb திறக்கவும் ('open [it]') instead of adjective 'open(-ended) narrative'.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H4. `question / signs_symptoms_final_illness / label`
- **Item:** `question / signs_symptoms_final_illness / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `General signs and symptoms associated with final illness`
- **Previous Text:** `இறுதி நோயுடன் தொடர்புடைய பொதுவான அறிகுறிகள் மற்றும் அறிகுறிகள்`
- **Blind Back-Translation (Before):** `General signs and signs associated with the final illness`
- **Corrected Text:** `இறுதி நோயுடன் தொடர்புடைய பொதுவான அடையாளங்களும் அறிகுறிகளும்`
- **Verified Back-Translation (After):** `General signs and symptoms associated with the final illness`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'அறிகுறிகள் மற்றும் அறிகுறிகள்' for 'signs and symptoms'. (BT note: அறிகுறிகள் மற்றும் அறிகுறிகள் repeats the same word twice ('symptoms/signs and symptoms/signs').) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H5. `question / neonatal_childB / label`
- **Item:** `question / neonatal_childB / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(neonatal_childB) Neonatal child questions part B`
- **Previous Text:** `(பிறந்த_குழந்தைB) பிறந்த குழந்தை கேள்விகள் பகுதி B`
- **Blind Back-Translation (Before):** `(born_babyB) Newborn baby questions Part B`
- **Corrected Text:** `(neonatal_childB) பிறந்த குழந்தைக்கான கேள்விகள் - பகுதி B`
- **Verified Back-Translation (After):** `(neonatal_childB) Questions for newborn baby - Part B`
- **Clinical / Verbal Autopsy Rationale:** Translated code identifier '(neonatal_childB)' as '(பிறந்த_குழந்தைB)'. (BT note: Code/variable identifier inside parentheses was translated into Tamil with underscore: (பிறந்த_குழந்தைB).) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H6. `question / mother_deliv / label`
- **Item:** `question / mother_deliv / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(mother_deliv) How was the baby delivered?`
- **Previous Text:** `(mother_deliv) குழந்தை எப்படிப் பிறந்தது?`
- **Blind Back-Translation (Before):** `(mother_deliv) How was the baby born?`
- **Corrected Text:** `குழந்தை எப்படிப் பிறந்தது? (பிரசவ முறை)`
- **Verified Back-Translation (After):** `How was the baby born? (Mode of delivery)`
- **Clinical / Verbal Autopsy Rationale:** Raw internal XLSForm variable identifier '(mother_deliv)' exposed in group header label. (BT note: Has parenthesized variable key (mother_deliv).) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H7. `question / Id10002 / hint`
- **Item:** `question / Id10002 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:red">Should be completed by the central office.HIGH corresponds to more than 1% of deaths due to HIV/AIDS, LOW around 0.1%, VERY LOW  less than 0.01%. Filling in during the interview is not mandatory. Usually the value is predetermined for the region.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:red">மத்திய அலுவலகத்தால் நிரப்பப்பட வேண்டும். HIV/AIDS காரணமாக ஏற்படும் இறப்புகள் 1% க்கும் மேலாக இருந்தால் அதிகம், 0.1% க்கு கீழ் குறைவு, 0.01% க்கும் கீழ் மிகவும் குறைவு. நேர்காணலின் போது நிரப்புவது கட்டாயமில்லை. பொதுவாக மதிப்பு குறிப்பிட்ட இடத்திற்கு முன்னரே தீர்மானிக்கப்படுகிறது.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:red">To be filled in by the central office. High if deaths caused by HIV/AIDS are over 1%, low if below 0.1%, very low if below 0.01%. It is not mandatory to fill this in during the interview. Usually the value is predetermined for the specific location.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:red">மத்திய அலுவலகத்தால் நிரப்பப்பட வேண்டும். எச்.ஐ.வி/எய்ட்ஸ் (HIV/AIDS) காரணமாக ஏற்படும் இறப்புகள் 1%-க்கும் மேலாக இருந்தால் 'அதிகம்', சுமார் 0.1% இருந்தால் 'குறைவு', 0.01%-க்கும் கீழ் இருந்தால் 'மிகக் குறைவு'. நேர்காணலின் போது நிரப்புவது கட்டாயமில்லை. பொதுவாக இந்த மதிப்பு அந்தப் பகுதிக்கு முன்னரே தீர்மானிக்கப்பட்டிருக்கும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:red">To be filled by the central office. If deaths due to HIV/AIDS are more than 1%, 'High'; if around 0.1%, 'Low'; if below 0.01%, 'Very low'. Filling during the interview is not mandatory. Usually this value is pre-determined for that area.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Changed 'LOW around 0.1%' to 'below 0.1%' ('0.1% க்கு கீழ்'). VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H8. `choice / HIGH_LOW_VERY/low / label`
- **Item:** `choice / HIGH_LOW_VERY/low / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Low`
- **Previous Text:** `குறைந்தது`
- **Blind Back-Translation (Before):** `At least / Minimum`
- **Corrected Text:** `குறைவு`
- **Verified Back-Translation (After):** `Low`
- **Clinical / Verbal Autopsy Rationale:** Translated 'Low' as 'குறைந்தது' ('at least / minimum') instead of 'குறைவு'. (BT note: குறைந்தது literally means 'at least' or 'minimum' rather than 'Low' (குறைவு).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H9. `question / Id10003 / hint`
- **Item:** `question / Id10003 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:red">Should be completed by the central office.HIGH corresponds to more than 1% of deaths due to malaria, LOW around 0.1%, VERY LOW less than 0.01%. Filling in during the interview is not mandatory. Usually the value is predetermined for the region.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:red">மத்திய அலுவலகத்தால் நிரப்பப்பட வேண்டும். மலேரியாவால் ஏற்படும் இறப்புகள் 1% க்கும் மேலாக இருந்தால் அதிகம், 0.1% க்கு கீழ் குறைவு, 0.01% க்கும் கீழ் மிகவும் குறைவு. நேர்காணலின் போது நிரப்புவது கட்டாயமில்லை. பொதுவாக மதிப்பு குறிப்பிட்ட இடத்திற்கு முன்னரே தீர்மானிக்கப்படுகிறது.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:red">To be filled in by the central office. High if deaths caused by malaria are over 1%, low if below 0.1%, very low if below 0.01%. It is not mandatory to fill this in during the interview. Usually the value is predetermined for the specific location.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:red">மத்திய அலுவலகத்தால் நிரப்பப்பட வேண்டும். மலேரியாவால் ஏற்படும் இறப்புகள் 1%-க்கும் மேலாக இருந்தால் 'அதிகம்', சுமார் 0.1% இருந்தால் 'குறைவு', 0.01%-க்கும் கீழ் இருந்தால் 'மிகக் குறைவு'. நேர்காணலின் போது நிரப்புவது கட்டாயமில்லை. பொதுவாக இந்த மதிப்பு அந்தப் பகுதிக்கு முன்னரே தீர்மானிக்கப்பட்டிருக்கும்.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:red">To be filled by the central office. If deaths due to malaria are more than 1%, 'High'; if around 0.1%, 'Low'; if below 0.01%, 'Very low'. Filling during the interview is not mandatory. Usually this value is pre-determined for that area.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Changed 'LOW around 0.1%' to 'below 0.1%' ('0.1% க்கு கீழ்'). VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H10. `choice / select_58/wet / label`
- **Item:** `choice / select_58/wet / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Wet`
- **Previous Text:** `ஈரமான`
- **Blind Back-Translation (Before):** `Wet/damp`
- **Corrected Text:** `மழைக்காலம்`
- **Verified Back-Translation (After):** `Rainy/wet season`
- **Clinical / Verbal Autopsy Rationale:** Translated wet season as 'ஈரமான' ('damp/wet', like a wet cloth). (BT note: ஈரமான literally means physically 'wet/moist' rather than rainy/monsoon season.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H11. `choice / select_58/dry / label`
- **Item:** `choice / select_58/dry / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Dry`
- **Previous Text:** `உலர்ந்த`
- **Blind Back-Translation (Before):** `Dry`
- **Corrected Text:** `வறண்ட காலம் (கோடைக்காலம்)`
- **Verified Back-Translation (After):** `Dry season (summer)`
- **Clinical / Verbal Autopsy Rationale:** Translated dry season as 'உலர்ந்த' ('dried out', like dry cloth). (BT note: உலர்ந்த literally means 'dried out/dry' (adjective).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H12. `question / Id10008 / hint`
- **Item:** `question / Id10008 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `First verify if the respondent is a family member, and only if it is not a family member choose the other categories like health worker or public official.`
- **Previous Text:**
~~~text
முதலில் பிரதிவாதி ஒரு குடும்ப உறுப்பினரா என்பதைச் சரிபார்க்கவும், அது குடும்ப உறுப்பினராக இல்லாவிட்டால் மட்டுமே சுகாதாரப் பணியாளர் அல்லது பொது அதிகாரி போன்ற பிற வகைகளைத் தேர்வு செய்யவும்.
~~~
- **Blind Back-Translation (Before):** `First check whether the defendant is a family member, and only if it is not a family member choose other categories such as health worker or public official.`
- **Corrected Text:**
~~~text
முதலில் பதிலளிப்பவர் ஒரு குடும்ப உறுப்பினரா என்பதைச் சரிபார்க்கவும்; அவர் குடும்ப உறுப்பினராக இல்லாவிட்டால் மட்டுமே சுகாதாரப் பணியாளர் அல்லது அரசு அதிகாரி போன்ற பிற வகைகளைத் தேர்வு செய்யவும்.
~~~
- **Verified Back-Translation (After):**
~~~text
First check whether the respondent is a family member; only if they are not a family member select other categories such as health worker or government official.
~~~
- **Clinical / Verbal Autopsy Rationale:** Translated 'respondent' as 'பிரதிவாதி' (defendant in a court lawsuit). (BT note: Mistranslates 'respondent' as 'பிரதிவாதி' ('defendant' in a court/legal case), and refers to the person with neuter pronoun 'அது' ('it').) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H13. `choice / select_32/spouse / label`
- **Item:** `choice / select_32/spouse / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Spouse`
- **Previous Text:** `தாம்பத்ய துணை`
- **Blind Back-Translation (Before):** `Conjugal partner / Spouse`
- **Corrected Text:** `கணவர் / மனைவி (வாழ்க்கைத் துணை)`
- **Verified Back-Translation (After):** `Husband / wife (spouse)`
- **Clinical / Verbal Autopsy Rationale:** Overly literary/Sanskritised 'தாம்பத்ய துணை' ('conjugal partner') instead of plain spoken Tamil 'கணவர் / மனைவி (வாழ்க்கைத் துணை)' for villager comprehension. (BT note: தாம்பத்ய துணை is formal/literary ('conjugal/marital partner').) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H14. `choice / select_32/Ref / label`
- **Item:** `choice / select_32/Ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்தல்`
- **Blind Back-Translation (Before):** `Refusal to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Standardise 'Refused to answer' across instrument. (BT note: Verbal noun மறுத்தல் ('refusing / refusal to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H15. `question / Id10009 / hint`
- **Item:** `question / Id10009 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
The period leading to her/his death refers to the period when the illness that led to death started; the period of time when the person was ill leading to her/his death. It could be 2 days, 1 week, 3 months, etc.
~~~
- **Previous Text:**
~~~text
அவர் மரணத்திற்கு வழிவகுத்த காலம் என்பது மரணத்திற்கு வழிவகுத்த நோய் தொடங்கிய காலத்தைக் குறிக்கிறது; நபர் நோய்வாய்ப்பட்டு அவள்/அவள் மரணத்திற்கு வழிவகுத்த காலத்தைக் குறிக்கிறது. இது 2 நாட்கள், 1 வாரம், 3 மாதங்கள் போன்றவையாக இருக்கலாம்.
~~~
- **Blind Back-Translation (Before):**
~~~text
The period leading to his/their death refers to the period when the illness leading to death began; it refers to the period when the person fell ill leading up to she/she death. This may be 2 days, 1 week, 3 months, etc.
~~~
- **Corrected Text:**
~~~text
இறப்புக்கு முந்தைய காலகட்டம் என்பது இறப்புக்குக் காரணமான நோய் தொடங்கிய காலத்தைக் குறிக்கிறது; அதாவது அந்த நபர் நோய்வாய்ப்பட்டு இறப்பு வரை இருந்த கால அளவு. இது 2 நாட்கள், 1 வாரம், 3 மாதங்கள் போன்றவையாக இருக்கலாம்.
~~~
- **Verified Back-Translation (After):**
~~~text
The period before death refers to the period when the illness that caused death began; that is, the duration from when the person fell ill until death. This could be 2 days, 1 week, 3 months, etc.
~~~
- **Clinical / Verbal Autopsy Rationale:** Garbled pronoun 'அவள்/அவள் மரணத்திற்கு' ('she/she death'). (BT note: Garbled pronouns: starts with 'அவர்' (he/honorific) and later says 'அவள்/அவள் மரணத்திற்கு' (literally 'she/she to death', duplicated 'she' without possessive suffix).) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H16. `choice / YES_NO_DK_REF/ref / label`
- **Item:** `choice / YES_NO_DK_REF/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்துவிட்டேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'பதில் அளிக்க மறுத்துவிட்டேன்' ('I refused to answer') on 224 questions. (BT note: 1st-person singular past tense மறுத்துவிட்டேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H17. `question / Id10011 / label`
- **Item:** `question / Id10011 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10011) Start time of the interview`
- **Previous Text:** `(Id 10011) நேர்காணல் தொடங்கும் நேரம்`
- **Blind Back-Translation (Before):** `(Id 10011) Interview start time`
- **Corrected Text:** `(Id10011) நேர்காணல் தொடங்கும் நேரம்`
- **Verified Back-Translation (After):** `(Id10011) Interview start time`
- **Clinical / Verbal Autopsy Rationale:** Broken question ID spacing '(Id 10011)'. (BT note: Extra space inside ID code: '(Id 10011)' instead of '(Id10011)'.) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H18. `question / Id10017 / label`
- **Item:** `question / Id10017 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10017) What was the first or given name(s) of the deceased?`
- **Previous Text:** `(Id10017) இறந்தவரின் முதல் அல்லது முழு பெயர்என்ன?`
- **Blind Back-Translation (Before):** `(Id10017) What is the first or full name of the deceased?`
- **Corrected Text:** `(Id10017) இறந்தவரின் முதல் பெயர் (இயற்பெயர்) என்ன?`
- **Verified Back-Translation (After):** `(Id10017) What was the deceased's first name (given name)?`
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'first or given name' as 'முதல் அல்லது முழு பெயர்' ('first or FULL name'). (BT note: Missing space in பெயர்என்ன.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H19. `question / Id10018 / label`
- **Item:** `question / Id10018 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10018) What was the surname(s) (or family name(s)) of the deceased?`
- **Previous Text:** `(Id10018) இறந்தவரின் குடும்பப்பெயர்(கள்) (அல்லது குடும்பப் பெயர்(கள்)) என்ன?`
- **Blind Back-Translation (Before):** `(Id10018) What is the surname(s) (or family name(s)) of the deceased?`
- **Corrected Text:** `(Id10018) இறந்தவரின் குடும்பப் பெயர் (அல்லது துணைப் பெயர்) என்ன?`
- **Verified Back-Translation (After):** `(Id10018) What was the deceased's family name (or surname)?`
- **Clinical / Verbal Autopsy Rationale:** Leaked parenthetical plural calque '(கள்)' twice and duplicated 'குடும்பப்பெயர்(கள்) (அல்லது குடும்பப் பெயர்(கள்))'. (BT note: Leaks parenthetical Tamil plural suffix '(கள்)' twice: குடும்பப்பெயர்(கள்) (அல்லது குடும்பப் பெயர்(கள்)).) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H20. `choice / YES_NO_REF/ref / label`
- **Item:** `choice / YES_NO_REF/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்துவிட்டேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்துவிட்டேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H21. `question / displayAgeNeonate / label`
- **Item:** `question / displayAgeNeonate / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `NEONATE was ${ageInDays} days old.`
- **Previous Text:** `பிறந்த குழந்தையின் வயது(நாட்களில்)`
- **Blind Back-Translation (Before):** `Age of newborn baby(in days)`
- **Corrected Text:** `பிறந்த குழந்தையின் வயது ${ageInDays} நாட்கள்.`
- **Verified Back-Translation (After):** `The newborn baby's age is ${ageInDays} days.`
- **Clinical / Verbal Autopsy Rationale:** Dropped ${ageInDays} placeholder so computed age is hidden on the age-verification screen. (BT note: Missing space before parenthesis.) VA impact: Restores dynamic XLSForm ${...} variable interpolation so computed values/ages display accurately on screen during the interview.

### H22. `question / displayAgeChild / label`
- **Item:** `question / displayAgeChild / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `CHILD was ${ageInYears} years ${ageInMonths} months and ${ageInMonthsRemain} days old.`
- **Previous Text:** `குழந்தையின் வயது(மாதங்களில்)`
- **Blind Back-Translation (Before):** `Age of child(in months)`
- **Corrected Text:** `குழந்தையின் வயது ${ageInYears} ஆண்டுகள், ${ageInMonths} மாதங்கள், ${ageInMonthsRemain} நாட்கள்.`
- **Verified Back-Translation (After):** `The child's age is ${ageInYears} years, ${ageInMonths} months, ${ageInMonthsRemain} days.`
- **Clinical / Verbal Autopsy Rationale:** Dropped all three ${ageIn...} placeholders and mislabelled as '(in months)'. (BT note: Missing space before parenthesis.) VA impact: Restores dynamic XLSForm ${...} variable interpolation so computed values/ages display accurately on screen during the interview.

### H23. `question / displayAgeAdult / label`
- **Item:** `question / displayAgeAdult / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `ADULT was ${ageInYears} years old.`
- **Previous Text:** `பெரியவரின் வயது(வருடங்களில்)`
- **Blind Back-Translation (Before):** `Age of adult(in years)`
- **Corrected Text:** `பெரியவரின் வயது ${ageInYears} ஆண்டுகள்.`
- **Verified Back-Translation (After):** `The adult's age is ${ageInYears} years.`
- **Clinical / Verbal Autopsy Rationale:** Dropped ${ageInYears} placeholder so computed age is hidden on the age-verification screen. (BT note: Missing space before parenthesis.) VA impact: Restores dynamic XLSForm ${...} variable interpolation so computed values/ages display accurately on screen during the interview.

### H24. `question / age_group / hint`
- **Item:** `question / age_group / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(1) Neonatal 0-27 completed days; (2) Child 28 days - through 11 years; (3) Adult - above 12 years.`
- **Previous Text:** `(1) பிறந்த குழந்தை 0-27 நிறைவு நாட்கள்; (2) குழந்தை 28 நாட்கள் - 11 வயது வரை; (3) பெரியவர் - 12 வயதுக்கு மேல்.`
- **Blind Back-Translation (Before):** `(1) Newborn baby 0-27 completed days; (2) Child 28 days - up to 11 years; (3) Adult - above 12 years.`
- **Corrected Text:** `(1) புதிதாகப் பிறந்த குழந்தை: 0-27 நிறைவடைந்த நாட்கள்; (2) குழந்தை: 28 நாட்கள் முதல் 11 வயது முடிய; (3) பெரியவர்: 12 வயது மற்றும் அதற்கு மேல்.`
- **Verified Back-Translation (After):** `(1) Newborn baby: 0-27 completed days; (2) Child: 28 days up to 11 years; (3) Adult: 12 years and above.`
- **Clinical / Verbal Autopsy Rationale:** Age boundary gap: translated 'above 12 years' (adult age group >=12 years, since child is through 11 years) as '12 வயதுக்கு மேல்' ('over 12 years'), leaving exact age 12 excluded. (BT note: Says '12 வயதுக்கு மேல்' ('above/over 12 years') rather than '12 years and above', leaving exact age 12 ambiguous.) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H25. `choice / select_18/home / label`
- **Item:** `choice / select_18/home / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Home`
- **Previous Text:** `முகப்பு`
- **Blind Back-Translation (Before):** `Homepage / Front page`
- **Corrected Text:** `வீடு`
- **Verified Back-Translation (After):** `Home`
- **Clinical / Verbal Autopsy Rationale:** Translated 'Home' (place of death) as 'முகப்பு' (website Homepage / building facade). (BT note: UI homonym error: முகப்பு means 'webpage/app home screen' or 'facade/front', NOT a residential house/home (வீடு)!) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H26. `choice / select_18/Ref / label`
- **Item:** `choice / select_18/Ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்துவிட்டது`
- **Blind Back-Translation (Before):** `It refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Neuter 'பதில் அளிக்க மறுத்துவிட்டது' ('It refused to answer'). (BT note: Neuter 3rd-person singular past tense மறுத்துவிட்டது ('it refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H27. `question / Id10487 / label`
- **Item:** `question / Id10487 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10487) In the two weeks before death, did (s)he live with, visit, or care for someone who had any COVID-19 symptoms or a positive COVID-19 test?`
- **Previous Text:**
~~~text
(Id10487) இறப்பதற்கு இரண்டு வாரங்களுக்கு முன்பு, அவர் (கள்) ஏதேனும் COVID-19 அறிகுறிகள் அல்லது COVID-19 சோதனையால் உருதிசெய்யப்பட்ட ஒருவருடன் வாழ்ந்தாரா, சந்தித்தாரா அல்லது பராமரித்தாரா?
~~~
- **Blind Back-Translation (Before):** `(Id10487) Two weeks before dying, did he/she (s) live with, meet, or care for someone who had any COVID-19 symptoms or was confirmed by a COVID-19 test?`
- **Corrected Text:**
~~~text
(Id10487) இறப்பதற்கு முந்தைய இரண்டு வாரங்களில், கோவிட்-19 அறிகுறிகள் இருந்த அல்லது கோவிட்-19 பரிசோதனையில் தொற்று உறுதிசெய்யப்பட்ட ஒருவருடன் அவர் வசித்தாரா, அவரைச் சந்தித்தாரா அல்லது கவனித்துக்கொண்டாரா?
~~~
- **Verified Back-Translation (After):** `(Id10487) In the two weeks before death, did they live with, visit/meet, or care for someone who had COVID-19 symptoms or a confirmed positive COVID-19 test?`
- **Clinical / Verbal Autopsy Rationale:** Leaked '(கள்)' from '(s)he', spelling error 'உருதிசெய்யப்பட்ட', and Latin 'COVID-19' instead of Tamil script 'கோவிட்-19' (per owner rule #16). (BT note: Leaks parenthetical plural suffix 'அவர் (கள்)' (calque of 's(h)e'); spelling error உருதிசெய்யப்பட்ட (for உறுதிசெய்யப்பட்ட); 'two weeks before dying' instead of 'in the two weeks before death'.) VA impact: Normalizes COVID-19 to Tamil script ('கோவிட்-19') per project convention while preserving recognition across all field interviewers.

### H28. `question / Id10487 / hint`
- **Item:** `question / Id10487 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
COVID-19 symptoms include fever, difficulty breathing, cough, extreme fatigue, and changes in sense of smell or taste. In case of neonates or young children, please omit “care for”.
~~~
- **Previous Text:**
~~~text
கோவிட்-19 அறிகுறிகளில் காய்ச்சல், சுவாசிப்பதில் சிரமம், இருமல், மிகுந்த சோர்வு மற்றும் வாசனை அல்லது சுவை உணர்வில் ஏற்படும் மாற்றங்கள் ஆகியவை அடங்கும்.  பிறந்த குழந்தைகள் அல்லது சிறு குழந்தைகள் இருந்தால், தயவுசெய்து "கவனிப்பு" என்பதைத் தவிர்க்கவும்.
~~~
- **Blind Back-Translation (Before):**
~~~text
COVID-19 symptoms include fever, difficulty breathing, cough, extreme fatigue, and changes in the sense of smell or taste. If there are newborn babies or young children, please skip/avoid "observation/attention".
~~~
- **Corrected Text:**
~~~text
கோவிட்-19 அறிகுறிகளில் காய்ச்சல், மூச்சு விடுவதில் சிரமம், இருமல், மிகுந்த உடல் சோர்வு மற்றும் வாசனை அல்லது சுவை உணர்வில் ஏற்படும் மாற்றங்கள் ஆகியவை அடங்கும். புதிதாகப் பிறந்த குழந்தைகள் அல்லது சிறு குழந்தைகளாக இருந்தால், தயவுசெய்து “கவனித்துக்கொண்டாரா” என்பதைத் தவிர்த்துக் கேட்கவும்.
~~~
- **Verified Back-Translation (After):**
~~~text
COVID-19 symptoms include fever, difficulty breathing, cough, extreme fatigue, and changes in the sense of smell or taste. For newborns or young children, please omit 'care for' when asking.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'In case of neonates or young children, please omit "care for"' as 'பிறந்த குழந்தைகள் அல்லது சிறு குழந்தைகள் இருந்தால், தயவுசெய்து "கவனிப்பு" என்பதைத் தவிர்க்கவும்' ('if there are babies, avoid observation'), mismatching verb 'பராமரித்தாரா' in Id10487 label. VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H29. `choice / select_500/naturalized_citizen / label`
- **Item:** `choice / select_500/naturalized_citizen / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Naturalized citizen`
- **Previous Text:** `இயற்கைப்படுத்தப்பட்ட குடிமகன்`
- **Blind Back-Translation (Before):** `Made-natural citizen / Naturalized citizen`
- **Corrected Text:** `இயல்புரிமை பெற்ற குடிமகன் (பதிவு வழி குடியுரிமை)`
- **Verified Back-Translation (After):** `Naturalized citizen (citizenship by registration)`
- **Clinical / Verbal Autopsy Rationale:** Translated 'Naturalized citizen' as 'இயற்கைப்படுத்தப்பட்ட குடிமகன்' ('citizen made natural/organic'). (BT note: Literal calque இயற்கைப்படுத்தப்பட்ட குடிமகன் ('made-nature citizen' from English 'naturalized').) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H30. `question / Id10055 / hint`
- **Item:** `question / Id10055 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `For perinatal cases, just ask for the address of the health facility or if released and at home, the home address.`
- **Previous Text:** `பிரசவத்திற்குப் பிந்தைய நிகழ்வுகளுக்கு, சுகாதார நிலையத்தின் முகவரியைக் கேளுங்கள் அல்லது விடுவிக்கப்படு, வீட்டில் இருந்தால் வீட்டு முகவரியைக் கேளுங்கள்.`
- **Blind Back-Translation (Before):** `For post-delivery events, ask for the address of the health center, or [being] discharged, if at home ask for the home address.`
- **Corrected Text:** `பிறப்பை ஒட்டிய (பச்சிளம் குழந்தை) இறப்புகளுக்கு, மருத்துவமனையின் முகவரியையோ, அல்லது மருத்துவமனையிலிருந்து வீடு திரும்பியிருந்தால் வீட்டு முகவரியையோ கேட்கவும்.`
- **Verified Back-Translation (After):** `For perinatal (newborn infant) deaths, ask for the address of the hospital, or if they had returned home from the hospital, ask for the home address.`
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'perinatal' as 'பிரசவத்திற்குப் பிந்தைய' (postpartum only) plus typo 'விடுவிக்கப்படு'. VA impact: Restores exact clinical symptom/anatomical meaning so lay respondents report accurate clinical signs for physician/algorithmic COD coding.

### H31. `choice / select_19/single / label`
- **Item:** `choice / select_19/single / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Single`
- **Previous Text:** `தனிமையில் இருப்பவர்`
- **Blind Back-Translation (Before):** `Person who is lonely / in solitude`
- **Corrected Text:** `திருமணமாகாதவர்`
- **Verified Back-Translation (After):** `Unmarried / single`
- **Clinical / Verbal Autopsy Rationale:** Translated marital status 'Single' as 'தனிமையில் இருப்பவர்' ('a lonely person / living in solitude'). (BT note: Homonym error: தனிமையில் இருப்பவர் means 'someone who is alone / lonely / in solitude', NOT 'unmarried / single' (திருமணமாகாதவர்)!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H32. `choice / select_19/widowed / label`
- **Item:** `choice / select_19/widowed / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Widowed`
- **Previous Text:** `விதவை`
- **Blind Back-Translation (Before):** `Widow`
- **Corrected Text:** `துணையை இழந்தவர் (விதவை / தபுதாரர்)`
- **Verified Back-Translation (After):** `Widowed (lost spouse - widow / widower)`
- **Clinical / Verbal Autopsy Rationale:** Used female-only 'விதவை' even when the deceased is an adult man. (BT note: விதவை specifically refers to a female widow (excludes widower).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H33. `choice / select_19/too_young_to_be_married / label`
- **Item:** `choice / select_19/too_young_to_be_married / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Too young to be married`
- **Previous Text:** `திருமணம் செய்து கொள்ள மிகவும் இளமையாக இருக்கிறார்`
- **Blind Back-Translation (Before):** `Is too young to get married`
- **Corrected Text:** `திருமண வயதை அடையாதவர் (மிகவும் சிறிய வயது)`
- **Verified Back-Translation (After):** `Too young to be married (under marriageable age)`
- **Clinical / Verbal Autopsy Rationale:** Uses present tense 'இளமையாக இருக்கிறார்' ('is too young') for a deceased person instead of past/participial form. (BT note: Present tense இருக்கிறார் ('is too young') for a deceased person.) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H34. `choice / select_19/Ref / label`
- **Item:** `choice / select_19/Ref / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் சொல்ல மறுக்கிறார்`
- **Blind Back-Translation (Before):** `He/she refuses to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Inconsistent present tense 'பதில் சொல்ல மறுக்கிறார்' vs standard past 'பதிலளிக்க மறுத்தார்' across Refused options. (BT note: Present tense மறுக்கிறார்.) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H35. `choice / select_23/higher_than_secondary_school / label`
- **Item:** `choice / select_23/higher_than_secondary_school / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Higher than secondary school`
- **Previous Text:** `உயர்நிலைப் பள்ளியை விட உயர்நிலைப் பள்ளி`
- **Blind Back-Translation (Before):** `High school than high school`
- **Corrected Text:** `மேல்நிலைப் பள்ளி அல்லது கல்லூரிக் கல்வி (உயர்நிலைப் பள்ளிக்கு மேல்)`
- **Verified Back-Translation (After):** `Higher secondary school or college education (higher than secondary school)`
- **Clinical / Verbal Autopsy Rationale:** Translated 'Higher than secondary school' as 'உயர்நிலைப் பள்ளியை விட உயர்நிலைப் பள்ளி' ('Secondary school than secondary school'). (BT note: Garbled repetition: உயர்நிலைப் பள்ளியை விட உயர்நிலைப் பள்ளி literally says 'high school than high school' instead of 'higher than secondary school'!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H36. `question / Id10064 / label`
- **Item:** `question / Id10064 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10064) Was (s)he able to read and/or write?`
- **Previous Text:** `(Id10064) (அவரால்) படிக்கவும்/அல்லது எழுதவும் முடிந்ததா?`
- **Blind Back-Translation (Before):** `(Id10064) Was (he/she) able to read and/or write?`
- **Corrected Text:** `(Id10064) அவரால் படிக்க மற்றும்/அல்லது எழுத முடிந்ததா?`
- **Verified Back-Translation (After):** `(Id10064) Was he/she able to read and/or write?`
- **Clinical / Verbal Autopsy Rationale:** Artifact parentheses around pronoun '(அவரால்)' calqued from English '(s)he'. (BT note: Parentheses around pronoun (அவரால்).) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H37. `choice / select_25/home-maker / label`
- **Item:** `choice / select_25/home-maker / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Home-maker`
- **Previous Text:** `வீட்டு வேலை செய்பவர்`
- **Blind Back-Translation (Before):** `Person who does housework / Domestic worker`
- **Corrected Text:** `இல்லத்தரசி / வீட்டைக் கவனித்துக்கொண்டவர்`
- **Verified Back-Translation (After):** `Homemaker / person who looked after the home`
- **Clinical / Verbal Autopsy Rationale:** Semantic shift: 'வீட்டு வேலை செய்பவர்' commonly means domestic worker/housemaid in Tamil rather than 'Home-maker' ('இல்லத்தரசி / வீட்டைக் கவனிப்பவர்'). (BT note: வீட்டு வேலை செய்பவர் commonly means domestic servant/housemaid rather than homemaker/housewife (இல்லத்தரசி / குடும்பத் தலைவி).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H38. `question / Id10066 / label`
- **Item:** `question / Id10066 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10066) What was her/his occupation, that is, what kind of work did (s)he mainly do?`
- **Previous Text:** `(Id10066) அவள்/அவரது தொழில் என்ன, அதாவது, அவர் முக்கியமாக என்ன வகையான வேலையைச் செய்தார் (கள்)?`
- **Blind Back-Translation (Before):** `(Id10066) What was her/his occupation, that is, what kind of work did he/she mainly do (s)?`
- **Corrected Text:** `(Id10066) அவரது தொழில் என்ன, அதாவது அவர் முக்கியமாக என்ன வகையான வேலை செய்தார்?`
- **Verified Back-Translation (After):** `(Id10066) What was their occupation, that is, what kind of work did they mainly do?`
- **Clinical / Verbal Autopsy Rationale:** Leaked trailing '(கள்)' from '(s)he' and 'அவள்/அவரது'. (BT note: Leaks parenthetical plural suffix '(கள்)' attached after finite verb செய்தார் (கள்)!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H39. `question / noteon / label`
- **Item:** `question / noteon / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Record detailed notes of response or audio record the response if the option is available. If needed, probe the respondent for additional details on when the deceased recognized symptoms, abnormalities, care sought, etc. Ask the respondent if any medical records from the time preceding death are available and record any relevant information. Some of the following questions may be repetetive or irrelevant to the respondent but they are very important in the COD assignment process.
~~~
- **Previous Text:**
~~~text
விருப்பம் இருந்தால், பதிலின் விரிவான குறிப்புகளைப் பதிவு செய்யவும் அல்லது பதிலை ஆடியோவில் பதிவு செய்யவும். தேவைப்பட்டால், இறந்தவர் எப்போது அறிகுறிகள், அசாதாரணங்கள், கோரப்பட்ட கவனிப்பு  போன்றவற்றைக் கண்டறிந்தார் என்பது குறித்த கூடுதல் விவரங்களுக்கு பதிலளிப்பவரை விசாரிக்கவும். மரணத்திற்கு முந்தைய நேரத்திலிருந்து ஏதேனும் மருத்துவ பதிவுகள் கிடைக்குமா என்று பதிலளிப்பவரிடம் கேட்டு, ஏதேனும் தொடர்புடைய தகவல்களைப் பதிவு செய்யவும். பின்வரும் கேள்விகளில் சில பதிலளிப்பவருக்கு மீண்டும் மீண்டும் அல்லது பொருத்தமற்றதாக இருக்கலாம், ஆனால் அவை COD ஒதுக்கீட்டு செயல்பாட்டில் மிகவும் முக்கியமானவை.
~~~
- **Blind Back-Translation (Before):**
~~~text
If there is an option/preference, record detailed notes of the answer or record the answer in audio. If needed, probe/inquire the respondent for further details on when the deceased detected symptoms, abnormalities, requested care, etc. Ask the respondent if any medical records are available from the time before death, and record any relevant information. Some of the following questions may seem repetitive or irrelevant to the respondent, but they are very important in the COD assignment process.
~~~
- **Corrected Text:**
~~~text
வசதி இருந்தால், பதிலளிப்பவர் கூறுவதை விரிவான குறிப்புகளாக எழுதிப் பதிவு செய்யவும் அல்லது ஒலிப்பதிவு (ஆடியோ பதிவு) செய்யவும். தேவைப்பட்டால், இறந்தவருக்கு எப்போது அறிகுறிகளும் உடல்நல மாற்றங்களும் தெரிந்தன, என்ன மருத்துவ சிகிச்சை நாடப்பட்டது போன்ற கூடுதல் விவரங்களைப் பதிலளிப்பவரிடம் கேட்டுத் தெரிந்துகொள்ளவும். இறப்பதற்கு முந்தைய காலத்திய மருத்துவ ஆவணங்கள் ஏதேனும் உள்ளனவா என்று பதிலளிப்பவரிடம் கேட்டு, தொடர்புடைய விவரங்களைப் பதிவு செய்யவும். பின்வரும் கேள்விகளில் சில பதிலளிப்பவருக்குத் திரும்பத் திரும்பக் கேட்பது போலவோ அல்லது தொடர்பில்லாதது போலவோ தோன்றலாம், ஆனால் இறப்புக்கான காரணத்தைத் தீர்மானிக்கும் செயல்முறையில் அவை மிகவும் முக்கியமானவை.
~~~
- **Verified Back-Translation (After):**
~~~text
If feasible, write down detailed notes of what the respondent says or make an audio recording. If needed, ask the respondent for additional details such as when signs and health changes appeared in the deceased and what medical care was sought. Ask the respondent whether there are any medical documents from the period prior to death and record relevant details. Some of the following questions may seem repetitive or irrelevant to the respondent, but they are very important in the process of determining the cause of death.
~~~
- **Clinical / Verbal Autopsy Rationale:** Awkward passive calque 'கோரப்பட்ட கவனிப்பு ... கண்டறிந்தார்' ('detected requested care') for 'care sought', and unexpanded English acronym 'COD' (per owner abbreviation rule #18, expand to 'இறப்புக்கான காரணம்'). (BT note: 'கோரப்பட்ட கவனிப்பு' literally 'requested care' (awkward passive calque of 'care sought', and grammatically governed by கண்டறிந்தார் 'detected'); raw English acronym 'COD' left untranslated.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### H40. `question / narr_language / label`
- **Item:** `question / narr_language / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Narration language`
- **Previous Text:** `விளக்க மொழி`
- **Blind Back-Translation (Before):** `Explanation/description language`
- **Corrected Text:** `விவரிப்பு மொழி`
- **Verified Back-Translation (After):** `Narrative language`
- **Clinical / Verbal Autopsy Rationale:** Glossary drift: translated 'Narration language' as 'விளக்க மொழி' ('explanation language') instead of glossary term 'விவரிப்பு மொழி'. (BT note: விளக்க மொழி literally 'explanation language' (for narrative language).) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H41. `question / imagenarr / label`
- **Item:** `question / imagenarr / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Capture image for narration) Photograph of the written narrative, if the narrative was recorded on paper`
- **Previous Text:**
~~~text
(Capture image for narration) Thank you for your information. Now can you please tell me in your own words about the events that led to the death? 
(விவரிப்புக்கான படத்தைப் பிடிக்கவும்) உங்கள் தகவலுக்கு நன்றி. இப்போது மரணத்திற்கு வழிவகுத்த நிகழ்வுகள் பற்றி உங்கள் சொந்த வார்த்தைகளில் சொல்ல முடியுமா?
~~~
- **Blind Back-Translation (Before):**
~~~text
(Capture image for narration) Thank you for your information. Now can you please tell me in your own words about the events that led to the death? 
(Catch/capture the image for the narrative) Thank you for your information. Now can you tell in your own words about the events that led to the death?
~~~
- **Corrected Text:** `(விவரிப்புப் படத்தை எடுக்கவும்) விவரிப்பு காகிதத்தில் எழுதப்பட்டிருந்தால், அந்த எழுத்துப்பூர்வ விவரிப்பின் புகைப்படம்`
- **Verified Back-Translation (After):** `(Take a photo of the narrative) If the narrative was written on paper, photograph of that written narrative`
- **Clinical / Verbal Autopsy Rationale:** Contained packed English+Tamil of Id10476 ('Thank you for your information. Now can you tell me in your own words...') instead of photographing the paper narrative. (BT note: Packed bilingual string containing full English prompt followed by newline and Tamil translation; படத்தைப் பிடிக்கவும் uses literal physical 'catch' (பிடி) for 'capture image'.) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H42. `question / Id10477 / label`
- **Item:** `question / Id10477 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10477) [Select any of the following words that were mentioned as present in the narrative.]`
- **Previous Text:** `(Id10477) [கதைகளில் குறிப்பிடப்பட்ட பின்வரும் சொற்களில் ஏதேனும் ஒன்றைத் தேர்ந்தெடுக்கவும்.]`
- **Blind Back-Translation (Before):** `(Id10477) [Select any one of the following words mentioned in the stories.]`
- **Corrected Text:** `(Id10477) [விவரிப்பில் குறிப்பிடப்பட்ட பின்வரும் சொற்களில் பொருந்தும் அனைத்தையும் தேர்ந்தெடுக்கவும்.]`
- **Verified Back-Translation (After):** `(Id10477) [Select all of the following words mentioned in the narrative that apply.]`
- **Clinical / Verbal Autopsy Rationale:** Translated 'in the narrative' as 'கதைகளில்' ('in the stories/fables') and 'any' as 'ஏதேனும் ஒன்றை' ('only one' on a multi-select!). (BT note: கதைகளில் = 'in the stories' (plural, 'story/fable' for VA narrative); ஏதேனும் ஒன்றை literally 'any ONE' (for select-multiple).) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H43. `choice / select_510/Dialysis / label`
- **Item:** `choice / select_510/Dialysis / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Dialysis`
- **Previous Text:** `டயாலிசிஸ்`
- **Blind Back-Translation (Before):** `Dialysis`
- **Corrected Text:** `டயாலிசிஸ் (இரத்தச் சுத்திகரிப்பு சிகிச்சை)`
- **Verified Back-Translation (After):** `Dialysis (blood purification treatment)`
- **Clinical / Verbal Autopsy Rationale:** Opaque English transliteration 'டயாலிசிஸ்' without plain Tamil bracketed explanation (e.g. 'டயாலிசிஸ் (இரத்த சுத்திகரிப்பு சிகிச்சை)'). (BT note: Transliterated as டயாலிசிஸ் without plain explanation.) VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H44. `choice / select_510/Renal_kidney_failure / label`
- **Item:** `choice / select_510/Renal_kidney_failure / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Renal (kidney) failure`
- **Previous Text:** `சிறுநீரக (சிறுநீரக) செயலிழப்பு`
- **Blind Back-Translation (Before):** `Kidney (kidney) failure`
- **Corrected Text:** `சிறுநீரகச் செயலிழப்பு`
- **Verified Back-Translation (After):** `Kidney failure`
- **Clinical / Verbal Autopsy Rationale:** Stuttered 'சிறுநீரக (சிறுநீரக) செயலிழப்பு' ('kidney (kidney) failure'). (BT note: Redundant bracketed repetition சிறுநீரக (சிறுநீரக) செயலிழப்பு because both 'renal' and 'kidney' map to சிறுநீரக.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H45. `question / Id10478 / label`
- **Item:** `question / Id10478 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10478) [Select any of the following words that were mentioned as present in the narrative.]`
- **Previous Text:** `(Id10478) [பதிவில் குறிப்பிடப்பட்ட பின்வரும் சொற்களில் ஏதேனும் ஒன்றைத் தேர்ந்தெடுக்கவும்.]`
- **Blind Back-Translation (Before):** `(Id10478) [Select any one of the following words mentioned in the record/entry.]`
- **Corrected Text:** `(Id10478) [விவரிப்பில் குறிப்பிடப்பட்ட பின்வரும் சொற்களில் பொருந்தும் அனைத்தையும் தேர்ந்தெடுக்கவும்.]`
- **Verified Back-Translation (After):** `(Id10478) [Select all of the following words mentioned in the narrative that apply.]`
- **Clinical / Verbal Autopsy Rationale:** Said 'ஏதேனும் ஒன்றை' ('select any ONE') on a multi-select checklist. (BT note: பதிவில் = 'in the record/post' (inconsistent with Id10477/Id10479 which used கதைகளில் 'stories'); ஏதேனும் ஒன்றை literally 'any ONE'.) VA impact: Ensures multi-select risk/symptom checklists capture all applicable conditions rather than restricting respondents to a single option.

### H46. `question / Id10479 / label`
- **Item:** `question / Id10479 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10479) [Select any of the following words that were mentioned as present in the narrative.]`
- **Previous Text:** `(Id10479) [கதைகளில் குறிப்பிடப்பட்ட பின்வரும் சொற்களில் ஏதேனும் ஒன்றைத் தேர்ந்தெடுக்கவும்.]`
- **Blind Back-Translation (Before):** `(Id10479) [Select any one of the following words mentioned in the stories.]`
- **Corrected Text:** `(Id10479) [விவரிப்பில் குறிப்பிடப்பட்ட பின்வரும் சொற்களில் பொருந்தும் அனைத்தையும் தேர்ந்தெடுக்கவும்.]`
- **Verified Back-Translation (After):** `(Id10479) [Select all of the following words mentioned in the narrative that apply.]`
- **Clinical / Verbal Autopsy Rationale:** Translated 'in the narrative' as 'கதைகளில்' ('in the stories/fables') and 'ஏதேனும் ஒன்றை' ('only one') on a multi-select. (BT note: கதைகளில் = 'in the stories'; ஏதேனும் ஒன்றை = 'any one'.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H47. `choice / select_512/incubator / label`
- **Item:** `choice / select_512/incubator / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Incubator`
- **Previous Text:** `இன்குபேட்டர்`
- **Blind Back-Translation (Before):** `Incubator`
- **Corrected Text:** `இன்குபேட்டர் (குழந்தையை வெப்பமாக வைத்திருக்கும் கண்ணாடிப் பெட்டி)`
- **Verified Back-Translation (After):** `Incubator (glass box keeping the baby warm)`
- **Clinical / Verbal Autopsy Rationale:** Opaque English transliteration 'இன்குபேட்டர்' without plain Tamil bracketed explanation (e.g. 'இன்குபேட்டர் (குழந்தையை வெப்பமாக வைத்திருக்கும் கண்ணாடிப் பெட்டி)'). (BT note: Transliterated இன்குபேட்டர்.) VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H48. `question / notenarr / label`
- **Item:** `question / notenarr / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Some of the following questions may be repetetive or irrelevant to the respondent but they are very important in the COD assignment process.`
- **Previous Text:**
~~~text
பின்வரும் சில கேள்விகள் பதிலளிப்பவருக்கு மீண்டும் மீண்டும் கூறுவதாகவோ அல்லது பொருத்தமற்றதாகவோ இருக்கலாம், ஆனால் அவை COD ஒதுக்கீட்டு செயல்பாட்டில் மிகவும் முக்கியமானவை.
~~~
- **Blind Back-Translation (Before):** `Some of the following questions may seem repetitive or irrelevant to the respondent, but they are very important in the COD assignment process.`
- **Corrected Text:**
~~~text
பின்வரும் கேள்விகளில் சில பதிலளிப்பவருக்குத் திரும்பத் திரும்பக் கேட்பது போலவோ அல்லது தொடர்பில்லாதது போலவோ தோன்றலாம், ஆனால் இறப்புக்கான காரணத்தைத் தீர்மானிக்கும் செயல்முறையில் அவை மிகவும் முக்கியமானவை.
~~~
- **Verified Back-Translation (After):**
~~~text
Some of the following questions may seem repetitive or irrelevant to the respondent, but they are very important in the process of determining the cause of death.
~~~
- **Clinical / Verbal Autopsy Rationale:** Unexpanded English acronym 'COD' ('COD ஒதுக்கீட்டு செயல்பாட்டில்') — per owner rule #18, expand to plain Tamil 'இறப்புக்கான காரணத்தைத் தீர்மானிக்கும் முறையில்'. (BT note: Raw English acronym 'COD' left untranslated.) VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### H49. `choice / select_532/ref / label`
- **Item:** `choice / select_532/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்தேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்தேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H50. `question / Id10114 / hint`
- **Item:** `question / Id10114 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question serves to finally determine if the baby was born alive or dead.`
- **Previous Text:** `இந்தக் கேள்வி, குழந்தை உயிருடன் பிறந்ததா அல்லது இறந்துவிட்டதா என்பதை திட்டவட்டமாக தீர்மானிக்க உதவும்.`
- **Blind Back-Translation (Before):** `This question will help definitively determine whether the baby was born alive or died.`
- **Corrected Text:** `குழந்தை உயிருடன் பிறந்ததா அல்லது இறந்தே பிறந்ததா என்பதை இறுதியாகத் தீர்மானிக்க இந்தக் கேள்வி உதவுகிறது.`
- **Verified Back-Translation (After):** `This question helps make a final determination of whether the baby was born alive or stillborn.`
- **Clinical / Verbal Autopsy Rationale:** Semantic shift on stillbirth verification: 'குழந்தை உயிருடன் பிறந்ததா அல்லது இறந்துவிட்டதா' says 'whether the baby was born alive or died [later]' instead of 'born alive or born dead (இறந்தே பிறந்ததா)'. (BT note: Says 'உயிருடன் பிறந்ததா அல்லது இறந்துவிட்டதா' ('was born alive or died') rather than 'was born alive or born dead/stillborn'.) VA impact: Restores exact clinical symptom/anatomical meaning so lay respondents report accurate clinical signs for physician/algorithmic COD coding.

### H51. `question / Id10116 / hint`
- **Item:** `question / Id10116 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Macerated means the body was pulpy. This indicates that the baby has been dead inside the mother for some time.`
- **Previous Text:** `மெசரேட்டட் என்றால் உடல் சிதைந்த நிலை என்று பொருள். இது குழந்தை சிறிது காலமாக தாயின் வயிற்றில் இறந்து கிடப்பதைக் குறிக்கிறது.`
- **Blind Back-Translation (Before):** `Macerated means a decomposed state of the body. This indicates the baby has been lying dead in the mother's womb/stomach for some time.`
- **Corrected Text:**
~~~text
தோல் ஊறிப்போய் உரிதல் என்பது குழந்தையின் உடல் மென்மையாகக் குழைந்து, நிறம் மாறி தோல் உரிந்த நிலையைக் குறிக்கும். குழந்தை தாயின் வயிற்றிலேயே இறந்து சிறிது காலம் ஆகிவிட்டது என்பதை இது காட்டுகிறது.
~~~
- **Verified Back-Translation (After):**
~~~text
Skin soaked and peeling (maceration) refers to a condition where the baby's body has become soft and mushy, discoloured, and with peeled skin. This shows that some time had passed since the baby died in the mother's womb.
~~~
- **Clinical / Verbal Autopsy Rationale:** Opaque transliteration 'மெசரேட்டட்' ('Macerated') at start of hint when question label Id10116 itself does not contain the word 'மெசரேட்டட்'; needs plain Tamil connection to soft/peeling skin. (BT note: Transliterates English word 'Macerated' into Tamil script ('மெசரேட்டட்') even though the question context itself translated it rather than using 'மெசரேட்டட்'.) VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H52. `question / note_s_s / label`
- **Item:** `question / note_s_s / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Explain to the respondent that the following section contains a series of questions on whether diagnosis from a health professional was obtained for a number of illnesses. Clarify that the aim of this series is on medical diagnosis of specific illnesses, and not on signs and symptoms or the perceived cause of death by the respondent.
~~~
- **Previous Text:**
~~~text
பின்வரும் பிரிவு  நோயறிதல் குறித்த சில தொடர்  கேள்விகளை உட்கொண்டுள்ளது என்பதை பதிலளிப்பவர்க்கு விளக்குங்கள் : இவை மரணித்தவரின் நோய்/நோய்கள் ஒரு  சுகாதார நிபுணரிடமிருந்து நோயறிதல் பெறப்பட்டதா என்பதை கண்டறியவும் .அறிகுறிகள் அனைத்தும்  மரணத்திற்கான உணரப்பட்ட காரணம் அல்ல என்பதையும்  தெளிவுபடுத்துங்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
Explain to the respondent that the following section contains some series of questions regarding diagnosis : these are to find out whether a diagnosis was obtained from a health professional for the deceased's disease/diseases .Clarify also that all the symptoms are not the perceived cause of death.
~~~
- **Corrected Text:**
~~~text
பின்வரும் பகுதியில், குறிப்பிட்ட சில நோய்கள் இருந்ததாக மருத்துவர் அல்லது சுகாதாரப் பணியாளரால் கண்டறியப்பட்டதா என்பது குறித்த தொடர் கேள்விகள் உள்ளன என்பதைப் பதிலளிப்பவருக்கு விளக்கவும். இந்தக் கேள்விகளின் நோக்கம் மருத்துவர் கண்டறிந்து கூறிய குறிப்பிட்ட நோய்களை அறிவதுதானே தவிர, வெறும் அறிகுறிகளையோ அல்லது இறப்புக்கான காரணமாகப் பதிலளிப்பவர் கருதுவதையோ கேட்பதல்ல என்பதையும் தெளிவுபடுத்தவும்.
~~~
- **Verified Back-Translation (After):**
~~~text
Explain to the respondent that the following section contains a series of questions on whether a doctor or health worker diagnosed certain specific diseases. Also clarify that the purpose of these questions is to know specific illnesses diagnosed and stated by a doctor, not merely symptoms or what the respondent thinks was the cause of death.
~~~
- **Clinical / Verbal Autopsy Rationale:** Garbled syntax and meaning shift: 'கேள்விகளை உட்கொண்டுள்ளது' ('ingests questions') and 'அறிகுறிகள் அனைத்தும் மரணத்திற்கான உணரப்பட்ட காரணம் அல்ல' ('all symptoms are not the perceived cause of death') instead of clarifying we ask medical diagnoses rather than signs/symptoms or respondent's perceived cause; also uses glossary-rejected 'மரணித்தவரின்'. (BT note: Awkward syntax ('contains/ingests questions' உட்கொண்டுள்ளது; 'all symptoms are not the perceived cause of death'); spacing typos around colon and period.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H53. `question / Id10482 / label`
- **Item:** `question / Id10482 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10482) Was there any diagnosis by a health professional of COVID-19?`
- **Previous Text:** `(Id10482) ஒரு சுகாதார நிபுணரால் COVID-19 நோய் கண்டறியப்பட்டதா?`
- **Blind Back-Translation (Before):** `(Id10482) Was COVID-19 disease diagnosed by a health professional?`
- **Corrected Text:** `(Id10482) அவருக்கு கோவிட்-19 நோய் இருந்ததாக மருத்துவர் அல்லது சுகாதாரப் பணியாளரால் கண்டறியப்பட்டதா?`
- **Verified Back-Translation (After):** `(Id10482) Was he/she diagnosed with COVID-19 by a doctor or health worker?`
- **Clinical / Verbal Autopsy Rationale:** Uses Latin script 'COVID-19' instead of Tamil script 'கோவிட்-19' (per owner rule #16). VA impact: Normalizes COVID-19 to Tamil script ('கோவிட்-19') per project convention while preserving recognition across all field interviewers.

### H54. `question / Id10483 / label`
- **Item:** `question / Id10483 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10483) Did s(h)e have a recent test for COVID-19?`
- **Previous Text:** `(Id10483) அவருக்கு சமீபத்தில் COVID-19 நோய் பரிசொதனை செய்துள்ளாரா?`
- **Blind Back-Translation (Before):** `(Id10483) Had he/she recently done a COVID-19 disease test for him/her?`
- **Corrected Text:** `(Id10483) அவருக்குச் சமீபத்தில் கோவிட்-19 பரிசோதனை செய்யப்பட்டதா?`
- **Verified Back-Translation (After):** `(Id10483) Did he/she recently have a COVID-19 test?`
- **Clinical / Verbal Autopsy Rationale:** Broken grammar 'அவருக்கு ... செய்துள்ளாரா?', spelling error 'பரிசொதனை' (for 'பரிசோதனை'), and Latin script 'COVID-19' instead of Tamil script 'கோவிட்-19' (per owner rule #16). (BT note: Case/agreement clash: அவருக்கு ... செய்துள்ளாரா ('for him/her ... has he/she done') and spelling error பரிசொதனை (short ஒ instead of பரிசோதனை).) VA impact: Normalizes COVID-19 to Tamil script ('கோவிட்-19') per project convention while preserving recognition across all field interviewers.

### H55. `question / Id10484 / label`
- **Item:** `question / Id10484 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10484) What was the result?`
- **Previous Text:** `(Id10484) அதன் விளைவு என்ன?`
- **Blind Back-Translation (Before):** `(Id10484) What was its outcome/effect?`
- **Corrected Text:** `(Id10484) பரிசோதனையின் முடிவு என்ன?`
- **Verified Back-Translation (After):** `(Id10484) What was the result of the test?`
- **Clinical / Verbal Autopsy Rationale:** Translated test 'result' as 'அதன் விளைவு என்ன?' ('What was its consequence/aftermath?'). (BT note: விளைவு means 'consequence/effect' rather than test 'result' (முடிவு).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H56. `choice / select_531/positive / label`
- **Item:** `choice / select_531/positive / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Positive`
- **Previous Text:** `நேர்மறை`
- **Blind Back-Translation (Before):** `Positive (attitude/polarity)`
- **Corrected Text:** `பாசிட்டிவ் (தொற்று உறுதி)`
- **Verified Back-Translation (After):** `Positive (infection confirmed)`
- **Clinical / Verbal Autopsy Rationale:** Translated lab test 'Positive' as philosophical 'நேர்மறை' (optimistic). (BT note: நேர்மறை means psychological/mathematical 'positive' (optimistic/plus), NOT a positive medical test result (பாசிட்டிவ் / தொற்று உறுதி)!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H57. `choice / select_531/negative / label`
- **Item:** `choice / select_531/negative / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Negative`
- **Previous Text:** `எதிர்மறை`
- **Blind Back-Translation (Before):** `Negative (attitude/polarity)`
- **Corrected Text:** `நெகட்டிவ் (தொற்று இல்லை)`
- **Verified Back-Translation (After):** `Negative (no infection)`
- **Clinical / Verbal Autopsy Rationale:** Translated lab test 'Negative' as philosophical 'எதிர்மறை' (pessimistic). (BT note: எதிர்மறை means psychological/mathematical 'negative' (pessimistic/adverse), NOT a negative medical test result (நெகட்டிவ் / தொற்று இல்லை)!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H58. `choice / select_531/ref / label`
- **Item:** `choice / select_531/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்தேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்தேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H59. `question / Id10138 / label`
- **Item:** `question / Id10138 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10138) Was there any diagnosis by a health professional of Chronic Obstructive Pulmonary Disease (COPD)?`
- **Previous Text:** `(Id10138) ஒரு சுகாதார நிபுணரால் நாட்பட்ட அடைப்பு நுரையீரல் நோய் (COPD) கண்டறியப்பட்டதா?`
- **Blind Back-Translation (Before):** `(Id10138) Was chronic obstructive pulmonary disease (COPD) diagnosed by a health professional?`
- **Corrected Text:**
~~~text
(Id10138) அவருக்கு நாள்பட்ட நுரையீரல் அடைப்பு நோய் (ஆஸ்துமா / இளைப்பு போன்ற நீண்டகால மூச்சுத்திணறல் நோய்) இருந்ததாக மருத்துவர் அல்லது சுகாதாரப் பணியாளரால் கண்டறியப்பட்டதா?
~~~
- **Verified Back-Translation (After):** `(Id10138) Was he/she diagnosed by a doctor or health worker with chronic obstructive lung disease (a long-term breathlessness illness like asthma/wheezing)?`
- **Clinical / Verbal Autopsy Rationale:** Stiff technical translation 'நாட்பட்ட அடைப்பு நுரையீரல் நோய் (COPD)' without plain spoken explanation of chronic breathlessness/lung obstruction for villagers (owner rules #12 & #18). VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H60. `question / Id10139 / label`
- **Item:** `question / Id10139 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10139) Was there any diagnosis by a health professional of dementia?`
- **Previous Text:** `(Id10139) ஒரு சுகாதார நிபுணரால் டிமென்ஷியா நோய் கண்டறியப்பட்டதா?`
- **Blind Back-Translation (Before):** `(Id10139) Was dementia disease diagnosed by a health professional?`
- **Corrected Text:** `(Id10139) அவருக்கு தீவிர ஞாபகமறதி நோய் (முதுமைக்கால மறதி நோய்) இருந்ததாக மருத்துவர் அல்லது சுகாதாரப் பணியாளரால் கண்டறியப்பட்டதா?`
- **Verified Back-Translation (After):** `(Id10139) Was he/she diagnosed by a doctor or health worker with severe memory-loss illness (old-age forgetfulness/dementia illness)?`
- **Clinical / Verbal Autopsy Rationale:** Opaque English transliteration 'டிமென்ஷியா நோய்' without plain spoken Tamil term/explanation 'மறதி நோய் / ஞாபகமறதி நோய் (டிமென்ஷியா)'. (BT note: Transliterated டிமென்ஷியா without plain explanation (e.g., memory-loss illness).) VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H61. `question / Id10142 / label`
- **Item:** `question / Id10142 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10142) Was there any diagnosis by a health professional of sickle cell disease?`
- **Previous Text:** `(Id10142) ஒரு சுகாதார நிபுணரால் சிக்கில் செல் நோய் கண்டறியப்பட்டதா?`
- **Blind Back-Translation (Before):** `(Id10142) Was sickle cell disease diagnosed by a health professional?`
- **Corrected Text:**
~~~text
(Id10142) அவருக்கு அரிவாள் செல் இரத்த சோகை நோய் (பிறவி இரத்தக் குறைபாட்டு நோய் / சிக்கில் செல்) இருந்ததாக மருத்துவர் அல்லது சுகாதாரப் பணியாளரால் கண்டறியப்பட்டதா?
~~~
- **Verified Back-Translation (After):** `(Id10142) Was he/she diagnosed by a doctor or health worker with sickle cell anaemia (inherited blood disorder / sickle cell)?`
- **Clinical / Verbal Autopsy Rationale:** Opaque English transliteration 'சிக்கில் செல் நோய்' without plain spoken Tamil explanation (e.g. 'சிக்கில் செல் நோய் (பிறவி இரத்த சோகை நோய்)'). (BT note: Transliterated சிக்கில் செல் நோய் without explanation.) VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H62. `question / Id10077 / label`
- **Item:** `question / Id10077 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10077) Did (s)he suffer from any injury or accident that led to her/his death?`
- **Previous Text:** `(Id10077) (கள்) அவள்/அவள் மரணத்திற்கு வழிவகுத்த ஏதேனும் காயம் அல்லது விபத்தால் பாதிக்கப்பட்டாரா?`
- **Blind Back-Translation (Before):** `(Id10077) (s) Was she/she affected by any injury or accident that led to death?`
- **Corrected Text:** `(Id10077) இறப்புக்குக் காரணமான காயம் அல்லது விபத்து ஏதேனும் அவருக்கு ஏற்பட்டதா?`
- **Verified Back-Translation (After):** `(Id10077) Did he/she suffer any injury or accident that led to death?`
- **Clinical / Verbal Autopsy Rationale:** Leaked '(கள்) அவள்/அவள்' ('(s) she/she') at start of question. (BT note: Leaks parenthetical plural suffix '(கள்)' right after ID code, and repeats female pronoun twice 'அவள்/அவள்' ('she/she') instead of 'he/she'!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H63. `question / Id10077_a / hint`
- **Item:** `question / Id10077_a / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Establish whether the deceased died within 7 days or more of the accident or injury that led to death. This is important as it will determine the length of the VA interview. If within 7 days then the deceased likely died from the accident or injury and only maternal questions will be asked in addition to the injury section. If more than 7 days, the full VA interview will be conducted.
~~~
- **Previous Text:**
~~~text
விபத்து அல்லது மரணத்திற்கு வழிவகுத்த காயம் ஏற்பட்ட 7 நாட்களுக்குள் இறந்தாரா அல்லது அதற்கு மேற்பட்ட நாட்களுக்குள் இறந்தாரா என்பதை நிறுவவும். இது VA நேர்காணலின் கால அளவை தீர்மானிக்கும் என்பதால் இது முக்கியமானது. 7 நாட்களுக்குள் இறந்தவர் விபத்து அல்லது காயத்தால் இறந்திருக்கலாம், மேலும் காயம் பிரிவுக்கு கூடுதலாக தாய்வழி கேள்விகள் மட்டுமே கேட்கப்படும். 7 நாட்களுக்கு மேல் இருந்தால், முழு VA நேர்காணல் நடத்தப்படும்.
~~~
- **Blind Back-Translation (Before):**
~~~text
Establish whether [the deceased] died within 7 days of the accident or injury leading to death, or died within more days than that. This is important because it will determine the duration of the VA interview. Someone who died within 7 days may have died from the accident or injury, and in addition to the injury section only maternal questions will be asked. If it was more than 7 days, the full VA interview will be conducted.
~~~
- **Corrected Text:**
~~~text
இறப்புக்குக் காரணமான விபத்து அல்லது காயம் ஏற்பட்ட 7 நாட்களுக்குள் இறந்தாரா அல்லது 7 நாட்களுக்குப் பிறகு இறந்தாரா என்பதை உறுதிப்படுத்தவும். வாய்மொழி மரணப் பரிசோதனை நேர்காணலின் நீளத்தை இது தீர்மானிக்கும் என்பதால் இது முக்கியமானது. 7 நாட்களுக்குள் என்றால், இறந்தவர் அந்த விபத்து அல்லது காயத்தாலேயே இறந்திருக்க வாய்ப்புள்ளது; எனவே காயம் பற்றிய பகுதியுடன் தாய்வழி நலக் கேள்விகள் மட்டுமே கேட்கப்படும். 7 நாட்களுக்கு மேல் இருந்தால், முழுமையான வாய்மொழி மரணப் பரிசோதனை நேர்காணல் நடத்தப்படும்.
~~~
- **Verified Back-Translation (After):**
~~~text
Confirm whether they died within 7 days or after 7 days of the accident or injury that caused death. This is important because it determines the length of the verbal autopsy interview. If within 7 days, the deceased likely died from that accident or injury itself; so only maternal health questions along with the injury section will be asked. If more than 7 days, the full verbal autopsy interview will be conducted.
~~~
- **Clinical / Verbal Autopsy Rationale:** Confusing time expression '7 நாட்களுக்குள் இறந்தாரா அல்லது அதற்கு மேற்பட்ட நாட்களுக்குள் இறந்தாரா' ('within 7 days or within more days') instead of 'within 7 days or after more than 7 days'. (BT note: Awkward phrasing 'அதற்கு மேற்பட்ட நாட்களுக்குள்' ('within more days than that').) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H64. `choice / select_534/ref / label`
- **Item:** `choice / select_534/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்துவிட்டேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்துவிட்டேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H65. `question / Id10079 / label`
- **Item:** `question / Id10079 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10079) Was it a road transport injury?`
- **Previous Text:** `(Id10079) இது சாலைப் விபத்து காயமா?`
- **Blind Back-Translation (Before):** `(Id10079) Was this a road accident injury?`
- **Corrected Text:** `(Id10079) அது சாலைப் போக்குவரத்து விபத்துக் காயமா?`
- **Verified Back-Translation (After):** `(Id10079) Was it a road traffic accident injury?`
- **Clinical / Verbal Autopsy Rationale:** Sandhi error 'சாலைப் விபத்து' and omits 'போக்குவரத்து' ('road transport'). (BT note: Drops 'traffic' (சாலைப் விபத்து also has sandhi typo சாலைப் before வி).) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H66. `question / Id10082 / label`
- **Item:** `question / Id10082 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10082) Was it a non-road transport injury?`
- **Previous Text:** `(Id10082) அது சாலைப் போக்குவரத்து அல்லாத காயமா?`
- **Blind Back-Translation (Before):** `(Id10082) Was it a non-road-traffic injury?`
- **Corrected Text:** `(Id10082) அது சாலை அல்லாத பிற போக்குவரத்து விபத்துக் காயமா (உதாரணமாக ரயில், படகு, விமான விபத்து)?`
- **Verified Back-Translation (After):** `(Id10082) Was it a non-road transport accident injury (for example train, boat, airplane accident)?`
- **Clinical / Verbal Autopsy Rationale:** Scope error: 'சாலைப் போக்குவரத்து அல்லாத காயமா?' means 'Was it ANY injury other than road traffic?' (which would match falls, burns, etc.) instead of 'non-road TRANSPORT injury' ('சாலை அல்லாத பிற போக்குவரத்து விபத்துக் காயமா?'). (BT note: சாலைப் போக்குவரத்து அல்லாத காயமா literally 'Was it an injury OTHER THAN road traffic?' rather than 'other transport (non-road-traffic) injury'!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H67. `question / Id10083 / hint`
- **Item:** `question / Id10083 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `இதில் விபத்துகளும், அது விபத்தா அல்லது வேண்டுமென்றே வன்முறை நடந்ததா என்பது தெரியாத வழக்குகளும் அடங்கும்.`
- **Blind Back-Translation (Before):** `This includes accidents as well as lawsuits/cases where it is not known whether it was an accident or intentional violence occurred.`
- **Corrected Text:** `இதில் விபத்துகளும், அது விபத்தா அல்லது வேண்டுமென்றே நடந்த வன்முறையா என்று தெரியாத நிகழ்வுகளும் அடங்கும்.`
- **Verified Back-Translation (After):** `This includes accidents as well as events where it is unknown whether it was an accident or intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Glossary violation: translates 'cases' as 'வழக்குகளும்' ('court lawsuits / police cases', rejected in glossary-ta.md) instead of 'நிகழ்வுகளும்'. (BT note: Uses 'வழக்குகளும்' ('cases' / commonly 'legal lawsuits/police cases' in Tamil).) VA impact: Replaces legalistic/unnatural calques ('case' as court lawsuit; 'oral death inquiry') with natural Tamil healthcare and verbal autopsy terminology.

### H68. `question / Id10084 / label`
- **Item:** `question / Id10084 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10084) Was there any poisoning?`
- **Previous Text:** `(Id10084) ஏதேனும் நச்சூட்டம் இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10084) Was there any poisoning?`
- **Corrected Text:** `(Id10084) அவருக்கு விஷம் (நஞ்சு) ஏறியிருந்ததா?`
- **Verified Back-Translation (After):** `(Id10084) Was he/she poisoned?`
- **Clinical / Verbal Autopsy Rationale:** Stiff textbook coinage 'நச்சூட்டம்' for 'poisoning' instead of everyday spoken Tamil 'விஷம் (நஞ்சு) பாதிப்பு'. VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H69. `question / Id10084 / hint`
- **Item:** `question / Id10084 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `இதில் விபத்துகளும், அது விபத்தா அல்லது வேண்டுமென்றே வன்முறை நடந்ததா என்பது தெரியாத வழக்குகளும் அடங்கும்.`
- **Blind Back-Translation (Before):** `This includes accidents as well as lawsuits/cases where it is not known whether it was an accident or intentional violence occurred.`
- **Corrected Text:** `இதில் விபத்துகளும், அது விபத்தா அல்லது வேண்டுமென்றே நடந்த வன்முறையா என்று தெரியாத நிகழ்வுகளும் அடங்கும்.`
- **Verified Back-Translation (After):** `This includes accidents as well as events where it is unknown whether it was an accident or intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Glossary violation: uses 'வழக்குகளும்' ('lawsuits/police cases') instead of 'நிகழ்வுகளும்'. (BT note: Uses 'வழக்குகளும்' ('cases' / commonly 'legal lawsuits/police cases' in Tamil).) VA impact: Replaces legalistic/unnatural calques ('case' as court lawsuit; 'oral death inquiry') with natural Tamil healthcare and verbal autopsy terminology.

### H70. `question / Id10085 / hint`
- **Item:** `question / Id10085 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `இதில் விபத்துகளும், அது விபத்தா அல்லது வேண்டுமென்றே வன்முறை நடந்ததா என்பது தெரியாத வழக்குகளும் அடங்கும்.`
- **Blind Back-Translation (Before):** `This includes accidents as well as lawsuits/cases where it is not known whether it was an accident or intentional violence occurred.`
- **Corrected Text:** `இதில் விபத்துகளும், அது விபத்தா அல்லது வேண்டுமென்றே நடந்த வன்முறையா என்று தெரியாத நிகழ்வுகளும் அடங்கும்.`
- **Verified Back-Translation (After):** `This includes accidents as well as events where it is unknown whether it was an accident or intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Glossary violation: uses 'வழக்குகளும்' ('lawsuits/police cases') instead of 'நிகழ்வுகளும்'. (BT note: Uses 'வழக்குகளும்' ('cases' / commonly 'legal lawsuits/police cases' in Tamil).) VA impact: Replaces legalistic/unnatural calques ('case' as court lawsuit; 'oral death inquiry') with natural Tamil healthcare and verbal autopsy terminology.

### H71. `question / Id10086 / hint`
- **Item:** `question / Id10086 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `இதில் விபத்துகளும், அது விபத்தா அல்லது வேண்டுமென்றே வன்முறை நடந்ததா என்பது தெரியாத வழக்குகளும் அடங்கும்.`
- **Blind Back-Translation (Before):** `This includes accidents as well as lawsuits/cases where it is not known whether it was an accident or intentional violence occurred.`
- **Corrected Text:** `இதில் விபத்துகளும், அது விபத்தா அல்லது வேண்டுமென்றே நடந்த வன்முறையா என்று தெரியாத நிகழ்வுகளும் அடங்கும்.`
- **Verified Back-Translation (After):** `This includes accidents as well as events where it is unknown whether it was an accident or intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Glossary violation: uses 'வழக்குகளும்' ('lawsuits/police cases') instead of 'நிகழ்வுகளும்'. (BT note: Uses 'வழக்குகளும்' ('cases' / commonly 'legal lawsuits/police cases' in Tamil).) VA impact: Replaces legalistic/unnatural calques ('case' as court lawsuit; 'oral death inquiry') with natural Tamil healthcare and verbal autopsy terminology.

### H72. `choice / select_299/Ref / label`
- **Item:** `choice / select_299/Ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்துவிட்டது`
- **Blind Back-Translation (Before):** `It refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Neuter 'It refused to answer'. (BT note: Neuter 3rd-person singular past tense மறுத்துவிட்டது ('it refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H73. `question / Id10092 / label`
- **Item:** `question / Id10092 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10092) Was (s)he stabbed, cut or pierced?`
- **Previous Text:** `(Id10092) அவர் வெட்ட அல்லது குத்தப்பட்டிருந்தாரா?`
- **Blind Back-Translation (Before):** `(Id10092) Had he/she been cut or stabbed?`
- **Corrected Text:** `(Id10092) அவர் கூர்மையான பொருளால் குத்தப்பட்டாரா, வெட்டப்பட்டாரா அல்லது துளைக்கப்பட்டாரா?`
- **Verified Back-Translation (After):** `(Id10092) Was he/she stabbed, cut, or pierced with a sharp object?`
- **Clinical / Verbal Autopsy Rationale:** Ungrammatical bare infinitive 'வெட்ட அல்லது குத்தப்பட்டிருந்தாரா?' and drops 'pierced' ('கூர்மையான பொருளால் குத்தப்பட்டோ, வெட்டப்பட்டோ அல்லது துளைக்கப்பட்டோ காயமடைந்தாரா?'). (BT note: வெட்ட infinitive instead of வெட்டப்பட்டோ ('cut or stabbed').) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H74. `question / Id10093 / label`
- **Item:** `question / Id10093 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10093) Was (s)he strangled?`
- **Previous Text:** `(Id10093) அவர் கழுத்தை நெரித்துக் கொல்லப்பட்டாரா?`
- **Blind Back-Translation (Before):** `(Id10093) Was he/she strangled to death / murdered by strangulation?`
- **Corrected Text:** `(Id10093) அவரது கழுத்து நெரிக்கப்பட்டதா?`
- **Verified Back-Translation (After):** `(Id10093) Was he/she strangled?`
- **Clinical / Verbal Autopsy Rationale:** Used 'கொல்லப்பட்டாரா' ('was he murdered?'), presupposing homicide before intent questions Id10098-10100. (BT note: கொல்லப்பட்டாரா means 'was killed/murdered' (presupposes homicide before intent questions Id10098-10100!).) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H75. `question / Id10096 / label`
- **Item:** `question / Id10096 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10096) Was s(h)e electrocuted?`
- **Previous Text:** `(Id10096) அவர் மின்சாரம் பாய்ந்து கொல்லப்பட்டாரா?`
- **Blind Back-Translation (Before):** `(Id10096) Was he/she killed by electric shock / electrocuted to death?`
- **Corrected Text:** `(Id10096) அவர் மீது மின்சாரம் பாய்ந்ததா (மின்சாரம் தாக்கியதா)?`
- **Verified Back-Translation (After):** `(Id10096) Did electric current pass through him/her (was he/she electrocuted)?`
- **Clinical / Verbal Autopsy Rationale:** Translated 'Was (s)he electrocuted?' as 'மின்சாரம் பாய்ந்து கொல்லப்பட்டாரா?' ('Was he murdered by electricity?'). (BT note: கொல்லப்பட்டாரா means 'killed' rather than 'injured by electricity/electrocution'.) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H76. `question / Id10096 / hint`
- **Item:** `question / Id10096 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `இதில் விபத்துகளும், அது விபத்தா அல்லது வேண்டுமென்றே வன்முறை நடந்ததா என்பது தெரியாத வழக்குகளும் அடங்கும்.`
- **Blind Back-Translation (Before):** `This includes accidents as well as lawsuits/cases where it is not known whether it was an accident or intentional violence occurred.`
- **Corrected Text:** `இதில் விபத்துகளும், அது விபத்தா அல்லது வேண்டுமென்றே நடந்த வன்முறையா என்று தெரியாத நிகழ்வுகளும் அடங்கும்.`
- **Verified Back-Translation (After):** `This includes accidents as well as events where it is unknown whether it was an accident or intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Glossary violation: uses 'வழக்குகளும்' ('lawsuits/police cases') instead of 'நிகழ்வுகளும்'. (BT note: Uses 'வழக்குகளும்' ('cases' / commonly 'legal lawsuits/police cases' in Tamil).) VA impact: Replaces legalistic/unnatural calques ('case' as court lawsuit; 'oral death inquiry') with natural Tamil healthcare and verbal autopsy terminology.

### H77. `question / Id10094 / label`
- **Item:** `question / Id10094 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10094) Was (s)he injured by a blunt force?`
- **Previous Text:** `(Id10094) அவர் ஒரு மழுங்கிய சக்தியால் காயமடைந்தாரா?`
- **Blind Back-Translation (Before):** `(Id10094) Was he/she injured by a dull/blunt force?`
- **Corrected Text:** `(Id10094) மழுங்கிய பொருளால் (கட்டை, தடி, கல் போன்றவற்றால்) தாக்கப்பட்டு அவருக்குக் காயம் ஏற்பட்டதா?`
- **Verified Back-Translation (After):** `(Id10094) Was he/she injured by being struck with a blunt object (such as a wooden block, stick, or stone)?`
- **Clinical / Verbal Autopsy Rationale:** Translated 'blunt force' literally as 'மழுங்கிய சக்தி' (dull energy/power). (BT note: மழுங்கிய சக்தி is a literal word-for-word calque of 'blunt force' (a 'dull power/energy'), unintelligible in spoken Tamil.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H78. `question / Id10094 / hint`
- **Item:** `question / Id10094 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `A blunt force trauma is a non-penetrating injury from an object.`
- **Previous Text:** `ஒரு மழுங்கிய படை அதிர்ச்சி என்பது உடலில் ஊடுருவாத காயம் ஆகும்`
- **Blind Back-Translation (Before):** `A blunt army/force shock is an injury that does not penetrate the body`
- **Corrected Text:** `மழுங்கிய பொருளால் ஏற்படும் காயம் என்பது உடலுக்குள் ஊடுருவாத (வெட்டுக் காயம் அல்லாத) பலத்த அடிக் காயம் ஆகும்.`
- **Verified Back-Translation (After):** `Injury caused by a blunt object is a heavy blow injury that does not penetrate inside the body (not a cut wound).`
- **Clinical / Verbal Autopsy Rationale:** Translated 'blunt force trauma' word-for-word as 'மழுங்கிய படை அதிர்ச்சி' (dull military-army shock). (BT note: Literal calque: translates 'blunt force trauma' as 'மழுங்கிய படை அதிர்ச்சி' ('dull/blunt army/troop shock'), mistranslating 'force' as 'படை' (military force/army) and 'trauma' as 'அதிர்ச்சி' (emotional/electric shock).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H79. `question / Id10095 / label`
- **Item:** `question / Id10095 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10095) Was (s)he injured by a force of nature?`
- **Previous Text:** `(Id10095) அவர் இயற்கையின் சக்தியால் காயமடைந்தாரா?`
- **Blind Back-Translation (Before):** `(Id10095) Was he/she injured by a force of nature?`
- **Corrected Text:** `(Id10095) இயற்கைச் சீற்றத்தால் (வெள்ளம், புயல், மின்னல், நிலச்சரிவு போன்றவற்றால்) அவருக்குக் காயம் ஏற்பட்டதா?`
- **Verified Back-Translation (After):** `(Id10095) Was he/she injured by a force of nature / natural disaster (such as flood, storm, lightning, landslide)?`
- **Clinical / Verbal Autopsy Rationale:** Unnatural literal calque 'இயற்கையின் சக்தியால்' ('by power of nature') instead of natural Tamil 'இயற்கைச் சீற்றத்தால் / இயற்கைப் பேரிடரால்'. (BT note: இயற்கையின் சக்தி literal calque of 'force of nature'.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H80. `question / Id10351 / label`
- **Item:** `question / Id10351 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10351) How many days old was the baby when the fatal illness started?`
- **Previous Text:** `(Id10351) கொடிய நோய் தொடங்கியபோது குழந்தையின் வயது எத்தனை நாட்கள்?`
- **Blind Back-Translation (Before):** `(Id10351) How many days old was the baby when the deadly/fierce illness started?`
- **Corrected Text:** `(Id10351) இறப்புக்குக் காரணமான உடல்நலக் குறைவு தொடங்கியபோது குழந்தையின் வயது எத்தனை நாட்கள்?`
- **Verified Back-Translation (After):** `(Id10351) How many days old was the baby when the illness that caused death began?`
- **Clinical / Verbal Autopsy Rationale:** Translated 'fatal illness' as harsh 'கொடிய நோய்' ('cruel/vicious disease') to a bereaved mother. (BT note: கொடிய நோய் literally 'cruel/fierce/deadly disease' (for fatal illness).) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H81. `question / Id10351 / hint`
- **Item:** `question / Id10351 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Maximum number of days for neonates is 27 days. The answer could be given in another unit, but for data entry use days. Less than 24 hours=0 days; 1 week=7 days. Enter "99" for "don't know." Enter "88" for "refuse."
~~~
- **Previous Text:**
~~~text
பிறந்த குழந்தைகளுக்கு அதிகபட்ச நாட்கள் 27 நாட்கள். பதிலை வேறொரு அலகில் கொடுக்கலாம், ஆனால் பதிவை நாட்களில் செய்ய வேண்டும் . 24 மணிநேரத்திற்கும் குறைவானது=0 நாட்கள்; 1 வாரம்=7 நாட்கள். "தெரியாது" என்பதற்கு "99" ஐ என. "மறு" என்பதற்கு "88" என உள்ளிடவும்.
~~~
- **Blind Back-Translation (Before):**
~~~text
For newborn babies, the maximum days is 27 days. The answer may be given in another unit, but the entry must be made in days. Less than 24 hours=0 days; 1 week=7 days. For "Don't know" [missing verb: enter] as "99" [extra accusative particle ஐ]. For "Refuse" [imperative verb stem 'மறு'], enter "88".
~~~
- **Corrected Text:**
~~~text
பச்சிளம் குழந்தைகளுக்கு அதிகபட்ச நாட்கள் 27 நாட்கள். பதிலை வேறொரு அலகில் கூறினாலும், பதிவை நாட்களில் உள்ளிட வேண்டும். 24 மணிநேரத்திற்கும் குறைவு = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள். "தெரியாது" என்பதற்கு "99" எனவும், "பதிலளிக்க மறுப்பு" என்பதற்கு "88" எனவும் உள்ளிடவும்.
~~~
- **Verified Back-Translation (After):**
~~~text
Maximum days for newborns is 27 days. Even if the answer is stated in another unit, the entry must be entered in days. Less than 24 hours = 0 days; 1 week = 7 days. Enter '99' for 'Don't know' and '88' for 'Refused to answer'.
~~~
- **Clinical / Verbal Autopsy Rationale:** Broken syntax '"99" ஐ என' and bare imperative '"மறு"' for 'refuse'. VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H82. `question / Id10408 / label`
- **Item:** `question / Id10408 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10408) Before the illness that led to death, was the baby/the child growing normally?`
- **Previous Text:** `(Id10408) மரணத்திற்கு வழிவகுத்த நோய் வருவதற்கு முன்பு, குழந்தை/குழந்தை சாதாரணமாக வளர்ந்ததா?`
- **Blind Back-Translation (Before):** `(Id10408) Before contracting the illness that led to death, was the baby/child growing normally?`
- **Corrected Text:** `(Id10408) இறப்புக்குக் காரணமான நோய் வருவதற்கு முன்பு, பச்சிளம் குழந்தை / குழந்தை இயல்பாக வளர்ந்ததா?`
- **Verified Back-Translation (After):** `(Id10408) Before the illness that led to death, was the newborn / child growing normally?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'குழந்தை/குழந்தை' for 'baby/the child'. (BT note: குழந்தை/குழந்தை repeats the exact same word twice ('child/child', translating 'baby/child').) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H83. `question / id10120_unit / hint`
- **Item:** `question / id10120_unit / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Was s(h)e ill for less than 3 weeks (interviewer enter 14 days); or more that three weeks (interviewer to enter 1 month) before death?
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: மரணத்திற்கு முன் 3 வாரங்களுக்கும் குறைவாக (நேர்காணல் செய்பவர் 14 நாட்களுக்குள் உள்ளிடவும்); அல்லது மூன்று வாரங்களுக்கு மேல் (நேர்காணல் செய்பவர் 1 மாதத்திற்குள் உள்ளிடவும்) உடல்நிலை சரியில்லாமல் இருந்தாரா?
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Before death, were they unwell for less than 3 weeks (interviewer enter within 14 days); or more than three weeks (interviewer enter within 1 month)?
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: இறப்பதற்கு முன் 3 வாரங்களுக்கும் குறைவாக நோய்வாய்ப்பட்டிருந்தாரா (நேர்காணல் செய்பவர் 14 நாட்கள் என உள்ளிடவும்); அல்லது 3 வாரங்களுக்கு மேலாகவா (நேர்காணல் செய்பவர் 1 மாதம் என உள்ளிடவும்)?
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Were they ill for less than 3 weeks before death (interviewer enter 14 days); or for more than 3 weeks (interviewer enter 1 month)?
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter 14 days' as '14 நாட்களுக்குள் உள்ளிடவும்' ('enter within a 14-day deadline'). VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H84. `question / Id10148_units / hint`
- **Item:** `question / Id10148_units / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the fever last less than 1 week (interviewer to enter 6 days); less than two weeks (interviewer to enter 13 days); or more than 2 weeks( interviewer to enter 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: காய்ச்சல் 1 வாரத்திற்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 6 நாட்களுக்குள் உள்ளிட வேண்டும்); இரண்டு வாரங்களுக்கு குறைவாக (நேர்காணல் செய்பவர் 13 நாட்களுக்குள் உள்ளிட வேண்டும்); அல்லது 2 வாரங்களுக்கு மேல் நீடித்ததா (நேர்காணல் செய்பவர் 15 நாட்களுக்குள் உள்ளிட வேண்டும்)? 1 யூனிட்டை மட்டும் உள்ளிடவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்கும் குறைவாக அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the fever last less than 1 week (interviewer must enter within 6 days); less than two weeks (interviewer must enter within 13 days); or did it last more than 2 weeks (interviewer must enter within 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: காய்ச்சல் 1 வாரத்திற்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 6 நாட்கள் என உள்ளிடவும்); 2 வாரங்களுக்கும் குறைவாகவா (நேர்காணல் செய்பவர் 13 நாட்கள் என உள்ளிடவும்); அல்லது 2 வாரங்களுக்கு மேலாகவா (நேர்காணல் செய்பவர் 15 நாட்கள் என உள்ளிடவும்)? 1 அலகை மட்டும் தேர்ந்தெடுக்கவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவு அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the fever last less than 1 week (interviewer enter 6 days); less than 2 weeks (interviewer enter 13 days); or more than 2 weeks (interviewer enter 15 days)? Select 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'X நாட்களுக்குள் உள்ளிட வேண்டும்' ('must enter within X days'). VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H85. `choice / units_2/ref / label`
- **Item:** `choice / units_2/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்தேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்தேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H86. `question / Id10148_c / label`
- **Item:** `question / Id10148_c / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10148_c) [Enter how long the fever lasted in months]:`
- **Previous Text:** `(Id10148_b) [காய்ச்சல்  எத்தனை மாதங்கள் நீடித்தது என்பதை உள்ளிடவும்]:`
- **Blind Back-Translation (Before):** `(Id10148_b) [Enter how many months the fever lasted]:`
- **Corrected Text:** `(Id10148_c) [காய்ச்சல் எத்தனை மாதங்கள் நீடித்தது என்பதை உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10148_c) [Enter how many months the fever lasted]:`
- **Clinical / Verbal Autopsy Rationale:** Wrong question ID '(Id10148_b)' shown on Id10148_c. (BT note: Wrong ID code inside text: says '(Id10148_b)' instead of '(Id10148_c)'!) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H87. `choice / select_64/continuous / label`
- **Item:** `choice / select_64/continuous / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Continuous`
- **Previous Text:** `தொடர்ச்சி`
- **Blind Back-Translation (Before):** `Continuity / Continuous`
- **Corrected Text:** `தொடர்ச்சியாக`
- **Verified Back-Translation (After):** `Continuous`
- **Clinical / Verbal Autopsy Rationale:** Noun 'தொடர்ச்சி' instead of adverbial 'தொடர்ச்சியாக' for fever pattern. (BT note: Noun தொடர்ச்சி ('continuity') rather than adverb/adjective தொடர்ச்சியாக/தொடர்ச்சியான.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H88. `choice / select_64/on_and_off / label`
- **Item:** `choice / select_64/on_and_off / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `On and off`
- **Previous Text:** `ஆன் மற்றும் ஆஃப்`
- **Blind Back-Translation (Before):** `On and off (transliterated English 'Ān maṟṟum Āf')`
- **Corrected Text:** `விட்டு விட்டு`
- **Verified Back-Translation (After):** `On and off (intermittent)`
- **Clinical / Verbal Autopsy Rationale:** Transliterated English 'On and off' as 'ஆன் மற்றும் ஆஃப்' (like a power switch). (BT note: Raw English words 'On' and 'Off' transliterated into Tamil script (ஆன் மற்றும் ஆஃப், like switching a light on and off) instead of intermittent/coming-and-going fever (விட்டு விட்டு)!) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H89. `question / Id10154_units / hint`
- **Item:** `question / Id10154_units / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the cough last less than 3 weeks (interviewer to enter 20 days); or at least 3 weeks (interviewer to enter 22 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: இருமல் 3 வாரங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 20 நாட்களுக்குள் உள்ளிட வேண்டும்); அல்லது குறைந்தது 3 வாரங்கள் (நேர்காணல் செய்பவர் 22 நாட்களுக்குள் உள்ளிட வேண்டும்)? 1 யூனிட்டை மட்டும் உள்ளிடவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவாக அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the cough last less than 3 weeks (interviewer must enter within 20 days); or at least 3 weeks (interviewer must enter within 22 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: இருமல் 3 வாரங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 20 நாட்கள் என உள்ளிடவும்); அல்லது குறைந்தது 3 வாரங்கள் நீடித்ததா (நேர்காணல் செய்பவர் 22 நாட்கள் என உள்ளிடவும்)? 1 அலகை மட்டும் தேர்ந்தெடுக்கவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவு அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the cough last less than 3 weeks (interviewer enter 20 days); or at least 3 weeks (interviewer enter 22 days)? Select 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'within X days'. (BT note: Mistranslates 'enter 20 days / 22 days' as '20 நாட்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 20 days') and '22 நாட்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 22 days'). Transliterates 'unit' as 'யூனிட்டை'.) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H90. `question / Id10154_b / label`
- **Item:** `question / Id10154_b / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10154_b) [Enter how long (s)he had a cough in months]:`
- **Previous Text:** `(Id10154_b) [அவருக்கு எத்தனை நாட்களாக இருமல் இருந்தது என்பதை உள்ளிடவும்]:`
- **Blind Back-Translation (Before):** `(Id10154_b) [Enter how many days he/she had a cough]:`
- **Corrected Text:** `(Id10154_b) [அவருக்கு எத்தனை மாதங்களாக இருமல் இருந்தது என்பதை உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10154_b) [Enter for how many months he/she had a cough]:`
- **Clinical / Verbal Autopsy Rationale:** Asked for DAYS ('எத்தனை நாட்களாக') on the MONTHS input field (duplicating Id10154_a). (BT note: Says 'நாட்களாக' (days) identically to Id10154_a — likely wrong unit (days instead of months)!) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H91. `question / Id10157 / label`
- **Item:** `question / Id10157 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10157) Did (s)he cough up blood?`
- **Previous Text:** `(Id10157) அவருக்கு இரத்தம் வந்ததா?`
- **Blind Back-Translation (Before):** `(Id10157) Did blood come out for him/her?`
- **Corrected Text:** `(Id10157) அவர் இருமும்போது சளியில் இரத்தம் வந்ததா?`
- **Verified Back-Translation (After):** `(Id10157) Did blood come in the sputum/phlegm when coughing?`
- **Clinical / Verbal Autopsy Rationale:** Dropped 'cough up' completely ('அவருக்கு இரத்தம் வந்ததா?' = 'Did (s)he bleed?'). (BT note: Drops 'coughing' — அவருக்கு இரத்தம் வந்ததா literally just says 'Did he/she bleed / Did blood come for him/her?' rather than 'Did he/she cough up blood?'!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H92. `question / Id10158 / label`
- **Item:** `question / Id10158 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10158) Did (s)he make a whooping sound when coughing?`
- **Previous Text:** `(Id10158) இருமும்போது (கள்) அவர் கக்குவான் சத்தம் எழுப்பினாரா?`
- **Blind Back-Translation (Before):** `(Id10158) When coughing (s) did he/she make a whooping sound?`
- **Corrected Text:** `(Id10158) இருமும்போது அவர் கக்குவான் சத்தம் எழுப்பினாரா?`
- **Verified Back-Translation (After):** `(Id10158) Did he/she make a whooping sound when coughing?`
- **Clinical / Verbal Autopsy Rationale:** Leaked '(கள்)' from '(s)he'. (BT note: Leaks parenthetical plural suffix '(கள்)' inside sentence!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H93. `question / id10161_unit / hint`
- **Item:** `question / id10161_unit / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the difficulty breathing or breathlessness last for less than 3 days (interviewer to enter 2 days), or for at least 3 days (interviewer to enter 4 days)?
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: சுவாசிப்பதில் சிரமம் அல்லது மூச்சுத் திணறல் 3 நாட்களுக்கு குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 2 நாட்களுக்குள் உள்ளிட வேண்டும்), அல்லது குறைந்தது 3 நாட்களுக்கு நீடித்ததா (நேர்காணல் செய்பவர் 4 நாட்களுக்குள் உள்ளிட வேண்டும்)?
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the difficulty breathing or shortness of breath last less than 3 days (interviewer must enter within 2 days), or did it last at least 3 days (interviewer must enter within 4 days)?
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: மூச்சு விடுவதில் சிரமம் அல்லது மூச்சுத் திணறல் 3 நாட்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 2 நாட்கள் என உள்ளிடவும்), அல்லது குறைந்தது 3 நாட்கள் நீடித்ததா (நேர்காணல் செய்பவர் 4 நாட்கள் என உள்ளிடவும்)?
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the difficulty breathing or breathlessness last less than 3 days (interviewer enter 2 days), or at least 3 days (interviewer enter 4 days)?
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'within X days'. (BT note: Mistranslates 'enter 2 days / 4 days' as '2 நாட்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 2 days') and '4 நாட்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 4 days').) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H94. `question / Id10161 / label`
- **Item:** `question / Id10161 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10161) Calculated number of Days with illness`
- **Previous Text:** `(Id10161) நோயால் பாதிக்கப்பட்ட நாட்களின் எண்ணிக்கையைக் கணக்கிடவும்`
- **Blind Back-Translation (Before):** `(Id10161) Calculate the number of days affected by illness`
- **Corrected Text:** `(Id10161) மூச்சுத் திணறல் இருந்த நாட்களின் கணக்கிடப்பட்ட எண்ணிக்கை`
- **Verified Back-Translation (After):** `(Id10161) Calculated number of days with breathlessness`
- **Clinical / Verbal Autopsy Rationale:** Wrong symptom & imperative verb on calculate label: says 'நோயால் பாதிக்கப்பட்ட நாட்களின் எண்ணிக்கையைக் கணக்கிடவும்' ('Calculate number of days affected by illness') instead of calculated days with breathing difficulty. (BT note: Imperative கணக்கிடவும் ('calculate') and generic 'affected by illness' rather than calculated days of breathing difficulty.) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H95. `question / Id10165 / label`
- **Item:** `question / Id10165 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10165) Was the difficulty in breathing  continuous or on and off?`
- **Previous Text:** `(Id10165) சுவாசிப்பதில் சிரமம் தொடர்ந்து இருந்ததா அல்லது தொடர்ந்து வந்ததா?`
- **Blind Back-Translation (Before):** `(Id10165) Was the difficulty in breathing continuous or did it come continuously?`
- **Corrected Text:** `(Id10165) மூச்சு விடுவதில் சிரமம் தொடர்ச்சியாக இருந்ததா அல்லது விட்டு விட்டு வந்ததா?`
- **Verified Back-Translation (After):** `(Id10165) Was the difficulty in breathing continuous or on and off?`
- **Clinical / Verbal Autopsy Rationale:** Translated 'continuous or on and off?' as 'தொடர்ந்து இருந்ததா அல்லது தொடர்ந்து வந்ததா?' (both halves meant continuous!). (BT note: Meaning error: தொடர்ந்து இருந்ததா அல்லது தொடர்ந்து வந்ததா says 'was it continuous or did it come continuously?' instead of 'continuous or on-and-off (intermittent)'!) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H96. `choice / select_80/continuous / label`
- **Item:** `choice / select_80/continuous / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Continuous`
- **Previous Text:** `தொடர்ச்சி`
- **Blind Back-Translation (Before):** `Continuity / Continuous`
- **Corrected Text:** `தொடர்ச்சியாக`
- **Verified Back-Translation (After):** `Continuous`
- **Clinical / Verbal Autopsy Rationale:** Noun 'தொடர்ச்சி' instead of 'தொடர்ச்சியாக' for breathing difficulty. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H97. `choice / select_80/on_and_off / label`
- **Item:** `choice / select_80/on_and_off / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `On and off`
- **Previous Text:** `ஆன் மற்றும் ஆஃப்`
- **Blind Back-Translation (Before):** `On and off (transliterated English 'Ān maṟṟum Āf')`
- **Corrected Text:** `விட்டு விட்டு`
- **Verified Back-Translation (After):** `On and off (intermittent)`
- **Clinical / Verbal Autopsy Rationale:** Transliterated English 'On and off' as 'ஆன் மற்றும் ஆஃப்'. (BT note: Raw English words 'On' and 'Off' transliterated into Tamil script (ஆன் மற்றும் ஆஃப்)!) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H98. `choice / select_80/Ref / label`
- **Item:** `choice / select_80/Ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்தேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்தேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H99. `question / Id10170 / label`
- **Item:** `question / Id10170 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10170) Was (s)he unable to carry out daily routines due to breathlessness?`
- **Previous Text:** `(Id10170) மூச்சுத் திணறல் காரணமாக (கள்) அவரால் அன்றாட வழக்கங்களைச் செய்ய முடியவில்லையா?`
- **Blind Back-Translation (Before):** `(Id10170) Due to breathlessness (s) was he/she unable to do daily routines?`
- **Corrected Text:** `(Id10170) மூச்சுத் திணறல் காரணமாக அவரால் அன்றாட வேலைகளைச் செய்ய முடியாமல் இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10170) Because of breathlessness, was he/she unable to carry out daily activities?`
- **Clinical / Verbal Autopsy Rationale:** Leaked '(கள்)' from '(s)he'. (BT note: Leaks parenthetical plural suffix '(கள்)'!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H100. `question / Id10171 / label`
- **Item:** `question / Id10171 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10171) Was (s)he breathless while lying flat?`
- **Previous Text:** `(Id10171) படுத்துக் கொண்டிருக்கும் போது (கள்) அவருக்கு மூச்சுத் திணறல் ஏற்பட்டதா?`
- **Blind Back-Translation (Before):** `(Id10171) While lying down (s) did breathlessness occur for him/her?`
- **Corrected Text:** `(Id10171) மல்லாந்து படுக்கும்போது அவருக்கு மூச்சுத் திணறல் ஏற்பட்டதா?`
- **Verified Back-Translation (After):** `(Id10171) Did he/she have breathlessness while lying flat on their back?`
- **Clinical / Verbal Autopsy Rationale:** Leaked '(கள்)' from '(s)he' and translated 'lying flat' vaguely. (BT note: Leaks parenthetical plural suffix '(கள்)'!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H101. `question / Id10166 / label`
- **Item:** `question / Id10166 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10166) Did (s)he have fast breathing?`
- **Previous Text:** `(Id10166) (கள்) அவருக்கு வேகமாக சுவாசித்ததா?`
- **Blind Back-Translation (Before):** `(Id10166) (s) Did it breathe fast for him/her?`
- **Corrected Text:** `(Id10166) அவருக்கு வேகமாக மூச்சு வாங்கியதா (வேகமான சுவாசம் இருந்ததா)?`
- **Verified Back-Translation (After):** `(Id10166) Did he/she have fast breathing?`
- **Clinical / Verbal Autopsy Rationale:** Leaked '(கள்)' and ungrammatical 'அவருக்கு வேகமாக சுவாசித்ததா?'. (BT note: Leaks '(கள்)' and broken case/agreement: அவருக்கு வேகமாக சுவாசித்ததா ('for him/her did it breathe fast?').) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H102. `question / Id10167_a / label`
- **Item:** `question / Id10167_a / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10167_a) For how many days did the fast breathing last?`
- **Previous Text:** `(Id10167_a) எத்தனை நாட்கள் வேகமாக சுவாசித்தது?`
- **Blind Back-Translation (Before):** `(Id10167_a) For how many days did it breathe fast?`
- **Corrected Text:** `(Id10167_a) வேகமாக மூச்சு விடுவது எத்தனை நாட்கள் நீடித்தது?`
- **Verified Back-Translation (After):** `(Id10167_a) How many days did the fast breathing last?`
- **Clinical / Verbal Autopsy Rationale:** Subjectless neuter verb 'எத்தனை நாட்கள் வேகமாக சுவாசித்தது?' ('how many days did it breathe fast?') instead of 'வேகமாக மூச்சு விடுவது எத்தனை நாட்கள் நீடித்தது?'. (BT note: Neuter verb சுவாசித்தது without clear subject.) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H103. `question / Id10167_units / hint`
- **Item:** `question / Id10167_units / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the difficulty breathing last for less than 2 weeks (interviewer to enter 13 days), or for at least 2 weeks (interviewer to enter 15 days)?
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: சுவாசிப்பதில் சிரமம் 2 வாரங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 13 நாட்களுக்குள் நுழைய வேண்டும்), அல்லது குறைந்தது 2 வாரங்களுக்கு (நேர்காணல் செய்பவர் 15 நாட்களுக்குள் நுழைய வேண்டும்)?
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the difficulty breathing last less than 2 weeks (interviewer must step inside/enter physically within 13 days), or for at least 2 weeks (interviewer must step inside/enter physically within 15 days)?
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: வேகமான சுவாசம் 2 வாரங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 13 நாட்கள் என உள்ளிடவும்), அல்லது குறைந்தது 2 வாரங்கள் நீடித்ததா (நேர்காணல் செய்பவர் 15 நாட்கள் என உள்ளிடவும்)?
~~~
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did fast breathing last less than 2 weeks (interviewer enter 13 days), or at least 2 weeks (interviewer enter 15 days)?`
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'interviewer to enter 13 days' as '13 நாட்களுக்குள் நுழைய வேண்டும்' ('must physically walk inside within 13 days'). VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H104. `question / Id10172 / hint`
- **Item:** `question / Id10172 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Ask only for children under the age of 12 years. Show photos if available.`
- **Previous Text:** `12 வயதுக்குட்பட்ட குழந்தைகளுக்கு மட்டும் கேளுங்கள். புகைப்படங்கள் இருந்தால் கேட்கவும்.`
- **Blind Back-Translation (Before):** `Ask only for children under 12 years of age. Ask if photographs exist.`
- **Corrected Text:** `12 வயதுக்குட்பட்ட குழந்தைகளுக்கு மட்டும் கேளுங்கள். புகைப்படங்கள் இருந்தால் காட்டவும்.`
- **Verified Back-Translation (After):** `Ask only for children under 12 years of age. Show photographs if available.`
- **Clinical / Verbal Autopsy Rationale:** Wrote 'புகைப்படங்கள் இருந்தால் கேட்கவும்' ('if there are photos, ask for them') instead of 'show photos' ('காட்டவும்'). (BT note: 'புகைப்படங்கள் இருந்தால் கேட்கவும்' literally says 'If photographs exist, ask [for them / ask the question]' — garbled rendering of showing/using pictures/demonstrating if available.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H105. `choice / select_501/stridor / label`
- **Item:** `choice / select_501/stridor / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Stridor`
- **Previous Text:** `ஸ்ட்ரைடர்`
- **Blind Back-Translation (Before):** `Stridor`
- **Corrected Text:** `மூச்சை உள்ளிழுக்கும்போது தொண்டையில் எழும் கீச்சுச் சத்தம்`
- **Verified Back-Translation (After):** `High-pitched squeaking/crowing sound in the throat when breathing in`
- **Clinical / Verbal Autopsy Rationale:** Pure English transliteration 'ஸ்ட்ரைடர்' with no plain spoken description of noisy inhalation ('மூச்சை உள்ளிழுக்கும்போது ஏற்படும் சத்தம் (ஸ்ட்ரைடர்)'). (BT note: Pure English transliteration ஸ்ட்ரைடர் with no lay explanation of the high-pitched breathing sound!) VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H106. `choice / select_501/grunting / label`
- **Item:** `choice / select_501/grunting / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Grunting`
- **Previous Text:** `முணுமுணுப்பு`
- **Blind Back-Translation (Before):** `Murmuring / Muttering`
- **Corrected Text:** `முனகல் ஒலி (மூச்சு விடும்போது முனகுதல்)`
- **Verified Back-Translation (After):** `Grunting/groaning sound (grunting while breathing)`
- **Clinical / Verbal Autopsy Rationale:** Translated respiratory 'Grunting' as 'முணுமுணுப்பு' (whispering/mumbling words). (BT note: முணுமுணுப்பு usually means muttering/mumbling under one's breath rather than respiratory grunting.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H107. `choice / select_501/ref / label`
- **Item:** `choice / select_501/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்தேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்தேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H108. `question / Id10173_a / label`
- **Item:** `question / Id10173_a / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10173_a) Did (s)he have wheezing?`
- **Previous Text:** `(Id10173_a) அவருக்கு மூச்சுத்திணறல் இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10173_a) Did he/she have suffocation / breathlessness?`
- **Corrected Text:** `(Id10173_a) அவருக்கு மூச்சிரைப்பு (மூச்சு விடும்போது விசில் போன்ற சத்தம்) இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10173_a) Did he/she have wheezing (whistling-like sound when breathing)?`
- **Clinical / Verbal Autopsy Rationale:** Translated 'wheezing' as 'மூச்சுத்திணறல்' (breathlessness, duplicating Id10159) instead of 'மூச்சிரைப்பு'. (BT note: மூச்சுத்திணறல் = suffocation/breathlessness (note: if original asked specifically about wheezing, மூச்சுத்திணறல் conflates it with general breathlessness).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H109. `question / Id10174 / label`
- **Item:** `question / Id10174 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10174) Did (s)he have chest pain?`
- **Previous Text:** `(Id10174) அவருக்கு (அ) அவருக்கு மார்பு வலி இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10174) For him/her (or) for him/her was there chest pain?`
- **Corrected Text:** `(Id10174) அவருக்கு மார்பு வலி (நெஞ்சு வலி) இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10174) Did he/she have chest pain?`
- **Clinical / Verbal Autopsy Rationale:** Garbled 'அவருக்கு (அ) அவருக்கு' ('to him (or) to him'). (BT note: Garbled pronoun repetition: 'அவருக்கு (அ) அவருக்கு' ('to him/her (or) to him/her' — likely translating 'he (or) she' both into அவருக்கு!).) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H110. `question / Id10176 / label`
- **Item:** `question / Id10176 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10176) How many days before death did (s)he have chest pain?`
- **Previous Text:** `(Id10176) மரணத்திற்கு எத்தனை நாட்களுக்கு முன்பு (அ) அவருக்கு மார்பு வலி இருந்தது?`
- **Blind Back-Translation (Before):** `(Id10176) How many days before death did he/she (or) he/she have chest pain?`
- **Corrected Text:** `(Id10176) இறப்பதற்கு எத்தனை நாட்களுக்கு முன்பு அவருக்கு மார்பு வலி (நெஞ்சு வலி) இருந்தது?`
- **Verified Back-Translation (After):** `(Id10176) How many days before death did he/she have chest pain?`
- **Clinical / Verbal Autopsy Rationale:** Garbled '(அ) அவருக்கு'. (BT note: Leaks '(அ) அவருக்கு' ('(or) to him/her').) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H111. `question / Id10176 / hint`
- **Item:** `question / Id10176 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did s(h)e have chest paint for less than 3 days before death (interviewer to enter 2 days), or for at least more than 3 days before death (interviewer to enter 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. For don't know, enter "99." For refused, enter "88."
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: இறப்பதற்கு 3 நாட்களுக்கு முன்பு (நேர்காணல் செய்பவர் 2 நாட்களுக்குள் உள்ளிட வேண்டும்), அல்லது இறப்பதற்கு 3 நாட்களுக்கு முன்பு (நேர்காணல் செய்பவர் 4 நாட்களுக்குள் உள்ளிட வேண்டும்) s(h)e மார்பு வண்ணப்பூச்சு பூசப்பட்டிருந்தாரா? 1 நாளுக்குக் குறைவாக அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள். தெரியவில்லை என்றால், "99" என உள்ளிடவும். மறுக்கப்பட்டதற்கு, "88" என உள்ளிடவும்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Was s(h)e painted with chest wall-paint 3 days before dying (interviewer must enter within 2 days), or 3 days before dying (interviewer must enter within 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. If unknown, enter "99". For refused, enter "88".
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: இறப்பதற்கு முன்பு மார்பு வலி 3 நாட்களுக்கும் குறைவாக இருந்ததா (நேர்காணல் செய்பவர் 2 நாட்கள் என உள்ளிடவும்), அல்லது 3 நாட்களுக்கும் மேலாக இருந்ததா (நேர்காணல் செய்பவர் 4 நாட்கள் என உள்ளிடவும்)? 1 நாளுக்குக் குறைவாக அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள். தெரியாது என்றால் "99" என உள்ளிடவும். பதிலளிக்க மறுத்தால் "88" என உள்ளிடவும்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did he/she have chest pain for less than 3 days before death (interviewer enter 2 days), or for more than 3 days (interviewer enter 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. Enter '99' if don't know. Enter '88' if refused to answer.
~~~
- **Clinical / Verbal Autopsy Rationale:** Translated WHO typo 'chest paint' as 'மார்பு வண்ணப்பூச்சு பூசப்பட்டிருந்தாரா' (painted with chest wall-paint), left raw 's(h)e', and translated both <3 days and >3 days identically. VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H112. `question / Id10178_unit / hint`
- **Item:** `question / Id10178_unit / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Round up the response given by the respondent as needed (e.g. if chest pain lasted for 2 hours 30 mins; enter 3 hours). If the respondent is unable to answer, prompt: Did the chest pain last for less than 1 hour (interviewer to enter 0 hours),1 to 4 hours (interviewer to enter 4 hours), 5 to 23 hours (interviewer to enter 23 hours).
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் அளித்த பதிலை தேவைக்கேற்ப சுருக்கமாகக் கூறுங்கள் (எ.கா. மார்பு வலி 2 மணி நேரம் 30 நிமிடங்கள் நீடித்திருந்தால்; 3 மணிநேரம் என உள்ளிடவும்). பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: மார்பு வலி 1 மணி நேரத்திற்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 0 மணிநேரத்தை உள்ளிட வேண்டும்), 1 முதல் 4 மணிநேரம் (நேர்காணல் செய்பவர் 4 மணிநேரத்தை உள்ளிட வேண்டும்), 5 முதல் 23 மணிநேரம் (நேர்காணல் செய்பவர் 23 மணிநேரத்தை உள்ளிட வேண்டும்).
~~~
- **Blind Back-Translation (Before):**
~~~text
Summarize the answer given by the respondent as needed (e.g. if chest pain lasted 2 hours 30 minutes; enter 3 hours). If the respondent is unable to answer, ask: Did the chest pain last less than 1 hour (interviewer must enter 0 hours), 1 to 4 hours (interviewer must enter 4 hours), 5 to 23 hours (interviewer must enter 23 hours).
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் கூறும் நேரத்தைத் தேவைக்கேற்ப அடுத்த முழு எண்ணுக்கு உயர்த்திப் பதிவு செய்யவும் (எ.கா. மார்பு வலி 2 மணி நேரம் 30 நிமிடங்கள் நீடித்திருந்தால், 3 மணிநேரம் என உள்ளிடவும்). பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: மார்பு வலி 1 மணி நேரத்திற்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 0 மணிநேரம் என உள்ளிடவும்), 1 முதல் 4 மணிநேரம் நீடித்ததா (நேர்காணல் செய்பவர் 4 மணிநேரம் என உள்ளிடவும்), அல்லது 5 முதல் 23 மணிநேரம் நீடித்ததா (நேர்காணல் செய்பவர் 23 மணிநேரம் என உள்ளிடவும்)?
~~~
- **Verified Back-Translation (After):**
~~~text
Round up the time stated by the respondent to the next whole number as needed (e.g., if chest pain lasted 2 hours 30 minutes, enter 3 hours). If the respondent cannot answer, ask: Did the chest pain last less than 1 hour (interviewer enter 0 hours), 1 to 4 hours (interviewer enter 4 hours), or 5 to 23 hours (interviewer enter 23 hours)?
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'Round up the response' as 'பதிலை தேவைக்கேற்ப சுருக்கமாகக் கூறுங்கள்' ('summarize the answer briefly') instead of rounding up to the next whole hour! (BT note: Mistranslates 'Round [up] the answer' as 'சுருக்கமாகக் கூறுங்கள்' ('summarize / state briefly'); also omits any >=24 hours / days branch in the fallback probe.) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H113. `question / Id10182_units / hint`
- **Item:** `question / Id10182_units / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the diarrhoea last for less than 2 weeks (interviewer to enter 13 days); between two to four weeks (interviewer to enter 15 days); or for more than 4 weeks (interviewer to enter 29 days)?
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: வயிற்றுப்போக்கு 2 வாரங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 13 நாட்களுக்குள் உள்ளிட வேண்டும்); இரண்டு முதல் நான்கு வாரங்களுக்குள் (நேர்காணல் செய்பவர் 15 நாட்களுக்குள் உள்ளிட வேண்டும்); அல்லது 4 வாரங்களுக்கு மேல் நீடித்ததா (நேர்காணல் செய்பவர் 29 நாட்களுக்குள் உள்ளிட வேண்டும்)?
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the diarrhoea last less than 2 weeks (interviewer must enter within 13 days); within two to four weeks (interviewer must enter within 15 days); or did it last more than 4 weeks (interviewer must enter within 29 days)?
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: வயிற்றுப்போக்கு 2 வாரங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 13 நாட்கள் என உள்ளிடவும்); 2 முதல் 4 வாரங்கள் நீடித்ததா (நேர்காணல் செய்பவர் 15 நாட்கள் என உள்ளிடவும்); அல்லது 4 வாரங்களுக்கு மேல் நீடித்ததா (நேர்காணல் செய்பவர் 29 நாட்கள் என உள்ளிடவும்)?
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the diarrhoea last less than 2 weeks (interviewer enter 13 days); 2 to 4 weeks (interviewer enter 15 days); or more than 4 weeks (interviewer enter 29 days)?
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'within X days'. (BT note: Mistranslates 'enter 13 / 15 / 29 days' as '13 / 15 / 29 நாட்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 13 / 15 / 29 days').) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H114. `question / Id10184_a / hint`
- **Item:** `question / Id10184_a / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the diarrhoea start less than 3 days before death (interviewer to enter 2 days), or did it start at least 3 days before death (interviewer to enter 4 days)? If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. For don't know, enter "99." For refused, enter "88."
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: வயிற்றுப்போக்கு இறப்பதற்கு 3 நாட்களுக்குள் தொடங்கியதா (நேர்காணல் செய்பவர் 2 நாட்களுக்குள் உள்ளிட வேண்டும்), அல்லது இறப்பதற்கு குறைந்தது 3 நாட்களுக்கு முன்பு தொடங்கியதா (நேர்காணல் செய்பவர் 4 நாட்களுக்குள் உள்ளிட வேண்டும்)? 1 நாள் அல்லது 24 மணி நேரத்திற்குள் இருந்தால், 0 நாட்களை உள்ளிடவும். நாட்களின் எண்ணிக்கையைத் தீர்மானிக்க 1 வாரம் = 7 நாட்களைப் பயன்படுத்தவும். தெரியவில்லை என்றால், "99" என உள்ளிடவும். மறுக்கப்பட்டதற்கு, "88" என உள்ளிடவும்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the diarrhoea start within 3 days before death (interviewer must enter within 2 days), or did it start at least 3 days before death (interviewer must enter within 4 days)? If within 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. If unknown, enter "99". For refused, enter "88".
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: வயிற்றுப்போக்கு இறப்பதற்கு முன் 3 நாட்களுக்கும் குறைவாகத் தொடங்கியதா (நேர்காணல் செய்பவர் 2 நாட்கள் என உள்ளிடவும்), அல்லது குறைந்தது 3 நாட்களுக்கு முன்பு தொடங்கியதா (நேர்காணல் செய்பவர் 4 நாட்கள் என உள்ளிடவும்)? 1 நாளுக்குக் குறைவு அல்லது 24 மணிநேரம் = 0 நாட்கள். நாட்களின் எண்ணிக்கையைக் கணக்கிட 1 வாரம் = 7 நாட்கள் என்பதைப் பயன்படுத்தவும். தெரியாது என்றால் "99" எனவும், பதிலளிக்க மறுத்தால் "88" எனவும் உள்ளிடவும்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the diarrhoea start less than 3 days before death (interviewer enter 2 days), or at least 3 days before (interviewer enter 4 days)? Less than 1 day or 24 hours = 0 days. Use 1 week = 7 days to calculate the number of days. Enter '99' if don't know and '88' if refused to answer.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'within X days'. (BT note: Mistranslates 'enter 2 days / 4 days' as '2 நாட்களுக்குள் உள்ளிட வேண்டும்' / '4 நாட்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 2 / 4 days').) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H115. `question / Id10184_units / hint`
- **Item:** `question / Id10184_units / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the diarrhoea start less than 3 days before death (interviewer to enter 2 days), or did it start at least 3 days before death (interviewer to enter 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: வயிற்றுப்போக்கு இறப்பதற்கு 3 நாட்களுக்குள் தொடங்கியதா (நேர்காணல் செய்பவர் 2 நாட்களுக்குள் உள்ளிட வேண்டும்), அல்லது இறப்பதற்கு குறைந்தது 3 நாட்களுக்கு முன்பு தொடங்கியதா (நேர்காணல் செய்பவர் 4 நாட்களுக்குள் உள்ளிட வேண்டும்)? 1 யூனிட்டை மட்டும் உள்ளிடவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவானது அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the diarrhoea start within 3 days before death (interviewer must enter within 2 days), or did it start at least 3 days before death (interviewer must enter within 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: வயிற்றுப்போக்கு இறப்பதற்கு முன் 3 நாட்களுக்கும் குறைவாகத் தொடங்கியதா (நேர்காணல் செய்பவர் 2 நாட்கள் என உள்ளிடவும்), அல்லது குறைந்தது 3 நாட்களுக்கு முன்பு தொடங்கியதா (நேர்காணல் செய்பவர் 4 நாட்கள் என உள்ளிடவும்)? 1 அலகை மட்டும் தேர்ந்தெடுக்கவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவு அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the diarrhoea start less than 3 days before death (interviewer enter 2 days), or at least 3 days before (interviewer enter 4 days)? Select 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'within X days'. (BT note: Mistranslates 'enter 2 days / 4 days' as '2 / 4 நாட்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 2 / 4 days'). Transliterates 'unit' as 'யூனிட்டை'.) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H116. `question / Id10184_b / label`
- **Item:** `question / Id10184_b / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10184_b) [Enter how long before death the diarrhoea started in days]:`
- **Previous Text:** `(Id10184_b) [அவருக்கு எவ்வளவு காலம் வயிற்றுப்போக்கு தொடங்கியது என்பதை நாட்களில் உள்ளிடவும்]:`
- **Blind Back-Translation (Before):** `(Id10184_b) [Enter in days how long diarrhea started for him/her]:`
- **Corrected Text:** `(Id10184_b) [இறப்பதற்கு எத்தனை நாட்களுக்கு முன்பு வயிற்றுப்போக்கு தொடங்கியது என்பதை உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10184_b) [Enter how many days before death the diarrhoea started]:`
- **Clinical / Verbal Autopsy Rationale:** Dropped 'before death' ('இறப்பதற்கு முன்பு') completely and wrote ungrammatical 'எவ்வளவு காலம் வயிற்றுப்போக்கு தொடங்கியது' ('how long diarrhoea started'). (BT note: Drops 'before death' (இறப்பதற்கு முன்பு) and ungrammatically says எவ்வளவு காலம் வயிற்றுப்போக்கு தொடங்கியது ('how long diarrhea started').) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H117. `question / Id10190_units / hint`
- **Item:** `question / Id10190_units / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did s(h)e vomit for less than 3 days (interviewer to enter 2 days), or for more than 3 days (interviewer to enter 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: அவர் 3 நாட்களுக்கு குறைவாக வாந்தி எடுத்தாரா (நேர்காணல் செய்பவர் 2 நாட்களுக்குள் நுழைய வேண்டும்), அல்லது 3 நாட்களுக்கு மேல் வாந்தி எடுத்தாரா (நேர்காணல் செய்பவர் 4 நாட்களுக்குள் நுழைய வேண்டும்)? 1 யூனிட்டை மட்டும் உள்ளிடவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவாக அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did he/they vomit for less than 3 days (interviewer must step inside/enter physically within 2 days), or vomit for more than 3 days (interviewer must step inside/enter physically within 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: அவர் 3 நாட்களுக்கும் குறைவாக வாந்தி எடுத்தாரா (நேர்காணல் செய்பவர் 2 நாட்கள் என உள்ளிடவும்), அல்லது 3 நாட்களுக்கு மேல் வாந்தி எடுத்தாரா (நேர்காணல் செய்பவர் 4 நாட்கள் என உள்ளிடவும்)? 1 அலகை மட்டும் தேர்ந்தெடுக்கவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவு அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did he/she vomit for less than 3 days (interviewer enter 2 days), or for more than 3 days (interviewer enter 4 days)? Select 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'X நாட்களுக்குள் நுழைய வேண்டும்' ('must physically enter within X days'). VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H118. `question / Id10192 / hint`
- **Item:** `question / Id10192 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
In some instances, there could be minor bleeding into the stomach that accumulates over some time before triggering vomiting. In these cases, the content of the vomit does not appear as bright red - as the blood gets mixed with other stomach contents, it changes colour to a blackish, semisolid substance - that may look like coffee grounds.
~~~
- **Previous Text:**
~~~text
சில சந்தர்ப்பங்களில், வாந்தியைத் தூண்டுவதற்கு முன்பு சிறிது நேரம் வயிற்றில் சிறிய இரத்தக்கசிவு ஏற்படலாம். இந்த சந்தர்ப்பங்களில், வாந்தியின் உள்ளடக்கம் பிரகாசமான சிவப்பு நிறத்தில் தோன்றாது - இரத்தம் வயிற்றுப் பொருட்களின் பிற பகுதிகளுடன் கலக்கும்போது, ​​அது கருப்பு நிற, அரை-திடப் பொருளாக நிறமாற்றம் அடைகிறது - இது காபி துருவல் போல இருக்கலாம்.
~~~
- **Blind Back-Translation (Before):**
~~~text
In some instances, minor bleeding may occur in the stomach for some time before triggering vomiting. In these instances, the contents of the vomit will not appear bright red - as blood mixes with other parts of stomach contents, it becomes discolored into a black, semi-solid substance - this may look like coffee grounds/grated coffee.
~~~
- **Corrected Text:**
~~~text
சில சமயங்களில், வாந்தி வருவதற்கு முன்பு சிறிது நேரமாக வயிற்றுக்குள் சிறிய இரத்தக்கசிவு ஏற்பட்டுத் தேங்கியிருக்கலாம். இத்தகைய நிகழ்வுகளில், வாந்தி பளிச்சென்ற சிவப்பு நிறத்தில் இருக்காது; இரத்தம் வயிற்றில் உள்ள பிற பொருட்களுடன் கலக்கும்போது, அது காபித் தூள் போன்ற கருமையான, கெட்டியான பொருளாக நிறம் மாறிவிடும்.
~~~
- **Verified Back-Translation (After):**
~~~text
Sometimes, a small amount of bleeding may have occurred and pooled inside the stomach for some time before vomiting. In such cases, the vomit will not be bright red; when blood mixes with other stomach contents, it changes colour into a dark, thick substance like coffee grounds.
~~~
- **Clinical / Verbal Autopsy Rationale:** Contains zero-width space characters (U+200B) and stiff calque 'அரை-திடப் பொருளாக' / 'காபி துருவல்'. (BT note: Contains zero-width space characters (\u200b\u200b) before 'அது'.) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H119. `question / id10196_unit / hint`
- **Item:** `question / id10196_unit / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the abdominal pain last for less than 2 weeks (interviewer to enter 13 days), or for at least 2 weeks (interviewer to enter 15 days)? Enter 1 unit only: 0-23 hours, 1-30 days, or 1-60 months. 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: வயிற்று வலி 2 வாரங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 13 நாட்களுக்குள் உள்ளிட வேண்டும்), அல்லது குறைந்தது 2 வாரங்களுக்கு (நேர்காணல் செய்பவர் 15 நாட்களுக்குள் உள்ளிட வேண்டும்)? 1 யூனிட்டை மட்டும் உள்ளிடவும்: 0-23 மணிநேரம், 1-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 வாரம் = 7 நாட்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the abdominal/stomach pain last less than 2 weeks (interviewer must enter within 13 days), or for at least 2 weeks (interviewer must enter within 15 days)? Enter 1 unit only: 0-23 hours, 1-30 days, or 1-60 months. 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: வயிற்று வலி 2 வாரங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 13 நாட்கள் என உள்ளிடவும்), அல்லது குறைந்தது 2 வாரங்கள் நீடித்ததா (நேர்காணல் செய்பவர் 15 நாட்கள் என உள்ளிடவும்)? 1 அலகை மட்டும் தேர்ந்தெடுக்கவும்: 0-23 மணிநேரம், 1-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 வாரம் = 7 நாட்கள்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the abdominal pain last less than 2 weeks (interviewer enter 13 days), or at least 2 weeks (interviewer enter 15 days)? Select 1 unit only: 0-23 hours, 1-30 days, or 1-60 months. 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'within X days'. (BT note: Mistranslates 'enter 13 / 15 days' as '13 / 15 நாட்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 13 / 15 days').) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H120. `question / Id10197_a / hint`
- **Item:** `question / Id10197_a / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. 1 week = 7 days.`
- **Previous Text:** `0-30 நாட்கள் என உள்ளிடவும். 1 வாரம் = 7 நாட்கள் என உள்ளிடவும்.`
- **Blind Back-Translation (Before):** `Enter as 0-30 days. Enter as 1 week = 7 days.`
- **Corrected Text:** `0-30 நாட்கள் என உள்ளிடவும். 1 வாரம் = 7 நாட்கள்.`
- **Verified Back-Translation (After):** `Enter 0-30 days. 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Garbled duplicate imperative '1 வாரம் = 7 நாட்கள் என உள்ளிடவும்' ('Enter as 1 week = 7 days'). (BT note: Awkward repetition of 'என உள்ளிடவும்' ('Enter as 1 week = 7 days').) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H121. `choice / select_100/ref / label`
- **Item:** `choice / select_100/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் சொல்ல மறுத்துவிட்டேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்துவிட்டேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H122. `question / Id10200 / label`
- **Item:** `question / Id10200 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10200)  Did (s)he have a more than usually protruding abdomen?`
- **Previous Text:** `(Id10200) அவருக்கு வழக்கத்தை விட அதிகமாக வயிறு இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10200) Did he/she have a stomach more than usual?`
- **Corrected Text:** `(Id10200) அவருக்கு வழக்கத்தை விட வயிறு பெரிதாக உப்பி / வீங்கி இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10200) Was his/her abdomen bloated / swollen more than usual (protruding)?`
- **Clinical / Verbal Autopsy Rationale:** Dropped 'protruding' ('வழக்கத்தை விட அதிகமாக வயிறு இருந்ததா?' = 'Did he have more stomach than usual?'). (BT note: Broken phrasing: வழக்கத்தை விட அதிகமாக வயிறு இருந்ததா literally says 'Did he/she have stomach more than usual?' — omits 'protruding / swollen / distended' (வீக்கம் / பெரிதாக)!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H123. `question / Id10200 / hint`
- **Item:** `question / Id10200 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
A more than usual protruding abdomen presents as an expansion of the whole abdomen. A protruding abdomen is different from an abdominal mass that shows as a localised enlargement in the abdomen.
~~~
- **Previous Text:**
~~~text
வழக்கத்தை விட அதிகமாக நீண்டுகொண்டிருக்கும் வயிறு, முழு வயிற்றின் விரிவாக்கமாகக் காணப்படுகிறது. நீண்டுகொண்டிருக்கும் வயிறு, வயிற்றில் உள்ளூர்மயமாக்கப்பட்ட விரிவாக்கமாகக் காட்டப்படும் வயிற்றுப் பெருக்கத்திலிருந்து வேறுபட்டது.
~~~
- **Blind Back-Translation (Before):**
~~~text
A stomach protruding/extending out more than usual is seen as an expansion of the entire abdomen. A protruding stomach differs from an abdominal enlargement/mass that shows as a localized expansion in the abdomen.
~~~
- **Corrected Text:**
~~~text
வழக்கத்தை விட வயிறு பெரிதாக உப்பி / வீங்கி இருப்பது என்பது வயிறு முழுவதும் விரிவடைந்து காணப்படுவதாகும். இவ்வாறு முழு வயிறும் உப்பி இருப்பது, வயிற்றின் ஒரு குறிப்பிட்ட பகுதியில் மட்டும் ஏற்படும் வயிற்றுக் கட்டியிலிருந்து வேறுபட்டது.
~~~
- **Verified Back-Translation (After):**
~~~text
Abdomen bloated / swollen more than usual means the entire abdomen appears distended/enlarged. Such swelling of the whole abdomen is different from an abdominal lump/mass that occurs only in one specific part of the abdomen.
~~~
- **Clinical / Verbal Autopsy Rationale:** Unintelligible literal calques 'நீண்டுகொண்டிருக்கும் வயிறு' ('elongating stomach') and 'உள்ளூர்மயமாக்கப்பட்ட விரிவாக்கமாக' (software/economic 'localized' instead of 'வயிற்றின் ஒரு பகுதியில் மட்டும் ஏற்படும் வீக்கம்/கட்டி'). VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H124. `question / Id10201_unit / label`
- **Item:** `question / Id10201_unit / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10201_unit) For how long before death did (s)he have a more than usually protruding abdomen?`
- **Previous Text:** `(Id10201_unit) இறப்பதற்கு முன்பு எவ்வளவு காலத்திற்கு அவருக்கு வழக்கத்தை விட அதிகமாக வயிறு இருந்தது?`
- **Blind Back-Translation (Before):** `(Id10201_unit) For how long before dying did he/she have a stomach more than usual?`
- **Corrected Text:** `(Id10201_unit) இறப்பதற்கு முன்பு எவ்வளவு காலமாக அவருக்கு வழக்கத்தை விட வயிறு பெரிதாக உப்பி / வீங்கி இருந்தது?`
- **Verified Back-Translation (After):** `(Id10201_unit) For how long before death was his/her abdomen bloated / swollen more than usual?`
- **Clinical / Verbal Autopsy Rationale:** Dropped 'protruding' ('more stomach than usual'). (BT note: Omits 'swollen/protruding' — literally 'have stomach more than usual'.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H125. `question / Id10201_unit / hint`
- **Item:** `question / Id10201_unit / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did s(h)e have a more than usual protruding abdomen for less than 2 weeks (interviewer to enter 13 days), or for at least 2 weeks (interviewer to enter 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: அவருக்கு 2 வாரங்களுக்கும் குறைவாக (நேர்காணல் செய்பவர் 13 நாட்களுக்குள் நுழைய வேண்டும்) அல்லது குறைந்தது 2 வாரங்களுக்கு (நேர்காணல் செய்பவர் 15 நாட்களுக்குள் நுழைய வேண்டும்) வழக்கத்தை விட அதிகமாக வயிறு நீட்டிக் கொண்டிருந்ததா? 1 யூனிட்டை மட்டும் உள்ளிடவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவாக அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did he/they have a stomach sticking out more than usual for less than 2 weeks (interviewer must step inside/enter physically within 13 days) or for at least 2 weeks (interviewer must step inside/enter physically within 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: அவருக்கு 2 வாரங்களுக்கும் குறைவாக (நேர்காணல் செய்பவர் 13 நாட்கள் என உள்ளிடவும்) அல்லது குறைந்தது 2 வாரங்கள் (நேர்காணல் செய்பவர் 15 நாட்கள் என உள்ளிடவும்) வழக்கத்தை விட வயிறு பெரிதாக உப்பி / வீங்கி இருந்ததா? 1 அலகை மட்டும் தேர்ந்தெடுக்கவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவு அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Was his/her abdomen bloated / swollen more than usual for less than 2 weeks (interviewer enter 13 days) or at least 2 weeks (interviewer enter 15 days)? Select 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'X நாட்களுக்குள் நுழைய வேண்டும்' ('must physically walk inside within X days'). (BT note: Mistranslates 'enter 13 / 15 days' as '13 / 15 நாட்களுக்குள் நுழைய வேண்டும்' ('must physically step inside within 13 / 15 days' using 'நுழைய').) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H126. `choice / D_M_DK_REF/ref / label`
- **Item:** `choice / D_M_DK_REF/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்தேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்தேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H127. `question / Id10201_a / label`
- **Item:** `question / Id10201_a / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10201_a) [Enter how long before death (s)he had a more than usually protruding abdomen in days]:`
- **Previous Text:** `(Id10201_a) [இறப்பதற்கு முன்பு எவ்வளவு காலத்திற்கு அவருக்கு வழக்கத்தை விட அதிகமாக வயிறு இருந்தது என்பதை உள்ளிடவும் நாட்களில்]:`
- **Blind Back-Translation (Before):** `(Id10201_a) [Enter how long before dying he/she had a stomach more than usual in days]:`
- **Corrected Text:** `(Id10201_a) [இறப்பதற்கு முன்பு எத்தனை நாட்களாக அவருக்கு வழக்கத்தை விட வயிறு பெரிதாக உப்பி / வீங்கி இருந்தது என்பதை உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10201_a) [Enter for how many days before death his/her abdomen was bloated / swollen more than usual]:`
- **Clinical / Verbal Autopsy Rationale:** Dropped 'protruding' and awkward trailing 'நாட்களில்'. (BT note: Omits 'swollen/protruding' and places 'நாட்களில்' awkwardly after the imperative verb உள்ளிடவும்.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H128. `question / Id10202 / label`
- **Item:** `question / Id10202 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10202) [Enter how long before death (s)he had a more than usually protruding abdomen in months]:`
- **Previous Text:** `(Id10202) [இறப்பதற்கு முன்பு எவ்வளவு காலத்திற்கு அவருக்கு வழக்கத்தை விட அதிகமாக வயிறு இருந்தது என்பதை உள்ளிடவும் மாதங்களில்]:`
- **Blind Back-Translation (Before):** `(Id10202) [Enter how long before dying he/she had a stomach more than usual in months]:`
- **Corrected Text:** `(Id10202) [இறப்பதற்கு முன்பு எத்தனை மாதங்களாக அவருக்கு வழக்கத்தை விட வயிறு பெரிதாக உப்பி / வீங்கி இருந்தது என்பதை உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10202) [Enter for how many months before death his/her abdomen was bloated / swollen more than usual]:`
- **Clinical / Verbal Autopsy Rationale:** Dropped 'protruding' and awkward trailing 'மாதங்களில்'. (BT note: Omits 'swollen/protruding' and places 'மாதங்களில்' awkwardly after உள்ளிடவும்.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H129. `question / Id10201 / label`
- **Item:** `question / Id10201 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10201) Calculated number of Days with protruding abdomen`
- **Previous Text:** `(Id10201) நீண்டு கொண்டிருக்கும் வயிற்றுடன் கணக்கிடப்பட்ட நாட்களின் எண்ணிக்கை`
- **Blind Back-Translation (Before):** `(Id10201) Calculated number of days with elongating/protruding abdomen`
- **Corrected Text:** `(Id10201) வயிறு உப்பி / வீங்கி இருந்த நாட்களின் கணக்கிடப்பட்ட எண்ணிக்கை`
- **Verified Back-Translation (After):** `(Id10201) Calculated number of days the abdomen was bloated / swollen`
- **Clinical / Verbal Autopsy Rationale:** Literal calque 'நீண்டு கொண்டிருக்கும் வயிற்றுடன்' ('elongating stomach') instead of swollen/protruding abdomen ('வயிறு வீங்கி / உப்பி இருந்த'). (BT note: நீண்டு கொண்டிருக்கும் வயிறு literally 'lengthening/stretching-out abdomen'.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H130. `question / Id10203 / label`
- **Item:** `question / Id10203 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10203) How rapidly did (s)he develop the protruding abdomen?`
- **Previous Text:** `(Id10203) அவருக்கு நீண்டு கொண்டிருக்கும் வயிறு எவ்வளவு விரைவாக வளர்ந்தது?`
- **Blind Back-Translation (Before):** `(Id10203) How quickly did the elongating/protruding abdomen develop for him/her?`
- **Corrected Text:** `(Id10203) அவருக்கு வயிறு உப்புதல் / வீக்கம் எவ்வளவு விரைவாக ஏற்பட்டது?`
- **Verified Back-Translation (After):** `(Id10203) How quickly did the abdominal bloating / swelling develop?`
- **Clinical / Verbal Autopsy Rationale:** Literal calque 'நீண்டு கொண்டிருக்கும் வயிறு எவ்வளவு விரைவாக வளர்ந்தது?' ('how fast did the elongating stomach grow?') instead of 'வயிறு உப்புதல் / வீக்கம் எவ்வளவு விரைவாக ஏற்பட்டது?'. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H131. `choice / select_103/Ref / label`
- **Item:** `choice / select_103/Ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் சொல்ல மறுத்தேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்தேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H132. `question / Id10204 / label`
- **Item:** `question / Id10204 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10204) Did (s)he have any mass in the abdomen?`
- **Previous Text:** `(Id10204) அவருக்கு வயிற்றில் ஏதேனும் நிறை இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10204) Did he/she have any physics-mass in the abdomen?`
- **Corrected Text:** `(Id10204) அவருக்கு வயிற்றில் ஏதேனும் கட்டி இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10204) Did he/she have any lump/mass in the abdomen?`
- **Clinical / Verbal Autopsy Rationale:** Translated abdominal 'mass' (lump/tumour) as physics mass 'நிறை'. (BT note: Homonym error: நிறை means physical 'mass/weight' (as in physics mass vs weight) or 'fullness/virtue', NOT an abdominal lump/tumor/mass (கட்டி)!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H133. `question / Id10205_unit / label`
- **Item:** `question / Id10205_unit / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10205_unit) For how long did (s)he have a mass in the abdomen?`
- **Previous Text:** `(Id10205_unit) அவருக்கு வயிற்றில் எவ்வளவு காலம் நிறை இருந்தது?`
- **Blind Back-Translation (Before):** `(Id10205_unit) For how long did he/she have physics-mass in the abdomen?`
- **Corrected Text:** `(Id10205_unit) அவருக்கு வயிற்றில் எவ்வளவு காலமாகக் கட்டி இருந்தது?`
- **Verified Back-Translation (After):** `(Id10205_unit) For how long did he/she have a lump/mass in the abdomen?`
- **Clinical / Verbal Autopsy Rationale:** Translated abdominal 'mass' (lump/tumour) as physics mass 'நிறை'. (BT note: Uses physics word நிறை instead of கட்டி (lump/mass).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H134. `question / Id10205_unit / hint`
- **Item:** `question / Id10205_unit / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did s(h)e have a mass in the abdomen for less than 2 weeks (interviewer to enter 13 days), or for at least 2 weeks (interviewer to enter 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: அவர் வயிற்றில் 2 வாரங்களுக்கும் குறைவாக (நேர்காணல் செய்பவர் 13 நாட்களுக்குள் உள்ளிட வேண்டும்) அல்லது குறைந்தது 2 வாரங்களுக்கு (நேர்காணல் செய்பவர் 15 நாட்களுக்குள் உள்ளிட வேண்டும்) கட்டி இருந்ததா? 1 யூனிட்டை மட்டும் உள்ளிடவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவாக அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Was there a lump/tumor in his/their abdomen for less than 2 weeks (interviewer must enter within 13 days) or for at least 2 weeks (interviewer must enter within 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: அவருக்கு வயிற்றில் 2 வாரங்களுக்கும் குறைவாகக் கட்டி இருந்ததா (நேர்காணல் செய்பவர் 13 நாட்கள் என உள்ளிடவும்) அல்லது குறைந்தது 2 வாரங்கள் இருந்ததா (நேர்காணல் செய்பவர் 15 நாட்கள் என உள்ளிடவும்)? 1 அலகை மட்டும் தேர்ந்தெடுக்கவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவு அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did he/she have a lump in the abdomen for less than 2 weeks (interviewer enter 13 days) or at least 2 weeks (interviewer enter 15 days)? Select 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'within X days'. (BT note: Mistranslates 'enter 13 / 15 days' as '13 / 15 நாட்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 13 / 15 days').) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H135. `question / Id10206 / label`
- **Item:** `question / Id10206 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10206) [Enter how long (s)he had a mass in the abdomen in months]:`
- **Previous Text:** `(Id10206) [மாதங்களில் அவருக்கு வயிற்றில் கட்டி இருந்த நாட்களின் எண்ணிக்கையை உள்ளிடவும்]:`
- **Blind Back-Translation (Before):** `(Id10206) [Enter the number of days in months he/she had a lump in the abdomen]:`
- **Corrected Text:** `(Id10206) [அவருக்கு வயிற்றில் கட்டி எத்தனை மாதங்களாக இருந்தது என்பதை உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10206) [Enter for how many months he/she had a lump in the abdomen]:`
- **Clinical / Verbal Autopsy Rationale:** Contradictory unit: asked for 'number of DAYS in MONTHS' ('மாதங்களில் ... நாட்களின் எண்ணிக்கையை'). (BT note: Contradictory units: மாதங்களில் ... நாட்களின் எண்ணிக்கையை ('in months ... the number of days')!) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H136. `question / Id10209_a / label`
- **Item:** `question / Id10209_a / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10209_a) [Enter how long before death did (s)he have stiff or painful neck in days]:`
- **Previous Text:** `(Id10209_a) [மரணத்திற்கு எவ்வளவு காலத்திற்கு முன்பு அவருக்கு கழுத்து விறைப்பாகவோ அல்லது வலியாகவோ இருந்தது என்பதை உள்ளிடவும்]:`
- **Blind Back-Translation (Before):** `(Id10209_a) [Enter for how long before death he/she had a stiff or painful neck]:`
- **Corrected Text:** `(Id10209_a) [இறப்பதற்கு எத்தனை நாட்களுக்கு முன்பு அவருக்குக் கழுத்து விறைப்பாகவோ அல்லது வலியாகவோ இருந்தது என்பதை நாட்களில் உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10209_a) [Enter in days for how many days before death he/she had a stiff or painful neck]:`
- **Clinical / Verbal Autopsy Rationale:** Dropped the unit 'in days' ('நாட்களில்') completely, making Id10209_a byte-identical in wording to Id10209_b (months)! (BT note: Omits the unit ('in days') completely — identical wording to Id10209_b!) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H137. `question / Id10209_b / label`
- **Item:** `question / Id10209_b / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10209_b) [Enter how long before death did (s)he have stiff or painful neck in months]:`
- **Previous Text:** `(Id10209_b) [மரணத்திற்கு எவ்வளவு காலத்திற்கு முன்பு அவருக்கு கழுத்து விறைப்பாகவோ அல்லது வலியாகவோ இருந்தது என்பதை உள்ளிடவும்]:`
- **Blind Back-Translation (Before):** `(Id10209_b) [Enter for how long before death he/she had a stiff or painful neck]:`
- **Corrected Text:** `(Id10209_b) [இறப்பதற்கு எத்தனை மாதங்களுக்கு முன்பு அவருக்குக் கழுத்து விறைப்பாகவோ அல்லது வலியாகவோ இருந்தது என்பதை மாதங்களில் உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10209_b) [Enter in months for how many months before death he/she had a stiff or painful neck]:`
- **Clinical / Verbal Autopsy Rationale:** Dropped the unit 'in months' ('மாதங்களில்') completely, making Id10209_b byte-identical in wording to Id10209_a (days)! (BT note: Omits the unit ('in months') completely — identical wording to Id10209_a!) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H138. `question / Id10213_units / hint`
- **Item:** `question / Id10213_units / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the mental confusion last for less than 3 months (interviewer to enter 2 months), or for at least 3 months (interviewer to enter 4 months)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: மனக் குழப்பம் 3 மாதங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 2 மாதங்களுக்கு உள்ளிட வேண்டும்), அல்லது குறைந்தது 3 மாதங்களுக்கு (நேர்காணல் செய்பவர் 4 மாதங்களுக்கு உள்ளிட வேண்டும்)? 1 யூனிட்டை மட்டும் உள்ளிடவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவானது அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the mental confusion last less than 3 months (interviewer must enter for 2 months), or for at least 3 months (interviewer must enter for 4 months)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: மனக் குழப்பம் 3 மாதங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 2 மாதங்கள் என உள்ளிடவும்), அல்லது குறைந்தது 3 மாதங்கள் நீடித்ததா (நேர்காணல் செய்பவர் 4 மாதங்கள் என உள்ளிடவும்)? 1 அலகை மட்டும் தேர்ந்தெடுக்கவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவு அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the mental confusion last less than 3 months (interviewer enter 2 months), or at least 3 months (interviewer enter 4 months)? Select 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Dative mistranslation '2 மாதங்களுக்கு உள்ளிட வேண்டும்' / '4 மாதங்களுக்கு உள்ளிட வேண்டும்' ('enter FOR 2/4 months' instead of '2/4 மாதங்கள் என உள்ளிடவும்') and loanword 'யூனிட்டை'. (BT note: Slight dative suffix '2 மாதங்களுக்கு உள்ளிட வேண்டும்' ('must enter for 2 months' instead of 'enter 2 months').) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H139. `question / Id10216_a / label`
- **Item:** `question / Id10216_a / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10216_a) [Enter how long before death unconsciousness started in hours]?`
- **Previous Text:** `(Id10216_a) [மரணத்திற்கு எவ்வளவு காலத்திற்கு முன்பு மயக்கம் தொடங்கியது என்பதை உள்ளிடவும் மணிநேரங்களில்]?`
- **Blind Back-Translation (Before):** `(Id10216_a) [Enter how long before death unconsciousness started in hours]?`
- **Corrected Text:** `(Id10216_a) [இறப்பதற்கு எத்தனை மணிநேரத்திற்கு முன்பு மயக்கம் (சுயநினைவின்மை) தொடங்கியது என்பதை மணிநேரத்தில் உள்ளிடவும்]?`
- **Verified Back-Translation (After):** `(Id10216_a) [Enter in hours how many hours before death unconsciousness began]?`
- **Clinical / Verbal Autopsy Rationale:** Broken Tamil word order '...என்பதை உள்ளிடவும் மணிநேரங்களில்]?' (unit 'மணிநேரங்களில்' tacked onto end after imperative verb). (BT note: Awkward trailing word order உள்ளிடவும் மணிநேரங்களில்]?) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H140. `question / Id10216_b / label`
- **Item:** `question / Id10216_b / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10216_b) [Enter how long before death unconsciousness started in days]?`
- **Previous Text:** `(Id10216_b) [மரணத்திற்கு எவ்வளவு காலத்திற்கு முன்பு மயக்கம் தொடங்கியது என்பதை உள்ளிடவும் நாட்களில்]?`
- **Blind Back-Translation (Before):** `(Id10216_b) [Enter how long before death unconsciousness started in days]?`
- **Corrected Text:** `(Id10216_b) [இறப்பதற்கு எத்தனை நாட்களுக்கு முன்பு மயக்கம் (சுயநினைவின்மை) தொடங்கியது என்பதை நாட்களில் உள்ளிடவும்]?`
- **Verified Back-Translation (After):** `(Id10216_b) [Enter in days how many days before death unconsciousness began]?`
- **Clinical / Verbal Autopsy Rationale:** Broken Tamil word order '...என்பதை உள்ளிடவும் நாட்களில்]?' (unit 'நாட்களில்' tacked onto end after imperative verb). (BT note: Awkward trailing word order உள்ளிடவும் நாட்களில்]?) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H141. `question / Id10217 / label`
- **Item:** `question / Id10217 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10217) Did the unconsciousness start suddenly, quickly (at least within a single day)?`
- **Previous Text:** `(Id10217) மயக்கம் திடீரென, விரைவாக (குறைந்தது ஒரு நாளுக்குள்) தொடங்கியதா?`
- **Blind Back-Translation (Before):** `(Id10217) Did unconsciousness start suddenly, quickly (within at least one day)?`
- **Corrected Text:** `(Id10217) மயக்கம் (சுயநினைவின்மை) திடீரென, விரைவாக (ஒரே நாளுக்குள்) தொடங்கியதா?`
- **Verified Back-Translation (After):** `(Id10217) Did unconsciousness start suddenly, quickly (within a single day)?`
- **Clinical / Verbal Autopsy Rationale:** Mistranslated '(at least within a single day)' as '(குறைந்தது ஒரு நாளுக்குள்)' ('within at least one day', confusing minimum vs maximum duration of <1 day). (BT note: குறைந்தது ஒரு நாளுக்குள் literally 'within at least one day' (awkward translation of 'at least within a single day' / 'within less than a day').) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H142. `question / Id10220 / hint`
- **Item:** `question / Id10220 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Convulsions are rapid twitching or jerking movements of the whole body (i.e. both arms and both legs), which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements.
~~~
- **Previous Text:**
~~~text
வலிப்பு என்பது முழு உடலையும் (அதாவது இரண்டு கைகள் மற்றும் இரண்டு கால்கள்) விரைவாக இழுப்பது அல்லது அசைப்பது ஆகும், இவை பெரும்பாலும் சுயநினைவை இழப்புடன் குறையும். வலிப்புக்கான பொதுவான சொல் ஃபிட்ஸ், மேலும் இதுபோன்ற அசைவுகளுக்கு பெரும்பாலும் ஒரு உள்ளூர் சொல் இருக்கும்.
~~~
- **Blind Back-Translation (Before):**
~~~text
Convulsions/seizures are rapid pulling/jerking or shaking of the whole body (that is, both arms and both legs), and these mostly decrease/subside with loss of consciousness. A common word for convulsions is 'fits', and there is often a local word for such movements.
~~~
- **Corrected Text:**
~~~text
வலிப்பு என்பது முழு உடலும் (அதாவது இரண்டு கைகளும் இரண்டு கால்களும்) வேகமாகத் துடிப்பது அல்லது வெட்டி இழுப்பதாகும்; இது பெரும்பாலும் மயக்கத்தில் (சுயநினைவு இழப்பதில்) முடிவடையும். வலிப்புக்குப் பொதுவாக 'ஃபிட்ஸ்' (இழுப்பு / காக்காய் வலிப்பு) என்ற சொல் பயன்படுத்தப்படுகிறது; இத்தகைய அசைவுகளுக்குப் பெரும்பாலும் உள்ளூர் வழக்குச் சொல்லும் இருக்கும்.
~~~
- **Verified Back-Translation (After):**
~~~text
Convulsions mean rapid twitching or jerking of the whole body (that is, both arms and both legs); this often ends in unconsciousness. Commonly the word 'fits' (seizures/epileptic fits) is used for convulsions; there is also usually a local colloquial term for such movements.
~~~
- **Clinical / Verbal Autopsy Rationale:** Broken grammar and clinical distortion: 'சுயநினைவை இழப்புடன் குறையும்' ('decreases with loss of consciousness') instead of 'சுயநினைவு இழப்பில் (மயக்கத்தில்) முடிவடையும்' ('subsides into loss of consciousness'). VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H143. `question / Id10226 / label`
- **Item:** `question / Id10226 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10226) During the final illness did (s)he ever pass blood in the urine?`
- **Previous Text:** `(Id10226) இறுதி நோயின் போது அவர் சிறுநீரில் இரத்தம் வெளியேறியதா?`
- **Blind Back-Translation (Before):** `(Id10226) During the final illness did he/she pass blood in the urine?`
- **Corrected Text:** `(Id10226) இறுதி நோயின் போது அவரது சிறுநீரில் எப்போதாவது இரத்தம் வெளியேறியதா?`
- **Verified Back-Translation (After):** `(Id10226) During the final illness, did blood ever pass in his/her urine?`
- **Clinical / Verbal Autopsy Rationale:** Ungrammatical pronoun case 'அவர் சிறுநீரில் இரத்தம் வெளியேறியதா?' (missing genitive/dative 'அவருக்கு / அவரது சிறுநீரில்'). (BT note: Case mismatch: அவர் சிறுநீரில் ('he/she in urine', missing genitive அவரது or dative அவருக்கு).) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H144. `question / Id10224 / hint`
- **Item:** `question / Id10224 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This means that the deceased stopped urinating and did not urinate again in the 24 hours (or more) before death.`
- **Previous Text:** `இதன் பொருள் இறந்தவர் சிறுநீர் கழிப்பதை நிறுத்திவிட்டு, இறப்பதற்கு 24 மணி நேரத்திற்கு முன்பு (அல்லது அதற்கு மேல்) மீண்டும் சிறுநீர் கழிக்கவில்லை என்பதாகும்.`
- **Blind Back-Translation (Before):** `This means that the deceased stopped passing urine and did not pass urine again 24 hours (or more) before dying.`
- **Corrected Text:**
~~~text
இதன் பொருள், இறந்தவர் சிறுநீர் கழிப்பதை நிறுத்திவிட்டு, இறப்பதற்கு முந்தைய 24 மணி நேரம் (அல்லது அதற்கும் அதிகமான நேரம்) முழுவதும் மீண்டும் சிறுநீர் கழிக்கவே இல்லை என்பதாகும்.
~~~
- **Verified Back-Translation (After):** `This means the deceased stopped passing urine and never passed urine again throughout the entire 24 hours (or longer) prior to death.`
- **Clinical / Verbal Autopsy Rationale:** Time-window distortion: 'இறப்பதற்கு 24 மணி நேரத்திற்கு முன்பு (அல்லது அதற்கு மேல்) மீண்டும் சிறுநீர் கழிக்கவில்லை' reads as '24 hours before death' (a point in time) rather than 'throughout the 24 hours (or more) before death'. (BT note: 'இறப்பதற்கு 24 மணி நேரத்திற்கு முன்பு (அல்லது அதற்கு மேல்) மீண்டும் சிறுநீர் கழிக்கவில்லை' slightly awkward phrasing for 'for at least 24 hours before death'.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H145. `question / Id10232_units / hint`
- **Item:** `question / Id10232_units / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the ulcer on the foot have pus for less than 2 weeks (interviewer to enter 13 days), or for at least 2 weeks (interviewer to enter 15 days)?
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: காலில் உள்ள புண்ணில் சீழ் 2 வாரங்களுக்கும் குறைவாக இருந்ததா (நேர்காணல் செய்பவர் 13 நாட்களுக்குள் நுழைய வேண்டும்), அல்லது குறைந்தது 2 வாரங்களுக்கு (நேர்காணல் செய்பவர் 15 நாட்களுக்குள் நுழைய வேண்டும்)?
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Was there pus in the sore/ulcer on the foot/leg for less than 2 weeks (interviewer must step inside/enter physically within 13 days), or for at least 2 weeks (interviewer must step inside/enter physically within 15 days)?
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: காலில் உள்ள புண்ணில் சீழ் 2 வாரங்களுக்கும் குறைவாக இருந்ததா (நேர்காணல் செய்பவர் 13 நாட்கள் என உள்ளிடவும்), அல்லது குறைந்தது 2 வாரங்கள் இருந்ததா (நேர்காணல் செய்பவர் 15 நாட்கள் என உள்ளிடவும்)?
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Was there pus in the foot sore/ulcer for less than 2 weeks (interviewer enter 13 days), or for at least 2 weeks (interviewer enter 15 days)?
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'X நாட்களுக்குள் நுழைய வேண்டும்' ('must physically enter within X days'). (BT note: Mistranslates 'enter 13 / 15 days' as '13 / 15 நாட்களுக்குள் நுழைய வேண்டும்' ('must physically step inside within 13 / 15 days' using 'நுழைய'). Note 'காலில்' means either leg or foot.) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H146. `question / Id10232_a / label`
- **Item:** `question / Id10232_a / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10232_a) [Enter how long the ulcer on the foot had pus in days]:`
- **Previous Text:** `(Id10232_a) [காலில் உள்ள புண் எத்தனை நாட்களில் சீழ் பிடித்திருந்தது என்பதை உள்ளிடவும்]:`
- **Blind Back-Translation (Before):** `(Id10232_a) [Enter in how many days the sore on the foot/leg caught pus]:`
- **Corrected Text:** `(Id10232_a) [காலில் உள்ள புண்ணில் எத்தனை நாட்களாகச் சீழ் இருந்தது என்பதை உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10232_a) [Enter for how many days there was pus in the foot ulcer/sore]:`
- **Clinical / Verbal Autopsy Rationale:** Meaning shift: 'எத்தனை நாட்களில் சீழ் பிடித்திருந்தது' asks 'in how many days did it catch pus?' (time to onset) instead of 'for how many days did it have pus?' ('எத்தனை நாட்கள் சீழ் இருந்தது'). (BT note: எத்தனை நாட்களில் சீழ் பிடித்திருந்தது literally 'in how many days it caught pus' rather than 'for how many days it oozed/had pus'.) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H147. `question / Id10232_b / label`
- **Item:** `question / Id10232_b / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10232_b) [Enter how long the ulcer on the foot had pus in months]:`
- **Previous Text:** `(Id10232_b) [காலில் உள்ள புண்களில் எத்தனை நாட்கள் சீழ் இருந்தது என்பதை மாதங்களில் உள்ளிடவும்]:`
- **Blind Back-Translation (Before):** `(Id10232_b) [Enter in months how many days there was pus in the sores on the foot/leg]:`
- **Corrected Text:** `(Id10232_b) [காலில் உள்ள புண்ணில் எத்தனை மாதங்களாகச் சீழ் இருந்தது என்பதை உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10232_b) [Enter for how many months there was pus in the foot ulcer/sore]:`
- **Clinical / Verbal Autopsy Rationale:** Contradictory unit: asked for 'how many DAYS in MONTHS' ('எத்தனை நாட்கள் ... மாதங்களில்'). (BT note: Contradictory units: எத்தனை நாட்கள் ... மாதங்களில் உள்ளிடவும் ('enter in months how many days')!) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H148. `question / Id10234 / hint`
- **Item:** `question / Id10234 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the skin rash last for less than 1 week (interviewer to enter 6 days), or for at least 1 week (interviewer to enter 8 days)? . Less than 1 day or 24 hours = 0 days; 1 week=7 days; 1 month=30 days. Enter "99" for "don't know." Enter "88" for "refuse."
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: தோல் சொறி 1 வாரத்திற்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 6 நாட்கள் என உள்ளிட வேண்டும்), அல்லது குறைந்தது 1 வாரம் (நேர்காணல் செய்பவர் 8 நாட்கள் என உள்ளிட வேண்டும்)? . 1 நாளுக்கு குறைவாக அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்; 1 மாதம் = 30 நாட்கள். "தெரியாது" என்பதற்கு "99" என உள்ளிடவும். "மறு" என்பதற்கு "88" என உள்ளிடவும்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the skin rash last less than 1 week (interviewer must enter as 6 days), or at least 1 week (interviewer must enter as 8 days)? . Less than 1 day or 24 hours = 0 days; 1 week = 7 days; 1 month = 30 days. For "Don't know", enter "99". For "Refuse" [imperative verb root 'மறு'], enter "88".
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: தோல் தடிப்பு / சொறி 1 வாரத்திற்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 6 நாட்கள் என உள்ளிடவும்), அல்லது குறைந்தது 1 வாரம் நீடித்ததா (நேர்காணல் செய்பவர் 8 நாட்கள் என உள்ளிடவும்)? 1 நாளுக்குக் குறைவு அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்; 1 மாதம் = 30 நாட்கள். "தெரியாது" என்பதற்கு "99" எனவும், "பதிலளிக்க மறுப்பு" என்பதற்கு "88" எனவும் உள்ளிடவும்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the skin rash last less than 1 week (interviewer enter 6 days), or at least 1 week (interviewer enter 8 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days; 1 month = 30 days. Enter '99' for 'Don't know' and '88' for 'Refused to answer'.
~~~
- **Clinical / Verbal Autopsy Rationale:** Bare '"மறு"' for 'refuse'. (BT note: Uses bare imperative verb stem '"மறு"' ("refuse!") instead of "மறுக்கப்பட்டது" ("refused"), and has stray period '? .'.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H149. `choice / select_135/Ref / label`
- **Item:** `choice / select_135/Ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுக்கிறது`
- **Blind Back-Translation (Before):** `It refuses to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Neuter 'பதில் அளிக்க மறுக்கிறது' ('It refuses to answer'). (BT note: Neuter 3rd-person singular present tense மறுக்கிறது ('it refuses to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H150. `question / Id10237 / label`
- **Item:** `question / Id10237 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10237) Did (s)he ever have shingles or herpes zoster?`
- **Previous Text:** `(Id10237) அவருக்கு எப்போதாவது ஷிங்கிள்ஸ் அல்லது ஹெர்பெஸ் ஜோஸ்டர் இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10237) Did he/she ever have shingles or herpes zoster?`
- **Corrected Text:** `(Id10237) அவருக்கு எப்போதாவது அக்கி (தோலில் எரிச்சலும் வலியும் கொண்ட நீர்க்கொப்புளங்கள்) வந்திருக்கிறதா?`
- **Verified Back-Translation (After):** `(Id10237) Did he/she ever have shingles / herpes zoster (burning, painful fluid-filled blisters on the skin)?`
- **Clinical / Verbal Autopsy Rationale:** Pure English transliteration 'ஷிங்கிள்ஸ் அல்லது ஹெர்பெஸ் ஜோஸ்டர்' with zero plain Tamil explanation (villagers know 'அக்கி (ஷிங்கிள்ஸ் / ஹெர்பெஸ் ஜோஸ்டர் - தோலில் எரிச்சலுடன் கூடிய நீர்க்கொப்புளங்கள்)'). (BT note: Pure English transliteration ஷிங்கிள்ஸ் அல்லது ஹெர்பெஸ் ஜோஸ்டர் with no lay Tamil explanation (e.g., அக்கி /帯状 blister rash)!) VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H151. `question / Id10238 / label`
- **Item:** `question / Id10238 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10238) Did her/his skin flake off in patches?`
- **Previous Text:** `(Id10238) அவரது/அவரது தோல் திட்டுகளாக உரிந்து விட்டதா?`
- **Blind Back-Translation (Before):** `(Id10238) Did his/his skin peel off in patches?`
- **Corrected Text:** `(Id10238) அவரது தோல் திட்டுத் திட்டாக உரிந்ததா?`
- **Verified Back-Translation (After):** `(Id10238) Did his/her skin peel off in patches?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'அவரது/அவரது'. (BT note: Repeats pronoun twice 'அவரது/அவரது' ('his-or-her/his-or-her' for 'his/her').) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H152. `question / Id10240 / label`
- **Item:** `question / Id10240 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10240) Did he/she have areas of the skin with redness and swelling?`
- **Previous Text:** `(Id10240) அவருக்கு/அவளுக்கு தோலின் சில பகுதிகள் சிவத்தல் அல்லது வீங்க்கம் இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10240) Was there redness or swelling in some parts of the skin for him/her?`
- **Corrected Text:** `(Id10240) அவரது தோலின் சில பகுதிகளில் சிவந்தும் வீக்கத்துடனும் இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10240) Were there areas of his/her skin that were red and swollen?`
- **Clinical / Verbal Autopsy Rationale:** Changed 'redness AND swelling' to 'OR' ('அல்லது') plus typo 'வீங்க்கம்'. (BT note: Spelling error வீங்க்கம் (for வீக்கம்).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H153. `question / Id10244 / label`
- **Item:** `question / Id10244 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10244) Was (s)he severely thin or wasted?`
- **Previous Text:** `(Id10244) அவர் மிகவும் மெலிந்தவரா அல்லது மெலிந்தவரா?`
- **Blind Back-Translation (Before):** `(Id10244) Was he/she very thin or thin?`
- **Corrected Text:** `(Id10244) அவர் மிகவும் மெலிந்தோ அல்லது உடல் இளைத்தோ காணப்பட்டாரா?`
- **Verified Back-Translation (After):** `(Id10244) Did he/she appear very thin or wasted?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'மிகவும் மெலிந்தவரா அல்லது மெலிந்தவரா?' ('very thin or thin?'). (BT note: மிகவும் மெலிந்தவரா அல்லது மெலிந்தவரா repeats மெலிந்தவர் ('very thin or thin', translating 'severely thin or wasted').) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H154. `question / Id10247 / hint`
- **Item:** `question / Id10247 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Clarify with the respondent that puffiness of the face can include puffiness of the eyes only.`
- **Previous Text:** `முகம் வீங்குவது என்பது கண் வீங்குவதை மட்டுமே குறிக்கும் என்பதை பதிலளிப்பவருடன் தெளிவுபடுத்துங்கள்.`
- **Blind Back-Translation (Before):** `Clarify with the respondent that facial swelling refers ONLY to eye swelling.`
- **Corrected Text:** `கண்களைச் சுற்றி மட்டும் வீக்கம் இருந்தாலும் அது முக வீக்கத்தில் அடங்கும் என்பதைப் பதிலளிப்பவரிடம் தெளிவுபடுத்தவும்.`
- **Verified Back-Translation (After):** `Clarify to the respondent that even swelling only around the eyes is included in facial swelling.`
- **Clinical / Verbal Autopsy Rationale:** Inverted meaning: wrote 'facial swelling refers ONLY to eye swelling' ('கண் வீங்குவதை மட்டுமே குறிக்கும்'). (BT note: CRITICAL reversal of negation: 'முகம் வீங்குவது என்பது கண் வீங்குவதை மட்டுமே குறிக்கும்' literally says 'facial swelling refers ONLY to eye swelling' (dropped 'does NOT' from 'does not refer only to eye swelling'!).) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H155. `question / Id10248_units / hint`
- **Item:** `question / Id10248_units / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the puffiness of the face last for less than 1 week (interviewer to enter 6 days), or for at least 1 week (interviewer to enter 8 days)?  Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: முகத்தில் வீக்கம் 1 வாரத்திற்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 6 நாட்களுக்குள் உள்ளிட வேண்டும்), அல்லது குறைந்தது 1 வாரமா (நேர்காணல் செய்பவர் 8 நாட்களுக்குள் உள்ளிட வேண்டும்)? 1 யூனிட்டை மட்டும் உள்ளிடவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவாக அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the swelling in the face last less than 1 week (interviewer must enter within 6 days), or was it at least 1 week (interviewer must enter within 8 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: முக வீக்கம் 1 வாரத்திற்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 6 நாட்கள் என உள்ளிடவும்), அல்லது குறைந்தது 1 வாரம் நீடித்ததா (நேர்காணல் செய்பவர் 8 நாட்கள் என உள்ளிடவும்)? 1 அலகை மட்டும் தேர்ந்தெடுக்கவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவு அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the facial swelling last less than 1 week (interviewer enter 6 days), or at least 1 week (interviewer enter 8 days)? Select 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'within X days'. (BT note: Mistranslates 'enter 6 / 8 days' as '6 / 8 நாட்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 6 / 8 days').) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H156. `question / Id10249 / label`
- **Item:** `question / Id10249 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10249) Did (s)he have swollen legs or feet?`
- **Previous Text:** `(Id10249) அவருக்கு கால்கள் அல்லது கால்கள் வீங்கி இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10249) Were his/her legs/feet or legs/feet swollen?`
- **Corrected Text:** `(Id10249) அவருக்குக் கால்களோ அல்லது பாதங்களோ வீங்கி இருந்தனவா?`
- **Verified Back-Translation (After):** `(Id10249) Were his/her legs or feet swollen?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'கால்கள் அல்லது கால்கள்' ('legs or legs'). (BT note: கால்கள் அல்லது கால்கள் repeats the exact same word twice ('legs or legs', translating 'feet or ankles/legs')!) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H157. `question / Id10250_units / hint`
- **Item:** `question / Id10250_units / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the swelling last for less than 3 days (interviewer to enter 2 days), or for more than 3 days (interviewer to enter 4 days)?  Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: வீக்கம் 3 நாட்களுக்கு குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 2 நாட்களுக்கு உள்ளிட வேண்டும்), அல்லது 3 நாட்களுக்கு மேல் நீடித்ததா (நேர்காணல் செய்பவர் 4 நாட்களுக்கு உள்ளிட வேண்டும்)? 1 யூனிட்டை மட்டும் உள்ளிடவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவானது அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the swelling last less than 3 days (interviewer must enter for 2 days), or did it last more than 3 days (interviewer must enter for 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: வீக்கம் 3 நாட்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 2 நாட்கள் என உள்ளிடவும்), அல்லது 3 நாட்களுக்கு மேல் நீடித்ததா (நேர்காணல் செய்பவர் 4 நாட்கள் என உள்ளிடவும்)? 1 அலகை மட்டும் தேர்ந்தெடுக்கவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவு அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the swelling last less than 3 days (interviewer enter 2 days), or more than 3 days (interviewer enter 4 days)? Select 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Dative mistranslation '2 நாட்களுக்கு உள்ளிட வேண்டும்' / '4 நாட்களுக்கு உள்ளிட வேண்டும்' ('enter for 2/4 days') and loanword 'யூனிட்டை'. (BT note: Says '< 3 days' vs '> 3 days' (omitting exact 3 days), and uses dative '2/4 நாட்களுக்கு உள்ளிட வேண்டும்' ('enter for 2/4 days').) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H158. `question / Id10253 / hint`
- **Item:** `question / Id10253 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Lumps can be in the neck, armpit, groin or other areas of the body.`
- **Previous Text:** `கட்டிகள் கழுத்து, அக்குள், இடுப்பு அல்லது உடலின் பிற பகுதிகளில் இருக்கலாம்.`
- **Blind Back-Translation (Before):** `Lumps may be in the neck, armpit, hip/pelvis (groin), or other parts of the body.`
- **Corrected Text:** `கட்டிகள் கழுத்து, அக்குள், தொடை இடுக்கு (கவட்டை) அல்லது உடலின் பிற பகுதிகளில் இருக்கலாம்.`
- **Verified Back-Translation (After):** `Lumps may be in the neck, armpit, groin (inner thigh crease), or other parts of the body.`
- **Clinical / Verbal Autopsy Rationale:** Anatomical mistranslation: translated 'groin' as 'இடுப்பு' ('hip/waist') instead of 'தொடை இடுக்கு (கவட்டை)'. (BT note: 'இடுப்பு' means 'hip/waist' (commonly used loosely for groin).) VA impact: Restores exact clinical symptom/anatomical meaning so lay respondents report accurate clinical signs for physician/algorithmic COD coding.

### H159. `question / Id10257 / label`
- **Item:** `question / Id10257 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10257) Did (s)he have any lumps on the groin?`
- **Previous Text:** `(Id10257) அவருக்கு இடுப்பில் கட்டிகள் இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10257) Did he/she have lumps in the hip/waist?`
- **Corrected Text:** `(Id10257) அவருக்குத் தொடை இடுக்கில் (கவட்டையில்) ஏதேனும் கட்டிகள் இருந்தனவா?`
- **Verified Back-Translation (After):** `(Id10257) Did he/she have any lumps in the groin (inner thigh crease)?`
- **Clinical / Verbal Autopsy Rationale:** Anatomical mistranslation: translated 'groin' as 'இடுப்பில்' ('on the hip/waist') instead of 'தொடை இடுக்கில்' (contradicting its own guidance_hint!). (BT note: இடுப்பு means waist/hip rather than groin (கவட்டை / தொடை இடுக்கு).) VA impact: Restores exact clinical symptom/anatomical meaning so lay respondents report accurate clinical signs for physician/algorithmic COD coding.

### H160. `question / Id10258 / label`
- **Item:** `question / Id10258 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10258) Was (s)he in any way paralysed?`
- **Previous Text:** `(Id10258) அவருக்கு ஏதேனும் செயலிழந்ததா?`
- **Blind Back-Translation (Before):** `(Id10258) Did anything stop functioning / fail for him/her?`
- **Corrected Text:** `(Id10258) அவருக்கு உடலின் எந்தப் பகுதியாவது செயலிழந்திருந்ததா (பக்கவாதம் ஏற்பட்டிருந்ததா)?`
- **Verified Back-Translation (After):** `(Id10258) Was any part of his/her body paralysed?`
- **Clinical / Verbal Autopsy Rationale:** Overly vague mistranslation: 'அவருக்கு ஏதேனும் செயலிழந்ததா?' means 'Did anything stop working for him/her?' rather than bodily paralysis ('உடலின் எந்தப் பகுதியாவது செயலிழந்ததா (பக்கவாதம் ஏற்பட்டதா)?'). (BT note: அவருக்கு ஏதேனும் செயலிழந்ததா literally 'Did anything malfunction/fail for him/her?' — too vague for 'Did he/she have any paralysis?' (பக்கவாதம் / உறுப்பு செயலிழப்பு).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H161. `question / Id10262_units / hint`
- **Item:** `question / Id10262_units / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the difficulty or pain in swallowing last for less than 1 week (interviewer to enter 6 days), or for at least 1 week (interviewer to enter 8 days)?
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: விழுங்குவதில் சிரமம் அல்லது வலி 1 வாரத்திற்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 6 நாட்களுக்குள் உள்ளிட வேண்டும்), அல்லது குறைந்தது 1 வாரமாவது நீடித்ததா (நேர்காணல் செய்பவர் 8 நாட்களுக்குள் உள்ளிட வேண்டும்)?
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the difficulty or pain in swallowing last less than 1 week (interviewer must enter within 6 days), or did it last at least 1 week (interviewer must enter within 8 days)?
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: விழுங்குவதில் சிரமம் அல்லது வலி 1 வாரத்திற்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 6 நாட்கள் என உள்ளிடவும்), அல்லது குறைந்தது 1 வாரம் நீடித்ததா (நேர்காணல் செய்பவர் 8 நாட்கள் என உள்ளிடவும்)?
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the difficulty or pain with swallowing last less than 1 week (interviewer enter 6 days), or at least 1 week (interviewer enter 8 days)?
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'within X days'. (BT note: Mistranslates 'enter 6 / 8 days' as '6 / 8 நாட்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 6 / 8 days').) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H162. `question / Id10262_a / label`
- **Item:** `question / Id10262_a / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262_a) [Enter how long before death (s)he had difficulty or pain in swallowing in days]:`
- **Previous Text:** `(Id10262_a) [மரணத்திற்கு முன்பு எவ்வளவு நாட்களுக்கு முன்பு அவருக்கு விழுங்குவதில் சிரமம் அல்லது வலி இருந்தது என்பதை உள்ளிடவும்]:`
- **Blind Back-Translation (Before):** `(Id10262_a) [Enter before death how many days before he/she had difficulty or pain in swallowing]:`
- **Corrected Text:** `(Id10262_a) [இறப்பதற்கு முன்பு எத்தனை நாட்களாக அவருக்கு விழுங்குவதில் சிரமம் அல்லது வலி இருந்தது என்பதை நாட்களில் உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10262_a) [Enter in days for how many days before death he/she had difficulty or pain swallowing]:`
- **Clinical / Verbal Autopsy Rationale:** Redundant doubled 'மரணத்திற்கு முன்பு எவ்வளவு நாட்களுக்கு முன்பு' ('before death how many days before') and missing 'நாட்களில்' clarity. (BT note: Redundant double முன்பு ('before death how many days before').) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H163. `question / Id10262_b / label`
- **Item:** `question / Id10262_b / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262_b) [Enter how long before death (s)he had difficulty or pain in swallowing in months]:`
- **Previous Text:** `(Id10262_b) [மரணத்திற்கு முன்பு எவ்வளவு மாதங்களிற்கு விழுங்குவதில் சிரமம் அல்லது வலி இருந்தது என்பதை உள்ளிடவும்]`
- **Blind Back-Translation (Before):** `(Id10262_b) [Enter before death for how many months there was difficulty or pain in swallowing]`
- **Corrected Text:** `(Id10262_b) [இறப்பதற்கு முன்பு எத்தனை மாதங்களாக அவருக்கு விழுங்குவதில் சிரமம் அல்லது வலி இருந்தது என்பதை மாதங்களில் உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10262_b) [Enter in months for how many months before death he/she had difficulty or pain swallowing]:`
- **Clinical / Verbal Autopsy Rationale:** Spelling error 'மாதங்களிற்கு' (should be 'மாதங்களுக்கு') and misses onset/duration clarity. (BT note: Spelling மாதங்களிற்கு.) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H164. `question / Id10262 / label`
- **Item:** `question / Id10262 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262) For how many days before death did (s)he have difficulty swallowing?`
- **Previous Text:** `(10262 என்பது) இறப்பதற்கு எத்தனை நாட்களுக்கு முன்பு (அவளுக்கு விழுங்குவதில் சிரமம் இருந்தது?`
- **Blind Back-Translation (Before):** `(10262 means/is) How many days before dying (did she have difficulty in swallowing?`
- **Corrected Text:** `(Id10262) இறப்பதற்கு எத்தனை நாட்களுக்கு முன்பு அவருக்கு விழுங்குவதில் சிரமம் இருந்தது?`
- **Verified Back-Translation (After):** `(Id10262) For how many days before death did he/she have difficulty swallowing?`
- **Clinical / Verbal Autopsy Rationale:** Mangled question ID '(10262 என்பது)' and unclosed bracket '(அவளுக்கு'. (BT note: Corrupted ID code '(10262 என்பது)' ('Id' translated as என்பது 'is/means'!), unmatched opening parenthesis before '(அவளுக்கு', and female-only pronoun அவளுக்கு!) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H165. `question / Id10262_c / label`
- **Item:** `question / Id10262_c / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262_c) Did swallowing become impossible?`
- **Previous Text:** `(Id10262_c) அவருக்கு விழுங்க முடியமல் இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10262_c) Was he/she unable to swallow?`
- **Corrected Text:** `(Id10262_c) அவரால் முற்றிலும் விழுங்க முடியாமல் போனதா?`
- **Verified Back-Translation (After):** `(Id10262_c) Did he/she become completely unable to swallow?`
- **Clinical / Verbal Autopsy Rationale:** Spelling error 'முடியமல்' (missing ஆ vowel in 'முடியாமல்'). (BT note: Spelling error முடியமல் (for முடியாமல்).) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H166. `question / Id10266_units / label`
- **Item:** `question / Id10266_units / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10266_units) For how long did (s)he have the yellow discoloration?`
- **Previous Text:** `(Id10266_units) அவருக்கு எவ்வளவு காலம் மஞ்சள் நிறமாக மாறியதா?`
- **Blind Back-Translation (Before):** `(Id10266_units) For how long did it turn yellow for him/her?`
- **Corrected Text:** `(Id10266_units) அவருக்கு எவ்வளவு காலமாக மஞ்சள் நிறமாற்றம் (கண்கள் அல்லது தோல் மஞ்சளாக இருத்தல்) இருந்தது?`
- **Verified Back-Translation (After):** `(Id10266_units) For how long did he/she have yellow discolouration (jaundice - yellowing of eyes or skin)?`
- **Clinical / Verbal Autopsy Rationale:** Ungrammatical yes/no question ending '-தா' combined with wh-duration 'எவ்வளவு காலம் மஞ்சள் நிறமாக மாறியதா?' and drops 'கண்கள்' / 'மஞ்சள் நிறம் இருந்தது'. (BT note: Ungrammatical yes/no suffix -தா with wh-word எவ்வளவு காலம் (மாறியதா instead of மாறியிருந்தது) and omits 'eyes/yellow discoloration'.) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H167. `question / Id10266_units / hint`
- **Item:** `question / Id10266_units / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the yellow discoloration last for less than 3 weeks (interviewer to enter 20 days), or for at least 3 weeks (interviewer to enter 22 days)?  Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: மஞ்சள் நிறமாற்றம் 3 வாரங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 20 நாட்களுக்குள் உள்ளிட வேண்டும்), அல்லது குறைந்தது 3 வாரங்களுக்கு (நேர்காணல் செய்பவர் 22 நாட்களுக்குள் உள்ளிட வேண்டும்)? 1 யூனிட்டை மட்டும் உள்ளிடவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவானது அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the yellow discoloration last less than 3 weeks (interviewer must enter within 20 days), or for at least 3 weeks (interviewer must enter within 22 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: மஞ்சள் நிறமாற்றம் 3 வாரங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 20 நாட்கள் என உள்ளிடவும்), அல்லது குறைந்தது 3 வாரங்கள் நீடித்ததா (நேர்காணல் செய்பவர் 22 நாட்கள் என உள்ளிடவும்)? 1 அலகை மட்டும் தேர்ந்தெடுக்கவும்: 0-30 நாட்கள் அல்லது 1-60 மாதங்கள். 1 நாளுக்குக் குறைவு அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the yellow discolouration last less than 3 weeks (interviewer enter 20 days), or at least 3 weeks (interviewer enter 22 days)? Select 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X days' as 'within X days'. (BT note: Mistranslates 'enter 20 / 22 days' as '20 / 22 நாட்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 20 / 22 days').) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H168. `question / Id10266_a / label`
- **Item:** `question / Id10266_a / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10266_a) [Enter how long (s)he had the yellow discoloration in days]:`
- **Previous Text:** `(Id10266_a) [எவ்வளவு காலம் (நாட்களில்) மஞ்சள் நிறமாக மாறியதா என்பதை உள்ளிடவும்]:`
- **Blind Back-Translation (Before):** `(Id10266_a) [Enter whether for how long (in days) it turned yellow]:`
- **Corrected Text:** `(Id10266_a) [அவருக்கு எத்தனை நாட்களாக மஞ்சள் நிறமாற்றம் இருந்தது என்பதை நாட்களில் உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10266_a) [Enter in days for how many days he/she had yellow discolouration]:`
- **Clinical / Verbal Autopsy Rationale:** Ungrammatical 'எவ்வளவு காலம் (நாட்களில்) மஞ்சள் நிறமாக மாறியதா என்பதை உள்ளிடவும்' (mixes 'how long' with '-தா என்பதை' = 'whether it turned'). (BT note: Ungrammatical மாறியதா என்பதை ('whether it turned yellow' combined with 'how long').) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H169. `question / Id10266_b / label`
- **Item:** `question / Id10266_b / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10266_b) [Enter how long (s)he had the yellow discoloration in months]:`
- **Previous Text:** `(Id10266_b) [எவ்வளவு காலம் (மாதங்களில்) மஞ்சள் நிறமாக மாறியதா என்பதை உள்ளிடவும்]:`
- **Blind Back-Translation (Before):** `(Id10266_b) [Enter whether for how long (in months) it turned yellow]:`
- **Corrected Text:** `(Id10266_b) [அவருக்கு எத்தனை மாதங்களாக மஞ்சள் நிறமாற்றம் இருந்தது என்பதை மாதங்களில் உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10266_b) [Enter in months for how many months he/she had yellow discolouration]:`
- **Clinical / Verbal Autopsy Rationale:** Ungrammatical 'எவ்வளவு காலம் (மாதங்களில்) மஞ்சள் நிறமாக மாறியதா என்பதை உள்ளிடவும்' (mixes 'how long' with '-தா என்பதை' = 'whether it turned'). (BT note: Ungrammatical மாறியதா என்பதை.) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H170. `question / Id10266 / label`
- **Item:** `question / Id10266 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10266) For how many days did (s)he have the yellow discoloration?`
- **Previous Text:** `(Id10266) அவருக்கு எத்தனை நாட்கள் மஞ்சள் நிறமாக மாறியதா என்பதை உள்ளிடவும்?`
- **Blind Back-Translation (Before):** `(Id10266) Enter whether for how many days it turned yellow for him/her?`
- **Corrected Text:** `(Id10266) அவருக்கு எத்தனை நாட்களாக மஞ்சள் நிறமாற்றம் இருந்தது?`
- **Verified Back-Translation (After):** `(Id10266) For how many days did he/she have yellow discolouration?`
- **Clinical / Verbal Autopsy Rationale:** Ungrammatical 'அவருக்கு எத்தனை நாட்கள் மஞ்சள் நிறமாக மாறியதா என்பதை உள்ளிடவும்?' on a calculate field. (BT note: Ungrammatical மாறியதா என்பதை உள்ளிடவும்? on calculated/summary field.) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H171. `question / Id10268 / label`
- **Item:** `question / Id10268 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10268)  Did (s)he look pale or have pale palms, eyes or nail beds?`
- **Previous Text:** `(Id10268) அவருக்கு வெளிர் நிறமாகத் தெரிகிறதா அல்லது வெளிர் உள்ளங்கைகள், கண்கள் அல்லது நகப் படுக்கைகள் உள்ளதா?`
- **Blind Back-Translation (Before):** `(Id10268) Does he/she look pale or have pale palms, eyes, or nail beds?`
- **Corrected Text:** `(Id10268) அவர் வெளுத்துக் காணப்பட்டாரா அல்லது அவரது உள்ளங்கைகள், கண்கள் அல்லது நகங்கள் வெளிறி இருந்தனவா?`
- **Verified Back-Translation (After):** `(Id10268) Did he/she look pale or were his/her palms, eyes, or nails pale?`
- **Clinical / Verbal Autopsy Rationale:** Present tense 'வெளிர் நிறமாகத் தெரிகிறதா ... உள்ளதா?' ('Does he/she look pale ... have?') used for a deceased person, plus literal calque 'நகப் படுக்கைகள்'. (BT note: Present tense தெரிகிறதா ... உள்ளதா ('does he/she look ... have') for a deceased person!) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H172. `question / Id10268 / hint`
- **Item:** `question / Id10268 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Long term deficiency of the blood results in a pale, whitish appearance of the lips, tongue, and eye sac. Sometime it is referred to as thinning or lack of blood, or pallor.
~~~
- **Previous Text:**
~~~text
நீண்ட கால இரத்தக் குறைபாட்டினால் உதடுகள், நாக்கு மற்றும் கண் பையில் வெளிர், வெண்மையான தோற்றத்தை ஏற்படுத்துகிறது. சில சமயங்களில் இது இரத்த மெலிதல் அல்லது இரத்தக் குறைபாடு அல்லது வெளிர் நிறம் என்று குறிப்பிடப்படுகிறது.
~~~
- **Blind Back-Translation (Before):**
~~~text
Due to long-term blood deficiency (anaemia), it causes a pale, whitish appearance in the lips, tongue, and eye sac/pouch. Sometimes this is referred to as thinning of blood, blood deficiency, or pale color.
~~~
- **Corrected Text:**
~~~text
நீண்ட கால இரத்தக் குறைபாட்டினால் (இரத்த சோகையால்) உதடுகள், நாக்கு மற்றும் கண்ணின் உள் இமைப் பகுதி வெளுத்து வெண்மையாகக் காணப்படும். சில சமயங்களில் இது இரத்தம் நீர்த்துப்போதல், இரத்தக் குறைவு அல்லது வெளிறிய நிறம் என்று குறிப்பிடப்படுகிறது.
~~~
- **Verified Back-Translation (After):**
~~~text
Due to chronic blood deficiency (anaemia), the lips, tongue, and inner eyelid area appear pale and whitish. Sometimes this is referred to as thinning of the blood, lack of blood, or paleness.
~~~
- **Clinical / Verbal Autopsy Rationale:** Ungrammatical 'இரத்தக் குறைபாட்டினால் ... ஏற்படுத்துகிறது' and unnatural literal calque 'கண் பையில்' ('eye bag/pouch') for inner lower eyelid ('கண்ணின் உள் இமைப் பகுதியில்'). (BT note: Translates conjunctiva / inner lower eyelid literally as 'கண் பையில்' ('in the eye bag/sac'), and minor grammar mismatch ('இரத்தக் குறைபாட்டினால் ... ஏற்படுத்துகிறது' mixes instrumental cause with transitive verb).) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H173. `question / Id10271 / label`
- **Item:** `question / Id10271 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10271) Was the baby able to suckle or bottle-feed within the first 24 hours after birth?`
- **Previous Text:** `(Id10271) பிறந்த முதல் 24 மணி நேரத்திற்குள் குழந்தையால் பாலூட்டவோ அல்லது புட்டிப்பால் கொடுக்கவோ முடிந்ததா?`
- **Blind Back-Translation (Before):** `(Id10271) Within the first 24 hours of birth, was the baby able to breastfeed/lactate [nurse a baby] or give bottle-milk?`
- **Corrected Text:** `(Id10271) பிறந்த முதல் 24 மணி நேரத்திற்குள் குழந்தையால் தாய்ப்பால் குடிக்கவோ அல்லது புட்டிப்பால் குடிக்கவோ முடிந்ததா?`
- **Verified Back-Translation (After):** `(Id10271) Within the first 24 hours of birth, was the baby able to suckle breastmilk or drink bottle milk?`
- **Clinical / Verbal Autopsy Rationale:** Inverted verb agent: 'பாலூட்டவோ' means mother breastfeeding/lactating, not baby suckling. VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H174. `question / Id10272 / label`
- **Item:** `question / Id10272 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10272) Did the baby ever suckle in a normal way?`
- **Previous Text:** `(Id10272) குழந்தை எப்போதாவது சாதாரணமாகப் பாலூட்டியதா?`
- **Blind Back-Translation (Before):** `(Id10272) Did the baby ever breastfeed/lactate [feed milk to someone] normally?`
- **Corrected Text:** `(Id10272) குழந்தை எப்போதாவது சாதாரணமாகத் தாய்ப்பால் குடித்ததா?`
- **Verified Back-Translation (After):** `(Id10272) Did the baby ever suckle breastmilk normally?`
- **Clinical / Verbal Autopsy Rationale:** Inverted verb agent: 'பாலூட்டியதா' means 'did the baby breastfeed someone?'. (BT note: CRITICAL inverted verb agency: குழந்தை ... பாலூட்டியதா means 'did the baby nurse/feed milk [to someone]' instead of 'did the baby suckle/feed normally' (தாய்ப்பால் குடித்ததா)!) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H175. `question / Id10273 / label`
- **Item:** `question / Id10273 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10273) Did the baby stop suckling?`
- **Previous Text:** `(Id10273) குழந்தை பாலூட்டுவதை நிறுத்தியதா?`
- **Blind Back-Translation (Before):** `(Id10273) Did the baby stop breastfeeding/lactating [nursing someone]?`
- **Corrected Text:** `(Id10273) குழந்தை தாய்ப்பால் குடிப்பதை நிறுத்தியதா?`
- **Verified Back-Translation (After):** `(Id10273) Did the baby stop suckling breastmilk?`
- **Clinical / Verbal Autopsy Rationale:** Inverted verb agent: 'பாலூட்டுவதை' means lactating/nursing someone. (BT note: CRITICAL inverted verb agency: குழந்தை பாலூட்டுவதை நிறுத்தியதா means 'did the baby stop lactating/feeding milk' instead of 'stop suckling' (பால் குடிப்பதை நிறுத்தியதா)!) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H176. `question / Id10274_a / label`
- **Item:** `question / Id10274_a / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10274_a) How many days after birth did the baby stop suckling?`
- **Previous Text:** `(Id10274_a) பிறந்து எத்தனை நாட்களுக்குப் பிறகு குழந்தை பாலூட்டுவதை நிறுத்தியது?`
- **Blind Back-Translation (Before):** `(Id10274_a) How many days after birth did the baby stop breastfeeding/lactating [nursing someone]?`
- **Corrected Text:** `(Id10274_a) பிறந்து எத்தனை நாட்களுக்குப் பிறகு குழந்தை தாய்ப்பால் குடிப்பதை நிறுத்தியது?`
- **Verified Back-Translation (After):** `(Id10274_a) How many days after birth did the baby stop suckling breastmilk?`
- **Clinical / Verbal Autopsy Rationale:** Inverted verb agent: 'பாலூட்டுவதை' -> 'தாய்ப்பால் குடிப்பதை'. (BT note: CRITICAL inverted verb agency: குழந்தை பாலூட்டுவதை நிறுத்தியது ('baby stopped nursing/feeding milk' instead of suckling)!) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H177. `question / Id10274_a / hint`
- **Item:** `question / Id10274_a / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the baby stop suckling within the first day of life (interviewer to enter 0 days), or at least by the second day of life (interviewer to enter 3 days)?
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: குழந்தை பிறந்த முதல் நாளுக்குள் (நேர்காணல் செய்பவர் 0 நாட்களுக்குள்) அல்லது குறைந்தபட்சம் வாழ்க்கையின் இரண்டாவது நாளுக்குள் (நேர்காணல் செய்பவர் 3 நாட்களுக்குள்) பால் குடிப்பதை நிறுத்திவிட்டதா?
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the baby stop drinking milk within the first day of birth (interviewer within 0 days) or within at least the second day of life (interviewer within 3 days)?
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: குழந்தை பிறந்த முதல் நாளுக்குள் (நேர்காணல் செய்பவர் 0 நாட்கள் என உள்ளிடவும்), அல்லது இரண்டாவது நாள் அல்லது அதற்குப் பிறகு (நேர்காணல் செய்பவர் 3 நாட்கள் என உள்ளிடவும்) தாய்ப்பால் குடிப்பதை நிறுத்தியதா?
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the baby stop suckling breastmilk within the first day of birth (interviewer enter 0 days), or on the second day or later (interviewer enter 3 days)?
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter 0/3 days' as '0/3 நாட்களுக்குள்' (dropped verb). VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H178. `question / Id10274_units / label`
- **Item:** `question / Id10274_units / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10274_units) How long after birth did the baby stop suckling?`
- **Previous Text:** `(Id10274_units) பிறந்து எவ்வளவு காலத்திற்குப் பிறகு குழந்தை பாலூட்டுவதை நிறுத்தியது?`
- **Blind Back-Translation (Before):** `(Id10274_units) How long after birth did the baby stop breastfeeding/lactating [nursing someone]?`
- **Corrected Text:** `(Id10274_units) பிறந்து எவ்வளவு காலத்திற்குப் பிறகு குழந்தை தாய்ப்பால் குடிப்பதை நிறுத்தியது?`
- **Verified Back-Translation (After):** `(Id10274_units) How long after birth did the baby stop suckling breastmilk?`
- **Clinical / Verbal Autopsy Rationale:** Inverted verb agent: 'பாலூட்டுவதை' -> 'தாய்ப்பால் குடிப்பதை'. (BT note: CRITICAL inverted verb agency: குழந்தை பாலூட்டுவதை நிறுத்தியது!) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H179. `question / Id10274_units / hint`
- **Item:** `question / Id10274_units / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the baby stop suckling within the first day of life (interview to enter 0 days), or at least by the second day of life (interviewer to enter 3 days)? Enter 1 unit only: 0-30 days or 1-11 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: குழந்தை பிறந்த முதல் நாளுக்குள் (நேர்காணல் 0 நாட்கள் என உள்ளிடவும்), அல்லது குறைந்தபட்சம் வாழ்க்கையின் இரண்டாவது நாளுக்குள் (நேர்காணல் 3 நாட்கள் என உள்ளிடவும்) பாலூட்டுவதை நிறுத்தியதா? 1 யூனிட்டை மட்டும் உள்ளிடவும்: 0-30 நாட்கள் அல்லது 1-11 மாதங்கள். 1 நாளுக்குக் குறைவானது அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the baby stop breastfeeding [literally: lactating/nursing someone else] within the first day of birth (interview enter as 0 days), or within at least the second day of life (interview enter as 3 days)? Enter 1 unit only: 0-30 days or 1-11 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: குழந்தை பிறந்த முதல் நாளுக்குள் (நேர்காணல் செய்பவர் 0 நாட்கள் என உள்ளிடவும்), அல்லது இரண்டாவது நாள் அல்லது அதற்குப் பிறகு (நேர்காணல் செய்பவர் 3 நாட்கள் என உள்ளிடவும்) தாய்ப்பால் குடிப்பதை நிறுத்தியதா? 1 அலகை மட்டும் தேர்ந்தெடுக்கவும்: 0-30 நாட்கள் அல்லது 1-11 மாதங்கள். 1 நாளுக்குக் குறைவாக அல்லது 24 மணிநேரம் = 0 நாட்கள்; 1 வாரம் = 7 நாட்கள்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the baby stop suckling breastmilk within the first day of birth (interviewer enter 0 days), or on the second day or later (interviewer enter 3 days)? Select 1 unit only: 0-30 days or 1-11 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
~~~
- **Clinical / Verbal Autopsy Rationale:** Inverted verb 'பாலூட்டுவதை' and 'நேர்காணல்' for 'interviewer'. VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H180. `question / Id10274_b / label`
- **Item:** `question / Id10274_b / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10274_b) [Enter how long after birth  the baby stopped suckling in days]:`
- **Previous Text:** `(Id10274_b) [குழந்தை பிறந்து எவ்வளவு நாட்களுக்குப் பிறகு பாலூட்டுவதை நிறுத்தியது என்பதை உள்ளிடவும்]:`
- **Blind Back-Translation (Before):** `(Id10274_b) [Enter how many days after birth the baby stopped breastfeeding/lactating (nursing someone)]:`
- **Corrected Text:** `(Id10274_b) [குழந்தை பிறந்து எத்தனை நாட்களுக்குப் பிறகு தாய்ப்பால் குடிப்பதை நிறுத்தியது என்பதை உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10274_b) [Enter how many days after birth the baby stopped suckling breastmilk]:`
- **Clinical / Verbal Autopsy Rationale:** Inverted verb agent: 'பாலூட்டுவதை' -> 'தாய்ப்பால் குடிப்பதை'. (BT note: CRITICAL inverted verb agency: பாலூட்டுவதை நிறுத்தியது!) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H181. `question / Id10274_c / label`
- **Item:** `question / Id10274_c / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10274_c) [Enter how long after birth  the baby stopped suckling in months]:`
- **Previous Text:** `(Id10274_c) [குழந்தை பிறந்து எவ்வளவு மாதங்களுக்குப் பிறகு பாலூட்டுவதை நிறுத்தியது என்பதை உள்ளிடவும்]:`
- **Blind Back-Translation (Before):** `(Id10274_c) [Enter how many months after birth the baby stopped breastfeeding/lactating (nursing someone)]:`
- **Corrected Text:** `(Id10274_c) [குழந்தை பிறந்து எத்தனை மாதங்களுக்குப் பிறகு தாய்ப்பால் குடிப்பதை நிறுத்தியது என்பதை உள்ளிடவும்]:`
- **Verified Back-Translation (After):** `(Id10274_c) [Enter how many months after birth the baby stopped suckling breastmilk]:`
- **Clinical / Verbal Autopsy Rationale:** Inverted verb agent: 'பாலூட்டுவதை' -> 'தாய்ப்பால் குடிப்பதை'. (BT note: CRITICAL inverted verb agency: பாலூட்டுவதை நிறுத்தியது!) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H182. `question / Id10274 / label`
- **Item:** `question / Id10274 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10274) How many days after birth did the baby stop suckling?`
- **Previous Text:** `(Id10274) பிறந்து எத்தனை நாட்களுக்குப் பிறகு பாலூட்டுவதை நிறுத்தியது?`
- **Blind Back-Translation (Before):** `(Id10274) How many days after birth did it stop breastfeeding/lactating [nursing someone]?`
- **Corrected Text:** `(Id10274) பிறந்து எத்தனை நாட்களுக்குப் பிறகு குழந்தை தாய்ப்பால் குடிப்பதை நிறுத்தியது?`
- **Verified Back-Translation (After):** `(Id10274) How many days after birth did the baby stop suckling breastmilk?`
- **Clinical / Verbal Autopsy Rationale:** Inverted verb agent: 'பாலூட்டுவதை' -> 'தாய்ப்பால் குடிப்பதை'. (BT note: CRITICAL inverted verb agency: பாலூட்டுவதை நிறுத்தியது!) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H183. `question / Id10278 / label`
- **Item:** `question / Id10278 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10278) Did the baby have a bulging or raised fontanelle?`
- **Previous Text:** `(Id10278) குழந்தைக்கு உச்சந்தலை வீங்கி இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10278) Was the crown/top of the baby's head swollen?`
- **Corrected Text:** `(Id10278) குழந்தையின் உச்சிக்குழி (குழந்தையின் தலையில் உள்ள மென்மையான பகுதி) உப்பி / மேலே எழும்பி இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10278) Was the baby's fontanelle (the soft spot on the baby's head) bulging / raised?`
- **Clinical / Verbal Autopsy Rationale:** Used 'உச்சந்தலை' (scalp/crown) instead of standard Tamil 'உச்சிக்குழி' (fontanelle). (BT note: உச்சந்தலை வீங்கி = swollen crown/scalp (for bulging fontanelle).) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H184. `question / Id10279 / label`
- **Item:** `question / Id10279 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10279) Did the baby have a sunken fontanelle?`
- **Previous Text:** `(Id10279) குழந்தைக்கு மூழ்கிய ஃபோன்டானெல் இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10279) Did the baby have a drowned/sunken fontanelle?`
- **Corrected Text:** `(Id10279) குழந்தையின் உச்சிக்குழி (குழந்தையின் தலையில் உள்ள மென்மையான பகுதி) உள்வாங்கி / குழிந்து இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10279) Was the baby's fontanelle (the soft spot on the baby's head) sunken / depressed?`
- **Clinical / Verbal Autopsy Rationale:** Translated 'sunken fontanelle' as 'மூழ்கிய ஃபோன்டானெல்' (drowned 'fontanelle'), unintelligible to mothers. (BT note: மூழ்கிய ஃபோன்டானெல் uses literal 'drowned/submerged' (மூழ்கிய) + raw English transliteration 'ஃபோன்டானெல்' with no village Tamil explanation (உச்சிக்குழி உள்ளே குழிந்திருந்ததா)!) VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H185. `question / Id10281 / label`
- **Item:** `question / Id10281 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10281) Did the baby become unresponsive or unconscious?`
- **Previous Text:** `(Id10281) குழந்தை பதிலளிக்காமல் போனதா அல்லது மயக்கமடைந்ததா?`
- **Blind Back-Translation (Before):** `(Id10281) Did the baby stop answering/replying or become unconscious?`
- **Corrected Text:** `(Id10281) குழந்தை உணர்வின்றி (அசைவின்றி) அல்லது மயக்க நிலைக்குச் சென்றதா?`
- **Verified Back-Translation (After):** `(Id10281) Did the baby become unresponsive (motionless) or unconscious?`
- **Clinical / Verbal Autopsy Rationale:** Homonym trap: translated baby becoming physically 'unresponsive' as 'பதிலளிக்காமல் போனதா' ('stopped replying/answering verbally') instead of 'அசைவின்றி / உணர்வின்றிப் போனதா'! (BT note: பதிலளிக்காமல் literally means 'not replying/answering verbally' (from 'unresponsive') rather than physically unresponsive (அசைவின்றி / உணர்வின்றி)!) VA impact: Restores exact clinical symptom/anatomical meaning so lay respondents report accurate clinical signs for physician/algorithmic COD coding.

### H186. `question / Id10282 / label`
- **Item:** `question / Id10282 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id0282) Did the baby become unresponsive or unconscious within 24 hours after birth?`
- **Previous Text:** `(Id0282) பிறந்து 24 மணி நேரத்திற்குள் குழந்தை பதிலளிக்காமல் போனதா அல்லது மயக்கமடைந்ததா?`
- **Blind Back-Translation (Before):** `(Id0282) Within 24 hours of birth, did the baby stop answering/replying or become unconscious?`
- **Corrected Text:** `(Id0282) பிறந்து 24 மணி நேரத்திற்குள் குழந்தை உணர்வின்றி (அசைவின்றி) அல்லது மயக்க நிலைக்குச் சென்றதா?`
- **Verified Back-Translation (After):** `(Id0282) Within 24 hours of birth, did the baby become unresponsive (motionless) or unconscious?`
- **Clinical / Verbal Autopsy Rationale:** Homonym trap: translated newborn becoming 'unresponsive' within 24h of birth as 'பதிலளிக்காமல் போனதா' ('stopped replying verbally') instead of 'உணர்வின்றி / அசைவின்றிப் போனதா'. (BT note: Corrupted ID code '(Id0282)' (missing '1', should be '(Id10282)') and பதிலளிக்காமல் ('not replying verbally').) VA impact: Restores exact clinical symptom/anatomical meaning so lay respondents report accurate clinical signs for physician/algorithmic COD coding.

### H187. `question / Id10283 / label`
- **Item:** `question / Id10283 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10283) Did the baby become unresponsive or unconscious more than 24 hours after birth?`
- **Previous Text:** `(Id10283) பிறந்து 24 மணி நேரத்திற்கும் மேலாக குழந்தை பதிலளிக்காமல் போனதா அல்லது மயக்கமடைந்ததா?`
- **Blind Back-Translation (Before):** `(Id10283) More than 24 hours after birth, did the baby stop answering/replying or become unconscious?`
- **Corrected Text:** `(Id10283) பிறந்து 24 மணி நேரத்திற்குப் பிறகு குழந்தை உணர்வின்றி (அசைவின்றி) அல்லது மயக்க நிலைக்குச் சென்றதா?`
- **Verified Back-Translation (After):** `(Id10283) More than 24 hours after birth, did the baby become unresponsive (motionless) or unconscious?`
- **Clinical / Verbal Autopsy Rationale:** Homonym trap: translated baby becoming 'unresponsive' >24h after birth as 'பதிலளிக்காமல் போனதா' ('stopped replying verbally') instead of 'உணர்வின்றி / அசைவின்றிப் போனதா'. (BT note: பதிலளிக்காமல் ('not replying verbally').) VA impact: Restores exact clinical symptom/anatomical meaning so lay respondents report accurate clinical signs for physician/algorithmic COD coding.

### H188. `question / Id10286 / label`
- **Item:** `question / Id10286 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10286) Did the baby become lethargic after a period of normal activity?`
- **Previous Text:** `(Id10286) சாதாரண செயல்பாட்டின் காலத்திற்குப் பிறகு குழந்தை சோம்பலாகிவிட்டதா?`
- **Blind Back-Translation (Before):** `(Id10286) After a period of normal activity, did the baby become lazy/lethargic?`
- **Corrected Text:** `(Id10286) சிறிது காலம் சுறுசுறுப்பாக இருந்த பிறகு, குழந்தை சோர்வாகி / மந்தமாகிவிட்டதா?`
- **Verified Back-Translation (After):** `(Id10286) After being active for some time, did the baby become lethargic / sluggish?`
- **Clinical / Verbal Autopsy Rationale:** Pejorative/inaccurate term: translated 'lethargic' in a sick baby as 'சோம்பலாகிவிட்டதா?' ('became lazy') instead of clinical lethargy/listlessness ('மந்தமாக / சோர்வாக ஆகிவிட்டதா?'). (BT note: சோம்பலாகிவிட்டதா ('became lazy/sluggish').) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H189. `question / Id10288 / label`
- **Item:** `question / Id10288 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10288) Did the baby have skin ulcer(s) or sore(s)?`
- **Previous Text:** `(Id10288) குழந்தைக்கு தோல் புண்(கள்) அல்லது புண்(கள்) இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10288) Did the baby have skin sore(s) or sore(s)?`
- **Corrected Text:** `(Id10288) குழந்தைக்குத் தோலில் புண்கள் அல்லது கொப்புளங்கள் இருந்தனவா?`
- **Verified Back-Translation (After):** `(Id10288) Did the baby have sores or blisters on the skin?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'புண்(கள்) அல்லது புண்(கள்)'. (BT note: Repeats புண்(கள்) அல்லது புண்(கள்) ('sore(s) or sore(s)') and leaks parenthetical '(கள்)' twice!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H190. `question / Id10485 / label`
- **Item:** `question / Id10485 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10485) Did s(h)e suffer from extreme fatigue?`
- **Previous Text:** `(Id10485) அவர் மிகுந்த சோர்வால் பாதிக்கப்பட்ட்ருந்தாரா?`
- **Blind Back-Translation (Before):** `(Id10485) Was he/she affected by extreme fatigue?`
- **Corrected Text:** `(Id10485) அவர் மிகுந்த உடல் சோர்வால் பாதிக்கப்பட்டிருந்தாரா?`
- **Verified Back-Translation (After):** `(Id10485) Did he/she suffer from extreme physical fatigue?`
- **Clinical / Verbal Autopsy Rationale:** Spelling error 'பாதிக்கப்பட்ட்ருந்தாரா' (malformed cluster ட்ரு instead of 'பாதிக்கப்பட்டிருந்தாரா'). (BT note: Spelling error பாதிக்கப்பட்ட்ருந்தாரா (missing இ in பாதிக்கப்பட்டிருந்தாரா).) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H191. `question / Id10486 / label`
- **Item:** `question / Id10486 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10486) Did (s)he experience a new loss, change or decreased sense of smell or taste?`
- **Previous Text:** `(Id10486) அவர் வாசனை அல்லது சுவை உணர்வில் புதிய இழப்பு, மாற்றம் அல்லது குறைவு ஏற்பட்டதா?`
- **Blind Back-Translation (Before):** `(Id10486) Did he/she experience a new loss, change, or decrease in sense of smell or taste?`
- **Corrected Text:** `(Id10486) அவருக்கு வாசனை அல்லது சுவை உணர்வில் புதிதாக இழப்பு, மாற்றம் அல்லது குறைவு ஏற்பட்டதா?`
- **Verified Back-Translation (After):** `(Id10486) Did he/she experience a new loss, change, or decrease in the sense of smell or taste?`
- **Clinical / Verbal Autopsy Rationale:** Case error 'அவர் ... புதிய இழப்பு, மாற்றம் அல்லது குறைவு ஏற்பட்டதா?' (nominative 'அவர்' instead of dative 'அவருக்கு'). (BT note: Case mismatch: அவர் ... ஏற்பட்டதா (should be அவருக்கு).) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H192. `question / Id10294 / label`
- **Item:** `question / Id10294 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10294) Did she have any lump(s) and/or ulcer(s) in the breast?`
- **Previous Text:** `(Id10294) அவளுக்கு மார்பகத்தில் கட்டி(கள்) மற்றும்/அல்லது புண்(கள்) இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10294) Did she have lump(s) and/or sore(s) in the breast?`
- **Corrected Text:** `(Id10294) அவருக்கு மார்பகத்தில் கட்டி மற்றும்/அல்லது புண் ஏதேனும் இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10294) Did she have any lump and/or ulcer in the breast?`
- **Clinical / Verbal Autopsy Rationale:** Leaked parenthetical plural calque '(கள்)' twice: 'கட்டி(கள்) மற்றும்/அல்லது புண்(கள்)'. (BT note: Leaks parenthetical '(கள்)' twice (கட்டி(கள்), புண்(கள்)) and non-honorific அவளுக்கு.) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H193. `question / Id10296 / label`
- **Item:** `question / Id10296 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10296) Did she ever have a period or menstruate?`
- **Previous Text:** `(Id10296) அவளுக்கு எப்போதாவது மாதவிடாய் ஏற்பட்டதா அல்லது மாதவிடாய் ஏற்பட்டதா?`
- **Blind Back-Translation (Before):** `(Id10296) Did she ever have menstruation or have menstruation?`
- **Corrected Text:** `(Id10296) அவருக்கு எப்போதாவது மாதவிடாய் (வீட்டுவிலக்கு) ஏற்பட்டிருக்கிறதா?`
- **Verified Back-Translation (After):** `(Id10296) Did she ever have menstrual periods?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'மாதவிடாய் ஏற்பட்டதா அல்லது மாதவிடாய் ஏற்பட்டதா?'. (BT note: மாதவிடாய் ஏற்பட்டதா அல்லது மாதவிடாய் ஏற்பட்டதா repeats the exact same phrase twice ('have a period or menstruate')!) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H194. `question / Id10299 / label`
- **Item:** `question / Id10299 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10299) Did her menstrual period stop naturally because of menopause?`
- **Previous Text:** `(Id10299) மாதவிடாய் நின்றதால் அவளுடைய மாதவிடாய் இயற்கையாகவே நின்றதா?`
- **Blind Back-Translation (Before):** `(Id10299) Did her menstruation stop naturally because menstruation stopped [menopause]?`
- **Corrected Text:** `(Id10299) வயது முதிர்வால் (மாதவிடாய் நிற்கும் பருவம் அடைந்ததால்) அவரது மாதவிடாய் இயற்கையாகவே நின்றதா?`
- **Verified Back-Translation (After):** `(Id10299) Did her menstrual periods stop naturally due to older age (reaching menopause)?`
- **Clinical / Verbal Autopsy Rationale:** Tautological phrasing 'மாதவிடாய் நின்றதால் அவளுடைய மாதவிடாய் இயற்கையாகவே நின்றதா?' ('because menstruation stopped, did her menstruation stop naturally?') instead of 'வயது முதிர்வால் (மெனோபாஸ் காரணமாக) இயற்கையாகவே மாதவிடாய் நின்றதா?'. (BT note: மாதவிடாய் நின்றதால் அவளுடைய மாதவிடாய் இயற்கையாகவே நின்றதா ('because menstruation stopped, did her menstruation stop naturally' — tautological translation of menopause).) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H195. `question / Id10303 / hint`
- **Item:** `question / Id10303 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Was the period overdue for less than 4 weeks (interviewer to enter 3 weeks) or for at least 4 weeks (interviewer to enter 5 weeks)?. Less than 1 week=0. 7 days=1 week. Enter "99" for "don't know." Enter "88" for "refuse."
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: 4 வாரங்களுக்கும் குறைவாக (நேர்காணல் செய்பவர் 3 வாரங்களுக்குள் உள்ளிட வேண்டும்) அல்லது குறைந்தது 4 வாரங்களுக்கு (நேர்காணல் செய்பவர் 5 வாரங்களுக்குள் உள்ளிட வேண்டும்) மாதவிடாய்  தாமதமாகிவிட்டதா?. 1 வாரத்திற்கும் குறைவாக = 0. 7 நாட்கள் = 1 வாரம். "தெரியாது" என்பதற்கு "99" என உள்ளிடவும். "மறு" என்பதற்கு "88" என உள்ளிடவும்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Was menstruation delayed for less than 4 weeks (interviewer must enter within 3 weeks) or for at least 4 weeks (interviewer must enter within 5 weeks)?. Less than 1 week = 0. 7 days = 1 week. For "Don't know", enter "99". For "Refuse" [imperative verb root 'மறு'], enter "88".
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேட்கவும்: மாதவிடாய் 4 வாரங்களுக்கும் குறைவாகத் தள்ளிப்போயிருந்ததா (நேர்காணல் செய்பவர் 3 வாரங்கள் என உள்ளிடவும்) அல்லது குறைந்தது 4 வாரங்கள் தள்ளிப்போயிருந்ததா (நேர்காணல் செய்பவர் 5 வாரங்கள் என உள்ளிடவும்)? 1 வாரத்திற்கும் குறைவு = 0. 7 நாட்கள் = 1 வாரம். "தெரியாது" என்பதற்கு "99" எனவும், "பதிலளிக்க மறுப்பு" என்பதற்கு "88" எனவும் உள்ளிடவும்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Was her period overdue by less than 4 weeks (interviewer enter 3 weeks) or overdue by at least 4 weeks (interviewer enter 5 weeks)? Less than 1 week = 0. 7 days = 1 week. Enter '99' for 'Don't know' and '88' for 'Refused to answer'.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter X weeks' as 'within X weeks' and bare '"மறு"' for 'refuse'. (BT note: Mistranslates 'enter 3 / 5 weeks' as '3 / 5 வாரங்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 3 / 5 weeks'); uses bare imperative root '"மறு"' ('refuse!') instead of 'மறுக்கப்பட்டது' ('refused').) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H196. `question / Id10305 / hint`
- **Item:** `question / Id10305 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
A "Yes" response to this question means a foetus or baby remained in the mother's body after she died. If she was already in labour or actively aborting  - please answer "NO" to Id10305.
~~~
- **Previous Text:**
~~~text
இந்தக் கேள்விக்கு "ஆம்" என்ற பதில் இருப்பின் தாயின் இறந்த பிறகும் கரு அல்லது குழந்தை தாயின் உடலில் இருந்தது என்று பொருள். அவளுக்கு ஏற்கனவே பிரசவ வலி இருந்தாலோ அல்லது கருக்கலைவ் நிகழ்ந்து கொண்டிருந்தாலோ - தயவுசெய்து Id10305 க்கு "இல்லை" என்று பதிலளிக்கவும்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the answer to this question is "Yes", it means that even after the mother's died, the fetus or baby remained inside the mother's body. If she already had labor pain or if abortion [spelled "கருக்கலைவ்" typo] was taking place - please answer "No" to Id10305.
~~~
- **Corrected Text:**
~~~text
இந்தக் கேள்விக்கு "ஆம்" என்று பதிலளித்தால், தாய் இறந்த பிறகும் கரு அல்லது குழந்தை தாயின் வயிற்றுக்குள்ளேயே இருந்தது என்று பொருள். அவருக்கு ஏற்கனவே பிரசவ வலி தொடங்கியிருந்தாலோ அல்லது கருக்கலைப்பு நிகழ்ந்து கொண்டிருந்தாலோ - தயவுசெய்து Id10305-க்கு "இல்லை" என்று பதிலளிக்கவும்.
~~~
- **Verified Back-Translation (After):**
~~~text
Answering 'Yes' to this question means that the fetus or baby remained inside the mother's womb even after the mother died. If she had already gone into labour or was having an abortion/miscarriage - please answer 'No' to Id10305.
~~~
- **Clinical / Verbal Autopsy Rationale:** Corrupted word/typo 'கருக்கலைவ்' (for 'கருக்கலைப்பு') and ungrammatical 'தாயின் இறந்த பிறகும்' ('after the mother's died'). (BT note: Spelling error 'கருக்கலைவ்' (for 'கருக்கலைப்பு' = abortion/miscarriage) and ungrammatical 'தாயின் இறந்த பிறகும்' ('after the mother's died').) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H197. `question / Id10312 / label`
- **Item:** `question / Id10312 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10312) Did she die during labour or delivery?`
- **Previous Text:** `(Id10312) அவள் பிரசவத்தின்போது அல்லது பிரசவத்தின்போது இறந்தாளா?`
- **Blind Back-Translation (Before):** `(Id10312) Did she die during delivery/childbirth or during delivery/childbirth?`
- **Corrected Text:** `(Id10312) பிரசவ வலியின்போதோ அல்லது பிரசவத்தின்போதோ அவர் இறந்தாரா?`
- **Verified Back-Translation (After):** `(Id10312) Did she die during labour pain or delivery?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'பிரசவத்தின்போது அல்லது பிரசவத்தின்போது' ('during delivery or during delivery'). (BT note: பிரசவத்தின்போது அல்லது பிரசவத்தின்போது repeats the exact same word twice (translating 'labour or delivery')! Also non-honorific இறந்தாளா.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H198. `question / Id10309 / hint`
- **Item:** `question / Id10309 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Was she pregnant for less than 6 months (interviewer to enter 5 months) or for more than 6 months (interviewer to enter 7 months)?.  For don't know, enter "99." For refused, enter "88."
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: அவள் 6 மாதங்களுக்கும் குறைவாக கர்ப்பமாக இருந்தாளா (நேர்காணல் செய்பவர் 5 மாதங்களுக்குள் நுழைய வேண்டும்) அல்லது 6 மாதங்களுக்கு மேல் கர்ப்பமாக இருந்தாளா (நேர்காணல் செய்பவர் 7 மாதங்களுக்குள் நுழைய வேண்டும்)?. தெரியவில்லை என்றால், "99" என உள்ளிடவும். மறுக்கப்பட்டிருந்தால், "88" என உள்ளிடவும்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Was she pregnant for less than 6 months (interviewer must step inside/enter physically within 5 months) or was she pregnant for more than 6 months (interviewer must step inside/enter physically within 7 months)?. If unknown, enter "99". If refused, enter "88".
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: அவர் 6 மாதங்களுக்கும் குறைவாகக் கர்ப்பமாக இருந்தாரா (நேர்காணல் செய்பவர் 5 மாதங்கள் என உள்ளிடவும்) அல்லது 6 மாதங்களுக்கு மேல் கர்ப்பமாக இருந்தாரா (நேர்காணல் செய்பவர் 7 மாதங்கள் என உள்ளிடவும்)? தெரியாது என்றால் "99" எனவும், பதிலளிக்க மறுத்தால் "88" எனவும் உள்ளிடவும்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Was she pregnant for less than 6 months (interviewer enter 5 months) or pregnant for more than 6 months (interviewer enter 7 months)? Enter '99' if don't know and '88' if refused to answer.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter 5/7 months' as '5/7 மாதங்களுக்குள் நுழைய வேண்டும்' ('must physically enter inside within 5/7 months'). (BT note: Mistranslates 'enter 5 / 7 months' as '5 / 7 மாதங்களுக்குள் நுழைய வேண்டும்' ('must physically step inside within 5 / 7 months' using 'நுழைய'). Also says '< 6 months' vs '> 6 months', omitting exact 6 months.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H199. `question / Id10317 / label`
- **Item:** `question / Id10317 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10317) How many babies was she pregnant with?`
- **Previous Text:** `(Id10317) அவள் எத்தனை குழந்தைகளைப் பெற்றாள்?`
- **Blind Back-Translation (Before):** `(Id10317) How many babies did she give birth to?`
- **Corrected Text:** `(Id10317) அவள் எத்தனை குழந்தைகளுடன் கர்ப்பமாக இருந்தாள்? (வயிற்றில் எத்தனை குழந்தைகள் இருந்தன?)`
- **Verified Back-Translation (After):** `(Id10317) With how many babies was she pregnant? (How many babies were in the womb?)`
- **Clinical / Verbal Autopsy Rationale:** Translated 'How many babies was she pregnant with?' as 'How many children did she give birth to?' (asked even when she died undelivered). VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H200. `choice / select_533/singleton / label`
- **Item:** `choice / select_533/singleton / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `singleton`
- **Previous Text:** `ஒற்றையர்`
- **Blind Back-Translation (Before):** `Singles (unmarried people / singles tennis)`
- **Corrected Text:** `ஒரு குழந்தை`
- **Verified Back-Translation (After):** `Single baby (singleton)`
- **Clinical / Verbal Autopsy Rationale:** Translated 'singleton' (single fetus) as 'ஒற்றையர்' (bachelors/single people). (BT note: ஒற்றையர் usually means 'unmarried/single persons' or 'singles players' rather than 'a single baby / singleton' (ஒரு குழந்தை)!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H201. `choice / select_533/twins / label`
- **Item:** `choice / select_533/twins / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `twins`
- **Previous Text:** `இரட்டையர்கள்`
- **Blind Back-Translation (Before):** `Twins`
- **Corrected Text:** `இரட்டைக் குழந்தைகள்`
- **Verified Back-Translation (After):** `Twins`
- **Clinical / Verbal Autopsy Rationale:** Align with neonatal birth terminology alongside singleton/triplets. VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H202. `choice / select_533/triplets / label`
- **Item:** `choice / select_533/triplets / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `triplets or more`
- **Previous Text:** `மும்மூர்த்திகள் அல்லது அதற்கு மேற்பட்டவர்கள்`
- **Blind Back-Translation (Before):** `The Hindu Trinity (Trimurti: Brahma, Vishnu, Shiva) or more than that`
- **Corrected Text:** `மூன்று அல்லது அதற்கு மேற்பட்ட குழந்தைகள்`
- **Verified Back-Translation (After):** `Three or more babies (triplets or more)`
- **Clinical / Verbal Autopsy Rationale:** Translated 'triplets or more' as 'மும்மூர்த்திகள் அல்லது அதற்கு மேற்பட்டவர்கள்' (the Hindu Trinity / three deities). (BT note: ABSURD HOMONYM TRAP: மும்மூர்த்திகள் means 'The Three Deities / Hindu Trinity (Trimurti)' or 'Three Great Composers', NOT triplet babies (மூன்று குழந்தைகள்)!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H203. `choice / select_533/ref / label`
- **Item:** `choice / select_533/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்துவிட்டேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்துவிட்டேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H204. `question / Id10329_b / hint`
- **Item:** `question / Id10329_b / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Here the excessive quantity of blood AFTER abortion or misscarriage is what we ask for`
- **Previous Text:** `கருக்கலைப்பு அல்லது கருச்சிதைவுக்குப் பிறகு அதிகப்படியான இரத்தம் வெளியேறுவதையே நாம் இங்கு கேட்கிறோம்.`
- **Blind Back-Translation (Before):** `It is excessive blood coming out after abortion or miscarriage that we are asking about here.`
- **Corrected Text:** `கருக்கலைப்பு அல்லது கருச்சிதைவின் போதோ அல்லது அதற்குப் பிறகோ அதிகப்படியான இரத்தப்போக்கு ஏற்பட்டதா என்பதையே இங்கு கேட்கிறோம்.`
- **Verified Back-Translation (After):** `Here we are asking whether excessive bleeding occurred during or after an abortion or miscarriage.`
- **Clinical / Verbal Autopsy Rationale:** Time-window mismatch with parent question Id10329_b: parent asks 'during or after abortion or miscarriage', while hint omits 'during' ('கருக்கலைப்பு அல்லது கருச்சிதைவின் போதோ அல்லது அதற்குப் பிறகோ'). (BT note: Says only 'கருக்கலைப்பு அல்லது கருச்சிதைவுக்குப் பிறகு' ('after abortion or miscarriage'), omitting 'during' (whereas question context asks 'during or after').) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H205. `question / Id10331 / hint`
- **Item:** `question / Id10331 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Enquire the respondent about his/hers understanding of what is an abnormally positioned baby; if unclear or wrong, explain that it refers to babys' whose first body part exiting the vagina is not the head.
~~~
- **Previous Text:**
~~~text
வழக்கத்திற்கு மாறான நிலையில் இருக்கும் குழந்தை என்றால் என்ன என்பது குறித்து பதிலளித்தவரிடம் அவரது புரிதல் என்ன என்று கேளுங்கள்; தெளிவாகவோ அல்லது தவறாகவோ இருந்தால், அது யோனியிலிருந்து வெளியேறும் முதல் பாகம் தலை இல்லாமல் குழந்தையின் வேறு உடல் பாகம் குறிக்கிறது என்பதை விளக்குங்கள்.
~~~
- **Blind Back-Translation (Before):**
~~~text
Ask the respondent what their understanding is regarding what a baby in an unusual position means; if it is clear or wrong, explain that it refers to another body part of the baby, rather than the head, being the first part coming out of the vagina.
~~~
- **Corrected Text:**
~~~text
குழந்தை வழக்கத்திற்கு மாறான நிலையில் திரும்பி இருப்பது என்றால் என்ன என்பது குறித்துப் பதிலளிப்பவரின் புரிதல் என்ன என்று கேளுங்கள்; அவரது புரிதல் தெளிவாக இல்லாமலோ அல்லது தவறாகவோ இருந்தால், பிறப்புறுப்பு வழியாக முதலில் வெளியே வரும் குழந்தையின் உடல் பகுதி தலையாக இல்லாமல் வேறு உறுப்பாக இருப்பதை இது குறிக்கிறது என்று விளக்குங்கள்.
~~~
- **Verified Back-Translation (After):**
~~~text
Ask what the respondent understands by the baby being turned in an abnormal position; if their understanding is unclear or incorrect, explain that this means the part of the baby's body coming out first through the birth canal is another body part instead of the head.
~~~
- **Clinical / Verbal Autopsy Rationale:** Dropped negation (meaning reversal): says 'தெளிவாகவோ அல்லது தவறாகவோ இருந்தால்' ('if it is CLEAR or wrong, explain...') instead of 'தெளிவாக இல்லாமலோ அல்லது தவறாகவோ இருந்தால்' ('if it is UNCLEAR or wrong')! (BT note: Negation dropped: says 'தெளிவாகவோ அல்லது தவறாகவோ இருந்தால்' ('if it is CLEAR or wrong') instead of 'if it is UNCLEAR or wrong' ('தெளிவாக இல்லாமலோ அல்லது தவறாகவோ இருந்தால்')!) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H206. `question / Id10332 / hint`
- **Item:** `question / Id10332 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Was she in labour for less than 24 hours (interviewer to enter 23 hours), or for more than 24 hours (interviewer to enter 25 hours). Less than 60 minutes = 0 hours. 1 day=24 hours. Enter "99" for "don't know." Enter "88" for "refuse."
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: அவர்க்கு 24 மணி நேரத்திற்கும் குறைவாக பிரசவ வலி இருந்ததா (நேர்காணல் செய்பவர் 23 மணிநேரத்தை உள்ளிட வேண்டும்), அல்லது 24 மணி நேரத்திற்கும் மேலாக (நேர்காணல் செய்பவர் 25 மணிநேரத்தை உள்ளிட வேண்டும்). 60 நிமிடங்களுக்கும் குறைவாக = 0 மணிநேரம். 1 நாள் = 24 மணிநேரம். "தெரியாது" என்பதற்கு "99" என உள்ளிடவும். "மறு" என்பதற்கு "88" என உள்ளிடவும்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did they/he [misspelled "அவர்க்கு" for female] have labor pain for less than 24 hours (interviewer must enter 23 hours), or for more than 24 hours (interviewer must enter 25 hours). Less than 60 minutes = 0 hours. 1 day = 24 hours. For "Don't know", enter "99". For "Refuse" [imperative root 'மறு'], enter "88".
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: அவருக்கு 24 மணி நேரத்திற்கும் குறைவாகப் பிரசவ வலி இருந்ததா (நேர்காணல் செய்பவர் 23 மணிநேரம் என உள்ளிடவும்), அல்லது 24 மணி நேரத்திற்கும் மேலாக இருந்ததா (நேர்காணல் செய்பவர் 25 மணிநேரம் என உள்ளிடவும்)? 60 நிமிடங்களுக்கும் குறைவு = 0 மணிநேரம். 1 நாள் = 24 மணிநேரம். "தெரியாது" என்பதற்கு "99" எனவும், "பதிலளிக்க மறுப்பு" என்பதற்கு "88" எனவும் உள்ளிடவும்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did she have labour pain for less than 24 hours (interviewer enter 23 hours), or for more than 24 hours (interviewer enter 25 hours)? Less than 60 minutes = 0 hours. 1 day = 24 hours. Enter '99' for 'Don't know' and '88' for 'Refused to answer'.
~~~
- **Clinical / Verbal Autopsy Rationale:** Typo 'அவர்க்கு' and bare '"மறு"' for 'refuse'. (BT note: Uses misspelled masculine/honorific pronoun "அவர்க்கு" (instead of "அவளுக்கு" = to her), says "< 24 hours" vs "> 24 hours" (omitting exact 24 hours), and uses bare imperative root '"மறு"' ("refuse!").) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H207. `question / Id10342 / label`
- **Item:** `question / Id10342 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10342) Was the delivery normal vaginal, without forceps or vacuum?`
- **Previous Text:** `(Id10342) ஃபோர்செப்ஸ் அல்லது வாக்கும் டியூப் முறை இல்லாமல், யோனி வழியாக பிரசவம் சாதாரணமாக இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10342) Was the delivery normal through the vagina, without forceps or vacuum tube method?`
- **Corrected Text:** `(Id10342) ஆயுதம் / கருவி (இடுக்கி அல்லது உறிஞ்சு கருவி) உதவி இல்லாமல், பிறப்புறுப்பு வழியாகச் சாதாரண பிரசவம் (சுகப்பிரசவம்) நடந்ததா?`
- **Verified Back-Translation (After):** `(Id10342) Was it a normal vaginal delivery without instrument / tool (forceps or vacuum) assistance?`
- **Clinical / Verbal Autopsy Rationale:** Opaque English transliteration 'ஃபோர்செப்ஸ் அல்லது வாக்கும் டியூப் முறை' without plain Tamil explanation ('ஆயுதம் / கருவி (இடுக்கி அல்லது உறிஞ்சு கருவி) உதவி இல்லாமல் சாதாரண சுகப்பிரசவமாக நடந்ததா?'). (BT note: Transliterated ஃபோர்செப்ஸ் அல்லது வாக்கும் டியூப் without lay explanation (கருவி / உறிஞ்சு குழாய்).) VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H208. `question / Id10343 / label`
- **Item:** `question / Id10343 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10343) Was the delivery vaginal, with forceps or vacuum?`
- **Previous Text:** `(Id10343) ஃபோர்செப்ஸ் அல்லது வாக்கும் டியூப் முறைப்படி பிரசவம் யோனி வழியாக நடந்ததா?`
- **Blind Back-Translation (Before):** `(Id10343) Did the delivery happen through the vagina by forceps or vacuum tube method?`
- **Corrected Text:** `(Id10343) ஆயுதம் / கருவி (இடுக்கி அல்லது உறிஞ்சு கருவி) உதவியுடன் பிறப்புறுப்பு வழியாகப் பிரசவம் நடந்ததா?`
- **Verified Back-Translation (After):** `(Id10343) Was it a vaginal delivery assisted by instruments / tools (forceps or vacuum)?`
- **Clinical / Verbal Autopsy Rationale:** Opaque English transliteration 'ஃபோர்செப்ஸ் அல்லது வாக்கும் டியூப் முறைப்படி' without plain Tamil explanation ('இடுக்கி (ஃபோர்செப்ஸ்) அல்லது உறிஞ்சு கருவி (வேக்யூம்) உதவியுடன் பிறப்புறுப்பு வழியாக பிரசவம் நடந்ததா?'). (BT note: Transliterated ஃபோர்செப்ஸ் அல்லது வாக்கும் டியூப்.) VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H209. `question / Id10344 / label`
- **Item:** `question / Id10344 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10344) Was the delivery a Caesarean section?`
- **Previous Text:** `(Id10344) பிரசவம் சிசேரியன் பிரிவா?`
- **Blind Back-Translation (Before):** `(Id10344) Was the delivery a Caesarean section [literally 'Caesarean division']?`
- **Corrected Text:** `(Id10344) பிரசவம் சிசேரியன் (அறுவை சிகிச்சை) முறையில் நடந்ததா?`
- **Verified Back-Translation (After):** `(Id10344) Did the delivery take place by caesarean section (surgery)?`
- **Clinical / Verbal Autopsy Rationale:** Literal calque 'சிசேரியன் பிரிவா?' ('Caesarean division/department?'). (BT note: சிசேரியன் பிரிவா literally translates 'section' as administrative/category 'division' (பிரிவு) instead of Caesarean surgery (சிசேரியன் அறுவை சிகிச்சை)!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H210. `choice / select_208/home / label`
- **Item:** `choice / select_208/home / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Home`
- **Previous Text:** `முகப்பு`
- **Blind Back-Translation (Before):** `Homepage / Front page`
- **Corrected Text:** `வீடு`
- **Verified Back-Translation (After):** `Home`
- **Clinical / Verbal Autopsy Rationale:** Translated 'Home' (place of birth/delivery) as 'முகப்பு' (website Homepage / building facade). (BT note: UI homonym error: முகப்பு means 'webpage/app home screen' or 'front facade', NOT residential house/home (வீடு)!) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H211. `choice / select_208/Ref / label`
- **Item:** `choice / select_208/Ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்துவிட்டது`
- **Blind Back-Translation (Before):** `It refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Neuter 'It refused to answer'. (BT note: Neuter 3rd-person singular past tense மறுத்துவிட்டது ('it refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H212. `question / Id10319 / label`
- **Item:** `question / Id10319 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10319) How many births, including stillbirths, did she/the mother have before this pregnancy?`
- **Previous Text:** `(Id10319) இந்தக் கர்ப்பத்திற்கு முன்பு அவளுக்கு/அம்மாவுக்கு எத்தனை பிரசவங்கள்(இறந்த பிறப்புகள் உட்பட)?`
- **Blind Back-Translation (Before):** `(Id10319) Before this pregnancy, how many deliveries(including stillbirths) did she/mother have?`
- **Corrected Text:** `(Id10319) இந்தக் கர்ப்பத்திற்கு முன்பு அவருக்கு / குழந்தையின் தாய்க்கு (இறந்து பிறந்த குழந்தைகள் உட்பட) எத்தனை பிரசவங்கள் நடந்தன?`
- **Verified Back-Translation (After):** `(Id10319) Prior to this pregnancy, how many deliveries (including stillbirths) had she / the baby's mother had?`
- **Clinical / Verbal Autopsy Rationale:** Incomplete sentence missing finite verb ('...எத்தனை பிரசவங்கள்(இறந்த பிறப்புகள் உட்பட)?' missing 'நடந்தன' and space before bracket). (BT note: Missing main verb/existential (இருந்தன) and missing space before parenthesis.) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H213. `question / Id10354 / label`
- **Item:** `question / Id10354 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10354) Was the child part of a multiple  birth?`
- **Previous Text:** `(Id10354) குழந்தை பன்சூல் மகப்பேற்றின் ஒரு பகுதியாக இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10354) Was the baby part of a multiple-fetus pregnancy/childbirth [literary 'paṉcūl makappēṟu']?`
- **Corrected Text:** `(Id10354) இந்தக் குழந்தை இரட்டைக் குழந்தைகளாகவோ அல்லது அதற்கு மேற்பட்ட குழந்தைகளில் ஒன்றாகவோ பிறந்ததா?`
- **Verified Back-Translation (After):** `(Id10354) Was this baby born as a twin or part of a multiple birth?`
- **Clinical / Verbal Autopsy Rationale:** Used hyper-literary archaic 'பன்சூல் மகப்பேறு', unintelligible to lay interviewers and villagers. (BT note: பன்சூல் மகப்பேறு is ultra-literary classical/textbook Tamil ('multi-embryo childbirth') — virtually unintelligible to lay village respondents without plain explanation (இரட்டை அல்லது அதற்கு மேற்பட்ட குழந்தைகள்)!) VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H214. `question / Id10363 / label`
- **Item:** `question / Id10363 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10363) At birth, was the baby smaller than usual, (weighing under 2.5 kg)?`
- **Previous Text:** `(Id10363) பிறக்கும் போது, குழந்தைவின் எடை 2.5 kg விட குறைவாக இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10363) At birth, was the baby's weight less than 2.5 kg?`
- **Corrected Text:** `(Id10363) பிறக்கும்போது, குழந்தை வழக்கத்தை விடச் சிறியதாக (2.5 கிலோவுக்கும் குறைவான எடையுடன்) இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10363) At birth, was the baby smaller than usual (weighing less than 2.5 kg)?`
- **Clinical / Verbal Autopsy Rationale:** Morphological error 'குழந்தைவின்' (invalid Tamil inflection; must be 'குழந்தையின்'), omits 'smaller than usual' ('வழக்கத்தை விடச் சிறியதாக'), and leaves Latin 'kg' instead of 'கிலோ'. (BT note: Morphological typo குழந்தைவின் (should be குழந்தையின்).) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H215. `question / Id10365 / label`
- **Item:** `question / Id10365 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10365) At birth, was the baby larger than usual, (weighing over 4.5 kg)?`
- **Previous Text:** `(Id10365)பிறக்கும் போது, குழந்தைவின் எடை 4.5 kg விட அதிகமாக இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10365)At birth, was the baby's weight more than 4.5 kg?`
- **Corrected Text:** `(Id10365) பிறக்கும்போது, குழந்தை வழக்கத்தை விடப் பெரியதாக (4.5 கிலோவுக்கும் அதிகமான எடையுடன்) இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10365) At birth, was the baby larger than usual (weighing more than 4.5 kg)?`
- **Clinical / Verbal Autopsy Rationale:** Morphological error 'குழந்தைவின்' (must be 'குழந்தையின்'), missing space after '(Id10365)', omits 'larger than usual' ('வழக்கத்தை விடப் பெரியதாக'), and leaves Latin 'kg'. (BT note: Morphological typo குழந்தைவின் (should be குழந்தையின்) and missing space after (Id10365).) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H216. `question / Id10367 / hint`
- **Item:** `question / Id10367 / hint`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
If the respondent is unable to answer, prompt: Did the pregnancy last less for less than 8 months (interviewer to enter 7 months); did it last 8 or 9 months (interviewer to enter 9 months); or for more than 9 months (interviewer to enter 10 months)? For don't know, enter "99." For refused, enter "88."
~~~
- **Previous Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: கர்ப்பம் 8 மாதங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 7 மாதங்களுக்குள் உள்ளிட வேண்டும்); அது 8 அல்லது 9 மாதங்களுக்குள் நீடித்ததா (நேர்காணல் செய்பவர் 9 மாதங்களுக்குள் உள்ளிட வேண்டும்); அல்லது 9 மாதங்களுக்கு மேல் நீடித்ததா (நேர்காணல் செய்பவர் 10 மாதங்களுக்குள் உள்ளிட வேண்டும்)? தெரியவில்லை என்றால், "99" என உள்ளிடவும். மறுக்கப்பட்டிருந்தால், "88" என உள்ளிடவும்.
~~~
- **Blind Back-Translation (Before):**
~~~text
If the respondent is unable to answer, ask: Did the pregnancy last less than 8 months (interviewer must enter within 7 months); did it last within 8 or 9 months (interviewer must enter within 9 months); or did it last more than 9 months (interviewer must enter within 10 months)? If unknown, enter "99". If refused, enter "88".
~~~
- **Corrected Text:**
~~~text
பதிலளிப்பவர் பதிலளிக்க முடியாவிட்டால், கேளுங்கள்: கர்ப்பம் 8 மாதங்களுக்கும் குறைவாக நீடித்ததா (நேர்காணல் செய்பவர் 7 மாதங்கள் என உள்ளிடவும்); 8 அல்லது 9 மாதங்கள் நீடித்ததா (நேர்காணல் செய்பவர் 9 மாதங்கள் என உள்ளிடவும்); அல்லது 9 மாதங்களுக்கு மேல் நீடித்ததா (நேர்காணல் செய்பவர் 10 மாதங்கள் என உள்ளிடவும்)? தெரியாது என்றால் "99" எனவும், பதிலளிக்க மறுத்தால் "88" எனவும் உள்ளிடவும்.
~~~
- **Verified Back-Translation (After):**
~~~text
If the respondent cannot answer, ask: Did the pregnancy last less than 8 months (interviewer enter 7 months); 8 or 9 months (interviewer enter 9 months); or more than 9 months (interviewer enter 10 months)? Enter '99' if don't know and '88' if refused to answer.
~~~
- **Clinical / Verbal Autopsy Rationale:** Mistranslated 'enter 7/9/10 months' as 'within 7/9/10 months'. (BT note: Mistranslates 'enter 7 / 9 / 10 months' as '7 / 9 / 10 மாதங்களுக்குள் உள்ளிட வேண்டும்' ('must enter within 7 / 9 / 10 months').) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H217. `question / Id10369 / label`
- **Item:** `question / Id10369 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10369) Were there any complications during labour or delivery?`
- **Previous Text:** `(Id10369) பிரசவம் அல்லது பிரசவத்தின் போது ஏதேனும் சிக்கல்கள் இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10369) Were there any complications during delivery or delivery?`
- **Corrected Text:** `(Id10369) பிரசவ வலியின்போதோ அல்லது பிரசவத்தின்போதோ ஏதேனும் சிக்கல்கள் இருந்தனவா?`
- **Verified Back-Translation (After):** `(Id10369) Were there any complications during labour pain or delivery?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'பிரசவம் அல்லது பிரசவத்தின் போது'. (BT note: பிரசவம் அல்லது பிரசவத்தின் போது repeats பிரசவம் twice (translating 'labour or delivery')!) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H218. `question / Id10371 / label`
- **Item:** `question / Id10371 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10371) Did the baby/ child have a swelling or defect on the back at time of birth?`
- **Previous Text:** `(Id10371) பிறக்கும் போது குழந்தை/குழந்தைக்கு முதுகில் வீக்கம் அல்லது குறைபாடு இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10371) At birth, did the baby/child have a swelling or defect on the back?`
- **Corrected Text:** `(Id10371) பிறக்கும்போது பச்சிளம் குழந்தைக்கு / குழந்தைக்கு முதுகில் வீக்கம் அல்லது குறைபாடு இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10371) At birth, did the newborn / child have a swelling or defect on the back?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'குழந்தை/குழந்தைக்கு'. (BT note: குழந்தை/குழந்தைக்கு repeats குழந்தை twice ('baby/child')!) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H219. `question / Id10372 / label`
- **Item:** `question / Id10372 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10372) Did the baby/ child have a very large head at time of birth?`
- **Previous Text:** `(Id10372) பிறக்கும் போது குழந்தை/குழந்தைக்கு மிகப் பெரிய தலை இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10372) At birth, did the baby/child have a very large head?`
- **Corrected Text:** `(Id10372) பிறக்கும்போது பச்சிளம் குழந்தைக்கு / குழந்தைக்கு மிகப் பெரிய தலை இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10372) At birth, did the newborn / child have a very large head?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'குழந்தை/குழந்தைக்கு'. (BT note: குழந்தை/குழந்தைக்கு repeats குழந்தை twice!) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H220. `question / Id10373 / label`
- **Item:** `question / Id10373 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10373) Did the baby/ child have a very small head at time of birth?`
- **Previous Text:** `(Id10373) பிறக்கும் போது குழந்தை/குழந்தைக்கு மிகச் சிறிய தலை இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10373) At birth, did the baby/child have a very small head?`
- **Corrected Text:** `(Id10373) பிறக்கும்போது பச்சிளம் குழந்தைக்கு / குழந்தைக்கு மிகச் சிறிய தலை இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10373) At birth, did the newborn / child have a very small head?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'குழந்தை/குழந்தைக்கு'. (BT note: குழந்தை/குழந்தைக்கு repeats குழந்தை twice!) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H221. `question / Id10382 / label`
- **Item:** `question / Id10382 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10382) How many hours did labour and delivery take?`
- **Previous Text:** `(Id10382) பிரசவம் மற்றும் பிரசவம் எத்தனை மணி நேரம் ஆனது?`
- **Blind Back-Translation (Before):** `(Id10382) How many hours did delivery and delivery take?`
- **Corrected Text:** `(Id10382) பிரசவ வலியும் பிரசவமும் எத்தனை மணி நேரம் நீடித்தது?`
- **Verified Back-Translation (After):** `(Id10382) For how many hours did labour pain and delivery last?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'பிரசவம் மற்றும் பிரசவம்'. (BT note: பிரசவம் மற்றும் பிரசவம் repeats பிரசவம் twice ('labour and delivery')!) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H222. `question / Id10383 / label`
- **Item:** `question / Id10383 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10383) Was the baby born 24 hours or more after the water broke?`
- **Previous Text:** `(Id10383) தண்ணீர் உடைந்த 24 மணி நேரத்திற்குப் பிறகு குழந்தை பிறந்ததா?`
- **Blind Back-Translation (Before):** `(Id10383) Was the baby born more than 24 hours after the water broke?`
- **Corrected Text:** `(Id10383) பனிக்குடம் உடைந்து 24 மணி நேரம் அல்லது அதற்குப் பிறகு குழந்தை பிறந்ததா?`
- **Verified Back-Translation (After):** `(Id10383) Was the baby born 24 hours or more after the water broke?`
- **Clinical / Verbal Autopsy Rationale:** Literal calque & boundary shift: 'தண்ணீர் உடைந்த 24 மணி நேரத்திற்குப் பிறகு' calques 'water broke' as 'water shattered' (instead of amniotic sac 'பனிக்குடம் உடைந்த') and drops 'or more' ('24 மணி நேரம் அல்லது அதற்குப் பிறகு'). (BT note: தண்ணீர் உடைந்த 24 மணி நேரத்திற்குப் பிறகு literally '24 hours after the water broke' (literal calque of 'water broke' instead of பனிக்குடம் உடைந்த).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H223. `question / Id10385 / label`
- **Item:** `question / Id10385 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10385) What was the colour of the liquor when the waters broke?`
- **Previous Text:** `(Id10385) தண்ணீர் உடைந்தபோது மதுபானத்தின் நிறம் என்ன?`
- **Blind Back-Translation (Before):** `(Id10385) When the water broke, what was the color of the alcoholic beverage/liquor?`
- **Corrected Text:** `(Id10385) பனிக்குடம் உடைந்தபோது வெளியேறிய நீரின் (பனிக்குட நீரின்) நிறம் என்ன?`
- **Verified Back-Translation (After):** `(Id10385) When the water broke, what was the colour of the fluid (amniotic fluid) that came out?`
- **Clinical / Verbal Autopsy Rationale:** Translated obstetric 'liquor' (amniotic fluid) as 'மதுபானம்' (alcoholic beverage). (BT note: CRITICAL HOMONYM TRAP: மதுபானத்தின் means 'of the alcoholic drink / booze' (translating obstetric 'liquor' [amniotic fluid] as alcoholic liquor மதுபானம்)!) VA impact: Prevents clinical threshold, age-group routing, negation, or skip-logic errors that would distort symptom gating or cause-of-death assignment.

### H224. `choice / select_520/ref / label`
- **Item:** `choice / select_520/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்துவிட்டது`
- **Blind Back-Translation (Before):** `It refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Neuter 'It refused to answer'. (BT note: Neuter 3rd-person singular past tense மறுத்துவிட்டது ('it refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H225. `question / Id10387 / label`
- **Item:** `question / Id10387 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10387) Was the delivery normal vaginal, without forceps or vacuum?`
- **Previous Text:** `(Id10387) ஃபோர்செப்ஸ் அல்லது வெற்றிடம் இல்லாமல், பிரசவம் சாதாரணமாக இருந்ததா?`
- **Blind Back-Translation (Before):** `(Id10387) Was the delivery normal, without forceps or empty-space/vacuum?`
- **Corrected Text:** `(Id10387) ஆயுதம் / கருவி (இடுக்கி அல்லது உறிஞ்சு கருவி) உதவி இன்றி, பிறப்புறுப்பு வழியாகச் சாதாரண பிரசவம் (சுகப்பிரசவம்) நடந்ததா?`
- **Verified Back-Translation (After):** `(Id10387) Was it a normal vaginal delivery without instrument / tool (forceps or vacuum) assistance?`
- **Clinical / Verbal Autopsy Rationale:** Translated obstetric 'vacuum' as 'வெற்றிடம்' (empty void/space) and omitted 'vaginal'. (BT note: வெற்றிடம் literally means 'empty space / void' (physics vacuum) rather than vacuum extractor cup/suction device, and ஃபோர்செப்ஸ் is raw transliteration.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H226. `question / Id10388 / label`
- **Item:** `question / Id10388 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10388) Was the delivery vaginal, with forceps or vacuum?`
- **Previous Text:** `(Id10388) பிரசவம் யோனி வழியா, ஃபோர்செப்ஸ் வழியா அல்லது வெற்றிடமா?`
- **Blind Back-Translation (Before):** `(Id10388) Was the delivery via the vagina, via forceps, or empty-space/vacuum?`
- **Corrected Text:** `(Id10388) ஆயுதம் / கருவி (இடுக்கி அல்லது உறிஞ்சு கருவி) உதவியுடன் பிறப்புறுப்பு வழியாகப் பிரசவம் நடந்ததா?`
- **Verified Back-Translation (After):** `(Id10388) Was it a vaginal delivery assisted by instruments / tools (forceps or vacuum)?`
- **Clinical / Verbal Autopsy Rationale:** Mistranslated as 3 alternatives ('via vagina, OR via forceps, OR was it empty space/vacuum?'). (BT note: Phrased as 3 separate alternatives ('via vagina, via forceps, or vacuum?') instead of 'vaginal delivery assisted with forceps or vacuum'!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H227. `question / Id10389 / label`
- **Item:** `question / Id10389 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10389) Was the delivery a Caesarean section?`
- **Previous Text:** `(Id10389) பிரசவம் சிசேரியன் பிரிவா?`
- **Blind Back-Translation (Before):** `(Id10389) Was the delivery a Caesarean division/section?`
- **Corrected Text:** `(Id10389) பிரசவம் சிசேரியன் (அறுவை சிகிச்சை) முறையில் நடந்ததா?`
- **Verified Back-Translation (After):** `(Id10389) Did the delivery take place by caesarean section (surgery)?`
- **Clinical / Verbal Autopsy Rationale:** Literal calque 'சிசேரியன் பிரிவா?' ('Caesarean division/department?'). (BT note: சிசேரியன் பிரிவா translates 'section' as administrative division பிரிவு instead of surgery அறுவை சிகிச்சை!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H228. `question / Id10393 / label`
- **Item:** `question / Id10393 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10393) Did you/the baby's mother receive tetanus toxoid (TT) vaccine?`
- **Previous Text:** `(Id10393) நீங்கள்/குழந்தையின் தாய் டெட்டனஸ் டாக்ஸாய்டு (TT) தடுப்பூசியைப் பெற்றீர்களா?`
- **Blind Back-Translation (Before):** `(Id10393) Did you/the baby's mother receive the Tetanus Toxoid (TT) vaccine?`
- **Corrected Text:** `(Id10393) உங்களுக்கு / குழந்தையின் தாய்க்கு ரணஜன்னித் தடுப்பூசி (டெட்டனஸ் / தனுர்வாதத் தடுப்பூசி) போடப்பட்டதா?`
- **Verified Back-Translation (After):** `(Id10393) Did you / the baby's mother receive the tetanus vaccine?`
- **Clinical / Verbal Autopsy Rationale:** Opaque English transliteration & acronym 'டெட்டனஸ் டாக்ஸாய்டு (TT) தடுப்பூசி' without plain spoken Tamil ('ரணஜன்னி / டெட்டனஸ் (TT) தடுப்பூசி') per owner rules #19 & #21. VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H229. `question / Id10396 / label`
- **Item:** `question / Id10396 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10396) During the last 3 months of pregnancy, labour or delivery, did you/the baby's mother suffer from high blood pressure?`
- **Previous Text:** `(Id10396) கர்ப்பத்தின் கடைசி 3 மாதங்களில், பிரசவம் அல்லது பிரசவத்தின் போது, ​​நீங்கள்/குழந்தையின் தாய்க்கு உயர் இரத்த அழுத்தம் ஏற்பட்டதா?`
- **Blind Back-Translation (Before):** `(Id10396) During the last 3 months of pregnancy, delivery or delivery, did high blood pressure occur for you/the baby's mother?`
- **Corrected Text:** `(Id10396) கர்ப்பத்தின் கடைசி 3 மாதங்கள், பிரசவ வலி அல்லது பிரசவத்தின் போது, உங்களுக்கு / குழந்தையின் தாய்க்கு உயர் இரத்த அழுத்தம் இருந்ததா?`
- **Verified Back-Translation (After):** `(Id10396) During the last 3 months of pregnancy, labour pain, or delivery, did you / the baby's mother have high blood pressure?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'பிரசவம் அல்லது பிரசவத்தின் போது'. (BT note: பிரசவம் அல்லது பிரசவத்தின் போது repeats பிரசவம் twice; case mismatch நீங்கள்/குழந்தையின் தாய்க்கு; contains zero-width space U+200B.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H230. `question / Id10399 / label`
- **Item:** `question / Id10399 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10399) During the last 3 months of pregnancy, labour or delivery, did you/the baby's mother suffer from convulsions?`
- **Previous Text:** `(Id10399) கர்ப்பத்தின் கடைசி 3 மாதங்களில், பிரசவம் அல்லது பிரசவத்தில், நீங்கள்/குழந்தையின் தாய்க்கு வலிப்பு ஏற்பட்டதா?`
- **Blind Back-Translation (Before):** `(Id10399) In the last 3 months of pregnancy, delivery or delivery, did convulsions/seizures occur for you/the baby's mother?`
- **Corrected Text:** `(Id10399) கர்ப்பத்தின் கடைசி 3 மாதங்கள், பிரசவ வலி அல்லது பிரசவத்தின் போது, உங்களுக்கு / குழந்தையின் தாய்க்கு வலிப்பு ஏற்பட்டதா?`
- **Verified Back-Translation (After):** `(Id10399) During the last 3 months of pregnancy, labour pain, or delivery, did you / the baby's mother have convulsions?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'பிரசவம் அல்லது பிரசவத்தில்'. (BT note: பிரசவம் அல்லது பிரசவத்தில் repeats பிரசவம் twice; case mismatch நீங்கள்/குழந்தையின் தாய்க்கு.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H231. `question / Id10400 / label`
- **Item:** `question / Id10400 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10400) During the last 3 months of pregnancy did you/the baby's mother suffer from blurred vision?`
- **Previous Text:** `(Id10400) கர்ப்பத்தின் கடைசி 3 மாதங்களில் நீங்கள்/குழந்தையின் தாய்க்கு மங்கலான பார்வை ஏற்பட்டதா?`
- **Blind Back-Translation (Before):** `(Id10400) Did blurred vision occur for you/the baby's mother during the last 3 months of pregnancy?`
- **Corrected Text:** `(Id10400) கர்ப்பத்தின் கடைசி 3 மாதங்களில் உங்களுக்கு / குழந்தையின் தாய்க்கு பார்வை மங்கல் ஏற்பட்டதா?`
- **Verified Back-Translation (After):** `(Id10400) During the last 3 months of pregnancy, did you / the baby's mother have blurred vision?`
- **Clinical / Verbal Autopsy Rationale:** Broken pronoun case coordination 'நீங்கள்/குழந்தையின் தாய்க்கு' (nominative 'நீங்கள்' paired with dative predicate 'ஏற்பட்டதா'; must be 'உங்களுக்கு/குழந்தையின் தாய்க்கு'). (BT note: Case mismatch நீங்கள்/குழந்தையின் தாய்க்கு.) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H232. `question / Id10403 / label`
- **Item:** `question / Id10403 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10403) Did the baby's bottom, feet, arm or hand come out of the vagina before its head?`
- **Previous Text:** `(Id10403) குழந்தையின் தலைக்கு முன் யோனியிலிருந்து அதன் அடிப்பகுதி, கால்கள், கை அல்லது கை வெளியே வந்ததா?`
- **Blind Back-Translation (Before):** `(Id10403) Before the baby's head, did its bottom/base, legs/feet, arm/hand, or arm/hand come out from the vagina?`
- **Corrected Text:** `(Id10403) குழந்தையின் தலைக்கு முன்பாக அதன் புட்டம், பாதங்கள், முழுக்கை அல்லது உள்ளங்கை பிறப்புறுப்பிலிருந்து வெளியே வந்ததா?`
- **Verified Back-Translation (After):** `(Id10403) Did the baby's bottom, feet, arm, or hand come out of the birth canal before its head?`
- **Clinical / Verbal Autopsy Rationale:** Duplicate 'கை அல்லது கை' for 'arm or hand'. (BT note: கை அல்லது கை repeats கை twice ('arm or hand'), and அடிப்பகுதி literally means 'bottom base/underside of an object' rather than buttocks (புட்டம் / இடுப்பு)!) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H233. `question / Id10413_a / hint`
- **Item:** `question / Id10413_a / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `[ If deceased smoked for less than 1 month, enter 1 month as duration for the VA interview. ]`
- **Previous Text:** `[ இறந்தவர் 1 மாதத்திற்கும் குறைவாக புகைபிடித்திருந்தால், VA நேர்காணலுக்கான கால அளவாக 1 மாதத்தை உள்ளிடவும். ]`
- **Blind Back-Translation (Before):** `[ If the deceased had smoked for less than 1 month, enter 1 month as the duration for the VA interview. ]`
- **Corrected Text:** `[ இறந்தவர் 1 மாதத்திற்கும் குறைவாகப் புகைபிடித்திருந்தால், இந்த வாய்மொழி மரணப் பரிசோதனை நேர்காணலில் புகைபிடித்த கால அளவாக 1 மாதம் என உள்ளிடவும். ]`
- **Verified Back-Translation (After):** `[ If the deceased smoked for less than 1 month, enter 1 month as the duration of smoking in this verbal autopsy interview. ]`
- **Clinical / Verbal Autopsy Rationale:** Misleading modifier attachment: 'VA நேர்காணலுக்கான கால அளவாக 1 மாதத்தை உள்ளிடவும்' reads 'enter 1 month as the duration OF the VA interview' instead of 'for this VA interview, enter smoking duration as 1 month'. (BT note: 'VA நேர்காணலுக்கான கால அளவாக 1 மாதத்தை உள்ளிடவும்' literally reads 'enter 1 month as the duration for the VA interview' (confusing 'for the purpose of the VA interview, enter 1 month as the smoking duration').) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H234. `choice / select_535/ref / label`
- **Item:** `choice / select_535/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்தேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்தேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H235. `question / Id10413_b / hint`
- **Item:** `question / Id10413_b / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
The question intends to know if there was ever a period in the life of the deceased when (s)he was smoking daily - even if it was not continuous or if the deceased was not smoking in the period leading to death.
~~~
- **Previous Text:**
~~~text
இறந்தவர் தினமும் புகைபிடித்துக்கொண்டிருந்த ஒரு காலம் இருந்ததா - அது தொடர்ச்சியாக இல்லாவிட்டாலும் அல்லது மரணத்திற்கு வழிவகுக்கும் காலகட்டத்தில் இறந்தவர் புகைபிடிக்கவில்லையா என்பதை அறியவே இந்தக் கேள்வி கேட்கப்படுகிறது.
~~~
- **Blind Back-Translation (Before):**
~~~text
This question is asked to know whether there was a period when the deceased was smoking daily - even if it was not continuous, or whether the deceased did not smoke during the period leading to death.
~~~
- **Corrected Text:**
~~~text
இறந்தவரின் வாழ்நாளில் அவர் தினமும் புகைபிடித்த காலகட்டம் ஏதேனும் இருந்ததா என்பதை அறிவதே இக்கேள்வியின் நோக்கமாகும் — அந்தப் பழக்கம் தொடர்ச்சியாக இல்லாவிட்டாலும் சரி, அல்லது இறப்பதற்கு முந்தைய காலகட்டத்தில் அவர் புகைபிடிக்காமல் நிறுத்தியிருந்தாலும் சரி.
~~~
- **Verified Back-Translation (After):**
~~~text
The purpose of this question is to know whether there was any period in the deceased's lifetime when they smoked daily — even if that habit was not continuous, or if they had stopped smoking in the period before death.
~~~
- **Clinical / Verbal Autopsy Rationale:** Garbled second clause: 'அல்லது மரணத்திற்கு வழிவகுக்கும் காலகட்டத்தில் இறந்தவர் புகைபிடிக்கவில்லையா என்பதை அறியவே' turns 'even if not smoking before death' into a separate question 'or to know whether they did not smoke before death'. VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H236. `question / Id10414 / hint`
- **Item:** `question / Id10414 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `To clarify, the series inquires about tobacco consumption about any period during life (i.e. not only the current status before death).`
- **Previous Text:** `தெளிவுபடுத்டுவதற்காக, இந்தத் தொடர் வாழ்க்கையின் எந்தக் காலகட்டத்திலும் புகையிலை நுகர்வு பற்றி விசாரிக்கிறது (அதாவது, இறப்பதற்கு முன் தற்போதைய நிலை மட்டுமல்ல).`
- **Blind Back-Translation (Before):**
~~~text
For clarification [misspelled 'தெளிவுபடுத்டுவதற்காக'], this series inquires about tobacco consumption during any period of life (that is, not just the current status prior to death).
~~~
- **Corrected Text:**
~~~text
தெளிவுபடுத்துவதற்காக: இந்தக் கேள்விகள் இறப்பதற்கு முன்பு இருந்த நிலையை மட்டுமல்லாமல், அவரது வாழ்நாளில் எந்தவொரு காலகட்டத்திலாவது புகையிலை பயன்படுத்தும் பழக்கம் இருந்ததா என்பதைப் பற்றிக் கேட்கின்றன.
~~~
- **Verified Back-Translation (After):** `To clarify: these questions ask whether there was a habit of using tobacco at any period in their lifetime, not only right before death.`
- **Clinical / Verbal Autopsy Rationale:** Spelling error 'தெளிவுபடுத்டுவதற்காக' (invalid consonant cluster த்டு; should be 'தெளிவுபடுத்துவதற்காக'). (BT note: Spelling error 'தெளிவுபடுத்டுவதற்காக' (for 'தெளிவுபடுத்துவதற்காக').) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H237. `question / Id10414_a / label`
- **Item:** `question / Id10414_a / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10414_a) For how long did s/he chew and/or sniff  tobacco?`
- **Previous Text:** `(Id10414_a) எவ்வளவு காலம் அவர் புகையிலையை மென்று சாப்பிட்டோ மூக்கு பொடியாகவோ பயன்படுத்துகிறார்?`
- **Blind Back-Translation (Before):** `(Id10414_a) For how long does he/she use tobacco by chewing or as snuff powder?`
- **Corrected Text:** `(Id10414_a) அவர் எவ்வளவு காலம் புகையிலையை மென்றார் மற்றும்/அல்லது மூக்குப்பொடி பயன்படுத்தினார்?`
- **Verified Back-Translation (After):** `(Id10414_a) For how long did he/she chew tobacco and/or use snuff?`
- **Clinical / Verbal Autopsy Rationale:** Used present tense 'பயன்படுத்துகிறார்?' ('how long DOES he use?') for a deceased person. (BT note: Present tense பயன்படுத்துகிறார் ('does he/she use') for a deceased person!) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H238. `question / Id10414_b / hint`
- **Item:** `question / Id10414_b / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
The question intends to know if there was ever a period in the life of the deceased when (s)he was chewing and/or sniffing tobacco daily - even if it was not continuous or if the deceased was not chewing and/or sniffing in the period leading to death.
~~~
- **Previous Text:**
~~~text
இறந்தவர் தினமும் புகையிலையை மென்று அல்லது மூக்குப்பொடியாக பயன்படுத்திய ஒரு காலம் இருந்ததா என்பதை அறியவே இந்தக் கேள்வி கேட்கப்படுகிறது - அது தொடர்ச்சியாக இல்லாவிட்டாலும் கூட அல்லது இறந்தவர் மரணத்திற்கு வழிவகுக்கும் காலகட்டத்தில் மெல்லாமல் மற்றும்/அல்லது முகர்ந்து பார்த்திருக்கவில்லையா என்பதையும் இது காட்டுகிறது.
~~~
- **Blind Back-Translation (Before):**
~~~text
This question is asked to know whether there was a period when the deceased used tobacco daily by chewing or as snuff - even if it was not continuous, or this also shows whether the deceased had not chewed and/or smelled/sniffed it during the period leading to death.
~~~
- **Corrected Text:**
~~~text
இறந்தவரின் வாழ்நாளில் அவர் தினமும் புகையிலை மெல்லும் மற்றும்/அல்லது மூக்குப்பொடி போடும் பழக்கம் கொண்ட காலகட்டம் ஏதேனும் இருந்ததா என்பதை அறிவதே இக்கேள்வியின் நோக்கமாகும் — அந்தப் பழக்கம் தொடர்ச்சியாக இல்லாவிட்டாலும் சரி, அல்லது இறப்பதற்கு முந்தைய காலகட்டத்தில் அவர் அதைப் பயன்படுத்தாமல் நிறுத்தியிருந்தாலும் சரி.
~~~
- **Verified Back-Translation (After):**
~~~text
The purpose of this question is to know whether there was any period in the deceased's lifetime when they had a daily habit of chewing tobacco and/or using snuff — even if that habit was not continuous, or if they had stopped using it in the period before death.
~~~
- **Clinical / Verbal Autopsy Rationale:** Garbled second clause: 'அல்லது இறந்தவர் மரணத்திற்கு வழிவகுக்கும் காலகட்டத்தில் மெல்லாமல் மற்றும்/அல்லது முகர்ந்து பார்த்திருக்கவில்லையா என்பதையும் இது காட்டுகிறது' distorts 'even if stopped before death' and translates snuffing tobacco as 'smelling it'. VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H239. `question / Id10419 / label`
- **Item:** `question / Id10419 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10419) Did (s)he receive oral rehydration salts?`
- **Previous Text:** `(Id10419) அவர் ORS பெற்றாரா?`
- **Blind Back-Translation (Before):** `(Id10419) Did he/she receive ORS?`
- **Corrected Text:** `(Id10419) அவருக்கு உப்பு-சர்க்கரை கரைசல் (ஓ.ஆர்.எஸ் / ORS கரைசல் பொடி) கொடுக்கப்பட்டதா?`
- **Verified Back-Translation (After):** `(Id10419) Was he/she given salt-sugar solution (ORS solution powder)?`
- **Clinical / Verbal Autopsy Rationale:** Unexpanded English acronym 'ORS' without plain spoken Tamil explanation (per linguist.md & owner rule #18: 'ஓ.ஆர்.எஸ் (ORS - உப்பு-சர்க்கரை கரைசல்)'). (BT note: Raw English acronym 'ORS' with no lay Tamil explanation (உப்பு-சர்க்கரை கரைசல்)!) VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H240. `question / Id10422 / label`
- **Item:** `question / Id10422 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10422) Did (s)he receive (or need) treatment/food through a tube passed through the nose?`
- **Previous Text:** `(Id10422) மூக்கின் வழியாகச் போடப்பட்ட குழாய் வழியாக அவருக்கு சிகிச்சை/உணவு வழங்கப்பட்டதா (அல்லது தேவைப்பட்டதா)?`
- **Blind Back-Translation (Before):** `(Id10422) Was treatment/food given to him/her (or was it needed) through a tube put through the nose?`
- **Corrected Text:** `(Id10422) மூக்கின் வழியாகப் போடப்பட்ட குழாய் மூலம் அவருக்குச் சிகிச்சை அல்லது உணவு வழங்கப்பட்டதா (அல்லது தேவைப்பட்டதா)?`
- **Verified Back-Translation (After):** `(Id10422) Was he/she given (or did he/she need) treatment or food through a tube passed through the nose?`
- **Clinical / Verbal Autopsy Rationale:** Sandhi error 'வழியாகச் போடப்பட்ட' (invalid ச் before போ; should be 'மூக்கின் வழியாகப் போடப்பட்ட'). (BT note: Sandhi typo வழியாகச் போடப்பட்ட.) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H241. `question / Id10423 / label`
- **Item:** `question / Id10423 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10423) Did (s)he receive (or need) injectable antibiotics?`
- **Previous Text:** `(Id10423) அவருக்கு ஊசி மூலம் நுண்ணுயிர் எதிர்ப்பிகள் வழங்கப்பட்டதா (அல்லது தேவையா)?`
- **Blind Back-Translation (Before):** `(Id10423) Were injectable antibiotics given to him/her (or are they needed)?`
- **Corrected Text:** `(Id10423) அவருக்கு ஊசி மூலம் கிருமித் தொற்று தடுப்பு மருந்து (ஆன்டிபயாடிக் ஊசி) போடப்பட்டதா (அல்லது தேவைப்பட்டதா)?`
- **Verified Back-Translation (After):** `(Id10423) Was he/she given (or did he/she need) injectable medicine against infection (antibiotic injection)?`
- **Clinical / Verbal Autopsy Rationale:** Textbook term 'நுண்ணுயிர் எதிர்ப்பிகள்' without familiar word 'ஆன்டிபயாடிக் (கிருமித் தொற்று தடுப்பு ஊசி)' for villagers, plus tenseless '(அல்லது தேவையா)' instead of past '(அல்லது தேவைப்பட்டதா)'. (BT note: தேவையா is tenseless ('is it needed?') rather than past தேவைப்பட்டதா ('was it needed?').) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H242. `question / Id10424 / label`
- **Item:** `question / Id10424 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10424) Did (s)he receive (or need) antiretroviral therapy (ART)?`
- **Previous Text:** `(Id10424) அவருக்கு ஆன்டிரெட்ரோவைரல் சிகிச்சை (ART) வழங்கப்பட்டதா (அல்லது தேவையா)?`
- **Blind Back-Translation (Before):** `(Id10424) Was antiretroviral therapy (ART) given to him/her (or is it needed)?`
- **Corrected Text:** `(Id10424) அவருக்கு எச்.ஐ.வி / எய்ட்ஸ் நோய்க்கான மருந்து சிகிச்சை (ART) வழங்கப்பட்டதா (அல்லது தேவைப்பட்டதா)?`
- **Verified Back-Translation (After):** `(Id10424) Was he/she given (or did he/she need) medication treatment (ART) for HIV / AIDS?`
- **Clinical / Verbal Autopsy Rationale:** Opaque transliteration 'ஆன்டிரெட்ரோவைரல் சிகிச்சை (ART)' without plain explanation ('எச்.ஐ.வி கட்டுப்பாட்டு மருந்து சிகிச்சை (ART)'), plus tenseless '(அல்லது தேவையா)' instead of '(அல்லது தேவைப்பட்டதா)'. (BT note: Transliterated ஆன்டிரெட்ரோவைரல் சிகிச்சை (ART) without HIV medicine explanation; tenseless தேவையா.) VA impact: Pairs or replaces opaque medical/English terms with plain spoken Tamil explanations so rural/lay respondents understand clinical concepts when read aloud.

### H243. `question / Id10425 / label`
- **Item:** `question / Id10425 / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10425) Did (s)he have (or need) an operation for the illness?`
- **Previous Text:** `(Id10425) அவருக்கு நோய்க்கான அறுவை சிகிச்சை செய்யப்பட்டதா (அல்லது தேவையா)?`
- **Blind Back-Translation (Before):** `(Id10425) Was surgery for the illness performed on him/her (or is it needed)?`
- **Corrected Text:** `(Id10425) அந்த நோய்க்காக அவருக்கு அறுவை சிகிச்சை (ஆபரேஷன்) செய்யப்பட்டதா (அல்லது தேவைப்பட்டதா)?`
- **Verified Back-Translation (After):** `(Id10425) Did he/she undergo (or need) surgery (an operation) for that illness?`
- **Clinical / Verbal Autopsy Rationale:** Tenseless '(அல்லது தேவையா)' ('or is it needed?') for a deceased person instead of past '(அல்லது தேவைப்பட்டதா)' ('or was it needed?'). (BT note: Tenseless தேவையா.) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H244. `question / Id10462 / hint`
- **Item:** `question / Id10462 / hint`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
The following information serves only to complete cause of death information in some environments. In routine CRVS this information could be skipped in the interview, and information be collected from other sources, if available.
~~~
- **Previous Text:**
~~~text
சில சூழல்களில் இறப்புக்கான காரணத் தகவலை முழுமையாக்க மட்டுமே பின்வரும் தகவல்கள் உதவுகின்றன. வழக்கமான CRVS-ல் இந்தத் தகவலை நேர்காணலில் தவிர்க்கலாம், மேலும் கிடைத்தால், பிற மூலங்களிலிருந்தும் தகவல்களைச் சேகரிக்கலாம்.
~~~
- **Blind Back-Translation (Before):**
~~~text
In some contexts, the following information helps only to complete cause-of-death information. In routine CRVS, this information may be skipped in the interview, and if available, information may also be collected from other sources.
~~~
- **Corrected Text:**
~~~text
சில இடங்களில் இறப்புக்கான காரணத் தகவலை முழுமையாக்க மட்டுமே பின்வரும் தகவல்கள் உதவுகின்றன. வழக்கமான பிறப்பு-இறப்புப் பதிவு முறையில் இந்தத் தகவலை நேர்காணலில் தவிர்க்கலாம்; மேலும் கிடைத்தால், பிற ஆதாரங்களிலிருந்தும் தகவல்களைச் சேகரிக்கலாம்.
~~~
- **Verified Back-Translation (After):**
~~~text
In some settings the following information only supplements cause-of-death information. In a routine birth-and-death registration system this information may be omitted in the interview; and if available, information may also be gathered from other sources.
~~~
- **Clinical / Verbal Autopsy Rationale:** Unexpanded English acronym 'CRVS-ல்' — per owner rule #18, expand to plain Tamil 'பிறப்பு-இறப்புப் பதிவு முறையில் (CRVS)'. VA impact: Expands unexplained Latin/English abbreviations into plain Tamil words so field interviewers and community respondents understand instructions without ambiguity.

### H245. `question / Id10472 / label`
- **Item:** `question / Id10472 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10472) [Record the contributing cause(s) of death from the certificate (part 2)]`
- **Previous Text:** `(Id10472) [சான்றிதழிலிருந்து மரணத்திற்கான காரணத்தை (பகுதி 2) பதிவு செய்யவும்]`
- **Blind Back-Translation (Before):** `(Id10472) [Record the cause of death (Part 2) from the certificate]`
- **Corrected Text:** `(Id10472) [சான்றிதழிலிருந்து இறப்புக்கான துணைக் காரணங்களை (பகுதி 2) பதிவு செய்யவும்]`
- **Verified Back-Translation (After):** `(Id10472) [Record contributory causes of death (Part 2) from the certificate]`
- **Clinical / Verbal Autopsy Rationale:** Dropped 'contributing' ('துணைக் காரணங்கள்'), making Part 2 indistinguishable from Part 1. (BT note: Omits 'other significant/contributing conditions' — just says 'cause of death (Part 2)'.) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H246. `question / Id10473 / label`
- **Item:** `question / Id10473 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10473) [Duration of the contributing cause(s) of death (part2):]`
- **Previous Text:** `(Id10473) [மரணத்திற்கான காரணத்தை (பகுதி 2) பதிவு செய்யவும்:]`
- **Blind Back-Translation (Before):** `(Id10473) [Record the cause of death (Part 2):]`
- **Corrected Text:** `(Id10473) [இறப்புக்கான துணைக் காரணங்களின் கால அளவு (பகுதி 2):]`
- **Verified Back-Translation (After):** `(Id10473) [Duration of contributory causes of death (Part 2):]`
- **Clinical / Verbal Autopsy Rationale:** Dropped 'Duration of' completely and duplicated Id10472 ('Record the cause of death (part 2)'). (BT note: Omits 'duration' completely! Literally says '[Record the cause of death (Part 2):]' identically to Id10472 instead of duration of Part 2!) VA impact: Fixes mechanical formatting, grammar, script, or code integrity to prevent display corruption and interviewer confusion.

### H247. `question / comment / label`
- **Item:** `question / comment / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(comment) Comment`
- **Previous Text:** `(கருத்து) கருத்து`
- **Blind Back-Translation (Before):** `(Comment) Comment`
- **Corrected Text:** `(comment) கருத்து`
- **Verified Back-Translation (After):** `(comment) Comment`
- **Clinical / Verbal Autopsy Rationale:** Translated code identifier '(comment)' as '(கருத்து)'. (BT note: Parenthesized variable key '(comment)' translated into Tamil as '(கருத்து) கருத்து'.) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H248. `question / md_count / label`
- **Item:** `question / md_count / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `How many medical document pages will you photograph?`
- **Previous Text:**
~~~text
How many images for medical documents? (Max: 30)
மருத்துவ ஆவணங்களுக்கு எத்தனை படங்கள்? (அதிகபட்சம்: 30)
~~~
- **Blind Back-Translation (Before):**
~~~text
How many images for medical documents? (Max: 30)
How many images for medical documents? (Max: 30)
~~~
- **Corrected Text:** `மருத்துவ ஆவணங்களின் எத்தனை பக்கங்களைப் புகைப்படம் எடுப்பீர்கள்?`
- **Verified Back-Translation (After):** `How many pages of medical documents will you photograph?`
- **Clinical / Verbal Autopsy Rationale:** Packed bilingual English+Tamil cell from ODK workbook. (BT note: Packed bilingual string: English line followed by '\n' and Tamil line!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H249. `question / ds_available / label`
- **Item:** `question / ds_available / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Is there any death summary / certificate document (images) available for the deceased?`
- **Previous Text:**
~~~text
Is there any death summary document available for the deceased?
இறந்தவருக்கான இறப்பு சுருக்க ஆவணம் ஏதும் உள்ளதா?
~~~
- **Blind Back-Translation (Before):**
~~~text
Is there any death summary document available for the deceased?
Is there any death summary document available for the deceased?
~~~
- **Corrected Text:** `இறந்தவருக்கான இறப்புச் சுருக்கம் / சான்றிதழ் ஆவணம் (படங்கள்) ஏதேனும் உள்ளதா?`
- **Verified Back-Translation (After):** `Is there any death summary / certificate document (images) for the deceased?`
- **Clinical / Verbal Autopsy Rationale:** Packed bilingual English+Tamil cell from ODK workbook. (BT note: Packed bilingual string: English line followed by '\n' and Tamil line!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H250. `question / ds_count / label`
- **Item:** `question / ds_count / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `How many death document pages will you photograph?`
- **Previous Text:**
~~~text
How many images for death summary document? (Max: 05)
இறப்பு சுருக்க ஆவணத்திற்கான படங்கள் எத்தனை? (அதிகபட்சம்: 05)
~~~
- **Blind Back-Translation (Before):**
~~~text
How many images for death summary document? (Max: 05)
How many images for the death summary document? (Max: 05)
~~~
- **Corrected Text:** `இறப்பு ஆவணத்தின் எத்தனை பக்கங்களைப் புகைப்படம் எடுப்பீர்கள்?`
- **Verified Back-Translation (After):** `How many pages of the death document will you photograph?`
- **Clinical / Verbal Autopsy Rationale:** Packed bilingual English+Tamil cell from ODK workbook. (BT note: Packed bilingual string: English line followed by '\n' and Tamil line!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H251. `question / ds_im1 / label`
- **Item:** `question / ds_im1 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Death Document Image 01`
- **Previous Text:**
~~~text
Death Summary Document Image 01
இறப்பு சுருக்க ஆவண படம் 01
~~~
- **Blind Back-Translation (Before):**
~~~text
Death Summary Document Image 01
Death summary document image 01
~~~
- **Corrected Text:** `இறப்பு ஆவணப் படம் 01`
- **Verified Back-Translation (After):** `Death document image 01`
- **Clinical / Verbal Autopsy Rationale:** Packed bilingual English+Tamil cell. (BT note: Packed bilingual string: English line followed by '\n' and Tamil line!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H252. `question / ds_im2 / label`
- **Item:** `question / ds_im2 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Death Document Image 02`
- **Previous Text:**
~~~text
Death Summary Document Image 02
இறப்பு சுருக்க ஆவண படம் 02
~~~
- **Blind Back-Translation (Before):**
~~~text
Death Summary Document Image 02
Death summary document image 02
~~~
- **Corrected Text:** `இறப்பு ஆவணப் படம் 02`
- **Verified Back-Translation (After):** `Death document image 02`
- **Clinical / Verbal Autopsy Rationale:** Packed bilingual English+Tamil cell. (BT note: Packed bilingual string: English line followed by '\n' and Tamil line!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H253. `question / ds_im3 / label`
- **Item:** `question / ds_im3 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Death Document Image 03`
- **Previous Text:**
~~~text
Death Summary Document Image 03
இறப்பு சுருக்க ஆவண படம் 03
~~~
- **Blind Back-Translation (Before):**
~~~text
Death Summary Document Image 03
Death summary document image 03
~~~
- **Corrected Text:** `இறப்பு ஆவணப் படம் 03`
- **Verified Back-Translation (After):** `Death document image 03`
- **Clinical / Verbal Autopsy Rationale:** Packed bilingual English+Tamil cell. (BT note: Packed bilingual string: English line followed by '\n' and Tamil line!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H254. `question / ds_im4 / label`
- **Item:** `question / ds_im4 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Death Document Image 04`
- **Previous Text:**
~~~text
Death Summary Document Image 04
இறப்பு சுருக்க ஆவண படம் 04
~~~
- **Blind Back-Translation (Before):**
~~~text
Death Summary Document Image 04
Death summary document image 04
~~~
- **Corrected Text:** `இறப்பு ஆவணப் படம் 04`
- **Verified Back-Translation (After):** `Death document image 04`
- **Clinical / Verbal Autopsy Rationale:** Packed bilingual English+Tamil cell. (BT note: Packed bilingual string: English line followed by '\n' and Tamil line!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H255. `question / ds_im5 / label`
- **Item:** `question / ds_im5 / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Death Document Image 05`
- **Previous Text:**
~~~text
Death Summary Document Image 05
இறப்பு சுருக்க ஆவண படம் 05
~~~
- **Blind Back-Translation (Before):**
~~~text
Death Summary Document Image 05
Death summary document image 05
~~~
- **Corrected Text:** `இறப்பு ஆவணப் படம் 05`
- **Verified Back-Translation (After):** `Death document image 05`
- **Clinical / Verbal Autopsy Rationale:** Packed bilingual English+Tamil cell. (BT note: Packed bilingual string: English line followed by '\n' and Tamil line!) VA impact: Removes XLSForm/translation-artifact leaks (internal IDs, packed source text, or calqued '(கள்)') that break screen readability when read aloud.

### H256. `choice / YES_NO_DK_REF2/yes / label`
- **Item:** `choice / YES_NO_DK_REF2/yes / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Yes (SHE WAS NOT PREGNANT; AND SHE DID NOT RECENTLY DELIVER, HAVE ABORTION, OR MISCARRY)`
- **Previous Text:** `ஆம் (அவள் கர்ப்பமாக இல்லை; சமீபத்தில் பிரசவம் செய்யவில்லை, கருக்கலைப்பு செய்யவில்லை, அல்லது கருச்சிதைவு செய்யவில்லை)`
- **Blind Back-Translation (Before):** `Yes (she was not pregnant; did not recently deliver, did not have an abortion, or did not do/make a miscarriage)`
- **Corrected Text:** `ஆம் (அவர் கர்ப்பமாக இருக்கவில்லை; மேலும் சமீபத்தில் அவருக்குப் பிரசவமோ, கருக்கலைப்போ அல்லது கருச்சிதைவோ ஏற்படவில்லை)`
- **Verified Back-Translation (After):** `Yes (she was not pregnant; and she did not recently have a delivery, abortion, or miscarriage)`
- **Clinical / Verbal Autopsy Rationale:** Insensitive active verb 'கருச்சிதைவு செய்யவில்லை' ('did not commit/perform a miscarriage') for spontaneous pregnancy loss; should be 'கருச்சிதைவு ஏற்படவில்லை'. (BT note: கருச்சிதைவு செய்யவில்லை/செய்தாள் uses active verb செய் ('did not do/perform a miscarriage') for spontaneous miscarriage.) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H257. `choice / YES_NO_DK_REF2/no / label`
- **Item:** `choice / YES_NO_DK_REF2/no / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `No (SHE WAS PREGNANT OR SHE RECENTLY DELIVERED, HAD AN ABORTION OR MISCARRIED)`
- **Previous Text:** `இல்லை (அவள் கர்ப்பமாக இருந்தாள் அல்லது சமீபத்தில் பிரசவம் ஆனாள், கருக்கலைப்பு செய்தாள் அல்லது கருச்சிதைவு செய்தாள்)`
- **Blind Back-Translation (Before):** `No (she was pregnant or recently delivered, had an abortion, or did/made a miscarriage)`
- **Corrected Text:** `இல்லை (அவர் கர்ப்பமாக இருந்தார் அல்லது சமீபத்தில் அவருக்குப் பிரசவம், கருக்கலைப்பு அல்லது கருச்சிதைவு ஏற்பட்டது)`
- **Verified Back-Translation (After):** `No (she was pregnant or recently had a delivery, abortion, or miscarriage)`
- **Clinical / Verbal Autopsy Rationale:** Insensitive active verb 'கருச்சிதைவு செய்தாள்' ('committed/performed a miscarriage') for spontaneous miscarriage; should be 'கருச்சிதைவு ஏற்பட்டது'. (BT note: கருச்சிதைவு செய்தாள் ('performed a miscarriage') and non-honorific ஆனாள்/செய்தாள்.) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H258. `choice / YES_NO_DK_REF2/ref / label`
- **Item:** `choice / YES_NO_DK_REF2/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்தேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்தேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H259. `choice / select_221/before_delivery / label`
- **Item:** `choice / select_221/before_delivery / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Before delivery`
- **Previous Text:** `டெலிவரிக்கு முன்`
- **Blind Back-Translation (Before):** `Before delivery`
- **Corrected Text:** `பிரசவத்திற்கு முன்`
- **Verified Back-Translation (After):** `Before delivery`
- **Clinical / Verbal Autopsy Rationale:** Unnecessary English loanword transliteration 'டெலிவரிக்கு முன்' where standard everyday Tamil 'பிரசவத்திற்கு முன்' exists. (BT note: Uses English loanword transliteration டெலிவரி ('delivery') instead of பிரசவம்.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H260. `choice / select_221/during_delivery / label`
- **Item:** `choice / select_221/during_delivery / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `During delivery`
- **Previous Text:** `டெலிவரி செய்யும் போது`
- **Blind Back-Translation (Before):** `While doing delivery / During delivery`
- **Corrected Text:** `பிரசவத்தின் போது`
- **Verified Back-Translation (After):** `During delivery`
- **Clinical / Verbal Autopsy Rationale:** Loanword phrase 'டெலிவரி செய்யும் போது' sounds like courier/parcel delivery instead of childbirth 'பிரசவத்தின் போது'! (BT note: டெலிவரி செய்யும் போது sounds like courier/food delivery ('while doing delivery') instead of பிரசவத்தின்போது!) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H261. `choice / select_221/after_delivery / label`
- **Item:** `choice / select_221/after_delivery / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `After delivery`
- **Previous Text:** `டெலிவரிக்குப் பிறகு`
- **Blind Back-Translation (Before):** `After delivery`
- **Corrected Text:** `பிரசவத்திற்குப் பிறகு`
- **Verified Back-Translation (After):** `After delivery`
- **Clinical / Verbal Autopsy Rationale:** Unnecessary English loanword transliteration 'டெலிவரிக்குப் பிறகு' instead of plain Tamil 'பிரசவத்திற்குப் பிறகு'. (BT note: Transliterated டெலிவரி.) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H262. `choice / select_306/pipe / label`
- **Item:** `choice / select_306/pipe / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Pipe`
- **Previous Text:** `குழாய்`
- **Blind Back-Translation (Before):** `Tube / Water pipe / Tap`
- **Corrected Text:** `புகைக்குழாய்`
- **Verified Back-Translation (After):** `Smoking pipe`
- **Clinical / Verbal Autopsy Rationale:** Bare 'குழாய்' means water pipe/tap rather than smoking pipe. (BT note: குழாய் normally means a water pipe/tap/tube rather than a tobacco smoking pipe (புகைக்குழாய்).) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H263. `choice / select_306/Ref / label`
- **Item:** `choice / select_306/Ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுக்கிறது`
- **Blind Back-Translation (Before):** `It refuses to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Neuter 'It refuses to answer'. (BT note: Neuter 3rd-person singular present tense மறுக்கிறது ('it refuses to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H264. `choice / select_322/homeopath / label`
- **Item:** `choice / select_322/homeopath / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Homeopath`
- **Previous Text:** `ஹோமியோபதி`
- **Blind Back-Translation (Before):** `Homeopathy`
- **Corrected Text:** `ஹோமியோபதி மருத்துவர்`
- **Verified Back-Translation (After):** `Homeopathic doctor`
- **Clinical / Verbal Autopsy Rationale:** Category error: 'ஹோமியோபதி' names the medical system ('Homeopathy') rather than the practitioner ('ஹோமியோபதி மருத்துவர்' = Homeopath). (BT note: ஹோமியோபதி is the system ('Homeopathy') rather than the practitioner ('Homeopath' ஹோமியோபதி மருத்துவர்).) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H265. `choice / select_322/govment_health_center_or_clinic / label`
- **Item:** `choice / select_322/govment_health_center_or_clinic / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Government health center or clinic`
- **Previous Text:** `அரசு சுகாதார மையம் அல்லது மருத்துவமனை`
- **Blind Back-Translation (Before):** `Government health center or hospital`
- **Corrected Text:** `அரசு சுகாதார மையம் அல்லது கிளினிக் (மருந்தகம்)`
- **Verified Back-Translation (After):** `Government health centre or clinic (dispensary)`
- **Clinical / Verbal Autopsy Rationale:** Conflates 'clinic' with 'hospital' ('மருத்துவமனை'), blurring distinction from sibling option 'Government hospital' ('அரசு மருத்துவமனை'). (BT note: Translates 'clinic' as மருத்துவமனை ('hospital').) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H266. `choice / select_322/community_based_pract_system / label`
- **Item:** `choice / select_322/community_based_pract_system / label`
- **Source:** `imported` *(newly diagnosed in full audit)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Community-based practitioner associated with health system`
- **Previous Text:** `சுகாதார அமைப்புடன் தொடர்புடைய சமூக அடிப்படையிலான மருத்துவர்`
- **Blind Back-Translation (Before):** `Community-based doctor associated with the health system`
- **Corrected Text:** `சுகாதாரத் துறையுடன் இணைந்த சமூக சுகாதாரப் பணியாளர் (ஆஷா / கிராம சுகாதாரச் செவிலியர்)`
- **Verified Back-Translation (After):** `Community health worker linked to the health system (ASHA / Village Health Nurse)`
- **Clinical / Verbal Autopsy Rationale:** Overstates 'Community-based practitioner' (e.g. ASHA/ANM/community health worker) as 'மருத்துவர்' ('physician/doctor') instead of 'சமூக சுகாதாரப் பணியாளர்'. (BT note: மருத்துவர் ('doctor/physician') overstates 'community-based practitioner' (e.g., ASHA/community health worker).) VA impact: Aligns clinical phrasing, tense, and register with standard WHO 2022 VA interviewer delivery.

### H267. `choice / select_322/ref / label`
- **Item:** `choice / select_322/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்துவிட்டது`
- **Blind Back-Translation (Before):** `It refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Neuter 'It refused to answer'. (BT note: Neuter 3rd-person singular past tense மறுத்துவிட்டது ('it refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H268. `choice / select_502/wheezing / label`
- **Item:** `choice / select_502/wheezing / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Wheezing`
- **Previous Text:** `மூச்சுத்திணறல்`
- **Blind Back-Translation (Before):** `Breathlessness / Suffocation`
- **Corrected Text:** `மூச்சிரைப்பு (மூச்சு விடும்போது விசில் போன்ற சத்தம்)`
- **Verified Back-Translation (After):** `Wheezing (whistling-like sound when breathing)`
- **Clinical / Verbal Autopsy Rationale:** Translated 'Wheezing' as 'மூச்சுத்திணறல்' (breathlessness). (BT note: மூச்சுத்திணறல் means general breathlessness/suffocation rather than whistling 'wheezing' (மூச்சிரைப்பு)!) VA impact: Eliminates a high-risk semantic shift or homonym error that could alter respondent comprehension and bias VA interview data.

### H269. `choice / select_502/ref / label`
- **Item:** `choice / select_502/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் சொல்ல மறுத்துவிட்டேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்துவிட்டேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.

### H270. `choice / select_530/Self_mother / label`
- **Item:** `choice / select_530/Self_mother / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Self (the mother)`
- **Previous Text:** `சுய (தாய்)`
- **Blind Back-Translation (Before):** `Self (mother)`
- **Corrected Text:** `தானாகவே (தாயே)`
- **Verified Back-Translation (After):** `By herself (mother herself)`
- **Clinical / Verbal Autopsy Rationale:** Broken calque 'சுய (தாய்)' for 'Self (the mother)' as birth attendant. (BT note: சுய (தாய்) uses Sanskritic prefix சுய ('self-') rather than தாயே (தானாகவே).) VA impact: Improves spoken Tamil naturalness, terminology consistency, and interviewer readability across the instrument.

### H271. `choice / units_4/ref / label`
- **Item:** `choice / units_4/ref / label`
- **Source:** `imported` *(refined from prior 164-item human list)*
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `பதில் அளிக்க மறுத்தேன்`
- **Blind Back-Translation (Before):** `I refused to answer`
- **Corrected Text:** `பதிலளிக்க மறுத்தார்`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** 1st-person 'I refused to answer'. (BT note: 1st-person singular past tense மறுத்தேன் ('I refused to answer').) VA impact: Standardizes refusal options to 3rd-person past tense ('பதிலளிக்க மறுத்தார்') matching the interviewer-administered context so options never read as the interviewer or an object refusing.


---

## Addendum: Canonical Option-Set Unification Pass (`+28` Human, `+6` Machine)

Following the owner's rule (*"reused option sets should be corrected just once"*), an additional canonicalization pass unified remaining variant drift across reused Tamil choice option sets:

| Option Set (`choice\|*\|label`) | Occurrences | Before | Canonical Tamil Form | Newly Added Fixes |
| --- | ---: | --- | --- | --- |
| `Refused to answer` | 39 | 5 variants (`பதிலளிக்க மறுத்தார்`, `பதில் அளிக்க மறுத்துவிட்டார்`, `பதில் அளிக்க மறுக்கிறார்`, `பதில் அளிக்க மறுத்தார்`, `பதில் சொல்ல மறுத்துவிட்டார்`) | `பதிலளிக்க மறுத்தார்` | Unifies remaining imported choices |
| `Doesn't know` / `Don't know` / `Don’t know` | 46 | 2 variants (`தெரியாது` 29 vs `தெரியவில்லை` 17) | `தெரியாது` | Unifies remaining imported + machine choices |
| `Hours` | 7 | 2 variants (`மணி நேரம்` 5 vs `மணிநேரங்கள்` 2) | `மணி நேரம்` | Unifies remaining imported + machine choices |
| `Wheezing` | 2 | 2 variants (short vs expanded respiratory gloss) | `மூச்சிரைப்பு (மூச்சு விடும்போது விசில் போன்ற சத்தம்)` | Unifies `select_501/wheezing` & `select_502/wheezing` |

- **Updated totals:** **`99`** machine fixes in dev DB (`ta_machine_fixes.json`) + **`299`** human corrections queued (`ta_human_corrections.json`) = **`398`** total (`apply-corrections WHO_2022_VA resource/linguistic_validation_2026_12_12/ta_human_corrections.json` dry-run: `would apply 299, already 0, skipped (changed since) 0, failed 0`).
- **Post-unification verification:** `distinct_variants == 1` verified across `Yes` (5/5), `No` (6/6), `Doesn't know` + `Don't know` (46/46), `Refused to answer` (39/39), `Prefer not to say` (4/4), `Days` (13/13), `Months` (11/11), `Years` (6/6), `Hours` (7/7), `Minutes` (4/4), `Others` (4/4), `Wheezing` (2/2).
