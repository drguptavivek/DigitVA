# Thai (`th`) WHO 2022 VA Linguistic Validation — Corrections & Rationale

- **Instrument:** `WHO_2022_VA`
- **Locale:** `th` (Thai) — SEAR Wave 4 / 11
- **Validation Date:** `2026-12-13`
- **Scope:** Complete row-by-row audit record of all **340** modified items out of **1,633** reference items (**330** modified pre-fix discrepancies + **10** Rule #33 / living-checklist consistency alignment rows: `Id10070|hint`, `Id10072|hint`, `Id10167_a|hint`, `Id10167_c|constraint_message`, `Id10182_b|constraint_message`, `Id10197_a|hint`, `Id10208|guidance_hint`, `Id10413|hint`, `Id10463|hint`, `Id10467|hint`; note `5` `discrepancies.json` items — `Id10010c|hint` literal `"NA"` sentinel, `comment|label` `(comment)` code prefix per Section 6.1, and `Id10154_b|constraint_message`, `Id10179_1|hint`, `Id10190_b|constraint_message` canonical Rule #33 anchors — already matched target verbatim in dev DB with `0` edits required; **340 / 340** modified items passed post-fix blind back-translation in `verified_after_bt.json`; **0** missing items).
- **Source Separation & DB State:**
  - **Part 1 — Machine Draft Fixes Applied (`source = machine`):** **340** items (**330** modified discrepancies + **10** alignment rows) updated directly in dev DB `MapInstrumentTranslations` (backed up in `db_backup_th.json`; `MasInstrumentLocales` remains `draft`, `is_active=False`, `version=0`; verified 1,633/1,633 machine rows pass `validate_translation_text`, `script_ok('th')`, `0` unassigned `Cn` codepoints, `0` Thai digits `๐-๙`, `0` stray Latin tokens outside code prefixes `mother_deliv`/`neonatal_childB`/`comment`/literal `"NA"`, `${...}` and HTML tag parity, `(1a)-(1d)` parity, `0` duplicated `การสัมภาษณ์ การสัมภาษณ์`, and `distinct_variants == 1` except intentional `Child` `ลูก` vs `เด็ก` sense split; source manifest: [`th_machine_fixes.json`](./th_machine_fixes.json)).
  - **Part 2 — Queued Human/Site Corrections (`source = imported / edited`):** **0** items (all `1,633` Thai rows in dev DB are `machine`-drafted; [`th_human_corrections.json`](./th_human_corrections.json) is empty `[]`, and `apply-corrections WHO_2022_VA` dry-run passes: `would apply 0, already 0, skipped (changed since) 0, failed 0`).
- **Post-Fix Verification:** **340 / 340** items verified `PASS` in blinded post-fix back-translation (**45** clinical/obstetric/tobacco/MCCOD/social-group/Say-It-Aloud `machine` items flagged `needs_native_clinician_check=true` for native Thai clinician sign-off prior to promotion out of `draft`).

## Summary Counts

| Group | Total Items | Pass (Pre-Fix) | Pre-Fix Defects | `CRITICAL_SEMANTIC` | `CLINICAL_VA_CONTEXT` | `MECHANICAL_DEFECT` | `GLOSSARY_REGISTER` | Total Fixes (incl. Alignments) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Machine (`machine`) — Applied in Dev DB | 1,633 | 1,298 (79.49%) | 335* | 87 | 65 | 74 | 109 | **340** *(330 modified + 10 alignments)* |
| Human (`imported` / `edited`) — Queued | 0 | — | 0 | 0 | 0 | 0 | 0 | **0** (`[]`) |
| **Total (`th`)** | **1,633** | **1,298 (79.49%)** | **335*** | **87** | **65** | **74** | **109** | **340** *(340/340 verified)* |

> *\*`Id10010c|hint` (`"NA"` literal sentinel), `comment|label` (`(comment)` code prefix per Section 6.1), and Rule #33 canonical anchors `Id10154_b|constraint_message`, `Id10179_1|hint`, `Id10190_b|constraint_message` (`machine`) were flagged in `discrepancies.json` but required `0` edits in dev DB. Meanwhile, `10` consistency/Rule #33 alignment rows (`Id10070|hint`, `Id10072|hint`, `Id10167_a|hint`, `Id10167_c|constraint_message`, `Id10182_b|constraint_message`, `Id10197_a|hint`, `Id10208|guidance_hint`, `Id10413|hint`, `Id10463|hint`, `Id10467|hint`) were updated alongside the `330` modified discrepancies for **340** total fixes (`87` `CRITICAL_SEMANTIC`, `75` `CLINICAL_VA_CONTEXT`, `72` `MECHANICAL_DEFECT`, `106` `GLOSSARY_REGISTER`), all **340 / 340** verified `PASS` in `verified_after_bt.json`.*

## Part 1: Machine Draft Fixes Applied (`source = machine`, 340 items)

### M1. `choice / HEALTH_COVERAGE/government_scheme / label`
- **Item:** `choice / HEALTH_COVERAGE/government_scheme / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `A government health scheme (Ayushman Bharat PM-JAY or a state scheme)`
- **Previous Text:** `โครงการสุขภาพของรัฐ (Ayushman Bharat PM-JAY ซึ่งเป็นโครงการประกันสุขภาพของรัฐบาลอินเดีย หรือโครงการของรัฐ/แคว้น)`
- **Blind Back-Translation (Before):** `Government health scheme (Ayushman Bharat PM-JAY, which is an Indian government health insurance scheme, or a state/province scheme)`
- **Corrected Text:** `โครงการสุขภาพของรัฐ (อายุชมาน ภารัต พีเอ็ม-เจย์ ซึ่งเป็นโครงการประกันสุขภาพของรัฐบาลอินเดีย หรือโครงการของรัฐ/แคว้น)`
- **Verified Back-Translation (After):** `Government health scheme (Ayushman Bharat PM-JAY, which is an Indian government health insurance scheme, or state/province scheme)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Ayushman, Bharat, PM-JAY` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'Ayushman Bharat PM-JAY' retained.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M2. `choice / SOCIAL_GROUP/obc / label`
- **Item:** `choice / SOCIAL_GROUP/obc / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Other Backward Class (OBC)`
- **Previous Text:** `ชนชั้นล้าหลังอื่น ๆ (Other Backward Class - OBC) [กลุ่มวรรณะที่ด้อยโอกาสทางสังคมและการศึกษา ตามที่รัฐบาลอินเดียกำหนด]`
- **Blind Back-Translation (Before):** `Other backward classes (Other Backward Class - OBC) [caste group socially and educationally disadvantaged as designated by the Indian government]`
- **Corrected Text:** `กลุ่มประชากรด้อยโอกาสอื่น ๆ (โอบีซี) [กลุ่มวรรณะที่ด้อยโอกาสทางสังคมและการศึกษา ตามที่รัฐบาลอินเดียกำหนด]`
- **Verified Back-Translation (After):** `Other disadvantaged population groups (OBC) [socially and educationally disadvantaged caste groups as defined by the Government of India]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Other, Backward, Class, OBC` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin '(Other Backward Class - OBC)' retained.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M3. `choice / SOCIAL_GROUP/ref / label`
- **Item:** `choice / SOCIAL_GROUP/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Prefer not to say`
- **Previous Text:** `ไม่ต้องการบอก`
- **Blind Back-Translation (Before):** `Do not want to tell / Prefer not to say`
- **Corrected Text:** `ไม่ขอตอบ`
- **Verified Back-Translation (After):** `Prefer not to answer`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (4x choice|label, 2 variants): standardize to canonical Thai phrasing (`ไม่ขอตอบ`). (BT note: Uses 'ไม่ต้องการบอก' (contrast 'ไม่ขอตอบ' in EQUITY_YES_NO_DK_REF/ref and HEALTH_COVERAGE/ref).)

### M4. `choice / SOCIAL_GROUP/sc / label`
- **Item:** `choice / SOCIAL_GROUP/sc / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Scheduled Caste (SC)`
- **Previous Text:** `วรรณะที่ขึ้นทะเบียน (Scheduled Caste - SC) [กลุ่มวรรณะที่ถูกกีดกันทางสังคมมาแต่เดิม ตามที่รัฐบาลอินเดียกำหนด]`
- **Blind Back-Translation (Before):** `Registered caste (Scheduled Caste - SC) [caste group historically socially marginalized as designated by the Indian government]`
- **Corrected Text:** `วรรณะที่ขึ้นทะเบียน (เอสซี) [กลุ่มวรรณะที่ถูกกีดกันทางสังคมมาแต่เดิม ตามที่รัฐบาลอินเดียกำหนด]`
- **Verified Back-Translation (After):** `Scheduled Caste (SC) [caste groups traditionally marginalized socially, as defined by the Government of India]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Scheduled, Caste, SC` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin '(Scheduled Caste - SC)' retained.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M5. `choice / SOCIAL_GROUP/st / label`
- **Item:** `choice / SOCIAL_GROUP/st / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Scheduled Tribe (ST), including PVTG`
- **Previous Text:** `ชนเผ่าที่ขึ้นทะเบียน (Scheduled Tribe - ST) รวมถึงกลุ่มชนเผ่าเปราะบางเป็นพิเศษ (PVTG) [กลุ่มชนเผ่าพื้นเมืองที่รัฐบาลอินเดียกำหนดให้การดูแลเป็นพิเศษ]`
- **Blind Back-Translation (Before):** `Registered tribe (Scheduled Tribe - ST) including particularly vulnerable tribal groups (PVTG) [indigenous tribal groups designated by the Indian government for special care]`
- **Corrected Text:** `ชนเผ่าที่ขึ้นทะเบียน (เอสที) รวมถึงกลุ่มชนเผ่าเปราะบางเป็นพิเศษ (พีวีทีจี) [กลุ่มชนเผ่าพื้นเมืองที่รัฐบาลอินเดียกำหนดให้การดูแลเป็นพิเศษ]`
- **Verified Back-Translation (After):** `Scheduled Tribe (ST) including Particularly Vulnerable Tribal Groups (PVTG) [indigenous tribal groups designated by the Government of India for special care]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Scheduled, Tribe, ST, PVTG` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin '(Scheduled Tribe - ST)' and '(PVTG)' retained.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M6. `choice / VULNERABLE_GROUP/poverty_programme / label`
- **Item:** `choice / VULNERABLE_GROUP/poverty_programme / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Enrolled in the national poverty or food-security programme (AAY or priority household ration card)`
- **Previous Text:** `ลงทะเบียนในโครงการช่วยเหลือผู้ยากจนหรือความมั่นคงทางอาหารของประเทศ (บัตรปันส่วนอาหาร AAY หรือบัตรปันส่วนของครัวเรือนกลุ่มที่ได้รับสิทธิ์ก่อน) [บัตรรับข้าวของหรืออาหารราคาถูกจากรัฐสำหรับครอบครัวยากจน]`
- **Blind Back-Translation (Before):** `Registered in a national poverty relief or food security programme (AAY food ration card or priority household ration card) [card for receiving subsidized goods or food from the state for poor families]`
- **Corrected Text:** `ลงทะเบียนในโครงการช่วยเหลือผู้ยากจนหรือความมั่นคงทางอาหารของประเทศ (บัตรปันส่วนอาหารเอเอยาย หรือบัตรปันส่วนของครัวเรือนกลุ่มที่ได้รับสิทธิ์ก่อน) [บัตรรับข้าวของหรืออาหารราคาถูกจากรัฐสำหรับครอบครัวยากจน]`
- **Verified Back-Translation (After):** `Enrolled in a national poverty assistance or food security programme (AAY ration card or priority household ration card) [card to receive cheap goods or food from the state for poor families]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `AAY` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'AAY' retained.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M7. `choice / VULNERABLE_GROUP/ref / label`
- **Item:** `choice / VULNERABLE_GROUP/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Prefer not to say`
- **Previous Text:** `ไม่ต้องการบอก`
- **Blind Back-Translation (Before):** `Do not want to tell / Prefer not to say`
- **Corrected Text:** `ไม่ขอตอบ`
- **Verified Back-Translation (After):** `Prefer not to answer`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (4x choice|label, 2 variants): standardize to canonical Thai phrasing (`ไม่ขอตอบ`). (BT note: Uses 'ไม่ต้องการบอก'.)

### M8. `choice / YES_NO/no / label`
- **Item:** `choice / YES_NO/no / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `No`
- **Previous Text:** `ไม่`
- **Blind Back-Translation (Before):** `No`
- **Corrected Text:** `ไม่ใช่`
- **Verified Back-Translation (After):** `No`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x choice|label, 3 variants): standardize to canonical Thai phrasing (`ไม่ใช่`). (BT note: Uses 'ไม่' whereas YES_NO_DK_REF/no uses 'ไม่ใช่'.)

### M9. `choice / YES_NO_REF/no / label`
- **Item:** `choice / YES_NO_REF/no / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `No`
- **Previous Text:** `ไม่ทราบ`
- **Blind Back-Translation (Before):** `Not known / Don't know`
- **Corrected Text:** `ไม่ใช่`
- **Verified Back-Translation (After):** `No`
- **Clinical / Verbal Autopsy Rationale:** Semantic collision with `Don't know` + Rule #33 drift: translates `'No'` as `'ไม่ทราบ'` ('don't know'), erasing the distinction between negative `'No'` (`'ไม่ใช่'`) and `'Doesn't know'` (`'ไม่ทราบ'`), and mismatches `md_available`/`ds_available`. (BT note: Translates 'No' specifically as 'ไม่ทราบ' ('Not known' / identical to 'Don't know'!).)

### M10. `choice / YES_NO_REF/yes / label`
- **Item:** `choice / YES_NO_REF/yes / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Yes`
- **Previous Text:** `ทราบ`
- **Blind Back-Translation (Before):** `Known`
- **Corrected Text:** `ใช่`
- **Verified Back-Translation (After):** `Yes`
- **Clinical / Verbal Autopsy Rationale:** Choice label mismatch + Rule #33 drift: translates `'Yes'` as `'ทราบ'` ('know'), which fails to fit questions `md_available`/`ds_available` ('Are medical documents/death summary available?') and diverges from canonical `'ใช่'`. (BT note: Translates 'Yes' specifically as 'ทราบ' ('Known') — works for Id10020/Id10022 ('ทราบ...หรือไม่') but check if YES_NO_REF is reused on any non-'ทราบ' question!)

### M11. `choice / sas01/3 / label`
- **Item:** `choice / sas01/3 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Ayushman Bharat`
- **Previous Text:** `อายุชมานภารัต (Ayushman Bharat – โครงการประกันสุขภาพของรัฐบาลอินเดียสำหรับผู้มีรายได้น้อย)`
- **Blind Back-Translation (Before):** `Ayushman Bharat (Ayushman Bharat – Indian government health insurance project for low-income people)`
- **Corrected Text:** `อายุชมาน ภารัต (โครงการประกันสุขภาพของรัฐบาลอินเดียสำหรับผู้มีรายได้น้อย)`
- **Verified Back-Translation (After):** `Ayushman Bharat (Indian government health insurance scheme for low-income people)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Ayushman, Bharat` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'Ayushman Bharat' retained inside parentheses.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M12. `choice / sas01/5 / label`
- **Item:** `choice / sas01/5 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Employee based(ESI/CGHS/Others)`
- **Previous Text:** `สวัสดิการตามการจ้างงาน (ESI/CGHS/อื่นๆ – ประกันสุขภาพหรือสวัสดิการรักษาพยาบาลของลูกจ้างและข้าราชการ)`
- **Blind Back-Translation (Before):** `Employment-based welfare (ESI/CGHS/others – health insurance or medical welfare for employees and civil servants)`
- **Corrected Text:** `สวัสดิการตามการจ้างงาน (อีเอสไอ/ซีจีเอชเอส/อื่น ๆ – ประกันสุขภาพหรือสวัสดิการรักษาพยาบาลของลูกจ้างและข้าราชการ)`
- **Verified Back-Translation (After):** `Employment-based benefits (ESI/CGHS/others – health insurance or medical treatment benefits for employees and civil servants)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ESI/CGHS/` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'ESI/CGHS' retained.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M13. `choice / sas02/6 / label`
- **Item:** `choice / sas02/6 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Others`
- **Previous Text:** `อื่นๆ`
- **Blind Back-Translation (Before):** `Other`
- **Corrected Text:** `อื่น ๆ`
- **Verified Back-Translation (After):** `Other`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (4x choice|label, 2 variants): standardize to canonical Thai phrasing (`อื่น ๆ`). (BT note: Spelled 'อื่นๆ' without space.)

### M14. `choice / sas03/6 / label`
- **Item:** `choice / sas03/6 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Others`
- **Previous Text:** `อื่นๆ`
- **Blind Back-Translation (Before):** `Other`
- **Corrected Text:** `อื่น ๆ`
- **Verified Back-Translation (After):** `Other`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (4x choice|label, 2 variants): standardize to canonical Thai phrasing (`อื่น ๆ`). (BT note: Spelled 'อื่นๆ' without space.)

### M15. `choice / sas04/4 / label`
- **Item:** `choice / sas04/4 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Others`
- **Previous Text:** `อื่นๆ`
- **Blind Back-Translation (Before):** `Other`
- **Corrected Text:** `อื่น ๆ`
- **Verified Back-Translation (After):** `Other`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (4x choice|label, 2 variants): standardize to canonical Thai phrasing (`อื่น ๆ`). (BT note: Spelled 'อื่นๆ' without space.)

### M16. `choice / sas07/1 / label`
- **Item:** `choice / sas07/1 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Lack of facility`
- **Previous Text:** `ไม่มีสถานพยาบาล`
- **Blind Back-Translation (Before):** `No healthcare facility`
- **Corrected Text:** `ขาดแคลนอุปกรณ์หรือสิ่งอำนวยความสะดวกทางการแพทย์ในสถานพยาบาล`
- **Verified Back-Translation (After):** `Lack of medical equipment or facilities at the health facility`
- **Clinical / Verbal Autopsy Rationale:** Inaccurate clinical referral reason: `'ไม่มีสถานพยาบาล'` means 'no healthcare facility exists' rather than lack of medical equipment/facilities at the referring facility (`'ขาดแคลนอุปกรณ์/สิ่งอำนวยความสะดวกทางการแพทย์'`). (BT note: 'ไม่มีสถานพยาบาล' literally means 'no hospital/healthcare facility' rather than 'lack of treatment facilities/equipment' at that hospital!)

### M17. `choice / select_18/other / label`
- **Item:** `choice / select_18/other / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Other`
- **Previous Text:** `อื่นๆ`
- **Blind Back-Translation (Before):** `Other`
- **Corrected Text:** `อื่น ๆ`
- **Verified Back-Translation (After):** `Other`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (8x choice|label, 2 variants): standardize to canonical Thai phrasing (`อื่น ๆ`). (BT note: Spelled 'อื่นๆ' without space (contrast 'ความสัมพันธ์อื่น ๆ' with space).)

### M18. `choice / select_299/Ref / label`
- **Item:** `choice / select_299/Ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `ไม่ยอมตอบ`
- **Blind Back-Translation (Before):** `Unwilling to answer / Refused to answer`
- **Corrected Text:** `ปฏิเสธที่จะตอบ`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (39x choice|label, 2 variants): standardize to canonical Thai phrasing (`ปฏิเสธที่จะตอบ`). (BT note: Uses 'ไม่ยอมตอบ' instead of 'ปฏิเสธที่จะตอบ' (Rule #33 variant).)

### M19. `choice / select_306/Ref / label`
- **Item:** `choice / select_306/Ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `ไม่ยอมตอบ`
- **Blind Back-Translation (Before):** `Unwilling to answer / Refused to answer`
- **Corrected Text:** `ปฏิเสธที่จะตอบ`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (39x choice|label, 2 variants): standardize to canonical Thai phrasing (`ปฏิเสธที่จะตอบ`). (BT note: Uses 'ไม่ยอมตอบ' instead of 'ปฏิเสธที่จะตอบ' (Rule #33 variant).)

### M20. `choice / select_32/Ref / label`
- **Item:** `choice / select_32/Ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `ไม่ยอมตอบ`
- **Blind Back-Translation (Before):** `Unwilling to answer / Refused to answer`
- **Corrected Text:** `ปฏิเสธที่จะตอบ`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (39x choice|label, 2 variants): standardize to canonical Thai phrasing (`ปฏิเสธที่จะตอบ`). (BT note: Uses 'ไม่ยอมตอบ' whereas other Ref choices use 'ปฏิเสธที่จะตอบ' (Rule #33 variant).)

### M21. `choice / select_502/wheezing / label`
- **Item:** `choice / select_502/wheezing / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Wheezing`
- **Previous Text:** `หายใจมีเสียงหวีด`
- **Blind Back-Translation (Before):** `Breathing with a whistling/wheezing sound`
- **Corrected Text:** `การหายใจมีเสียงหวีด วี้ด (มักเป็นตอนหายใจออก)`
- **Verified Back-Translation (After):** `Breathing with a whistling/wheezing sound (usually when exhaling)`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x choice|label, 2 variants): standardize to canonical Thai phrasing (`การหายใจมีเสียงหวีด วี้ด (มักเป็นตอนหายใจออก)`). [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M22. `choice / units_3/ref / label`
- **Item:** `choice / units_3/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `ไม่ยอมตอบ`
- **Blind Back-Translation (Before):** `Unwilling to answer / Refused to answer`
- **Corrected Text:** `ปฏิเสธที่จะตอบ`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (39x choice|label, 2 variants): standardize to canonical Thai phrasing (`ปฏิเสธที่จะตอบ`). (BT note: Uses 'ไม่ยอมตอบ' instead of 'ปฏิเสธที่จะตอบ' (Rule #33 variant).)

### M23. `choice / units_4/ref / label`
- **Item:** `choice / units_4/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `ไม่ยอมตอบ`
- **Blind Back-Translation (Before):** `Unwilling to answer / Refused to answer`
- **Corrected Text:** `ปฏิเสธที่จะตอบ`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (39x choice|label, 2 variants): standardize to canonical Thai phrasing (`ปฏิเสธที่จะตอบ`). (BT note: Uses 'ไม่ยอมตอบ' instead of 'ปฏิเสธที่จะตอบ' (Rule #33 variant).)

### M24. `choice / units_5/ref / label`
- **Item:** `choice / units_5/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `ไม่ยอมตอบ`
- **Blind Back-Translation (Before):** `Unwilling to answer / Refused to answer`
- **Corrected Text:** `ปฏิเสธที่จะตอบ`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (39x choice|label, 2 variants): standardize to canonical Thai phrasing (`ปฏิเสธที่จะตอบ`). (BT note: Uses 'ไม่ยอมตอบ' instead of 'ปฏิเสธที่จะตอบ' (Rule #33 variant).)

### M25. `question / Id10002 / guidance_hint`
- **Item:** `question / Id10002 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The answer to this question should be decided by the project office prior to the VA interview. The high mortality of HIV/AIDS is not based on a specific mortality of HIV in the study population, but on the regional mortality where the population is located. Typically, all countries in East and Southern Africa are classified as high mortality and the rest of the regions in AFRO, SEARO, WPRO and PAHO as low or very low mortality. HIGH corresponds to >1% of deaths, LOW around 0.1% and VERY LOW <0.01%. Filling in during the interview is not mandatory; the project office may make this question hidden to the interviewers.</span>`
- **Previous Text:** `<span style="color:blue">สำนักงานโครงการควรเป็นผู้ตัดสินคำตอบของคำถามนี้ก่อนการสัมภาษณ์ VA อัตราการเสียชีวิตสูงจากเอชไอวี/เอดส์ ไม่ได้ดูจากการเสียชีวิตจากเอชไอวีโดยเฉพาะในกลุ่มประชากรที่ศึกษา แต่ดูจากอัตราการเสียชีวิตของภูมิภาคที่กลุ่มประชากรนั้นอาศัยอยู่ โดยทั่วไป ทุกประเทศในแอฟริกาตะวันออกและแอฟริกาใต้จัดเป็นอัตราการเสียชีวิตสูง ส่วนภูมิภาคที่เหลือใน AFRO, SEARO, WPRO และ PAHO จัดเป็นอัตราการเสียชีวิตต่ำหรือต่ำมาก "สูง" หมายถึงมากกว่า >1% ของการเสียชีวิตทั้งหมด "ต่ำ" ประมาณ 0.1% และ "ต่ำมาก" คือ <0.01% ไม่จำเป็นต้องกรอกระหว่างการสัมภาษณ์ สำนักงานโครงการอาจซ่อนคำถามนี้ไม่ให้ผู้สัมภาษณ์เห็นก็ได้</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The project office should decide the answer to this question before the VA interview. High mortality from HIV/AIDS is not judged strictly by HIV deaths within the studied population group, but by the mortality rate of the region where that population lives. Generally, all countries in East Africa and Southern Africa [or South Africa: แอฟริกาใต้] are classified as high mortality, while the remaining regions in AFRO, SEARO, WPRO, and PAHO are classified as low or very low mortality. "High" means more than >1% of all deaths, "Low" is about 0.1%, and "Very low" is <0.01%. This does not need to be filled in during the interview; the project office may hide this question from the interviewer.</span>`
- **Corrected Text:** `<span style="color:blue">สำนักงานโครงการควรเป็นผู้ตัดสินคำตอบของคำถามนี้ก่อนการสัมภาษณ์หาสาเหตุการเสียชีวิต อัตราการเสียชีวิตสูงจากเอชไอวี/เอดส์ ไม่ได้ดูจากการเสียชีวิตจากเอชไอวีโดยเฉพาะในกลุ่มประชากรที่ศึกษา แต่ดูจากอัตราการเสียชีวิตของภูมิภาคที่กลุ่มประชากรนั้นอาศัยอยู่ โดยทั่วไป ทุกประเทศในแอฟริกาตะวันออกและแอฟริกาตอนใต้จัดเป็นอัตราการเสียชีวิตสูง ส่วนภูมิภาคที่เหลือใน แอฟโร, เซียโร, ดับเบิลยูโปร และพาโฮ (ภูมิภาคขององค์การอนามัยโลก) จัดเป็นอัตราการเสียชีวิตต่ำหรือต่ำมาก "สูง" หมายถึงมากกว่า 1% ของการเสียชีวิตทั้งหมด "ต่ำ" ประมาณ 0.1% และ "ต่ำมาก" คือ <0.01% ไม่จำเป็นต้องกรอกระหว่างการสัมภาษณ์ สำนักงานโครงการอาจซ่อนคำถามนี้ไม่ให้ผู้สัมภาษณ์เห็นก็ได้</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The project office should decide the answer to this question before the interview to determine the cause of death. High mortality rate from HIV/AIDS is not judged by HIV deaths specifically in the study population, but by the mortality rate of the region where that population lives. In general, all countries in East Africa and Southern Africa are classified as high mortality, while the remaining regions in AFRO, SEARO, WPRO and PAHO (WHO regions) are classified as low or very low mortality. "High" means more than 1% of all deaths, "low" is about 0.1%, and "very low" is <0.01%. It does not need to be filled in during the interview; the project office may hide this question from interviewers.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA, AFRO, SEARO, WPRO, PAHO` inside Thai-script string; localize/transliterate into Thai script. (BT note: แอฟริกาใต้ literally means 'South Africa' (country) or 'Southern Africa' (usually แอฟริกาตอนใต้). Also redundant 'มากกว่า >1%' ('more than >1%').)

### M26. `question / Id10002 / label`
- **Item:** `question / Id10002 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10002) [Is this a region of high HIV/AIDS mortality?]`
- **Previous Text:** `(Id10002) [พื้นที่นี้เป็นภูมิภาคที่มีการเสียชีวิตจากเอชไอวี/เอดส์สูงหรือไม่]`
- **Blind Back-Translation (Before):** `(Id10002) [Is this area a region with high HIV/AIDS mortality?]`
- **Corrected Text:** `(Id10002) [ภูมิภาคนี้มีอัตราการเสียชีวิตจากเอชไอวี/เอดส์อยู่ในระดับใด]`
- **Verified Back-Translation (After):** `(Id10002) [What level is the HIV/AIDS mortality rate in this region]`
- **Clinical / Verbal Autopsy Rationale:** Yes/No question-frame mismatch with categorical `High / Low / Very low` options: `'(Id10002) [พื้นที่นี้เป็นภูมิภาคที่มีการเสียชีวิตจากเอชไอวี/เอดส์สูงหรือไม่]'` asks a Yes/No question instead of a level question (`'...อยู่ในระดับใด'` = what level is HIV/AIDS mortality). (BT note: Framed as Yes/No question ('...สูงหรือไม่') while choices are High/Low/Very low.)

### M27. `question / Id10003 / guidance_hint`
- **Item:** `question / Id10003 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The answer to this question should be decided by the project office prior to the VA interview. The high mortality of malaria is not based on a specific mortality of malaria in the study population, but on the regional prevalence where the population is located. Typically, all countries in East and Southern Africa are classified as high mortality and the rest of the regions in AFRO, SEARO, WPRO and PAHO as low or very low mortality. HIGH corresponds to more than 1% of deaths, LOW around 0.1% and VERY LOW <0.01%. Filling in during the interview is not mandatory; the project office may make this question hidden to the interviewers.</span>`
- **Previous Text:** `<span style="color:blue">สำนักงานโครงการควรเป็นผู้ตัดสินคำตอบของคำถามนี้ก่อนการสัมภาษณ์ VA อัตราการเสียชีวิตสูงจากมาลาเรีย (ไข้จับสั่น) ไม่ได้ดูจากการเสียชีวิตจากมาลาเรียโดยเฉพาะในกลุ่มประชากรที่ศึกษา แต่ดูจากอัตราการเกิดโรคของภูมิภาคที่กลุ่มประชากรนั้นอาศัยอยู่ โดยทั่วไป ทุกประเทศในแอฟริกาตะวันออกและแอฟริกาใต้จัดเป็นอัตราการเสียชีวิตสูง ส่วนภูมิภาคที่เหลือใน AFRO, SEARO, WPRO และ PAHO จัดเป็นอัตราการเสียชีวิตต่ำหรือต่ำมาก "สูง" หมายถึงมากกว่า 1% ของการเสียชีวิตทั้งหมด "ต่ำ" ประมาณ 0.1% และ "ต่ำมาก" คือ <0.01% ไม่จำเป็นต้องกรอกระหว่างการสัมภาษณ์ สำนักงานโครงการอาจซ่อนคำถามนี้ไม่ให้ผู้สัมภาษณ์เห็นก็ได้</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The project office should decide the answer to this question before the VA interview. High mortality from malaria (chills-and-shivering fever) is not judged strictly by malaria deaths within the studied population group, but by the disease incidence rate of the region where that population lives. Generally, all countries in East Africa and Southern Africa [แอฟริกาใต้ = South Africa] are classified as high mortality, while the remaining regions in AFRO, SEARO, WPRO, and PAHO are classified as low or very low mortality. "High" means more than 1% of all deaths, "Low" is about 0.1%, and "Very low" is <0.01%. This does not need to be filled in during the interview; the project office may hide this question from the interviewer.</span>`
- **Corrected Text:** `<span style="color:blue">สำนักงานโครงการควรเป็นผู้ตัดสินคำตอบของคำถามนี้ก่อนการสัมภาษณ์หาสาเหตุการเสียชีวิต อัตราการเสียชีวิตสูงจากมาลาเรีย (ไข้จับสั่น) ไม่ได้ดูจากการเสียชีวิตจากมาลาเรียโดยเฉพาะในกลุ่มประชากรที่ศึกษา แต่ดูจากอัตราการเกิดโรคของภูมิภาคที่กลุ่มประชากรนั้นอาศัยอยู่ โดยทั่วไป ทุกประเทศในแอฟริกาตะวันออกและแอฟริกาตอนใต้จัดเป็นอัตราการเสียชีวิตสูง ส่วนภูมิภาคที่เหลือใน แอฟโร, เซียโร, ดับเบิลยูโปร และพาโฮ (ภูมิภาคขององค์การอนามัยโลก) จัดเป็นอัตราการเสียชีวิตต่ำหรือต่ำมาก "สูง" หมายถึงมากกว่า 1% ของการเสียชีวิตทั้งหมด "ต่ำ" ประมาณ 0.1% และ "ต่ำมาก" คือ <0.01% ไม่จำเป็นต้องกรอกระหว่างการสัมภาษณ์ สำนักงานโครงการอาจซ่อนคำถามนี้ไม่ให้ผู้สัมภาษณ์เห็นก็ได้</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The project office should decide the answer to this question before the interview to determine the cause of death. High mortality rate from malaria (chills/shaking fever) is not judged by malaria deaths specifically in the study population, but by the disease incidence rate of the region where that population lives. In general, all countries in East Africa and Southern Africa are classified as high mortality, while the remaining regions in AFRO, SEARO, WPRO and PAHO (WHO regions) are classified as low or very low mortality. "High" means more than 1% of all deaths, "low" is about 0.1%, and "very low" is <0.01%. It does not need to be filled in during the interview; the project office may hide this question from interviewers.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA, AFRO, SEARO, WPRO, PAHO` inside Thai-script string; localize/transliterate into Thai script. (BT note: แอฟริกาใต้ usually means South Africa (country) rather than Southern Africa (แอฟริกาตอนใต้); also uses อัตราการเกิดโรค (disease incidence rate) in second sentence.)

### M28. `question / Id10003 / label`
- **Item:** `question / Id10003 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10003) [Is this a region of high malaria mortality?]`
- **Previous Text:** `(Id10003) [พื้นที่นี้เป็นภูมิภาคที่มีการเสียชีวิตจากมาลาเรีย (ไข้จับสั่น) สูงหรือไม่]`
- **Blind Back-Translation (Before):** `(Id10003) [Is this area a region with high malaria (chills/ague fever) mortality?]`
- **Corrected Text:** `(Id10003) [ภูมิภาคนี้มีอัตราการเสียชีวิตจากมาลาเรีย (ไข้จับสั่น) อยู่ในระดับใด]`
- **Verified Back-Translation (After):** `(Id10003) [What level is the malaria (chills/shaking fever) mortality rate in this region]`
- **Clinical / Verbal Autopsy Rationale:** Yes/No question-frame mismatch with categorical `High / Low / Very low` options: `'(Id10003) [พื้นที่นี้เป็นภูมิภาคที่มีการเสียชีวิตจากมาลาเรีย (ไข้จับสั่น) สูงหรือไม่]'` asks a Yes/No question instead of a level question (`'...อยู่ในระดับใด'`). (BT note: Framed as Yes/No question ('...สูงหรือไม่') while choices are High/Low/Very low.)

### M29. `question / Id10004 / label`
- **Item:** `question / Id10004 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10004) [During which season did (s)he die?]`
- **Previous Text:** `(Id10004) [เขา/เธอเสียชีวิตในช่วงฤดูอะไร?]`
- **Blind Back-Translation (Before):** `(Id10004) [In which season did he/she die?]`
- **Corrected Text:** `(Id10004) [ผู้เสียชีวิตเสียชีวิตในช่วงฤดูอะไร?]`
- **Verified Back-Translation (After):** `(Id10004) [During what season did the deceased die?]`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses 'เขา/เธอ' (he/she).)

### M30. `question / Id10007 / label`
- **Item:** `question / Id10007 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10007) What is the full name of VA respondent?`
- **Previous Text:** `(Id10007) ผู้ตอบแบบสอบถาม VA ชื่อและนามสกุลเต็มว่าอะไร?`
- **Blind Back-Translation (Before):** `(Id10007) What is the full first and last name of the VA respondent?`
- **Corrected Text:** `(Id10007) ผู้ตอบแบบสอบถามการสัมภาษณ์หาสาเหตุการเสียชีวิต ชื่อและนามสกุลเต็มว่าอะไร?`
- **Verified Back-Translation (After):** `(Id10007) What is the full first and last name of the respondent of the interview to determine the cause of death?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'VA' retained.)

### M31. `question / Id10007a / label`
- **Item:** `question / Id10007a / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10007a) [What is the sex of VA respondent?]`
- **Previous Text:** `(Id10007a) [ผู้ตอบแบบสอบถาม VA มีเพศอะไร?]`
- **Blind Back-Translation (Before):** `(Id10007a) [What is the sex of the VA respondent?]`
- **Corrected Text:** `(Id10007a) [ผู้ตอบแบบสอบถามการสัมภาษณ์หาสาเหตุการเสียชีวิต มีเพศอะไร?]`
- **Verified Back-Translation (After):** `(Id10007a) [What is the sex of the respondent of the interview to determine the cause of death?]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'VA' retained.)

### M32. `question / Id10007b / label`
- **Item:** `question / Id10007b / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10007b) What is the age of VA respondent?`
- **Previous Text:** `(Id10007b) ผู้ตอบแบบสอบถาม VA อายุเท่าไร?`
- **Blind Back-Translation (Before):** `(Id10007b) How old is the VA respondent?`
- **Corrected Text:** `(Id10007b) ผู้ตอบแบบสอบถามการสัมภาษณ์หาสาเหตุการเสียชีวิต อายุเท่าไร?`
- **Verified Back-Translation (After):** `(Id10007b) How old is the respondent of the interview to determine the cause of death?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'VA' retained.)

### M33. `question / Id10010 / guidance_hint`
- **Item:** `question / Id10010 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the name of the main VA interviewer here. The project office may add a list of interviewer names or recommend a standard format for reporting names (e.g. first name,surname).</span>`
- **Previous Text:** `<span style="color:blue">บันทึกชื่อผู้สัมภาษณ์ VA (การสัมภาษณ์เพื่อหาสาเหตุการเสียชีวิต) คนหลักที่นี่ สำนักงานโครงการอาจให้รายชื่อผู้สัมภาษณ์ หรือแนะนำรูปแบบมาตรฐานในการเขียนชื่อ (เช่น ชื่อ,นามสกุล)</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record the name of the main VA (interview to find the cause of death) interviewer here. The project office may provide a list of interviewers or recommend a standard format for writing names (e.g., First name,Last name).</span>`
- **Corrected Text:** `<span style="color:blue">บันทึกชื่อผู้สัมภาษณ์หลักของการสัมภาษณ์หาสาเหตุการเสียชีวิตที่นี่ สำนักงานโครงการอาจให้รายชื่อผู้สัมภาษณ์ หรือแนะนำรูปแบบมาตรฐานในการเขียนชื่อ (เช่น ชื่อ,นามสกุล)</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record the name of the primary interviewer of the interview to find the cause of death here. The project office may provide a list of interviewers, or recommend a standard format for writing the name (e.g., First name,Last name).</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script. Fix awkward phrase ผู้สัมภาษณ์ การสัมภาษณ์... คนหลัก. (BT note: VA parenthetically glossed as 'interview to find the cause of death'; example format is 'First name,Last name'.)

### M34. `question / Id10010 / label`
- **Item:** `question / Id10010 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10010) [Name of VA interviewer]`
- **Previous Text:** `(Id10010) [ชื่อผู้สัมภาษณ์ VA]`
- **Blind Back-Translation (Before):** `(Id10010) [Name of VA interviewer]`
- **Corrected Text:** `(Id10010) [ชื่อผู้สัมภาษณ์หาสาเหตุการเสียชีวิต]`
- **Verified Back-Translation (After):** `(Id10010) [Name of the cause-of-death interviewer]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'VA' retained.)

### M35. `question / Id10010a / guidance_hint`
- **Item:** `question / Id10010a / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the age in years of the main VA interviewer here. Once filled in ODK Collect, the answer to the field becomes pre-filled. The field is not associated with cause of death assignment; however, it is useful information to see how the VA system is working. If interviewers do not wish to answer, enter “99”.</span>`
- **Previous Text:** `<span style="color:blue">บันทึกอายุเป็นปีของผู้สัมภาษณ์หลักที่ทำการชันสูตรสาเหตุการตายด้วยวาจา (VA) ไว้ที่นี่ เมื่อกรอกใน ODK Collect แล้ว คำตอบในช่องนี้จะถูกกรอกไว้ล่วงหน้าให้อัตโนมัติ ช่องนี้ไม่เกี่ยวข้องกับการระบุสาเหตุการเสียชีวิต แต่เป็นข้อมูลที่มีประโยชน์ในการดูว่าระบบ VA ทำงานได้ดีแค่ไหน หากผู้สัมภาษณ์ไม่ประสงค์จะตอบ ให้ใส่ “99”</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record the age in years of the main interviewer conducting the verbal autopsy (VA) here. Once filled in ODK Collect, the answer in this field will be pre-filled automatically. This field is not related to determining the cause of death, but is useful information for seeing how well the VA system works. If the interviewer prefers not to answer, enter “99”.</span>`
- **Corrected Text:** `<span style="color:blue">บันทึกอายุเป็นปีของผู้สัมภาษณ์หลักที่ทำการชันสูตรสาเหตุการตายด้วยวาจา ไว้ที่นี่ เมื่อกรอกใน โอดีเค คอลเลกต์ แล้ว คำตอบในช่องนี้จะถูกกรอกไว้ล่วงหน้าให้อัตโนมัติ ช่องนี้ไม่เกี่ยวข้องกับการระบุสาเหตุการเสียชีวิต แต่เป็นข้อมูลที่มีประโยชน์ในการดูว่าระบบการสัมภาษณ์หาสาเหตุการเสียชีวิต ทำงานได้ดีแค่ไหน หากผู้สัมภาษณ์ไม่ประสงค์จะตอบ ให้ใส่ “99”</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record the age in years of the lead interviewer conducting the verbal autopsy here. Once entered in ODK Collect, the answer in this field will be pre-filled automatically. This field is not related to determining the cause of death, but is useful information for seeing how well the cause-of-death interview system works. If the interviewer does not wish to answer, enter “99”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA, ODK, Collect` inside Thai-script string; localize/transliterate into Thai script.

### M36. `question / Id10010a / label`
- **Item:** `question / Id10010a / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10010a) [Age of VA interviewer]`
- **Previous Text:** `(Id10010a) [อายุของผู้สัมภาษณ์ VA]`
- **Blind Back-Translation (Before):** `(Id10010a) [Age of VA interviewer]`
- **Corrected Text:** `(Id10010a) [อายุของผู้สัมภาษณ์หาสาเหตุการเสียชีวิต]`
- **Verified Back-Translation (After):** `(Id10010a) [Age of the cause-of-death interviewer]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'VA' retained.)

### M37. `question / Id10010b / guidance_hint`
- **Item:** `question / Id10010b / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the sex of the main VA interviewer as female, male or ambiguous/intersex. Once filled in ODK Collect, the answer to the field becomes pre-filled.</span>`
- **Previous Text:** `<span style="color:blue">บันทึกเพศของผู้สัมภาษณ์ VA หลักว่าเป็นหญิง ชาย หรือไม่ชัดเจน/อินเตอร์เซ็กซ์ (มีลักษณะทางเพศกำกวม) เมื่อกรอกใน ODK Collect แล้ว คำตอบในช่องนี้จะถูกกรอกไว้ล่วงหน้าให้อัตโนมัติ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record the sex of the main VA interviewer as female, male, or unclear/intersex (having ambiguous sexual characteristics). Once filled in ODK Collect, the answer in this field will be pre-filled automatically.</span>`
- **Corrected Text:** `<span style="color:blue">บันทึกเพศของผู้สัมภาษณ์หาสาเหตุการเสียชีวิต หลักว่าเป็นหญิง ชาย หรือไม่ชัดเจน/อินเตอร์เซ็กซ์ (มีลักษณะทางเพศกำกวม) เมื่อกรอกใน โอดีเค คอลเลกต์ แล้ว คำตอบในช่องนี้จะถูกกรอกไว้ล่วงหน้าให้อัตโนมัติ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record the sex of the lead cause-of-death interviewer as female, male, or indeterminate/intersex (having ambiguous sex characteristics). Once entered in ODK Collect, the answer in this field will be pre-filled automatically.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA, ODK, Collect` inside Thai-script string; localize/transliterate into Thai script.

### M38. `question / Id10010b / label`
- **Item:** `question / Id10010b / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10010b) [Sex of VA interviewer]`
- **Previous Text:** `(Id10010b) [เพศของผู้สัมภาษณ์ VA]`
- **Blind Back-Translation (Before):** `(Id10010b) [Sex of VA interviewer]`
- **Corrected Text:** `(Id10010b) [เพศของผู้สัมภาษณ์หาสาเหตุการเสียชีวิต]`
- **Verified Back-Translation (After):** `(Id10010b) [Sex of the cause-of-death interviewer]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'VA' retained.)

### M39. `question / Id10010c / guidance_hint`
- **Item:** `question / Id10010c / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record a unique identifier code for the main VA interviewer. The interviewer ID can have numbers and letters. The kinds of IDs used for VA interviewers varies by sites. The project office should maintain a listing of the interviewer names and unique identifier codes.Once filled in ODK Collect, the answer to the field becomes pre-filled. Enter “NA” if ID of interviewer is not available.</span>`
- **Previous Text:** `<span style="color:blue">บันทึกรหัสประจำตัวที่ไม่ซ้ำกันของผู้สัมภาษณ์ VA หลัก รหัสประจำตัวของผู้สัมภาษณ์อาจเป็นตัวเลขและตัวอักษรได้ ชนิดของรหัสที่ใช้กับผู้สัมภาษณ์ VA จะแตกต่างกันไปตามพื้นที่ สำนักงานโครงการควรเก็บรายชื่อผู้สัมภาษณ์พร้อมรหัสประจำตัวที่ไม่ซ้ำกันไว้ เมื่อกรอกใน ODK Collect แล้ว คำตอบในช่องนี้จะถูกกรอกไว้ล่วงหน้าให้อัตโนมัติ หากไม่มีรหัสประจำตัวของผู้สัมภาษณ์ ให้ใส่ “NA”</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record the unique identification code of the main VA interviewer. The interviewer's ID code may contain numbers and letters. The type of code used for VA interviewers varies by site. The project office should maintain a list of interviewers with their unique ID codes. Once filled in ODK Collect, the answer in this field will be pre-filled automatically. If there is no interviewer ID code, enter “NA”.</span>`
- **Corrected Text:** `<span style="color:blue">บันทึกรหัสประจำตัวที่ไม่ซ้ำกันของผู้สัมภาษณ์หาสาเหตุการเสียชีวิต หลัก รหัสประจำตัวของผู้สัมภาษณ์อาจเป็นตัวเลขและตัวอักษรได้ ชนิดของรหัสที่ใช้กับผู้สัมภาษณ์หาสาเหตุการเสียชีวิต จะแตกต่างกันไปตามพื้นที่ สำนักงานโครงการควรเก็บรายชื่อผู้สัมภาษณ์พร้อมรหัสประจำตัวที่ไม่ซ้ำกันไว้ เมื่อกรอกใน โอดีเค คอลเลกต์ แล้ว คำตอบในช่องนี้จะถูกกรอกไว้ล่วงหน้าให้อัตโนมัติ หากไม่มีรหัสประจำตัวของผู้สัมภาษณ์ ให้ใส่ “NA”</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record the unique identification code of the lead cause-of-death interviewer. The interviewer ID code may be alphanumeric (numbers and letters). The type of code used for cause-of-death interviewers varies by area/site. The project office should keep a list of interviewers with their unique ID codes. Once entered in ODK Collect, the answer in this field will be pre-filled automatically. If there is no interviewer ID code, enter “NA”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA, ODK, Collect, NA` inside Thai-script string; localize/transliterate into Thai script.

### M40. `question / Id10010c / label`
- **Item:** `question / Id10010c / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10010c) [ID of VA interviewer]`
- **Previous Text:** `(Id10010c) [รหัสประจำตัวของผู้สัมภาษณ์ VA]`
- **Blind Back-Translation (Before):** `(Id10010c) [ID code of VA interviewer]`
- **Corrected Text:** `(Id10010c) [รหัสประจำตัวของผู้สัมภาษณ์หาสาเหตุการเสียชีวิต]`
- **Verified Back-Translation (After):** `(Id10010c) [ID code of the cause-of-death interviewer]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'VA' retained.)

### M41. `question / Id10013 / guidance_hint`
- **Item:** `question / Id10013 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Select the appropriate response. If the respondent did not give consent, close the interview here, and record the time the interview was completed.Consent is asked following Id10007-10009 as the minimum information needed for quality control of VA processes. </span>`
- **Previous Text:** `<span style="color:blue">เลือกคำตอบที่ถูกต้อง หากผู้ตอบแบบสอบถามไม่ให้ความยินยอม ให้จบการสัมภาษณ์ตรงนี้ และบันทึกเวลาที่การสัมภาษณ์เสร็จสิ้น การขอความยินยอมจะทำหลังข้อ Id10007-10009 เพราะเป็นข้อมูลขั้นต่ำที่ต้องใช้ในการควบคุมคุณภาพของกระบวนการ VA </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Select the correct answer. If the respondent does not give consent, end the interview here and record the time the interview finished. Consent is requested after items Id10007-10009 because those are the minimum data needed for quality control of the VA process. </span>`
- **Corrected Text:** `<span style="color:blue">เลือกคำตอบที่ถูกต้อง หากผู้ตอบแบบสอบถามไม่ให้ความยินยอม ให้จบการสัมภาษณ์ตรงนี้ และบันทึกเวลาที่การสัมภาษณ์เสร็จสิ้น การขอความยินยอมจะทำหลังข้อ Id10007-10009 เพราะเป็นข้อมูลขั้นต่ำที่ต้องใช้ในการควบคุมคุณภาพของกระบวนการสัมภาษณ์หาสาเหตุการเสียชีวิต </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Select the correct answer. If the respondent does not give consent, end the interview here and record the time the interview finished. Asking for consent is done after items Id10007-10009 because they are the minimum information needed for quality control of the cause-of-death interview process. </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script.

### M42. `question / Id10018 / guidance_hint`
- **Item:** `question / Id10018 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Verify the name(s) of the deceased in the paperwork/electronic list on the assigned verbal autopsy case with what is reported by the respondent. If it is inconsistent, report this to the supervisor. If the name is consistent, record the name (if using paper form ensure it is legible). In Id10017 you are asked for the first or given name(s) of the deceased. In Id10018 you are asked for the surname(s) (or family name(s)) (i.e., multiple names can be added) of the deceased. </span>`
- **Previous Text:** `<span style="color:blue">ตรวจสอบชื่อของผู้เสียชีวิตในเอกสาร/รายชื่ออิเล็กทรอนิกส์ของเคสการชันสูตรสาเหตุการตายด้วยวาจาที่ได้รับมอบหมาย เทียบกับที่ผู้ตอบแบบสอบถามแจ้ง หากไม่ตรงกัน ให้แจ้งหัวหน้างาน หากชื่อตรงกัน ให้บันทึกชื่อ (ถ้าใช้แบบฟอร์มกระดาษ ให้เขียนให้อ่านออกชัดเจน) ใน Id10017 จะถามชื่อต้นหรือชื่อตัวของผู้เสียชีวิต ใน Id10018 จะถามนามสกุล (หรือชื่อสกุล) ของผู้เสียชีวิต (คือสามารถใส่ได้หลายชื่อ) </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Check the name of the deceased in the paper/electronic list of assigned verbal autopsy cases against what the respondent reports. If they do not match, notify the supervisor. If the name matches, record the name (if using a paper form, write clearly and legibly). In Id10017, the first name or given name of the deceased is asked. In Id10018, the surname (or family name) of the deceased is asked (i.e., multiple names can be entered). </span>`
- **Corrected Text:** `<span style="color:blue">ตรวจสอบชื่อของผู้เสียชีวิตในเอกสาร/รายชื่ออิเล็กทรอนิกส์ของกรณีการชันสูตรสาเหตุการตายด้วยวาจาที่ได้รับมอบหมาย ว่าตรงกับที่ผู้ตอบแบบสอบถามบอกหรือไม่ หากไม่ตรงกัน ให้แจ้งหัวหน้างาน หากชื่อตรงกัน ให้บันทึกชื่อนั้น (หากใช้แบบฟอร์มกระดาษ ให้เขียนให้อ่านง่ายชัดเจน) ในข้อ Id10017 จะถามชื่อต้นหรือชื่อตัวของผู้เสียชีวิต ในข้อ Id10018 จะถามนามสกุลหรือชื่อสกุลของผู้เสียชีวิต (คือสามารถใส่ได้หลายชื่อ) </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Check whether the deceased's name on the assigned verbal autopsy case paper/electronic list matches what the respondent says. If they do not match, inform the supervisor. If the name matches, record that name (if using a paper form, write clearly and legibly). Item Id10017 asks for the first name or given name of the deceased. Item Id10018 asks for the surname or family name of the deceased (i.e. multiple names can be entered). </span>`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|guidance_hint, 2 variants): standardize to canonical Thai phrasing (`<span style="color:blue">ตรวจสอบชื่อของผู้เสียชีวิตในเอกสาร/รายชื่ออิเล็กทรอนิกส...`).

### M43. `question / Id10020 / guidance_hint`
- **Item:** `question / Id10020 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If you do not know the full date of birth, select the option “NO”; you will then skip the next question on date of birth (Id10021) to specify the date – and jump to the question on knowing the date of death (Id10022). This happens automatically in ODK. In some cases, particularly for elderly adults, the use of community calendars of significant historical events may facilitate the approximation of a year of birth.If the response is “YES”, complete the date of birth</span>`
- **Previous Text:** `<span style="color:blue">ถ้าไม่ทราบวันเดือนปีเกิดครบถ้วน ให้เลือก “ไม่ใช่” แล้วจะข้ามคำถามถัดไปที่ให้ระบุวันที่เกิด (Id10021) ไปที่คำถามว่าทราบวันที่เสียชีวิตหรือไม่ (Id10022) ซึ่งระบบ ODK จะข้ามให้อัตโนมัติ ในบางกรณี โดยเฉพาะผู้สูงอายุ การใช้ปฏิทินชุมชนที่บันทึกเหตุการณ์สำคัญในอดีตอาจช่วยประมาณปีเกิดได้ หากตอบว่า “ใช่” ให้กรอกวันที่เกิดให้ครบ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If the full date of birth (day, month, year) is not known, select “No”, and it will skip the next question asking for the date of birth (Id10021) to the question asking whether the date of death is known (Id10022), which the ODK system skips automatically. In some cases, especially for older people, using a community calendar recording major historical events may help estimate the year of birth. If the answer is “Yes”, enter the full date of birth.</span>`
- **Corrected Text:** `<span style="color:blue">ถ้าไม่ทราบวันเดือนปีเกิดครบถ้วน ให้เลือก “ไม่ใช่” แล้วจะข้ามคำถามถัดไปที่ให้ระบุวันที่เกิด (Id10021) ไปที่คำถามว่าทราบวันที่เสียชีวิตหรือไม่ (Id10022) ซึ่งระบบ โอดีเค จะข้ามให้อัตโนมัติ ในบางกรณี โดยเฉพาะผู้สูงอายุ การใช้ปฏิทินชุมชนที่บันทึกเหตุการณ์สำคัญในอดีตอาจช่วยประมาณปีเกิดได้ หากตอบว่า “ใช่” ให้กรอกวันที่เกิดให้ครบ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If the full date of birth is not known, select “No” and it will skip the next question asking for the date of birth (Id10021) to the question whether the date of death is known (Id10022), which the ODK system will skip automatically. In some cases, especially elderly people, using a community calendar recording past major events may help estimate the birth year. If answering “Yes”, enter the full date of birth.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ODK` inside Thai-script string; localize/transliterate into Thai script.

### M44. `question / Id10021 / guidance_hint`
- **Item:** `question / Id10021 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the date of birth. The format for date is in day, month, year (dd/mm/yyyy). This will be a calendar format for ODK.</span>`
- **Previous Text:** `<span style="color:blue">บันทึกวันที่เกิด รูปแบบวันที่คือ วัน เดือน ปี (dd/mm/yyyy) ซึ่งใน ODK จะเป็นปฏิทินให้เลือกวันที่</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record the date of birth. The date format is day month year (dd/mm/yyyy), which in ODK appears as a calendar to select the date.</span>`
- **Corrected Text:** `<span style="color:blue">บันทึกวันที่เกิด รูปแบบวันที่คือ วัน เดือน ปี (วว/ดด/ปปปป) ซึ่งใน โอดีเค จะเป็นปฏิทินให้เลือกวันที่</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record the date of birth. The date format is day month year (DD/MM/YYYY), which in ODK will be a calendar to select the date.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `dd/mm/yyyy, ODK` inside Thai-script string; localize/transliterate into Thai script.

### M45. `question / Id10022 / guidance_hint`
- **Item:** `question / Id10022 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The list of deaths in the paperwork on the assigned verbal autopsy case should have this information, but the question should also be asked of respondents. NOTE: For ODK you will need to have the full date of death to enter it. If you do not have the full date of death you should select “NO”. Then in ODK, you will be asked an additional question about the year of death. Fill in the year of death in four digits. For the paper version of the questionnaire, if they are unsure of the date enter the year of death if known. </span>`
- **Previous Text:** `<span style="color:blue">รายชื่อผู้เสียชีวิตในเอกสารของเคสการชันสูตรสาเหตุการตายด้วยวาจาที่ได้รับมอบหมายน่าจะมีข้อมูลนี้อยู่แล้ว แต่ก็ควรถามผู้ตอบแบบสอบถามด้วย หมายเหตุ: ใน ODK ต้องมีวันที่เสียชีวิตครบถ้วนจึงจะกรอกได้ ถ้าไม่ทราบวันที่เสียชีวิตครบถ้วน ให้เลือก “ไม่ใช่” จากนั้นใน ODK จะมีคำถามเพิ่มเติมเรื่องปีที่เสียชีวิต ให้กรอกปีที่เสียชีวิตเป็นเลขสี่หลัก ส่วนแบบสอบถามฉบับกระดาษ ถ้าผู้ตอบไม่แน่ใจวันที่ ให้ใส่ปีที่เสียชีวิตหากทราบ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The list of deceased persons in the assigned verbal autopsy case documents will likely already have this information, edit/ask: you should still ask the respondent too. Note: In ODK, a complete date of death is required to enter it. If the full date of death is not known, select “No”; then in ODK there will be an additional question about the year of death—enter the year of death as a four-digit number. For the paper questionnaire, if the respondent is unsure of the date, enter the year of death if known.</span>`
- **Corrected Text:** `<span style="color:blue">รายชื่อผู้เสียชีวิตในเอกสารของเคสการชันสูตรสาเหตุการตายด้วยวาจาที่ได้รับมอบหมายน่าจะมีข้อมูลนี้อยู่แล้ว แต่ก็ควรถามผู้ตอบแบบสอบถามด้วย หมายเหตุ: ใน โอดีเค ต้องมีวันที่เสียชีวิตครบถ้วนจึงจะกรอกได้ ถ้าไม่ทราบวันที่เสียชีวิตครบถ้วน ให้เลือก “ไม่ใช่” จากนั้นใน โอดีเค จะมีคำถามเพิ่มเติมเรื่องปีที่เสียชีวิต ให้กรอกปีที่เสียชีวิตเป็นเลขสี่หลัก ส่วนแบบสอบถามฉบับกระดาษ ถ้าผู้ตอบไม่แน่ใจวันที่ ให้ใส่ปีที่เสียชีวิตหากทราบ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The list of deceased persons in the documents of the assigned verbal autopsy case probably already has this information, but you should also ask the respondent. Note: in ODK, a complete date of death is required to enter it. If the complete date of death is not known, select “No”, and then in ODK there will be an additional question about the year of death; enter the year of death as four digits. For the paper questionnaire, if the respondent is unsure of the date, enter the year of death if known.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ODK` inside Thai-script string; localize/transliterate into Thai script.

### M46. `question / Id10023 / label`
- **Item:** `question / Id10023 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10023) When did (s)he die?`
- **Previous Text:** `(Id10023) ท่านเสียชีวิตเมื่อไหร่?`
- **Blind Back-Translation (Before):** `(Id10023) When did he/she (honorific) die?`
- **Corrected Text:** `(Id10023) ผู้เสียชีวิตเสียชีวิตเมื่อไหร่?`
- **Verified Back-Translation (After):** `(Id10023) When did the deceased die?`
- **Clinical / Verbal Autopsy Rationale:** Pronoun ambiguity & honorific mismatch: uses `'ท่าน'` for the deceased (identical to polite 2nd-person `'you'` for the respondent in `Id10435`/`Id10476`, and inappropriate for neonates/children), so spoken aloud `'ท่านได้รับยาต้านไวรัส...'` sounds like asking the respondent about themselves; use `'ผู้เสียชีวิต'`. (BT note: Uses honorific 'ท่าน'.)

### M47. `question / Id10023_a / guidance_hint`
- **Item:** `question / Id10023_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The death information from the paperwork on the assigned verbal autopsy should have this information. You should still ask the respondent and then record their response for the date of death using the day/month/year (dd/mm/yyyy) format. This will be a calendar format for ODK, so you will need to put in the full date. For the paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, record the year of death. If the deceased was a stillborn baby, enter the date of delivery as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate, child or adult. Therefore, be very careful in completing the date of birth and date of death. If you make a mistake in the date of birth or death you will fill in a wrong questionnaire. </span>`
- **Previous Text:** `<span style="color:blue">ข้อมูลการเสียชีวิตจากเอกสารของแบบสอบถามการชันสูตรสาเหตุการตายด้วยวาจาที่ได้รับมอบหมายควรมีข้อมูลนี้อยู่แล้ว แต่ท่านยังต้องถามผู้ตอบแบบสอบถามและบันทึกคำตอบของเขาสำหรับวันที่เสียชีวิต โดยใช้รูปแบบวัน/เดือน/ปี (dd/mm/yyyy) ใน ODK จะเป็นปฏิทินให้เลือก ดังนั้นท่านต้องใส่วันที่ให้ครบ ส่วนแบบสอบถามกระดาษ ให้กรอกลงในช่องที่เตรียมไว้ ถ้าผู้ตอบแบบสอบถามไม่แน่ใจวันที่แน่นอน ให้บันทึกปีที่เสียชีวิต ถ้าผู้เสียชีวิตเป็นทารกเกิดมาไม่มีชีวิต (ตายคลอด) ให้ใส่วันที่คลอดเป็นวันที่เสียชีวิต ถ้าท่านบันทึกวันที่เกิดครบทั้งวัน เดือน ปี และวันที่เสียชีวิตครบทั้งวัน เดือน ปี แล้ว อุปกรณ์อิเล็กทรอนิกส์จะเลือกแบบสอบถามให้อัตโนมัติตามกลุ่มอายุ 3 กลุ่ม คือ ทารกแรกเกิด เด็ก หรือผู้ใหญ่ ดังนั้นต้องกรอกวันที่เกิดและวันที่เสียชีวิตด้วยความระมัดระวังเป็นพิเศษ ถ้ากรอกวันที่เกิดหรือวันที่เสียชีวิตผิด ท่านจะได้แบบสอบถามผิดชุด </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The death information from the assigned verbal autopsy questionnaire documents should already contain this information, but you still must ask the respondent and record their answer for the date of death, using the day/month/year (dd/mm/yyyy) format. In ODK, it will be a calendar to select from, so you must enter the complete date. For the paper questionnaire, fill it in the space provided; if the respondent is unsure of the exact date, record the year of death. If the deceased was a baby born without life (stillborn), enter the date of delivery as the date of death. Once you have recorded the full date of birth (day, month, year) and full date of death (day, month, year), the electronic device will automatically select the questionnaire based on the 3 age groups: neonate, child, or adult. Therefore, the date of birth and date of death must be entered with extra care; if the date of birth or date of death is entered incorrectly, you will get the wrong set of questionnaire. </span>`
- **Corrected Text:** `<span style="color:blue">ข้อมูลการเสียชีวิตจากเอกสารของแบบสอบถามการชันสูตรสาเหตุการตายด้วยวาจาที่ได้รับมอบหมายควรมีข้อมูลนี้อยู่แล้ว แต่คุณยังต้องถามผู้ตอบแบบสอบถามและบันทึกคำตอบของเขาสำหรับวันที่เสียชีวิต โดยใช้รูปแบบวัน/เดือน/ปี (วว/ดด/ปปปป) ใน โอดีเค จะเป็นปฏิทินให้เลือก ดังนั้นคุณต้องใส่วันที่ให้ครบ ส่วนแบบสอบถามกระดาษ ให้กรอกลงในช่องที่เตรียมไว้ ถ้าผู้ตอบแบบสอบถามไม่แน่ใจวันที่แน่นอน ให้บันทึกปีที่เสียชีวิต ถ้าผู้เสียชีวิตเป็นทารกเกิดมาไม่มีชีวิต (ตายคลอด) ให้ใส่วันที่คลอดเป็นวันที่เสียชีวิต ถ้าคุณบันทึกวันที่เกิดครบทั้งวัน เดือน ปี และวันที่เสียชีวิตครบทั้งวัน เดือน ปี แล้ว อุปกรณ์อิเล็กทรอนิกส์จะเลือกแบบสอบถามให้อัตโนมัติตามกลุ่มอายุ 3 กลุ่ม คือ ทารกแรกเกิด เด็ก หรือผู้ใหญ่ ดังนั้นต้องกรอกวันที่เกิดและวันที่เสียชีวิตด้วยความระมัดระวังเป็นพิเศษ ถ้ากรอกวันที่เกิดหรือวันที่เสียชีวิตผิด คุณจะได้แบบสอบถามผิดชุด </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The death information from the documents of the assigned verbal autopsy questionnaire should already have this information, but you still must ask the respondent and record his/her answer for the date of death, using the day/month/year (DD/MM/YYYY) format. In ODK, there will be a calendar to select from, so you must enter the complete date. For the paper questionnaire, fill it into the space provided. If the respondent is unsure of the exact date, record the year of death. If the deceased was an infant born without life (stillbirth), enter the date of delivery as the date of death. Once you have recorded the complete date of birth (day, month, year) and the complete date of death (day, month, year), the electronic device will automatically select the questionnaire according to the 3 age groups: neonate, child, or adult. Therefore, the date of birth and date of death must be entered with special care. If you enter the date of birth or date of death incorrectly, you will get the wrong set of questionnaire. </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `dd/mm/yyyy, ODK` inside Thai-script string; localize/transliterate into Thai script. Register/pronoun drift: uses formal `'ท่าน'` instead of consistent `'คุณ'` / `'ผู้ตอบแบบสอบถาม'` (or `'ผู้เสียชีวิต'` where referring to the deceased). Align final clause pronoun ท่าน -> คุณ.

### M48. `question / Id10023_a / label`
- **Item:** `question / Id10023_a / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10023_a) When did (s)he die?`
- **Previous Text:** `(Id10023_a) ท่านเสียชีวิตเมื่อวันที่เท่าไร`
- **Blind Back-Translation (Before):** `(Id10023_a) On what date did he/she (honorific) die`
- **Corrected Text:** `(Id10023_a) ผู้เสียชีวิตเสียชีวิตเมื่อวันที่เท่าไร`
- **Verified Back-Translation (After):** `(Id10023_a) On what date did the deceased die`
- **Clinical / Verbal Autopsy Rationale:** Pronoun ambiguity & honorific mismatch: uses `'ท่าน'` for the deceased (identical to polite 2nd-person `'you'` for the respondent in `Id10435`/`Id10476`, and inappropriate for neonates/children), so spoken aloud `'ท่านได้รับยาต้านไวรัส...'` sounds like asking the respondent about themselves; use `'ผู้เสียชีวิต'`. (BT note: Uses honorific 'ท่าน' (adult respectful pronoun; awkward for newborns/young children).)

### M49. `question / Id10023_b / guidance_hint`
- **Item:** `question / Id10023_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The death information from the paperwork on the assigned verbal autopsy should have this information. You should still ask the respondent and then record their response for the date of death using the day/month/year (dd/mm/yyyy) format. This will be a calendar format for ODK, so you will need to put in the full date. For the paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, record the year of death. If the deceased was a stillborn baby, enter the date of delivery as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate, child or adult. Therefore, be very careful in completing the date of birth and date of death. If you make a mistake in the date of birth or death you will fill in a wrong questionnaire. </span>`
- **Previous Text:** `<span style="color:blue">ข้อมูลการเสียชีวิตจากเอกสารของแบบสอบถามการชันสูตรสาเหตุการตายด้วยวาจาที่ได้รับมอบหมายควรมีข้อมูลนี้อยู่แล้ว แต่ท่านยังต้องถามผู้ตอบแบบสอบถามและบันทึกคำตอบของเขาสำหรับวันที่เสียชีวิต โดยใช้รูปแบบวัน/เดือน/ปี (dd/mm/yyyy) ใน ODK จะเป็นปฏิทินให้เลือก ดังนั้นท่านต้องใส่วันที่ให้ครบ ส่วนแบบสอบถามกระดาษ ให้กรอกลงในช่องที่เตรียมไว้ ถ้าผู้ตอบแบบสอบถามไม่แน่ใจวันที่แน่นอน ให้บันทึกปีที่เสียชีวิต ถ้าผู้เสียชีวิตเป็นทารกเกิดมาไม่มีชีวิต (ตายคลอด) ให้ใส่วันที่คลอดเป็นวันที่เสียชีวิต ถ้าท่านบันทึกวันที่เกิดครบทั้งวัน เดือน ปี และวันที่เสียชีวิตครบทั้งวัน เดือน ปี แล้ว อุปกรณ์อิเล็กทรอนิกส์จะเลือกแบบสอบถามให้อัตโนมัติตามกลุ่มอายุ 3 กลุ่ม คือ ทารกแรกเกิด เด็ก หรือผู้ใหญ่ ดังนั้นต้องกรอกวันที่เกิดและวันที่เสียชีวิตด้วยความระมัดระวังเป็นพิเศษ ถ้ากรอกวันที่เกิดหรือวันที่เสียชีวิตผิด ท่านจะได้แบบสอบถามผิดชุด </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The death information from the assigned verbal autopsy questionnaire documents should already contain this information, but you still must ask the respondent and record their answer for the date of death, using the day/month/year (dd/mm/yyyy) format. In ODK, it will be a calendar to select from, so you must enter the complete date. For the paper questionnaire, fill it in the space provided; if the respondent is unsure of the exact date, record the year of death. If the deceased was a baby born without life (stillborn), enter the date of delivery as the date of death. Once you have recorded the full date of birth (day, month, year) and full date of death (day, month, year), the electronic device will automatically select the questionnaire based on the 3 age groups: neonate, child, or adult. Therefore, the date of birth and date of death must be entered with extra care; if the date of birth or date of death is entered incorrectly, you will get the wrong set of questionnaire. </span>`
- **Corrected Text:** `<span style="color:blue">ข้อมูลการเสียชีวิตจากเอกสารของแบบสอบถามการชันสูตรสาเหตุการตายด้วยวาจาที่ได้รับมอบหมายควรมีข้อมูลนี้อยู่แล้ว แต่คุณยังต้องถามผู้ตอบแบบสอบถามและบันทึกคำตอบของเขาสำหรับวันที่เสียชีวิต โดยใช้รูปแบบวัน/เดือน/ปี (วว/ดด/ปปปป) ใน โอดีเค จะเป็นปฏิทินให้เลือก ดังนั้นคุณต้องใส่วันที่ให้ครบ ส่วนแบบสอบถามกระดาษ ให้กรอกลงในช่องที่เตรียมไว้ ถ้าผู้ตอบแบบสอบถามไม่แน่ใจวันที่แน่นอน ให้บันทึกปีที่เสียชีวิต ถ้าผู้เสียชีวิตเป็นทารกเกิดมาไม่มีชีวิต (ตายคลอด) ให้ใส่วันที่คลอดเป็นวันที่เสียชีวิต ถ้าคุณบันทึกวันที่เกิดครบทั้งวัน เดือน ปี และวันที่เสียชีวิตครบทั้งวัน เดือน ปี แล้ว อุปกรณ์อิเล็กทรอนิกส์จะเลือกแบบสอบถามให้อัตโนมัติตามกลุ่มอายุ 3 กลุ่ม คือ ทารกแรกเกิด เด็ก หรือผู้ใหญ่ ดังนั้นต้องกรอกวันที่เกิดและวันที่เสียชีวิตด้วยความระมัดระวังเป็นพิเศษ ถ้ากรอกวันที่เกิดหรือวันที่เสียชีวิตผิด คุณจะได้แบบสอบถามผิดชุด </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The death information from the documents of the assigned verbal autopsy questionnaire should already have this information, but you still must ask the respondent and record his/her answer for the date of death, using the day/month/year (DD/MM/YYYY) format. In ODK, there will be a calendar to select from, so you must enter the complete date. For the paper questionnaire, fill it into the space provided. If the respondent is unsure of the exact date, record the year of death. If the deceased was an infant born without life (stillbirth), enter the date of delivery as the date of death. Once you have recorded the complete date of birth (day, month, year) and the complete date of death (day, month, year), the electronic device will automatically select the questionnaire according to the 3 age groups: neonate, child, or adult. Therefore, the date of birth and date of death must be entered with special care. If you enter the date of birth or date of death incorrectly, you will get the wrong set of questionnaire. </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `dd/mm/yyyy, ODK` inside Thai-script string; localize/transliterate into Thai script. Register/pronoun drift: uses formal `'ท่าน'` instead of consistent `'คุณ'` / `'ผู้ตอบแบบสอบถาม'` (or `'ผู้เสียชีวิต'` where referring to the deceased). Align final clause pronoun ท่าน -> คุณ.

### M50. `question / Id10023_b / label`
- **Item:** `question / Id10023_b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10023_b) When did (s)he die?`
- **Previous Text:** `(Id10023_b) ท่านเสียชีวิตเมื่อวันที่เท่าไร`
- **Blind Back-Translation (Before):** `(Id10023_b) On what date did he/she (honorific) die`
- **Corrected Text:** `(Id10023_b) ผู้เสียชีวิตเสียชีวิตเมื่อวันที่เท่าไร`
- **Verified Back-Translation (After):** `(Id10023_b) On what date did the deceased die`
- **Clinical / Verbal Autopsy Rationale:** Pronoun ambiguity & honorific mismatch: uses `'ท่าน'` for the deceased (identical to polite 2nd-person `'you'` for the respondent in `Id10435`/`Id10476`, and inappropriate for neonates/children), so spoken aloud `'ท่านได้รับยาต้านไวรัส...'` sounds like asking the respondent about themselves; use `'ผู้เสียชีวิต'`. (BT note: Uses honorific 'ท่าน'.)

### M51. `question / Id10051 / guidance_hint`
- **Item:** `question / Id10051 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The project site will determine if this information should be collected. If you choose "NO", you will skip details about the place of residence, education, and family. If you select "YES", proceed with the next question. Site programmers may make this question hidden to the interviewers.</span>`
- **Previous Text:** `<span style="color:blue">ทีมโครงการของพื้นที่จะเป็นผู้กำหนดว่าควรเก็บข้อมูลนี้หรือไม่ ถ้าท่านเลือก "ไม่ใช่" จะข้ามรายละเอียดเรื่องที่อยู่อาศัย การศึกษา และครอบครัว ถ้าเลือก "ใช่" ให้ถามข้อต่อไป โปรแกรมเมอร์ของพื้นที่อาจซ่อนคำถามนี้ไม่ให้ผู้สัมภาษณ์เห็น</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The local project team will decide whether this information should be collected. If you select "No", details on residence, education, and family will be skipped. If you select "Yes", ask the next item. The local programmer may hide this question from the interviewer.</span>`
- **Corrected Text:** `<span style="color:blue">ทีมโครงการของพื้นที่จะเป็นผู้กำหนดว่าควรเก็บข้อมูลนี้หรือไม่ ถ้าคุณเลือก "ไม่ใช่" จะข้ามรายละเอียดเรื่องที่อยู่อาศัย การศึกษา และครอบครัว ถ้าเลือก "ใช่" ให้ถามข้อต่อไป โปรแกรมเมอร์ของพื้นที่อาจซ่อนคำถามนี้ไม่ให้ผู้สัมภาษณ์เห็น</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The local project team will determine whether this information should be collected. If you select "No", it will skip details about residence, education, and family. If selecting "Yes", ask the next item. The local programmer may hide this question from interviewers.</span>`
- **Clinical / Verbal Autopsy Rationale:** Register/pronoun drift: uses formal `'ท่าน'` instead of consistent `'คุณ'` / `'ผู้ตอบแบบสอบถาม'` (or `'ผู้เสียชีวิต'` where referring to the deceased).

### M52. `question / Id10052 / guidance_hint`
- **Item:** `question / Id10052 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Select the appropriate response according to the local definitions for citizenship. A naturalized citizen is an individual that was born elsewhere but now has become a citizen of the country. A foreign national is an individual who is not a citizen of the host country in which (s)he is residing or temporarily staying.</span>`
- **Previous Text:** `<span style="color:blue">เลือกคำตอบที่เหมาะสมตามความหมายของสัญชาติในท้องถิ่น ผู้ที่ได้สัญชาติโดยการแปลงสัญชาติ (naturalized citizen) คือคนที่เกิดที่อื่น แต่ปัจจุบันได้เป็นพลเมืองของประเทศนี้ตามกฎหมายแล้ว ชาวต่างชาติ คือคนที่ไม่ใช่พลเมืองของประเทศที่เขาอาศัยอยู่หรือพักอยู่ชั่วคราว</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Select the appropriate answer according to the local definition of nationality. A person who acquired nationality by naturalization (naturalized citizen) is someone born elsewhere who has now legally become a citizen of this country. A foreigner is someone who is not a citizen of the country in which they reside or stay temporarily.</span>`
- **Corrected Text:** `<span style="color:blue">เลือกคำตอบที่เหมาะสมตามความหมายของสัญชาติในท้องถิ่น ผู้ที่ได้สัญชาติโดยการแปลงสัญชาติ คือคนที่เกิดที่อื่น แต่ปัจจุบันได้เป็นพลเมืองของประเทศนี้ตามกฎหมายแล้ว ชาวต่างชาติ คือคนที่ไม่ใช่พลเมืองของประเทศที่เขาอาศัยอยู่หรือพักอยู่ชั่วคราว</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Select the appropriate answer according to the local meaning of nationality. A naturalized citizen is someone born elsewhere who has now legally become a citizen of this country. A foreigner is someone who is not a citizen of the country where they live or are staying temporarily.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `naturalized, citizen` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical English '(naturalized citizen)'.)

### M53. `question / Id10053 / hint`
- **Item:** `question / Id10053 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `ใส่ “-” หากไม่มีข้อมูลนี้`
- **Blind Back-Translation (Before):** `Enter “-” if this information does not exist`
- **Corrected Text:** `ถ้าไม่มีข้อมูลนี้ ให้ใส่ "-"`
- **Verified Back-Translation (After):** `If this information is not available, enter "-"`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (3x question|hint, 2 variants): standardize to canonical Thai phrasing (`ถ้าไม่มีข้อมูลนี้ ให้ใส่ “-”`). (BT note: Curly quotes “-”.)

### M54. `question / Id10055 / guidance_hint`
- **Item:** `question / Id10055 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">For perinatal cases, just ask for the address of the health facility or if released and at home, the home address. For neonatal deaths, the place of residence will usually be the same location as where the death occurred.</span>`
- **Previous Text:** `<span style="color:blue">กรณีเสียชีวิตในช่วงรอบคลอด (perinatal คือช่วงใกล้คลอดจนถึงสัปดาห์แรกหลังคลอด) ให้ถามเพียงที่อยู่ของสถานพยาบาล หรือถ้าออกจากสถานพยาบาลแล้วและอยู่ที่บ้าน ให้ถามที่อยู่บ้าน กรณีทารกแรกเกิดเสียชีวิต (neonatal คือภายใน 28 วันแรกหลังเกิด) ที่อยู่อาศัยมักจะเป็นที่เดียวกับสถานที่ที่เสียชีวิต</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In cases of perinatal death (perinatal means around childbirth through the first week after delivery), ask only for the address of the health facility, or if already discharged from the health facility and at home, ask for the home address. In cases of neonatal death (neonatal means within the first 28 days after birth), the place of residence is usually the same as the place of death.</span>`
- **Corrected Text:** `<span style="color:blue">กรณีเสียชีวิตในช่วงรอบคลอด (ช่วงปริกำเนิดคือช่วงใกล้คลอดจนถึงสัปดาห์แรกหลังคลอด) ให้ถามเพียงที่อยู่ของสถานพยาบาล หรือถ้าออกจากสถานพยาบาลแล้วและอยู่ที่บ้าน ให้ถามที่อยู่บ้าน กรณีทารกแรกเกิดเสียชีวิต (ทารกแรกเกิดคืออายุน้อยกว่า 28 วัน) ที่อยู่อาศัยมักจะเป็นที่เดียวกับสถานที่ที่เสียชีวิต</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In case of death during the perinatal period (the perinatal period is from near delivery up to the first week after delivery), ask only for the address of the health facility, or if already discharged from the health facility and at home, ask for the home address. In case of neonatal death (a neonate is aged less than 28 days), the residence is usually the same as the place where the death occurred.</span>`
- **Clinical / Verbal Autopsy Rationale:** Strict `< 28` days neonatal boundary defect + raw English tokens: `'(neonatal คือภายใน 28 วันแรกหลังเกิด)'` ('within the first 28 days') includes day 28 instead of `< 28` days (`0–27` completed days / `อายุน้อยกว่า 28 วัน`); also translate `'perinatal'` and `'neonatal'`. Retains raw English/Latin token(s) `perinatal, neonatal` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains English words 'perinatal' and 'neonatal' in parenthetical explanations.)

### M55. `question / Id10070 / hint`
- **Item:** `question / Id10070 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `ถ้าไม่มีข้อมูลนี้ ให้ใส่ “-”`
- **Blind Back-Translation (Before):** `If this information does not exist, enter “-”`
- **Corrected Text:** `ถ้าไม่มีข้อมูลนี้ ให้ใส่ "-"`
- **Verified Back-Translation (After):** `If this information is not available, enter "-"`
- **Clinical / Verbal Autopsy Rationale:** Consistency / living-checklist sweep.

### M56. `question / Id10072 / hint`
- **Item:** `question / Id10072 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `ถ้าไม่มีข้อมูลนี้ ให้ใส่ “-”`
- **Blind Back-Translation (Before):** `If this information does not exist, enter “-”`
- **Corrected Text:** `ถ้าไม่มีข้อมูลนี้ ให้ใส่ "-"`
- **Verified Back-Translation (After):** `If this information is not available, enter "-"`
- **Clinical / Verbal Autopsy Rationale:** Consistency / living-checklist sweep.

### M57. `question / Id10077 / guidance_hint`
- **Item:** `question / Id10077 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This is an opening question to check whether the death was associated with any injury or accident. If the response is “YES”, proceed with the following questions. These questions are generally straightforward and readily understood, with little potential for error in the response, except in the case of stigma or apprehension of involvement with police or other administration. Neonate: If the answer is "NO", then skip to Id10351. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. Children: If the answer is "NO", then skip to Id10408. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. Adult: If the answer is "NO", then skip to Id10120_unit. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions to Id10079.</span>`
- **Previous Text:** `<span style="color:blue">นี่เป็นคำถามเปิดเพื่อตรวจสอบว่าการเสียชีวิตเกี่ยวข้องกับการบาดเจ็บหรืออุบัติเหตุใดๆ หรือไม่ ถ้าตอบว่า “ใช่” ให้ถามคำถามต่อไป คำถามเหล่านี้โดยทั่วไปตรงไปตรงมาและเข้าใจง่าย โอกาสตอบผิดมีน้อย ยกเว้นกรณีที่ผู้ตอบรู้สึกอับอายหรือกังวลว่าจะเกี่ยวข้องกับตำรวจหรือเจ้าหน้าที่ทางการ ทารกแรกเกิด: ถ้าตอบว่า “ไม่ใช่” ให้ข้ามไปที่ Id10351 แต่ถ้าตอบว่า “ไม่ทราบ/ปฏิเสธที่จะตอบ” ผู้สัมภาษณ์ควรถามเพิ่มเติมและถามคำถามต่อไป เด็ก: ถ้าตอบว่า “ไม่ใช่” ให้ข้ามไปที่ Id10408 แต่ถ้าตอบว่า “ไม่ทราบ/ปฏิเสธที่จะตอบ” ผู้สัมภาษณ์ควรถามเพิ่มเติมและถามคำถามต่อไป ผู้ใหญ่: ถ้าตอบว่า “ไม่ใช่” ให้ข้ามไปที่ Id10120_unit แต่ถ้าตอบว่า “ไม่ทราบ/ปฏิเสธที่จะตอบ” ผู้สัมภาษณ์ควรถามเพิ่มเติมและถามคำถามต่อไปจนถึง Id10079</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This is an opening question to check whether the death was related to any injury or accident. If the answer is “Yes”, ask the following questions. These questions are generally straightforward and easy to understand; the chance of answering inaccurately is low, except when the respondent feels embarrassed/stigmatized or worried about involving police or official authorities. Neonate: If the answer is “No”, skip to Id10351; if the answer is “Don't know/Refused to answer”, the interviewer should probe further and ask the following questions. Child: If the answer is “No”, skip to Id10408; if the answer is “Don't know/Refused to answer”, the interviewer should probe further and ask the following questions. Adult: If the answer is “No”, skip to Id10120_unit; if the answer is “Don't know/Refused to answer”, the interviewer should probe further and ask the following questions up to Id10079.</span>`
- **Corrected Text:** `<span style="color:blue">นี่เป็นคำถามเปิดเพื่อตรวจสอบว่าการเสียชีวิตเกี่ยวข้องกับการบาดเจ็บหรืออุบัติเหตุใดๆ หรือไม่ ถ้าตอบว่า “ใช่” ให้ถามคำถามต่อไป คำถามเหล่านี้โดยทั่วไปตรงไปตรงมาและเข้าใจง่าย โอกาสตอบผิดมีน้อย ยกเว้นกรณีที่ผู้ตอบรู้สึกอับอายหรือกังวลว่าจะเกี่ยวข้องกับตำรวจหรือเจ้าหน้าที่ทางการ ทารกแรกเกิด: ถ้าตอบว่า “ไม่ใช่” ให้ข้ามไปที่ Id10351 แต่ถ้าตอบว่า “ไม่ทราบ/ปฏิเสธที่จะตอบ” ผู้สัมภาษณ์ควรถามเพิ่มเติมและถามคำถามต่อไป เด็ก: ถ้าตอบว่า “ไม่ใช่” ให้ข้ามไปที่ Id10408 แต่ถ้าตอบว่า “ไม่ทราบ/ปฏิเสธที่จะตอบ” ผู้สัมภาษณ์ควรถามเพิ่มเติมและถามคำถามต่อไป ผู้ใหญ่: ถ้าตอบว่า “ไม่ใช่” ให้ข้ามไปที่ Id10120_unit แต่ถ้าตอบว่า “ไม่ทราบ/ปฏิเสธที่จะตอบ” ผู้สัมภาษณ์ควรถามเพิ่มเติมและดำเนินการต่อไปที่ Id10079 เป็นต้นไป</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This is an opening question to check whether the death involved any injury or accident. If answered “Yes”, ask the following questions. These questions are generally straightforward and easy to understand; the chance of wrong answers is low, except where the respondent feels embarrassed or worried about involving police or official authorities. Neonate: if answered “No”, skip to Id10351, but if answered “Don't know/Refused to answer”, the interviewer should probe further and ask the following questions. Child: if answered “No”, skip to Id10408, but if answered “Don't know/Refused to answer”, the interviewer should probe further and ask the following questions. Adult: if answered “No”, skip to Id10120_unit, but if answered “Don't know/Refused to answer”, the interviewer should probe further and continue to Id10079 onwards.</span>`
- **Clinical / Verbal Autopsy Rationale:** Inverted skip direction on adult `DK/Ref`: `'ให้ถามคำถามต่อไปจนถึง Id10079'` literally says 'ask the following questions UP TO Id10079' instead of 'proceed to Id10079 onward' (`'ให้ดำเนินการต่อไปที่ Id10079 เป็นต้นไป'`). (BT note: Check final sentence for Adult DK/Ref: 'ถามคำถามต่อไปจนถึง Id10079' literally says 'ask the following questions up to Id10079' (or starting at Id10079?).)

### M58. `question / Id10077_a / hint`
- **Item:** `question / Id10077_a / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Establish whether the deceased died within 7 days or more of the accident or injury that led to death. This is important as it will determine the length of the VA interview. If within 7 days then the deceased likely died from the accident or injury and only maternal questions will be asked in addition to the injury section. If more than 7 days, the full VA interview will be conducted.`
- **Previous Text:** `ให้ถามให้แน่ชัดว่าผู้เสียชีวิตเสียชีวิตภายใน 7 วัน หรือนานกว่านั้น หลังเกิดอุบัติเหตุหรือการบาดเจ็บที่ทำให้เสียชีวิต ข้อนี้สำคัญเพราะจะกำหนดความยาวของการสัมภาษณ์ VA (การสัมภาษณ์เพื่อหาสาเหตุการเสียชีวิต) ถ้าเสียชีวิตภายใน 7 วัน ก็น่าจะเสียชีวิตจากอุบัติเหตุหรือการบาดเจ็บนั้น จะถามเฉพาะส่วนการบาดเจ็บ และคำถามเรื่องการตั้งครรภ์และการคลอดเพิ่มเติม ถ้าเกิน 7 วัน จะทำการสัมภาษณ์ VA ครบทั้งชุด`
- **Blind Back-Translation (Before):** `Ask to make sure whether the deceased died within 7 days or longer than that after the accident or injury that caused death. This item is important because it determines the length of the VA interview (interview to find cause of death). If dying within 7 days, likely died from that accident or injury; only the injury section and additional pregnancy and childbirth questions will be asked. If exceeding 7 days, the full complete VA interview will be conducted.`
- **Corrected Text:** `ให้ถามให้แน่ชัดว่าผู้เสียชีวิตเสียชีวิตภายใน 7 วัน หรือนานกว่านั้น หลังเกิดอุบัติเหตุหรือการบาดเจ็บที่ทำให้เสียชีวิต ข้อนี้สำคัญเพราะจะกำหนดความยาวของการสัมภาษณ์หาสาเหตุการเสียชีวิต ถ้าเสียชีวิตภายใน 7 วัน ก็น่าจะเสียชีวิตจากอุบัติเหตุหรือการบาดเจ็บนั้น จะถามเฉพาะส่วนการบาดเจ็บ และคำถามเรื่องการตั้งครรภ์และการคลอดเพิ่มเติม ถ้าเกิน 7 วัน จะทำการสัมภาษณ์หาสาเหตุการเสียชีวิตครบทั้งชุด`
- **Verified Back-Translation (After):** `Ask to make sure whether the deceased died within 7 days, or longer than that, after the accident or injury that caused the death. This item is important because it will determine the length of the interview to find the cause of death. If [the deceased] died within 7 days, [they] likely died from that accident or injury; only the injury section and additional questions about pregnancy and childbirth will be asked. If more than 7 days, the full set of the interview to find the cause of death will be conducted.`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script. Remove duplicated word การสัมภาษณ์ and stray space. (BT note: Literally 'ภายใน 7 วัน หรือนานกว่านั้น' (within 7 days or longer than that); specifies 'คำถามเรื่องการตั้งครรภ์และการคลอดเพิ่มเติม' (pregnancy and childbirth questions).)

### M59. `question / Id10077_b / guidance_hint`
- **Item:** `question / Id10077_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Establish if the deceased died within 7 days or more of the accident or injury that led to death. This is important as it will determine the length of the VA interview. If within 7 days, then the deceased likely died from the accident or injury and only some maternal questions will be asked in addition to the injury section. If more than 7 days, the full VA interview will be conducted.</span>`
- **Previous Text:** `<span style="color:blue">ตรวจสอบว่าผู้เสียชีวิตเสียชีวิตภายใน 7 วัน หรือนานกว่า 7 วัน หลังจากเกิดอุบัติเหตุหรือการบาดเจ็บที่นำไปสู่การเสียชีวิต ข้อนี้สำคัญเพราะจะเป็นตัวกำหนดความยาวของการสัมภาษณ์ VA ถ้าเสียชีวิตภายใน 7 วัน แสดงว่าผู้เสียชีวิตน่าจะเสียชีวิตจากอุบัติเหตุหรือการบาดเจ็บนั้น และจะถามเฉพาะคำถามเกี่ยวกับการตั้งครรภ์และการคลอดบางข้อ นอกเหนือจากส่วนการบาดเจ็บ ถ้านานกว่า 7 วัน จะทำการสัมภาษณ์ VA แบบเต็มทุกส่วน</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Verify whether the deceased died within 7 days or more than 7 days after the accident or injury that led to death. This item is important because it determines the length of the VA interview. If death occurred within 7 days, it indicates the deceased likely died from that accident or injury, and only certain pregnancy and childbirth questions will be asked in addition to the injury section. If more than 7 days, the full VA interview covering all sections will be conducted.</span>`
- **Corrected Text:** `<span style="color:blue">ตรวจสอบว่าผู้เสียชีวิตเสียชีวิตภายใน 7 วัน หรือนานกว่า 7 วัน หลังจากเกิดอุบัติเหตุหรือการบาดเจ็บที่นำไปสู่การเสียชีวิต ข้อนี้สำคัญเพราะจะเป็นตัวกำหนดความยาวของการสัมภาษณ์หาสาเหตุการเสียชีวิต ถ้าเสียชีวิตภายใน 7 วัน แสดงว่าผู้เสียชีวิตน่าจะเสียชีวิตจากอุบัติเหตุหรือการบาดเจ็บนั้น และจะถามเฉพาะคำถามเกี่ยวกับการตั้งครรภ์และการคลอดบางข้อ นอกเหนือจากส่วนการบาดเจ็บ ถ้านานกว่า 7 วัน จะทำการสัมภาษณ์หาสาเหตุการเสียชีวิต แบบเต็มทุกส่วน</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Check whether the deceased died within 7 days or longer than 7 days after the accident or injury that led to death. This item is important because it will determine the length of the cause-of-death interview. If death occurred within 7 days, it indicates the deceased probably died from that accident or injury, and only certain questions about pregnancy and childbirth will be asked in addition to the injury section. If longer than 7 days, the full cause-of-death interview with all sections will be conducted.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script.

### M60. `question / Id10077_b / label`
- **Item:** `question / Id10077_b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10077_b) [Interviewer click "OK" to confirm the answer: She/died less than or equal to 7 days after the accident]`
- **Previous Text:** `(Id10077_b) [ผู้สัมภาษณ์กด "OK" เพื่อยืนยันคำตอบ: เขา/เธอเสียชีวิตภายใน 7 วันหรือไม่เกิน 7 วันหลังเกิดอุบัติเหตุ]`
- **Blind Back-Translation (Before):** `(Id10077_b) [Interviewer press "OK" to confirm the answer: He/she died within 7 days or not exceeding 7 days after the accident occurred]`
- **Corrected Text:** `(Id10077_b) [ผู้สัมภาษณ์กด "ตกลง" เพื่อยืนยันคำตอบ: ผู้เสียชีวิตเสียชีวิตภายใน 7 วันหรือไม่เกิน 7 วันหลังเกิดอุบัติเหตุหรือการบาดเจ็บ]`
- **Verified Back-Translation (After):** `(Id10077_b) [Interviewer presses "OK" to confirm the answer: the deceased died within 7 days or not more than 7 days after the accident or injury]`
- **Clinical / Verbal Autopsy Rationale:** Omitted `'injury'` + raw Latin `'"OK"'`: `'หลังเกิดอุบัติเหตุ'` says 'after the accident' omitting `'หรือการบาดเจ็บ'` ('or injury'); align with `Id10077_a` and localize `'"OK"'` (`'"ตกลง"'`). Retains raw English/Latin token(s) `OK` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin '"OK"' retained; uses 'เขา/เธอ'; says 'accident' omitting 'injury'.)

### M61. `question / Id10083 / hint`
- **Item:** `question / Id10083 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `ซึ่งรวมถึงอุบัติเหตุ และกรณีที่ไม่ทราบว่าเป็นอุบัติเหตุหรือเป็นความรุนแรงที่ตั้งใจทำ`
- **Blind Back-Translation (Before):** `Which includes accidents, and cases where it is unknown whether it was an accident or intentional violence`
- **Corrected Text:** `รวมถึงกรณีอุบัติเหตุ และกรณีที่ไม่ทราบว่าเป็นอุบัติเหตุหรือมีการจงใจใช้ความรุนแรง`
- **Verified Back-Translation (After):** `Including accidental cases and cases where it is unknown whether it was an accident or intentional violence`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (5x question|hint, 2 variants): standardize to canonical Thai phrasing (`รวมถึงกรณีอุบัติเหตุ และกรณีที่ไม่ทราบว่าเป็นอุบัติเหตุหรือมีการจงใจใช้ความรุนแร...`).

### M62. `question / Id10083 / label`
- **Item:** `question / Id10083 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10083) Was (s)he injured in a fall?`
- **Previous Text:** `(Id10083) เขา/เธอได้รับบาดเจ็บจากการหกล้มหรือตกจากที่สูงหรือไม่`
- **Blind Back-Translation (Before):** `(Id10083) Was he/she injured from slipping/falling or falling from a height`
- **Corrected Text:** `(Id10083) ผู้เสียชีวิตได้รับบาดเจ็บจากการหกล้มหรือตกจากที่สูงหรือไม่`
- **Verified Back-Translation (After):** `(Id10083) Was the deceased injured from falling down or falling from a height`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses pronoun 'เขา/เธอ'.)

### M63. `question / Id10084 / label`
- **Item:** `question / Id10084 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10084) Was there any poisoning?`
- **Previous Text:** `(Id10084) ท่านได้รับสารพิษหรือไม่`
- **Blind Back-Translation (Before):** `(Id10084) Did he/she (honorific) receive poison/toxic substance`
- **Corrected Text:** `(Id10084) ผู้เสียชีวิตได้รับสารพิษหรือไม่`
- **Verified Back-Translation (After):** `(Id10084) Did the deceased suffer poisoning / receive a toxic substance`
- **Clinical / Verbal Autopsy Rationale:** Pronoun ambiguity & honorific mismatch: uses `'ท่าน'` for the deceased (identical to polite 2nd-person `'you'` for the respondent in `Id10435`/`Id10476`, and inappropriate for neonates/children), so spoken aloud `'ท่านได้รับยาต้านไวรัส...'` sounds like asking the respondent about themselves; use `'ผู้เสียชีวิต'`. (BT note: Uses adult honorific 'ท่าน'.)

### M64. `question / Id10085 / label`
- **Item:** `question / Id10085 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10085) Did (s)he die of drowning?`
- **Previous Text:** `(Id10085) ท่านเสียชีวิตเพราะจมน้ำหรือไม่`
- **Blind Back-Translation (Before):** `(Id10085) Did he/she (honorific) die because of drowning`
- **Corrected Text:** `(Id10085) ผู้เสียชีวิตเสียชีวิตเพราะจมน้ำหรือไม่`
- **Verified Back-Translation (After):** `(Id10085) Did the deceased die because of drowning`
- **Clinical / Verbal Autopsy Rationale:** Pronoun ambiguity & honorific mismatch: uses `'ท่าน'` for the deceased (identical to polite 2nd-person `'you'` for the respondent in `Id10435`/`Id10476`, and inappropriate for neonates/children), so spoken aloud `'ท่านได้รับยาต้านไวรัส...'` sounds like asking the respondent about themselves; use `'ผู้เสียชีวิต'`. (BT note: Uses adult honorific 'ท่าน'.)

### M65. `question / Id10086 / label`
- **Item:** `question / Id10086 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10086) Was (s)he injured by a venomous bite or sting from an animal or insect?`
- **Previous Text:** `(Id10086) ท่านได้รับการบาดเจ็บจากการถูกสัตว์หรือแมลงมีพิษกัดหรือต่อยหรือไม่`
- **Blind Back-Translation (Before):** `(Id10086) Was he/she (honorific) injured by a venomous animal or insect bite or sting`
- **Corrected Text:** `(Id10086) ผู้เสียชีวิตได้รับการบาดเจ็บจากการถูกสัตว์หรือแมลงมีพิษกัดหรือต่อยหรือไม่`
- **Verified Back-Translation (After):** `(Id10086) Was the deceased injured from being bitten or stung by a venomous animal or insect`
- **Clinical / Verbal Autopsy Rationale:** Pronoun ambiguity & honorific mismatch: uses `'ท่าน'` for the deceased (identical to polite 2nd-person `'you'` for the respondent in `Id10435`/`Id10476`, and inappropriate for neonates/children), so spoken aloud `'ท่านได้รับยาต้านไวรัส...'` sounds like asking the respondent about themselves; use `'ผู้เสียชีวิต'`. (BT note: Uses adult honorific 'ท่าน'.)

### M66. `question / Id10087 / label`
- **Item:** `question / Id10087 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10087) Was (s)he injured by an animal or insect (non-venomous)?`
- **Previous Text:** `(Id10087) ท่านได้รับการบาดเจ็บจากสัตว์หรือแมลง (ที่ไม่มีพิษ) หรือไม่`
- **Blind Back-Translation (Before):** `(Id10087) Was he/she (honorific) injured by a (non-venomous) animal or insect`
- **Corrected Text:** `(Id10087) ผู้เสียชีวิตได้รับการบาดเจ็บจากสัตว์หรือแมลง (ที่ไม่มีพิษ) หรือไม่`
- **Verified Back-Translation (After):** `(Id10087) Was the deceased injured by a (non-venomous) animal or insect`
- **Clinical / Verbal Autopsy Rationale:** Pronoun ambiguity & honorific mismatch: uses `'ท่าน'` for the deceased (identical to polite 2nd-person `'you'` for the respondent in `Id10435`/`Id10476`, and inappropriate for neonates/children), so spoken aloud `'ท่านได้รับยาต้านไวรัส...'` sounds like asking the respondent about themselves; use `'ผู้เสียชีวิต'`. (BT note: Uses adult honorific 'ท่าน'.)

### M67. `question / Id10089 / label`
- **Item:** `question / Id10089 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10089) Was (s)he injured by burns/fire?`
- **Previous Text:** `(Id10089) ท่านได้รับการบาดเจ็บจากแผลไหม้ (ไฟลวก) หรือไฟไหม้หรือไม่`
- **Blind Back-Translation (Before):** `(Id10089) Was he/she (honorific) injured from burn wounds (scalding/fire burns) or fire`
- **Corrected Text:** `(Id10089) ผู้เสียชีวิตได้รับการบาดเจ็บจากแผลไหม้ (ไฟลวก) หรือไฟไหม้หรือไม่`
- **Verified Back-Translation (After):** `(Id10089) Was the deceased injured from burns (scalding/fire burns) or fire`
- **Clinical / Verbal Autopsy Rationale:** Pronoun ambiguity & honorific mismatch: uses `'ท่าน'` for the deceased (identical to polite 2nd-person `'you'` for the respondent in `Id10435`/`Id10476`, and inappropriate for neonates/children), so spoken aloud `'ท่านได้รับยาต้านไวรัส...'` sounds like asking the respondent about themselves; use `'ผู้เสียชีวิต'`. (BT note: Uses adult honorific 'ท่าน'.)

### M68. `question / Id10091 / guidance_hint`
- **Item:** `question / Id10091 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Use the local term for firearms, and record the response. If the response to Id10091 is "YES", questions Id10092–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10092.</span>`
- **Previous Text:** `<span style="color:blue">ใช้คำที่คนในท้องถิ่นใช้เรียกอาวุธปืน แล้วบันทึกคำตอบ ถ้าคำตอบของ Id10091 คือ "ใช่" ให้ข้ามคำถาม Id10092–Id10097 ถ้าคำตอบคือ "ไม่ใช่/ไม่ทราบ/ไม่ยอมตอบ" ให้ไปที่ Id10092</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Use the local term people use for firearms and record the answer. If the answer to Id10091 is "Yes", skip questions Id10092–Id10097. If the answer is "No/Don't know/Refused to answer", go to Id10092.</span>`
- **Corrected Text:** `<span style="color:blue">ใช้คำที่คนในท้องถิ่นใช้เรียกอาวุธปืน แล้วบันทึกคำตอบ ถ้าคำตอบของ Id10091 คือ "ใช่" ให้ข้ามคำถาม Id10092–Id10097 ถ้าคำตอบคือ "ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ" ให้ไปที่ Id10092</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Use the term local people use for firearm, then record the answer. If the answer to Id10091 is "Yes", skip questions Id10092–Id10097. If the answer is "No/Don't know/Refused to answer", go to Id10092.</span>`
- **Clinical / Verbal Autopsy Rationale:** Skip-clause option mismatch: quotes `'ไม่ยอมตอบ'` instead of exact `YES_NO_DK_REF/ref` choice `'ปฏิเสธที่จะตอบ'`. (BT note: Uses 'ไม่ยอมตอบ' ('refused to answer') instead of 'ปฏิเสธที่จะตอบ' in skip text.)

### M69. `question / Id10092 / guidance_hint`
- **Item:** `question / Id10092 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The use of sharp instruments such as knife or sword should be recorded here. If the response to Id10092 is "YES", questions Id10093–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10093.</span>`
- **Previous Text:** `<span style="color:blue">ให้บันทึกที่นี่หากใช้ของมีคม เช่น มีดหรือดาบ ถ้าคำตอบของ Id10092 คือ "ใช่" ให้ข้ามคำถาม Id10093–Id10097 ถ้าคำตอบคือ "ไม่ใช่/ไม่ทราบ/ไม่ยอมตอบ" ให้ไปที่ Id10093</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record here if a sharp object such as a knife or sword was used. If the answer to Id10092 is "Yes", skip questions Id10093–Id10097. If the answer is "No/Don't know/Refused to answer", go to Id10093.</span>`
- **Corrected Text:** `<span style="color:blue">ให้บันทึกที่นี่หากใช้ของมีคม เช่น มีดหรือดาบ ถ้าคำตอบของ Id10092 คือ "ใช่" ให้ข้ามคำถาม Id10093–Id10097 ถ้าคำตอบคือ "ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ" ให้ไปที่ Id10093</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record here if a sharp object/weapon such as a knife or sword was used. If the answer to Id10092 is "Yes", skip questions Id10093–Id10097. If the answer is "No/Don't know/Refused to answer", go to Id10093.</span>`
- **Clinical / Verbal Autopsy Rationale:** Skip-clause option mismatch: quotes `'ไม่ยอมตอบ'` instead of exact `YES_NO_DK_REF/ref` choice `'ปฏิเสธที่จะตอบ'`. (BT note: Uses 'ไม่ยอมตอบ' for refused to answer.)

### M70. `question / Id10093 / guidance_hint`
- **Item:** `question / Id10093 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Use the local term for choking of the neck by force, whether by hand, rope or other object. If the response to Id10093 is "YES", questions Id10094–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10096.</span>`
- **Previous Text:** `<span style="color:blue">ใช้คำที่คนในท้องถิ่นใช้เรียกการบีบหรือรัดคออย่างแรง ไม่ว่าจะใช้มือ เชือก หรือสิ่งอื่น ถ้าคำตอบของ Id10093 คือ "ใช่" ให้ข้ามคำถาม Id10094–Id10097 ถ้าคำตอบคือ "ไม่ใช่/ไม่ทราบ/ไม่ยอมตอบ" ให้ไปที่ Id10096</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Use the local term people use for forceful squeezing or strangulation of the neck, whether using hands, rope, or another object. If the answer to Id10093 is "Yes", skip questions Id10094–Id10097. If the answer is "No/Don't know/Refused to answer", go to Id10096.</span>`
- **Corrected Text:** `<span style="color:blue">ใช้คำที่คนในท้องถิ่นใช้เรียกการบีบหรือรัดคออย่างแรง ไม่ว่าจะใช้มือ เชือก หรือสิ่งอื่น ถ้าคำตอบของ Id10093 คือ "ใช่" ให้ข้ามคำถาม Id10094–Id10097 ถ้าคำตอบคือ "ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ" ให้ไปที่ Id10096</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Use the term local people use for forceful squeezing or ligature of the neck, whether using hands, rope, or another object. If the answer to Id10093 is "Yes", skip questions Id10094–Id10097. If the answer is "No/Don't know/Refused to answer", go to Id10096.</span>`
- **Clinical / Verbal Autopsy Rationale:** Skip-clause option mismatch: quotes `'ไม่ยอมตอบ'` instead of exact `YES_NO_DK_REF/ref` choice `'ปฏิเสธที่จะตอบ'`. (BT note: Uses 'ไม่ยอมตอบ' for refused to answer.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M71. `question / Id10096 / hint`
- **Item:** `question / Id10096 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `ซึ่งรวมถึงอุบัติเหตุ และกรณีที่ไม่ทราบว่าเป็นอุบัติเหตุหรือเป็นความรุนแรงที่ตั้งใจทำ`
- **Blind Back-Translation (Before):** `Which includes accidents, and cases where it is unknown whether it was an accident or intentional violence`
- **Corrected Text:** `รวมถึงกรณีอุบัติเหตุ และกรณีที่ไม่ทราบว่าเป็นอุบัติเหตุหรือมีการจงใจใช้ความรุนแรง`
- **Verified Back-Translation (After):** `Including accidental cases and cases where it is unknown whether it was an accident or intentional violence`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (5x question|hint, 2 variants): standardize to canonical Thai phrasing (`รวมถึงกรณีอุบัติเหตุ และกรณีที่ไม่ทราบว่าเป็นอุบัติเหตุหรือมีการจงใจใช้ความรุนแร...`).

### M72. `question / Id10116 / guidance_hint`
- **Item:** `question / Id10116 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Ask this question only if the response to Id10114 was "YES", i.e. it was a stillbirth. In this question we are looking to assess the integrity of the skin of a stillborn baby. Sometimes the term “macerated” is used to describe the skin of stillborn babies. When macerated is used to describe skin, it means that the skin, sometimes discoloured, has peeled or is peeling. Macerated means the body was pulpy. This indicates that the baby has been dead inside the mother or some time. If the term macerated is not used then listen for a similar description of skin integrity – peeling, pulpy, discoloured, etc.After Id10116, if this was a stillbirth, skip to Id10354.</span>`
- **Previous Text:** `<span style="color:blue">ให้ถามคำถามนี้เฉพาะเมื่อคำตอบของ Id10114 คือ “ใช่” คือเป็นกรณีคลอดตาย คำถามนี้ต้องการประเมินสภาพผิวหนังของทารกที่คลอดตาย บางครั้งมีการใช้คำว่า “เปื่อยยุ่ย” (macerated) อธิบายผิวของทารกที่คลอดตาย ซึ่งหมายถึงผิวหนังที่บางครั้งมีสีผิดปกติ และลอกออกหรือกำลังลอกออก ตัวทารกเปื่อยยุ่ย (นิ่มเละ) แสดงว่าทารกเสียชีวิตอยู่ในท้องแม่มาระยะหนึ่งแล้ว ถ้าผู้ตอบไม่ได้ใช้คำว่าเปื่อยยุ่ย ให้ฟังว่ามีการบรรยายสภาพผิวที่คล้ายกันหรือไม่ เช่น ผิวลอก เปื่อย นิ่มเละ สีผิดปกติ เป็นต้น หลังถาม Id10116 แล้ว ถ้าเป็นกรณีคลอดตาย ให้ข้ามไปที่ Id10354</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask this question only when the answer to Id10114 is “Yes”, i.e., a stillbirth case. This question aims to assess the skin condition of a stillborn baby. Sometimes the term “เปื่อยยุ่ย” (macerated) is used to describe the skin of a stillborn baby, meaning skin that is sometimes discolored and peeling off or starting to peel off. A macerated (soft, pulpy) baby's body indicates that the baby had died inside the mother's womb some time earlier. If the respondent does not use the word macerated, listen for similar descriptions of skin condition, such as peeling, macerated, soft/pulpy, discolored skin, etc. After asking Id10116, if it is a stillbirth case, skip to Id10354.</span>`
- **Corrected Text:** `<span style="color:blue">ให้ถามคำถามนี้เฉพาะเมื่อคำตอบของ Id10114 คือ “ใช่” คือเป็นกรณีคลอดตาย คำถามนี้ต้องการประเมินสภาพผิวหนังของทารกที่คลอดตาย บางครั้งมีการใช้คำว่า “เปื่อยยุ่ย” อธิบายผิวของทารกที่คลอดตาย ซึ่งหมายถึงผิวหนังที่บางครั้งมีสีผิดปกติ และลอกออกหรือกำลังลอกออก ตัวทารกเปื่อยยุ่ย (นิ่มเละ) แสดงว่าทารกเสียชีวิตอยู่ในท้องแม่มาระยะหนึ่งแล้ว ถ้าผู้ตอบไม่ได้ใช้คำว่าเปื่อยยุ่ย ให้ฟังว่ามีการบรรยายสภาพผิวที่คล้ายกันหรือไม่ เช่น ผิวลอก เปื่อย นิ่มเละ สีผิดปกติ เป็นต้น หลังถาม Id10116 แล้ว ถ้าเป็นกรณีคลอดตาย ให้ข้ามไปที่ Id10354</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask this question only when the answer to Id10114 is “Yes”, i.e. a stillbirth case. This question seeks to assess the skin condition of a stillborn baby. Sometimes the word “macerated” (เปื่อยยุ่ย) is used to describe the skin of a stillborn baby, meaning skin that sometimes has abnormal color and peels off or is peeling off. A macerated (soft/mushy) baby indicates that the baby had been dead inside the mother's womb for some time. If the respondent does not use the word macerated, listen for similar skin descriptions, such as peeling skin, decaying/macerated, soft/mushy, abnormal color, etc. After asking Id10116, if it is a stillbirth case, skip to Id10354.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `macerated` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical English '(macerated)'.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M73. `question / Id10120_0 / constraint_message`
- **Item:** `question / Id10120_0 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `กรุณากรอกตัวเลขที่น้อยกว่าอายุของทารกแรกเกิดเป็นจำนวนวัน ณ ตอนการเสียชีวิต`
- **Blind Back-Translation (Before):** `Please enter a number less than the newborn baby's age in days at death`
- **Corrected Text:** `กรุณากรอกค่าที่น้อยกว่าอายุของทารกแรกเกิดเป็นจำนวนวันตอนที่เสียชีวิต`
- **Verified Back-Translation (After):** `Please enter a value less than the age of the neonate in days at the time of death`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to canonical Thai phrasing (`กรุณากรอกค่าที่น้อยกว่าอายุของทารกแรกเกิดเป็นจำนวนวันตอนที่เสียชีวิต`).

### M74. `question / Id10125 / guidance_hint`
- **Item:** `question / Id10125 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ย้ำกับผู้ตอบแบบสอบถามว่า เรากำลังถามถึงการวินิจฉัย (การตรวจแล้วบอกว่าเป็นโรคอะไร) โดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Emphasize to the respondent that we are asking about a diagnosis (examination and stating what disease it is) made by a physician (doctor), health worker, or other medical personnel during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M75. `question / Id10125 / hint`
- **Item:** `question / Id10125 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เรากำลังถามถึงการวินิจฉัย (การตรวจแล้วบอกว่าเป็นโรคอะไร) โดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Emphasize to the respondent that we are asking about a diagnosis (examining and telling what disease it is) by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' (during the final illness) ONLY, missing 'or earlier'.)

### M76. `question / Id10125 / label`
- **Item:** `question / Id10125 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10125) Was there any diagnosis by a health professional of tuberculosis?`
- **Previous Text:** `(Id10125) มีบุคลากรทางการแพทย์วินิจฉัยว่าผู้เสียชีวิตเป็นวัณโรคหรือไม่`
- **Blind Back-Translation (Before):** `(Id10125) Did medical personnel diagnose that the deceased person had tuberculosis`
- **Corrected Text:** `(Id10125) บุคลากรทางการแพทย์เคยวินิจฉัยว่าผู้เสียชีวิตเป็นวัณโรคหรือไม่`
- **Verified Back-Translation (After):** `(Id10125) Had medical personnel ever diagnosed the deceased with tuberculosis`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits `'เคย'` ('ever') for lifetime diagnosis. (BT note: Omits 'เคย' (ever).)

### M77. `question / Id10126 / hint`
- **Item:** `question / Id10126 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M78. `question / Id10126 / label`
- **Item:** `question / Id10126 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10126) Was an HIV test ever positive?`
- **Previous Text:** `(Id10126) เคยมีผลตรวจเอชไอวีเป็นบวก (พบเชื้อ) หรือไม่`
- **Blind Back-Translation (Before):** `(Id10126) Was there ever a positive HIV test result (virus detected)`
- **Corrected Text:** `(Id10126) ผู้เสียชีวิตเคยมีผลตรวจเอชไอวีเป็นบวก (พบเชื้อ) หรือไม่`
- **Verified Back-Translation (After):** `(Id10126) Did the deceased ever have a positive HIV test result (virus detected)`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`'ผู้เสียชีวิต'`). (BT note: Omits explicit deceased referent (whose HIV test).)

### M79. `question / Id10127 / guidance_hint`
- **Item:** `question / Id10127 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have AIDS, the final illness in HIV that leads to death. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นเอดส์หรือไม่ (เอดส์คือระยะสุดท้ายของการติดเชื้อเอชไอวีที่ทำให้เสียชีวิต) ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with AIDS (AIDS is the final stage of HIV infection that causes death). Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นเอดส์หรือไม่ (เอดส์คือระยะสุดท้ายของการติดเชื้อเอชไอวีที่ทำให้เสียชีวิต) ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with AIDS (AIDS is the final stage of HIV infection that causes death). Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M80. `question / Id10127 / hint`
- **Item:** `question / Id10127 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M81. `question / Id10128 / guidance_hint`
- **Item:** `question / Id10128 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was done during the illness that led to death, and if “yes” whether the test was positive. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. If the response to this question is "YES", skip to Id10482.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าได้ตรวจหามาลาเรีย (ไข้จับสั่น) (ใช้แผ่นจุ่มตรวจ หรือตรวจเลือดบนแผ่นสไลด์) ในช่วงการเจ็บป่วยที่นำไปสู่การเสียชีวิตหรือไม่ และถ้า “ใช่” ผลตรวจเป็นบวก (พบเชื้อ) หรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย หากคำตอบของคำถามนี้คือ “ใช่” ให้ข้ามไปที่ Id10482</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a test for malaria (chills-and-shivering fever) (using a dipstick or blood test on a slide) was performed during the illness leading to death, and if “Yes”, whether the test result was positive (infection detected). Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness. If the answer to this question is “Yes”, skip to Id10482.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าได้ตรวจหามาลาเรีย (ไข้จับสั่น) (ใช้แผ่นจุ่มตรวจ หรือตรวจเลือดบนแผ่นสไลด์) ในช่วงการเจ็บป่วยที่นำไปสู่การเสียชีวิตหรือไม่ และถ้า “ใช่” ผลตรวจเป็นบวก (พบเชื้อ) หรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น หากคำตอบของคำถามนี้คือ “ใช่” ให้ข้ามไปที่ Id10482</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a test for malaria (chills/shaking fever) (using a dipstick or blood test on a slide) was done during the illness leading to death, and if “Yes”, whether the test result was positive (infection detected). Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier. If the answer to this question is “Yes”, skip to Id10482.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M82. `question / Id10128 / hint`
- **Item:** `question / Id10128 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M83. `question / Id10129 / guidance_hint`
- **Item:** `question / Id10129 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was done during the illness that led to death and if “yes” was it negative. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าได้ตรวจหามาลาเรีย (ไข้จับสั่น) (ใช้แผ่นจุ่มตรวจ หรือตรวจเลือดบนแผ่นสไลด์) ในช่วงการเจ็บป่วยที่นำไปสู่การเสียชีวิตหรือไม่ และถ้า “ใช่” ผลตรวจเป็นลบ (ไม่พบเชื้อ) หรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a test for malaria (chills-and-shivering fever) (using a dipstick or blood test on a slide) was performed during the illness leading to death, and if “Yes”, whether the test result was negative (infection not detected). Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าได้ตรวจหามาลาเรีย (ไข้จับสั่น) (ใช้แผ่นจุ่มตรวจ หรือตรวจเลือดบนแผ่นสไลด์) ในช่วงการเจ็บป่วยที่นำไปสู่การเสียชีวิตหรือไม่ และถ้า “ใช่” ผลตรวจเป็นลบ (ไม่พบเชื้อ) หรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a test for malaria (chills/shaking fever) (using a dipstick or blood test on a slide) was done during the illness leading to death, and if “Yes”, whether the test result was negative (no infection detected). Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M84. `question / Id10129 / hint`
- **Item:** `question / Id10129 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M85. `question / Id10130 / guidance_hint`
- **Item:** `question / Id10130 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a diagnosis of dengue was done during the illness that led to death. There may be a local term for dengue fever. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to ask about dengue fever. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นไข้เลือดออก (ไข้เด็งกี) ในช่วงการเจ็บป่วยที่นำไปสู่การเสียชีวิตหรือไม่ อาจมีคำเรียกไข้เลือดออกที่ใช้กันในท้องถิ่น ถ้ามี ให้ใส่คำนั้นไว้ในแบบสอบถามฉบับแปล และใช้คำนั้นถามเรื่องไข้เลือดออก ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with dengue hemorrhagic fever (dengue fever) during the illness leading to death. There may be a local term used for dengue fever; if so, include that term in the translated questionnaire and use it when asking about dengue fever. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นไข้เลือดออก (ไข้เด็งกี) ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้นหรือไม่ อาจมีคำเรียกไข้เลือดออกที่ใช้กันในท้องถิ่น ถ้ามี ให้ใส่คำนั้นไว้ในแบบสอบถามฉบับแปล และใช้คำนั้นถามเรื่องไข้เลือดออก ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with dengue hemorrhagic fever (dengue fever) during the final illness or earlier. There may be a locally used term for dengue hemorrhagic fever; if so, put that term in the translated questionnaire and use it to ask about dengue hemorrhagic fever. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier'). Sentence 1 also restricts diagnosis check to `'ในช่วงการเจ็บป่วยที่นำไปสู่การเสียชีวิต'` instead of lifetime `'เคย'`.

### M86. `question / Id10130 / hint`
- **Item:** `question / Id10130 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M87. `question / Id10131 / guidance_hint`
- **Item:** `question / Id10131 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a diagnosis of measles was done during the illness that led to death. There may be a local term for measles. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to ask about measles. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่ามีการวินิจฉัยว่าเป็นหัดหรือไม่ ในช่วงการเจ็บป่วยที่นำไปสู่การเสียชีวิต อาจมีคำเรียกหัดในท้องถิ่น ถ้ามี ให้ใส่คำนั้นไว้ในแบบสอบถามที่แปลแล้ว และใช้คำนั้นถามเรื่องหัด เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether there was a diagnosis of measles during the illness leading to death. There may be a local term for measles; if so, include that term in the translated questionnaire and use it when asking about measles. Remind the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นหัดหรือไม่ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น อาจมีคำเรียกหัดในท้องถิ่น ถ้ามี ให้ใส่คำนั้นไว้ในแบบสอบถามที่แปลแล้ว และใช้คำนั้นถามเรื่องหัด ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with measles, during the final illness or earlier. There may be a local term for measles; if so, put that term in the translated questionnaire and use it to ask about measles. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier'). Sentence 1 also restricts diagnosis check to `'ในช่วงการเจ็บป่วยที่นำไปสู่การเสียชีวิต'` instead of lifetime `'เคย'`.

### M88. `question / Id10131 / hint`
- **Item:** `question / Id10131 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M89. `question / Id10131 / label`
- **Item:** `question / Id10131 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10131) Was there any diagnosis by a health professional of measles?`
- **Previous Text:** `(Id10131) บุคลากรทางการแพทย์เคยวินิจฉัยว่าเป็นหัดหรือไม่`
- **Blind Back-Translation (Before):** `(Id10131) Did medical personnel ever diagnose measles`
- **Corrected Text:** `(Id10131) บุคลากรทางการแพทย์เคยวินิจฉัยว่าผู้เสียชีวิตเป็นหัดหรือไม่`
- **Verified Back-Translation (After):** `(Id10131) Had medical personnel ever diagnosed the deceased with measles`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`'ผู้เสียชีวิต'`). (BT note: Omits explicit deceased referent.)

### M90. `question / Id10132 / guidance_hint`
- **Item:** `question / Id10132 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have high blood pressure by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for hypertension. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นความดันโลหิตสูงโดยแพทย์ (หมอ) หรือเจ้าหน้าที่สาธารณสุขคนอื่นหรือไม่ เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย อาจมีคำเรียกความดันโลหิตสูงในท้องถิ่น ถ้ามี ให้ใส่คำนั้นไว้ในแบบสอบถามที่แปลแล้ว และใช้คำนั้นถามเพื่อช่วยให้ผู้ตอบนึกออก</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with high blood pressure (hypertension) by a physician (doctor) or other health worker. Remind the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness. There may be a local term for high blood pressure; if so, include that term in the translated questionnaire and use it when asking to help the respondent recall.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นความดันโลหิตสูงโดยแพทย์ (หมอ) หรือเจ้าหน้าที่สาธารณสุขคนอื่นหรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น อาจมีคำเรียกความดันโลหิตสูงในท้องถิ่น ถ้ามี ให้ใส่คำนั้นไว้ในแบบสอบถามที่แปลแล้ว และใช้คำนั้นถามเพื่อช่วยให้ผู้ตอบนึกออก</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with high blood pressure by a physician (doctor) or other health officer. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier. There may be a local term for high blood pressure; if so, put that term in the translated questionnaire and use it to help the respondent recall.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M91. `question / Id10132 / hint`
- **Item:** `question / Id10132 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M92. `question / Id10132 / label`
- **Item:** `question / Id10132 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10132) Was there any diagnosis by a health professional of high blood pressure?`
- **Previous Text:** `(Id10132) บุคลากรทางการแพทย์เคยวินิจฉัยว่าเป็นความดันโลหิตสูงหรือไม่`
- **Blind Back-Translation (Before):** `(Id10132) Did medical personnel ever diagnose high blood pressure`
- **Corrected Text:** `(Id10132) บุคลากรทางการแพทย์เคยวินิจฉัยว่าผู้เสียชีวิตเป็นความดันโลหิตสูงหรือไม่`
- **Verified Back-Translation (After):** `(Id10132) Had medical personnel ever diagnosed the deceased with high blood pressure`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`'ผู้เสียชีวิต'`). (BT note: Omits explicit deceased referent.)

### M93. `question / Id10133 / guidance_hint`
- **Item:** `question / Id10133 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have heart disease by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคหัวใจโดยแพทย์ (หมอ) หรือเจ้าหน้าที่สาธารณสุขคนอื่นหรือไม่ เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with heart disease by a physician (doctor) or other health worker. Remind the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคหัวใจโดยแพทย์ (หมอ) หรือเจ้าหน้าที่สาธารณสุขคนอื่นหรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with heart disease by a physician (doctor) or other health officer. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M94. `question / Id10133 / hint`
- **Item:** `question / Id10133 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M95. `question / Id10133 / label`
- **Item:** `question / Id10133 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10133) Was there any diagnosis by a health professional of heart disease?`
- **Previous Text:** `(Id10133) บุคลากรทางการแพทย์เคยวินิจฉัยว่าเป็นโรคหัวใจหรือไม่`
- **Blind Back-Translation (Before):** `(Id10133) Did medical personnel ever diagnose heart disease`
- **Corrected Text:** `(Id10133) บุคลากรทางการแพทย์เคยวินิจฉัยว่าผู้เสียชีวิตเป็นโรคหัวใจหรือไม่`
- **Verified Back-Translation (After):** `(Id10133) Had medical personnel ever diagnosed the deceased with heart disease`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`'ผู้เสียชีวิต'`). (BT note: Omits explicit deceased referent.)

### M96. `question / Id10134 / guidance_hint`
- **Item:** `question / Id10134 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have diabetes by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for diabetes. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นเบาหวานจากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขคนอื่นหรือไม่ ให้ย้ำกับผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย อาจมีคำเรียกเบาหวานในท้องถิ่น ถ้ามี ให้ตรวจสอบว่าได้ใส่คำนั้นไว้ในแบบสอบถามฉบับแปลแล้ว และใช้คำท้องถิ่นนั้นในการถามย้ำ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with diabetes by a physician (doctor) or other health worker. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness. There may be a local term for diabetes; if so, make sure that term is included in the translated questionnaire and use that local term when probing.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นเบาหวานจากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขคนอื่นหรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น อาจมีคำเรียกเบาหวานในท้องถิ่น ถ้ามี ให้ตรวจสอบว่าได้ใส่คำนั้นไว้ในแบบสอบถามฉบับแปลแล้ว และใช้คำท้องถิ่นนั้นในการถามย้ำ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with diabetes by a physician (doctor) or other public health personnel. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier. There may be a local term for diabetes; if so, check that it is included in the translated questionnaire and use that local term when probing/repeating.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M97. `question / Id10134 / hint`
- **Item:** `question / Id10134 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ให้ย้ำกับผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M98. `question / Id10134 / label`
- **Item:** `question / Id10134 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10134) Was there any diagnosis by a health professional of diabetes?`
- **Previous Text:** `(Id10134) มีบุคลากรทางการแพทย์วินิจฉัยหรือไม่ว่าผู้เสียชีวิตเป็นเบาหวาน?`
- **Blind Back-Translation (Before):** `(Id10134) Did medical personnel diagnose whether the deceased person had diabetes?`
- **Corrected Text:** `(Id10134) บุคลากรทางการแพทย์เคยวินิจฉัยหรือไม่ว่าผู้เสียชีวิตเป็นเบาหวาน?`
- **Verified Back-Translation (After):** `(Id10134) Had medical personnel ever diagnosed whether the deceased had diabetes?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits `'เคย'` ('ever') for lifetime diagnosis. (BT note: Omits 'เคย' (ever).)

### M99. `question / Id10135 / guidance_hint`
- **Item:** `question / Id10135 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have asthma by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for asthma. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe. You may have to demonstrate how a patient with asthma will struggle to breath.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นหอบหืดจากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขคนอื่นหรือไม่ ให้ย้ำกับผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย อาจมีคำเรียกหอบหืดในท้องถิ่น ถ้ามี ให้ตรวจสอบว่าได้ใส่คำนั้นไว้ในแบบสอบถามฉบับแปลแล้ว และใช้คำท้องถิ่นนั้นในการถามย้ำ คุณอาจต้องทำท่าทางให้ดูว่าผู้ป่วยหอบหืดจะหายใจลำบากอย่างไร</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with asthma by a physician (doctor) or other health worker. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness. There may be a local term for asthma; if so, make sure that term is included in the translated questionnaire and use that local term when probing. You may need to demonstrate how an asthma patient has difficulty breathing.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นหอบหืดจากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขคนอื่นหรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น อาจมีคำเรียกหอบหืดในท้องถิ่น ถ้ามี ให้ตรวจสอบว่าได้ใส่คำนั้นไว้ในแบบสอบถามฉบับแปลแล้ว และใช้คำท้องถิ่นนั้นในการถามย้ำ คุณอาจต้องทำท่าทางให้ดูว่าผู้ป่วยหอบหืดจะหายใจลำบากอย่างไร</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with asthma by a physician (doctor) or other public health personnel. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier. There may be a local term for asthma; if so, check that it is included in the translated questionnaire and use that local term when probing/repeating. You may need to demonstrate/mimic how an asthma patient has difficulty breathing.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M100. `question / Id10135 / hint`
- **Item:** `question / Id10135 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ให้ย้ำกับผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M101. `question / Id10135 / label`
- **Item:** `question / Id10135 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10135) Was there any diagnosis by a health professional of asthma?`
- **Previous Text:** `(Id10135) มีบุคลากรทางการแพทย์วินิจฉัยหรือไม่ว่าผู้เสียชีวิตเป็นหอบหืด?`
- **Blind Back-Translation (Before):** `(Id10135) Did medical personnel diagnose whether the deceased person had asthma?`
- **Corrected Text:** `(Id10135) บุคลากรทางการแพทย์เคยวินิจฉัยหรือไม่ว่าผู้เสียชีวิตเป็นหอบหืด?`
- **Verified Back-Translation (After):** `(Id10135) Had medical personnel ever diagnosed whether the deceased had asthma?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits `'เคย'` ('ever') for lifetime diagnosis. (BT note: Omits 'เคย' (ever).)

### M102. `question / Id10136 / guidance_hint`
- **Item:** `question / Id10136 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have epilepsy by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for epilepsy. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe. You may have to demonstrate an episode of epilepsy.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นลมชัก (ลมบ้าหมู) จากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขคนอื่นหรือไม่ ให้ย้ำกับผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย อาจมีคำเรียกลมชักในท้องถิ่น ถ้ามี ให้ตรวจสอบว่าได้ใส่คำนั้นไว้ในแบบสอบถามฉบับแปลแล้ว และใช้คำท้องถิ่นนั้นในการถามย้ำ คุณอาจต้องทำท่าทางให้ดูอาการชักว่าเป็นอย่างไร</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with epilepsy (ลมบ้าหมู [colloquial/stigmatizing 'mad-pig wind' term for epilepsy]) by a physician (doctor) or other health worker. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness. There may be a local term for epilepsy; if so, make sure that term is included in the translated questionnaire and use that local term when probing. You may need to demonstrate what a seizure looks like.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคลมชัก จากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขคนอื่นหรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น อาจมีคำเรียกลมชักในท้องถิ่น ถ้ามี ให้ตรวจสอบว่าได้ใส่คำนั้นไว้ในแบบสอบถามฉบับแปลแล้ว และใช้คำท้องถิ่นนั้นในการถามย้ำ คุณอาจต้องทำท่าทางให้ดูอาการชักว่าเป็นอย่างไร</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with epilepsy by a physician (doctor) or other public health personnel. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier. There may be a local term for epilepsy; if so, check that it is included in the translated questionnaire and use that local term when probing/repeating. You may need to demonstrate/mimic what a seizure looks like.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier'). Also carries stigmatizing colloquialism `'(ลมบ้าหมู)'`. (BT note: Includes parenthetical '(ลมบ้าหมู)', traditional/colloquial term for epilepsy that can carry stigma in Thai clinical settings.)

### M103. `question / Id10136 / hint`
- **Item:** `question / Id10136 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ให้ย้ำกับผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M104. `question / Id10136 / label`
- **Item:** `question / Id10136 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10136) Was there any diagnosis by a health professional of epilepsy?`
- **Previous Text:** `(Id10136) มีบุคลากรทางการแพทย์วินิจฉัยหรือไม่ว่าผู้เสียชีวิตเป็นลมชัก (ลมบ้าหมู)?`
- **Blind Back-Translation (Before):** `(Id10136) Did medical personnel diagnose whether the deceased person had epilepsy (lom ba mu [old stigmatizing colloquial term for epilepsy])?`
- **Corrected Text:** `(Id10136) บุคลากรทางการแพทย์เคยวินิจฉัยหรือไม่ว่าผู้เสียชีวิตเป็นโรคลมชัก?`
- **Verified Back-Translation (After):** `(Id10136) Had medical personnel ever diagnosed whether the deceased had epilepsy?`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing colloquialism + omits `'เคย'` ('ever'): retains stigmatizing `'(ลมบ้าหมู)'` alongside `'ลมชัก'`; use respectful clinical/community Thai `'โรคลมชัก'` (and include `'เคย'`). (BT note: Carries stigmatizing colloquialism '(ลมบ้าหมู)' alongside 'ลมชัก' (standard respectful term is 'โรคลมชัก'); omits 'เคย' (ever).) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M105. `question / Id10137 / guidance_hint`
- **Item:** `question / Id10137 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have cancer by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for cancer. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นมะเร็งจากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขคนอื่นหรือไม่ ให้ย้ำกับผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย อาจมีคำเรียกมะเร็งในท้องถิ่น ถ้ามี ให้ตรวจสอบว่าได้ใส่คำนั้นไว้ในแบบสอบถามฉบับแปลแล้ว และใช้คำท้องถิ่นนั้นในการถามย้ำ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with cancer by a physician (doctor) or other health worker. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness. There may be a local term for cancer; if so, make sure that term is included in the translated questionnaire and use that local term when probing.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นมะเร็งจากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขคนอื่นหรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น อาจมีคำเรียกมะเร็งในท้องถิ่น ถ้ามี ให้ตรวจสอบว่าได้ใส่คำนั้นไว้ในแบบสอบถามฉบับแปลแล้ว และใช้คำท้องถิ่นนั้นในการถามย้ำ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with cancer by a physician (doctor) or other public health personnel. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier. There may be a local term for cancer; if so, check that it is included in the translated questionnaire and use that local term when probing/repeating.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M106. `question / Id10137 / hint`
- **Item:** `question / Id10137 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ให้ย้ำกับผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M107. `question / Id10137 / label`
- **Item:** `question / Id10137 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10137) Was there any diagnosis by a health professional of cancer?`
- **Previous Text:** `(Id10137) มีบุคลากรทางการแพทย์วินิจฉัยหรือไม่ว่าผู้เสียชีวิตเป็นมะเร็ง?`
- **Blind Back-Translation (Before):** `(Id10137) Did medical personnel diagnose whether the deceased person had cancer?`
- **Corrected Text:** `(Id10137) บุคลากรทางการแพทย์เคยวินิจฉัยหรือไม่ว่าผู้เสียชีวิตเป็นมะเร็ง?`
- **Verified Back-Translation (After):** `(Id10137) Had medical personnel ever diagnosed whether the deceased had cancer?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits `'เคย'` ('ever') for lifetime diagnosis. (BT note: Omits 'เคย' (ever).)

### M108. `question / Id10138 / guidance_hint`
- **Item:** `question / Id10138 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have COPD by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. Persons with COPD have frequent spells of breathlessness along with bouts of cough and sputum, often requiring medical attention for relief and treatment.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคปอดอุดกั้นเรื้อรัง (COPD) [โรคปอดเรื้อรังที่ทำให้หายใจลำบาก] จากแพทย์ (หมอ) หรือเจ้าหน้าที่สาธารณสุขคนอื่นหรือไม่ เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย ผู้ที่เป็นโรคปอดอุดกั้นเรื้อรังจะมีอาการหอบเหนื่อยบ่อย ๆ ร่วมกับไอและมีเสมหะเป็นช่วง ๆ และมักต้องไปพบแพทย์เพื่อบรรเทาอาการและรับการรักษา</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with chronic obstructive pulmonary disease (COPD) [chronic lung disease that causes difficulty breathing] by a physician (doctor) or other health worker. Remind the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness. People with chronic obstructive pulmonary disease experience frequent shortness of breath along with intermittent cough and phlegm, and often need to see a doctor for symptom relief and treatment.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคปอดอุดกั้นเรื้อรัง [โรคปอดเรื้อรังที่ทำให้หายใจลำบาก] จากแพทย์ (หมอ) หรือเจ้าหน้าที่สาธารณสุขคนอื่นหรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น ผู้ที่เป็นโรคปอดอุดกั้นเรื้อรังจะมีอาการหอบเหนื่อยบ่อย ๆ ร่วมกับไอและมีเสมหะเป็นช่วง ๆ และมักต้องไปพบแพทย์เพื่อบรรเทาอาการและรับการรักษา</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with chronic obstructive pulmonary disease [chronic lung disease that makes breathing difficult] by a physician (doctor) or other health officer. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier. People with chronic obstructive pulmonary disease will have frequent shortness of breath along with intermittent cough and phlegm, and often need to see a doctor for symptom relief and treatment.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier'). Also retains raw Latin `'(COPD)'`. Retains raw English/Latin token(s) `COPD` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical Latin '(COPD)'.)

### M109. `question / Id10138 / hint`
- **Item:** `question / Id10138 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M110. `question / Id10138 / label`
- **Item:** `question / Id10138 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10138) Was there any diagnosis by a health professional of Chronic Obstructive Pulmonary Disease (COPD)?`
- **Previous Text:** `(Id10138) มีบุคลากรทางการแพทย์วินิจฉัยว่าเป็นโรคปอดอุดกั้นเรื้อรัง (COPD) [โรคปอดเรื้อรังที่ทำให้หายใจลำบาก] หรือไม่`
- **Blind Back-Translation (Before):** `(Id10138) Did medical personnel diagnose Chronic Obstructive Pulmonary Disease (COPD) [chronic lung disease causing difficulty breathing]`
- **Corrected Text:** `(Id10138) บุคลากรทางการแพทย์เคยวินิจฉัยว่าผู้เสียชีวิตเป็นโรคปอดอุดกั้นเรื้อรัง (โรคปอดเรื้อรังที่ทำให้หายใจลำบาก) หรือไม่`
- **Verified Back-Translation (After):** `(Id10138) Had medical personnel ever diagnosed the deceased with chronic obstructive pulmonary disease (chronic lung disease that makes breathing difficult)`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`'ผู้เสียชีวิต'`); omits `'เคย'` ('ever') for lifetime diagnosis; retains raw Latin `'(COPD)'`. Retains raw English/Latin token(s) `COPD` inside Thai-script string; localize/transliterate into Thai script. (BT note: Parenthetical raw Latin '(COPD)' retained; omits explicit deceased referent and 'เคย' (ever).) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M111. `question / Id10139 / guidance_hint`
- **Item:** `question / Id10139 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have dementia by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for dementia. This is a condition where the person becomes more forgetful usually this happens for old people. If there is a local term, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคสมองเสื่อมจากแพทย์ (หมอ) หรือเจ้าหน้าที่สาธารณสุขคนอื่นหรือไม่ เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย คุณอาจต้องหาคำที่คนในท้องถิ่นใช้เรียกโรคสมองเสื่อม ซึ่งเป็นภาวะที่คนเริ่มหลงลืมง่ายขึ้น มักเกิดกับผู้สูงอายุ ถ้ามีคำเรียกในท้องถิ่น ให้ใส่คำนั้นไว้ในแบบสอบถามที่แปลแล้ว และใช้คำนั้นในการถามเพิ่มเติม</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with dementia by a physician (doctor) or other health worker. Remind the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness. You may need to find the local term people use for dementia, which is a condition where a person becomes increasingly forgetful, usually occurring in older adults. If there is a local term, include it in the translated questionnaire and use it when probing further.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคสมองเสื่อมจากแพทย์ (หมอ) หรือเจ้าหน้าที่สาธารณสุขคนอื่นหรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น คุณอาจต้องหาคำที่คนในท้องถิ่นใช้เรียกโรคสมองเสื่อม ซึ่งเป็นภาวะที่คนเริ่มหลงลืมง่ายขึ้น มักเกิดกับผู้สูงอายุ ถ้ามีคำเรียกในท้องถิ่น ให้ใส่คำนั้นไว้ในแบบสอบถามที่แปลแล้ว และใช้คำนั้นในการถามเพิ่มเติม</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with dementia by a physician (doctor) or other health officer. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier. You may need to find the local term used for dementia, which is a condition where people start becoming forgetful more easily, often occurring in elderly people. If there is a local term, put that term in the translated questionnaire and use it when probing further.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M112. `question / Id10139 / hint`
- **Item:** `question / Id10139 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M113. `question / Id10139 / label`
- **Item:** `question / Id10139 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10139) Was there any diagnosis by a health professional of dementia?`
- **Previous Text:** `(Id10139) มีบุคลากรทางการแพทย์วินิจฉัยว่าเป็นโรคสมองเสื่อม [ภาวะหลงลืมง่าย มักเกิดกับผู้สูงอายุ] หรือไม่`
- **Blind Back-Translation (Before):** `(Id10139) Did medical personnel diagnose dementia [condition of easy forgetfulness, often occurring in the elderly]`
- **Corrected Text:** `(Id10139) บุคลากรทางการแพทย์เคยวินิจฉัยว่าผู้เสียชีวิตเป็นโรคสมองเสื่อม [ภาวะหลงลืมง่าย มักเกิดกับผู้สูงอายุ] หรือไม่`
- **Verified Back-Translation (After):** `(Id10139) Had medical personnel ever diagnosed the deceased with dementia [condition of easy forgetfulness, often occurring in elderly people]`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`'ผู้เสียชีวิต'`); omits `'เคย'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent and 'เคย' (ever).) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M114. `question / Id10140 / guidance_hint`
- **Item:** `question / Id10140 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have depression by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for depression. This is a condition where the person becomes more withdrawn from the family and community, isolated, less communicative and unhappy. If there is a local term for depression, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคซึมเศร้าจากแพทย์ (หมอ) หรือเจ้าหน้าที่สาธารณสุขคนอื่นหรือไม่ เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย คุณอาจต้องหาคำที่คนในท้องถิ่นใช้เรียกโรคซึมเศร้า ซึ่งเป็นภาวะที่คนเก็บตัวห่างจากครอบครัวและชุมชนมากขึ้น แยกตัว พูดคุยน้อยลง และไม่มีความสุข ถ้ามีคำเรียกโรคซึมเศร้าในท้องถิ่น ให้ใส่คำนั้นไว้ในแบบสอบถามที่แปลแล้ว และใช้คำนั้นในการถามเพิ่มเติม</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with depression by a physician (doctor) or other health worker. Remind the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness. You may need to find the local term people use for depression, which is a condition where a person becomes more withdrawn from family and community, isolates themselves, talks less, and is unhappy. If there is a local term for depression, include it in the translated questionnaire and use it when probing further.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคซึมเศร้าจากแพทย์ (หมอ) หรือเจ้าหน้าที่สาธารณสุขคนอื่นหรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น คุณอาจต้องหาคำที่คนในท้องถิ่นใช้เรียกโรคซึมเศร้า ซึ่งเป็นภาวะที่คนเก็บตัวห่างจากครอบครัวและชุมชนมากขึ้น แยกตัว พูดคุยน้อยลง และไม่มีความสุข ถ้ามีคำเรียกโรคซึมเศร้าในท้องถิ่น ให้ใส่คำนั้นไว้ในแบบสอบถามที่แปลแล้ว และใช้คำนั้นในการถามเพิ่มเติม</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with depression by a physician (doctor) or other health officer. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health officer, or other medical personnel during the final illness or earlier. You may need to find the local term used for depression, which is a condition where people withdraw more from family and community, isolate themselves, talk less, and are unhappy. If there is a local term for depression, put that term in the translated questionnaire and use it when probing further.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M115. `question / Id10140 / hint`
- **Item:** `question / Id10140 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness or before that.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M116. `question / Id10140 / label`
- **Item:** `question / Id10140 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10140) Was there any diagnosis by a health professional of depression?`
- **Previous Text:** `(Id10140) มีบุคลากรทางการแพทย์วินิจฉัยว่าเป็นโรคซึมเศร้า [ภาวะที่เก็บตัว แยกตัวจากครอบครัวและชุมชน พูดน้อยลง และไม่มีความสุข] หรือไม่`
- **Blind Back-Translation (Before):** `(Id10140) Did medical personnel diagnose depression [condition of withdrawal, isolating from family and community, speaking less, and unhappiness]`
- **Corrected Text:** `(Id10140) บุคลากรทางการแพทย์เคยวินิจฉัยว่าผู้เสียชีวิตเป็นโรคซึมเศร้า [ภาวะที่เก็บตัว แยกตัวจากครอบครัวและชุมชน พูดน้อยลง และไม่มีความสุข] หรือไม่`
- **Verified Back-Translation (After):** `(Id10140) Did medical personnel ever diagnose the deceased as having depression [a condition of withdrawing oneself, isolating from family and community, speaking less, and being unhappy]?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`'ผู้เสียชีวิต'`); omits `'เคย'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent and 'เคย' (ever).) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M117. `question / Id10141 / guidance_hint`
- **Item:** `question / Id10141 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have a stroke by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for stroke. This is a condition where the person suddenly becomes unconscious and/or has paralysis of one side of the body. If there is a local term for stroke, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคหลอดเลือดสมอง (สโตรก) จากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขอื่นหรือไม่ เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) บุคลากรสาธารณสุข หรือผู้เชี่ยวชาญด้านสุขภาพอื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย อาจมีคำเรียกโรคหลอดเลือดสมองในท้องถิ่น โรคนี้คือภาวะที่คนไข้หมดสติอย่างกะทันหัน และ/หรือมีอาการอัมพาต (แขนขาอ่อนแรง) ครึ่งซีกของร่างกาย หากมีคำเรียกในท้องถิ่น ให้ใส่ไว้ในแบบสอบถามฉบับแปล และใช้คำนั้นในการถามย้ำ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with cerebrovascular disease (stroke) by a physician (doctor) or other public health worker. Remind the respondent that we are asking about a diagnosis by a physician (doctor), public health worker, or other health professional during the final illness. There may be a local term for stroke; this disease is a condition where the patient suddenly loses consciousness and/or has paralysis (limb weakness) on one side of the body. If there is a local term, include it in the translated questionnaire and use it when probing.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคหลอดเลือดสมอง (สโตรก) จากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขอื่นหรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น อาจมีคำเรียกโรคหลอดเลือดสมองในท้องถิ่น โรคนี้คือภาวะที่คนไข้หมดสติอย่างกะทันหัน และ/หรือมีอาการอัมพาต (แขนขาอ่อนแรง) ครึ่งซีกของร่างกาย หากมีคำเรียกในท้องถิ่น ให้ใส่ไว้ในแบบสอบถามฉบับแปล และใช้คำนั้นในการถามย้ำ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with cerebrovascular disease (stroke) by a physician (doctor) or other public health personnel. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness or before that. There may be a local term for cerebrovascular disease (stroke). This disease is a condition in which the patient suddenly loses consciousness and/or has paralysis (limb weakness) of half of the body. If there is a local term, include it in the translated questionnaire and use that term when probing.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M118. `question / Id10141 / hint`
- **Item:** `question / Id10141 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) บุคลากรสาธารณสุข หรือผู้เชี่ยวชาญด้านสุขภาพอื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other health specialist during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness or before that.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M119. `question / Id10141 / label`
- **Item:** `question / Id10141 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10141) Was there any diagnosis by a health professional of stroke?`
- **Previous Text:** `(Id10141) มีบุคลากรสาธารณสุขวินิจฉัยว่าผู้เสียชีวิตเป็นโรคหลอดเลือดสมอง (สโตรก) หรือไม่`
- **Blind Back-Translation (Before):** `(Id10141) Did public health personnel diagnose that the deceased person had cerebrovascular disease (stroke)`
- **Corrected Text:** `(Id10141) บุคลากรสาธารณสุขเคยวินิจฉัยว่าผู้เสียชีวิตเป็นโรคหลอดเลือดสมอง (สโตรก) หรือไม่`
- **Verified Back-Translation (After):** `(Id10141) Did public health personnel ever diagnose the deceased as having cerebrovascular disease (stroke)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits `'เคย'` ('ever') for lifetime diagnosis. (BT note: Omits 'เคย' (ever).) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M120. `question / Id10142 / guidance_hint`
- **Item:** `question / Id10142 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have sickle cell disease by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for sickle disease. This is a condition where the person has thinning of blood and becomes ill repeatedly and diagnosed by examining the blood. If there is a local term, ensure that it is mentioned in the translated questionnaire and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคเม็ดเลือดแดงรูปเคียว (โรคซิกเคิลเซลล์) จากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขอื่นหรือไม่ เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) บุคลากรสาธารณสุข หรือผู้เชี่ยวชาญด้านสุขภาพอื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย อาจมีคำเรียกโรคนี้ในท้องถิ่น โรคนี้คือภาวะที่คนไข้เลือดจางและเจ็บป่วยบ่อยครั้ง และวินิจฉัยได้จากการตรวจเลือด หากมีคำเรียกในท้องถิ่น ให้ใส่ไว้ในแบบสอบถามฉบับแปล และใช้คำนั้นในการถามย้ำ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with sickle cell disease (sickle cell disease) by a physician (doctor) or other public health worker. Remind the respondent that we are asking about a diagnosis by a physician (doctor), public health worker, or other health professional during the final illness. There may be a local term for this disease; this disease is a condition where the patient is anemic and falls ill frequently, and it can be diagnosed by a blood test. If there is a local term, include it in the translated questionnaire and use it when probing.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคเม็ดเลือดแดงรูปเคียว (โรคซิกเคิลเซลล์) จากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขอื่นหรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น อาจมีคำเรียกโรคนี้ในท้องถิ่น โรคนี้คือภาวะที่คนไข้เลือดจางและเจ็บป่วยบ่อยครั้ง และวินิจฉัยได้จากการตรวจเลือด หากมีคำเรียกในท้องถิ่น ให้ใส่ไว้ในแบบสอบถามฉบับแปล และใช้คำนั้นในการถามย้ำ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with sickle-shaped red blood cell disease (sickle cell disease) by a physician (doctor) or other public health personnel. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness or before that. There may be a local term for this disease. This disease is a condition in which the patient is anemic and frequently ill, and can be diagnosed by a blood test. If there is a local term, include it in the translated questionnaire and use that term when probing.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M121. `question / Id10142 / hint`
- **Item:** `question / Id10142 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) บุคลากรสาธารณสุข หรือผู้เชี่ยวชาญด้านสุขภาพอื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other health specialist during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness or before that.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M122. `question / Id10142 / label`
- **Item:** `question / Id10142 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10142) Was there any diagnosis by a health professional of sickle cell disease?`
- **Previous Text:** `(Id10142) มีบุคลากรสาธารณสุขวินิจฉัยว่าผู้เสียชีวิตเป็นโรคเม็ดเลือดแดงรูปเคียว (โรคซิกเคิลเซลล์) หรือไม่`
- **Blind Back-Translation (Before):** `(Id10142) Did public health personnel diagnose that the deceased person had sickle-shaped red blood cell disease (sickle cell disease)`
- **Corrected Text:** `(Id10142) บุคลากรสาธารณสุขเคยวินิจฉัยว่าผู้เสียชีวิตเป็นโรคเม็ดเลือดแดงรูปเคียว (โรคซิกเคิลเซลล์) หรือไม่`
- **Verified Back-Translation (After):** `(Id10142) Did public health personnel ever diagnose the deceased as having sickle-shaped red blood cell disease (sickle cell disease)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits `'เคย'` ('ever') for lifetime diagnosis. (BT note: Omits 'เคย' (ever).) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M123. `question / Id10143 / guidance_hint`
- **Item:** `question / Id10143 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have kidney disease by a physician or any other health worker recently or during the final illness. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for kidney disease. If there is one, ensure that it is mentioned in the translated questionnaire and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคไตจากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขอื่นหรือไม่ ไม่ว่าเมื่อไม่นานมานี้หรือในช่วงการเจ็บป่วยครั้งสุดท้าย เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) บุคลากรสาธารณสุข หรือผู้เชี่ยวชาญด้านสุขภาพอื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย อาจมีคำเรียกโรคไตในท้องถิ่น หากมี ให้ใส่ไว้ในแบบสอบถามฉบับแปล และใช้คำนั้นในการถามย้ำ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with kidney disease by a physician (doctor) or other public health worker, whether recently or during the final illness. Remind the respondent that we are asking about a diagnosis by a physician (doctor), public health worker, or other health professional during the final illness. There may be a local term for kidney disease; if so, include it in the translated questionnaire and use it when probing.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคไตจากแพทย์ (หมอ) หรือบุคลากรสาธารณสุขอื่นหรือไม่ ไม่ว่าเมื่อไม่นานมานี้หรือในช่วงการเจ็บป่วยครั้งสุดท้าย ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น อาจมีคำเรียกโรคไตในท้องถิ่น หากมี ให้ใส่ไว้ในแบบสอบถามฉบับแปล และใช้คำนั้นในการถามย้ำ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with kidney disease by a physician (doctor) or other public health personnel, whether recently or during the final illness. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness or before that. There may be a local term for kidney disease. If there is, include it in the translated questionnaire and use that term when probing.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M124. `question / Id10143 / hint`
- **Item:** `question / Id10143 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) บุคลากรสาธารณสุข หรือผู้เชี่ยวชาญด้านสุขภาพอื่น ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other health specialist during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness or before that.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M125. `question / Id10143 / label`
- **Item:** `question / Id10143 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10143) Was there any diagnosis by a health professional of kidney disease?`
- **Previous Text:** `(Id10143) มีบุคลากรสาธารณสุขวินิจฉัยว่าผู้เสียชีวิตเป็นโรคไตหรือไม่`
- **Blind Back-Translation (Before):** `(Id10143) Did public health personnel diagnose that the deceased person had kidney disease`
- **Corrected Text:** `(Id10143) บุคลากรสาธารณสุขเคยวินิจฉัยว่าผู้เสียชีวิตเป็นโรคไตหรือไม่`
- **Verified Back-Translation (After):** `(Id10143) Did public health personnel ever diagnose the deceased as having kidney disease?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits `'เคย'` ('ever') for lifetime diagnosis. (BT note: Omits 'เคย' (ever).)

### M126. `question / Id10144 / guidance_hint`
- **Item:** `question / Id10144 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have liver disease by a physician or any other health worker recently or during the final illness. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for liver disease. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคตับจากแพทย์ (หมอ) หรือเจ้าหน้าที่สาธารณสุขคนอื่นเมื่อไม่นานมานี้ หรือในช่วงการเจ็บป่วยครั้งสุดท้ายหรือไม่ เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย อาจมีคำเรียกโรคตับในท้องถิ่น หากมี ให้แน่ใจว่าได้ใส่คำนั้นไว้ในแบบสอบถามฉบับแปล และใช้คำท้องถิ่นนั้นในการถามย้ำ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with liver disease by a physician (doctor) or other health worker recently or during the final illness. Remind the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness. There may be a local term for liver disease; if so, make sure to include that term in the translated questionnaire and use that local term when probing.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคตับจากแพทย์ (หมอ) หรือเจ้าหน้าที่สาธารณสุขคนอื่นเมื่อไม่นานมานี้ หรือในช่วงการเจ็บป่วยครั้งสุดท้ายหรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น อาจมีคำเรียกโรคตับในท้องถิ่น หากมี ให้แน่ใจว่าได้ใส่คำนั้นไว้ในแบบสอบถามฉบับแปล และใช้คำท้องถิ่นนั้นในการถามย้ำ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with liver disease by a physician (doctor) or another public health officer recently or during the final illness. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness or before that. There may be a local term for liver disease. If there is, make sure to include that term in the translated questionnaire and use that local term when probing.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier').

### M127. `question / Id10144 / hint`
- **Item:** `question / Id10144 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `เตือนผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness or before that.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M128. `question / Id10148_a / constraint_message`
- **Item:** `question / Id10148_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `กรุณากรอกค่าที่น้อยกว่าอายุของทารกแรกเกิดเป็นจำนวนวัน ณ เวลาที่เสียชีวิต`
- **Blind Back-Translation (Before):** `Please enter a value less than the newborn baby's age in days at the time of death`
- **Corrected Text:** `กรุณากรอกค่าที่น้อยกว่าอายุของทารกแรกเกิดเป็นจำนวนวันตอนที่เสียชีวิต`
- **Verified Back-Translation (After):** `Please enter a value less than the newborn's age in days at the time of death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to canonical Thai phrasing (`กรุณากรอกค่าที่น้อยกว่าอายุของทารกแรกเกิดเป็นจำนวนวันตอนที่เสียชีวิต`).

### M129. `question / Id10148_b / constraint_message`
- **Item:** `question / Id10148_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `หากคำตอบเกิน 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`
- **Blind Back-Translation (Before):** `If the answer exceeds 30 days, ask the respondent to state the duration in months`
- **Corrected Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to canonical Thai phrasing (`ถ้าผู้ตอบแบบสอบถามบอกว่านานกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเป็นจำนวนเดือน`).

### M130. `question / Id10148_c / constraint_message`
- **Item:** `question / Id10148_c / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `โดยทั่วไปคำตอบมักไม่เกิน 60 เดือน หากคำตอบมากกว่า 60 เดือน ให้ยืนยันคำตอบอีกครั้งแล้วใส่ 60`
- **Blind Back-Translation (Before):** `Normally the answer does not exceed 60 months. If the answer is more than 60 months, confirm the answer again then enter 60`
- **Corrected Text:** `คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบมากกว่า 60 เดือน ให้ยืนยันคำตอบอีกครั้งแล้วใส่ 60`
- **Verified Back-Translation (After):** `The likely answer is less than 60 months. If the answer is more than 60 months, confirm the answer again and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 4 variants): standardize to canonical Thai phrasing (`คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบมากกว่า 60 เดือน ให้ยืนยันคำตอบอีก...`).

### M131. `question / Id10148_units / hint`
- **Item:** `question / Id10148_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the fever last less than 1 week (interviewer to enter 6 days); less than two weeks (interviewer to enter 13 days); or more than 2 weeks( interviewer to enter 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `หากผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: มีไข้นานน้อยกว่า 1 สัปดาห์ (ผู้สัมภาษณ์ใส่ 6 วัน) น้อยกว่า 2 สัปดาห์ (ผู้สัมภาษณ์ใส่ 13 วัน) หรือมากกว่า 2 สัปดาห์ (ผู้สัมภาษณ์ใส่ 15 วัน) ใส่เพียง 1 หน่วยเท่านั้น: 0-30 วัน หรือ 1-60 เดือน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, probe: Did the fever last less than 1 week (interviewer enters 6 days), less than 2 weeks (interviewer enters 13 days), or more than 2 weeks (interviewer enters 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Corrected Text:** `หากผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: มีไข้นานน้อยกว่า 1 สัปดาห์ (ผู้สัมภาษณ์ใส่ 6 วัน) น้อยกว่า 2 สัปดาห์ (ผู้สัมภาษณ์ใส่ 13 วัน) หรืออย่างน้อย 2 สัปดาห์ (ผู้สัมภาษณ์ใส่ 15 วัน) ใส่เพียง 1 หน่วยเท่านั้น: 0-30 วัน หรือ 1-60 เดือน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask prompting/leadingly: did they have a fever for less than 1 week (interviewer enters 6 days), less than 2 weeks (interviewer enters 13 days), or at least 2 weeks (interviewer enters 15 days)? Enter only 1 unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'น้อยกว่า 2 สัปดาห์'` (<2 weeks) vs `'มากกว่า 2 สัปดาห์'` (>2 weeks), leaving exact 2 weeks orphaned; align upper branch to `'อย่างน้อย 2 สัปดาห์'` (>=2 weeks). (BT note: Literally 'น้อยกว่า 2 สัปดาห์' (<2w) vs 'มากกว่า 2 สัปดาห์' (>2w), omitting exact 2 weeks.)

### M132. `question / Id10154_a / constraint_message`
- **Item:** `question / Id10154_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `ถ้าผู้ตอบแบบสอบถามบอกว่านานกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเป็นจำนวนเดือน`
- **Blind Back-Translation (Before):** `If the respondent says longer than 30 days, ask the respondent to state as a number of months`
- **Corrected Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|constraint_message, 14 variants): standardize to canonical Thai phrasing (`ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`).

### M133. `question / Id10155 / guidance_hint`
- **Item:** `question / Id10155 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Often a person may just have a dry cough. When someone is suffering from diseases like pneumonia or TB, a bout of cough could end with the spitting of some secretions produced from the breathing tubes in the chest, which is termed as phlegm (sputum).The secretions could be clear or whitish fluid, or coloured (pus), or even blood (see Id10157). There is often a local term for phlegm, which should be used to probe.</span>`
- **Previous Text:** `<span style="color:blue">บ่อยครั้งที่คนป่วยอาจไอแห้ง ๆ เท่านั้น แต่เมื่อเป็นโรคเช่นปอดบวม (ปอดอักเสบ) หรือวัณโรค การไอเป็นชุด ๆ อาจจบลงด้วยการไอหรือขากสารที่ออกมาจากหลอดลม (ท่อที่ใช้ในการหายใจในหน้าอก) ซึ่งเรียกว่าเสมหะ (phlegm/sputum) สารนี้อาจเป็นน้ำใสหรือขาวขุ่น หรือมีสี (หนอง) หรือแม้แต่เป็นเลือด (ดู Id10157) โดยมักมีคำเรียกเสมหะในท้องถิ่น ซึ่งควรใช้คำนั้นในการถามเพื่อให้เข้าใจตรงกัน</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Often a sick person may have only a dry cough, but in diseases such as pneumonia or tuberculosis, bouts of coughing may end with coughing up or expectorating material coming from the bronchi (the breathing tubes in the chest), which is called sputum (phlegm/sputum). This material may be clear or cloudy white fluid, or colored (pus), or even blood (see Id10157). There is usually a local term for phlegm/sputum, which should be used when asking to ensure mutual understanding.</span>`
- **Corrected Text:** `<span style="color:blue">บ่อยครั้งที่คนป่วยอาจไอแห้ง ๆ เท่านั้น แต่เมื่อเป็นโรคเช่นปอดบวม (ปอดอักเสบ) หรือวัณโรค การไอเป็นชุด ๆ อาจจบลงด้วยการไอหรือขากสารที่ออกมาจากหลอดลม (ท่อที่ใช้ในการหายใจในหน้าอก) ซึ่งเรียกว่าเสมหะ สารนี้อาจเป็นน้ำใสหรือขาวขุ่น หรือมีสี (หนอง) หรือแม้แต่เป็นเลือด (ดู Id10157) โดยมักมีคำเรียกเสมหะในท้องถิ่น ซึ่งควรใช้คำนั้นในการถามเพื่อให้เข้าใจตรงกัน</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Often a sick person may only have a dry cough. However, when having a disease such as pneumonia (lung inflammation) or tuberculosis, a coughing fit may end by coughing up or hawking out a substance coming from the bronchi (the tube used for breathing in the chest), which is called sputum. This substance may be clear or cloudy white fluid, or colored (pus), or even bloody (see Id10157). There is usually a local term for sputum, which should be used when asking so that there is mutual understanding.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `phlegm/sputum` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical English '(phlegm/sputum)'.)

### M134. `question / Id10158 / label`
- **Item:** `question / Id10158 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10158) Did (s)he make a whooping sound when coughing?`
- **Previous Text:** `(Id10158) ผู้เสียชีวิตมีเสียงหวีดดังตอนไอหรือไม่`
- **Blind Back-Translation (Before):** `(Id10158) Did the deceased person have a loud whistling/whooping sound when coughing`
- **Corrected Text:** `(Id10158) ผู้เสียชีวิตมีเสียงสูดลมหายใจดังฮู้ปหลังไอหรือไม่`
- **Verified Back-Translation (After):** `(Id10158) Did the deceased have a loud 'whoop' sound when inhaling after coughing?`
- **Clinical / Verbal Autopsy Rationale:** Symptom conflation: uses `'เสียงหวีด'` (the same term used for expiratory wheezing in `Id10173_a`/`select_501`) for pertussis inspiratory `'whooping'` sound after coughing; distinguish inspiratory whoop (`'เสียงวู้ป/เสียงสูดลมหายใจดังฮู้ปหลังไอ'`). (BT note: 'เสียงหวีด' is the same term used for wheezing in Id10173_a/select_501 (doesn't clearly specify inspiratory whoop after cough).) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M135. `question / Id10161 / label`
- **Item:** `question / Id10161 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10161) Calculated number of Days with illness`
- **Previous Text:** `(Id10161) จำนวนวันของการเจ็บป่วยที่คำนวณได้`
- **Blind Back-Translation (Before):** `(Id10161) Calculated number of days of illness`
- **Corrected Text:** `(Id10161) จำนวนวันที่มีอาการหายใจลำบากหรือหายใจไม่ทัน (คำนวณแล้ว)`
- **Verified Back-Translation (After):** `(Id10161) Number of days with difficulty breathing or shortness of breath (calculated)`
- **Clinical / Verbal Autopsy Rationale:** Wrong clinical referent on calculated field (inherited from EN source template): `'จำนวนวันของการเจ็บป่วยที่คำนวณได้'` says 'days of illness' instead of days with difficulty breathing/breathlessness (`'จำนวนวันที่มีอาการหายใจลำบากหรือหายใจไม่ทัน (คำนวณแล้ว)'`). (BT note: Says 'การเจ็บป่วย' (illness) rather than difficulty breathing.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M136. `question / Id10161_0 / hint`
- **Item:** `question / Id10161_0 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `หากไม่ถึง 1 วันหรือ 24 ชั่วโมง ให้กรอก 0 วัน ใช้ 1 สัปดาห์ = 7 วัน ในการนับจำนวนวัน หากไม่ทราบ ให้กรอก "99" หากปฏิเสธที่จะตอบ ให้กรอก "88"`
- **Blind Back-Translation (Before):** `If under 1 day or 24 hours, enter 0 days. Use 1 week = 7 days in counting days. If don't know, enter "99". If refusing to answer, enter "88".`
- **Corrected Text:** `ถ้าน้อยกว่า 1 วันหรือ 24 ชั่วโมง ให้กรอก 0 วัน ใช้ 1 สัปดาห์ = 7 วัน เพื่อนับจำนวนวัน ถ้าไม่ทราบ ให้กรอก "99" ถ้าปฏิเสธที่จะตอบ ให้กรอก "88"`
- **Verified Back-Translation (After):** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to count the number of days. If unknown, enter "99". If refused to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|hint, 2 variants): standardize to canonical Thai phrasing (`ถ้าน้อยกว่า 1 วันหรือ 24 ชั่วโมง ให้กรอก 0 วัน ใช้ 1 สัปดาห์ = 7 วัน เพื่อนับจำน...`).

### M137. `question / Id10161_1 / constraint_message`
- **Item:** `question / Id10161_1 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in another unit.`
- **Previous Text:** `หากคำตอบเกิน 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นหน่วยอื่น`
- **Blind Back-Translation (Before):** `If the answer exceeds 30 days, ask the respondent to state the duration in another unit`
- **Corrected Text:** `หากคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นหน่วยอื่นแทน`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in another unit instead.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|constraint_message, 2 variants): standardize to canonical Thai phrasing (`หากคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นหน่วยอื่นแทน`).

### M138. `question / Id10161_1 / hint`
- **Item:** `question / Id10161_1 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `กรอก 0-30 วัน ไม่ถึง 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Under 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Corrected Text:** `ใส่ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Verified Back-Translation (After):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|hint, 6 variants): standardize to canonical Thai phrasing (`ใส่ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`).

### M139. `question / Id10162 / hint`
- **Item:** `question / Id10162 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `กรอก 1-60 เดือน`
- **Blind Back-Translation (Before):** `Enter 1-60 months`
- **Corrected Text:** `ใส่ 1-60 เดือน`
- **Verified Back-Translation (After):** `Enter 1-60 months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|hint, 4 variants): standardize to canonical Thai phrasing (`ใส่ 1-60 เดือน`).

### M140. `question / Id10167_a / constraint_message`
- **Item:** `question / Id10167_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `กรุณากรอกค่าที่น้อยกว่าอายุเป็นจำนวนวันของทารกแรกเกิดเมื่อเสียชีวิต`
- **Blind Back-Translation (Before):** `Please enter a value less than the age in days of the newborn baby at death`
- **Corrected Text:** `กรุณากรอกค่าที่น้อยกว่าอายุของทารกแรกเกิดเป็นจำนวนวันตอนที่เสียชีวิต`
- **Verified Back-Translation (After):** `Please enter a value less than the newborn's age in days at the time of death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to canonical Thai phrasing (`กรุณากรอกค่าที่น้อยกว่าอายุของทารกแรกเกิดเป็นจำนวนวันตอนที่เสียชีวิต`).

### M141. `question / Id10167_a / hint`
- **Item:** `question / Id10167_a / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `ถ้าน้อยกว่า 1 วันหรือ 24 ชั่วโมง ให้กรอก 0 วัน ใช้ 1 สัปดาห์ = 7 วัน เพื่อนับจำนวนวัน ถ้าไม่ทราบ ให้กรอก “99” ถ้าปฏิเสธที่จะตอบ ให้กรอก “88”`
- **Blind Back-Translation (Before):** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to count days. If don't know, enter “99”. If refusing to answer, enter “88”.`
- **Corrected Text:** `ถ้าน้อยกว่า 1 วันหรือ 24 ชั่วโมง ให้กรอก 0 วัน ใช้ 1 สัปดาห์ = 7 วัน เพื่อนับจำนวนวัน ถ้าไม่ทราบ ให้กรอก "99" ถ้าปฏิเสธที่จะตอบ ให้กรอก "88"`
- **Verified Back-Translation (After):** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to count the number of days. If unknown, enter "99". If refused to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Consistency / living-checklist sweep.

### M142. `question / Id10167_b / constraint_message`
- **Item:** `question / Id10167_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเป็นจำนวนเดือน`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state as a number of months`
- **Corrected Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to canonical Thai phrasing (`ถ้าผู้ตอบแบบสอบถามบอกว่านานกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเป็นจำนวนเดือน`).

### M143. `question / Id10167_b / hint`
- **Item:** `question / Id10167_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `กรอก 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Corrected Text:** `ใส่ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Verified Back-Translation (After):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|hint, 6 variants): standardize to canonical Thai phrasing (`ใส่ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`).

### M144. `question / Id10167_c / constraint_message`
- **Item:** `question / Id10167_c / constraint_message`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบมากกว่า 60 เดือน ให้ยืนยันคำตอบอีกครั้งแล้วกรอก 60`
- **Blind Back-Translation (Before):** `The likely answer is less than 60 months. If the answer is more than 60 months, confirm the answer again then enter 60`
- **Corrected Text:** `คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบมากกว่า 60 เดือน ให้ยืนยันคำตอบอีกครั้งแล้วใส่ 60`
- **Verified Back-Translation (After):** `The likely answer is less than 60 months. If the answer is more than 60 months, confirm the answer again and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Consistency / living-checklist sweep.

### M145. `question / Id10167_c / hint`
- **Item:** `question / Id10167_c / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `กรอก 1-60 เดือน`
- **Blind Back-Translation (Before):** `Enter 1-60 months`
- **Corrected Text:** `ใส่ 1-60 เดือน`
- **Verified Back-Translation (After):** `Enter 1-60 months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|hint, 4 variants): standardize to canonical Thai phrasing (`ใส่ 1-60 เดือน`).

### M146. `question / Id10167_units / guidance_hint`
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
<span style="color:blue">โดยปกติ ระยะเวลาที่หายใจเร็วในกรณีปอดบวม (ปอดอักเสบ) จะใกล้เคียงกับระยะเวลาของการเจ็บป่วยครั้งสุดท้าย ถ้าผู้ตอบแบบสอบถามบอกว่าการหายใจเร็วนานกว่าการเจ็บป่วยครั้งสุดท้าย (แบบสอบถาม WHO VA ปี 2022 สำหรับการเสียชีวิตของเด็กอายุตั้งแต่ต่ำกว่า 4 สัปดาห์ถึง 11 ปี) ให้ชี้แจงว่าคุณกำลังถามถึงการหายใจเร็วในช่วงการเจ็บป่วยครั้งสุดท้าย เลือกหน่วยที่เหมาะสมที่สุดตามคำตอบ คือ วัน หรือ เดือน คำตอบที่ใช้ได้คือ 0–30 วัน หรือ 1–60 เดือน ถ้าน้อยกว่า 1 วัน หรือ 24 ชั่วโมง ให้ใส่ “0” วัน ให้นับ 1 สัปดาห์ = 7 วัน คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบที่ได้มากกว่า 60 เดือน ให้ถามยืนยันอีกครั้ง แล้วใส่ "60" ถ้าผู้ตอบแบบสอบถามจำระยะเวลาที่หายใจเร็วได้ไม่แน่ชัด ให้ช่วยถามนำและบันทึกตามสิ่งที่สำคัญทางการแพทย์ ถ้าหายใจเร็วนาน:</span>
<span style="color:blue">● น้อยกว่า 2 สัปดาห์ - ผู้สัมภาษณ์ใส่ 13 วัน;</span>
<span style="color:blue">● อย่างน้อย 2 สัปดาห์ – ผู้สัมภาษณ์ใส่ 15 วัน</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Normally, the duration of fast breathing in pneumonia cases is close to the duration of the final illness. If the respondent says fast breathing lasted longer than the final illness (2022 WHO VA questionnaire for deaths of children aged from under 4 weeks to 11 years), clarify that you are asking about fast breathing during the final illness. Select the most appropriate unit based on the answer: days or months. Valid answers are 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Count 1 week = 7 days. Likely answers are less than 60 months; if the answer obtained is more than 60 months, ask to confirm again and enter "60". If the respondent cannot clearly remember how long the fast breathing lasted, prompt and record according to clinical significance. If fast breathing lasted:</span>
<span style="color:blue">● Less than 2 weeks - interviewer enters 13 days;</span>
<span style="color:blue">● At least 2 weeks – interviewer enters 15 days</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">โดยปกติ ระยะเวลาที่หายใจเร็วในกรณีปอดบวม (ปอดอักเสบ) จะใกล้เคียงกับระยะเวลาของการเจ็บป่วยครั้งสุดท้าย ถ้าผู้ตอบแบบสอบถามบอกว่าการหายใจเร็วนานกว่าการเจ็บป่วยครั้งสุดท้าย (แบบสอบถามการสัมภาษณ์หาสาเหตุการเสียชีวิตขององค์การอนามัยโลก ปี 2022 สำหรับการเสียชีวิตของเด็กอายุตั้งแต่ 4 สัปดาห์ถึง 11 ปี) ให้ชี้แจงว่าคุณกำลังถามถึงการหายใจเร็วในช่วงการเจ็บป่วยครั้งสุดท้าย เลือกหน่วยที่เหมาะสมที่สุดตามคำตอบ คือ วัน หรือ เดือน คำตอบที่ใช้ได้คือ 0–30 วัน หรือ 1–60 เดือน ถ้าน้อยกว่า 1 วัน หรือ 24 ชั่วโมง ให้ใส่ “0” วัน ให้นับ 1 สัปดาห์ = 7 วัน คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบที่ได้มากกว่า 60 เดือน ให้ถามยืนยันอีกครั้ง แล้วใส่ "60" ถ้าผู้ตอบแบบสอบถามจำระยะเวลาที่หายใจเร็วได้ไม่แน่ชัด ให้ช่วยถามนำและบันทึกตามสิ่งที่สำคัญทางการแพทย์ ถ้าหายใจเร็วนาน:</span>
<span style="color:blue">● น้อยกว่า 2 สัปดาห์ - ผู้สัมภาษณ์ใส่ 13 วัน;</span>
<span style="color:blue">● อย่างน้อย 2 สัปดาห์ – ผู้สัมภาษณ์ใส่ 15 วัน</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Normally, the duration of fast breathing in cases of pneumonia (lung inflammation) is close to the duration of the final illness. If the respondent says that the fast breathing lasted longer than the final illness (WHO 2022 verbal autopsy questionnaire for deaths of children aged from 4 weeks to 11 years), clarify that you are asking about fast breathing during the final illness. Choose the most appropriate unit according to the answer, i.e., days or months. Valid answers are 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Count 1 week = 7 days. The likely answer is less than 60 months. If the answer obtained is more than 60 months, ask to confirm again and then enter "60". If the respondent cannot clearly recall the duration of fast breathing, help prompt them and record according to what is medically important. If fast breathing lasted:</span>
<span style="color:blue">● Less than 2 weeks - interviewer enters 13 days;</span>
<span style="color:blue">● At least 2 weeks – interviewer enters 15 days</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Corrupted WHO boilerplate + wrong age lower bound: splices `'(แบบสอบถาม WHO VA ปี 2022 สำหรับการเสียชีวิตของเด็กอายุตั้งแต่ต่ำกว่า 4 สัปดาห์ถึง 11 ปี)'` where `'ต่ำกว่า 4 สัปดาห์'` ('under 4 weeks') inverts the child module lower bound `'ตั้งแต่ 4 สัปดาห์ถึง 11 ปี'`, and retains raw Latin `'WHO VA'`. Retains raw English/Latin token(s) `WHO, VA` inside Thai-script string; localize/transliterate into Thai script. (BT note: Notice '(แบบสอบถาม WHO VA ปี 2022 สำหรับการเสียชีวิตของเด็กอายุตั้งแต่ต่ำกว่า 4 สัปดาห์ถึง 11 ปี)' says 'from under 4 weeks to 11 years' ('ต่ำกว่า 4 สัปดาห์' = under 4 weeks, instead of 4 weeks to 11 years!).)

### M147. `question / Id10167_units / hint`
- **Item:** `question / Id10167_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the difficulty breathing last for less than 2 weeks (interviewer to enter 13 days), or for at least 2 weeks (interviewer to enter 15 days)?`
- **Previous Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: การหายใจลำบากนานน้อยกว่า 2 สัปดาห์ (ผู้สัมภาษณ์ใส่ 13 วัน) หรือนานอย่างน้อย 2 สัปดาห์ (ผู้สัมภาษณ์ใส่ 15 วัน)?`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, probe: Did difficulty breathing last less than 2 weeks (interviewer enters 13 days) or last at least 2 weeks (interviewer enters 15 days)?`
- **Corrected Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: การหายใจเร็วนานน้อยกว่า 2 สัปดาห์ (ผู้สัมภาษณ์ใส่ 13 วัน) หรือนานอย่างน้อย 2 สัปดาห์ (ผู้สัมภาษณ์ใส่ 15 วัน)?`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask prompting/leadingly: did the fast breathing last less than 2 weeks (interviewer enters 13 days) or at least 2 weeks (interviewer enters 15 days)?`
- **Clinical / Verbal Autopsy Rationale:** Wrong clinical symptom in fallback prompt: asks `'การหายใจลำบากเป็นอยู่นาน...'` ('difficulty breathing') instead of fast breathing (`'การหายใจเร็วเป็นอยู่นาน...'`). (BT note: Says 'การหายใจลำบาก' (difficulty breathing) instead of fast breathing (การหายใจเร็ว).)

### M148. `question / Id10171 / guidance_hint`
- **Item:** `question / Id10171 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">In advanced stages of heart failure, or COPD, breathlessness even occurs when lying flat, and often interferes with sleep. In many instances, the person sleeps in a propped up position with several pillows to support the back and neck. Ask whether the deceased was breathless while lying flat during the final illness, and record the response.</span>`
- **Previous Text:** `<span style="color:blue">ในระยะรุนแรงของภาวะหัวใจล้มเหลว (หัวใจทำงานไม่พอ) หรือโรคปอดเรื้อรัง (COPD) อาการเหนื่อยหอบอาจเกิดขึ้นแม้ตอนนอนราบ และมักรบกวนการนอน หลายรายต้องนอนหนุนหลังและคอด้วยหมอนหลายใบ ให้ถามว่าผู้เสียชีวิตมีอาการหายใจลำบากเวลานอนราบในช่วงการเจ็บป่วยครั้งสุดท้ายหรือไม่ แล้วบันทึกคำตอบ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In severe stages of heart failure (insufficient heart function) or chronic lung disease (COPD), breathlessness may occur even when lying flat and often disturbs sleep; many patients need to prop up their back and neck with several pillows. Ask whether the deceased had difficulty breathing when lying flat during the final illness and record the answer.</span>`
- **Corrected Text:** `<span style="color:blue">ในระยะรุนแรงของภาวะหัวใจล้มเหลว (หัวใจทำงานไม่พอ) หรือโรคปอดเรื้อรัง อาการเหนื่อยหอบอาจเกิดขึ้นแม้ตอนนอนราบ และมักรบกวนการนอน หลายรายต้องนอนหนุนหลังและคอด้วยหมอนหลายใบ ให้ถามว่าผู้เสียชีวิตมีอาการหายใจลำบากเวลานอนราบในช่วงการเจ็บป่วยครั้งสุดท้ายหรือไม่ แล้วบันทึกคำตอบ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In the severe stage of heart failure (insufficient heart function) or chronic lung disease, breathlessness may occur even when lying flat and often disturbs sleep. Many cases must sleep propping up their back and neck with several pillows. Ask whether the deceased had difficulty breathing when lying flat during the final illness, and record the answer.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COPD` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical Latin '(COPD)'.)

### M149. `question / Id10173 / label`
- **Item:** `question / Id10173 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10173) During the illness that led to death did his/her breathing sound like any of the following:`
- **Previous Text:** `(Id10173) ในช่วงการเจ็บป่วยที่นำไปสู่การเสียชีวิต การหายใจของผู้ล่วงลับมีเสียงเหมือนข้อใดต่อไปนี้บ้าง:`
- **Blind Back-Translation (Before):** `(Id10173) During the illness that led to death, did the deceased's breathing sound like any of the following:`
- **Corrected Text:** `(Id10173) ในช่วงการเจ็บป่วยที่นำไปสู่การเสียชีวิต การหายใจของผู้เสียชีวิตมีเสียงเหมือนข้อใดต่อไปนี้บ้าง:`
- **Verified Back-Translation (After):** `(Id10173) During the illness that led to death, did the deceased's breathing sound like any of the following:`
- **Clinical / Verbal Autopsy Rationale:** Literary/inconsistent deceased referent: uses `'ผู้ล่วงลับ'` ('the departed') instead of canonical `'ผู้เสียชีวิต'` used across the instrument. (BT note: Uses 'ผู้ล่วงลับ'.)

### M150. `question / Id10173_a / guidance_hint`
- **Item:** `question / Id10173_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Wheezing is a whistling sound that comes from the chest while breathing out. The VA interviewer should be trained to demonstrate wheezing to the respondent. Play audio file if available. </span>`
- **Previous Text:** `<span style="color:blue">เสียงหวีด (wheezing) คือเสียงคล้ายเสียงผิวปากที่ออกมาจากหน้าอกตอนหายใจออก ผู้สัมภาษณ์ VA ควรได้รับการฝึกให้ทำเสียงหวีดให้ผู้ตอบแบบสอบถามฟังเป็นตัวอย่าง ถ้ามีไฟล์เสียงให้เปิดให้ฟัง </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Wheezing (wheezing) is a whistle-like sound coming from the chest when breathing out. VA interviewers should be trained to demonstrate the wheezing sound for the respondent; if an audio file is available, play it for them. </span>`
- **Corrected Text:** `<span style="color:blue">เสียงหวีด คือเสียงคล้ายเสียงผิวปากที่ออกมาจากหน้าอกตอนหายใจออก ผู้สัมภาษณ์หาสาเหตุการเสียชีวิต ควรได้รับการฝึกให้ทำเสียงหวีดให้ผู้ตอบแบบสอบถามฟังเป็นตัวอย่าง ถ้ามีไฟล์เสียงให้เปิดให้ฟัง </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Wheezing sound is a whistle-like sound coming from the chest when exhaling. Verbal autopsy interviewers should be trained to make a wheezing sound as an example for the respondent to hear. If there is an audio file, play it for them to hear. </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `wheezing, VA` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical English '(wheezing)'.)

### M151. `question / Id10173_a / label`
- **Item:** `question / Id10173_a / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10173_a) Did (s)he have wheezing?`
- **Previous Text:** `(Id10173_a) ผู้ล่วงลับมีเสียงหวีดตอนหายใจ (wheezing) หรือไม่`
- **Blind Back-Translation (Before):** `(Id10173_a) Did the deceased have a whistling/wheezing sound when breathing (wheezing)`
- **Corrected Text:** `(Id10173_a) ผู้เสียชีวิตมีเสียงหวีดตอนหายใจ หรือไม่`
- **Verified Back-Translation (After):** `(Id10173_a) Did the deceased have a wheezing sound when breathing?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `wheezing` inside Thai-script string; localize/transliterate into Thai script. Literary/inconsistent deceased referent: uses `'ผู้ล่วงลับ'` ('the departed') instead of canonical `'ผู้เสียชีวิต'` used across the instrument. (BT note: Parenthetical raw Latin '(wheezing)' retained; uses 'ผู้ล่วงลับ'.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M152. `question / Id10173_nc / constraint_message`
- **Item:** `question / Id10173_nc / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select "Don't know" or "refuse" or "no" together with other options. Please go back and correct the selection.`
- **Previous Text:** `ไม่สามารถเลือก “ไม่ทราบ” หรือ “ปฏิเสธที่จะตอบ” หรือ “ไม่ใช่” พร้อมกับตัวเลือกอื่นได้ กรุณากลับไปแก้ไขการเลือก`
- **Blind Back-Translation (Before):** `Cannot select “Don't know” or “Refuse to answer” or “No” together with other options. Please go back and correct the selection`
- **Corrected Text:** `ไม่สามารถเลือก “ไม่ทราบ” หรือ “ปฏิเสธที่จะตอบ” หรือ “ไม่มีข้อใดเลย” พร้อมกับตัวเลือกอื่นได้ กรุณากลับไปแก้ไขการเลือก`
- **Verified Back-Translation (After):** `Cannot select “Unknown” or “Refused to answer” or “None of the above” together with other options. Please go back and revise the selection.`
- **Clinical / Verbal Autopsy Rationale:** Quoted choice mismatch: quotes `'"ไม่ใช่"'` instead of exact `select_501/no` option `'"ไม่มีข้อใดเลย"'` ('None of the above').

### M153. `question / Id10173_nc / guidance_hint`
- **Item:** `question / Id10173_nc / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">VA interviewers should be aware of and be able to describe and/or demonstrate these examples of difficulty in breathing which produce abnormal sounds, and record the response accordingly. These include a whistling sound (commonly called wheezing). Other abnormal sounds produced during difficult breathing in neonates with respiratory illness are stridor (noisy while breathing in) and grunting (noisy while breathing out). Use audio files if available. Demonstrate the three different types of breathing and ask whether (s)he had any of them. Select the relevant box.</span>`
- **Previous Text:** `<span style="color:blue">ผู้สัมภาษณ์ VA ควรรู้จัก และสามารถอธิบายและ/หรือทำเสียงให้ฟังเป็นตัวอย่างของอาการหายใจลำบากที่ทำให้เกิดเสียงผิดปกติเหล่านี้ แล้วบันทึกคำตอบให้ตรงตามที่ได้ยิน ได้แก่ เสียงคล้ายผิวปาก (ที่เรียกกันทั่วไปว่าเสียงหวีด หรือ wheezing) นอกจากนี้ เสียงผิดปกติอื่นที่พบเมื่อทารกแรกเกิดที่เจ็บป่วยเกี่ยวกับระบบทางเดินหายใจหายใจลำบาก ได้แก่ เสียงหายใจเข้าดังหวีดแหลม (stridor คือมีเสียงดังตอนหายใจเข้า) และเสียงครางตอนหายใจออก (grunting คือมีเสียงดังตอนหายใจออก) ถ้ามีไฟล์เสียงให้เปิดให้ฟัง ให้ทำเสียงการหายใจทั้งสามแบบให้ฟัง แล้วถามว่าผู้ล่วงลับมีแบบใดแบบหนึ่งหรือไม่ จากนั้นเลือกช่องที่ตรงกัน</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The VA interviewer should know and be able to explain and/or demonstrate examples of these abnormal breathing difficulty sounds, and record the answer accurately as heard. These include a whistling-like sound (commonly called wheezing, or wheezing). In addition, other abnormal sounds found when neonates with respiratory illness have difficulty breathing include a high-pitched inspiratory sound (stridor, meaning a loud sound when breathing in) and an expiratory groaning sound (grunting, meaning a loud sound when breathing out). If audio files are available to play, demonstrate all three breathing sounds and ask whether the deceased had any of them, then select the matching box.</span>`
- **Corrected Text:** `<span style="color:blue">ผู้สัมภาษณ์หาสาเหตุการเสียชีวิต ควรรู้จัก และสามารถอธิบายและ/หรือทำเสียงให้ฟังเป็นตัวอย่างของอาการหายใจลำบากที่ทำให้เกิดเสียงผิดปกติเหล่านี้ แล้วบันทึกคำตอบให้ตรงตามที่ได้ยิน ได้แก่ เสียงคล้ายผิวปาก (ที่เรียกกันทั่วไปว่าเสียงหวีด ) นอกจากนี้ เสียงผิดปกติอื่นที่พบเมื่อทารกแรกเกิดที่เจ็บป่วยเกี่ยวกับระบบทางเดินหายใจหายใจลำบาก ได้แก่ เสียงหายใจเข้าดังหวีดแหลม (สตริดอร์ คือมีเสียงดังตอนหายใจเข้า) และเสียงครางตอนหายใจออก (กรันติง คือมีเสียงครางดังตอนหายใจออก) ถ้ามีไฟล์เสียงให้เปิดให้ฟัง ให้ทำเสียงการหายใจทั้งสามแบบให้ฟัง แล้วถามว่าผู้เสียชีวิตมีแบบใดแบบหนึ่งหรือไม่ จากนั้นเลือกช่องที่ตรงกัน</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Verbal autopsy interviewers should know and be able to explain and/or demonstrate by sound as an example the breathing difficulty symptoms that produce these abnormal sounds, and record the answer accurately as heard: a whistle-like sound (commonly called wheezing sound). In addition, other abnormal sounds found when a newborn with respiratory illness has difficulty breathing include a high-pitched whistling sound on inhalation (stridor, meaning a loud sound when inhaling) and a groaning sound on exhalation (grunting, meaning a loud groaning sound when exhaling). If there is an audio file, play it for them to listen. Demonstrate all three breathing sounds, then ask whether the deceased had any one of them, and then select the matching box.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA, wheezing, stridor, grunting` inside Thai-script string; localize/transliterate into Thai script. Literary/inconsistent deceased referent: uses `'ผู้ล่วงลับ'` ('the departed') instead of canonical `'ผู้เสียชีวิต'` used across the instrument. (BT note: Contains English terms 'wheezing', 'stridor', and 'grunting' in parentheses.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M154. `question / Id10173_nc / label`
- **Item:** `question / Id10173_nc / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10173_nc) Did his/her breathing sound like any of the following:`
- **Previous Text:** `(Id10173_nc) การหายใจของผู้ล่วงลับมีเสียงเหมือนข้อใดต่อไปนี้บ้าง:`
- **Blind Back-Translation (Before):** `(Id10173_nc) Did the deceased's breathing sound like any of the following:`
- **Corrected Text:** `(Id10173_nc) การหายใจของผู้เสียชีวิตมีเสียงเหมือนข้อใดต่อไปนี้บ้าง:`
- **Verified Back-Translation (After):** `(Id10173_nc) Did the deceased's breathing sound like any of the following:`
- **Clinical / Verbal Autopsy Rationale:** Literary/inconsistent deceased referent: uses `'ผู้ล่วงลับ'` ('the departed') instead of canonical `'ผู้เสียชีวิต'` used across the instrument. (BT note: Uses literary 'ผู้ล่วงลับ' (the departed) instead of 'ผู้เสียชีวิต'.)

### M155. `question / Id10174 / guidance_hint`
- **Item:** `question / Id10174 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Chest pain has many possible causes that fall into two major categories: cardiac and non-cardiac causes. This question aims to identify whether chest pain occurred during the illness preceding death, and to identify cardiac chest pain related to heart attack. Cardiac chest pain starts suddenly, is often very severe, lasts for about 30 minutes to an hour, and usually subsides only with medical attention. On the other hand, non-cardiac chest pain is less severe, is usually aggravated by breathing or coughing; and lasts several days. If necessary, clarify what is meant by chest pain according to the types above, and record the response accordingly. If "NO/DK/Ref", skip to Id10181.</span>`
- **Previous Text:** `<span style="color:blue">อาการปวดหน้าอกมีสาเหตุได้หลายอย่าง แบ่งเป็นสองกลุ่มใหญ่ คือ สาเหตุจากหัวใจ และสาเหตุที่ไม่ได้มาจากหัวใจ คำถามนี้ต้องการทราบว่าในช่วงการเจ็บป่วยก่อนการเสียชีวิตมีอาการปวดหน้าอกหรือไม่ และเพื่อแยกอาการปวดหน้าอกจากหัวใจที่เกี่ยวกับโรคหัวใจวาย อาการปวดหน้าอกจากหัวใจจะเริ่มขึ้นทันที มักปวดรุนแรงมาก ปวดนานประมาณ 30 นาทีถึงหนึ่งชั่วโมง และมักดีขึ้นเมื่อได้รับการรักษาทางการแพทย์เท่านั้น ส่วนอาการปวดหน้าอกที่ไม่ได้มาจากหัวใจจะปวดไม่รุนแรงเท่า มักปวดมากขึ้นเมื่อหายใจหรือไอ และปวดอยู่หลายวัน ถ้าจำเป็น ให้อธิบายความหมายของอาการปวดหน้าอกตามชนิดข้างต้น แล้วบันทึกคำตอบให้ตรงตามที่ผู้ตอบแบบสอบถามบอก ถ้าตอบ “ไม่” / “ไม่ทราบ” / “ปฏิเสธที่จะตอบ” ให้ข้ามไปที่ Id10181</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Chest pain can have many causes, divided into two broad groups: cardiac causes and non-cardiac causes. This question seeks to determine whether chest pain occurred during the illness before death, and to distinguish cardiac chest pain associated with heart attack. Cardiac chest pain starts suddenly, is usually very severe, lasts about 30 minutes to an hour, and usually improves only with medical treatment. Non-cardiac chest pain is less severe, often worsens when breathing or coughing, and lasts for several days. If necessary, explain the meaning of chest pain according to the types above and record the answer matching what the respondent states. If the answer is “No” / “Don't know” / “Refused to answer”, skip to Id10181.</span>`
- **Corrected Text:** `<span style="color:blue">อาการปวดหน้าอกมีสาเหตุได้หลายอย่าง แบ่งเป็นสองกลุ่มใหญ่ คือ สาเหตุจากหัวใจ และสาเหตุที่ไม่ได้มาจากหัวใจ คำถามนี้ต้องการทราบว่าในช่วงการเจ็บป่วยก่อนการเสียชีวิตมีอาการปวดหน้าอกหรือไม่ และเพื่อแยกอาการปวดหน้าอกจากหัวใจที่เกี่ยวกับโรคหัวใจวาย อาการปวดหน้าอกจากหัวใจจะเริ่มขึ้นทันที มักปวดรุนแรงมาก ปวดนานประมาณ 30 นาทีถึงหนึ่งชั่วโมง และมักดีขึ้นเมื่อได้รับการรักษาทางการแพทย์เท่านั้น ส่วนอาการปวดหน้าอกที่ไม่ได้มาจากหัวใจจะปวดไม่รุนแรงเท่า มักปวดมากขึ้นเมื่อหายใจหรือไอ และปวดอยู่หลายวัน ถ้าจำเป็น ให้อธิบายความหมายของอาการปวดหน้าอกตามชนิดข้างต้น แล้วบันทึกคำตอบให้ตรงตามที่ผู้ตอบแบบสอบถามบอก ถ้าตอบ “ไม่ใช่” / “ไม่ทราบ” / “ปฏิเสธที่จะตอบ” ให้ข้ามไปที่ Id10181</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Chest pain can have many causes, divided into two main groups: cardiac causes and non-cardiac causes. This question aims to find out whether there was chest pain during the illness before death, and to distinguish cardiac chest pain related to heart failure/heart attack. Cardiac chest pain starts suddenly, is usually very severe, lasts about 30 minutes to one hour, and usually improves only with medical treatment. Non-cardiac chest pain is not as severe, usually worsens when breathing or coughing, and lasts for several days. If necessary, explain the meaning of chest pain according to the types above, and record the answer accurately as told by the respondent. If the answer is “No” / “Unknown” / “Refused to answer”, skip to Id10181.</span>`
- **Clinical / Verbal Autopsy Rationale:** Skip-clause option mismatch: quotes `'“ไม่”'` instead of exact `YES_NO_DK_REF/no` choice `'“ไม่ใช่”'`.

### M156. `question / Id10174 / label`
- **Item:** `question / Id10174 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10174) Did (s)he have chest pain?`
- **Previous Text:** `(Id10174) ผู้ล่วงลับมีอาการปวดหน้าอกหรือไม่`
- **Blind Back-Translation (Before):** `(Id10174) Did the deceased have chest pain`
- **Corrected Text:** `(Id10174) ผู้เสียชีวิตมีอาการปวดหน้าอกหรือไม่`
- **Verified Back-Translation (After):** `(Id10174) Did the deceased have chest pain?`
- **Clinical / Verbal Autopsy Rationale:** Literary/inconsistent deceased referent: uses `'ผู้ล่วงลับ'` ('the departed') instead of canonical `'ผู้เสียชีวิต'` used across the instrument. (BT note: Uses 'ผู้ล่วงลับ'.)

### M157. `question / Id10176 / guidance_hint`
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
<span style="color:blue">อาการปวดหน้าอกที่เกิดจากโรคหัวใจมักเริ่มเป็นอย่างเฉียบพลันและเป็นอยู่ไม่นาน มักเกิดขึ้นภายใน 24 ชั่วโมงก่อนการเสียชีวิต อย่างไรก็ตาม อาจเคยมีอาการปวดหน้าอกเฉียบพลันอย่างกะทันหันมาก่อนหน้านี้ หรือปวดหน้าอกเรื้อรังที่ต้องกินยา ซึ่งอาจเป็นขึ้นมาเมื่อออกแรง ถ้าเป็นหลายครั้ง ให้บันทึกระยะเวลานับจากครั้งล่าสุดที่ปวดหน้าอกรุนแรงจนถึงก่อนการเสียชีวิต ในทางกลับกัน อาการปวดที่เกิดจากโรคของปอดหรือหน้าอก เช่น ปอดบวม (ปอดอักเสบ) อาจเป็นมาหลายวัน สัมพันธ์กับการหายใจ และไม่รุนแรงมาก ให้บันทึกคำตอบเป็นจำนวนวัน ถ้าน้อยกว่า 1 วันหรือ 24 ชั่วโมง ให้ใส่ 0 วัน ให้นับ 1 สัปดาห์ = 7 วัน ในการหาจำนวนวัน ถ้าผู้ตอบแบบสอบถามจำระยะเวลาที่ปวดหน้าอกได้ไม่แน่ชัด ให้ถามนำและบันทึกตามที่สำคัญทางการแพทย์ ถ้าปวดหน้าอกเป็นเวลา: </span>
<span style="color:blue">● น้อยกว่า 3 วันก่อนการเสียชีวิต - ผู้สัมภาษณ์ให้ใส่ 2 วัน; </span>
<span style="color:blue">● นานกว่า 3 วันขึ้นไปก่อนการเสียชีวิต – ผู้สัมภาษณ์ให้ใส่ 4 วัน </span>
<span style="color:blue">ถ้าไม่ทราบ ให้ใส่ “99” ถ้าปฏิเสธที่จะตอบ ให้ใส่ “88” คำตอบที่ใช้ได้คือตัวเลขระหว่าง 0 ถึง 99 ถ้าคำตอบบังเอิญเป็น 88 วัน ให้ใส่ “87” แทน เพื่อไม่ให้ระบบบันทึกเป็นปฏิเสธที่จะตอบ</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Chest pain caused by heart disease usually has an acute onset and short duration, often occurring within 24 hours before death. However, there may have been previous sudden episodes of acute chest pain, or chronic chest pain requiring medication that may be triggered by exertion. If there were multiple episodes, record the duration from the most recent episode of severe chest pain until before death. Conversely, pain caused by lung or chest diseases such as pneumonia may last several days, be related to breathing, and not be very severe. Record the answer in number of days; if less than 1 day or 24 hours, enter 0 days. Count 1 week = 7 days when calculating days. If the respondent cannot clearly recall how long the chest pain lasted, prompt and record according to clinical significance. If chest pain was present: </span>
<span style="color:blue">● Less than 3 days before death - interviewer enters 2 days; </span>
<span style="color:blue">● More than 3 days or more [นานกว่า 3 วันขึ้นไป] before death – interviewer enters 4 days </span>
<span style="color:blue">If unknown, enter “99”; if refused to answer, enter “88”. Valid answers are numbers between 0 and 99. If the answer happens to be 88 days, enter “87” instead so the system does not record it as refused to answer.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">อาการปวดหน้าอกที่เกิดจากโรคหัวใจมักเริ่มเป็นอย่างเฉียบพลันและเป็นอยู่ไม่นาน มักเกิดขึ้นภายใน 24 ชั่วโมงก่อนการเสียชีวิต อย่างไรก็ตาม อาจเคยมีอาการปวดหน้าอกเฉียบพลันอย่างกะทันหันมาก่อนหน้านี้ หรือปวดหน้าอกเรื้อรังที่ต้องกินยา ซึ่งอาจเป็นขึ้นมาเมื่อออกแรง ถ้าเป็นหลายครั้ง ให้บันทึกระยะเวลานับจากครั้งล่าสุดที่ปวดหน้าอกรุนแรงจนถึงก่อนการเสียชีวิต ในทางกลับกัน อาการปวดที่เกิดจากโรคของปอดหรือหน้าอก เช่น ปอดบวม (ปอดอักเสบ) อาจเป็นมาหลายวัน สัมพันธ์กับการหายใจ และไม่รุนแรงมาก ให้บันทึกคำตอบเป็นจำนวนวัน ถ้าน้อยกว่า 1 วันหรือ 24 ชั่วโมง ให้ใส่ 0 วัน ให้นับ 1 สัปดาห์ = 7 วัน ในการหาจำนวนวัน ถ้าผู้ตอบแบบสอบถามจำระยะเวลาที่ปวดหน้าอกได้ไม่แน่ชัด ให้ถามนำและบันทึกตามที่สำคัญทางการแพทย์ ถ้าปวดหน้าอกเป็นเวลา: </span>
<span style="color:blue">● น้อยกว่า 3 วันก่อนการเสียชีวิต - ผู้สัมภาษณ์ให้ใส่ 2 วัน; </span>
<span style="color:blue">● อย่างน้อย 3 วันก่อนการเสียชีวิต – ผู้สัมภาษณ์ให้ใส่ 4 วัน </span>
<span style="color:blue">ถ้าไม่ทราบ ให้ใส่ “99” ถ้าปฏิเสธที่จะตอบ ให้ใส่ “88” คำตอบที่ใช้ได้คือตัวเลขระหว่าง 0 ถึง 99 ถ้าคำตอบบังเอิญเป็น 88 วัน ให้ใส่ “87” แทน เพื่อไม่ให้ระบบบันทึกเป็นปฏิเสธที่จะตอบ</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Chest pain caused by heart disease usually begins acutely and does not last long, often occurring within 24 hours before death. However, there may have been sudden acute chest pain earlier, or chronic chest pain requiring medication, which may come on during exertion. If it occurred multiple times, record the duration from the most recent episode of severe chest pain until before death. Conversely, pain caused by lung or chest disease, such as pneumonia (lung inflammation), may last for several days, be related to breathing, and not be very severe. Record the answer in number of days. If less than 1 day or 24 hours, enter 0 days. Count 1 week = 7 days to find the number of days. If the respondent cannot clearly recall the duration of chest pain, ask prompting/leadingly and record according to what is medically important. If chest pain lasted for: </span>
<span style="color:blue">● Less than 3 days before death - interviewer enter 2 days; </span>
<span style="color:blue">● At least 3 days before death – interviewer enter 4 days </span>
<span style="color:blue">If unknown, enter “99”. If refused to answer, enter “88”. Valid answers are numbers between 0 and 99. If the answer happens to be 88 days, enter “87” instead, so the system does not record it as refused to answer.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Garbled duration threshold: `'นานกว่า 3 วันขึ้นไปก่อนการเสียชีวิต'` ('longer than 3 days and upward') excludes exact day 3; fix to `'อย่างน้อย 3 วันก่อนการเสียชีวิต'` (>=3 days). (BT note: 'นานกว่า 3 วันขึ้นไป' blends 'more than 3 days' and '3 days or more'.)

### M158. `question / Id10176 / hint`
- **Item:** `question / Id10176 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did s(h)e have chest paint for less than 3 days before death (interviewer to enter 2 days), or for at least more than 3 days before death (interviewer to enter 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: ผู้เสียชีวิตปวดหน้าอกน้อยกว่า 3 วันก่อนการเสียชีวิต (ผู้สัมภาษณ์ให้ใส่ 2 วัน) หรือนานกว่า 3 วันขึ้นไปก่อนการเสียชีวิต (ผู้สัมภาษณ์ให้ใส่ 4 วัน)? น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน ถ้าไม่ทราบ ให้ใส่ “99” ถ้าปฏิเสธที่จะตอบ ให้ใส่ “88”`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, probe: Did the deceased have chest pain less than 3 days before death (interviewer enters 2 days) or longer than 3 days and up before death (interviewer enters 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. If don't know, enter “99”. If refusing to answer, enter “88”.`
- **Corrected Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: ผู้เสียชีวิตปวดหน้าอกน้อยกว่า 3 วันก่อนการเสียชีวิต (ผู้สัมภาษณ์ให้ใส่ 2 วัน) หรืออย่างน้อย 3 วันก่อนการเสียชีวิต (ผู้สัมภาษณ์ให้ใส่ 4 วัน)? น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน ถ้าไม่ทราบ ให้ใส่ “99” ถ้าปฏิเสธที่จะตอบ ให้ใส่ “88”`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask prompting/leadingly: did the deceased have chest pain less than 3 days before death (interviewer enter 2 days) or at least 3 days before death (interviewer enter 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. If unknown, enter “99”. If refused to answer, enter “88”.`
- **Clinical / Verbal Autopsy Rationale:** Garbled duration threshold: `'นานกว่า 3 วันขึ้นไปก่อนการเสียชีวิต'` ('longer than 3 days and upward') excludes exact day 3; fix to `'อย่างน้อย 3 วันก่อนการเสียชีวิต'` (>=3 days). (BT note: Literally 'นานกว่า 3 วันขึ้นไป' = 'longer than 3 days and upward' (mixes > and >=, ambiguous on exact 3 days).)

### M159. `question / Id10179_1 / constraint_message`
- **Item:** `question / Id10179_1 / constraint_message`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Response should be less than the response for ID10176.`
- **Previous Text:** `คำตอบต้องน้อยกว่าคำตอบของ ID10176`
- **Blind Back-Translation (Before):** `The answer must be less than the answer of ID10176`
- **Corrected Text:** `คำตอบต้องน้อยกว่าคำตอบของ Id10176`
- **Verified Back-Translation (After):** `The answer must be less than the answer of Id10176`
- **Clinical / Verbal Autopsy Rationale:** ID code casing mismatch (copied WHO source): uses uppercase `'ID10176'` instead of exact ASCII `'Id10176'`. (BT note: Uppercase 'ID10176' instead of 'Id10176'.)

### M160. `question / Id10181 / guidance_hint`
- **Item:** `question / Id10181 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask the respondent about her/his understanding of what is diarrhoea (having more frequent loose or liquid stools than usual); if unclear or wrong, explain to the respondent that diarrhoea is the frequent passage of loose or watery stools, with or without blood. There may be local terms to describe it, if so include them in the local translated version of the questionnaire. If "NO/DK/Ref", skip to Id10186.</span>`
- **Previous Text:** `<span style="color:blue">ถามผู้ตอบแบบสอบถามว่าเข้าใจว่าท้องเสีย (อุจจาระร่วง) คืออะไร (ถ่ายเหลวหรือเป็นน้ำบ่อยกว่าปกติ) ถ้าไม่ชัดเจนหรือเข้าใจผิด ให้อธิบายว่าท้องเสีย (อุจจาระร่วง) คือการถ่ายอุจจาระเหลวหรือเป็นน้ำบ่อยๆ จะมีเลือดปนหรือไม่ก็ได้ อาจมีคำที่คนในท้องถิ่นใช้เรียกอาการนี้ ถ้ามี ให้ใส่ไว้ในแบบสอบถามฉบับแปลของท้องถิ่น ถ้าตอบ "ไม่" / "ไม่ทราบ" / "ปฏิเสธที่จะตอบ" ให้ข้ามไปที่ Id10186</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask the respondent if they understand what diarrhea is (passing loose or watery stools more frequently than normal). If unclear or misunderstood, explain that diarrhea is passing loose or watery stools frequently, with or without blood. There may be a local term people use for this symptom; if so, include it in the local translated questionnaire. If the answer is "No" / "Don't know" / "Refused to answer", skip to Id10186.</span>`
- **Corrected Text:** `<span style="color:blue">ถามผู้ตอบแบบสอบถามว่าเข้าใจว่าท้องเสีย (อุจจาระร่วง) คืออะไร (ถ่ายเหลวหรือเป็นน้ำบ่อยกว่าปกติ) ถ้าไม่ชัดเจนหรือเข้าใจผิด ให้อธิบายว่าท้องเสีย (อุจจาระร่วง) คือการถ่ายอุจจาระเหลวหรือเป็นน้ำบ่อยๆ จะมีเลือดปนหรือไม่ก็ได้ อาจมีคำที่คนในท้องถิ่นใช้เรียกอาการนี้ ถ้ามี ให้ใส่ไว้ในแบบสอบถามฉบับแปลของท้องถิ่น ถ้าตอบ "ไม่ใช่" / "ไม่ทราบ" / "ปฏิเสธที่จะตอบ" ให้ข้ามไปที่ Id10186</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask the respondent what they understand diarrhea (loose bowels) to be (passing loose or watery stools more frequently than normal). If unclear or misunderstood, explain that diarrhea (loose bowels) is passing loose or watery stools frequently, with or without blood mixed in. There may be a term local people use for this symptom; if so, include it in the local translated questionnaire. If the answer is "No" / "Unknown" / "Refused to answer", skip to Id10186.</span>`
- **Clinical / Verbal Autopsy Rationale:** Skip-clause option mismatch: quotes `'“ไม่”'` instead of exact `YES_NO_DK_REF/no` choice `'“ไม่ใช่”'`.

### M161. `question / Id10182_a / constraint_message`
- **Item:** `question / Id10182_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `ถ้าคำตอบเกิน 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเวลาเป็นจำนวนเดือน`
- **Blind Back-Translation (Before):** `If the answer exceeds 30 days, ask the respondent to state the time as a number of months`
- **Corrected Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to canonical Thai phrasing (`ถ้าผู้ตอบแบบสอบถามบอกว่านานกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเป็นจำนวนเดือน`).

### M162. `question / Id10182_b / constraint_message`
- **Item:** `question / Id10182_b / constraint_message`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบมากกว่า 60 เดือน ให้ยืนยันคำตอบอีกครั้งแล้วกรอก 60`
- **Blind Back-Translation (Before):** `The likely answer is less than 60 months. If the answer is more than 60 months, confirm the answer again then enter 60`
- **Corrected Text:** `คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบมากกว่า 60 เดือน ให้ยืนยันคำตอบอีกครั้งแล้วใส่ 60`
- **Verified Back-Translation (After):** `The likely answer is less than 60 months. If the answer is more than 60 months, confirm the answer again and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Consistency / living-checklist sweep.

### M163. `question / Id10182_b / hint`
- **Item:** `question / Id10182_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `กรอก 1-60 เดือน`
- **Blind Back-Translation (Before):** `Enter 1-60 months`
- **Corrected Text:** `ใส่ 1-60 เดือน`
- **Verified Back-Translation (After):** `Enter 1-60 months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|hint, 4 variants): standardize to canonical Thai phrasing (`ใส่ 1-60 เดือน`).

### M164. `question / Id10184_a / constraint_message`
- **Item:** `question / Id10184_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `กรุณากรอกค่าที่น้อยกว่าอายุของทารกแรกเกิด (นับเป็นวัน) ตอนที่เสียชีวิต`
- **Blind Back-Translation (Before):** `Please enter a value less than the newborn baby's age (counted in days) at death`
- **Corrected Text:** `กรุณากรอกค่าที่น้อยกว่าอายุของทารกแรกเกิดเป็นจำนวนวันตอนที่เสียชีวิต`
- **Verified Back-Translation (After):** `Please enter a value less than the newborn's age in days at the time of death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to canonical Thai phrasing (`กรุณากรอกค่าที่น้อยกว่าอายุของทารกแรกเกิดเป็นจำนวนวันตอนที่เสียชีวิต`).

### M165. `question / Id10184_b / constraint_message`
- **Item:** `question / Id10184_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `ถ้าคำตอบเกิน 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`
- **Blind Back-Translation (Before):** `If the answer exceeds 30 days, ask the respondent to state the duration in months`
- **Corrected Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to canonical Thai phrasing (`ถ้าผู้ตอบแบบสอบถามบอกว่านานกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเป็นจำนวนเดือน`).

### M166. `question / Id10184_c / constraint_message`
- **Item:** `question / Id10184_c / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `คำตอบน่าจะไม่เกิน 60 เดือน ถ้าคำตอบมากกว่า 60 เดือน ให้ยืนยันคำตอบอีกครั้งแล้วใส่ 60`
- **Blind Back-Translation (Before):** `The answer is likely not exceeding 60 months. If the answer is more than 60 months, confirm the answer again then enter 60`
- **Corrected Text:** `คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบมากกว่า 60 เดือน ให้ยืนยันคำตอบอีกครั้งแล้วใส่ 60`
- **Verified Back-Translation (After):** `The likely answer is less than 60 months. If the answer is more than 60 months, confirm the answer again and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 4 variants): standardize to canonical Thai phrasing (`คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบมากกว่า 60 เดือน ให้ยืนยันคำตอบอีก...`).

### M167. `question / Id10190_a / constraint_message`
- **Item:** `question / Id10190_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเวลาเป็นเดือน`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to canonical Thai phrasing (`ถ้าผู้ตอบแบบสอบถามบอกว่านานกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเป็นจำนวนเดือน`).

### M168. `question / Id10190_units / guidance_hint`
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
<span style="color:blue">การรู้ว่าผู้เสียชีวิตอาเจียนอยู่นานแค่ไหนเป็นประโยชน์ เพื่อให้เข้าใจว่าอาการนี้เกี่ยวข้องกับสาเหตุที่เป็นไปได้อย่างไร ให้เลือกหน่วยที่เหมาะที่สุดตามคำตอบ คือ วัน หรือ เดือน คำตอบที่ใช้ได้คือ 0–30 วัน หรือ 1–60 เดือน ถ้าน้อยกว่า 1 วันหรือ 24 ชั่วโมง ให้ใส่ "0" วัน ให้ใช้ 1 สัปดาห์ = 7 วัน คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบที่ได้มากกว่า 60 เดือน ให้ยืนยันคำตอบอีกครั้งแล้วใส่ "60" ถ้าผู้ตอบแบบสอบถามจำไม่ได้แน่ชัดว่ากี่วัน ให้ช่วยถามนำและบันทึกตามสิ่งที่สำคัญทางการแพทย์ ถ้าอาการอาเจียนเป็นอยู่:</span>
<span style="color:blue">● น้อยกว่า 3 วัน - ผู้สัมภาษณ์ให้ใส่ 2 วัน;</span>
<span style="color:blue">● มากกว่า 3 วัน – ผู้สัมภาษณ์ให้ใส่ 4 วัน</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Knowing how long the deceased had vomiting is useful for understanding how this symptom relates to possible causes. Select the most appropriate unit based on the answer: days or months. Valid answers are 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter "0" days. Use 1 week = 7 days. Likely answers are less than 60 months; if the answer obtained is more than 60 months, confirm the answer again and enter "60". If the respondent cannot clearly remember how many days, prompt and record according to clinical significance. If vomiting lasted:</span>
<span style="color:blue">● Less than 3 days - interviewer enters 2 days;</span>
<span style="color:blue">● More than 3 days – interviewer enters 4 days</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">การรู้ว่าผู้เสียชีวิตอาเจียนอยู่นานแค่ไหนเป็นประโยชน์ เพื่อให้เข้าใจว่าอาการนี้เกี่ยวข้องกับสาเหตุที่เป็นไปได้อย่างไร ให้เลือกหน่วยที่เหมาะที่สุดตามคำตอบ คือ วัน หรือ เดือน คำตอบที่ใช้ได้คือ 0–30 วัน หรือ 1–60 เดือน ถ้าน้อยกว่า 1 วันหรือ 24 ชั่วโมง ให้ใส่ "0" วัน ให้ใช้ 1 สัปดาห์ = 7 วัน คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบที่ได้มากกว่า 60 เดือน ให้ยืนยันคำตอบอีกครั้งแล้วใส่ "60" ถ้าผู้ตอบแบบสอบถามจำไม่ได้แน่ชัดว่ากี่วัน ให้ช่วยถามนำและบันทึกตามสิ่งที่สำคัญทางการแพทย์ ถ้าอาการอาเจียนเป็นอยู่:</span>
<span style="color:blue">● น้อยกว่า 3 วัน - ผู้สัมภาษณ์ให้ใส่ 2 วัน;</span>
<span style="color:blue">● อย่างน้อย 3 วัน – ผู้สัมภาษณ์ให้ใส่ 4 วัน</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Knowing how long the deceased vomited is useful to understand how this symptom relates to possible causes. Choose the most suitable unit according to the answer, i.e., days or months. Valid answers are 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter "0" days. Use 1 week = 7 days. The likely answer is less than 60 months. If the answer obtained is more than 60 months, confirm the answer again and enter "60". If the respondent cannot clearly recall how many days, help prompt them and record according to what is medically important. If vomiting lasted:</span>
<span style="color:blue">● Less than 3 days - interviewer enter 2 days;</span>
<span style="color:blue">● At least 3 days – interviewer enter 4 days</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'น้อยกว่า 3 วัน'` (<3 days) vs `'มากกว่า 3 วัน'` (>3 days), leaving exact 3 days orphaned; align upper branch to `'อย่างน้อย 3 วัน'` (>=3 days). (BT note: Second bullet says 'มากกว่า 3 วัน' ('more than 3 days', leaving exact 3 days uncovered if literal, vs 'at least 3 days').)

### M169. `question / Id10190_units / hint`
- **Item:** `question / Id10190_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did s(h)e vomit for less than 3 days (interviewer to enter 2 days), or for more than 3 days (interviewer to enter 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: ผู้เสียชีวิตอาเจียนน้อยกว่า 3 วัน (ผู้สัมภาษณ์ใส่ 2 วัน) หรือมากกว่า 3 วัน (ผู้สัมภาษณ์ใส่ 4 วัน)? ใส่เพียง 1 หน่วยเท่านั้น: 0-30 วัน หรือ 1-60 เดือน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, probe: Did the deceased vomit less than 3 days (interviewer enters 2 days) or more than 3 days (interviewer enters 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Corrected Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: ผู้เสียชีวิตอาเจียนน้อยกว่า 3 วัน (ผู้สัมภาษณ์ใส่ 2 วัน) หรืออย่างน้อย 3 วัน (ผู้สัมภาษณ์ใส่ 4 วัน)? ใส่เพียง 1 หน่วยเท่านั้น: 0-30 วัน หรือ 1-60 เดือน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask prompting/leadingly: did the deceased vomit for less than 3 days (interviewer enters 2 days) or at least 3 days (interviewer enters 4 days)? Enter only 1 unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'น้อยกว่า 3 วัน'` (<3 days) vs `'มากกว่า 3 วัน'` (>3 days), leaving exact 3 days orphaned; align upper branch to `'อย่างน้อย 3 วัน'` (>=3 days). (BT note: Literally 'น้อยกว่า 3 วัน' (<3) vs 'มากกว่า 3 วัน' (>3), omitting exact 3 days.)

### M170. `question / Id10194 / label`
- **Item:** `question / Id10194 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10194)  Did (s)he have abdominal pain?`
- **Previous Text:** `(Id10194) ท่านมีอาการปวดท้องหรือไม่?`
- **Blind Back-Translation (Before):** `(Id10194) Did he/she (honorific) have abdominal pain?`
- **Corrected Text:** `(Id10194) ผู้เสียชีวิตมีอาการปวดท้องหรือไม่?`
- **Verified Back-Translation (After):** `(Id10194) Did the deceased have abdominal pain (stomach ache)?`
- **Clinical / Verbal Autopsy Rationale:** Pronoun ambiguity & honorific mismatch: uses `'ท่าน'` for the deceased (identical to polite 2nd-person `'you'` for the respondent in `Id10435`/`Id10476`, and inappropriate for neonates/children), so spoken aloud `'ท่านได้รับยาต้านไวรัส...'` sounds like asking the respondent about themselves; use `'ผู้เสียชีวิต'`. (BT note: Uses adult honorific 'ท่าน'.)

### M171. `question / Id10197_a / constraint_message`
- **Item:** `question / Id10197_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `ถ้าตอบว่านานเกิน 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเป็นจำนวนเดือน`
- **Blind Back-Translation (Before):** `If answering longer than 30 days, ask the respondent to state as a number of months`
- **Corrected Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 8 variants): standardize to canonical Thai phrasing (`ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`).

### M172. `question / Id10197_a / hint`
- **Item:** `question / Id10197_a / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. 1 week = 7 days.`
- **Previous Text:** `ระบุ 0-30 วัน 1 สัปดาห์ = 7 วัน`
- **Blind Back-Translation (Before):** `Specify 0-30 days. 1 week = 7 days`
- **Corrected Text:** `ใส่ 0-30 วัน 1 สัปดาห์ = 7 วัน`
- **Verified Back-Translation (After):** `Enter 0-30 days. 1 week = 7 days`
- **Clinical / Verbal Autopsy Rationale:** Consistency / living-checklist sweep.

### M173. `question / Id10198 / constraint_message`
- **Item:** `question / Id10198 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `คำตอบที่น่าจะเป็นคือไม่เกิน 60 เดือน ถ้าผู้ตอบแบบสอบถามตอบเกิน 60 เดือน ให้ถามยืนยันอีกครั้ง แล้วใส่ 60`
- **Blind Back-Translation (Before):** `The likely answer is not more than 60 months. If the respondent answers over 60 months, ask to confirm again, then enter 60`
- **Corrected Text:** `คำตอบส่วนใหญ่ไม่น่าเกิน 60 เดือน หากคำตอบมากกว่า 60 ให้ยืนยันคำตอบอีกครั้งแล้วใส่ 60`
- **Verified Back-Translation (After):** `Most answers should not exceed 60 months. If the answer is more than 60, confirm the answer again and enter 60`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (5x question|constraint_message, 4 variants): standardize to canonical Thai phrasing (`คำตอบส่วนใหญ่ไม่น่าเกิน 60 เดือน หากคำตอบมากกว่า 60 ให้ยืนยันคำตอบอีกครั้งแล้วใส...`).

### M174. `question / Id10198 / hint`
- **Item:** `question / Id10198 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `ระบุ 1-60 เดือน`
- **Blind Back-Translation (Before):** `Specify 1-60 months`
- **Corrected Text:** `ใส่ 1-60 เดือน`
- **Verified Back-Translation (After):** `Enter 1-60 months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|hint, 4 variants): standardize to canonical Thai phrasing (`ใส่ 1-60 เดือน`).

### M175. `question / Id10199 / constraint_message`
- **Item:** `question / Id10199 / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Not possible to choose "All over" together with other choices`
- **Previous Text:** `ไม่สามารถเลือก "ปวดทั่วท้อง" พร้อมกับตัวเลือกอื่นได้`
- **Blind Back-Translation (Before):** `Cannot select "Pain throughout the whole abdomen" together with other options`
- **Corrected Text:** `ไม่สามารถเลือก "ทั่วท้อง" พร้อมกับตัวเลือกอื่นได้`
- **Verified Back-Translation (After):** `Cannot select "throughout the abdomen" together with other options`
- **Clinical / Verbal Autopsy Rationale:** Quoted choice mismatch: quotes `'"ปวดทั่วท้อง"'` instead of exact `select_100/all_over` option `'"ทั่วท้อง"'` ('All over the abdomen').

### M176. `question / Id10200 / hint`
- **Item:** `question / Id10200 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `A more than usual protruding abdomen presents as an expansion of the whole abdomen. A protruding abdomen is different from an abdominal mass that shows as a localised enlargement in the abdomen.`
- **Previous Text:** `ท้องยื่นออกมามากกว่าปกติ คือท้องขยายใหญ่ขึ้นทั้งท้อง ซึ่งต่างจากก้อนแข็งในท้อง (abdominal mass) ที่เป็นก้อนโตเฉพาะที่ในท้อง`
- **Blind Back-Translation (Before):** `A protruding abdomen more than usual is the entire abdomen enlarging, which differs from a hard lump in the abdomen (abdominal mass) which is an enlarged localized lump in the abdomen`
- **Corrected Text:** `ท้องยื่นออกมามากกว่าปกติ คือท้องขยายใหญ่ขึ้นทั้งท้อง ซึ่งต่างจากก้อนแข็งในท้อง ที่เป็นก้อนโตเฉพาะที่ในท้อง`
- **Verified Back-Translation (After):** `Abdominal protrusion more than normal means the whole abdomen enlarges/swells, which differs from a hard mass in the abdomen, which is a localized lump in the abdomen.`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `abdominal, mass` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains raw English '(abdominal mass)'.)

### M177. `question / Id10201_a / constraint_message`
- **Item:** `question / Id10201_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `หากผู้ตอบแบบสอบถามตอบเกิน 30 วัน ให้ขอให้บอกระยะเวลาเป็นเดือน`
- **Blind Back-Translation (Before):** `If the respondent answers over 30 days, ask to state the duration in months`
- **Corrected Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 8 variants): standardize to canonical Thai phrasing (`ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`).

### M178. `question / Id10201_a / hint`
- **Item:** `question / Id10201_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `ใส่ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน 1 สัปดาห์ = 7 วัน`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Corrected Text:** `ใส่ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Verified Back-Translation (After):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|hint, 6 variants): standardize to canonical Thai phrasing (`ใส่ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`).

### M179. `question / Id10202 / constraint_message`
- **Item:** `question / Id10202 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `คำตอบที่น่าจะเป็นคือไม่เกิน 60 เดือน หากคำตอบมากกว่า 60 ให้ถามยืนยันอีกครั้ง แล้วใส่ 60`
- **Blind Back-Translation (Before):** `The likely answer is not more than 60 months. If the answer is more than 60, ask to confirm again, then enter 60`
- **Corrected Text:** `คำตอบส่วนใหญ่ไม่น่าเกิน 60 เดือน หากคำตอบมากกว่า 60 ให้ยืนยันคำตอบอีกครั้งแล้วใส่ 60`
- **Verified Back-Translation (After):** `Most answers should not exceed 60 months. If the answer is more than 60, confirm the answer again and enter 60`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (5x question|constraint_message, 4 variants): standardize to canonical Thai phrasing (`คำตอบส่วนใหญ่ไม่น่าเกิน 60 เดือน หากคำตอบมากกว่า 60 ให้ยืนยันคำตอบอีกครั้งแล้วใส...`).

### M180. `question / Id10202 / label`
- **Item:** `question / Id10202 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10202) [Enter how long before death (s)he had a more than usually protruding abdomen in months]:`
- **Previous Text:** `(Id10202) [ระบุว่าก่อนการเสียชีวิตนานกี่เดือนที่ท้องของผู้เสียชีวิตยื่นออกมามากกว่าปกติ เป็นจำนวนเดือน]:`
- **Blind Back-Translation (Before):** `(Id10202) [Specify how many months before death the deceased person's abdomen protruded out more than normal, in number of months]:`
- **Corrected Text:** `(Id10202) [ระบุว่าก่อนการเสียชีวิต ผู้เสียชีวิตมีอาการท้องยื่นออกมามากกว่าปกติเป็นเวลากี่เดือน]:`
- **Verified Back-Translation (After):** `(Id10202) [Specify for how many months before death the deceased had abdominal protrusion more than normal]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: phrasing `'ก่อนการเสียชีวิต[นาน]กี่วัน/เดือนที่...'` reads as onset ('how many days/months before death did it start') rather than duration before death (`'มีอาการ...เป็นเวลากี่วัน/เดือนก่อนการเสียชีวิต'`). (BT note: 'ก่อนการเสียชีวิตนานกี่เดือนที่...' reads as onset ('how many months before death') rather than duration ('ระยะเวลาที่...').)

### M181. `question / Id10205_a / hint`
- **Item:** `question / Id10205_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `ระบุ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Blind Back-Translation (Before):** `Specify 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Corrected Text:** `ใส่ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Verified Back-Translation (After):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|hint, 6 variants): standardize to canonical Thai phrasing (`ใส่ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`).

### M182. `question / Id10208 / guidance_hint`
- **Item:** `question / Id10208 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">A stiff neck is generally identified by the inability to bend the neck forward to touch the chin to the chest, or in difficulty in raising head from the pillow. It is an important feature of meningitis (a brain infection), particularly in children. This sign may not be easily observed or recalled by the respondent. For some, a stiff neck can also be reported as a painful neck. If required, clarify to the respondent the description as provided above, and record the response. If "NO/DK/Ref", skip to Id10212.</span>`
- **Previous Text:** `<span style="color:blue">อาการคอแข็งดูได้จากการก้มคอไปข้างหน้าเพื่อให้คางแตะหน้าอกไม่ได้ หรือยกหัวขึ้นจากหมอนได้ลำบาก เป็นอาการสำคัญของโรคเยื่อหุ้มสมองอักเสบ (การติดเชื้อในสมอง) โดยเฉพาะในเด็ก ผู้ตอบแบบสอบถามอาจสังเกตเห็นหรือจำอาการนี้ได้ไม่ง่าย บางคนอาจบอกว่าเป็นอาการปวดคอ หากจำเป็น ให้อธิบายลักษณะอาการตามที่ให้ไว้ข้างต้นแก่ผู้ตอบแบบสอบถาม แล้วบันทึกคำตอบ หากตอบ “ไม่มี/ไม่ทราบ/ปฏิเสธที่จะตอบ” ให้ข้ามไปที่ Id10212</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">A stiff neck is recognized by inability to bend the neck forward so the chin touches the chest, or difficulty lifting the head off a pillow. It is a key symptom of meningitis (brain infection), especially in children. Respondents may not easily notice or remember this symptom; some may report it as neck pain. If necessary, explain the characteristics described above to the respondent and record the answer. If the answer is “No/Don't know/Refused to answer”, skip to Id10212.</span>`
- **Corrected Text:** `<span style="color:blue">อาการคอแข็งดูได้จากการก้มคอไปข้างหน้าเพื่อให้คางแตะหน้าอกไม่ได้ หรือยกหัวขึ้นจากหมอนได้ลำบาก เป็นอาการสำคัญของโรคเยื่อหุ้มสมองอักเสบ (การติดเชื้อในสมอง) โดยเฉพาะในเด็ก ผู้ตอบแบบสอบถามอาจสังเกตเห็นหรือจำอาการนี้ได้ไม่ง่าย บางคนอาจบอกว่าเป็นอาการปวดคอ หากจำเป็น ให้อธิบายลักษณะอาการตามที่ให้ไว้ข้างต้นแก่ผู้ตอบแบบสอบถาม แล้วบันทึกคำตอบ หากตอบ “ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ” ให้ข้ามไปที่ Id10212</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Stiff neck can be seen from inability to bend the neck forward so the chin touches the chest, or difficulty lifting the head off the pillow. It is an important symptom of meningitis (infection in the brain), especially in children. Respondents may not easily notice or remember this symptom; some may report it as neck pain. If necessary, explain the symptom characteristics as given above to the respondent, then record the answer. If the answer is “No/Unknown/Refused to answer”, skip to Id10212</span>`
- **Clinical / Verbal Autopsy Rationale:** Consistency / living-checklist sweep.

### M183. `question / Id10209 / label`
- **Item:** `question / Id10209 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10209) For how many days before death did (s)he have stiff or painful neck?`
- **Previous Text:** `(Id10209) ก่อนการเสียชีวิตกี่วัน ผู้เสียชีวิตมีอาการคอแข็งหรือปวดคอ?`
- **Blind Back-Translation (Before):** `(Id10209) How many days before death did the deceased person have a stiff neck or neck pain?`
- **Corrected Text:** `(Id10209) ก่อนการเสียชีวิต ผู้เสียชีวิตมีอาการคอแข็งหรือปวดคอเป็นเวลากี่วัน?`
- **Verified Back-Translation (After):** `(Id10209) Before death, for how many days did the deceased have a stiff neck or neck pain?`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: phrasing `'ก่อนการเสียชีวิต[นาน]กี่วัน/เดือนที่...'` reads as onset ('how many days/months before death did it start') rather than duration before death (`'มีอาการ...เป็นเวลากี่วัน/เดือนก่อนการเสียชีวิต'`). (BT note: 'ก่อนการเสียชีวิตกี่วัน ... มีอาการ' reads as onset ('how many days before death') rather than duration ('มีอาการ...อยู่กี่วัน').)

### M184. `question / Id10209_a / constraint_message`
- **Item:** `question / Id10209_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `หากคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเป็นเดือน`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state in months`
- **Corrected Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 8 variants): standardize to canonical Thai phrasing (`ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`).

### M185. `question / Id10209_units / guidance_hint`
- **Item:** `question / Id10209_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">A stiff neck is generally identified by the inability to bend the neck forward to touch the chin to the chest, or in difficulty in raising head from the pillow. It is an important feature of meningitis (a brain infection), particularly in children. This sign may not be easily observed or recalled by the respondent. For some, a stiff neck can also be reported as a painful neck. If required, clarify to the respondent the description as provided above, and record the response. If "NO/DK/Ref", skip to Id10212.</span>`
- **Previous Text:** `<span style="color:blue">โดยทั่วไปดูอาการคอแข็งได้จากการที่ก้มคอไปข้างหน้าให้คางแตะหน้าอกไม่ได้ หรือยกศีรษะขึ้นจากหมอนได้ยาก อาการนี้เป็นลักษณะสำคัญของโรคเยื่อหุ้มสมองอักเสบ (การติดเชื้อในสมอง) โดยเฉพาะในเด็ก ผู้ตอบแบบสอบถามอาจสังเกตเห็นหรือจำอาการนี้ได้ไม่ง่ายนัก บางคนอาจบอกว่าคอแข็งเป็นอาการปวดคอ หากจำเป็น ให้อธิบายลักษณะตามข้างต้นให้ผู้ตอบแบบสอบถามฟัง แล้วบันทึกคำตอบ หากตอบว่า "ไม่ใช่/ไม่ทราบ/ไม่ตอบ" ให้ข้ามไปที่ Id10212</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Generally, a stiff neck is recognized by inability to bend the neck forward so the chin touches the chest, or difficulty lifting the head off a pillow. This symptom is a key feature of meningitis (brain infection), especially in children. Respondents may not easily notice or remember this symptom; some may describe a stiff neck as neck pain. If necessary, explain the characteristics above to the respondent and record the answer. If the answer is "No/Don't know/No answer [Refused]", skip to Id10212.</span>`
- **Corrected Text:** `<span style="color:blue">อาการคอแข็งดูได้จากการก้มคอไปข้างหน้าเพื่อให้คางแตะหน้าอกไม่ได้ หรือยกหัวขึ้นจากหมอนได้ลำบาก เป็นอาการสำคัญของโรคเยื่อหุ้มสมองอักเสบ (การติดเชื้อในสมอง) โดยเฉพาะในเด็ก ผู้ตอบแบบสอบถามอาจสังเกตเห็นหรือจำอาการนี้ได้ไม่ง่าย บางคนอาจบอกว่าเป็นอาการปวดคอ หากจำเป็น ให้อธิบายลักษณะอาการตามที่ให้ไว้ข้างต้นแก่ผู้ตอบแบบสอบถาม แล้วบันทึกคำตอบ หากตอบ “ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ” ให้ข้ามไปที่ Id10212</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Stiff neck can be seen from inability to bend the neck forward so the chin touches the chest, or difficulty lifting the head off the pillow. It is an important symptom of meningitis (infection in the brain), especially in children. Respondents may not easily notice or remember this symptom; some may report it as neck pain. If necessary, explain the symptom characteristics as given above to the respondent, then record the answer. If the answer is “No/Unknown/Refused to answer”, skip to Id10212</span>`
- **Clinical / Verbal Autopsy Rationale:** Cross-pasted wrong question text: repeats the stiff-neck definition and skip rule (`'หากตอบว่า ไม่ใช่/ไม่ทราบ/ไม่ตอบ ให้ข้ามไปที่ Id10212'`) from `Id10208` instead of `Id10209_units` unit/duration entry guidance (`0-30 วัน` / `1-60 เดือน`, `<1 สัปดาห์ = 6 วัน`, `>=1 สัปดาห์ = 8 วัน`). (BT note: WARNING: Id10209_units guidance_hint repeats the stiff-neck definition and skip instruction from Id10208 instead of unit/duration entry instructions for Id10209_units!)

### M186. `question / Id10212 / guidance_hint`
- **Item:** `question / Id10212 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">“Confusion” implies disorientation in person, time and space. During the terminal illness, the person may have episodes when they do not recognise people, or are unaware of their location (in hospital or at home); or may not be aware of the time, part of day, month etc. “Confusion” is sometimes associated with periodic agitated or restless behaviour, with no obvious reason. It is not the same as losing consciousness. In fact, there is no associated impairment of consciousness. “Confusion” is an important sign of chronic conditions causing dementia (e.g. Alzheimer’s disease; long term effect following paralysis; etc.). This question only pertains to long standing mental confusion lasting several months or years. Clarify these points with the respondent, and record the response accordingly. If "NO/DK/Ref", skip to Id10214.</span>`
- **Previous Text:** `<span style="color:blue">“อาการสับสน” หมายถึงการจำไม่ได้ว่าเป็นใคร อยู่ที่ไหน หรือเวลาไหน ในช่วงการเจ็บป่วยสุดท้าย ผู้ล่วงลับอาจมีบางช่วงที่จำคนไม่ได้ หรือไม่รู้ว่าตัวเองอยู่ที่ไหน (อยู่โรงพยาบาลหรืออยู่บ้าน) หรือไม่รู้เวลา ช่วงของวัน หรือเดือน เป็นต้น บางครั้งอาการสับสนมาพร้อมกับอาการกระวนกระวายหรือกระสับกระส่ายเป็นพักๆ โดยไม่มีสาเหตุชัดเจน อาการนี้ไม่เหมือนกับการหมดสติ จริงๆ แล้วผู้ป่วยไม่ได้หมดสติเลย “อาการสับสน” เป็นสัญญาณสำคัญของโรคเรื้อรังที่ทำให้สมองเสื่อม (เช่น โรคอัลไซเมอร์ ผลระยะยาวหลังเป็นอัมพาต (แขนขาอ่อนแรง) เป็นต้น) คำถามนี้ถามเฉพาะอาการสับสนทางจิตที่เป็นมานานหลายเดือนหรือหลายปีเท่านั้น ให้อธิบายประเด็นเหล่านี้กับผู้ตอบแบบสอบถามให้เข้าใจ แล้วบันทึกคำตอบตามที่ได้ ถ้าตอบ “ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ” ให้ข้ามไปที่ Id10214</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">“Confusion” means not remembering who people are, where one is, or what time it is. During the final illness, the deceased may have had periods of not recognizing people, or not knowing where they were (in hospital or at home), or not knowing the time, time of day, or month, etc. Sometimes confusion is accompanied by intermittent agitation or restlessness without clear cause. This symptom is not the same as unconsciousness—in fact, the patient is not unconscious at all. “Confusion” is an important sign of chronic degenerative brain diseases (such as Alzheimer's disease, long-term effects after paralysis/stroke (limb weakness), etc.). This question asks only about mental confusion lasting for months or years. Explain these points clearly to the respondent and record the answer obtained. If the answer is “No/Don't know/Refused to answer”, skip to Id10214.</span>`
- **Corrected Text:** `<span style="color:blue">“อาการสับสน” หมายถึงการจำไม่ได้ว่าเป็นใคร อยู่ที่ไหน หรือเวลาไหน ในช่วงการเจ็บป่วยสุดท้าย ผู้เสียชีวิตอาจมีบางช่วงที่จำคนไม่ได้ หรือไม่รู้ว่าตัวเองอยู่ที่ไหน (อยู่โรงพยาบาลหรืออยู่บ้าน) หรือไม่รู้เวลา ช่วงของวัน หรือเดือน เป็นต้น บางครั้งอาการสับสนมาพร้อมกับอาการกระวนกระวายหรือกระสับกระส่ายเป็นพักๆ โดยไม่มีสาเหตุชัดเจน อาการนี้ไม่เหมือนกับการหมดสติ จริงๆ แล้วผู้ป่วยไม่ได้หมดสติเลย “อาการสับสน” เป็นสัญญาณสำคัญของโรคเรื้อรังที่ทำให้สมองเสื่อม (เช่น โรคอัลไซเมอร์ ผลระยะยาวหลังเป็นอัมพาต (แขนขาอ่อนแรง) เป็นต้น) คำถามนี้ถามเฉพาะอาการสับสนทางจิตที่เป็นมานานหลายเดือนหรือหลายปีเท่านั้น ให้อธิบายประเด็นเหล่านี้กับผู้ตอบแบบสอบถามให้เข้าใจ แล้วบันทึกคำตอบตามที่ได้ ถ้าตอบ “ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ” ให้ข้ามไปที่ Id10214</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">“Confusion” means not remembering who one is, where one is, or what time it is. During the final illness, the deceased may have had periods where they did not recognize people, or did not know where they were (in the hospital or at home), or did not know the time, time of day, or month, etc. Sometimes confusion comes with intermittent agitation or restlessness without a clear cause. This symptom is not the same as unconsciousness; in fact, the patient is not unconscious at all. “Confusion” is an important sign of chronic diseases that cause dementia/brain degeneration (such as Alzheimer's disease, long-term effects after paralysis (limb weakness), etc.). This question asks only about mental confusion that has lasted for many months or years. Explain these points to the respondent so they understand, then record the answer obtained. If the answer is “No/Unknown/Refused to answer”, skip to Id10214</span>`
- **Clinical / Verbal Autopsy Rationale:** Literary/inconsistent deceased referent: uses `'ผู้ล่วงลับ'` ('the departed') instead of canonical `'ผู้เสียชีวิต'` used across the instrument. (BT note: Note: 'ผลระยะยาวหลังเป็นอัมพาต (แขนขาอ่อนแรง)' translates stroke sequelae as 'long-term effects after paralysis (limb weakness)'.)

### M187. `question / Id10212 / label`
- **Item:** `question / Id10212 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10212) Did (s)he have mental confusion?`
- **Previous Text:** `(Id10212) ผู้ล่วงลับมีอาการสับสนทางจิตหรือไม่?`
- **Blind Back-Translation (Before):** `(Id10212) Did the deceased have mental confusion?`
- **Corrected Text:** `(Id10212) ผู้เสียชีวิตมีอาการสับสนทางจิตหรือไม่?`
- **Verified Back-Translation (After):** `(Id10212) Did the deceased have mental confusion?`
- **Clinical / Verbal Autopsy Rationale:** Literary/inconsistent deceased referent: uses `'ผู้ล่วงลับ'` ('the departed') instead of canonical `'ผู้เสียชีวิต'` used across the instrument. (BT note: Uses literary 'ผู้ล่วงลับ'.)

### M188. `question / Id10213 / label`
- **Item:** `question / Id10213 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10213) For how many months did (s)he have mental confusion?`
- **Previous Text:** `(Id10213) ผู้ล่วงลับมีอาการสับสนทางจิตมานานกี่เดือน?`
- **Blind Back-Translation (Before):** `(Id10213) For how many months had the deceased had mental confusion?`
- **Corrected Text:** `(Id10213) ผู้เสียชีวิตมีอาการสับสนทางจิตมานานกี่เดือน?`
- **Verified Back-Translation (After):** `(Id10213) For how many months had the deceased had mental confusion?`
- **Clinical / Verbal Autopsy Rationale:** Literary/inconsistent deceased referent: uses `'ผู้ล่วงลับ'` ('the departed') instead of canonical `'ผู้เสียชีวิต'` used across the instrument. (BT note: Uses 'ผู้ล่วงลับ'.)

### M189. `question / Id10213_a / hint`
- **Item:** `question / Id10213_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `ใส่ตัวเลข 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Blind Back-Translation (Before):** `Enter number 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Corrected Text:** `ใส่ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Verified Back-Translation (After):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|hint, 6 variants): standardize to canonical Thai phrasing (`ใส่ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`).

### M190. `question / Id10213_a / label`
- **Item:** `question / Id10213_a / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10213_a) [Enter how long (s)he had mental confusion in days]:`
- **Previous Text:** `(Id10213_a) [ใส่ระยะเวลาที่ผู้ล่วงลับมีอาการสับสนทางจิตเป็นจำนวนวัน]:`
- **Blind Back-Translation (Before):** `(Id10213_a) [Enter the duration the deceased had mental confusion in number of days]:`
- **Corrected Text:** `(Id10213_a) [ใส่ระยะเวลาที่ผู้เสียชีวิตมีอาการสับสนทางจิตเป็นจำนวนวัน]:`
- **Verified Back-Translation (After):** `(Id10213_a) [Enter the duration the deceased had mental confusion in days]:`
- **Clinical / Verbal Autopsy Rationale:** Literary/inconsistent deceased referent: uses `'ผู้ล่วงลับ'` ('the departed') instead of canonical `'ผู้เสียชีวิต'` used across the instrument. (BT note: Uses 'ผู้ล่วงลับ'.)

### M191. `question / Id10213_b / constraint_message`
- **Item:** `question / Id10213_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `คำตอบที่น่าจะเป็นคือไม่เกิน 60 เดือน ถ้าคำตอบมากกว่า 60 ให้ยืนยันคำตอบอีกครั้ง แล้วใส่ 60`
- **Blind Back-Translation (Before):** `The likely answer is not more than 60 months. If the answer is more than 60, confirm the answer again, then enter 60`
- **Corrected Text:** `คำตอบส่วนใหญ่ไม่น่าเกิน 60 เดือน หากคำตอบมากกว่า 60 ให้ยืนยันคำตอบอีกครั้งแล้วใส่ 60`
- **Verified Back-Translation (After):** `Most answers should not exceed 60 months. If the answer is more than 60, confirm the answer again and enter 60`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (5x question|constraint_message, 4 variants): standardize to canonical Thai phrasing (`คำตอบส่วนใหญ่ไม่น่าเกิน 60 เดือน หากคำตอบมากกว่า 60 ให้ยืนยันคำตอบอีกครั้งแล้วใส...`).

### M192. `question / Id10213_b / hint`
- **Item:** `question / Id10213_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `ใส่ตัวเลข 1-60 เดือน`
- **Blind Back-Translation (Before):** `Enter number 1-60 months`
- **Corrected Text:** `ใส่ 1-60 เดือน`
- **Verified Back-Translation (After):** `Enter 1-60 months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|hint, 4 variants): standardize to canonical Thai phrasing (`ใส่ 1-60 เดือน`).

### M193. `question / Id10213_b / label`
- **Item:** `question / Id10213_b / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10213_b) [Enter how long (s)he had mental confusion in months]:`
- **Previous Text:** `(Id10213_b) [ใส่ระยะเวลาที่ผู้ล่วงลับมีอาการสับสนทางจิตเป็นจำนวนเดือน]:`
- **Blind Back-Translation (Before):** `(Id10213_b) [Enter the duration the deceased had mental confusion in number of months]:`
- **Corrected Text:** `(Id10213_b) [ใส่ระยะเวลาที่ผู้เสียชีวิตมีอาการสับสนทางจิตเป็นจำนวนเดือน]:`
- **Verified Back-Translation (After):** `(Id10213_b) [Enter the duration the deceased had mental confusion in months]:`
- **Clinical / Verbal Autopsy Rationale:** Literary/inconsistent deceased referent: uses `'ผู้ล่วงลับ'` ('the departed') instead of canonical `'ผู้เสียชีวิต'` used across the instrument. (BT note: Uses 'ผู้ล่วงลับ'.)

### M194. `question / Id10213_units / label`
- **Item:** `question / Id10213_units / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10213_units) How long did (s)he have mental confusion?`
- **Previous Text:** `(Id10213_units) ผู้ล่วงลับมีอาการสับสนทางจิตมานานเท่าไร?`
- **Blind Back-Translation (Before):** `(Id10213_units) For how long had the deceased had mental confusion?`
- **Corrected Text:** `(Id10213_units) ผู้เสียชีวิตมีอาการสับสนทางจิตมานานเท่าไร?`
- **Verified Back-Translation (After):** `(Id10213_units) How long had the deceased had mental confusion?`
- **Clinical / Verbal Autopsy Rationale:** Literary/inconsistent deceased referent: uses `'ผู้ล่วงลับ'` ('the departed') instead of canonical `'ผู้เสียชีวิต'` used across the instrument. (BT note: Uses 'ผู้ล่วงลับ'.)

### M195. `question / Id10216_a / constraint_message`
- **Item:** `question / Id10216_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 23 hours, ask respondent to report time in days.`
- **Previous Text:** `ถ้าผู้ตอบแบบสอบถามตอบเกิน 23 ชั่วโมง ให้ขอให้บอกเวลาเป็นจำนวนวัน`
- **Blind Back-Translation (Before):** `If the respondent answers over 23 hours, ask them to state the time as a number of days`
- **Corrected Text:** `ถ้าคำตอบเกิน 23 ชั่วโมง ให้ขอให้ผู้ตอบแบบสอบถามบอกเวลาเป็นจำนวนวัน`
- **Verified Back-Translation (After):** `If the answer exceeds 23 hours, ask the respondent to state the time in number of days`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|constraint_message, 2 variants): standardize to canonical Thai phrasing (`ถ้าคำตอบเกิน 23 ชั่วโมง ให้ขอให้ผู้ตอบแบบสอบถามบอกเวลาเป็นจำนวนวัน`).

### M196. `question / Id10220 / guidance_hint`
- **Item:** `question / Id10220 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This question refers to convulsions that affect the whole body, i.e. both arms and both legs, with considerable jerking, and usually subsiding in unconsciousness. In other forms, convulsions affect only one or two limbs, or sometimes only affect the eyeballs/face/clenching or chattering of teeth etc. This question refers only to convulsions affecting the whole body, so clarify this aspect, and record the response accordingly. Convulsions are rapid twitching or jerking movements of parts of the limbs or sometimes entire limbs, which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements. Appearance of such fits is indicative of certain illnesses, including epilepsy, and other diseases which cause abnormal levels of chemicals in the blood which causes fits. If necessary, demonstrate the convulsive movements of limbs (and eyeballs), and record the response accordingly. If "NO/DK/Ref", skip to Id10223.</span>`
- **Previous Text:** `<span style="color:blue">คำถามนี้หมายถึงอาการชักที่เกิดทั้งตัว คือทั้งแขนสองข้างและขาสองข้าง กระตุกแรงมาก และมักจบลงด้วยการหมดสติ อาการชักแบบอื่นอาจเกิดที่แขนขาเพียงข้างเดียวหรือสองข้าง หรือบางครั้งเกิดเฉพาะที่ลูกตา/ใบหน้า/กัดฟันแน่นหรือฟันกระทบกัน เป็นต้น คำถามนี้หมายถึงเฉพาะอาการชักทั้งตัวเท่านั้น จึงต้องอธิบายให้ชัดเจน แล้วบันทึกคำตอบให้ตรงตามนั้น อาการชักคือการกระตุกหรือสะบัดอย่างเร็วของบางส่วนของแขนขา หรือบางครั้งทั้งแขนขา ซึ่งมักตามด้วยการหมดสติ คำที่คนทั่วไปใช้เรียกคือ "ชัก" (ลมชัก) และมักมีคำเรียกในท้องถิ่นสำหรับอาการแบบนี้ การเกิดอาการชักบ่งบอกถึงโรคบางอย่าง เช่น โรคลมชัก และโรคอื่นที่ทำให้สารเคมีในเลือดผิดปกติจนเกิดอาการชัก ถ้าจำเป็น ให้ทำท่าทางการกระตุกของแขนขา (และลูกตา) ให้ดู แล้วบันทึกคำตอบให้ตรงตามนั้น ถ้าตอบ "ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ" ให้ข้ามไปที่ Id10223</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question refers to generalized convulsions involving the whole body—that is, both arms and both legs jerking violently, often ending in unconsciousness. Other types of seizures may affect only one or two limbs, or sometimes only the eyes/face/clenching or chattering of teeth, etc. This question refers strictly to generalized whole-body convulsions only, so explain clearly and record the answer accordingly. Convulsions are rapid jerking or twitching of parts of limbs or sometimes entire limbs, often followed by unconsciousness. The common lay term is "seizure/convulsion" (epilepsy), and there is usually a local term for such symptoms. Having convulsions points to certain diseases such as epilepsy and other conditions causing blood chemistry abnormalities that trigger seizures. If necessary, demonstrate limb (and eye) jerking movements and record the answer accordingly. If the answer is "No/Don't know/Refused to answer", skip to Id10223.</span>`
- **Corrected Text:** `<span style="color:blue">คำถามนี้หมายถึงอาการชักที่เกิดทั้งตัว คือทั้งแขนสองข้างและขาสองข้าง กระตุกแรงมาก และมักจบลงด้วยการหมดสติ อาการชักแบบอื่นอาจเกิดที่แขนขาเพียงข้างเดียวหรือสองข้าง หรือบางครั้งเกิดเฉพาะที่ลูกตา/ใบหน้า/กัดฟันแน่นหรือฟันกระทบกัน เป็นต้น คำถามนี้หมายถึงเฉพาะอาการชักทั้งตัวเท่านั้น จึงต้องอธิบายให้ชัดเจน แล้วบันทึกคำตอบให้ตรงตามนั้น อาการชักคือการกระตุกหรือสะบัดอย่างเร็วของบางส่วนของแขนขา หรือบางครั้งทั้งแขนขา ซึ่งมักตามด้วยการหมดสติ คำที่คนทั่วไปใช้เรียกคือ "อาการชักเกร็งกระตุก" และมักมีคำเรียกในท้องถิ่นสำหรับอาการแบบนี้ การเกิดอาการชักบ่งบอกถึงโรคบางอย่าง เช่น โรคลมชัก และโรคอื่นที่ทำให้สารเคมีในเลือดผิดปกติจนเกิดอาการชัก ถ้าจำเป็น ให้ทำท่าทางการกระตุกของแขนขา (และลูกตา) ให้ดู แล้วบันทึกคำตอบให้ตรงตามนั้น ถ้าตอบ "ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ" ให้ข้ามไปที่ Id10223</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question refers to convulsions occurring across the whole body, i.e., both arms and both legs jerking very strongly, and usually ending in unconsciousness. Other types of seizures may occur in only one or two limbs, or sometimes only in the eyeballs/face/clenching teeth tightly or teeth chattering, etc. This question refers only to whole-body convulsions, so it must be explained clearly, and the answer recorded accordingly. A convulsion is a rapid jerking or twitching of part of a limb or sometimes the whole limb, which is usually followed by unconsciousness. A term laypeople commonly use is "spastic-jerking convulsion (อาการชักเกร็งกระตุก)", and there is often a local term for this kind of symptom. The occurrence of convulsions indicates certain diseases, such as epilepsy, and other diseases that cause abnormal blood chemistry leading to convulsions. If necessary, demonstrate the jerking motion of the limbs (and eyeballs) visually, and record the answer accordingly. If the answer is "No/Unknown/Refused to answer", skip to Id10223</span>`
- **Clinical / Verbal Autopsy Rationale:** Conflates acute convulsions with chronic epilepsy (`'ลมชัก'`): states `'คำที่คนทั่วไปใช้เรียกอาการนี้คือ "ลมชัก"'`, misdirecting respondents toward chronic epilepsy; use `'อาการชัก'` (fits/convulsions). [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M197. `question / Id10220 / hint`
- **Item:** `question / Id10220 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Convulsions are rapid twitching or jerking movements of the whole body (i.e. both arms and both legs), which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements.`
- **Previous Text:** `อาการชักคือการกระตุกหรือสะบัดอย่างเร็วของทั้งตัว (คือทั้งแขนสองข้างและขาสองข้าง) ซึ่งมักตามด้วยการหมดสติ คำที่คนทั่วไปใช้เรียกคือ "ชัก" (ลมชัก) และมักมีคำเรียกในท้องถิ่นสำหรับอาการแบบนี้`
- **Blind Back-Translation (Before):** `Convulsions are rapid jerking or twitching of the whole body (that is, both arms and both legs), which often ends with unconsciousness. The word people generally use is "convulsion/fit" (epilepsy), and there are often local terms for this kind of symptom`
- **Corrected Text:** `อาการชักคือการกระตุกหรือสะบัดอย่างเร็วของทั้งตัว (คือทั้งแขนสองข้างและขาสองข้าง) ซึ่งมักตามด้วยการหมดสติ คำที่คนทั่วไปใช้เรียกคือ "อาการชักเกร็งกระตุก" และมักมีคำเรียกในท้องถิ่นสำหรับอาการแบบนี้`
- **Verified Back-Translation (After):** `A convulsion is a rapid jerking or twitching of the whole body (i.e., both arms and both legs), which is usually followed by unconsciousness. A term laypeople commonly use is "spastic-jerking convulsion", and there is often a local term for this kind of symptom.`
- **Clinical / Verbal Autopsy Rationale:** Conflates acute convulsions with chronic epilepsy (`'ลมชัก'`): glosses `'ชัก'` ('convulsions/fits') as `'"ชัก" (ลมชัก)'`, confusing acute convulsions with chronic epilepsy (`Id10136`); remove `'(ลมชัก)'` and clarify acute fits/seizures (`'อาการชักเกร็งกระตุก'`). (BT note: Cites '(ลมชัก)' (epilepsy) as common term for acute convulsions.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M198. `question / Id10232_a / constraint_message`
- **Item:** `question / Id10232_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `ถ้าตอบว่านานกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเป็นจำนวนเดือน`
- **Blind Back-Translation (Before):** `If answering longer than 30 days, ask the respondent to state as a number of months`
- **Corrected Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 8 variants): standardize to canonical Thai phrasing (`ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`).

### M199. `question / Id10232_b / constraint_message`
- **Item:** `question / Id10232_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าตอบมากกว่า 60 ให้ยืนยันคำตอบอีกครั้ง แล้วใส่ 60`
- **Blind Back-Translation (Before):** `The likely answer is less than 60 months. If answering more than 60, confirm the answer again, then enter 60`
- **Corrected Text:** `คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบมากกว่า 60 ให้ยืนยันคำตอบอีกครั้งแล้วใส่ 60`
- **Verified Back-Translation (After):** `The likely answer is less than 60 months. If the answer is more than 60, confirm the answer again and enter 60`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (5x question|constraint_message, 3 variants): standardize to canonical Thai phrasing (`คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบมากกว่า 60 ให้ยืนยันคำตอบอีกครั้งแ...`).

### M200. `question / Id10248_a / constraint_message`
- **Item:** `question / Id10248_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเป็นเดือน`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state in months`
- **Corrected Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 8 variants): standardize to canonical Thai phrasing (`ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`).

### M201. `question / Id10248_a / hint`
- **Item:** `question / Id10248_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `ใส่ตัวเลข 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Blind Back-Translation (Before):** `Enter number 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Corrected Text:** `ใส่ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Verified Back-Translation (After):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|hint, 6 variants): standardize to canonical Thai phrasing (`ใส่ 0-30 วัน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`).

### M202. `question / Id10248_b / label`
- **Item:** `question / Id10248_b / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10248_b) [Enter how long (s)he had puffiness of the face in months]:`
- **Previous Text:** `(Id10248_b) [ใส่ระยะเวลาที่เขา/เธอหน้าบวมฟู เป็นจำนวนเดือน]:`
- **Blind Back-Translation (Before):** `(Id10248_b) [Enter the duration he/she had puffiness/swelling of the face, in number of months]:`
- **Corrected Text:** `(Id10248_b) [ใส่ระยะเวลาที่ผู้เสียชีวิตหน้าบวมฟู เป็นจำนวนเดือน]:`
- **Verified Back-Translation (After):** `(Id10248_b) [Enter the duration the deceased had puffiness/swelling of the face, in months]:`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses pronoun 'เขา/เธอ'.)

### M203. `question / Id10248_units / label`
- **Item:** `question / Id10248_units / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10248_units) How long did (s)he have puffiness of the face?`
- **Previous Text:** `(Id10248_units) เขา/เธอหน้าบวมฟูอยู่นานเท่าไร?`
- **Blind Back-Translation (Before):** `(Id10248_units) For how long did he/she have puffiness/swelling of the face?`
- **Corrected Text:** `(Id10248_units) ผู้เสียชีวิตหน้าบวมฟูอยู่นานเท่าไร?`
- **Verified Back-Translation (After):** `(Id10248_units) How long did the deceased have puffiness/swelling of the face?`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses pronoun 'เขา/เธอ'.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M204. `question / Id10249 / label`
- **Item:** `question / Id10249 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10249) Did (s)he have swollen legs or feet?`
- **Previous Text:** `(Id10249) เขา/เธอมีอาการขาหรือเท้าบวมหรือไม่?`
- **Blind Back-Translation (Before):** `(Id10249) Did he/she have swollen legs or feet?`
- **Corrected Text:** `(Id10249) ผู้เสียชีวิตมีอาการขาหรือเท้าบวมหรือไม่?`
- **Verified Back-Translation (After):** `(Id10249) Did the deceased have swollen legs or feet?`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses pronoun 'เขา/เธอ'; ขาหรือเท้า = legs or feet (check if source has joints/ankles).)

### M205. `question / Id10250_units / guidance_hint`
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
<span style="color:blue">ระยะเวลาที่มีน้ำคั่งในร่างกายมีความสำคัญต่อการเข้าใจว่าอาการเป็นมานานและรุนแรงแค่ไหน อาการอาจเป็นๆ หายๆ โดยเฉพาะถ้าผู้ป่วยได้รับการรักษาอาการนี้ ให้ซักถามอย่างละเอียดและบันทึกจำนวนวันที่ข้อเท้าบวมในช่วงการเจ็บป่วยสุดท้ายก่อนเสียชีวิต เลือกหน่วยที่เหมาะสมที่สุดตามคำตอบ คือ วัน หรือ เดือน คำตอบที่ใช้ได้คือ 0–30 วัน หรือ 1–60 เดือน ถ้าน้อยกว่า 1 วันหรือ 24 ชั่วโมง ให้ใส่ “0” วัน ใช้ 1 สัปดาห์ = 7 วัน คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบที่ได้มากกว่า 60 เดือน ให้ยืนยันคำตอบอีกครั้ง แล้วใส่ “60” ถ้าผู้ตอบแบบสอบถามจำระยะเวลาที่แน่ชัดไม่ได้ ให้ช่วยกระตุ้นความจำและบันทึกตามสิ่งที่สำคัญทางการแพทย์ ถ้าอาการบวมเป็นอยู่:</span>
<span style="color:blue">● น้อยกว่า 3 วัน – ผู้สัมภาษณ์ใส่ 2 วัน;</span>
<span style="color:blue">● มากกว่า 3 วัน – ผู้สัมภาษณ์ใส่ 4 วัน</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The duration of fluid retention in the body is important for understanding how chronic and severe the condition was. The swelling may come and go, especially if the patient received treatment for it. Probe thoroughly and record the number of days of ankle swelling during the final illness before death. Select the most appropriate unit based on the answer: days or months. Valid answers are 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. Likely answers are less than 60 months; if the answer obtained is more than 60 months, confirm the answer again and enter “60”. If the respondent cannot recall the exact duration, prompt memory and record according to clinical significance. If swelling lasted:</span>
<span style="color:blue">● Less than 3 days – interviewer enters 2 days;</span>
<span style="color:blue">● More than 3 days – interviewer enters 4 days</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ระยะเวลาที่มีน้ำคั่งในร่างกายมีความสำคัญต่อการเข้าใจว่าอาการเป็นมานานและรุนแรงแค่ไหน อาการอาจเป็นๆ หายๆ โดยเฉพาะถ้าผู้ป่วยได้รับการรักษาอาการนี้ ให้ซักถามอย่างละเอียดและบันทึกจำนวนวันที่ข้อเท้าบวมในช่วงการเจ็บป่วยสุดท้ายก่อนเสียชีวิต เลือกหน่วยที่เหมาะสมที่สุดตามคำตอบ คือ วัน หรือ เดือน คำตอบที่ใช้ได้คือ 0–30 วัน หรือ 1–60 เดือน ถ้าน้อยกว่า 1 วันหรือ 24 ชั่วโมง ให้ใส่ “0” วัน ใช้ 1 สัปดาห์ = 7 วัน คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบที่ได้มากกว่า 60 เดือน ให้ยืนยันคำตอบอีกครั้ง แล้วใส่ “60” ถ้าผู้ตอบแบบสอบถามจำระยะเวลาที่แน่ชัดไม่ได้ ให้ช่วยกระตุ้นความจำและบันทึกตามสิ่งที่สำคัญทางการแพทย์ ถ้าอาการบวมเป็นอยู่:</span>
<span style="color:blue">● น้อยกว่า 3 วัน – ผู้สัมภาษณ์ใส่ 2 วัน;</span>
<span style="color:blue">● อย่างน้อย 3 วัน – ผู้สัมภาษณ์ใส่ 4 วัน</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The duration of fluid retention in the body is important for understanding how long and how severe the condition was. Symptoms may come and go, especially if the patient received treatment for this condition. Probe carefully and record the number of days the ankles were swollen during the final illness before death. Choose the most appropriate unit according to the answer, i.e., days or months. Valid answers are 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. The likely answer is less than 60 months. If the answer obtained is more than 60 months, confirm the answer again and enter “60”. If the respondent cannot recall the exact duration, help stimulate their memory and record according to what is medically important. If the swelling lasted:</span>
<span style="color:blue">● Less than 3 days – interviewer enters 2 days;</span>
<span style="color:blue">● At least 3 days – interviewer enters 4 days</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'น้อยกว่า 3 วัน'` (<3 days) vs `'มากกว่า 3 วัน'` (>3 days), leaving exact 3 days orphaned; align upper branch to `'อย่างน้อย 3 วัน'` (>=3 days). (BT note: Second bullet says 'มากกว่า 3 วัน' ('more than 3 days').)

### M206. `question / Id10250_units / hint`
- **Item:** `question / Id10250_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the swelling last for less than 3 days (interviewer to enter 2 days), or for more than 3 days (interviewer to enter 4 days)?  Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: อาการบวมเป็นอยู่น้อยกว่า 3 วัน (ผู้สัมภาษณ์ใส่ 2 วัน) หรือมากกว่า 3 วัน (ผู้สัมภาษณ์ใส่ 4 วัน)? ใส่เพียง 1 หน่วยเท่านั้น: 0-30 วัน หรือ 1-60 เดือน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, probe: Did the swelling last less than 3 days (interviewer enters 2 days) or more than 3 days (interviewer enters 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Corrected Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: อาการบวมเป็นอยู่น้อยกว่า 3 วัน (ผู้สัมภาษณ์ใส่ 2 วัน) หรืออย่างน้อย 3 วัน (ผู้สัมภาษณ์ใส่ 4 วัน)? ใส่เพียง 1 หน่วยเท่านั้น: 0-30 วัน หรือ 1-60 เดือน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask prompting/leadingly: did the swelling last less than 3 days (interviewer enters 2 days) or at least 3 days (interviewer enters 4 days)? Enter only 1 unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'น้อยกว่า 3 วัน'` (<3 days) vs `'มากกว่า 3 วัน'` (>3 days), leaving exact 3 days orphaned; align upper branch to `'อย่างน้อย 3 วัน'` (>=3 days). (BT note: Literally 'น้อยกว่า 3 วัน' (<3) vs 'มากกว่า 3 วัน' (>3), omitting exact 3 days.)

### M207. `question / Id10253 / guidance_hint`
- **Item:** `question / Id10253 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Lumps are small, solid and painless swellings that are sometimes observed near the armpit, neck or groin. They are seen in association with certain types of infections or rarely, in certain cancers. In some instances, the lumps may be present in multiple locations and on both sides, indicative of a more generalised form of disease. Unless the lumps are rather large, or the patient is in a bed ridden state, they may not be observed by the respondent. There may be a local term to describe lumps. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to probe. If "NO/DK/Ref", skip to Id10258.</span>`
- **Previous Text:** `<span style="color:blue">ก้อนคือส่วนที่บวมเป็นก้อนเล็กๆ แข็ง และไม่เจ็บ ซึ่งบางครั้งพบได้ที่ใกล้รักแร้ คอ หรือขาหนีบ (รอยพับระหว่างต้นขากับลำตัว) มักพบร่วมกับการติดเชื้อบางชนิด หรือพบได้น้อยในมะเร็งบางชนิด บางครั้งอาจมีก้อนหลายตำแหน่งและเป็นทั้งสองข้าง ซึ่งบ่งชี้ว่าเป็นโรคที่กระจายไปทั่วร่างกายมากกว่า ถ้าก้อนไม่ใหญ่มาก หรือผู้ป่วยไม่ได้นอนติดเตียง ผู้ตอบแบบสอบถามอาจไม่ได้สังเกตเห็น อาจมีคำเรียกก้อนในท้องถิ่น ให้ตรวจสอบว่าคำเรียกในท้องถิ่นนั้นอยู่ในแบบสอบถามฉบับแปลแล้ว และใช้คำนั้นในการถามให้ละเอียด ถ้าตอบว่า “ไม่/ไม่ทราบ/ปฏิเสธที่จะตอบ” ให้ข้ามไปที่ Id10258</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Lumps are small, firm, painless swellings sometimes found near the armpits, neck, or groin (the crease between the thigh and trunk). They are often associated with certain infections, or less commonly certain cancers. Sometimes lumps occur in multiple sites and bilaterally, pointing more toward a systemic disease spread throughout the body. If the lumps were not very large or the patient was not bedridden, the respondent might not have noticed them. There may be a local term for lumps; verify that the local term is in the translated questionnaire and use it when probing thoroughly. If the answer is “No/Don't know/Refused to answer”, skip to Id10258.</span>`
- **Corrected Text:** `<span style="color:blue">ก้อนคือส่วนที่บวมเป็นก้อนเล็กๆ แข็ง และไม่เจ็บ ซึ่งบางครั้งพบได้ที่ใกล้รักแร้ คอ หรือขาหนีบ (รอยพับระหว่างต้นขากับลำตัว) มักพบร่วมกับการติดเชื้อบางชนิด หรือพบได้น้อยในมะเร็งบางชนิด บางครั้งอาจมีก้อนหลายตำแหน่งและเป็นทั้งสองข้าง ซึ่งบ่งชี้ว่าเป็นโรคที่กระจายไปทั่วร่างกายมากกว่า ถ้าก้อนไม่ใหญ่มาก หรือผู้ป่วยไม่ได้นอนติดเตียง ผู้ตอบแบบสอบถามอาจไม่ได้สังเกตเห็น อาจมีคำเรียกก้อนในท้องถิ่น ให้ตรวจสอบว่าคำเรียกในท้องถิ่นนั้นอยู่ในแบบสอบถามฉบับแปลแล้ว และใช้คำนั้นในการถามให้ละเอียด ถ้าตอบว่า “ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ” ให้ข้ามไปที่ Id10258</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A lump is a small, firm, and painless swollen area, sometimes found near the armpit, neck, or groin (the crease between the thigh and the torso). It is often found with certain infections, or rarely/less commonly in certain cancers. Sometimes there may be lumps in multiple locations and on both sides, which indicates a disease that is more widespread throughout the body. If the lump is not very large, or the patient was not bedridden, the respondent might not have noticed it. There may be a local term for lumps; verify that the local term is already in the translated questionnaire and use that term when probing carefully. If the answer is “No/Unknown/Refused to answer”, skip to Id10258</span>`
- **Clinical / Verbal Autopsy Rationale:** Skip-clause option mismatch: quotes `'“ไม่”'` instead of exact `YES_NO_DK_REF/no` choice `'“ไม่ใช่”'`.

### M208. `question / Id10255 / guidance_hint`
- **Item:** `question / Id10255 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is to confirm the presence of lumps on the side of the neck. In some instances, the lump may break through the skin and some whitish material or pus may ooze from the lump. In such situations, there is a likelihood of an attempt to seek medical care, and if so, there may be an opinion as to the medical cause for the lump, and the treatment received. Clarify these aspects, and if there is a positive response, note the additional details in the section on access to health care, or in the “Open narrative” section.</span>`
- **Previous Text:** `<span style="color:blue">คำถามนี้ใช้ยืนยันว่ามีก้อนที่ด้านข้างของคอหรือไม่ บางครั้งก้อนอาจแตกทะลุผิวหนัง และมีของเหลวสีขาวๆ หรือหนองซึมออกมาจากก้อน ในกรณีแบบนี้ อาจมีการพาไปรักษาที่สถานพยาบาล และอาจมีคนบอกว่าก้อนนั้นเกิดจากสาเหตุทางการแพทย์อะไร รวมถึงการรักษาที่ได้รับ ให้ถามรายละเอียดเหล่านี้ให้ชัดเจน และถ้าตอบว่ามี ให้จดรายละเอียดเพิ่มเติมไว้ในส่วนการเข้าถึงบริการสุขภาพ หรือในส่วน “คำบอกเล่าแบบเปิด” (Open narrative)</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question confirms whether there was a lump on the side of the neck. Sometimes a lump may rupture through the skin and ooze whitish fluid or pus. In such cases, the person may have been taken to a health facility for treatment and told the medical cause of the lump as well as the treatment received. Ask clearly for these details, and if yes, note additional details in the health service utilization section or in the “Open narrative” (Open narrative) section.</span>`
- **Corrected Text:** `<span style="color:blue">คำถามนี้ใช้ยืนยันว่ามีก้อนที่ด้านข้างของคอหรือไม่ บางครั้งก้อนอาจแตกทะลุผิวหนัง และมีของเหลวสีขาวๆ หรือหนองซึมออกมาจากก้อน ในกรณีแบบนี้ อาจมีการพาไปรักษาที่สถานพยาบาล และอาจมีคนบอกว่าก้อนนั้นเกิดจากสาเหตุทางการแพทย์อะไร รวมถึงการรักษาที่ได้รับ ให้ถามรายละเอียดเหล่านี้ให้ชัดเจน และถ้าตอบว่ามี ให้จดรายละเอียดเพิ่มเติมไว้ในส่วนการเข้าถึงบริการสุขภาพ หรือในส่วน “คำบอกเล่าแบบเปิด”</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is used to confirm whether there is a lump on the side of the neck. Sometimes the lump may break through the skin and whitish fluid or pus oozes out from the lump. In such cases, the person may have been taken to a health facility for treatment, and someone may have told them what medical cause the lump had, as well as the treatment received. Ask for these details clearly, and if the answer is yes, note additional details in the access to health services section or in the “Open narrative” section</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Open, narrative` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical English '(Open narrative)'.)

### M209. `question / Id10260 / label`
- **Item:** `question / Id10260 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10260) Did she have paralysis of both legs?`
- **Previous Text:** `(Id10260) เธอมีอาการอัมพาต (แขนขาอ่อนแรง) ที่ขาทั้งสองข้างหรือไม่?`
- **Blind Back-Translation (Before):** `(Id10260) Did she have paralysis (limb weakness) in both legs?`
- **Corrected Text:** `(Id10260) ผู้เสียชีวิตมีอาการอัมพาต (แขนขาอ่อนแรง) ที่ขาทั้งสองข้างหรือไม่?`
- **Verified Back-Translation (After):** `(Id10260) Did the deceased have paralysis (limb weakness) in both legs?`
- **Clinical / Verbal Autopsy Rationale:** Gender-restricted pronoun (copied WHO EN `'she'` typo): `'เธอมีอาการอัมพาต...'` uses female-only `'เธอ'` on an all-sex paraplegia question; neutralize to `'ผู้เสียชีวิต'`. (BT note: GENDER RESTRICTION DEFECT: Uses female-only pronoun 'เธอ' ('she') instead of 'ผู้เสียชีวิต'!) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M210. `question / Id10262 / label`
- **Item:** `question / Id10262 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262) For how many days before death did (s)he have difficulty swallowing?`
- **Previous Text:** `(Id10262) ก่อนการเสียชีวิตกี่วัน ที่เขามีอาการกลืนลำบาก?`
- **Blind Back-Translation (Before):** `(Id10262) How many days before death did he/they have difficulty swallowing?`
- **Corrected Text:** `(Id10262) ก่อนการเสียชีวิต ผู้เสียชีวิตมีอาการกลืนลำบากเป็นเวลากี่วัน?`
- **Verified Back-Translation (After):** `(Id10262) Before death, for how many days did the deceased have difficulty swallowing?`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: phrasing `'ก่อนการเสียชีวิต[นาน]กี่วัน/เดือนที่...'` reads as onset ('how many days/months before death did it start') rather than duration before death (`'มีอาการ...เป็นเวลากี่วัน/เดือนก่อนการเสียชีวิต'`). Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: 'ก่อนการเสียชีวิตกี่วัน ที่เขามีอาการ...' reads as onset ('how many days before death') rather than duration; uses 'เขา'.)

### M211. `question / Id10262_a / label`
- **Item:** `question / Id10262_a / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262_a) [Enter how long before death (s)he had difficulty or pain in swallowing in days]:`
- **Previous Text:** `(Id10262_a) [ใส่ระยะเวลาก่อนการเสียชีวิตที่เขามีอาการกลืนลำบากหรือปวดเวลากลืน เป็นจำนวนวัน]:`
- **Blind Back-Translation (Before):** `(Id10262_a) [Enter the duration before death that he/they had difficulty swallowing or pain when swallowing, in number of days]:`
- **Corrected Text:** `(Id10262_a) [ใส่ระยะเวลาก่อนการเสียชีวิตที่ผู้เสียชีวิตมีอาการกลืนลำบากหรือปวดเวลากลืน เป็นจำนวนวัน]:`
- **Verified Back-Translation (After):** `(Id10262_a) [Enter the duration before death that the deceased had difficulty swallowing or pain when swallowing, in days]:`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses 'เขา'.)

### M212. `question / Id10262_b / label`
- **Item:** `question / Id10262_b / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262_b) [Enter how long before death (s)he had difficulty or pain in swallowing in months]:`
- **Previous Text:** `(Id10262_b) [ใส่ระยะเวลาก่อนการเสียชีวิตที่เขามีอาการกลืนลำบากหรือปวดเวลากลืน เป็นจำนวนเดือน]:`
- **Blind Back-Translation (Before):** `(Id10262_b) [Enter the duration before death that he/they had difficulty swallowing or pain when swallowing, in number of months]:`
- **Corrected Text:** `(Id10262_b) [ใส่ระยะเวลาก่อนการเสียชีวิตที่ผู้เสียชีวิตมีอาการกลืนลำบากหรือปวดเวลากลืน เป็นจำนวนเดือน]:`
- **Verified Back-Translation (After):** `(Id10262_b) [Enter the duration before death that the deceased had difficulty swallowing or pain when swallowing, in months]:`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses 'เขา'.)

### M213. `question / Id10262_units / hint`
- **Item:** `question / Id10262_units / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the difficulty or pain in swallowing last for less than 1 week (interviewer to enter 6 days), or for at least 1 week (interviewer to enter 8 days)?`
- **Previous Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: เขากลืนลำบากหรือปวดเวลากลืนนานน้อยกว่า 1 สัปดาห์ (ผู้สัมภาษณ์ใส่ 6 วัน) หรือนานอย่างน้อย 1 สัปดาห์ (ผู้สัมภาษณ์ใส่ 8 วัน)?`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, probe: Did he/she have difficulty swallowing or pain when swallowing for less than 1 week (interviewer enters 6 days) or for at least 1 week (interviewer enters 8 days)?`
- **Corrected Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: ผู้เสียชีวิตกลืนลำบากหรือปวดเวลากลืนนานน้อยกว่า 1 สัปดาห์ (ผู้สัมภาษณ์ใส่ 6 วัน) หรือนานอย่างน้อย 1 สัปดาห์ (ผู้สัมภาษณ์ใส่ 8 วัน)?`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask prompting/leadingly: did the deceased have difficulty swallowing or pain when swallowing for less than 1 week (interviewer enters 6 days) or for at least 1 week (interviewer enters 8 days)?`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` instead of `'ผู้เสียชีวิต'`. (BT note: Uses masculine/neutral 'เขา' (he/she).)

### M214. `question / Id10262_units / label`
- **Item:** `question / Id10262_units / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262_units) For how long did (s)he have difficulty or pain in swallowing?`
- **Previous Text:** `(Id10262_units) เขากลืนลำบากหรือปวดเวลากลืนเป็นเวลานานเท่าไร?`
- **Blind Back-Translation (Before):** `(Id10262_units) For how long did he/they have difficulty swallowing or pain when swallowing?`
- **Corrected Text:** `(Id10262_units) ผู้เสียชีวิตกลืนลำบากหรือปวดเวลากลืนเป็นเวลานานเท่าไร?`
- **Verified Back-Translation (After):** `(Id10262_units) How long did the deceased have difficulty swallowing or pain when swallowing?`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses pronoun 'เขา'.)

### M215. `question / Id10265 / label`
- **Item:** `question / Id10265 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10265) Did (s)he have yellow discoloration of the eyes?`
- **Previous Text:** `(Id10265) เขามีอาการตาเหลืองหรือไม่?`
- **Blind Back-Translation (Before):** `(Id10265) Did he/they have yellow eyes?`
- **Corrected Text:** `(Id10265) ผู้เสียชีวิตมีอาการตาเหลืองหรือไม่?`
- **Verified Back-Translation (After):** `(Id10265) Did the deceased have yellow eyes?`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses 'เขา'.)

### M216. `question / Id10266 / label`
- **Item:** `question / Id10266 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10266) For how many days did (s)he have the yellow discoloration?`
- **Previous Text:** `(Id10266) เขามีอาการตาเหลืองกี่วัน?`
- **Blind Back-Translation (Before):** `(Id10266) For how many days did he/they have yellow eyes?`
- **Corrected Text:** `(Id10266) ผู้เสียชีวิตมีอาการตาเหลืองกี่วัน?`
- **Verified Back-Translation (After):** `(Id10266) For how many days did the deceased have yellow eyes?`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses 'เขา'.)

### M217. `question / Id10266_a / constraint_message`
- **Item:** `question / Id10266_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `ถ้าผู้ตอบแบบสอบถามตอบมากกว่า 30 วัน ให้ขอให้ตอบเป็นจำนวนเดือนแทน`
- **Blind Back-Translation (Before):** `If the respondent answers more than 30 days, ask to answer as a number of months instead`
- **Corrected Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 8 variants): standardize to canonical Thai phrasing (`ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`).

### M218. `question / Id10266_a / label`
- **Item:** `question / Id10266_a / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10266_a) [Enter how long (s)he had the yellow discoloration in days]:`
- **Previous Text:** `(Id10266_a) [ใส่ระยะเวลาที่เขามีอาการตาเหลืองเป็นจำนวนวัน]:`
- **Blind Back-Translation (Before):** `(Id10266_a) [Enter the duration he/they had yellow eyes in number of days]:`
- **Corrected Text:** `(Id10266_a) [ใส่ระยะเวลาที่ผู้เสียชีวิตมีอาการตาเหลืองเป็นจำนวนวัน]:`
- **Verified Back-Translation (After):** `(Id10266_a) [Enter the duration the deceased had yellow eyes in days]:`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses 'เขา'.)

### M219. `question / Id10266_b / constraint_message`
- **Item:** `question / Id10266_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `ค่าที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบมากกว่า 60 ให้ยืนยันคำตอบอีกครั้งแล้วใส่ 60`
- **Blind Back-Translation (Before):** `The likely value is less than 60 months. If the answer is more than 60, confirm the answer again then enter 60`
- **Corrected Text:** `คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบมากกว่า 60 ให้ยืนยันคำตอบอีกครั้งแล้วใส่ 60`
- **Verified Back-Translation (After):** `The likely answer is less than 60 months. If the answer is more than 60, confirm the answer again and enter 60`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (5x question|constraint_message, 3 variants): standardize to canonical Thai phrasing (`คำตอบที่น่าจะเป็นคือน้อยกว่า 60 เดือน ถ้าคำตอบมากกว่า 60 ให้ยืนยันคำตอบอีกครั้งแ...`).

### M220. `question / Id10266_b / label`
- **Item:** `question / Id10266_b / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10266_b) [Enter how long (s)he had the yellow discoloration in months]:`
- **Previous Text:** `(Id10266_b) [ใส่ระยะเวลาที่เขามีอาการตัวเหลืองตาเหลือง เป็นจำนวนเดือน]:`
- **Blind Back-Translation (Before):** `(Id10266_b) [Enter the duration he/they had yellow body and yellow eyes, in number of months]:`
- **Corrected Text:** `(Id10266_b) [ใส่ระยะเวลาที่ผู้เสียชีวิตมีอาการตัวเหลืองตาเหลือง เป็นจำนวนเดือน]:`
- **Verified Back-Translation (After):** `(Id10266_b) [Enter the duration the deceased had yellow body and yellow eyes (jaundice) in months]:`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses 'เขา'.)

### M221. `question / Id10266_units / label`
- **Item:** `question / Id10266_units / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10266_units) For how long did (s)he have the yellow discoloration?`
- **Previous Text:** `(Id10266_units) เขามีอาการตัวเหลืองตาเหลืองเป็นเวลานานเท่าไร?`
- **Blind Back-Translation (Before):** `(Id10266_units) For how long did he/they have yellow body and yellow eyes (jaundice)?`
- **Corrected Text:** `(Id10266_units) ผู้เสียชีวิตมีอาการตัวเหลืองตาเหลืองเป็นเวลานานเท่าไร?`
- **Verified Back-Translation (After):** `(Id10266_units) How long did the deceased have yellow body and yellow eyes (jaundice)?`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Adds 'ตัวเหลือง' (yellow body) to yellow eyes; uses 'เขา'.)

### M222. `question / Id10267 / label`
- **Item:** `question / Id10267 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10267) Did her/his hair change in color to a reddish or yellowish color?`
- **Previous Text:** `(Id10267) สีผมของเขาเปลี่ยนเป็นสีแดงหรือสีเหลืองหรือไม่?`
- **Blind Back-Translation (Before):** `(Id10267) Did his/their hair color change to red or yellow?`
- **Corrected Text:** `(Id10267) สีผมของผู้เสียชีวิตเปลี่ยนเป็นสีแดงหรือสีเหลืองหรือไม่?`
- **Verified Back-Translation (After):** `(Id10267) Did the deceased's hair color change to red or yellow?`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses 'เขา'.)

### M223. `question / Id10268 / label`
- **Item:** `question / Id10268 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10268)  Did (s)he look pale or have pale palms, eyes or nail beds?`
- **Previous Text:** `(Id10268)  เขาดูซีด หรือมีฝ่ามือ ตา หรือเตียงเล็บ (ผิวใต้เล็บ) ซีดหรือไม่?`
- **Blind Back-Translation (Before):** `(Id10268)  Did he/they look pale, or have pale palms, eyes, or nail beds (skin under the nails)?`
- **Corrected Text:** `(Id10268) ผู้เสียชีวิตดูซีด หรือมีฝ่ามือ ตา หรือเตียงเล็บ (ผิวใต้เล็บ) ซีดหรือไม่?`
- **Verified Back-Translation (After):** `(Id10268) Did the deceased look pale, or have pale palms, eyes, or nail beds (skin under the nails)?`
- **Clinical / Verbal Autopsy Rationale:** Double space after leading `(Id######)` code tag; normalize to a single space. Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Double space after '(Id10268)'; uses 'เขา'.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M224. `question / Id10274_a / constraint_message`
- **Item:** `question / Id10274_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `กรุณากรอกค่าที่น้อยกว่าอายุของทารกแรกเกิดเป็นวันตอนเสียชีวิต`
- **Blind Back-Translation (Before):** `Please enter a value less than the newborn baby's age in days at death`
- **Corrected Text:** `กรุณากรอกค่าที่น้อยกว่าอายุของทารกแรกเกิดเป็นจำนวนวันตอนที่เสียชีวิต`
- **Verified Back-Translation (After):** `Please enter a value less than the newborn's age in days at the time of death`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to canonical Thai phrasing (`กรุณากรอกค่าที่น้อยกว่าอายุของทารกแรกเกิดเป็นจำนวนวันตอนที่เสียชีวิต`).

### M225. `question / Id10274_a / guidance_hint`
- **Item:** `question / Id10274_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">The number of days after birth the baby stopped sucking is an important indicator to diagnose neonatal tetanus. Probe carefully to get an accurate response. Less than 1 day = “0”. For don’t know, enter “99”. For refuse, enter “88”. Response should be no more than the neonatal age in days at death. If the respondent can’t recall exactly when the baby stopped suckling, prompt and record according to what is medically relevant to capture: if the baby stopped suckling within the first day of life - interviewer to enter 0 days; or if the baby stopped suckling at least by the second day of life – interviewer to enter 3 days</span>`
- **Previous Text:** `<span style="color:blue">จำนวนวันหลังการเกิดที่ทารกหยุดดูดนมเป็นตัวบ่งชี้สำคัญในการวินิจฉัยบาดทะยักในทารกแรกเกิด ให้ถามซ้ำอย่างระมัดระวังเพื่อให้ได้คำตอบที่ถูกต้อง ถ้าไม่ถึง 1 วัน ให้ใส่ “0” ถ้าไม่ทราบ ให้ใส่ “99” ถ้าปฏิเสธที่จะตอบ ให้ใส่ “88” คำตอบต้องไม่เกินอายุของทารกแรกเกิดเป็นวันตอนเสียชีวิต หากผู้ตอบแบบสอบถามจำไม่ได้แน่ชัดว่าทารกหยุดดูดนมเมื่อไร ให้ช่วยถามนำและบันทึกตามข้อมูลที่สำคัญทางการแพทย์: ถ้าทารกหยุดดูดนมภายในวันแรกของชีวิต ผู้สัมภาษณ์ให้ใส่ 0 วัน หรือถ้าทารกหยุดดูดนมอย่างน้อยภายในวันที่สองของชีวิต ผู้สัมภาษณ์ให้ใส่ 3 วัน</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The number of days after birth when the infant stopped suckling is a key indicator for diagnosing neonatal tetanus. Probe carefully to get an accurate answer. If less than 1 day, enter “0”. If unknown, enter “99”; if refused to answer, enter “88”. The answer must not exceed the neonate's age in days at death. If the respondent cannot clearly remember when the infant stopped suckling, prompt and record according to clinical significance: if the infant stopped suckling within the first day of life, interviewer enters 0 days; or if the infant stopped suckling at least by the second day of life [อย่างน้อยภายในวันที่สองของชีวิต], interviewer enters 3 days.</span>`
- **Corrected Text:** `<span style="color:blue">จำนวนวันหลังการเกิดที่ทารกหยุดดูดนมเป็นตัวบ่งชี้สำคัญในการวินิจฉัยบาดทะยักในทารกแรกเกิด ให้ถามซ้ำอย่างระมัดระวังเพื่อให้ได้คำตอบที่ถูกต้อง ถ้าไม่ถึง 1 วัน ให้ใส่ “0” ถ้าไม่ทราบ ให้ใส่ “99” ถ้าปฏิเสธที่จะตอบ ให้ใส่ “88” คำตอบต้องไม่เกินอายุของทารกแรกเกิดเป็นวันตอนเสียชีวิต หากผู้ตอบแบบสอบถามจำไม่ได้แน่ชัดว่าทารกหยุดดูดนมเมื่อไร ให้ช่วยถามนำและบันทึกตามข้อมูลที่สำคัญทางการแพทย์: ถ้าทารกหยุดดูดนมภายในวันแรกของชีวิต ผู้สัมภาษณ์ให้ใส่ 0 วัน หรือถ้าทารกหยุดดูดนมอย่างน้อยในวันที่สองของชีวิต (ตั้งแต่วันที่สองของชีวิตเป็นต้นไป) ผู้สัมภาษณ์ให้ใส่ 3 วัน</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The number of days after birth when the infant stopped suckling/breastfeeding is an important indicator in diagnosing neonatal tetanus. Ask again carefully to get the correct answer. If less than 1 day, enter “0”. If unknown, enter “99”. If refused to answer, enter “88”. The answer must not exceed the newborn's age in days at death. If the respondent cannot clearly recall when the infant stopped suckling/breastfeeding, help prompt them and record according to medically important information: if the infant stopped suckling/breastfeeding within the first day of life, interviewer enter 0 days; or if the infant stopped suckling/breastfeeding on at least the second day of life (from the second day of life onward), interviewer enter 3 days</span>`
- **Clinical / Verbal Autopsy Rationale:** Garbled/inverted threshold polarity: `'อย่างน้อยภายในวันที่สองของชีวิต'` ('at least within the second day of life') is self-contradictory and misreads as `<= day 2`; clarify as `'อย่างน้อยในวันที่สองของชีวิต (ตั้งแต่วันที่สองของชีวิตเป็นต้นไป)'` (`>= day 2`). (BT note: Check phrasing 'อย่างน้อยภายในวันที่สองของชีวิต' ('at least within the second day of life' — likely meant 'on or after the second day of life').) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M226. `question / Id10274_a / hint`
- **Item:** `question / Id10274_a / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the baby stop suckling within the first day of life (interviewer to enter 0 days), or at least by the second day of life (interviewer to enter 3 days)?`
- **Previous Text:** `หากผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: ทารกหยุดดูดนมภายในวันแรกของชีวิต (ผู้สัมภาษณ์ใส่ 0 วัน) หรืออย่างช้าภายในวันที่สองของชีวิต (ผู้สัมภาษณ์ใส่ 3 วัน)?`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, probe: Did the baby stop suckling within the first day of life (interviewer enters 0 days) or at the latest within the second day of life (interviewer enters 3 days)?`
- **Corrected Text:** `หากผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: ทารกหยุดดูดนมภายในวันแรกของชีวิต (ผู้สัมภาษณ์ใส่ 0 วัน) หรืออย่างน้อยในวันที่สองของชีวิตหรือหลังจากนั้น (ผู้สัมภาษณ์ใส่ 3 วัน)?`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask prompting/leadingly: did the infant stop suckling/breastfeeding within the first day of life (interviewer enters 0 days) or at least on the second day of life or after that (interviewer enters 3 days)?`
- **Clinical / Verbal Autopsy Rationale:** Threshold polarity inversion (`<= 2` instead of `>= 2`): `'อย่างช้าภายในวันที่สองของชีวิต'` literally means 'at the latest within the second day of life' (`<= day 2`), inverting WHO VA neonatal tetanus timing (`'อย่างน้อยในวันที่สองของชีวิตหรือหลังจากนั้น'` = on/after the second day of life, `>= day 2`). (BT note: CRITICAL: 'อย่างช้าภายในวันที่สองของชีวิต' = 'at the latest within the second day of life' (<= 2nd day instead of >= 2nd day).) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M227. `question / Id10274_b / constraint_message`
- **Item:** `question / Id10274_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `หากคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเวลาเป็นเดือน`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the duration in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 8 variants): standardize to canonical Thai phrasing (`ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกระยะเวลาเป็นเดือน`).

### M228. `question / Id10274_b / label`
- **Item:** `question / Id10274_b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10274_b) [Enter how long after birth  the baby stopped suckling in days]:`
- **Previous Text:** `(Id10274_b) [ใส่ระยะเวลาที่ทารกหยุดดูดนมหลังการเกิด เป็นจำนวนวัน]:`
- **Blind Back-Translation (Before):** `(Id10274_b) [Enter how long after birth the infant stopped suckling milk, in number of days]:`
- **Corrected Text:** `(Id10274_b) [ใส่จำนวนวันหลังการเกิดที่ทารกหยุดดูดนม]:`
- **Verified Back-Translation (After):** `(Id10274_b) [Enter the number of days after birth that the infant stopped suckling]:`
- **Clinical / Verbal Autopsy Rationale:** Ambiguous time-after-birth phrasing: `'ระยะเวลาที่ทารกหยุดดูดนมหลังการเกิด'` can read as duration of not suckling rather than infant age/days after birth when suckling stopped (`'จำนวนวัน/เดือนหลังการเกิดที่ทารกหยุดดูดนม'`). (BT note: 'ระยะเวลาที่ทารกหยุดดูดนมหลังการเกิด' could ambiguously read as duration of stopping rather than how long after birth.)

### M229. `question / Id10274_c / label`
- **Item:** `question / Id10274_c / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10274_c) [Enter how long after birth  the baby stopped suckling in months]:`
- **Previous Text:** `(Id10274_c) [ใส่ระยะเวลาที่ทารกหยุดดูดนมหลังการเกิด เป็นจำนวนเดือน]:`
- **Blind Back-Translation (Before):** `(Id10274_c) [Enter how long after birth the infant stopped suckling milk, in number of months]:`
- **Corrected Text:** `(Id10274_c) [ใส่จำนวนเดือนหลังการเกิดที่ทารกหยุดดูดนม]:`
- **Verified Back-Translation (After):** `(Id10274_c) [Enter the number of months after birth that the infant stopped suckling]:`
- **Clinical / Verbal Autopsy Rationale:** Ambiguous time-after-birth phrasing: `'ระยะเวลาที่ทารกหยุดดูดนมหลังการเกิด'` can read as duration of not suckling rather than infant age/days after birth when suckling stopped (`'จำนวนวัน/เดือนหลังการเกิดที่ทารกหยุดดูดนม'`). (BT note: 'ระยะเวลาที่ทารกหยุดดูดนมหลังการเกิด' could ambiguously read as duration of stopping rather than how long after birth.)

### M230. `question / Id10274_units / guidance_hint`
- **Item:** `question / Id10274_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:**
~~~text
<span style="color:blue">Ask only for deceased who were < 1 year old. The number of days after birth the baby stopped sucking is an important indicator to diagnose neonatal tetanus. Probe carefully to get an accurate response. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–11 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 12 months. If the response given was greater than 11 months, confirm the response, and enter “11”. If the respondent can’t recall exactly when the baby stopped suckling, prompt and record according to what is medically relevant to capture. If the baby stopped suckling:.</span>
<span style="color:blue">● within the first day of life - interviewer to enter 0 days;.</span>
<span style="color:blue">● at least by the second day of life – interviewer to enter 3 days.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">ถามเฉพาะผู้เสียชีวิตที่อายุน้อยกว่า 1 ปี จำนวนวันหลังการเกิดที่ทารกหยุดดูดนมเป็นตัวบ่งชี้สำคัญในการวินิจฉัยบาดทะยักในทารกแรกเกิด ให้ซักถามอย่างละเอียดเพื่อให้ได้คำตอบที่ถูกต้อง เลือกหน่วยที่เหมาะสมที่สุดตามคำตอบ คือ วันหรือเดือน คำตอบที่ใช้ได้คือ 0–30 วัน หรือ 1–11 เดือน ถ้าน้อยกว่า 1 วันหรือ 24 ชั่วโมง ให้ใส่ “0” วัน ใช้ 1 สัปดาห์ = 7 วัน คำตอบที่น่าจะเป็นคือน้อยกว่า 12 เดือน ถ้าคำตอบที่ได้มากกว่า 11 เดือน ให้ถามยืนยันคำตอบ แล้วใส่ “11” ถ้าผู้ตอบแบบสอบถามจำไม่ได้แน่ชัดว่าทารกหยุดดูดนมเมื่อไร ให้ถามนำและบันทึกตามที่สำคัญทางการแพทย์ ถ้าทารกหยุดดูดนม:.</span>
<span style="color:blue">● ภายในวันแรกของชีวิต - ผู้สัมภาษณ์ใส่ 0 วัน;.</span>
<span style="color:blue">● อย่างช้าภายในวันที่สองของชีวิต – ผู้สัมภาษณ์ใส่ 3 วัน.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask only for deceased infants aged under 1 year. The number of days after birth when the infant stopped suckling is a key indicator for diagnosing neonatal tetanus. Probe thoroughly to get an accurate answer. Select the most appropriate unit based on the answer: days or months. Valid answers are 0–30 days or 1–11 months. If less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. Plausible answers are less than 12 months; if the answer obtained is more than 11 months, ask to confirm the answer and enter “11”. If the respondent cannot clearly remember when the infant stopped suckling, prompt and record according to clinical significance. If the infant stopped suckling:.</span>
<span style="color:blue">● Within the first day of life - interviewer enters 0 days;.</span>
<span style="color:blue">● At the latest within the second day of life [อย่างช้าภายในวันที่สองของชีวิต] – interviewer enters 3 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ถามเฉพาะผู้เสียชีวิตที่อายุน้อยกว่า 1 ปี จำนวนวันหลังการเกิดที่ทารกหยุดดูดนมเป็นตัวบ่งชี้สำคัญในการวินิจฉัยบาดทะยักในทารกแรกเกิด ให้ซักถามอย่างละเอียดเพื่อให้ได้คำตอบที่ถูกต้อง เลือกหน่วยที่เหมาะสมที่สุดตามคำตอบ คือ วันหรือเดือน คำตอบที่ใช้ได้คือ 0–30 วัน หรือ 1–11 เดือน ถ้าน้อยกว่า 1 วันหรือ 24 ชั่วโมง ให้ใส่ “0” วัน ใช้ 1 สัปดาห์ = 7 วัน คำตอบที่น่าจะเป็นคือน้อยกว่า 12 เดือน ถ้าคำตอบที่ได้มากกว่า 11 เดือน ให้ถามยืนยันคำตอบ แล้วใส่ “11” ถ้าผู้ตอบแบบสอบถามจำไม่ได้แน่ชัดว่าทารกหยุดดูดนมเมื่อไร ให้ถามนำและบันทึกตามที่สำคัญทางการแพทย์ ถ้าทารกหยุดดูดนม:</span>
<span style="color:blue">● ภายในวันแรกของชีวิต - ผู้สัมภาษณ์ใส่ 0 วัน;</span>
<span style="color:blue">● อย่างน้อยในวันที่สองของชีวิตหรือหลังจากนั้น – ผู้สัมภาษณ์ใส่ 3 วัน</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask only for the deceased who is less than 1 year old. The number of days after birth that the infant stopped suckling is an important indicator in diagnosing neonatal tetanus. Probe thoroughly to get an accurate answer. Choose the most appropriate unit according to the answer, namely days or months. Valid answers are 0–30 days or 1–11 months. If less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A plausible answer is less than 12 months. If the answer obtained is more than 11 months, ask to confirm the answer, then enter “11”. If the respondent cannot remember for sure when the infant stopped suckling, ask a leading question and record according to what is medically important. If the infant stopped suckling:</span>
<span style="color:blue">● within the first day of life - interviewer enters 0 days;</span>
<span style="color:blue">● at least on the second day of life or after that – interviewer enters 3 days</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Threshold polarity inversion (`<= 2` instead of `>= 2`): `'อย่างช้าภายในวันที่สองของชีวิต'` literally means 'at the latest within the second day of life' (`<= day 2`), inverting WHO VA neonatal tetanus timing (`'อย่างน้อยในวันที่สองของชีวิตหรือหลังจากนั้น'` = on/after the second day of life, `>= day 2`). (BT note: WARNING: Second bullet says 'อย่างช้าภายในวันที่สองของชีวิต' ('at the latest within the second day of life' -> enter 3 days!), which inverts 'on or after the second day of life' ('at least on the second day of life')!) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M231. `question / Id10274_units / hint`
- **Item:** `question / Id10274_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the baby stop suckling within the first day of life (interview to enter 0 days), or at least by the second day of life (interviewer to enter 3 days)? Enter 1 unit only: 0-30 days or 1-11 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `หากผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: ทารกหยุดดูดนมภายในวันแรกของชีวิต (ผู้สัมภาษณ์ใส่ 0 วัน) หรืออย่างช้าภายในวันที่สองของชีวิต (ผู้สัมภาษณ์ใส่ 3 วัน)? ใส่เพียง 1 หน่วยเท่านั้น: 0-30 วัน หรือ 1-11 เดือน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, probe: Did the baby stop suckling within the first day of life (interviewer enters 0 days) or at the latest within the second day of life (interviewer enters 3 days)? Enter 1 unit only: 0-30 days or 1-11 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Corrected Text:** `หากผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: ทารกหยุดดูดนมภายในวันแรกของชีวิต (ผู้สัมภาษณ์ใส่ 0 วัน) หรืออย่างน้อยในวันที่สองของชีวิตหรือหลังจากนั้น (ผู้สัมภาษณ์ใส่ 3 วัน)? ใส่เพียง 1 หน่วยเท่านั้น: 0-30 วัน หรือ 1-11 เดือน น้อยกว่า 1 วันหรือ 24 ชั่วโมง = 0 วัน; 1 สัปดาห์ = 7 วัน`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask a leading question: did the infant stop suckling within the first day of life (interviewer enters 0 days) or at least on the second day of life or after that (interviewer enters 3 days)? Enter only 1 unit: 0-30 days or 1-11 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days`
- **Clinical / Verbal Autopsy Rationale:** Threshold polarity inversion (`<= 2` instead of `>= 2`): `'อย่างช้าภายในวันที่สองของชีวิต'` literally means 'at the latest within the second day of life' (`<= day 2`), inverting WHO VA neonatal tetanus timing (`'อย่างน้อยในวันที่สองของชีวิตหรือหลังจากนั้น'` = on/after the second day of life, `>= day 2`). (BT note: CRITICAL: 'อย่างช้าภายในวันที่สองของชีวิต' = 'at the latest within the second day of life' (<= 2nd day instead of >= 2nd day).) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M232. `question / Id10277 / hint`
- **Item:** `question / Id10277 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `ควรถามคำถามนี้เฉพาะเมื่อเด็กมีอายุน้อยกว่า 1 ปีตอนที่เสียชีวิต`
- **Blind Back-Translation (Before):** `Should ask this question only when the child was aged less than 1 year at the time of death`
- **Corrected Text:** `ให้ถามคำถามนี้เฉพาะเมื่อเด็กมีอายุไม่ถึง 1 ปีตอนเสียชีวิต`
- **Verified Back-Translation (After):** `Ask this question only when the child was under 1 year of age at the time of death`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (7x question|hint, 4 variants): standardize to canonical Thai phrasing (`ให้ถามคำถามนี้เฉพาะเมื่อเด็กมีอายุไม่ถึง 1 ปีตอนเสียชีวิต`).

### M233. `question / Id10278 / guidance_hint`
- **Item:** `question / Id10278 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Fontanelle is the soft spot toward the front of an baby/infant's head which can get swollen and raised when there is an infection of the brain. Bulging means that it was swollen and pushed out and tense when the infant was in a sitting position. Mothers can recognise and report this correctly if it was present. Probe carefully in order to get an accurate response.  Ask only for deceased who were < 1 year old. For Children: If "YES", skip to Id10354. For Neonate: If "YES", skip to id10281.</span>`
- **Previous Text:** `<span style="color:blue">กระหม่อม (ขม่อม) คือจุดอ่อนนุ่มทางด้านหน้าของศีรษะทารก ซึ่งอาจบวมและนูนขึ้นเมื่อสมองติดเชื้อ อาการนูนหมายถึงบวม ดันตัวออกมา และตึง เมื่อทารกอยู่ในท่านั่ง คุณแม่มักสังเกตเห็นและบอกได้อย่างถูกต้องหากมีอาการนี้ ให้ซักถามอย่างละเอียดเพื่อให้ได้คำตอบที่แม่นยำ ถามเฉพาะกรณีผู้เสียชีวิตที่อายุ < 1 ปี สำหรับเด็ก: ถ้าตอบ "ใช่" ให้ข้ามไปที่ Id10354 สำหรับทารกแรกเกิด: ถ้าตอบ "ใช่" ให้ข้ามไปที่ id10281</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The fontanelle is the soft spot toward the front of an infant's head, which may swell and bulge when there is a brain infection. Bulging means swollen, pushing outward, and tense when the infant is in a sitting position. Mothers usually notice and report this accurately if present. Probe thoroughly to obtain an accurate answer. Ask only for deceased infants aged < 1 year. For children: if the answer is "Yes", skip to Id10354. For neonates: if the answer is "Yes", skip to id10281.</span>`
- **Corrected Text:** `<span style="color:blue">กระหม่อม (ขม่อม) คือจุดอ่อนนุ่มทางด้านหน้าของศีรษะทารก ซึ่งอาจบวมและนูนขึ้นเมื่อสมองติดเชื้อ อาการนูนหมายถึงบวม ดันตัวออกมา และตึง เมื่อทารกอยู่ในท่านั่ง คุณแม่มักสังเกตเห็นและบอกได้อย่างถูกต้องหากมีอาการนี้ ให้ซักถามอย่างละเอียดเพื่อให้ได้คำตอบที่แม่นยำ ถามเฉพาะกรณีผู้เสียชีวิตที่อายุ < 1 ปี สำหรับเด็ก: ถ้าตอบ "ใช่" ให้ข้ามไปที่ Id10354 สำหรับทารกแรกเกิด: ถ้าตอบ "ใช่" ให้ข้ามไปที่ Id10281</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The fontanelle (anterior fontanelle / soft spot) is the soft spot at the front of an infant's head, which may swell and bulge up when the brain is infected. Bulging symptoms mean swollen, pushing outward, and tense when the infant is in a sitting position. Mothers often notice and can report accurately if this symptom is present. Probe thoroughly to get an accurate answer. Ask only in the case of the deceased whose age is < 1 year. For a child: if the answer is "Yes", skip to Id10354. For a neonate: if the answer is "Yes", skip to Id10281</span>`
- **Clinical / Verbal Autopsy Rationale:** ID code casing mismatch (copied WHO source typo): skip target uses lowercase `'id10281'` instead of `'Id10281'`. (BT note: Note lowercase 'id10281' in neonate skip target.)

### M234. `question / Id10278 / hint`
- **Item:** `question / Id10278 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Show photo if available.`
- **Previous Text:** `ให้แสดงรูปภาพหากมี`
- **Blind Back-Translation (Before):** `Show a photo if available`
- **Corrected Text:** `ถ้ามีรูปถ่าย ให้เอารูปให้ผู้ตอบดู`
- **Verified Back-Translation (After):** `If there is a photograph, show the photo to the respondent`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|hint, 2 variants): standardize to canonical Thai phrasing (`ถ้ามีรูปถ่าย ให้เอารูปให้ผู้ตอบดู`).

### M235. `question / Id10281 / hint`
- **Item:** `question / Id10281 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `ถามข้อนี้เฉพาะเมื่อเด็กมีอายุไม่ถึง 1 ปีตอนที่เสียชีวิต`
- **Blind Back-Translation (Before):** `Ask this item only when the child was aged under 1 year at the time of death`
- **Corrected Text:** `ให้ถามคำถามนี้เฉพาะเมื่อเด็กมีอายุไม่ถึง 1 ปีตอนเสียชีวิต`
- **Verified Back-Translation (After):** `Ask this question only when the child was under 1 year of age at the time of death`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (7x question|hint, 4 variants): standardize to canonical Thai phrasing (`ให้ถามคำถามนี้เฉพาะเมื่อเด็กมีอายุไม่ถึง 1 ปีตอนเสียชีวิต`).

### M236. `question / Id10282 / hint`
- **Item:** `question / Id10282 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `ถามข้อนี้เฉพาะเมื่อเด็กมีอายุไม่ถึง 1 ปีตอนที่เสียชีวิต`
- **Blind Back-Translation (Before):** `Ask this item only when the child was aged under 1 year at the time of death`
- **Corrected Text:** `ให้ถามคำถามนี้เฉพาะเมื่อเด็กมีอายุไม่ถึง 1 ปีตอนเสียชีวิต`
- **Verified Back-Translation (After):** `Ask this question only when the child was under 1 year of age at the time of death`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (7x question|hint, 4 variants): standardize to canonical Thai phrasing (`ให้ถามคำถามนี้เฉพาะเมื่อเด็กมีอายุไม่ถึง 1 ปีตอนเสียชีวิต`). (BT note: target_context has typo '(Id0282)'.)

### M237. `question / Id10282 / label`
- **Item:** `question / Id10282 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id0282) Did the baby become unresponsive or unconscious within 24 hours after birth?`
- **Previous Text:** `(Id0282) ทารกไม่ตอบสนองหรือหมดสติภายใน 24 ชั่วโมงหลังการเกิดหรือไม่`
- **Blind Back-Translation (Before):** `(Id0282) Was the infant unresponsive or unconscious within 24 hours after birth`
- **Corrected Text:** `(Id10282) ทารกไม่ตอบสนองหรือหมดสติภายใน 24 ชั่วโมงหลังการเกิดหรือไม่`
- **Verified Back-Translation (After):** `(Id10282) Was the infant unresponsive or unconscious within 24 hours after birth?`
- **Clinical / Verbal Autopsy Rationale:** ID code typo (copied WHO source typo): prefix says `'(Id0282)'` missing `'1'` instead of `'(Id10282)'`. (BT note: ID CODE DEFECT: Prefix says '(Id0282)' instead of '(Id10282)' (missing '1').)

### M238. `question / Id10283 / hint`
- **Item:** `question / Id10283 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `ควรถามคำถามนี้เฉพาะเมื่อเด็กมีอายุน้อยกว่า 1 ปีตอนที่เสียชีวิตเท่านั้น`
- **Blind Back-Translation (Before):** `Should ask this question only when the child was aged less than 1 year at the time of death`
- **Corrected Text:** `ให้ถามคำถามนี้เฉพาะเมื่อเด็กมีอายุไม่ถึง 1 ปีตอนเสียชีวิต`
- **Verified Back-Translation (After):** `Ask this question only when the child was under 1 year of age at the time of death`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (7x question|hint, 4 variants): standardize to canonical Thai phrasing (`ให้ถามคำถามนี้เฉพาะเมื่อเด็กมีอายุไม่ถึง 1 ปีตอนเสียชีวิต`).

### M239. `question / Id10286 / guidance_hint`
- **Item:** `question / Id10286 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Lethargy means lack of strength or activity, with dullness in eyes. This sign may not be easily recalled by the respondent. Need to explain carefully what is meant by lethargy or to demonstrate how a lethargic baby will look like. If the baby never had a period of normal activity –this should be "NO". </span>`
- **Previous Text:** `<span style="color:blue">ภาวะซึม (lethargy) หมายถึง อ่อนแรง ไม่ค่อยเคลื่อนไหว และตาดูเฉื่อยชาไม่สดใส ผู้ตอบแบบสอบถามอาจจำอาการนี้ได้ไม่ง่าย ต้องอธิบายให้ชัดเจนว่าซึมหมายถึงอะไร หรือทำท่าให้ดูว่าทารกที่ซึมจะมีลักษณะอย่างไร ถ้าทารกไม่เคยมีช่วงที่เคลื่อนไหวตามปกติเลย ให้ตอบว่า "ไม่ใช่" </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Lethargy (lethargy) means weak, moving very little, and dull/listless eyes. Respondents may not easily remember this sign; explain clearly what lethargic means or demonstrate what a lethargic infant looks like. If the infant never had a period of normal activity at all, answer "No". </span>`
- **Corrected Text:** `<span style="color:blue">ภาวะซึม หมายถึง อ่อนแรง ไม่ค่อยเคลื่อนไหว และตาดูเฉื่อยชาไม่สดใส ผู้ตอบแบบสอบถามอาจจำอาการนี้ได้ไม่ง่าย ต้องอธิบายให้ชัดเจนว่าซึมหมายถึงอะไร หรือทำท่าให้ดูว่าทารกที่ซึมจะมีลักษณะอย่างไร ถ้าทารกไม่เคยมีช่วงที่เคลื่อนไหวตามปกติเลย ให้ตอบว่า "ไม่ใช่" </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Lethargy means being weak, moving very little, and having dull, lifeless-looking eyes. The respondent may not easily remember this symptom; it is necessary to explain clearly what lethargy means or demonstrate what a lethargic infant looks like. If the infant never had any period of moving normally at all, answer "No" </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `lethargy` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical English '(lethargy)'.)

### M240. `question / Id10304_a / label`
- **Item:** `question / Id10304_a / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10304_a)  Did she faint when she had the sharp abdominal pain?`
- **Previous Text:** `(Id10304_a)  เธอเป็นลมหมดสติตอนที่ปวดท้องแปลบอย่างรุนแรงหรือไม่?`
- **Blind Back-Translation (Before):** `(Id10304_a)  Did she faint/lose consciousness when having the severe sharp/stabbing abdominal pain?`
- **Corrected Text:** `(Id10304_a) เธอเป็นลมหมดสติตอนที่ปวดท้องแปลบอย่างรุนแรงหรือไม่?`
- **Verified Back-Translation (After):** `(Id10304_a) Did she faint/lose consciousness when having severe sharp abdominal pain?`
- **Clinical / Verbal Autopsy Rationale:** Double space after leading `(Id######)` code tag; normalize to a single space. (BT note: Double space after '(Id10304_a)'.)

### M241. `question / Id10308 / guidance_hint`
- **Item:** `question / Id10308 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is targeted to identify deaths that occurred after 6 weeks but within 1 year of the delivery or termination of the pregnancy. The cut-off of 1 year is considered to be the outer bound for the definition of late maternal deaths. If the response is "YES", skip to Id10309. If "NO/DK/Ref", go to Id10310. </span>`
- **Previous Text:** `<span style="color:blue">คำถามนี้ใช้เพื่อหาการเสียชีวิตที่เกิดขึ้นหลังจาก 6 สัปดาห์ แต่ยังอยู่ภายใน 1 ปีหลังการคลอดหรือการสิ้นสุดการตั้งครรภ์ ระยะ 1 ปีถือเป็นขอบเขตสูงสุดของการนับว่าเป็นการเสียชีวิตของมารดาในช่วงหลัง (late maternal death) ถ้าตอบ "ใช่" ให้ข้ามไปที่ข้อ Id10309 ถ้าตอบ "ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ" ให้ไปที่ข้อ Id10310 </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question identifies deaths occurring after 6 weeks yet still within 1 year after delivery or end of pregnancy. The 1-year period is the upper limit for classification as a late maternal death (late maternal death). If the answer is "Yes", skip to item Id10309. If the answer is "No/Don't know/Refused to answer", go to item Id10310. </span>`
- **Corrected Text:** `<span style="color:blue">คำถามนี้ใช้เพื่อหาการเสียชีวิตที่เกิดขึ้นหลังจาก 6 สัปดาห์ แต่ยังอยู่ภายใน 1 ปีหลังการคลอดหรือการสิ้นสุดการตั้งครรภ์ ระยะ 1 ปีถือเป็นขอบเขตสูงสุดของการนับว่าเป็นการเสียชีวิตของมารดาในช่วงหลัง ถ้าตอบ "ใช่" ให้ข้ามไปที่ข้อ Id10309 ถ้าตอบ "ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ" ให้ไปที่ข้อ Id10310 </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is used to identify deaths occurring after 6 weeks, but still within 1 year after delivery or end of pregnancy. The 1-year period is considered the upper limit for counting as a late maternal death. If the answer is "Yes", skip to item Id10309. If the answer is "No/Don't know/Refuse to answer", go to item Id10310 </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `late, maternal, death` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical English '(late maternal death)'.)

### M242. `question / Id10309 / guidance_hint`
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
<span style="color:blue">คำถามนี้ใช้บันทึกระยะเวลาการตั้งครรภ์จริงเป็นจำนวนเดือน ณ ตอนเกิดการเสียชีวิต ให้เขียนจำนวนเดือนเต็มที่ตั้งครรภ์มาแล้ว เช่น 7.5 เดือน ให้เขียนเป็น 7 เดือน คำตอบที่ใช้ได้คือตั้งแต่ 0 ถึง 11 ถ้าคำตอบมากกว่า 11 เดือน ให้ถามยืนยันคำตอบอีกครั้งแล้วกรอก “11” ถ้าผู้ตอบแบบสอบถามจำระยะเวลาได้ไม่แน่ชัด ให้ช่วยถามนำและบันทึกตามที่สำคัญทางการแพทย์ ถ้าตั้งครรภ์มาเป็นเวลา:</span>
<span style="color:blue">● น้อยกว่า 6 เดือน – ผู้สัมภาษณ์กรอก 5 เดือน;</span>
<span style="color:blue">● หรือมากกว่า 6 เดือน – ผู้สัมภาษณ์กรอก 7 เดือน</span>
<span style="color:blue">ถ้าไม่ทราบ ให้กรอก “99” ถ้าปฏิเสธที่จะตอบ ให้กรอก “88”</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This question records the actual duration of pregnancy in months at the time of death. Write the completed months of pregnancy—for example, write 7.5 months as 7 months. Valid answers are from 0 to 11; if the answer is more than 11 months, ask to confirm the answer again and enter “11”. If the respondent cannot clearly recall the duration, prompt and record according to clinical significance. If pregnant for:</span>
<span style="color:blue">● Less than 6 months – interviewer enters 5 months;</span>
<span style="color:blue">● Or more than 6 months – interviewer enters 7 months</span>
<span style="color:blue">If unknown, enter “99”; if refused to answer, enter “88”.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">คำถามนี้ใช้บันทึกระยะเวลาการตั้งครรภ์จริงเป็นจำนวนเดือน ณ ตอนเกิดการเสียชีวิต ให้เขียนจำนวนเดือนเต็มที่ตั้งครรภ์มาแล้ว เช่น 7.5 เดือน ให้เขียนเป็น 7 เดือน คำตอบที่ใช้ได้คือตั้งแต่ 0 ถึง 11 ถ้าคำตอบมากกว่า 11 เดือน ให้ถามยืนยันคำตอบอีกครั้งแล้วกรอก “11” ถ้าผู้ตอบแบบสอบถามจำระยะเวลาได้ไม่แน่ชัด ให้ช่วยถามนำและบันทึกตามที่สำคัญทางการแพทย์ ถ้าตั้งครรภ์มาเป็นเวลา:</span>
<span style="color:blue">● น้อยกว่า 6 เดือน – ผู้สัมภาษณ์กรอก 5 เดือน;</span>
<span style="color:blue">● หรืออย่างน้อย 6 เดือน – ผู้สัมภาษณ์กรอก 7 เดือน</span>
<span style="color:blue">ถ้าไม่ทราบ ให้กรอก “99” ถ้าปฏิเสธที่จะตอบ ให้กรอก “88”</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question is used to record the actual duration of pregnancy in months at the time death occurred. Write the number of completed months of pregnancy; for example, 7.5 months should be written as 7 months. Valid answers are from 0 to 11. If the answer is more than 11 months, ask to confirm the answer again and then enter “11”. If the respondent cannot remember the duration with certainty, help by asking a leading question and record according to what is medically important. If pregnant for:</span>
<span style="color:blue">● less than 6 months – interviewer enters 5 months;</span>
<span style="color:blue">● or at least 6 months – interviewer enters 7 months</span>
<span style="color:blue">If unknown, enter “99”. If refused to answer, enter “88”</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Pregnancy duration boundary gap: contrasts `'น้อยกว่า 6 เดือน'` (<6 months) vs `'มากกว่า 6 เดือน'` (>6 months), leaving exact 6 months orphaned; align upper branch to `'อย่างน้อย 6 เดือน'` (>=6 months). (BT note: Second bullet says 'มากกว่า 6 เดือน' ('more than 6 months').)

### M243. `question / Id10309 / hint`
- **Item:** `question / Id10309 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was she pregnant for less than 6 months (interviewer to enter 5 months) or for more than 6 months (interviewer to enter 7 months)?.  For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: เธอตั้งครรภ์น้อยกว่า 6 เดือน (ผู้สัมภาษณ์กรอก 5 เดือน) หรือมากกว่า 6 เดือน (ผู้สัมภาษณ์กรอก 7 เดือน)? ถ้าไม่ทราบ ให้กรอก "99" ถ้าปฏิเสธที่จะตอบ ให้กรอก "88"`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, probe: Was she pregnant less than 6 months (interviewer enters 5 months) or more than 6 months (interviewer enters 7 months)? If don't know, enter "99". If refusing to answer, enter "88".`
- **Corrected Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: เธอตั้งครรภ์น้อยกว่า 6 เดือน (ผู้สัมภาษณ์กรอก 5 เดือน) หรืออย่างน้อย 6 เดือน (ผู้สัมภาษณ์กรอก 7 เดือน)? ถ้าไม่ทราบ ให้กรอก "99" ถ้าปฏิเสธที่จะตอบ ให้กรอก "88"`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask a leading question: was she pregnant for less than 6 months (interviewer enters 5 months) or at least 6 months (interviewer enters 7 months)? If unknown, enter "99". If refused to answer, enter "88"`
- **Clinical / Verbal Autopsy Rationale:** Pregnancy duration boundary gap: contrasts `'น้อยกว่า 6 เดือน'` (<6 months) vs `'มากกว่า 6 เดือน'` (>6 months), leaving exact 6 months orphaned; align upper branch to `'อย่างน้อย 6 เดือน'` (>=6 months). (BT note: Literally 'น้อยกว่า 6 เดือน' (<6) vs 'มากกว่า 6 เดือน' (>6), omitting exact 6 months.)

### M244. `question / Id10324 / hint`
- **Item:** `question / Id10324 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The last 3 months of pregnancy refers to the 7th-9th months of a full term pregnancy.`
- **Previous Text:** `3 เดือนสุดท้ายของการตั้งครรภ์ หมายถึงเดือนที่ 7-9 ของการตั้งครรภ์ครบกำหนด`
- **Blind Back-Translation (Before):** `The last 3 months of pregnancy means months 7-9 of a full-term pregnancy`
- **Corrected Text:** `3 เดือนสุดท้ายของการตั้งครรภ์ หมายถึงเดือนที่ 7 ถึงเดือนที่ 9 ของการตั้งครรภ์ที่ครบกำหนด`
- **Verified Back-Translation (After):** `The last 3 months of pregnancy means the 7th month to the 9th month of a full-term pregnancy`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (3x question|hint, 2 variants): standardize to canonical Thai phrasing (`3 เดือนสุดท้ายของการตั้งครรภ์ หมายถึงเดือนที่ 7 ถึงเดือนที่ 9 ของการตั้งครรภ์ที่...`).

### M245. `question / Id10329_b / guidance_hint`
- **Item:** `question / Id10329_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Some bleeding is normal immediately (up to 1–2 hours) after the abortion or spontaneous abortion (miscarriage). However, excessive bleeding (above around 300ml or an excessive changing of pads/clothing used) leading to death within 1–2 days of abortion/miscarriage is usually distinctly remembered and reported as such by family respondents. In such cases, even if the death was at home, the excessive bleeding would be reported by an attending midwife, and would have led to an attempt to seek health care, which would also be recalled. Use these probes to confirm excessive bleeding. </span>`
- **Previous Text:** `<span style="color:blue">เลือดออกบ้างเป็นเรื่องปกติทันทีหลังการแท้งหรือการแท้งเองโดยไม่ตั้งใจ (แท้งเองโดยไม่ตั้งใจ) (นานสูงสุด 1–2 ชั่วโมง) แต่ถ้าเลือดออกมากผิดปกติ (เกินประมาณ 300 มล. หรือเปลี่ยนผ้าอนามัย/ผ้าที่รองบ่อยมากผิดปกติ) จนทำให้เสียชีวิตภายใน 1–2 วันหลังการแท้งหรือแท้งเองโดยไม่ตั้งใจ ญาติที่เป็นผู้ตอบแบบสอบถามมักจำได้ชัดเจนและเล่าเช่นนั้น ในกรณีแบบนี้ แม้จะเสียชีวิตที่บ้าน ผดุงครรภ์หรือหมอตำแยที่ดูแลอยู่ก็จะบอกว่าเลือดออกมาก และมักมีการพาไปหาหมอหรือสถานพยาบาล ซึ่งญาติก็จะจำได้เช่นกัน ให้ใช้คำถามเพิ่มเติมเหล่านี้เพื่อยืนยันว่าเลือดออกมากจริง </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Some bleeding is normal immediately after an abortion or spontaneous miscarriage (spontaneous miscarriage) (up to 1–2 hours), whereas excessive bleeding (exceeding about 300 ml, or changing sanitary pads/cloths unusually frequently) leading to death within 1–2 days after abortion or miscarriage is usually clearly remembered and reported by relative respondents. Even if death occurred at home, the attending midwife or traditional birth attendant will report heavy bleeding, and care at a clinic or hospital is often sought, which relatives also remember. Use these probing questions to confirm truly heavy bleeding. </span>`
- **Corrected Text:** `<span style="color:blue">เลือดออกบ้างเป็นเรื่องปกติทันทีหลังการแท้งหรือการแท้งเองโดยไม่ตั้งใจ (นานสูงสุด 1–2 ชั่วโมง) แต่ถ้าเลือดออกมากผิดปกติ (เกินประมาณ 300 มล. หรือเปลี่ยนผ้าอนามัย/ผ้าที่รองบ่อยมากผิดปกติ) จนทำให้เสียชีวิตภายใน 1–2 วันหลังการแท้งหรือแท้งเองโดยไม่ตั้งใจ ญาติที่เป็นผู้ตอบแบบสอบถามมักจำได้ชัดเจนและเล่าเช่นนั้น ในกรณีแบบนี้ แม้จะเสียชีวิตที่บ้าน ผดุงครรภ์หรือหมอตำแยที่ดูแลอยู่ก็จะบอกว่าเลือดออกมาก และมักมีการพาไปหาหมอหรือสถานพยาบาล ซึ่งญาติก็จะจำได้เช่นกัน ให้ใช้คำถามเพิ่มเติมเหล่านี้เพื่อยืนยันว่าเลือดออกมากจริง </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Some bleeding is normal immediately after an abortion or spontaneous miscarriage (lasting up to 1–2 hours). However, if there is abnormally heavy bleeding (more than about 300 ml or changing sanitary pads/cloth pads abnormally frequently) leading to death within 1–2 days after an abortion or spontaneous miscarriage, relatives who are respondents usually remember clearly and report it as such. In such a case, even if death occurred at home, the midwife or traditional birth attendant who was caring for her would also say there was heavy bleeding, and she would often be taken to a doctor or health facility, which relatives would also remember. Use these additional questions to confirm that the bleeding was truly heavy </span>`
- **Clinical / Verbal Autopsy Rationale:** Duplicate tautological parenthetical gloss: `'การแท้งเองโดยไม่ตั้งใจ (แท้งเองโดยไม่ตั้งใจ)'` repeats the exact phrase inside parentheses. (BT note: Redundant parenthetical '(แท้งเองโดยไม่ตั้งใจ)' right after 'การแท้งเองโดยไม่ตั้งใจ'.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M246. `question / Id10332 / guidance_hint`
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
<span style="color:blue">ระยะเวลาตั้งแต่เริ่มเจ็บท้องคลอดจนถึงการคลอดทารกเป็นตัวบ่งชี้สำคัญที่ช่วยบอกสาเหตุการเสียชีวิตที่เป็นไปได้ ในการตั้งครรภ์ครั้งแรก มักใช้เวลาประมาณ 6–12 ชั่วโมง (เฉลี่ย 8 ชั่วโมง) และในการตั้งครรภ์ครั้งต่อ ๆ มาจะสั้นกว่านั้น การเจ็บท้องคลอดที่ยาวนานเกิน 12 ชั่วโมงญาติมักจะจำได้ คำตอบอาจบอกเป็นหน่วยอื่นได้ แต่ให้กรอกเป็นชั่วโมง น้อยกว่า 60 นาที = 0 ชั่วโมง 1 วัน = 24 ชั่วโมง กรอก "99" หากไม่ทราบ กรอก "88" หากปฏิเสธที่จะตอบ คำตอบที่ใช้ได้คือค่าระหว่าง 0 ถึง 99 หากคำตอบมากกว่า 98 ชั่วโมง ให้ยืนยันคำตอบแล้วกรอก “98” หากคำตอบคือ 88 ชั่วโมงพอดี ให้กรอก “87” แทน เพื่อไม่ให้ระบบบันทึกเป็นปฏิเสธที่จะตอบโดยอัตโนมัติ หากผู้ตอบแบบสอบถามจำระยะเวลาที่แน่นอนไม่ได้ ให้ช่วยถามนำและบันทึกตามที่สำคัญทางการแพทย์ หากเจ็บท้องคลอดนาน:</span>
<span style="color:blue">● น้อยกว่า 24 ชั่วโมง - ผู้สัมภาษณ์กรอก 23 ชั่วโมง </span>
<span style="color:blue">● มากกว่า 24 ชั่วโมง – ผู้สัมภาษณ์กรอก 25 ชั่วโมง</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The duration from onset of labor pains until delivery of the baby is a key indicator pointing to possible causes of death. In a first pregnancy, labor usually takes about 6–12 hours (average 8 hours), and in subsequent pregnancies it is shorter; prolonged labor exceeding 12 hours is usually remembered by relatives. Answers may be stated in other units, but enter them in hours: less than 60 minutes = 0 hours; 1 day = 24 hours. Enter "99" if unknown, "88" if refused to answer. Valid answers are values between 0 and 99; if more than 98 hours, confirm the answer and enter “98”. If the answer is exactly 88 hours, enter “87” instead so the system does not automatically record it as refused to answer. If the respondent cannot recall the exact duration, prompt and record according to clinical significance. If labor lasted:</span>
<span style="color:blue">● Less than 24 hours - interviewer enters 23 hours </span>
<span style="color:blue">● More than 24 hours – interviewer enters 25 hours</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ระยะเวลาตั้งแต่เริ่มเจ็บท้องคลอดจนถึงการคลอดทารกเป็นตัวบ่งชี้สำคัญที่ช่วยบอกสาเหตุการเสียชีวิตที่เป็นไปได้ ในการตั้งครรภ์ครั้งแรก มักใช้เวลาประมาณ 6–12 ชั่วโมง (เฉลี่ย 8 ชั่วโมง) และในการตั้งครรภ์ครั้งต่อ ๆ มาจะสั้นกว่านั้น การเจ็บท้องคลอดที่ยาวนานเกิน 12 ชั่วโมงญาติมักจะจำได้ คำตอบอาจบอกเป็นหน่วยอื่นได้ แต่ให้กรอกเป็นชั่วโมง น้อยกว่า 60 นาที = 0 ชั่วโมง 1 วัน = 24 ชั่วโมง กรอก "99" หากไม่ทราบ กรอก "88" หากปฏิเสธที่จะตอบ คำตอบที่ใช้ได้คือค่าระหว่าง 0 ถึง 99 หากคำตอบมากกว่า 98 ชั่วโมง ให้ยืนยันคำตอบแล้วกรอก “98” หากคำตอบคือ 88 ชั่วโมงพอดี ให้กรอก “87” แทน เพื่อไม่ให้ระบบบันทึกเป็นปฏิเสธที่จะตอบโดยอัตโนมัติ หากผู้ตอบแบบสอบถามจำระยะเวลาที่แน่นอนไม่ได้ ให้ช่วยถามนำและบันทึกตามที่สำคัญทางการแพทย์ หากเจ็บท้องคลอดนาน:</span>
<span style="color:blue">● น้อยกว่า 24 ชั่วโมง - ผู้สัมภาษณ์กรอก 23 ชั่วโมง </span>
<span style="color:blue">● อย่างน้อย 24 ชั่วโมง – ผู้สัมภาษณ์กรอก 25 ชั่วโมง</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The duration from the onset of labour pains until the delivery of the infant is an important indicator that helps identify possible causes of death. In a first pregnancy, it usually takes about 6–12 hours (average 8 hours), and in subsequent pregnancies it is shorter. Labour pains lasting more than 12 hours are usually remembered by relatives. The answer may be given in other units, but enter it in hours. Less than 60 minutes = 0 hours. 1 day = 24 hours. Enter "99" if unknown. Enter "88" if refused to answer. Valid answers are values between 0 and 99. If the answer is more than 98 hours, confirm the answer and enter “98”. If the answer is exactly 88 hours, enter “87” instead so that the system does not automatically record it as refused to answer. If the respondent cannot remember the exact duration, help by asking a leading question and record according to what is medically important. If labour pains lasted:</span>
<span style="color:blue">● less than 24 hours - interviewer enters 23 hours </span>
<span style="color:blue">● at least 24 hours – interviewer enters 25 hours</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Labour duration boundary gap: contrasts `'น้อยกว่า 24 ชั่วโมง'` (<24h) vs `'มากกว่า 24 ชั่วโมง'` (>24h), leaving exact 24 hours orphaned; align upper branch to `'อย่างน้อย 24 ชั่วโมง'` (>=24h).

### M247. `question / Id10332 / hint`
- **Item:** `question / Id10332 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was she in labour for less than 24 hours (interviewer to enter 23 hours), or for more than 24 hours (interviewer to enter 25 hours). Less than 60 minutes = 0 hours. 1 day=24 hours. Enter "99" for "don't know." Enter "88" for "refuse."`
- **Previous Text:** `หากผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า เธอเจ็บท้องคลอดนานน้อยกว่า 24 ชั่วโมง (ผู้สัมภาษณ์กรอก 23 ชั่วโมง) หรือนานกว่า 24 ชั่วโมง (ผู้สัมภาษณ์กรอก 25 ชั่วโมง) น้อยกว่า 60 นาที = 0 ชั่วโมง 1 วัน = 24 ชั่วโมง กรอก "99" หากไม่ทราบ กรอก "88" หากปฏิเสธที่จะตอบ`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, probe: Was she in labor pains for less than 24 hours (interviewer enters 23 hours) or longer than 24 hours (interviewer enters 25 hours). Less than 60 minutes = 0 hours. 1 day = 24 hours. Enter "99" if don't know. Enter "88" if refusing to answer.`
- **Corrected Text:** `หากผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า เธอเจ็บท้องคลอดนานน้อยกว่า 24 ชั่วโมง (ผู้สัมภาษณ์กรอก 23 ชั่วโมง) หรืออย่างน้อย 24 ชั่วโมง (ผู้สัมภาษณ์กรอก 25 ชั่วโมง) น้อยกว่า 60 นาที = 0 ชั่วโมง 1 วัน = 24 ชั่วโมง กรอก "99" หากไม่ทราบ กรอก "88" หากปฏิเสธที่จะตอบ`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask a leading question whether she had labour pains for less than 24 hours (interviewer enters 23 hours) or at least 24 hours (interviewer enters 25 hours). Less than 60 minutes = 0 hours. 1 day = 24 hours. Enter "99" if unknown. Enter "88" if refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Labour duration boundary gap: contrasts `'น้อยกว่า 24 ชั่วโมง'` (<24h) vs `'มากกว่า 24 ชั่วโมง'` (>24h), leaving exact 24 hours orphaned; align upper branch to `'อย่างน้อย 24 ชั่วโมง'` (>=24h). (BT note: Literally 'น้อยกว่า 24 ชั่วโมง' (<24) vs 'นานกว่า 24 ชั่วโมง' (>24), omitting exact 24 hours.)

### M248. `question / Id10334 / guidance_hint`
- **Item:** `question / Id10334 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This question is specifically targeted to identify if the death was associated with an abortion. The word “spontaneous” implies that the abortion occurred naturally (by itself); and the word “induced” means that the abortion was specifically caused by some external action. Miscarriage is broadly defined for the purpose of this interview as a natural, spontaneous failure of pregnancy, usually in the first or second trimester. Spontaneous abortion may overlap somewhat with miscarriage but usually captures later second trimester abortions. Most resource-limited countries use a 28 week cut-off for determination of stillbirth. This means that those that died before 28 weeks in utero are intrauterine fetal deaths, and when expelled are abortions. An induced abortion refers to an intervention used to terminate the pregnancy. Where necessary, clarify the terms miscarriage and abortion. A “YES” response to this question means that a foetus or baby was lost or removed or delivered (vaginally or by C-section) within 6 weeks before she died. If "NO/DK/Ref", then skip to question Id10337. </span>`
- **Previous Text:** `<span style="color:blue">คำถามนี้มีเป้าหมายเพื่อดูว่าการเสียชีวิตเกี่ยวข้องกับการแท้งหรือไม่ คำว่า “เกิดขึ้นเอง” (spontaneous) หมายถึงการแท้งที่เกิดขึ้นตามธรรมชาติ (เกิดขึ้นเอง) ส่วนคำว่า “ถูกทำให้เกิด” (induced) หมายถึงการแท้งที่เกิดจากการกระทำจากภายนอกโดยเฉพาะ สำหรับการสัมภาษณ์นี้ แท้งเองโดยไม่ตั้งใจ (miscarriage) หมายถึงการตั้งครรภ์ที่ล้มเหลวเองตามธรรมชาติ มักเกิดในช่วงไตรมาสแรกหรือไตรมาสที่สอง การแท้งเองอาจซ้อนทับกับการแท้งเองโดยไม่ตั้งใจอยู่บ้าง แต่มักหมายถึงการแท้งในช่วงปลายไตรมาสที่สอง ประเทศที่มีทรัพยากรจำกัดส่วนใหญ่ใช้เกณฑ์อายุครรภ์ 28 สัปดาห์ในการตัดสินว่าเป็นคลอดตาย (ตายคลอด) ซึ่งหมายความว่า ทารกที่ตายในครรภ์ก่อน 28 สัปดาห์ถือเป็นทารกตายในครรภ์ และเมื่อออกมาแล้วถือเป็นการแท้ง การแท้งที่ถูกทำให้เกิดหมายถึงการใช้วิธีใดวิธีหนึ่งเพื่อยุติการตั้งครรภ์ หากจำเป็น ให้อธิบายคำว่าแท้งเองโดยไม่ตั้งใจและการแท้งให้ผู้ตอบเข้าใจ คำตอบ “ใช่” ของคำถามนี้หมายความว่า มีการสูญเสียทารกในครรภ์หรือทารก หรือมีการนำออก หรือคลอดออกมา (ทางช่องคลอดหรือผ่าคลอด) ภายใน 6 สัปดาห์ก่อนที่เธอจะเสียชีวิต ถ้าตอบ “ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ” ให้ข้ามไปที่คำถาม Id10337 </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question aims to determine whether death was related to an abortion/miscarriage. “Spontaneous” (spontaneous) means an abortion occurring naturally (on its own), whereas “induced” (induced) means an abortion resulting from a specific external action. For this interview, spontaneous miscarriage (miscarriage) refers to a pregnancy failing naturally, usually in the first or second trimester; spontaneous abortion overlaps somewhat with miscarriage, though it often refers to pregnancy loss late in the second trimester. Most resource-limited countries use a 28-week gestational threshold to define stillbirth, meaning a fetus dying in utero before 28 weeks is an intrauterine fetal death and once expelled is considered an abortion. Induced abortion means using any method to terminate a pregnancy. If necessary, explain miscarriage and abortion to the respondent. A “Yes” answer here means loss, removal, or delivery (vaginal or cesarean) of a fetus or baby occurred within 6 weeks before she died. If the answer is “No/Don't know/Refused to answer”, skip to question Id10337. </span>`
- **Corrected Text:** `<span style="color:blue">คำถามนี้มีเป้าหมายเพื่อดูว่าการเสียชีวิตเกี่ยวข้องกับการแท้งหรือไม่ คำว่า “เกิดขึ้นเอง” หมายถึงการแท้งที่เกิดขึ้นตามธรรมชาติ (เกิดขึ้นเอง) ส่วนคำว่า “ถูกทำให้เกิด” หมายถึงการแท้งที่เกิดจากการกระทำจากภายนอกโดยเฉพาะ สำหรับการสัมภาษณ์นี้ แท้งเองโดยไม่ตั้งใจ หมายถึงการตั้งครรภ์ที่ล้มเหลวเองตามธรรมชาติ มักเกิดในช่วงไตรมาสแรกหรือไตรมาสที่สอง การแท้งเองอาจซ้อนทับกับการแท้งเองโดยไม่ตั้งใจอยู่บ้าง แต่มักหมายถึงการแท้งในช่วงปลายไตรมาสที่สอง ประเทศที่มีทรัพยากรจำกัดส่วนใหญ่ใช้เกณฑ์อายุครรภ์ 28 สัปดาห์ในการตัดสินว่าเป็นคลอดตาย (ตายคลอด) ซึ่งหมายความว่า ทารกที่ตายในครรภ์ก่อน 28 สัปดาห์ถือเป็นทารกตายในครรภ์ และเมื่อออกมาแล้วถือเป็นการแท้ง การแท้งที่ถูกทำให้เกิดหมายถึงการใช้วิธีใดวิธีหนึ่งเพื่อยุติการตั้งครรภ์ หากจำเป็น ให้อธิบายคำว่าแท้งเองโดยไม่ตั้งใจและการแท้งให้ผู้ตอบเข้าใจ คำตอบ “ใช่” ของคำถามนี้หมายความว่า มีการสูญเสียทารกในครรภ์หรือทารก หรือมีการนำออก หรือคลอดออกมา (ทางช่องคลอดหรือผ่าคลอด) ภายใน 6 สัปดาห์ก่อนที่เธอจะเสียชีวิต ถ้าตอบ “ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ” ให้ข้ามไปที่คำถาม Id10337 </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question aims to see whether the death was related to an abortion/miscarriage. The word “spontaneous” (occurring on its own) means a miscarriage/abortion that happens naturally (on its own), while the word “induced” (caused to happen) means an abortion specifically caused by an external action. For this interview, spontaneous unintended miscarriage means a pregnancy that fails naturally on its own, usually occurring during the first or second trimester. Spontaneous abortion may overlap somewhat with spontaneous unintended miscarriage, but usually refers to an abortion/miscarriage in the late second trimester. Most resource-limited countries use a gestational age threshold of 28 weeks to determine stillbirth (born dead), which means that a fetus dying in the womb before 28 weeks is considered a dead fetus, and once expelled is considered an abortion/miscarriage. Induced abortion means using any method to terminate a pregnancy. If necessary, explain the terms spontaneous unintended miscarriage and abortion so the respondent understands. A “Yes” answer to this question means that there was loss of a fetus or infant, or removal, or delivery (vaginally or by caesarean section) within 6 weeks before she died. If the answer is “No/Don't know/Refuse to answer”, skip to question Id10337 </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `spontaneous, induced, miscarriage` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical English '(spontaneous)', '(induced)', and '(miscarriage)'.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M249. `question / Id10382 / guidance_hint`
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
<span style="color:blue">ระยะเวลาเจ็บท้องคลอดมีความสำคัญต่อสุขภาพของทารกแรกเกิดและของแม่ ให้ถามและบันทึกระยะเวลาเจ็บท้องคลอดทั้งหมดเป็นจำนวนชั่วโมง นับตั้งแต่เริ่มปวดท้องจนถึงรกออก คำตอบส่วนใหญ่น่าจะเป็นการประมาณ ไม่ใช่ตัวเลขที่แน่นอน ถ้าน้อยกว่า 1 ชั่วโมง ให้ใส่ "0" ชั่วโมง คำตอบที่ใช้ได้คือตั้งแต่ 0 ถึง 99 ถ้าตอบว่านานเกิน 98 ชั่วโมง ให้ยืนยันคำตอบอีกครั้งแล้วใส่ "98" ถ้าผู้ตอบแบบสอบถามจำระยะเวลาที่แน่นอนไม่ได้ ให้ช่วยถามนำและบันทึกตามข้อมูลที่สำคัญทางการแพทย์: ถ้าการเจ็บท้องคลอดและการคลอดใช้เวลา:</span>
<span style="color:blue">● น้อยกว่า 24 ชั่วโมง - ผู้สัมภาษณ์ใส่ 23 ชั่วโมง;</span>
<span style="color:blue">● มากกว่า 24 ชั่วโมง – ผู้สัมภาษณ์ใส่ 25 ชั่วโมง</span>
<span style="color:blue">ถ้าไม่ทราบ ให้ใส่ "99" ถ้าปฏิเสธที่จะตอบ ให้ใส่ "88" ถ้าระยะเวลาที่ได้คือ 88 ชั่วโมงพอดี ให้ใส่ "87" เพื่อไม่ให้ระบบบันทึกเป็นปฏิเสธที่จะตอบ </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Duration of labor is important for both neonatal and maternal health. Ask and record the total duration of labor in hours, from the onset of labor pains until delivery of the placenta. Most answers will likely be estimates rather than exact numbers. If less than 1 hour, enter "0" hours. Valid answers are 0 to 99; if reported as more than 98 hours, confirm the answer again and enter "98". If the respondent cannot recall the exact duration, prompt and record according to clinical significance: if labor and delivery took:</span>
<span style="color:blue">● Less than 24 hours - interviewer enters 23 hours;</span>
<span style="color:blue">● More than 24 hours – interviewer enters 25 hours</span>
<span style="color:blue">If unknown, enter "99"; if refused to answer, enter "88". If the duration obtained is exactly 88 hours, enter "87" so the system does not record it as refused to answer. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ระยะเวลาเจ็บท้องคลอดมีความสำคัญต่อสุขภาพของทารกแรกเกิดและของแม่ ให้ถามและบันทึกระยะเวลาเจ็บท้องคลอดทั้งหมดเป็นจำนวนชั่วโมง นับตั้งแต่เริ่มปวดท้องจนถึงรกออก คำตอบส่วนใหญ่น่าจะเป็นการประมาณ ไม่ใช่ตัวเลขที่แน่นอน ถ้าน้อยกว่า 1 ชั่วโมง ให้ใส่ "0" ชั่วโมง คำตอบที่ใช้ได้คือตั้งแต่ 0 ถึง 99 ถ้าตอบว่านานเกิน 98 ชั่วโมง ให้ยืนยันคำตอบอีกครั้งแล้วใส่ "98" ถ้าผู้ตอบแบบสอบถามจำระยะเวลาที่แน่นอนไม่ได้ ให้ช่วยถามนำและบันทึกตามข้อมูลที่สำคัญทางการแพทย์: ถ้าการเจ็บท้องคลอดและการคลอดใช้เวลา:</span>
<span style="color:blue">● น้อยกว่า 24 ชั่วโมง - ผู้สัมภาษณ์ใส่ 23 ชั่วโมง;</span>
<span style="color:blue">● อย่างน้อย 24 ชั่วโมง – ผู้สัมภาษณ์ใส่ 25 ชั่วโมง</span>
<span style="color:blue">ถ้าไม่ทราบ ให้ใส่ "99" ถ้าปฏิเสธที่จะตอบ ให้ใส่ "88" ถ้าระยะเวลาที่ได้คือ 88 ชั่วโมงพอดี ให้ใส่ "87" เพื่อไม่ให้ระบบบันทึกเป็นปฏิเสธที่จะตอบ </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The duration of labour pains is important for the health of the newborn and of the mother. Ask and record the total duration of labour pains in hours, counting from the start of abdominal pain until the placenta comes out. Most answers are likely to be estimates, not exact numbers. If less than 1 hour, enter "0" hours. Valid answers are from 0 to 99. If the answer is longer than 98 hours, confirm the answer again and enter "98". If the respondent cannot remember the exact duration, help by asking a leading question and record according to medically important information: if the labour pains and delivery took:</span>
<span style="color:blue">● less than 24 hours - interviewer enters 23 hours;</span>
<span style="color:blue">● at least 24 hours – interviewer enters 25 hours</span>
<span style="color:blue">If unknown, enter "99". If refused to answer, enter "88". If the obtained duration is exactly 88 hours, enter "87" so that the system does not record it as refused to answer </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Labour duration boundary gap: contrasts `'น้อยกว่า 24 ชั่วโมง'` (<24h) vs `'มากกว่า 24 ชั่วโมง'` (>24h), leaving exact 24 hours orphaned; align upper branch to `'อย่างน้อย 24 ชั่วโมง'` (>=24h).

### M250. `question / Id10382 / hint`
- **Item:** `question / Id10382 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the labour last for less than 24 hours (interviewer to enter 23 hours), or for more than 24 hours (interviewer to enter 25 hours)? If less than one hour enter 0. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: เจ็บท้องคลอดนานน้อยกว่า 24 ชั่วโมง (ผู้สัมภาษณ์ใส่ 23 ชั่วโมง) หรือนานกว่า 24 ชั่วโมง (ผู้สัมภาษณ์ใส่ 25 ชั่วโมง)? ถ้าน้อยกว่าหนึ่งชั่วโมง ให้ใส่ 0 ถ้าไม่ทราบ ให้ใส่ "99" ถ้าปฏิเสธที่จะตอบ ให้ใส่ "88"`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, probe: Did labor pains last less than 24 hours (interviewer enters 23 hours) or longer than 24 hours (interviewer enters 25 hours)? If less than one hour, enter 0. If don't know, enter "99". If refusing to answer, enter "88".`
- **Corrected Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: เจ็บท้องคลอดนานน้อยกว่า 24 ชั่วโมง (ผู้สัมภาษณ์ใส่ 23 ชั่วโมง) หรืออย่างน้อย 24 ชั่วโมง (ผู้สัมภาษณ์ใส่ 25 ชั่วโมง)? ถ้าน้อยกว่าหนึ่งชั่วโมง ให้ใส่ 0 ถ้าไม่ทราบ ให้ใส่ "99" ถ้าปฏิเสธที่จะตอบ ให้ใส่ "88"`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask a leading question: did labour pains last less than 24 hours (interviewer enters 23 hours) or at least 24 hours (interviewer enters 25 hours)? If less than one hour, enter 0. If unknown, enter "99". If refused to answer, enter "88"`
- **Clinical / Verbal Autopsy Rationale:** Labour duration boundary gap: contrasts `'น้อยกว่า 24 ชั่วโมง'` (<24h) vs `'มากกว่า 24 ชั่วโมง'` (>24h), leaving exact 24 hours orphaned; align upper branch to `'อย่างน้อย 24 ชั่วโมง'` (>=24h). (BT note: Literally 'น้อยกว่า 24 ชั่วโมง' (<24) vs 'นานกว่า 24 ชั่วโมง' (>24), omitting exact 24 hours.)

### M251. `question / Id10393 / label`
- **Item:** `question / Id10393 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10393) Did you/the baby's mother receive tetanus toxoid (TT) vaccine?`
- **Previous Text:** `(Id10393) คุณ/แม่ของทารกเคยได้รับวัคซีนป้องกันบาดทะยัก (TT) หรือไม่?`
- **Blind Back-Translation (Before):** `(Id10393) Did you/the infant's mother ever receive tetanus vaccine (TT)?`
- **Corrected Text:** `(Id10393) คุณ/แม่ของทารกเคยได้รับวัคซีนป้องกันบาดทะยัก (ทีที) หรือไม่?`
- **Verified Back-Translation (After):** `(Id10393) Did you/the infant's mother ever receive tetanus toxoid vaccine (TT)?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `TT` inside Thai-script string; localize/transliterate into Thai script. (BT note: Parenthetical raw Latin '(TT)' retained.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M252. `question / Id10399 / guidance_hint`
- **Item:** `question / Id10399 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Convulsions are rapid twitching or jerking movements of parts of the limbs or sometimes entire limbs, that usually lasts for few minutes and stops when the person becomes unconscious. The common term for convulsions is fits, and there is often a local term for such movements. In some instances, high blood pressure during pregnancy can lead to such fits, particularly in the last 3 months. In the absence of proper antenatal care, such convulsions may be the only major sign of underlying high blood pressure in pregnant women, with its known risks to the neonate as described above. Convulsions may also only occur during labour or delivery, which is a serious and dramatic event, and would be readily recalled. Clarify the meaning of the term convulsions, the period of interest (last 3 months) and record the response.</span>`
- **Previous Text:** `<span style="color:blue">ชัก คืออาการที่แขนขาบางส่วนหรือทั้งแขนทั้งขากระตุกหรือเกร็งสั่นอย่างรวดเร็ว มักเป็นอยู่ไม่กี่นาที และหยุดไปเมื่อคนนั้นหมดสติ คำที่คนทั่วไปใช้เรียกอาการชักคือ "ลมชัก" และในท้องถิ่นมักมีคำเรียกอาการแบบนี้อยู่แล้ว ในบางกรณี ความดันเลือดสูงระหว่างการตั้งครรภ์อาจทำให้เกิดอาการชักแบบนี้ได้ โดยเฉพาะในช่วง 3 เดือนสุดท้าย ถ้าไม่ได้ฝากครรภ์และดูแลอย่างถูกต้อง อาการชักอาจเป็นสัญญาณสำคัญอย่างเดียวที่บอกว่าหญิงตั้งครรภ์มีความดันเลือดสูงอยู่ ซึ่งมีความเสี่ยงต่อทารกแรกเกิดตามที่อธิบายไว้ข้างต้น อาการชักอาจเกิดขึ้นเฉพาะตอนเจ็บท้องคลอดหรือระหว่างการคลอดก็ได้ ซึ่งเป็นเหตุการณ์ที่รุนแรงและน่าตกใจ จึงมักจำได้ง่าย ให้อธิบายความหมายของคำว่าชัก และช่วงเวลาที่ถาม (3 เดือนสุดท้าย) ให้ชัดเจน แล้วบันทึกคำตอบ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Convulsions are rapid jerking or stiff shaking of parts of limbs or all arms and legs, usually lasting a few minutes and stopping when the person loses consciousness. The common lay term for convulsions is "epilepsy/seizure", and local terms usually exist for this condition. In some cases, high blood pressure during pregnancy can cause such convulsions, especially in the last 3 months. Without proper antenatal care, convulsions may be the only prominent sign indicating that the pregnant woman had high blood pressure, carrying risks to the newborn as explained above. Convulsions may also occur solely during labor or delivery; because this is a dramatic and alarming event, it is usually easily remembered. Explain clearly the meaning of convulsions and the time period asked about (last 3 months), and record the answer.</span>`
- **Corrected Text:** `<span style="color:blue">ชัก คืออาการที่แขนขาบางส่วนหรือทั้งแขนทั้งขากระตุกหรือเกร็งสั่นอย่างรวดเร็ว มักเป็นอยู่ไม่กี่นาที และหยุดไปเมื่อคนนั้นหมดสติ และในท้องถิ่นมักมีคำเรียกอาการแบบนี้อยู่แล้ว ในบางกรณี ความดันเลือดสูงระหว่างการตั้งครรภ์อาจทำให้เกิดอาการชักแบบนี้ได้ โดยเฉพาะในช่วง 3 เดือนสุดท้าย ถ้าไม่ได้ฝากครรภ์และดูแลอย่างถูกต้อง อาการชักอาจเป็นสัญญาณสำคัญอย่างเดียวที่บอกว่าหญิงตั้งครรภ์มีความดันเลือดสูงอยู่ ซึ่งมีความเสี่ยงต่อทารกแรกเกิดตามที่อธิบายไว้ข้างต้น อาการชักอาจเกิดขึ้นเฉพาะตอนเจ็บท้องคลอดหรือระหว่างการคลอดก็ได้ ซึ่งเป็นเหตุการณ์ที่รุนแรงและน่าตกใจ จึงมักจำได้ง่าย ให้อธิบายความหมายของคำว่าชัก และช่วงเวลาที่ถาม (3 เดือนสุดท้าย) ให้ชัดเจน แล้วบันทึกคำตอบ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Convulsions/seizures are symptoms where part of the limbs or both arms and legs jerk or stiffen and shake rapidly, usually lasting a few minutes and stopping when the person loses consciousness, and locally there is often a term for such symptoms. In some cases, high blood pressure during pregnancy can cause convulsions like this, especially during the last 3 months if antenatal care and proper management were not received. Convulsions may be the only important sign indicating that the pregnant woman has high blood pressure, which poses a risk to the newborn as described above. Convulsions may occur only during labour pains or during delivery, which is a severe and alarming event and is therefore usually easy to remember. Explain the meaning of the word convulsions and the time period asked about (the last 3 months) clearly, then record the answer</span>`
- **Clinical / Verbal Autopsy Rationale:** Conflates acute eclampsia convulsions with chronic epilepsy (`'ลมชัก'`): states `'คำที่คนทั่วไปใช้เรียกอาการชักคือ "ลมชัก"'`, whereas `Id10323|guidance_hint` properly distinguishes `'ชัก'` from `'โรคลมชัก'`; remove `'"ลมชัก"'`. [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M253. `question / Id10413 / guidance_hint`
- **Item:** `question / Id10413 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The term “smoke” is used in this question to specifically capture kinds of tobacco that are smoked. Smoking tobacco is related to lung cancer, oral cancer, and chronic asthma, among others. This question does not aim to capture use or consumption of chewing tobacco. The series inquires about smoking tobacco about any period during life (i.e. not only the current status before death). If the response is "NO/DK/Ref", skip to Id10414.</span>`
- **Previous Text:** `<span style="color:blue">คำว่า “สูบ” ในคำถามนี้ใช้เพื่อหมายถึงยาสูบ (บุหรี่) ชนิดที่ใช้สูบเท่านั้น การสูบยาสูบ (บุหรี่) เกี่ยวข้องกับมะเร็งปอด มะเร็งในช่องปาก และโรคหืดเรื้อรัง เป็นต้น คำถามนี้ไม่ได้ต้องการถามเรื่องการเคี้ยวยาสูบ ชุดคำถามนี้ถามเรื่องการสูบยาสูบ (บุหรี่) ในช่วงใดก็ได้ของชีวิต (คือไม่ใช่เฉพาะช่วงก่อนการเสียชีวิต) หากคำตอบคือ “ไม่/ไม่ทราบ/ปฏิเสธที่จะตอบ” ให้ข้ามไปที่ Id10414</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The word “smoke” in this question refers solely to smoked forms of tobacco (cigarettes). Smoking tobacco (cigarettes) is associated with lung cancer, oral cancer, chronic asthma, etc. This question is not asking about chewing tobacco. This set of questions asks about smoking tobacco (cigarettes) at any time in life (not just prior to death). If the answer is “No/Don't know/Refused to answer”, skip to Id10414.</span>`
- **Corrected Text:** `<span style="color:blue">คำว่า “สูบ” ในคำถามนี้ใช้เพื่อหมายถึงยาสูบ (บุหรี่) ชนิดที่ใช้สูบเท่านั้น การสูบยาสูบ (บุหรี่) เกี่ยวข้องกับมะเร็งปอด มะเร็งในช่องปาก และโรคหืดเรื้อรัง เป็นต้น คำถามนี้ไม่ได้ต้องการถามเรื่องการเคี้ยวยาสูบ ชุดคำถามนี้ถามเรื่องการสูบยาสูบ (บุหรี่) ในช่วงใดก็ได้ของชีวิต (คือไม่ใช่เฉพาะช่วงก่อนการเสียชีวิต) หากคำตอบคือ “ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ” ให้ข้ามไปที่ Id10414</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The word “smoke” in this question is used to refer only to smoked tobacco (cigarettes). Smoking tobacco (cigarettes) is associated with lung cancer, oral cancer, and chronic asthma, etc. This question is not intended to ask about chewing tobacco. This set of questions asks about smoking tobacco (cigarettes) at any time in life (that is, not only in the period before death). If the answer is “No/Don't know/Refuse to answer”, skip to Id10414</span>`
- **Clinical / Verbal Autopsy Rationale:** Skip-clause option mismatch: quotes `'“ไม่”'` instead of exact `YES_NO_DK_REF/no` choice `'“ไม่ใช่”'`.

### M254. `question / Id10413 / hint`
- **Item:** `question / Id10413 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `To clarify, the series inquires about tobacco consumption about any period during life (i.e. not only the current status before death).`
- **Previous Text:** `เพื่อให้ชัดเจน ชุดคำถามนี้ถามเรื่องการใช้ยาสูบ (บุหรี่) ในช่วงใดก็ได้ของชีวิต (คือไม่ใช่เฉพาะช่วงก่อนการเสียชีวิต)`
- **Blind Back-Translation (Before):** `To be clear, this set of questions asks about tobacco (cigarette) use at any period in life (that is, not only the period before death)`
- **Corrected Text:** `เพื่อความชัดเจน ชุดคำถามนี้ถามถึงการใช้ยาสูบ (ทั้งแบบสูบ แบบเคี้ยว หรือยานัตถุ์) ในช่วงใดก็ได้ตลอดชีวิต (ไม่ใช่ถามเฉพาะช่วงก่อนการเสียชีวิต)`
- **Verified Back-Translation (After):** `For clarity, this set of questions asks about tobacco use (whether smoked, chewed, or snuff) at any time throughout life (not asking only about the period before death)`
- **Clinical / Verbal Autopsy Rationale:** Consistency / living-checklist sweep.

### M255. `question / Id10413_a / hint`
- **Item:** `question / Id10413_a / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `[ If deceased smoked for less than 1 month, enter 1 month as duration for the VA interview. ]`
- **Previous Text:** `[ หากผู้เสียชีวิตสูบไม่ถึง 1 เดือน ให้ใส่ระยะเวลาเป็น 1 เดือนสำหรับการสัมภาษณ์ VA (การสัมภาษณ์เพื่อหาสาเหตุการเสียชีวิต) ]`
- **Blind Back-Translation (Before):** `[ If the deceased smoked under 1 month, enter the duration as 1 month for the VA interview (interview to find cause of death) ]`
- **Corrected Text:** `[ หากผู้เสียชีวิตสูบไม่ถึง 1 เดือน ให้ใส่ระยะเวลาที่สูบเป็น 1 เดือนสำหรับการสัมภาษณ์หาสาเหตุการเสียชีวิต ]`
- **Verified Back-Translation (After):** `[ If the deceased smoked for less than 1 month, enter the duration of smoking as 1 month for the verbal autopsy interview ]`
- **Clinical / Verbal Autopsy Rationale:** Ambiguous duration referent + raw Latin `'VA'`: `'ใส่ 1 เดือนเป็นระยะเวลาในการสัมภาษณ์ VA'` reads as duration of the VA interview rather than duration of smoking (`'เป็นระยะเวลาที่สูบยาสูบสำหรับการสัมภาษณ์'`). Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script.

### M256. `question / Id10414 / constraint_message`
- **Item:** `question / Id10414 / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `ไม่สามารถเลือกบุหรี่หรือกล้องยาสูบ แล้วตอบ “ไม่” ในคำถาม “ผู้เสียชีวิตเคยสูบยาสูบ (บุหรี่) หรือไม่” ได้ กรุณากลับไปแก้ไขคำตอบ`
- **Blind Back-Translation (Before):** `Cannot select cigarette or tobacco pipe and then answer “No” in the question “Did the deceased ever smoke tobacco (cigarettes)?” Please go back and edit the answer`
- **Corrected Text:** `ไม่สามารถเลือก "บุหรี่มวน" หรือ "กล้องยาสูบ (ไปป์)" และตอบ "ไม่ใช่" ในคำถาม "ผู้เสียชีวิตเคยสูบยาสูบ (บุหรี่) หรือไม่" ได้ กรุณากลับไปแก้ไขการเลือก`
- **Verified Back-Translation (After):** `Cannot select "rolled cigarettes" or "tobacco pipe (pipe)" and answer "No" in the question "Did the deceased ever smoke tobacco (cigarettes)?" Please go back and correct the selection`
- **Clinical / Verbal Autopsy Rationale:** Quoted question/choice mismatch + Rule #33 divergence: quotes `'"ไม่"'` instead of exact `YES_NO_DK_REF/no` option `'"ไม่ใช่"'`, quotes `'(บุหรี่)'` gloss inconsistent with `Id10413|label`, and diverges across variants (`บุหรี่` + curly quotes vs `บุหรี่มวน` + straight quotes). (BT note: Uses curly quotes and 'บุหรี่' (vs 'บุหรี่มวน' in Id10414_a/b).)

### M257. `question / Id10414 / guidance_hint`
- **Item:** `question / Id10414 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The question aims to capture consumption of smokeless tobacco products in the form of chewing and/or sniffing. If the response is "NO/DK/Ref", skip to Id10418.</span>`
- **Previous Text:** `<span style="color:blue">คำถามนี้ต้องการทราบว่าผู้เสียชีวิตเคยใช้ยาสูบ (บุหรี่) แบบไม่มีควัน คือเคี้ยวและ/หรือสูดดมทางจมูกหรือไม่ ถ้าคำตอบคือ "ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ" ให้ข้ามไปที่ Id10418</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question seeks to know whether the deceased ever used smokeless tobacco (cigarettes)—that is, chewed and/or sniffed through the nose. If the answer is "No/Don't know/Refused to answer", skip to Id10418.</span>`
- **Corrected Text:** `<span style="color:blue">คำถามนี้ต้องการทราบว่าผู้เสียชีวิตเคยใช้ยาสูบแบบไม่มีควัน (เช่น ยาเส้น ยาฉุน หรือยานัตถุ์) โดยการเคี้ยวและ/หรือสูดทางจมูกหรือไม่ ถ้าคำตอบคือ "ไม่ใช่/ไม่ทราบ/ปฏิเสธที่จะตอบ" ให้ข้ามไปที่ Id10418</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question wants to know whether the deceased ever used smokeless tobacco (such as shredded tobacco, strong chewing tobacco, or snuff) by chewing and/or sniffing through the nose. If the answer is "No/Don't know/Refuse to answer", skip to Id10418</span>`
- **Clinical / Verbal Autopsy Rationale:** Smokeless vs smoking tobacco conflation: glosses smokeless chewing/snuff tobacco (`ยาสูบ`) with `'(บุหรี่)'` ('cigarettes', e.g., `'เคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่)'`) and uses `'สูดดม'` ('inhale'), risking confusion with smoked cigarettes (`Id10413`). Use smokeless Thai terms (`'ยาเส้น/ยาฉุน/ยานัตถุ์'`, `'เคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก'`) without `'(บุหรี่)'`. (BT note: WARNING: Glosses 'ยาสูบ' as '(บุหรี่)' ('(cigarettes)') even for smokeless/chewed/snuffed tobacco ('ยาสูบ (บุหรี่) แบบไม่มีควัน')! Chewing/sniffing cigarettes is clinically confusing.)

### M258. `question / Id10414 / hint`
- **Item:** `question / Id10414 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `To clarify, the series inquires about tobacco consumption about any period during life (i.e. not only the current status before death).`
- **Previous Text:** `เพื่อความชัดเจน ชุดคำถามนี้ถามถึงการใช้ยาสูบ (บุหรี่) ในช่วงใดก็ได้ตลอดชีวิต (ไม่ใช่ถามเฉพาะช่วงก่อนการเสียชีวิต)`
- **Blind Back-Translation (Before):** `For clarity, this set of questions asks about tobacco (cigarette) use at any period throughout life (not asking only about the period before death)`
- **Corrected Text:** `เพื่อความชัดเจน ชุดคำถามนี้ถามถึงการใช้ยาสูบ (ทั้งแบบสูบ แบบเคี้ยว หรือยานัตถุ์) ในช่วงใดก็ได้ตลอดชีวิต (ไม่ใช่ถามเฉพาะช่วงก่อนการเสียชีวิต)`
- **Verified Back-Translation (After):** `For clarity, this set of questions asks about tobacco use (whether smoked, chewed, or snuff) at any time throughout life (not asking only about the period before death)`
- **Clinical / Verbal Autopsy Rationale:** Smokeless vs smoking tobacco conflation: glosses smokeless chewing/snuff tobacco (`ยาสูบ`) with `'(บุหรี่)'` ('cigarettes', e.g., `'เคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่)'`) and uses `'สูดดม'` ('inhale'), risking confusion with smoked cigarettes (`Id10413`). Use smokeless Thai terms (`'ยาเส้น/ยาฉุน/ยานัตถุ์'`, `'เคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก'`) without `'(บุหรี่)'`. (BT note: Glosses tobacco as '(บุหรี่)' (cigarette).)

### M259. `question / Id10414 / label`
- **Item:** `question / Id10414 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10414) Did s/he ever chew and/or sniff tobacco?`
- **Previous Text:** `(Id10414) ผู้เสียชีวิตเคยเคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่) หรือไม่`
- **Blind Back-Translation (Before):** `(Id10414) Did the deceased person ever chew and/or sniff/inhale tobacco (cigarettes)`
- **Corrected Text:** `(Id10414) ผู้เสียชีวิตเคยเคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก (ยาสูบไร้ควัน เช่น ยาเส้น ยาฉุน ยานัตถุ์) หรือไม่`
- **Verified Back-Translation (After):** `(Id10414) Did the deceased ever chew and/or sniff snuff through the nose (smokeless tobacco such as shredded tobacco, strong chewing tobacco, snuff)?`
- **Clinical / Verbal Autopsy Rationale:** Smokeless vs smoking tobacco conflation: glosses smokeless chewing/snuff tobacco (`ยาสูบ`) with `'(บุหรี่)'` ('cigarettes', e.g., `'เคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่)'`) and uses `'สูดดม'` ('inhale'), risking confusion with smoked cigarettes (`Id10413`). Use smokeless Thai terms (`'ยาเส้น/ยาฉุน/ยานัตถุ์'`, `'เคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก'`) without `'(บุหรี่)'`. (BT note: SMOKELESS vs SMOKING DEFECT: Glosses 'ยาสูบ' with '(บุหรี่)' ('cigarettes') on a chewing/snuffing smokeless-tobacco question (should be ยาเส้น/ยาฉุน/ยานัตถุ์, NOT บุหรี่)!) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M260. `question / Id10414_a / constraint_message`
- **Item:** `question / Id10414_a / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `ไม่สามารถเลือกบุหรี่มวนหรือกล้องยาสูบ แล้วตอบ "ไม่" ในคำถาม "ผู้เสียชีวิตเคยสูบยาสูบ (บุหรี่) หรือไม่" ได้ กรุณากลับไปแก้ไขคำตอบ`
- **Blind Back-Translation (Before):** `Cannot select rolled cigarette or tobacco pipe and then answer "No" in the question "Did the deceased ever smoke tobacco (cigarettes)?" Please go back and edit the answer`
- **Corrected Text:** `ไม่สามารถเลือก "บุหรี่มวน" หรือ "กล้องยาสูบ (ไปป์)" และตอบ "ไม่ใช่" ในคำถาม "ผู้เสียชีวิตเคยสูบยาสูบ (บุหรี่) หรือไม่" ได้ กรุณากลับไปแก้ไขการเลือก`
- **Verified Back-Translation (After):** `Cannot select "rolled cigarettes" or "tobacco pipe (pipe)" and answer "No" in the question "Did the deceased ever smoke tobacco (cigarettes)?" Please go back and correct the selection`
- **Clinical / Verbal Autopsy Rationale:** Quoted question/choice mismatch + Rule #33 divergence: quotes `'"ไม่"'` instead of exact `YES_NO_DK_REF/no` option `'"ไม่ใช่"'`, quotes `'(บุหรี่)'` gloss inconsistent with `Id10413|label`, and diverges across variants (`บุหรี่` + curly quotes vs `บุหรี่มวน` + straight quotes). (BT note: Uses straight quotes and 'บุหรี่มวน'.)

### M261. `question / Id10414_a / guidance_hint`
- **Item:** `question / Id10414_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Enter the duration for which the deceased chewed and/or sniffed tobacco in number of months or years. If the deceased chewed and/or sniffed tobacco for less than 1 month, enter 1 month as duration.</span>`
- **Previous Text:** `<span style="color:blue">ให้ใส่ระยะเวลาที่ผู้เสียชีวิตเคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่) เป็นจำนวนเดือนหรือจำนวนปี ถ้าผู้เสียชีวิตเคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่) น้อยกว่า 1 เดือน ให้ใส่ระยะเวลาเป็น 1 เดือน</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the duration the deceased chewed and/or sniffed tobacco (cigarettes) in months or years. If the deceased chewed and/or sniffed tobacco (cigarettes) for less than 1 month, enter the duration as 1 month.</span>`
- **Corrected Text:** `<span style="color:blue">ให้ใส่ระยะเวลาที่ผู้เสียชีวิตเคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก (ยาสูบไร้ควัน) เป็นจำนวนเดือนหรือจำนวนปี ถ้าผู้เสียชีวิตเคี้ยวและ/หรือสูดยานัตถุ์ทางจมูกน้อยกว่า 1 เดือน ให้ใส่ระยะเวลาเป็น 1 เดือน</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the duration that the deceased chewed and/or sniffed snuff through the nose (smokeless tobacco) in months or years. If the deceased chewed and/or sniffed snuff through the nose for less than 1 month, enter the duration as 1 month</span>`
- **Clinical / Verbal Autopsy Rationale:** Smokeless vs smoking tobacco conflation: glosses smokeless chewing/snuff tobacco (`ยาสูบ`) with `'(บุหรี่)'` ('cigarettes', e.g., `'เคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่)'`) and uses `'สูดดม'` ('inhale'), risking confusion with smoked cigarettes (`Id10413`). Use smokeless Thai terms (`'ยาเส้น/ยาฉุน/ยานัตถุ์'`, `'เคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก'`) without `'(บุหรี่)'`. (BT note: WARNING: Glosses smokeless tobacco 'ยาสูบ' as '(บุหรี่)' ('(cigarettes)') in 'เคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่)'!)

### M262. `question / Id10414_a / label`
- **Item:** `question / Id10414_a / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10414_a) For how long did s/he chew and/or sniff  tobacco?`
- **Previous Text:** `(Id10414_a) ผู้เสียชีวิตเคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่) มานานเท่าไร`
- **Blind Back-Translation (Before):** `(Id10414_a) For how long did the deceased person chew and/or sniff/inhale tobacco (cigarettes)`
- **Corrected Text:** `(Id10414_a) ผู้เสียชีวิตเคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก (ยาสูบไร้ควัน) มานานเท่าไร`
- **Verified Back-Translation (After):** `(Id10414_a) How long had the deceased been chewing and/or sniffing snuff through the nose (smokeless tobacco)?`
- **Clinical / Verbal Autopsy Rationale:** Smokeless vs smoking tobacco conflation: glosses smokeless chewing/snuff tobacco (`ยาสูบ`) with `'(บุหรี่)'` ('cigarettes', e.g., `'เคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่)'`) and uses `'สูดดม'` ('inhale'), risking confusion with smoked cigarettes (`Id10413`). Use smokeless Thai terms (`'ยาเส้น/ยาฉุน/ยานัตถุ์'`, `'เคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก'`) without `'(บุหรี่)'`. (BT note: SMOKELESS vs SMOKING DEFECT: Glosses chewing/snuffing tobacco with '(บุหรี่)' ('cigarettes')!) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M263. `question / Id10414_b / constraint_message`
- **Item:** `question / Id10414_b / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `ไม่สามารถเลือกบุหรี่มวนหรือกล้องยาสูบ แล้วตอบ "ไม่" ในคำถาม "ผู้เสียชีวิตเคยสูบยาสูบ (บุหรี่) หรือไม่" ได้ กรุณากลับไปแก้ไขคำตอบ`
- **Blind Back-Translation (Before):** `Cannot select rolled cigarette or tobacco pipe and then answer "No" in the question "Did the deceased ever smoke tobacco (cigarettes)?" Please go back and edit the answer`
- **Corrected Text:** `ไม่สามารถเลือก "บุหรี่มวน" หรือ "กล้องยาสูบ (ไปป์)" และตอบ "ไม่ใช่" ในคำถาม "ผู้เสียชีวิตเคยสูบยาสูบ (บุหรี่) หรือไม่" ได้ กรุณากลับไปแก้ไขการเลือก`
- **Verified Back-Translation (After):** `Cannot select "rolled cigarettes" or "tobacco pipe (pipe)" and answer "No" in the question "Did the deceased ever smoke tobacco (cigarettes)?" Please go back and correct the selection`
- **Clinical / Verbal Autopsy Rationale:** Quoted question/choice mismatch + Rule #33 divergence: quotes `'"ไม่"'` instead of exact `YES_NO_DK_REF/no` option `'"ไม่ใช่"'`, quotes `'(บุหรี่)'` gloss inconsistent with `Id10413|label`, and diverges across variants (`บุหรี่` + curly quotes vs `บุหรี่มวน` + straight quotes). (BT note: Uses straight quotes and 'บุหรี่มวน'.)

### M264. `question / Id10414_b / guidance_hint`
- **Item:** `question / Id10414_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The question intends to know if there was ever a period in the life of the deceased when (s)he was chewing and/or sniffing tobacco daily (i.e. at least 1 time per day) – even if it was not continuous or if the deceased was not chewing and/or sniffing in the period leading to death.</span>`
- **Previous Text:** `<span style="color:blue">คำถามนี้ต้องการทราบว่า เคยมีช่วงใดในชีวิตของผู้เสียชีวิตที่เคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่) ทุกวัน (คืออย่างน้อยวันละ 1 ครั้ง) หรือไม่ แม้ว่าจะไม่ได้ทำต่อเนื่อง หรือแม้ว่าผู้เสียชีวิตจะไม่ได้เคี้ยวและ/หรือสูดดมในช่วงก่อนการเสียชีวิตก็ตาม</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question seeks to know whether there was ever any period in the deceased's life when they chewed and/or sniffed tobacco (cigarettes) every day (i.e., at least once a day), even if not continuously or even if the deceased did not chew and/or sniff during the period before death.</span>`
- **Corrected Text:** `<span style="color:blue">คำถามนี้ต้องการทราบว่า เคยมีช่วงใดในชีวิตของผู้เสียชีวิตที่เคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก (ยาสูบไร้ควัน) ทุกวัน (คืออย่างน้อยวันละ 1 ครั้ง) หรือไม่ แม้ว่าจะไม่ได้ทำต่อเนื่อง หรือแม้ว่าผู้เสียชีวิตจะไม่ได้เคี้ยวและ/หรือสูดยานัตถุ์ในช่วงก่อนการเสียชีวิตก็ตาม</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question wants to know whether there was ever any period in the deceased's life when they chewed and/or sniffed snuff through the nose (smokeless tobacco) every day (that is, at least once a day), even if it was not done continuously, or even if the deceased did not chew and/or sniff snuff in the period before death</span>`
- **Clinical / Verbal Autopsy Rationale:** Smokeless vs smoking tobacco conflation: glosses smokeless chewing/snuff tobacco (`ยาสูบ`) with `'(บุหรี่)'` ('cigarettes', e.g., `'เคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่)'`) and uses `'สูดดม'` ('inhale'), risking confusion with smoked cigarettes (`Id10413`). Use smokeless Thai terms (`'ยาเส้น/ยาฉุน/ยานัตถุ์'`, `'เคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก'`) without `'(บุหรี่)'`. (BT note: WARNING: Glosses smokeless tobacco 'ยาสูบ' as '(บุหรี่)' ('(cigarettes)') in 'เคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่)'!)

### M265. `question / Id10414_b / hint`
- **Item:** `question / Id10414_b / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The question intends to know if there was ever a period in the life of the deceased when (s)he was chewing and/or sniffing tobacco daily - even if it was not continuous or if the deceased was not chewing and/or sniffing in the period leading to death.`
- **Previous Text:** `คำถามนี้ต้องการทราบว่า เคยมีช่วงใดในชีวิตของผู้เสียชีวิตที่เคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่) ทุกวัน แม้ว่าจะไม่ได้ทำต่อเนื่อง หรือแม้ว่าผู้เสียชีวิตจะไม่ได้เคี้ยวและ/หรือสูดดมในช่วงก่อนการเสียชีวิตก็ตาม`
- **Blind Back-Translation (Before):** `This question wants to know whether there was ever any period in the deceased's life when chewing and/or inhaling/sniffing tobacco (cigarettes) every day, even if not done continuously, or even if the deceased did not chew and/or inhale/sniff during the period before death`
- **Corrected Text:** `คำถามนี้ต้องการทราบว่า เคยมีช่วงใดในชีวิตของผู้เสียชีวิตที่เคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก (ยาสูบไร้ควัน) ทุกวัน แม้ว่าจะไม่ได้ทำต่อเนื่อง หรือแม้ว่าผู้เสียชีวิตจะไม่ได้เคี้ยวและ/หรือสูดยานัตถุ์ในช่วงก่อนการเสียชีวิตก็ตาม`
- **Verified Back-Translation (After):** `This question wants to know whether there was ever any period in the deceased's life when they chewed and/or sniffed snuff through the nose (smokeless tobacco) every day, even if it was not done continuously, or even if the deceased did not chew and/or sniff snuff in the period before death`
- **Clinical / Verbal Autopsy Rationale:** Smokeless vs smoking tobacco conflation: glosses smokeless chewing/snuff tobacco (`ยาสูบ`) with `'(บุหรี่)'` ('cigarettes', e.g., `'เคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่)'`) and uses `'สูดดม'` ('inhale'), risking confusion with smoked cigarettes (`Id10413`). Use smokeless Thai terms (`'ยาเส้น/ยาฉุน/ยานัตถุ์'`, `'เคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก'`) without `'(บุหรี่)'`. (BT note: Uses 'สูดดม' (inhale) + '(บุหรี่)' (cigarettes).)

### M266. `question / Id10414_b / label`
- **Item:** `question / Id10414_b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10414_b) Did s/he ever chew and/or sniff tobacco daily?`
- **Previous Text:** `(Id10414_b) ผู้เสียชีวิตเคยเคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่) ทุกวันหรือไม่`
- **Blind Back-Translation (Before):** `(Id10414_b) Did the deceased person ever chew and/or sniff/inhale tobacco (cigarettes) every day`
- **Corrected Text:** `(Id10414_b) ผู้เสียชีวิตเคยเคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก (ยาสูบไร้ควัน) ทุกวันหรือไม่`
- **Verified Back-Translation (After):** `(Id10414_b) Did the deceased ever chew and/or sniff snuff through the nose (smokeless tobacco) every day?`
- **Clinical / Verbal Autopsy Rationale:** Smokeless vs smoking tobacco conflation: glosses smokeless chewing/snuff tobacco (`ยาสูบ`) with `'(บุหรี่)'` ('cigarettes', e.g., `'เคี้ยวและ/หรือสูดดมยาสูบ (บุหรี่)'`) and uses `'สูดดม'` ('inhale'), risking confusion with smoked cigarettes (`Id10413`). Use smokeless Thai terms (`'ยาเส้น/ยาฉุน/ยานัตถุ์'`, `'เคี้ยวและ/หรือสูดยานัตถุ์ทางจมูก'`) without `'(บุหรี่)'`. (BT note: SMOKELESS vs SMOKING DEFECT: Glosses chewing/snuffing tobacco with '(บุหรี่)' ('cigarettes')!) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M267. `question / Id10418 / guidance_hint`
- **Item:** `question / Id10418 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question refers to formal health treatment, and not traditional medicines, home remedies or non-professional treatment. If the response to this question is “NO”, then you will skip to Id10435. NOTE: These questions should be answered according to whether the patient received the treatment OR needed the treatment, as recommended by a health professional. </span>`
- **Previous Text:** `<span style="color:blue">คำถามนี้หมายถึงการรักษาทางการแพทย์แบบเป็นทางการ ไม่รวมยาแผนโบราณ ยาพื้นบ้าน การรักษาเองที่บ้าน หรือการรักษาจากผู้ที่ไม่ใช่บุคลากรทางการแพทย์ ถ้าคำตอบของคำถามนี้คือ “ไม่” ให้ข้ามไปที่ Id10435 หมายเหตุ: ให้ตอบตามว่าผู้ป่วยได้รับการรักษา หรือจำเป็นต้องได้รับการรักษา ตามที่บุคลากรทางการแพทย์แนะนำ </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question refers to formal medical treatment, excluding traditional medicine, folk remedies, home remedies, or treatment from non-medical personnel. If the answer to this question is “No”, skip to Id10435. Note: Answer based on whether the patient received treatment, or needed treatment as recommended by medical personnel. </span>`
- **Corrected Text:** `<span style="color:blue">คำถามนี้หมายถึงการรักษาทางการแพทย์แบบเป็นทางการ ไม่รวมยาแผนโบราณ ยาพื้นบ้าน การรักษาเองที่บ้าน หรือการรักษาจากผู้ที่ไม่ใช่บุคลากรทางการแพทย์ ถ้าคำตอบของคำถามนี้คือ “ไม่ใช่” ให้ข้ามไปที่ Id10435 หมายเหตุ: ให้ตอบตามว่าผู้ป่วยได้รับการรักษา หรือจำเป็นต้องได้รับการรักษา ตามที่บุคลากรทางการแพทย์แนะนำ </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question refers to formal medical treatment, excluding traditional medicine, folk medicine, home self-treatment, or treatment from non-medical personnel. If the answer to this question is “No”, skip to Id10435. Note: answer according to whether the patient received treatment, or needed to receive treatment, as recommended by healthcare personnel </span>`
- **Clinical / Verbal Autopsy Rationale:** Skip-clause option mismatch: quotes `'“ไม่”'` instead of exact `YES_NO_DK_REF/no` choice `'“ไม่ใช่”'`.

### M268. `question / Id10419 / guidance_hint`
- **Item:** `question / Id10419 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Oral rehydration salts are supplied as a packet of powder which is to be dissolved in water and given to individuals suffering from diarrhoea, particularly children. This is an effective remedy which is known to prevent death. This question only refers to packets supplied by health professionals, and not home-made solutions. This question is directed to assess the availability and access to health services.</span>`
- **Previous Text:** `<span style="color:blue">เกลือแร่โออาร์เอส (ORS) เป็นผงบรรจุซอง ใช้ละลายน้ำให้ผู้ที่ท้องเสีย (อุจจาระร่วง) ดื่ม โดยเฉพาะเด็ก เป็นวิธีที่ได้ผลดีและช่วยป้องกันการเสียชีวิตได้ คำถามนี้หมายถึงซองเกลือแร่ที่ได้จากบุคลากรสาธารณสุขเท่านั้น ไม่รวมน้ำเกลือแร่ที่ทำเองที่บ้าน คำถามนี้ใช้ประเมินว่ามีบริการสุขภาพและเข้าถึงบริการได้หรือไม่</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">ORS electrolyte powder (ORS) is a packeted powder dissolved in water to drink for people with diarrhea, especially children; it is effective and helps prevent death. This question refers solely to electrolyte packets obtained from public health personnel, excluding homemade electrolyte solutions. This question assesses availability of and access to health services.</span>`
- **Corrected Text:** `<span style="color:blue">เกลือแร่โออาร์เอส เป็นผงบรรจุซอง ใช้ละลายน้ำให้ผู้ที่ท้องเสีย (อุจจาระร่วง) ดื่ม โดยเฉพาะเด็ก เป็นวิธีที่ได้ผลดีและช่วยป้องกันการเสียชีวิตได้ คำถามนี้หมายถึงซองเกลือแร่ที่ได้จากบุคลากรสาธารณสุขเท่านั้น ไม่รวมน้ำเกลือแร่ที่ทำเองที่บ้าน คำถามนี้ใช้ประเมินว่ามีบริการสุขภาพและเข้าถึงบริการได้หรือไม่</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">ORS oral rehydration salts are powder in packets, dissolved in water for people with diarrhoea (watery stool) to drink, especially children; it is an effective method and helps prevent death. This question refers only to oral rehydration salt packets obtained from public health personnel, excluding homemade oral rehydration solution. This question is used to assess whether health services exist and are accessible</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ORS` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical Latin '(ORS)'.)

### M269. `question / Id10419 / label`
- **Item:** `question / Id10419 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10419) Did (s)he receive oral rehydration salts?`
- **Previous Text:** `(Id10419) ผู้เสียชีวิตได้รับเกลือแร่โออาร์เอส (ORS) หรือไม่`
- **Blind Back-Translation (Before):** `(Id10419) Did the deceased person receive oral rehydration salts O-R-S (ORS)`
- **Corrected Text:** `(Id10419) ผู้เสียชีวิตได้รับเกลือแร่โออาร์เอส หรือไม่`
- **Verified Back-Translation (After):** `(Id10419) Did the deceased receive ORS oral rehydration salts?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ORS` inside Thai-script string; localize/transliterate into Thai script. (BT note: Parenthetical raw Latin '(ORS)' retained.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M270. `question / Id10424 / guidance_hint`
- **Item:** `question / Id10424 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">ART drug therapy is given to patients with HIV. This therapy consists of pills for adults and often liquid suspensions (syrups) for children that are taken usually on a daily and a long term basis. This question may or may not be relevant, given the epidemiological profile of the country or region of the country where this questionnaire is being administered. Also, the patient’s relatives may not know these details. Explain the question carefully, and record the response accordingly.</span>`
- **Previous Text:** `<span style="color:blue">การรักษาด้วยยา ART (ยาต้านไวรัสเอชไอวี/เอดส์) ให้กับผู้ป่วยที่ติดเชื้อเอชไอวี การรักษานี้ประกอบด้วยยาเม็ดสำหรับผู้ใหญ่ และมักเป็นยาน้ำ (ไซรัป) สำหรับเด็ก ซึ่งโดยปกติต้องกินทุกวันและต่อเนื่องเป็นเวลานาน คำถามนี้อาจเกี่ยวข้องหรือไม่เกี่ยวข้องก็ได้ ขึ้นอยู่กับสถานการณ์โรคของประเทศหรือพื้นที่ที่ใช้แบบสอบถามนี้ นอกจากนี้ญาติของผู้ป่วยอาจไม่ทราบรายละเอียดเหล่านี้ ให้อธิบายคำถามอย่างละเอียดและบันทึกคำตอบตามที่ได้รับ</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Treatment with ART medication (HIV/AIDS antiretroviral medication) is given to HIV-infected patients. This treatment consists of tablets for adults and usually liquid medicine (syrup) for children, typically taken daily and continuously over a long period. This question may or may not be relevant depending on the disease profile of the country or site using this questionnaire. Furthermore, the patient's relatives may not know these details. Explain the question thoroughly and record the answer obtained.</span>`
- **Corrected Text:** `<span style="color:blue">การรักษาด้วยยาต้านไวรัสเอชไอวี/เอดส์ ให้กับผู้ป่วยที่ติดเชื้อเอชไอวี การรักษานี้ประกอบด้วยยาเม็ดสำหรับผู้ใหญ่ และมักเป็นยาน้ำ (ไซรัป) สำหรับเด็ก ซึ่งโดยปกติต้องกินทุกวันและต่อเนื่องเป็นเวลานาน คำถามนี้อาจเกี่ยวข้องหรือไม่เกี่ยวข้องก็ได้ ขึ้นอยู่กับสถานการณ์โรคของประเทศหรือพื้นที่ที่ใช้แบบสอบถามนี้ นอกจากนี้ญาติของผู้ป่วยอาจไม่ทราบรายละเอียดเหล่านี้ ให้อธิบายคำถามอย่างละเอียดและบันทึกคำตอบตามที่ได้รับ</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Treatment with antiretroviral drugs for HIV/AIDS given to patients infected with HIV. This treatment consists of tablets for adults and often liquid medicine (syrup) for children, which normally must be taken every day and continuously for a long time. This question may or may not be relevant depending on the disease situation of the country or area where this questionnaire is used. Moreover, the patient's relatives may not know these details. Explain the question thoroughly and record the answer as received</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ART` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains raw Latin 'ART' ('ยา ART').)

### M271. `question / Id10424 / label`
- **Item:** `question / Id10424 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10424) Did (s)he receive (or need) antiretroviral therapy (ART)?`
- **Previous Text:** `(Id10424) ท่านได้รับ (หรือจำเป็นต้องได้รับ) ยาต้านไวรัสเอชไอวี/เอดส์ (ART) หรือไม่?`
- **Blind Back-Translation (Before):** `(Id10424) Did you / he/she (honorific) receive (or need to receive) HIV/AIDS antiretroviral drugs (ART)?`
- **Corrected Text:** `(Id10424) ผู้เสียชีวิตได้รับ (หรือจำเป็นต้องได้รับ) ยาต้านไวรัสเอชไอวี/เอดส์ หรือไม่?`
- **Verified Back-Translation (After):** `(Id10424) Did the deceased receive (or need to receive) antiretroviral drugs for HIV/AIDS?`
- **Clinical / Verbal Autopsy Rationale:** Pronoun ambiguity & honorific mismatch: uses `'ท่าน'` for the deceased (identical to polite 2nd-person `'you'` for the respondent in `Id10435`/`Id10476`, and inappropriate for neonates/children), so spoken aloud `'ท่านได้รับยาต้านไวรัส...'` sounds like asking the respondent about themselves; use `'ผู้เสียชีวิต'`. Also retains raw Latin `'(ART)'`. Retains raw English/Latin token(s) `ART` inside Thai-script string; localize/transliterate into Thai script. (BT note: PRONOUN AMBIGUITY & RAW LATIN: 'ท่าน' in Thai means polite 'you' (as used for the respondent in Id10435/Id10476!) as well as 3rd-person honorific, so spoken aloud it sounds like asking the respondent 'Did YOU receive HIV drugs?'; also retains parenthetical raw Latin '(ART)'.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M272. `question / Id10425 / guidance_hint`
- **Item:** `question / Id10425 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">An operation may also be an indication of illness severity. The medical reason for the operation is likely to be known to the relatives. If the response is "YES", enquire from the relatives if they know the medical condition (e.g. cancer, stomach ulcer, heart disease etc.) that was the reason for the operation; and note the details in the narrative section of the questionnaire.</span>`
- **Previous Text:** `<span style="color:blue">การผ่าตัดอาจบ่งบอกว่าการเจ็บป่วยรุนแรงได้ด้วย ญาติน่าจะทราบเหตุผลทางการแพทย์ที่ต้องผ่าตัด ถ้าคำตอบคือ “ใช่” ให้ถามญาติว่าทราบหรือไม่ว่าท่านเป็นโรคอะไรที่เป็นเหตุให้ต้องผ่าตัด (เช่น มะเร็ง แผลเปื่อยในท้อง โรคหัวใจ เป็นต้น) และจดรายละเอียดไว้ในส่วนคำบอกเล่าของแบบสอบถาม</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Surgery may also indicate severe illness. Relatives will likely know the medical reason requiring surgery. If the answer is “Yes”, ask the relatives whether they know what disease the deceased [ท่าน] had that required surgery (e.g., cancer, stomach ulcer, heart disease, etc.) and note the details in the narrative section of the questionnaire.</span>`
- **Corrected Text:** `<span style="color:blue">การผ่าตัดอาจบ่งบอกว่าการเจ็บป่วยรุนแรงได้ด้วย ญาติน่าจะทราบเหตุผลทางการแพทย์ที่ต้องผ่าตัด ถ้าคำตอบคือ “ใช่” ให้ถามญาติว่าทราบหรือไม่ว่าผู้เสียชีวิตเป็นโรคอะไรที่เป็นเหตุให้ต้องผ่าตัด (เช่น มะเร็ง แผลเปื่อยในท้อง โรคหัวใจ เป็นต้น) และจดรายละเอียดไว้ในส่วนคำบอกเล่าของแบบสอบถาม</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Surgery may also indicate that the illness was severe. Relatives should know the medical reason for needing surgery. If the answer is “Yes”, ask the relatives whether they know what disease the deceased had that caused the need for surgery (such as cancer, ulcer in the abdomen/stomach, heart disease, etc.) and write the details in the narrative section of the questionnaire</span>`
- **Clinical / Verbal Autopsy Rationale:** Pronoun ambiguity & honorific mismatch: uses `'ท่าน'` for the deceased (identical to polite 2nd-person `'you'` for the respondent in `Id10435`/`Id10476`, and inappropriate for neonates/children), so spoken aloud `'ท่านได้รับยาต้านไวรัส...'` sounds like asking the respondent about themselves; use `'ผู้เสียชีวิต'`.

### M273. `question / Id10425 / label`
- **Item:** `question / Id10425 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10425) Did (s)he have (or need) an operation for the illness?`
- **Previous Text:** `(Id10425) ท่านได้รับ (หรือจำเป็นต้องได้รับ) การผ่าตัดเพื่อรักษาการเจ็บป่วยครั้งนี้หรือไม่?`
- **Blind Back-Translation (Before):** `(Id10425) Did you / he/she (honorific) receive (or need to receive) surgery to treat this illness?`
- **Corrected Text:** `(Id10425) ผู้เสียชีวิตได้รับ (หรือจำเป็นต้องได้รับ) การผ่าตัดเพื่อรักษาการเจ็บป่วยครั้งนี้หรือไม่?`
- **Verified Back-Translation (After):** `(Id10425) Did the deceased receive (or need to receive) surgery to treat this illness?`
- **Clinical / Verbal Autopsy Rationale:** Pronoun ambiguity & honorific mismatch: uses `'ท่าน'` for the deceased (identical to polite 2nd-person `'you'` for the respondent in `Id10435`/`Id10476`, and inappropriate for neonates/children), so spoken aloud `'ท่านได้รับยาต้านไวรัส...'` sounds like asking the respondent about themselves; use `'ผู้เสียชีวิต'`. (BT note: PRONOUN AMBIGUITY: 'ท่าน' in spoken Thai sounds like asking the respondent 'Did YOU receive surgery?' (should be 'ผู้เสียชีวิต').)

### M274. `question / Id10426 / label`
- **Item:** `question / Id10426 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10426) Did (s)he have the operation within 1 month before death?`
- **Previous Text:** `(Id10426) ท่านได้รับการผ่าตัดภายใน 1 เดือนก่อนการเสียชีวิตหรือไม่?`
- **Blind Back-Translation (Before):** `(Id10426) Did you / he/she (honorific) undergo surgery within 1 month before death?`
- **Corrected Text:** `(Id10426) ผู้เสียชีวิตได้รับการผ่าตัดภายใน 1 เดือนก่อนการเสียชีวิตหรือไม่?`
- **Verified Back-Translation (After):** `(Id10426) Did the deceased undergo surgery within 1 month before death?`
- **Clinical / Verbal Autopsy Rationale:** Pronoun ambiguity & honorific mismatch: uses `'ท่าน'` for the deceased (identical to polite 2nd-person `'you'` for the respondent in `Id10435`/`Id10476`, and inappropriate for neonates/children), so spoken aloud `'ท่านได้รับยาต้านไวรัส...'` sounds like asking the respondent about themselves; use `'ผู้เสียชีวิต'`. (BT note: PRONOUN AMBIGUITY: Uses 'ท่าน' instead of 'ผู้เสียชีวิต'.)

### M275. `question / Id10462 / hint`
- **Item:** `question / Id10462 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The following information serves only to complete cause of death information in some environments. In routine CRVS this information could be skipped in the interview, and information be collected from other sources, if available.`
- **Previous Text:** `ข้อมูลต่อไปนี้ใช้เพื่อเติมข้อมูลสาเหตุการเสียชีวิตให้ครบในบางพื้นที่เท่านั้น ในงานทะเบียนการเกิดและการตาย (CRVS) ตามปกติ อาจข้ามข้อมูลส่วนนี้ในการสัมภาษณ์ได้ และไปเก็บข้อมูลจากแหล่งอื่นแทน หากมี`
- **Blind Back-Translation (Before):** `The following information is used only to supplement cause-of-death data in some areas. In routine birth and death registration work (CRVS), this section may be skipped in the interview and collected from another source instead, if available.`
- **Corrected Text:** `ข้อมูลต่อไปนี้ใช้เพื่อเติมข้อมูลสาเหตุการเสียชีวิตให้ครบในบางพื้นที่เท่านั้น ในงานทะเบียนการเกิดและการตาย ตามปกติ อาจข้ามข้อมูลส่วนนี้ในการสัมภาษณ์ได้ และไปเก็บข้อมูลจากแหล่งอื่นแทน หากมี`
- **Verified Back-Translation (After):** `The following information is used only to complete cause-of-death information in some areas. In routine birth and death registration work, this section of information may normally be skipped in the interview and collected from another source instead, if available`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `CRVS` inside Thai-script string; localize/transliterate into Thai script.

### M276. `question / Id10463 / guidance_hint`
- **Item:** `question / Id10463 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask if you can see the medical certificate of cause of death in order to record information about the cause of death. During country adaptation, countries should specify the specific name of the local civil registration authority that issues the Death Certificates; country adaptation should also indicate if there are other “certificates” such as the burial permit that this question may be confused with. Fill in the following questions only if you are shown the copy of the certificate. Do not fill in just based on oral statements. Record “NO” if medical information about the cause of death is not available. </span>`
- **Previous Text:** `<span style="color:blue">ขอดูใบรับรองแพทย์ระบุสาเหตุการเสียชีวิต เพื่อบันทึกข้อมูลเกี่ยวกับสาเหตุการเสียชีวิต ในการปรับใช้ตามประเทศ ควรระบุชื่อหน่วยงานทะเบียนราษฎรในท้องถิ่นที่ออกมรณบัตร (ใบรับรองการตาย) และควรระบุด้วยว่ามี “ใบรับรอง” อื่น เช่น ใบอนุญาตฝังศพ ที่อาจทำให้สับสนกับคำถามนี้หรือไม่ ให้กรอกคำถามต่อไปนี้เฉพาะเมื่อได้เห็นสำเนาใบรับรองจริงเท่านั้น ห้ามกรอกจากคำบอกเล่าเพียงอย่างเดียว ให้บันทึก “ไม่” หากไม่มีข้อมูลทางการแพทย์เกี่ยวกับสาเหตุการเสียชีวิต </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask to see the medical certificate of cause of death in order to record information on the cause of death. In country adaptations, specify the local civil registration authority issuing civil death certificates, and note whether other “certificates” such as burial permits might cause confusion with this question. Complete the following questions only when an actual copy of the certificate has been seen—never fill them from verbal report alone. Record “No” if no medical cause-of-death information is available. </span>`
- **Corrected Text:** `<span style="color:blue">ขอดูใบรับรองแพทย์ระบุสาเหตุการเสียชีวิต เพื่อบันทึกข้อมูลเกี่ยวกับสาเหตุการเสียชีวิต ในการปรับใช้ตามประเทศ ควรระบุชื่อหน่วยงานทะเบียนราษฎรในท้องถิ่นที่ออกมรณบัตร (ใบรับรองการตาย) และควรระบุด้วยว่ามี “ใบรับรอง” อื่น เช่น ใบอนุญาตฝังศพ ที่อาจทำให้สับสนกับคำถามนี้หรือไม่ ให้กรอกคำถามต่อไปนี้เฉพาะเมื่อได้เห็นสำเนาใบรับรองจริงเท่านั้น ห้ามกรอกจากคำบอกเล่าเพียงอย่างเดียว ให้บันทึก “ไม่ใช่” หากไม่มีข้อมูลทางการแพทย์เกี่ยวกับสาเหตุการเสียชีวิต </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask to see the medical certificate of cause of death to record information about the cause of death. In country adaptation, the name of the local civil registration office that issues the death certificate (certificate of death) should be specified, and it should also be specified whether there are other “certificates”, such as a burial permit, that might cause confusion with this question. Complete the following questions only when an actual copy of the certificate has been seen. Do not fill in from verbal report alone. Record “No” if there is no medical information about the cause of death </span>`
- **Clinical / Verbal Autopsy Rationale:** Skip-clause option mismatch: quotes `'“ไม่”'` instead of exact `YES_NO_DK_REF/no` choice `'“ไม่ใช่”'`.

### M277. `question / Id10463 / hint`
- **Item:** `question / Id10463 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `This section aims to collect information from the international standard medical certificate of cause of death. This level of detail may or may not be present in the death certificate issued to the family. Record "no" if medical information about the cause of death is not available. The medical certificate of cause of death is commonly obtained from a physician at a hospital and should be distinguished from the Death Certificate which is issued by the civil registration organisation.`
- **Previous Text:** `ส่วนนี้ต้องการเก็บข้อมูลจากใบรับรองแพทย์ระบุสาเหตุการเสียชีวิตตามมาตรฐานสากล รายละเอียดระดับนี้อาจมีหรือไม่มีในมรณบัตร (ใบรับรองการตาย) ที่ออกให้ครอบครัวก็ได้ ให้บันทึก "ไม่" หากไม่มีข้อมูลทางการแพทย์เกี่ยวกับสาเหตุการเสียชีวิต ใบรับรองแพทย์ระบุสาเหตุการเสียชีวิตมักได้จากแพทย์ที่โรงพยาบาล และต้องแยกจากมรณบัตร (ใบรับรองการตาย) ซึ่งออกโดยหน่วยงานทะเบียนราษฎร`
- **Blind Back-Translation (Before):** `This section wants to collect data from the international standard medical certificate specifying cause of death. This level of detail may or may not exist in the death certificate (civil certificate of death) issued to the family. Record "No" if medical information about cause of death is not available. A medical certificate specifying cause of death is usually obtained from a doctor at a hospital, and must be separated from the death certificate issued by the civil registration office.`
- **Corrected Text:** `ส่วนนี้ต้องการเก็บข้อมูลจากใบรับรองแพทย์ระบุสาเหตุการเสียชีวิตตามมาตรฐานสากล รายละเอียดระดับนี้อาจมีหรือไม่มีในมรณบัตร (ใบรับรองการตาย) ที่ออกให้ครอบครัวก็ได้ ให้บันทึก "ไม่ใช่" หากไม่มีข้อมูลทางการแพทย์เกี่ยวกับสาเหตุการเสียชีวิต ใบรับรองแพทย์ระบุสาเหตุการเสียชีวิตมักได้จากแพทย์ที่โรงพยาบาล และต้องแยกจากมรณบัตร (ใบรับรองการตาย) ซึ่งออกโดยหน่วยงานทะเบียนราษฎร`
- **Verified Back-Translation (After):** `This section aims to collect information from the international standard medical certificate of cause of death. This level of detail may or may not be present on the death certificate (certificate of death) issued to the family. Record "No" if there is no medical information about the cause of death. The medical certificate of cause of death is usually obtained from a physician at a hospital, and must be distinguished from the death certificate (certificate of death), which is issued by the civil registration office`
- **Clinical / Verbal Autopsy Rationale:** Consistency / living-checklist sweep. [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M278. `question / Id10464 / hint`
- **Item:** `question / Id10464 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `หากไม่มีรายละเอียดนี้ ให้บันทึก "-” (ไม่มีข้อมูล)`
- **Blind Back-Translation (Before):** `If these details do not exist, record "-” (no data)`
- **Corrected Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-" (ไม่มีข้อมูล)`
- **Verified Back-Translation (After):** `If this information is not available, record "-" (no data)`
- **Clinical / Verbal Autopsy Rationale:** Malformed mismatched quotes `"-”` (straight opening quote + curly closing quote); normalize to uniform `“-”` or ASCII `"-"`. (BT note: Mixed straight+curly quote "-”.)

### M279. `question / Id10465 / label`
- **Item:** `question / Id10465 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10465) [Duration of the immediate cause of death (Ia):]`
- **Previous Text:** `(Id10465) [ระยะเวลาของสาเหตุการเสียชีวิตที่เป็นสาเหตุโดยตรง (Ia):]`
- **Blind Back-Translation (Before):** `(Id10465) [Duration of the direct/immediate cause of death (Ia):]`
- **Corrected Text:** `(Id10465) [ระยะเวลาของสาเหตุการเสียชีวิตที่เป็นสาเหตุโดยตรง (1a):]`
- **Verified Back-Translation (After):** `(Id10465) [Duration of the immediate cause of death (1a):]`
- **Clinical / Verbal Autopsy Rationale:** MCCOD line-label inconsistency: uses Roman `'(Ia)'` whereas `Id10464/66/68/70` use `'บรรทัด 1a'`. (BT note: Uses Roman '(Ia)' instead of '(1a)'.)

### M280. `question / Id10466 / label`
- **Item:** `question / Id10466 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10466) [Record the first antecedent cause of death from the certificate  (line 1b)]`
- **Previous Text:** `(Id10466) [บันทึกสาเหตุการเสียชีวิตที่เกิดมาก่อนอันแรกจากมรณบัตร (ใบรับรองการตาย) (บรรทัด 1b)]`
- **Blind Back-Translation (Before):** `(Id10466) [Record the first antecedent cause of death from the civil death certificate (มรณบัตร) (line 1b)]`
- **Corrected Text:** `(Id10466) [บันทึกสาเหตุการเสียชีวิตที่เกิดมาก่อนอันแรกจากใบรับรองแพทย์ระบุสาเหตุการเสียชีวิต (บรรทัด 1b)]`
- **Verified Back-Translation (After):** `(Id10466) [Record the first antecedent cause of death from the medical certificate of cause of death (line 1b)]`
- **Clinical / Verbal Autopsy Rationale:** Conflates MCCOD (`ใบรับรองแพทย์ระบุสาเหตุการเสียชีวิต`) with civil death certificate (`มรณบัตร (ใบรับรองการตาย)`), blurring `Id10069_a` (civil registry) and `Id10462`–`Id10473` (MCCOD). (BT note: Conflates MCCOD ('ใบรับรองแพทย์ระบุสาเหตุการเสียชีวิต') with civil death certificate ('มรณบัตร (ใบรับรองการตาย)').) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M281. `question / Id10467 / hint`
- **Item:** `question / Id10467 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก “-” (ไม่มีข้อมูล)`
- **Blind Back-Translation (Before):** `If this information does not exist, record “-” (no data)`
- **Corrected Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-" (ไม่มีข้อมูล)`
- **Verified Back-Translation (After):** `If this information is not available, record "-" (no data)`
- **Clinical / Verbal Autopsy Rationale:** Consistency / living-checklist sweep.

### M282. `question / Id10467 / label`
- **Item:** `question / Id10467 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10467) [Duration of  the first antecedent cause of death (Ib):]`
- **Previous Text:** `(Id10467) [ระยะเวลาของสาเหตุการเสียชีวิตที่เกิดมาก่อนอันแรก (Ib):]`
- **Blind Back-Translation (Before):** `(Id10467) [Duration of the first antecedent cause of death (Ib):]`
- **Corrected Text:** `(Id10467) [ระยะเวลาของสาเหตุการเสียชีวิตที่เกิดมาก่อนอันแรก (1b):]`
- **Verified Back-Translation (After):** `(Id10467) [Duration of the first antecedent cause of death (1b):]`
- **Clinical / Verbal Autopsy Rationale:** MCCOD line-label inconsistency: uses Roman `'(Ib)'` whereas `Id10464/66/68/70` use `'บรรทัด 1b'`. (BT note: Uses Roman '(Ib)' instead of '(1b)'.)

### M283. `question / Id10468 / guidance_hint`
- **Item:** `question / Id10468 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Copy the cause from the third line of the death certificate if there is one listed as well as its duration.</span>`
- **Previous Text:** `<span style="color:blue">คัดลอกสาเหตุจากบรรทัดที่สามของมรณบัตร (ใบรับรองการตาย) ถ้ามีระบุไว้ พร้อมทั้งระยะเวลาที่เป็น</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Copy the cause from the third line of the death certificate, if stated, together with its duration.</span>`
- **Corrected Text:** `<span style="color:blue">ให้คัดลอกสาเหตุจากบรรทัดที่สามของมรณบัตร (ใบรับรองการตาย) หากมีระบุไว้ พร้อมระยะเวลาที่เป็นด้วย</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Copy the cause from the third line of the death certificate (certificate of death), if stated, along with its duration as well</span>`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|guidance_hint, 2 variants): standardize to canonical Thai phrasing (`<span style="color:blue">ให้คัดลอกสาเหตุจากบรรทัดที่สามของมรณบัตร (ใบรับรองการตา...`).

### M284. `question / Id10468 / hint`
- **Item:** `question / Id10468 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-” (ไม่มีข้อมูล)`
- **Blind Back-Translation (Before):** `If this information does not exist, record "-” (no data)`
- **Corrected Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-" (ไม่มีข้อมูล)`
- **Verified Back-Translation (After):** `If this information is not available, record "-" (no data)`
- **Clinical / Verbal Autopsy Rationale:** Malformed mismatched quotes `"-”` (straight opening quote + curly closing quote); normalize to uniform `“-”` or ASCII `"-"`. (BT note: Mixed straight+curly quote "-”.)

### M285. `question / Id10468 / label`
- **Item:** `question / Id10468 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10468) [Record the second antecedent cause of death from the certificate (line 1c)]`
- **Previous Text:** `(Id10468) [บันทึกสาเหตุการเสียชีวิตก่อนหน้าลำดับที่สอง (สาเหตุที่เกิดก่อนและนำไปสู่การเสียชีวิต) จากมรณบัตร (ใบรับรองการตาย) (บรรทัด 1c)]`
- **Blind Back-Translation (Before):** `(Id10468) [Record the second antecedent cause of death (prior cause leading to death) from the civil death certificate (มรณบัตร) (line 1c)]`
- **Corrected Text:** `(Id10468) [บันทึกสาเหตุการเสียชีวิตก่อนหน้าลำดับที่สอง (สาเหตุที่เกิดก่อนและนำไปสู่การเสียชีวิต) จากใบรับรองแพทย์ระบุสาเหตุการเสียชีวิต (บรรทัด 1c)]`
- **Verified Back-Translation (After):** `(Id10468) [Record the second antecedent cause of death (cause that occurred earlier and led to death) from the medical certificate of cause of death (line 1c)]`
- **Clinical / Verbal Autopsy Rationale:** Conflates MCCOD (`ใบรับรองแพทย์ระบุสาเหตุการเสียชีวิต`) with civil death certificate (`มรณบัตร (ใบรับรองการตาย)`), blurring `Id10069_a` (civil registry) and `Id10462`–`Id10473` (MCCOD). (BT note: Conflates MCCOD with civil 'มรณบัตร (ใบรับรองการตาย)'.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M286. `question / Id10469 / hint`
- **Item:** `question / Id10469 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-” (ไม่มีข้อมูล)`
- **Blind Back-Translation (Before):** `If this information does not exist, record "-” (no data)`
- **Corrected Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-" (ไม่มีข้อมูล)`
- **Verified Back-Translation (After):** `If this information is not available, record "-" (no data)`
- **Clinical / Verbal Autopsy Rationale:** Malformed mismatched quotes `"-”` (straight opening quote + curly closing quote); normalize to uniform `“-”` or ASCII `"-"`. (BT note: Mixed straight+curly quote "-”.)

### M287. `question / Id10469 / label`
- **Item:** `question / Id10469 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10469) [Duration of second antecedent cause of death (Ic):]`
- **Previous Text:** `(Id10469) [ระยะเวลาของสาเหตุการเสียชีวิตก่อนหน้าลำดับที่สอง (Ic):]`
- **Blind Back-Translation (Before):** `(Id10469) [Duration of the second antecedent cause of death (Ic):]`
- **Corrected Text:** `(Id10469) [ระยะเวลาของสาเหตุการเสียชีวิตก่อนหน้าลำดับที่สอง (1c):]`
- **Verified Back-Translation (After):** `(Id10469) [Duration of the second antecedent cause of death (1c):]`
- **Clinical / Verbal Autopsy Rationale:** MCCOD line-label inconsistency: uses Roman `'(Ic)'` whereas `Id10464/66/68/70` use `'บรรทัด 1c'`. (BT note: Uses Roman '(Ic)' instead of '(1c)'.)

### M288. `question / Id10470 / hint`
- **Item:** `question / Id10470 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-” (ไม่มีข้อมูล)`
- **Blind Back-Translation (Before):** `If this information does not exist, record "-” (no data)`
- **Corrected Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-" (ไม่มีข้อมูล)`
- **Verified Back-Translation (After):** `If this information is not available, record "-" (no data)`
- **Clinical / Verbal Autopsy Rationale:** Malformed mismatched quotes `"-”` (straight opening quote + curly closing quote); normalize to uniform `“-”` or ASCII `"-"`. (BT note: Mixed straight+curly quote "-”.)

### M289. `question / Id10470 / label`
- **Item:** `question / Id10470 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10470) [Record the third antecedent cause of death from the certificate (line 1d)]`
- **Previous Text:** `(Id10470) [บันทึกสาเหตุการเสียชีวิตก่อนหน้าลำดับที่สาม (สาเหตุที่เกิดก่อนและนำไปสู่การเสียชีวิต) จากมรณบัตร (ใบรับรองการตาย) (บรรทัด 1d)]`
- **Blind Back-Translation (Before):** `(Id10470) [Record the third antecedent cause of death (prior cause leading to death) from the civil death certificate (มรณบัตร) (line 1d)]`
- **Corrected Text:** `(Id10470) [บันทึกสาเหตุการเสียชีวิตก่อนหน้าลำดับที่สาม (สาเหตุที่เกิดก่อนและนำไปสู่การเสียชีวิต) จากใบรับรองแพทย์ระบุสาเหตุการเสียชีวิต (บรรทัด 1d)]`
- **Verified Back-Translation (After):** `(Id10470) [Record the third antecedent cause of death (cause that occurred earlier and led to death) from the medical certificate of cause of death (line 1d)]`
- **Clinical / Verbal Autopsy Rationale:** Conflates MCCOD (`ใบรับรองแพทย์ระบุสาเหตุการเสียชีวิต`) with civil death certificate (`มรณบัตร (ใบรับรองการตาย)`), blurring `Id10069_a` (civil registry) and `Id10462`–`Id10473` (MCCOD). (BT note: Conflates MCCOD with civil 'มรณบัตร (ใบรับรองการตาย)'.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M290. `question / Id10471 / hint`
- **Item:** `question / Id10471 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-” (ไม่มีข้อมูล)`
- **Blind Back-Translation (Before):** `If this information does not exist, record "-” (no data)`
- **Corrected Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-" (ไม่มีข้อมูล)`
- **Verified Back-Translation (After):** `If this information is not available, record "-" (no data)`
- **Clinical / Verbal Autopsy Rationale:** Malformed mismatched quotes `"-”` (straight opening quote + curly closing quote); normalize to uniform `“-”` or ASCII `"-"`. (BT note: Mixed straight+curly quote "-”.)

### M291. `question / Id10471 / label`
- **Item:** `question / Id10471 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10471) [Duration of  third antecedent cause of death (Id):]`
- **Previous Text:** `(Id10471) [ระยะเวลาของสาเหตุการเสียชีวิตก่อนหน้าลำดับที่สาม (Id):]`
- **Blind Back-Translation (Before):** `(Id10471) [Duration of the third antecedent cause of death (Id):]`
- **Corrected Text:** `(Id10471) [ระยะเวลาของสาเหตุการเสียชีวิตก่อนหน้าลำดับที่สาม (1d):]`
- **Verified Back-Translation (After):** `(Id10471) [Duration of the third antecedent cause of death (1d):]`
- **Clinical / Verbal Autopsy Rationale:** MCCOD line-label inconsistency: uses Roman `'(Id)'` whereas `Id10464/66/68/70` use `'บรรทัด 1d'`. (BT note: Uses Roman '(Id)' instead of '(1d)'.)

### M292. `question / Id10472 / hint`
- **Item:** `question / Id10472 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-” (ไม่มีข้อมูล)`
- **Blind Back-Translation (Before):** `If this information does not exist, record "-” (no data)`
- **Corrected Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-" (ไม่มีข้อมูล)`
- **Verified Back-Translation (After):** `If this information is not available, record "-" (no data)`
- **Clinical / Verbal Autopsy Rationale:** Malformed mismatched quotes `"-”` (straight opening quote + curly closing quote); normalize to uniform `“-”` or ASCII `"-"`. (BT note: Mixed straight+curly quote "-”.)

### M293. `question / Id10472 / label`
- **Item:** `question / Id10472 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10472) [Record the contributing cause(s) of death from the certificate (part 2)]`
- **Previous Text:** `(Id10472) [บันทึกสาเหตุอื่นที่มีส่วนทำให้เสียชีวิต จากมรณบัตร (ใบรับรองการตาย) (ส่วนที่ 2)]`
- **Blind Back-Translation (Before):** `(Id10472) [Record other contributory cause(s) of death from the civil death certificate (มรณบัตร) (Part 2)]`
- **Corrected Text:** `(Id10472) [บันทึกสาเหตุอื่นที่มีส่วนทำให้เสียชีวิต จากใบรับรองแพทย์ระบุสาเหตุการเสียชีวิต (ส่วนที่ 2)]`
- **Verified Back-Translation (After):** `(Id10472) [Record other contributing causes of death from the medical certificate of cause of death (Part 2)]`
- **Clinical / Verbal Autopsy Rationale:** Conflates MCCOD (`ใบรับรองแพทย์ระบุสาเหตุการเสียชีวิต`) with civil death certificate (`มรณบัตร (ใบรับรองการตาย)`), blurring `Id10069_a` (civil registry) and `Id10462`–`Id10473` (MCCOD). (BT note: Conflates MCCOD with civil 'มรณบัตร (ใบรับรองการตาย)'.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M294. `question / Id10473 / hint`
- **Item:** `question / Id10473 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-” (ไม่มีข้อมูล)`
- **Blind Back-Translation (Before):** `If this information does not exist, record "-” (no data)`
- **Corrected Text:** `ถ้าไม่มีข้อมูลนี้ ให้บันทึก "-" (ไม่มีข้อมูล)`
- **Verified Back-Translation (After):** `If this information is not available, record "-" (no data)`
- **Clinical / Verbal Autopsy Rationale:** Malformed mismatched quotes `"-”` (straight opening quote + curly closing quote); normalize to uniform `“-”` or ASCII `"-"`. (BT note: Mixed straight+curly quote "-”.)

### M295. `question / Id10477 / label`
- **Item:** `question / Id10477 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10477) [Select any of the following words that were mentioned as present in the narrative.]`
- **Previous Text:** `(Id10477) [เลือกคำต่อไปนี้ทุกคำที่มีการพูดถึงในคำบอกเล่าว่าผู้เสียชีวิตเป็นหรือมี]`
- **Blind Back-Translation (Before):** `(Id10477) [Select all of the following words mentioned in the narrative as something the deceased person had or suffered from]`
- **Corrected Text:** `(Id10477) [เลือกคำต่อไปนี้ที่ถูกพูดถึงว่ามีในคำบอกเล่า]`
- **Verified Back-Translation (After):** `(Id10477) [Select the following words that were mentioned as present in the narrative]`
- **Clinical / Verbal Autopsy Rationale:** Added clinical scope + Rule #33 divergence: adds `'ว่าผู้เสียชีวิตเป็นหรือมี'` ('that the deceased had/suffered from') on a keyword list containing `Suicide` and `Dialysis`, diverging from `Id10478`/`Id10479` (`'[เลือกคำต่อไปนี้ที่ถูกพูดถึงว่ามีในคำบอกเล่า]'`). (BT note: Adds 'ว่าผู้เสียชีวิตเป็นหรือมี' ('as something the deceased had') — note Suicide is also in this list.)

### M296. `question / Id10479 / constraint_message`
- **Item:** `question / Id10479 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select "Don't know" or "None of the above" together with other options.`
- **Previous Text:** `ไม่สามารถเลือก “ไม่ทราบ” หรือ “ไม่มีข้อใดข้างต้น” พร้อมกับตัวเลือกอื่นได้`
- **Blind Back-Translation (Before):** `Cannot select “Don't know” or “None of the above” together with other options`
- **Corrected Text:** `ไม่สามารถเลือก "ไม่ทราบ" หรือ "ไม่มีข้อใดข้างต้น" พร้อมกับตัวเลือกอื่นได้`
- **Verified Back-Translation (After):** `Cannot select "Don't know" or "None of the above" together with other options`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (3x question|constraint_message, 2 variants): standardize to canonical Thai phrasing (`ไม่สามารถเลือก "ไม่ทราบ" หรือ "ไม่มีข้อใดข้างต้น" พร้อมกับตัวเลือกอื่นได้`). (BT note: Uses curly quotes vs straight quotes in Id10477/78.)

### M297. `question / Id10482 / guidance_hint`
- **Item:** `question / Id10482 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have COVID-19. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคโควิด-19 (COVID-19) หรือไม่ ให้ย้ำกับผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased was ever diagnosed with COVID-19 disease (COVID-19). Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), health worker, or other medical personnel during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยว่าเป็นโรคโควิด-19 หรือไม่ ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased had ever been diagnosed with COVID-19. Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other healthcare personnel during the final illness or before that</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier'). Retains raw English/Latin token(s) `COVID-19` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical '(COVID-19)' after โควิด-19.)

### M298. `question / Id10482 / hint`
- **Item:** `question / Id10482 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ให้ย้ำกับผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other healthcare personnel during the final illness or before that`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M299. `question / Id10482 / label`
- **Item:** `question / Id10482 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10482) Was there any diagnosis by a health professional of COVID-19?`
- **Previous Text:** `(Id10482) มีบุคลากรทางการแพทย์วินิจฉัยว่าเป็นโรคโควิด-19 (COVID-19) หรือไม่`
- **Blind Back-Translation (Before):** `(Id10482) Did medical personnel diagnose COVID-19 (COVID-19) disease`
- **Corrected Text:** `(Id10482) บุคลากรทางการแพทย์เคยวินิจฉัยว่าผู้เสียชีวิตเป็นโรคโควิด-19 หรือไม่`
- **Verified Back-Translation (After):** `(Id10482) Did healthcare personnel ever diagnose the deceased as having COVID-19?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`'ผู้เสียชีวิต'`); omits `'เคย'` ('ever') for lifetime diagnosis; retains raw Latin `'(COVID-19)'`. Retains raw English/Latin token(s) `COVID-19` inside Thai-script string; localize/transliterate into Thai script. (BT note: Parenthetical raw Latin '(COVID-19)' retained; omits explicit deceased referent.)

### M300. `question / Id10483 / guidance_hint`
- **Item:** `question / Id10483 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a COVID-19 test (nasal/throat swab or dipstick; viral rapid tests or laboratory tests) was done during the illness that led to death. Note that rapid tests are performed or interpreted by a health professional at a health facility. Laboratory tests include RT-PCR and other types of nucleic acid amplification tests (NAATS). If the response to this question is "NO", skip to Id10130.</span>`
- **Previous Text:** `<span style="color:blue">ถามว่าในช่วงการเจ็บป่วยที่นำไปสู่การเสียชีวิต มีการตรวจโควิด-19 (COVID-19) หรือไม่ (ตรวจด้วยการแยงหรือป้ายเก็บตัวอย่างจากจมูก/คอ หรือชุดตรวจแบบแถบ ทั้งชุดตรวจเร็วหรือการตรวจในห้องปฏิบัติการ) โปรดทราบว่าชุดตรวจเร็วทำหรืออ่านผลโดยบุคลากรทางการแพทย์ที่สถานพยาบาล ส่วนการตรวจในห้องปฏิบัติการรวมถึง RT-PCR และการตรวจหาสารพันธุกรรมของเชื้อแบบอื่น ๆ (NAATs) ถ้าคำตอบของข้อนี้คือ “ไม่” ให้ข้ามไปที่ Id10130</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether during the illness leading to death there was a test for COVID-19 (COVID-19) (tested by inserting/swabbing a specimen from the nose/throat or a strip-type test kit, either rapid test kit or laboratory test). Note that rapid test kits are performed or read by medical personnel at a health facility, while laboratory tests include RT-PCR and other nucleic acid amplification tests (NAATs). If the answer to this item is “No”, skip to Id10130.</span>`
- **Corrected Text:** `<span style="color:blue">ถามว่าในช่วงการเจ็บป่วยที่นำไปสู่การเสียชีวิต มีการตรวจโควิด-19 หรือไม่ (ตรวจด้วยการแยงหรือป้ายเก็บตัวอย่างจากจมูก/คอ หรือชุดตรวจแบบแถบ ทั้งชุดตรวจเร็วหรือการตรวจในห้องปฏิบัติการ) โปรดทราบว่าชุดตรวจเร็วทำหรืออ่านผลโดยบุคลากรทางการแพทย์ที่สถานพยาบาล ส่วนการตรวจในห้องปฏิบัติการรวมถึง อาร์ที-พีซีอาร์ และการตรวจหาสารพันธุกรรมของเชื้อแบบอื่น ๆ (แนตส์) ถ้าคำตอบของข้อนี้คือ “ไม่ใช่” ให้ข้ามไปที่ Id10130</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether during the illness leading to death there was a COVID-19 test (tested by swabbing/collecting a sample from the nose/throat, or strip test kit, whether rapid test kit or laboratory test). Please note that rapid test kits are performed or read by healthcare personnel at a health facility, while laboratory tests include RT-PCR and other nucleic acid amplification tests (NAATs). If the answer to this item is “No”, skip to Id10130</span>`
- **Clinical / Verbal Autopsy Rationale:** Skip-clause option mismatch: quotes `'“ไม่”'` instead of exact `YES_NO_DK_REF/no` choice `'“ไม่ใช่”'`. Also retains raw Latin `'COVID-19, RT-PCR, NAATs'`. Retains raw English/Latin token(s) `COVID-19, RT-PCR, NAATs` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical '(COVID-19)' as well as 'RT-PCR' and '(NAATs)'.)

### M301. `question / Id10483 / hint`
- **Item:** `question / Id10483 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `ให้ย้ำกับผู้ตอบแบบสอบถามว่าเราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้าย`
- **Blind Back-Translation (Before):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other medical personnel during the final illness`
- **Corrected Text:** `ย้ำกับผู้ตอบแบบสอบถามว่า เราถามถึงการวินิจฉัยโดยแพทย์ (หมอ) เจ้าหน้าที่สาธารณสุข หรือบุคลากรทางการแพทย์อื่น ๆ ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น`
- **Verified Back-Translation (After):** `Emphasize to the respondent that we are asking about a diagnosis by a physician (doctor), public health officer, or other healthcare personnel during the final illness or before that`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 6-variant drift: restricts diagnosis history to `'ในช่วงการเจ็บป่วยครั้งสุดท้าย'` ('during the final illness' ONLY), omitting `'หรือก่อนหน้านั้น'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Thai phrasing including `'ในช่วงการเจ็บป่วยครั้งสุดท้ายหรือก่อนหน้านั้น'`. (BT note: Says 'ในช่วงการเจ็บป่วยครั้งสุดท้าย' ONLY, missing 'or earlier'.)

### M302. `question / Id10483 / label`
- **Item:** `question / Id10483 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10483) Did s(h)e have a recent test for COVID-19?`
- **Previous Text:** `(Id10483) เมื่อไม่นานมานี้ เขา/เธอได้รับการตรวจโควิด-19 (COVID-19) หรือไม่`
- **Blind Back-Translation (Before):** `(Id10483) Recently, did he/she undergo a COVID-19 (COVID-19) test`
- **Corrected Text:** `(Id10483) เมื่อไม่นานมานี้ ผู้เสียชีวิตได้รับการตรวจโควิด-19 หรือไม่`
- **Verified Back-Translation (After):** `(Id10483) Recently, did the deceased receive a COVID-19 test?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COVID-19` inside Thai-script string; localize/transliterate into Thai script. Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Parenthetical raw Latin '(COVID-19)' retained; uses pronoun 'เขา/เธอ' instead of 'ผู้เสียชีวิต'.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M303. `question / Id10484 / guidance_hint`
- **Item:** `question / Id10484 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If the deceased had been tested for COVID-19, probe gently about what was the result. In case someone had been tested more than once during the period of final illness, find out whether the LAST test was “positive”, “negative” or “unclear”.</span>`
- **Previous Text:** `<span style="color:blue">ถ้าผู้เสียชีวิตเคยได้รับการตรวจโควิด-19 (COVID-19) ให้ค่อย ๆ ถามอย่างนุ่มนวลว่าผลตรวจเป็นอย่างไร ถ้ามีการตรวจมากกว่าหนึ่งครั้งในช่วงการเจ็บป่วยครั้งสุดท้าย ให้ถามว่าผลการตรวจครั้งล่าสุดเป็น “ผลบวก (เป็นบวก)” “ผลลบ (เป็นลบ)” หรือ “ไม่ชัดเจน”</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If the deceased was ever tested for COVID-19 (COVID-19), gently ask what the test result was. If tested more than once during the final illness, ask whether the most recent test result was “Positive (positive)”, “Negative (negative)”, or “Unclear/Inconclusive”.</span>`
- **Corrected Text:** `<span style="color:blue">ถ้าผู้เสียชีวิตเคยได้รับการตรวจโควิด-19 ให้ค่อย ๆ ถามอย่างนุ่มนวลว่าผลตรวจเป็นอย่างไร ถ้ามีการตรวจมากกว่าหนึ่งครั้งในช่วงการเจ็บป่วยครั้งสุดท้าย ให้ถามว่าผลการตรวจครั้งล่าสุดเป็น “ผลบวก (เป็นบวก)” “ผลลบ (เป็นลบ)” หรือ “ไม่ชัดเจน”</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If the deceased ever received a COVID-19 test, gently ask what the test result was. If there was more than one test during the final illness, ask whether the most recent test result was “positive (is positive)”, “negative (is negative)”, or “inconclusive”</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COVID-19` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains parenthetical '(COVID-19)'.)

### M304. `question / Id10485 / label`
- **Item:** `question / Id10485 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10485) Did s(h)e suffer from extreme fatigue?`
- **Previous Text:** `(Id10485) เขามีอาการอ่อนเพลียมากหรือไม่?`
- **Blind Back-Translation (Before):** `(Id10485) Did he/they have extreme fatigue/weakness?`
- **Corrected Text:** `(Id10485) ผู้เสียชีวิตมีอาการอ่อนเพลียมากหรือไม่?`
- **Verified Back-Translation (After):** `(Id10485) Did the deceased have severe fatigue/weakness?`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses 'เขา'.)

### M305. `question / Id10486 / label`
- **Item:** `question / Id10486 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10486) Did (s)he experience a new loss, change or decreased sense of smell or taste?`
- **Previous Text:** `(Id10486) เขาเพิ่งมีอาการสูญเสีย เปลี่ยนไป หรือได้กลิ่นหรือรับรสลดลงหรือไม่?`
- **Blind Back-Translation (Before):** `(Id10486) Did he/they newly experience a loss, change, or decrease in sense of smell or taste?`
- **Corrected Text:** `(Id10486) ผู้เสียชีวิตเพิ่งมีอาการสูญเสีย เปลี่ยนไป หรือได้กลิ่นหรือรับรสลดลงหรือไม่?`
- **Verified Back-Translation (After):** `(Id10486) Did the deceased recently have loss, change, or decreased sense of smell or taste?`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). (BT note: Uses 'เขา'.) [Flagged `needs_native_clinician_check=true` for native Thai clinician sign-off.]

### M306. `question / Id10487 / label`
- **Item:** `question / Id10487 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10487) In the two weeks before death, did (s)he live with, visit, or care for someone who had any COVID-19 symptoms or a positive COVID-19 test?`
- **Previous Text:** `(Id10487) ในช่วงสองสัปดาห์ก่อนการเสียชีวิต เขาเคยอยู่ด้วยกัน ไปเยี่ยม หรือดูแลคนที่มีอาการของโควิด-19 หรือผลตรวจโควิด-19 เป็นบวกหรือไม่?`
- **Blind Back-Translation (Before):** `(Id10487) During the two weeks before death, did he/they live together with, visit, or care for someone who had COVID-19 symptoms or a positive COVID-19 test result?`
- **Corrected Text:** `(Id10487) ในช่วงสองสัปดาห์ก่อนการเสียชีวิต ผู้เสียชีวิตเคยอยู่ด้วยกัน ไปเยี่ยม หรือดูแลคนที่มีอาการของโควิด-19 หรือผลตรวจโควิด-19 เป็นบวกหรือไม่?`
- **Verified Back-Translation (After):** `(Id10487) During the two weeks before death, did the deceased live with, visit, or care for someone who had symptoms of COVID-19 or a positive COVID-19 test result?`
- **Clinical / Verbal Autopsy Rationale:** Uses informal pronoun `'เขา'` / `'เขา/เธอ'` instead of canonical `'ผู้เสียชีวิต'` (also ambiguous across ages/sexes when `'เขา'` is often heard as masculine). Uses informal pronoun `'เขา'` ('he/they') instead of canonical `'ผู้เสียชีวิต'`. (BT note: Uses pronoun 'เขา' (he/they).)

### M307. `question / Interviewer / label`
- **Item:** `question / Interviewer / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `VA interviewer`
- **Previous Text:** `ผู้สัมภาษณ์ VA (การสัมภาษณ์เพื่อหาสาเหตุการเสียชีวิต)`
- **Blind Back-Translation (Before):** `VA Interviewer (interview to determine cause of death)`
- **Corrected Text:** `ผู้สัมภาษณ์การสอบสวนสาเหตุการเสียชีวิตด้วยวาจา`
- **Verified Back-Translation (After):** `Verbal autopsy interviewer`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'VA' retained.)

### M308. `question / abha_address / label`
- **Item:** `question / abha_address / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `ABHA address of the deceased, if known`
- **Previous Text:** `ที่อยู่ ABHA (บัญชีสุขภาพดิจิทัลของอินเดีย) ของผู้เสียชีวิต ถ้าทราบ`
- **Blind Back-Translation (Before):** `ABHA address (India's digital health account) of the deceased person, if known`
- **Corrected Text:** `ที่อยู่อาภา (บัญชีสุขภาพดิจิทัลของอินเดีย) ของผู้เสียชีวิต ถ้าทราบ`
- **Verified Back-Translation (After):** `Deceased's ABHA address (India's digital health account), if known`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ABHA` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'ABHA' retained.)

### M309. `question / abha_number / hint`
- **Item:** `question / abha_number / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Ayushman Bharat Health Account number, e.g. 12-3456-7890-1234`
- **Previous Text:** `เลขบัญชีสุขภาพ ABHA (Ayushman Bharat คือโครงการประกันสุขภาพของรัฐบาลอินเดีย) เช่น 12-3456-7890-1234`
- **Blind Back-Translation (Before):** `ABHA health account number (Ayushman Bharat is the Indian government's health insurance scheme) such as 12-3456-7890-1234`
- **Corrected Text:** `เลขบัญชีสุขภาพอาภา (อายุชมาน ภารัต คือโครงการประกันสุขภาพของรัฐบาลอินเดีย) เช่น 12-3456-7890-1234`
- **Verified Back-Translation (After):** `ABHA health account number (Ayushman Bharat is the Indian government's health insurance scheme), e.g., 12-3456-7890-1234`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ABHA, Ayushman, Bharat` inside Thai-script string; localize/transliterate into Thai script.

### M310. `question / abha_number / label`
- **Item:** `question / abha_number / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `ABHA number of the deceased (14 digits), if known`
- **Previous Text:** `เลข ABHA (เลขบัญชีสุขภาพดิจิทัลของโครงการ Ayushman Bharat ของอินเดีย) ของผู้เสียชีวิต (14 หลัก) ถ้าทราบ`
- **Blind Back-Translation (Before):** `ABHA number (digital health account number of India's Ayushman Bharat project) of the deceased person (14 digits), if known`
- **Corrected Text:** `เลขอาภา (เลขบัญชีสุขภาพดิจิทัลของโครงการอายุชมาน ภารัต ของอินเดีย) ของผู้เสียชีวิต (14 หลัก) ถ้าทราบ`
- **Verified Back-Translation (After):** `Deceased's ABHA number (digital health account number of India's Ayushman Bharat scheme) (14 digits), if known`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ABHA, Ayushman, Bharat` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'ABHA' and 'Ayushman Bharat' retained.)

### M311. `question / age_child_days / constraint_message`
- **Item:** `question / age_child_days / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Child's age is above 28 days; If response was greater than 60 days, ask respondent to report time in another unit.`
- **Previous Text:** `อายุของเด็กต้องมากกว่า 28 วัน หากคำตอบมากกว่า 60 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกอายุเป็นหน่วยอื่น`
- **Blind Back-Translation (Before):** `The child's age must be more than 28 days. If the answer is more than 60 days, ask the respondent to tell the age in another unit.`
- **Corrected Text:** `อายุของเด็กต้องตั้งแต่ 28 วันขึ้นไป หากคำตอบมากกว่า 60 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกอายุเป็นหน่วยอื่น`
- **Verified Back-Translation (After):** `The child's age must be from 28 days upwards. If the answer is more than 60 days, ask the respondent to state the age in another unit`
- **Clinical / Verbal Autopsy Rationale:** Age boundary gap: `'อายุของเด็กต้องมากกว่า 28 วัน'` ('child age must be > 28 days') excludes exact day 28; change to `'อายุของเด็กต้องตั้งแต่ 28 วันขึ้นไป'` (`>= 28 days`). (BT note: Literally 'มากกว่า 28 วัน' = more than 28 days (>28, excluding day 28).)

### M312. `question / age_group / guidance_hint`
- **Item:** `question / age_group / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This item applies for the electronic data collection format only. If you were unable to complete the full date of birth or date of death you will be forced to select a questionnaire  corresponding to the three age groups: neonate, child or adult. Select the age group of the deceased, based on your assessment of the age of the deceased. Select this option very carefully. If you make a mistake in the age group, important questions will be skipped because some sections of the questionnaire depend on the age group to determine the questions asked. Note that this question is used to determine which sequence of questions to use. This is a required question. If the respondent does not know the exact age, enter the best estimate.</span>`
- **Previous Text:** `<span style="color:blue">รายการนี้ใช้เฉพาะการเก็บข้อมูลแบบอิเล็กทรอนิกส์เท่านั้น หากกรอกวันเดือนปีเกิดหรือวันที่เสียชีวิตไม่ครบ ระบบจะบังคับให้เลือกแบบสอบถามตามกลุ่มอายุ 3 กลุ่ม ได้แก่ ทารกแรกเกิด เด็ก หรือผู้ใหญ่ ให้เลือกกลุ่มอายุของผู้เสียชีวิตตามที่ท่านประเมินจากอายุของผู้เสียชีวิต โปรดเลือกอย่างระมัดระวังมาก ถ้าเลือกกลุ่มอายุผิด คำถามสำคัญจะถูกข้ามไป เพราะบางส่วนของแบบสอบถามใช้กลุ่มอายุกำหนดว่าจะถามคำถามอะไร โปรดทราบว่าคำถามนี้ใช้กำหนดว่าจะใช้ชุดคำถามชุดใด และเป็นคำถามที่ต้องตอบ หากผู้ตอบแบบสอบถามไม่ทราบอายุที่แน่นอน ให้ใส่อายุที่คาดว่าใกล้เคียงที่สุด</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This item is used only for electronic data collection. If the date of birth or date of death is not entered completely, the system will require selecting a questionnaire according to the 3 age groups: neonate, child, or adult. Select the age group of the deceased based on your assessment of the deceased's age. Please select very carefully; if the wrong age group is selected, important questions will be skipped because parts of the questionnaire use the age group to determine which questions to ask. Note that this question determines which set of questions will be used, and it is a required question. If the respondent does not know the exact age, enter the closest estimated age.</span>`
- **Corrected Text:** `<span style="color:blue">รายการนี้ใช้เฉพาะการเก็บข้อมูลแบบอิเล็กทรอนิกส์เท่านั้น หากกรอกวันเดือนปีเกิดหรือวันที่เสียชีวิตไม่ครบ ระบบจะบังคับให้เลือกแบบสอบถามตามกลุ่มอายุ 3 กลุ่ม ได้แก่ ทารกแรกเกิด เด็ก หรือผู้ใหญ่ ให้เลือกกลุ่มอายุของผู้เสียชีวิตตามที่คุณประเมินจากอายุของผู้เสียชีวิต โปรดเลือกอย่างระมัดระวังมาก ถ้าเลือกกลุ่มอายุผิด คำถามสำคัญจะถูกข้ามไป เพราะบางส่วนของแบบสอบถามใช้กลุ่มอายุกำหนดว่าจะถามคำถามอะไร โปรดทราบว่าคำถามนี้ใช้กำหนดว่าจะใช้ชุดคำถามชุดใด และเป็นคำถามที่ต้องตอบ หากผู้ตอบแบบสอบถามไม่ทราบอายุที่แน่นอน ให้ใส่อายุที่คาดว่าใกล้เคียงที่สุด</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This item is for electronic data collection only. If date of birth or date of death is not completely entered, the system will force selection of the questionnaire according to 3 age groups: neonate, child, or adult. Select the age group of the deceased according to your estimate from the deceased's age. Please choose very carefully; if the wrong age group is selected, important questions will be skipped because parts of the questionnaire use the age group to determine which questions will be asked. Please note that this question is used to determine which set of questions will be used, and it is a required question. If the respondent does not know the exact age, enter the closest estimated age</span>`
- **Clinical / Verbal Autopsy Rationale:** Register/pronoun drift: uses formal `'ท่าน'` instead of consistent `'คุณ'` / `'ผู้ตอบแบบสอบถาม'` (or `'ผู้เสียชีวิต'` where referring to the deceased).

### M313. `question / age_neonate_days / guidance_hint`
- **Item:** `question / age_neonate_days / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If you have selected the neonatal questionnaire, you have to enter the age in days. Neonatal age is under 28 days, or 0 to 27 completed days; a valid entry is between 0 and 27. If the neonate is less than 1 day or 24 hours, enter "0" days.</span>`
- **Previous Text:** `<span style="color:blue">หากท่านเลือกแบบสอบถามสำหรับทารกแรกเกิด ท่านต้องใส่อายุเป็นจำนวนวัน ทารกแรกเกิดคืออายุไม่ถึง 28 วัน หรือ 0 ถึง 27 วันเต็ม ค่าที่ใส่ได้คือ 0 ถึง 27 หากทารกอายุไม่ถึง 1 วัน หรือไม่ถึง 24 ชั่วโมง ให้ใส่ "0" วัน</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If you select the questionnaire for a neonate, you must enter the age in days. A neonate is under 28 days old, or 0 to 27 completed days. Valid entries are 0 to 27. If the infant was less than 1 day old, or less than 24 hours, enter "0" days.</span>`
- **Corrected Text:** `<span style="color:blue">หากคุณเลือกแบบสอบถามสำหรับทารกแรกเกิด คุณต้องใส่อายุเป็นจำนวนวัน ทารกแรกเกิดคืออายุไม่ถึง 28 วัน หรือ 0 ถึง 27 วันเต็ม ค่าที่ใส่ได้คือ 0 ถึง 27 หากทารกอายุไม่ถึง 1 วัน หรือไม่ถึง 24 ชั่วโมง ให้ใส่ "0" วัน</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If you selected the questionnaire for a neonate, you must enter the age in number of days. A neonate is under 28 days old, or 0 to 27 completed days. Valid values are 0 to 27. If the infant is under 1 day old, or under 24 hours, enter "0" days</span>`
- **Clinical / Verbal Autopsy Rationale:** Register/pronoun drift: uses formal `'ท่าน'` instead of consistent `'คุณ'` / `'ผู้ตอบแบบสอบถาม'` (or `'ผู้เสียชีวิต'` where referring to the deceased).

### M314. `question / comment / guidance_hint`
- **Item:** `question / comment / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record any additional details about the interviewer here.</span>`
- **Previous Text:** `<span style="color:blue">บันทึกรายละเอียดเพิ่มเติมเกี่ยวกับผู้สัมภาษณ์ที่นี่</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record additional details about the interviewer here</span>`
- **Corrected Text:** `<span style="color:blue">บันทึกรายละเอียดเพิ่มเติมของผู้สัมภาษณ์เกี่ยวกับการสัมภาษณ์ที่นี่</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record the interviewer's additional details about the interview here</span>`
- **Clinical / Verbal Autopsy Rationale:** Interviewer role inversion (from WHO source `'about the interviewer'`): `'บันทึกรายละเอียดเพิ่มเติมเกี่ยวกับผู้สัมภาษณ์ที่นี่'` instructs recording details ABOUT the interviewer instead of BY the interviewer about the interview. (BT note: WARNING: Says 'บันทึกรายละเอียดเพิ่มเติมเกี่ยวกับผู้สัมภาษณ์ที่นี่' ('about the interviewer' = ผู้สัมภาษณ์, instead of 'about the interview' = การสัมภาษณ์)!)

### M315. `question / displayAgeAdult / hint`
- **Item:** `question / displayAgeAdult / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please verify that the age is correct, before you proceed. You will now be filling in the questionnaire for an ADULT.`
- **Previous Text:** `โปรดตรวจสอบว่าอายุถูกต้องก่อนดำเนินการต่อ ต่อไปนี้ท่านจะกรอกแบบสอบถามสำหรับผู้ใหญ่`
- **Blind Back-Translation (Before):** `Please verify that the age is correct before continuing. Next, you will fill out the questionnaire for an adult`
- **Corrected Text:** `โปรดตรวจสอบว่าอายุถูกต้องก่อนดำเนินการต่อ ต่อไปนี้คุณจะกรอกแบบสอบถามสำหรับผู้ใหญ่`
- **Verified Back-Translation (After):** `Please verify that the age is correct before proceeding. Next, you will fill out the questionnaire for an adult`
- **Clinical / Verbal Autopsy Rationale:** Register/pronoun drift: uses formal `'ท่าน'` instead of consistent `'คุณ'` / `'ผู้ตอบแบบสอบถาม'` (or `'ผู้เสียชีวิต'` where referring to the deceased). (BT note: Uses polite pronoun 'ท่าน' instead of 'คุณ'; no '(ADULT)' tag.)

### M316. `question / displayAgeChild / hint`
- **Item:** `question / displayAgeChild / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please verify that the age is correct, before you proceed. You will now be filling in the questionnaire for a CHILD.`
- **Previous Text:** `กรุณาตรวจสอบว่าอายุถูกต้องก่อนดำเนินการต่อ ต่อไปนี้คุณจะกรอกแบบสอบถามสำหรับเด็ก (CHILD)`
- **Blind Back-Translation (Before):** `Please verify that the age is correct before continuing. Next, you will fill out the questionnaire for a child (CHILD)`
- **Corrected Text:** `กรุณาตรวจสอบว่าอายุถูกต้องก่อนดำเนินการต่อ ต่อไปนี้คุณจะกรอกแบบสอบถามสำหรับเด็ก`
- **Verified Back-Translation (After):** `Please verify that the age is correct before proceeding. Next, you will fill out the questionnaire for a child`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `CHILD` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains raw English '(CHILD)'.)

### M317. `question / displayAgeNeonate / hint`
- **Item:** `question / displayAgeNeonate / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please verify that the age is correct, before you proceed. You will now be filling in the questionnaire for a NEONATE.`
- **Previous Text:** `กรุณาตรวจสอบว่าอายุถูกต้องก่อนดำเนินการต่อ ต่อไปนี้คุณจะกรอกแบบสอบถามสำหรับทารกแรกเกิด (NEONATE)`
- **Blind Back-Translation (Before):** `Please verify that the age is correct before continuing. Next, you will fill out the questionnaire for a newborn baby (NEONATE)`
- **Corrected Text:** `กรุณาตรวจสอบว่าอายุถูกต้องก่อนดำเนินการต่อ ต่อไปนี้คุณจะกรอกแบบสอบถามสำหรับทารกแรกเกิด`
- **Verified Back-Translation (After):** `Please verify that the age is correct before proceeding. Next, you will fill out the questionnaire for a neonate`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `NEONATE` inside Thai-script string; localize/transliterate into Thai script. (BT note: Contains raw English '(NEONATE)'.)

### M318. `question / id10120_unit / guidance_hint`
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
<span style="color:blue">เลือกหน่วยที่เหมาะสมที่สุดตามคำตอบ – วัน เดือน หรือปี ถ้าไม่ถึง 24 ชั่วโมง ให้เลือกวันและใส่ “0” ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเป็นเดือนหรือปี ถ้าคำตอบมากกว่า 11 เดือน ให้ขอให้บอกเป็นปี คำตอบที่ใช้ได้ต้องน้อยกว่าอายุเมื่อเสียชีวิตของเด็ก ถ้าผู้ตอบแบบสอบถามจำระยะเวลาการเจ็บป่วยได้ไม่แน่ชัด ให้ถามนำและบันทึกตามสิ่งที่สำคัญทางการแพทย์:</span>
<span style="color:blue">● ถ้าผู้เสียชีวิตเจ็บป่วยไม่ถึง 3 สัปดาห์ - ผู้สัมภาษณ์ใส่ 14 วัน;</span>
<span style="color:blue">● ถ้าผู้เสียชีวิตเจ็บป่วยมากกว่า 3 สัปดาห์ - ผู้สัมภาษณ์ใส่ 1 เดือน</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the most appropriate unit based on the answer – days, months, or years. If less than 24 hours, select days and enter “0”. If the answer is more than 30 days, ask the respondent to state it in months or years. If the answer is more than 11 months, ask them to state it in years. Valid answers must be less than the child's age at death. If the respondent cannot clearly recall the duration of illness, prompt and record according to clinical significance:</span>
<span style="color:blue">● If the deceased was ill for less than 3 weeks - interviewer enters 14 days;</span>
<span style="color:blue">● If the deceased was ill for more than 3 weeks - interviewer enters 1 month</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">เลือกหน่วยที่เหมาะสมที่สุดตามคำตอบ – วัน เดือน หรือปี ถ้าไม่ถึง 24 ชั่วโมง ให้เลือกวันและใส่ “0” ถ้าคำตอบมากกว่า 30 วัน ให้ขอให้ผู้ตอบแบบสอบถามบอกเป็นเดือนหรือปี ถ้าคำตอบมากกว่า 11 เดือน ให้ขอให้บอกเป็นปี คำตอบที่ใช้ได้ต้องน้อยกว่าอายุเมื่อเสียชีวิตของเด็ก ถ้าผู้ตอบแบบสอบถามจำระยะเวลาการเจ็บป่วยได้ไม่แน่ชัด ให้ถามนำและบันทึกตามสิ่งที่สำคัญทางการแพทย์:</span>
<span style="color:blue">● ถ้าผู้เสียชีวิตเจ็บป่วยไม่ถึง 3 สัปดาห์ - ผู้สัมภาษณ์ใส่ 14 วัน;</span>
<span style="color:blue">● ถ้าผู้เสียชีวิตเจ็บป่วยอย่างน้อย 3 สัปดาห์ - ผู้สัมภาษณ์ใส่ 1 เดือน</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Choose the most appropriate unit according to the answer – days, months, or years. If less than 24 hours, select days and enter “0”. If the answer is more than 30 days, ask the respondent to state it in months or years. If the answer is more than 11 months, ask them to state it in years. Valid answers must be less than the child's age at death. If the respondent cannot remember the duration of illness with certainty, ask a leading question and record according to what is medically important:</span>
<span style="color:blue">● if the deceased was ill for less than 3 weeks - interviewer enters 14 days;</span>
<span style="color:blue">● if the deceased was ill for at least 3 weeks - interviewer enters 1 month</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'น้อยกว่า 3 สัปดาห์'` (<3 weeks) vs `'มากกว่า 3/สาม สัปดาห์'` (>3 weeks), leaving exact 3 weeks orphaned; align upper branch to `'อย่างน้อย 3 สัปดาห์'` (>=3 weeks).

### M319. `question / id10120_unit / hint`
- **Item:** `question / id10120_unit / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was s(h)e ill for less than 3 weeks (interviewer enter 14 days); or more that three weeks (interviewer to enter 1 month) before death?`
- **Previous Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: ผู้เสียชีวิตเจ็บป่วยไม่ถึง 3 สัปดาห์ (ผู้สัมภาษณ์ใส่ 14 วัน) หรือมากกว่า 3 สัปดาห์ (ผู้สัมภาษณ์ใส่ 1 เดือน) ก่อนเสียชีวิต?`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, probe: Was the deceased ill less than 3 weeks (interviewer enters 14 days) or more than 3 weeks (interviewer enters 1 month) before death?`
- **Corrected Text:** `ถ้าผู้ตอบแบบสอบถามตอบไม่ได้ ให้ถามนำว่า: ผู้เสียชีวิตเจ็บป่วยไม่ถึง 3 สัปดาห์ (ผู้สัมภาษณ์ใส่ 14 วัน) หรืออย่างน้อย 3 สัปดาห์ (ผู้สัมภาษณ์ใส่ 1 เดือน) ก่อนเสียชีวิต?`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask a leading question: was the deceased ill for less than 3 weeks (interviewer enters 14 days) or at least 3 weeks (interviewer enters 1 month) before death?`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'น้อยกว่า 3 สัปดาห์'` (<3 weeks) vs `'มากกว่า 3/สาม สัปดาห์'` (>3 weeks), leaving exact 3 weeks orphaned; align upper branch to `'อย่างน้อย 3 สัปดาห์'` (>=3 weeks). (BT note: Literally 'ไม่ถึง 3 สัปดาห์' (<3 weeks) vs 'มากกว่า 3 สัปดาห์' (>3 weeks), omitting exact 3 weeks.)

### M320. `question / interview_outcome / hint`
- **Item:** `question / interview_outcome / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Set on submit: Refused when consent was not given, Completed when every required question is answered. Otherwise choose Partially completed or Respondent unavailable.`
- **Previous Text:** `ระบบกำหนดเมื่อกดส่งข้อมูล: เลือก “ปฏิเสธ” เมื่อไม่ได้รับความยินยอม เลือก “เสร็จสมบูรณ์” เมื่อตอบคำถามที่จำเป็นครบทุกข้อ นอกเหนือจากนี้ให้เลือก “เสร็จบางส่วน” หรือ “ไม่พบผู้ตอบแบบสอบถาม”`
- **Blind Back-Translation (Before):** `System sets when pressing submit data: select “Refused” when consent was not obtained, select “Completed” when every required question is answered, otherwise select “Partially completed” or “Respondent not found”`
- **Corrected Text:** `ระบบกำหนดอัตโนมัติเมื่อกดส่งข้อมูล: "ปฏิเสธ" เมื่อไม่ได้รับความยินยอม "ตอบครบแล้ว" เมื่อตอบคำถามที่จำเป็นครบทุกข้อ นอกเหนือจากนี้จะเป็น "ตอบบางส่วน" หรือ "ผู้ตอบแบบสอบถามไม่อยู่"`
- **Verified Back-Translation (After):** `System sets automatically upon submitting data: "Refused" when consent is not obtained, "Completed" when all required questions are answered; otherwise it will be "Partial" or "Respondent absent"`
- **Clinical / Verbal Autopsy Rationale:** Quoted option mismatches + manual-select wording on auto-set field: quotes `'"เสร็จสมบูรณ์"'`, `'"เสร็จบางส่วน"'`, and `'"ไม่พบผู้ตอบแบบสอบถาม"'` instead of exact `INTERVIEW_OUTCOME` choice labels `'"ตอบครบแล้ว"'`, `'"ตอบบางส่วน"'`, `'"ผู้ตอบแบบสอบถามไม่อยู่"'`, and uses `'เลือก'` ('select') instead of passive auto-set status wording. (BT note: Starts with 'System sets' but uses 'เลือก' (select) for each outcome; localized outcome names.)

### M321. `question / isNeonatal / label`
- **Item:** `question / isNeonatal / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The deceased person is a Neonate`
- **Previous Text:** `ผู้เสียชีวิตเป็นทารกแรกเกิด (อายุไม่เกิน 28 วัน)`
- **Blind Back-Translation (Before):** `The deceased person is a newborn infant (age not exceeding 28 days)`
- **Corrected Text:** `ผู้เสียชีวิตเป็นทารกแรกเกิด (อายุน้อยกว่า 28 วัน)`
- **Verified Back-Translation (After):** `The deceased is a neonate (age less than 28 days)`
- **Clinical / Verbal Autopsy Rationale:** Strict `< 28` days neonatal boundary defect: inserted parenthetical `'(อายุไม่เกิน 28 วัน)'` ('age not exceeding 28 days', `<= 28`) includes day 28 instead of `< 28` days (`'(อายุน้อยกว่า 28 วัน)'` / `0–27` completed days). (BT note: BOUNDARY DEFECT: Adds '(อายุไม่เกิน 28 วัน)' ('age not exceeding / up to 28 days', <= 28 days instead of < 28 days)!)

### M322. `question / isNeonatal1 / label`
- **Item:** `question / isNeonatal1 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The deceased person is a Neonate`
- **Previous Text:** `ผู้เสียชีวิตเป็นทารกแรกเกิด (อายุไม่เกิน 28 วัน)`
- **Blind Back-Translation (Before):** `The deceased person is a newborn infant (age not exceeding 28 days)`
- **Corrected Text:** `ผู้เสียชีวิตเป็นทารกแรกเกิด (อายุน้อยกว่า 28 วัน)`
- **Verified Back-Translation (After):** `The deceased is a neonate (age less than 28 days)`
- **Clinical / Verbal Autopsy Rationale:** Strict `< 28` days neonatal boundary defect: inserted parenthetical `'(อายุไม่เกิน 28 วัน)'` ('age not exceeding 28 days', `<= 28`) includes day 28 instead of `< 28` days (`'(อายุน้อยกว่า 28 วัน)'` / `0–27` completed days). (BT note: BOUNDARY DEFECT: Adds '(อายุไม่เกิน 28 วัน)' ('age not exceeding / up to 28 days', i.e. <= 28 days instead of < 28 days)!)

### M323. `question / isNeonatal2 / label`
- **Item:** `question / isNeonatal2 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The deceased person is a Neonate`
- **Previous Text:** `ผู้เสียชีวิตเป็นทารกแรกเกิด (อายุไม่เกิน 28 วัน)`
- **Blind Back-Translation (Before):** `The deceased person is a newborn infant (age not exceeding 28 days)`
- **Corrected Text:** `ผู้เสียชีวิตเป็นทารกแรกเกิด (อายุน้อยกว่า 28 วัน)`
- **Verified Back-Translation (After):** `The deceased is a neonate (age less than 28 days)`
- **Clinical / Verbal Autopsy Rationale:** Strict `< 28` days neonatal boundary defect: inserted parenthetical `'(อายุไม่เกิน 28 วัน)'` ('age not exceeding 28 days', `<= 28`) includes day 28 instead of `< 28` days (`'(อายุน้อยกว่า 28 วัน)'` / `0–27` completed days). (BT note: BOUNDARY DEFECT: Adds '(อายุไม่เกิน 28 วัน)' ('age not exceeding / up to 28 days', <= 28 days instead of < 28 days)!)

### M324. `question / language / guidance_hint`
- **Item:** `question / language / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Select the language used for the interview. The options of answers for this field are programmable at the project level. For instructions on how to modify the answer options for the questions, please refer to the ODK for VA: A quick guide. For changing the answers, in the choice worksheet of the ODK VA instrument at lines 3-5 it is possible to replace the values in the label column (currently English, Language 2, Language 3) with the languages used in the VA settings. If less than 3 languages are used, is it possible to remove one or more rows, or if more than 3 are used, is it possible to add one or more rows with the other languages (e.g language 4 Language 4).</span>`
- **Previous Text:** `<span style="color:blue">เลือกภาษาที่ใช้ในการสัมภาษณ์ ตัวเลือกคำตอบของช่องนี้ตั้งค่าได้ในระดับโครงการ สำหรับวิธีแก้ไขตัวเลือกคำตอบของคำถาม โปรดดูคู่มือ ODK for VA: A quick guide หากต้องการเปลี่ยนตัวเลือกคำตอบ ในแผ่นงาน choice ของแบบฟอร์ม ODK VA บรรทัดที่ 3-5 สามารถแทนที่ค่าในคอลัมน์ label (ปัจจุบันคือ English, Language 2, Language 3) ด้วยภาษาที่ใช้ในพื้นที่ที่ทำ VA ได้ ถ้าใช้ภาษาน้อยกว่า 3 ภาษา สามารถลบแถวออกได้หนึ่งแถวหรือมากกว่า หรือถ้าใช้มากกว่า 3 ภาษา สามารถเพิ่มแถวสำหรับภาษาอื่นๆ ได้ (เช่น language 4 Language 4)</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Select the language used in the interview. The answer options for this field are configurable at the project level. For how to edit the answer options of the question, please refer to the manual ODK for VA: A quick guide. To change the answer options, in the choice worksheet of the ODK VA form, lines 3-5, you can replace the values in the label column (currently English, Language 2, Language 3) with the languages used in the area conducting VA. If fewer than 3 languages are used, one or more rows can be deleted, or if more than 3 languages are used, rows can be added for other languages (e.g., language 4 Language 4).</span>`
- **Corrected Text:** `<span style="color:blue">เลือกภาษาที่ใช้ในการสัมภาษณ์ ตัวเลือกคำตอบของช่องนี้ตั้งค่าได้ในระดับโครงการ สำหรับวิธีแก้ไขตัวเลือกคำตอบของคำถาม โปรดดูคู่มือฉบับย่อการใช้งานโอดีเคสำหรับการสัมภาษณ์หาสาเหตุการเสียชีวิต หากต้องการเปลี่ยนตัวเลือกคำตอบ ในแผ่นงานตัวเลือกของแบบฟอร์มโอดีเค บรรทัดที่ 3-5 สามารถแทนที่ค่าในคอลัมน์ป้ายชื่อ (ปัจจุบันคือ ภาษาอังกฤษ ภาษาที่ 2 ภาษาที่ 3) ด้วยภาษาที่ใช้ในพื้นที่ที่ทำแบบสอบถามได้ ถ้าใช้ภาษาน้อยกว่า 3 ภาษา สามารถลบแถวออกได้หนึ่งแถวหรือมากกว่า หรือถ้าใช้มากกว่า 3 ภาษา สามารถเพิ่มแถวสำหรับภาษาอื่น ๆ ได้ (เช่น ภาษาที่ 4 ภาษาที่ 4)</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Select the language used in the interview. The answer choices for this field can be configured at the project level. For how to edit the question's answer choices, please see the ODK Quick Start Guide for verbal autopsy interviews. If you want to change the answer choices, in the choices sheet of the ODK form, rows 3-5 can replace the values in the label column (currently English, Language 2, Language 3) with the languages used in the area where the questionnaire is administered. If fewer than 3 languages are used, one or more rows can be deleted, or if more than 3 languages are used, rows for additional languages can be added (e.g., Language 4 Language 4)</span>`
- **Clinical / Verbal Autopsy Rationale:** Contains untranslated English ODK strings: `'ODK for VA: A quick guide'`, `'choice'`, `'label'`, `'English, Language 2, Language 3'`, `'language 4 Language 4'`. Retains raw English/Latin token(s) `ODK, for, VA, A, quick, guide, choice, label, English, Language, language` inside Thai-script string; localize/transliterate into Thai script.

### M325. `question / md_im1 / label`
- **Item:** `question / md_im1 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 01`
- **Previous Text:** `ภาพเอกสารทางการแพทย์ 01`
- **Blind Back-Translation (Before):** `Medical document image 01`
- **Corrected Text:** `รูปเอกสารทางการแพทย์ 01`
- **Verified Back-Translation (After):** `Medical document photo 01`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 template drift (`md_im1`–`md_im30`): uses `'ภาพเอกสารทางการแพทย์'` whereas 25/30 items (`md_im02`–`05`, `10`–`30`) use `'รูปเอกสารทางการแพทย์'`; standardize all 30 labels. (BT note: Uses 'ภาพเอกสารทางการแพทย์' on 01, 06-09 vs 'รูปเอกสารทางการแพทย์' on 02-05, 10-22 (template drift).)

### M326. `question / md_im6 / label`
- **Item:** `question / md_im6 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 06`
- **Previous Text:** `ภาพเอกสารทางการแพทย์ 06`
- **Blind Back-Translation (Before):** `Medical document image 06`
- **Corrected Text:** `รูปเอกสารทางการแพทย์ 06`
- **Verified Back-Translation (After):** `Medical document photo 06`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 template drift (`md_im1`–`md_im30`): uses `'ภาพเอกสารทางการแพทย์'` whereas 25/30 items (`md_im02`–`05`, `10`–`30`) use `'รูปเอกสารทางการแพทย์'`; standardize all 30 labels. (BT note: Uses 'ภาพ' instead of 'รูป'.)

### M327. `question / md_im7 / label`
- **Item:** `question / md_im7 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 07`
- **Previous Text:** `ภาพเอกสารทางการแพทย์ 07`
- **Blind Back-Translation (Before):** `Medical document image 07`
- **Corrected Text:** `รูปเอกสารทางการแพทย์ 07`
- **Verified Back-Translation (After):** `Medical document photo 07`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 template drift (`md_im1`–`md_im30`): uses `'ภาพเอกสารทางการแพทย์'` whereas 25/30 items (`md_im02`–`05`, `10`–`30`) use `'รูปเอกสารทางการแพทย์'`; standardize all 30 labels. (BT note: Uses 'ภาพ' instead of 'รูป'.)

### M328. `question / md_im8 / label`
- **Item:** `question / md_im8 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 08`
- **Previous Text:** `ภาพเอกสารทางการแพทย์ 08`
- **Blind Back-Translation (Before):** `Medical document image 08`
- **Corrected Text:** `รูปเอกสารทางการแพทย์ 08`
- **Verified Back-Translation (After):** `Medical document photo 08`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 template drift (`md_im1`–`md_im30`): uses `'ภาพเอกสารทางการแพทย์'` whereas 25/30 items (`md_im02`–`05`, `10`–`30`) use `'รูปเอกสารทางการแพทย์'`; standardize all 30 labels. (BT note: Uses 'ภาพ' instead of 'รูป'.)

### M329. `question / md_im9 / label`
- **Item:** `question / md_im9 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Medical Document Image 09`
- **Previous Text:** `ภาพเอกสารทางการแพทย์ 09`
- **Blind Back-Translation (Before):** `Medical document image 09`
- **Corrected Text:** `รูปเอกสารทางการแพทย์ 09`
- **Verified Back-Translation (After):** `Medical document photo 09`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 template drift (`md_im1`–`md_im30`): uses `'ภาพเอกสารทางการแพทย์'` whereas 25/30 items (`md_im02`–`05`, `10`–`30`) use `'รูปเอกสารทางการแพทย์'`; standardize all 30 labels. (BT note: Uses 'ภาพ' instead of 'รูป'.)

### M330. `question / neonatal_childA / label`
- **Item:** `question / neonatal_childA / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Neonatal child questions part A`
- **Previous Text:** `คำถามเกี่ยวกับทารกแรกเกิดและเด็ก ส่วน A`
- **Blind Back-Translation (Before):** `Questions about newborn infants and children Part A`
- **Corrected Text:** `คำถามเกี่ยวกับทารกแรกเกิดและเด็ก ส่วน ก`
- **Verified Back-Translation (After):** `Questions about neonates and children, Part A`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `A` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'A' used.)

### M331. `question / neonatal_childB / label`
- **Item:** `question / neonatal_childB / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(neonatal_childB) Neonatal child questions part B`
- **Previous Text:** `(neonatal_childB) คำถามเกี่ยวกับทารกแรกเกิดและเด็ก ส่วน B`
- **Blind Back-Translation (Before):** `(neonatal_childB) Questions about newborn infants and children Part B`
- **Corrected Text:** `(neonatal_childB) คำถามเกี่ยวกับทารกแรกเกิดและเด็ก ส่วน ข`
- **Verified Back-Translation (After):** `(neonatal_childB) Questions about neonates and children, Part B`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `B` inside Thai-script string; localize/transliterate into Thai script.

### M332. `question / neonatal_childC / label`
- **Item:** `question / neonatal_childC / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Neonatal child questions part C`
- **Previous Text:** `คำถามเกี่ยวกับทารกแรกเกิดและเด็ก ส่วน C`
- **Blind Back-Translation (Before):** `Questions about newborn infants and children Part C`
- **Corrected Text:** `คำถามเกี่ยวกับทารกแรกเกิดและเด็ก ส่วน ค`
- **Verified Back-Translation (After):** `Questions about neonates and children, Part C`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `C` inside Thai-script string; localize/transliterate into Thai script. (BT note: Raw Latin 'C' used.)

### M333. `question / note_s_s / label`
- **Item:** `question / note_s_s / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Explain to the respondent that the following section contains a series of questions on whether diagnosis from a health professional was obtained for a number of illnesses. Clarify that the aim of this series is on medical diagnosis of specific illnesses, and not on signs and symptoms or the perceived cause of death by the respondent.`
- **Previous Text:** `อธิบายให้ผู้ตอบแบบสอบถามทราบว่าในส่วนต่อไปนี้จะมีคำถามหลายข้อ ถามว่าเคยได้รับการวินิจฉัยจากบุคลากรทางการแพทย์สำหรับการเจ็บป่วยต่าง ๆ หรือไม่ ทำให้ชัดเจนว่าจุดประสงค์ของคำถามชุดนี้คือการวินิจฉัยทางการแพทย์ของโรคเฉพาะ ไม่ใช่เรื่องอาการ หรือสาเหตุการเสียชีวิตตามที่ผู้ตอบแบบสอบถามคิด`
- **Blind Back-Translation (Before):** `Explain to the respondent that in the next section there will be several questions asking whether a diagnosis from medical personnel was ever received for various illnesses. Make clear that the purpose of this set of questions is medical diagnosis of specific diseases, not symptoms or the cause of death according to what the respondent thinks`
- **Corrected Text:** `อธิบายให้ผู้ตอบแบบสอบถามทราบว่าในส่วนต่อไปนี้จะมีคำถามหลายข้อ ถามว่าผู้เสียชีวิตเคยได้รับการวินิจฉัยจากบุคลากรทางการแพทย์สำหรับการเจ็บป่วยต่าง ๆ หรือไม่ ทำให้ชัดเจนว่าจุดประสงค์ของคำถามชุดนี้คือการวินิจฉัยทางการแพทย์ของโรคเฉพาะ ไม่ใช่เรื่องอาการ หรือสาเหตุการเสียชีวิตตามที่ผู้ตอบแบบสอบถามคิด`
- **Verified Back-Translation (After):** `Explain to the respondent that in the following section there will be several questions asking whether the deceased had ever been diagnosed by healthcare personnel for various illnesses. Make it clear that the purpose of this set of questions is medical diagnosis of specific diseases, not symptoms or cause of death as thought by the respondent`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`'ผู้เสียชีวิต'`). (BT note: Omits explicit deceased referent ('whether the deceased had received a diagnosis').)

### M334. `question / noteccd / label`
- **Item:** `question / noteccd / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Death certificate with cause of death: "This refers to the medical certificate of cause of death (show image of local medical certificate of cause of death if available)."`
- **Previous Text:** `มรณบัตร (ใบรับรองการตาย) ที่ระบุสาเหตุการเสียชีวิต: "หมายถึงใบรับรองแพทย์ที่ระบุสาเหตุการเสียชีวิต (ถ้ามี ให้แสดงภาพใบรับรองแพทย์ที่ระบุสาเหตุการเสียชีวิตของท้องถิ่น)"`
- **Blind Back-Translation (Before):** `Death certificate (มรณบัตร) stating cause of death: "Refers to the medical certificate stating cause of death (if available, show a picture of the local medical certificate stating cause of death)"`
- **Corrected Text:** `ใบรับรองแพทย์ระบุสาเหตุการเสียชีวิต: "หมายถึงใบรับรองแพทย์ที่ระบุสาเหตุการเสียชีวิต (ถ้ามี ให้แสดงภาพใบรับรองแพทย์ที่ระบุสาเหตุการเสียชีวิตของท้องถิ่น)"`
- **Verified Back-Translation (After):** `Medical certificate of cause of death: "Refers to the medical certificate stating the cause of death (if available, show a picture of the local medical certificate stating the cause of death)"`
- **Clinical / Verbal Autopsy Rationale:** Conflates MCCOD (`ใบรับรองแพทย์ระบุสาเหตุการเสียชีวิต`) with civil death certificate (`มรณบัตร (ใบรับรองการตาย)`), blurring `Id10069_a` (civil registry) and `Id10462`–`Id10473` (MCCOD). (BT note: Header uses 'มรณบัตร (ใบรับรองการตาย)' (civil death certificate term) for MCCOD.)

### M335. `question / noteend / guidance_hint`
- **Item:** `question / noteend / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Record any additional details about the interviewer here.`
- **Previous Text:** `บันทึกรายละเอียดเพิ่มเติมเกี่ยวกับผู้สัมภาษณ์ไว้ที่นี่`
- **Blind Back-Translation (Before):** `Record additional details about the interviewer here`
- **Corrected Text:** `บันทึกรายละเอียดเพิ่มเติมของผู้สัมภาษณ์เกี่ยวกับการสัมภาษณ์ไว้ที่นี่`
- **Verified Back-Translation (After):** `Record the interviewer's additional details about the interview here`
- **Clinical / Verbal Autopsy Rationale:** Interviewer role inversion + missing HTML span: `'บันทึกรายละเอียดเพิ่มเติมเกี่ยวกับผู้สัมภาษณ์ไว้ที่นี่'` instructs recording details ABOUT the interviewer instead of BY the interviewer about the interview (`'บันทึกรายละเอียดเพิ่มเติมของผู้สัมภาษณ์เกี่ยวกับการสัมภาษณ์ไว้ที่นี่'`); also drops the `<span style="color:blue">...</span>` wrapper. (BT note: WARNING: Says 'บันทึกรายละเอียดเพิ่มเติมเกี่ยวกับผู้สัมภาษณ์ไว้ที่นี่' ('about the interviewer' = ผู้สัมภาษณ์, instead of 'about the interview' = การสัมภาษณ์)! Also missing <span style="color:blue"> wrapper.)

### M336. `question / noteend / label`
- **Item:** `question / noteend / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `[ Inform the respondent that the VA interview has come to an end. Thank the respondent for their time and answers, and ask if the respondent has any question(s) or comment(s) to make. Use this section to record any additional details you and/or the respondent have about the interview. ]`
- **Previous Text:** `[ แจ้งผู้ตอบแบบสอบถามว่าการสัมภาษณ์ VA (การสอบถามเพื่อหาสาเหตุการเสียชีวิต) จบแล้ว กล่าวขอบคุณผู้ตอบแบบสอบถามที่สละเวลาและตอบคำถาม แล้วถามว่ามีคำถามหรือความเห็นอะไรเพิ่มเติมหรือไม่ ใช้ส่วนนี้บันทึกรายละเอียดเพิ่มเติมที่คุณและ/หรือผู้ตอบแบบสอบถามมีเกี่ยวกับการสัมภาษณ์ ]`
- **Blind Back-Translation (Before):** `[ Inform the respondent that the VA interview (inquiry to determine cause of death) is finished. Thank the respondent for taking the time and answering the questions, then ask whether there are any further questions or comments. Use this section to record any additional details that you and/or the respondent have about the interview ]`
- **Corrected Text:** `[ แจ้งผู้ตอบแบบสอบถามว่าการสัมภาษณ์เพื่อหาสาเหตุการเสียชีวิตจบแล้ว กล่าวขอบคุณผู้ตอบแบบสอบถามที่สละเวลาและตอบคำถาม แล้วถามว่ามีคำถามหรือความเห็นอะไรเพิ่มเติมหรือไม่ ใช้ส่วนนี้บันทึกรายละเอียดเพิ่มเติมที่คุณและ/หรือผู้ตอบแบบสอบถามมีเกี่ยวกับการสัมภาษณ์ ]`
- **Verified Back-Translation (After):** `[ Inform the respondent that the interview to find the cause of death has ended. Thank the respondent for sparing their time and answering the questions, and ask whether they have any additional questions or comments. Use this section to record additional details that you and/or the respondent have about the interview. ]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Thai-script string; localize/transliterate into Thai script. Remove duplicated phrase การสัมภาษณ์. (BT note: Raw Latin 'VA' retained.)

### M337. `question / noteon / guidance_hint`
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
<span style="color:blue"> ให้ขอให้ผู้ตอบแบบสอบถามเล่าเหตุการณ์ที่นำไปสู่การเสียชีวิต โดยอ่านว่า “ขอบคุณสำหรับข้อมูลค่ะ/ครับ ตอนนี้ช่วยเล่าด้วยคำพูดของคุณเองเกี่ยวกับเหตุการณ์ที่นำไปสู่การเสียชีวิตได้ไหมคะ/ครับ” ระหว่างที่ผู้ตอบแบบสอบถามเล่า ให้จดบันทึกรายละเอียดของสิ่งที่พูดถึง หรืออัดเสียงคำตอบหากทำได้ ต้องแน่ใจว่าจับประเด็นสำคัญได้ เช่น สัญญาณและอาการ ช่วงเวลาที่ไปหาการรักษา และจุดที่ต้องถามให้ชัดเจนขึ้น หากใช้ระบบบันทึกข้อมูลอิเล็กทรอนิกส์ (เช่น ODK) ให้พิมพ์บันทึกลงในระบบหลังจบการสัมภาษณ์ เมื่อผู้ตอบแบบสอบถามเล่าช่วงแรกจบแล้ว ให้ถามเพิ่มเติมตามความเหมาะสม:</span>
<span style="color:blue"> ● การสังเกตเห็นอาการ (เริ่มสังเกตเห็นอาการแรกเมื่อไร ผู้เสียชีวิตมีอาการอื่นอะไรอีก ผู้ตอบแบบสอบถาม/ครอบครัวรู้ว่าอาการรุนแรงเมื่อไร ใครเป็นคนสังเกตเห็นอาการแรกและอาการที่รุนแรงที่สุด);</span>
<span style="color:blue"> ● ระยะเวลา (ใช้เวลานานแค่ไหนจากอาการแรกจนรู้ว่าอาการรุนแรง); </span>
<span style="color:blue"> ● สิ่งที่ทำที่บ้านและนอกบ้าน (หลังจากมีอาการแรก และหลังจากมีอาการรุนแรง นานเท่าไรจึงทำอะไรสักอย่าง ทำอะไรบ้าง มีการให้การรักษาอะไรหรือไม่ เป็นการรักษาอะไร ใครเป็นคนตัดสินใจว่าจะพาไปหรือไม่พาไปรับการรักษา เหตุผลที่ตัดสินใจเช่นนั้น หากไม่ได้พาไปรับการรักษานอกบ้าน เพราะอะไร)</span>
<span style="color:blue"> ● การเดินทาง (ใช้เวลานานแค่ไหนตั้งแต่ตัดสินใจพาไปรับการรักษานอกบ้านจนได้พาหนะ ใช้พาหนะแบบไหนไปยังที่รักษาแห่งแรกและที่ที่อาจมีการส่งตัวไปรักษาต่อ ใช้เวลาเดินทางนานเท่าไร มีความล่าช้าอะไรเกิดขึ้นก่อนถึงที่รักษาหรือไม่) </span>
<span style="color:blue"> ● การปฏิบัติของผู้ให้บริการ (คำแนะนำที่ให้ การรักษาที่ให้ รอนานแค่ไหนกว่าจะได้รับการรักษาหลังไปถึงสถานบริการสุขภาพ ประวัติการส่งตัวไปรักษาต่อทั้งหมด เวลาที่ส่งตัวไปรักษาต่อ เวลาที่ใช้เดินทางไปและระหว่างสถานพยาบาล เหตุผลที่ไม่ไปหรือล่าช้าในการส่งตัวไปรักษาต่อ ประสบการณ์ในการส่งตัวไปรักษาต่อ)</span>
<span style="color:blue"> เมื่อพยายามหาว่าอาจเป็นการเสียชีวิตจากโควิด-19 (COVID-19) หรือไม่ คำบอกเล่าแบบเปิดจะมีประโยชน์มากในการค้นหารายละเอียดและข้อมูลสำคัญที่ไม่อยู่ในส่วนคำถามปิดของแบบสอบถาม VA (การสอบถามสาเหตุการเสียชีวิตจากญาติ) สำหรับแนวทางว่าควรถามอะไรเพื่อหาข้อมูลที่เกี่ยวกับโควิด-19 จากผู้ตอบแบบสอบถาม ให้ดูคู่มือแนวทาง PCVA (การวินิจฉัยสาเหตุการเสียชีวิตโดยแพทย์จากข้อมูลที่ญาติบอก) (จะเผยแพร่ไว้ที่หน้าเว็บมาตรฐาน VA ขององค์การอนามัยโลก) รายการตรวจสอบด้านล่างเป็นรายการหัวข้อเพิ่มเติมที่อาจบันทึกไว้ในคำบอกเล่าแบบเปิด หากพบระหว่างการสัมภาษณ์ คุณสามารถบันทึกหัวข้อเพิ่มเติมได้เลย แม้จะไม่อยู่ในรายการตรวจสอบก็ตาม </span>
<span style="color:blue"> รายการตรวจสอบหัวข้อเพิ่มเติมที่ต้องบันทึกในช่องว่างของคำบอกเล่าแบบเปิด</span>
<span style="color:blue"> ● หากมีความเห็นอย่างเป็นทางการจากตำรวจหรือแพทย์นิติเวชเกี่ยวกับสาเหตุการเสียชีวิต ซึ่งเจ้าหน้าที่ในพื้นที่เป็นผู้ให้ (มักเป็นกรณีอุบัติเหตุหรือการบาดเจ็บ) ข้อมูลเพิ่มเติมเกี่ยวกับการบาดเจ็บ หากครอบครัวแจ้งว่ามีการบาดเจ็บ ให้บันทึกรายละเอียดของการบาดเจ็บ (ชนิด สาเหตุหรือวิธีที่เกิด สถานที่เกิดเหตุ และส่วนของร่างกายที่บาดเจ็บ);</span>
<span style="color:blue"> ● หากเป็นการทำร้ายตัวเอง แม้คุณจะไม่ได้ถาม;</span>
<span style="color:blue"> ● หากเป็นอุบัติเหตุจากการเดินทางที่ไม่ใช่บนท้องถนน เช่น การบาดเจ็บถึงแก่ชีวิตจากรถไฟ / เรือ / เครื่องบิน; </span>
<span style="color:blue"> ● หากเป็นการตกหรือหกล้ม ให้บันทึกส่วนของร่างกายที่บาดเจ็บ; </span>
<span style="color:blue"> ● หากเป็นการได้รับสารพิษจากยาฆ่าแมลง น้ำมันก๊าด หรือสารเคมีอื่นๆ ให้บันทึกชนิดของสารพิษ;</span>
<span style="color:blue"> ● หากเป็นการจมน้ำ ให้บันทึกสถานที่ที่จมน้ำ เช่น แม่น้ำ / ทะเลสาบ / ทะเล / สระว่ายน้ำ เป็นต้น;</span>
<span style="color:blue"> ● หากบาดเจ็บจากแผลไหม้ (ไฟลวก) / ไฟไหม้ ให้บันทึกส่วนของร่างกายทั้งหมดที่ได้รับแผลไหม้ (ไฟลวก) และแผลไหม้ (ไฟลวก) เกิดขึ้นได้อย่างไร;</span>
<span style="color:blue"> ● หากบาดเจ็บจากภัยธรรมชาติ ให้บันทึกชนิดของภัยธรรมชาติ (ฟ้าผ่า น้ำท่วม แผ่นดินไหว เป็นต้น) </span>
<span style="color:blue"> ข้อสังเกตเพิ่มเติมเกี่ยวกับผู้เสียชีวิต</span>
<span style="color:blue"> ● หากผู้เสียชีวิตมีความผิดปกติตั้งแต่เกิด ให้อธิบายว่าเป็นที่ส่วนไหนของร่างกายและมีลักษณะอย่างไร และ/หรือหากผู้เสียชีวิตมีอวัยวะเพศกำกวม (ไม่ชัดเจนว่าเป็นเพศชายหรือหญิง)/เป็นเพศกำกวมแต่กำเนิด </span>
<span style="color:blue"> ● หากคุณบันทึกน้ำหนักแรกเกิดที่ได้รับแจ้ง และเป็นน้ำหนักที่ผู้ตอบแบบสอบถามบอกเอง (ไม่ได้ตรวจสอบจากเอกสาร) ให้บันทึกตรงนี้ว่าน้ำหนักแรกเกิดนี้เป็นสิ่งที่ผู้ตอบแบบสอบถามบอก </span>
<span style="color:blue"> ● หากผู้เสียชีวิตดูแข็งแรงดีแล้วเสียชีวิตกะทันหัน (เสียชีวิตโดยไม่คาดคิดภายใน 24 ชั่วโมงหลังจากที่สุขภาพปกติดี) และมีรายละเอียดอื่นๆ เกี่ยวกับการเสียชีวิต ให้บันทึกไว้ (เช่น เกิดขึ้นขณะนอนหลับ) ในบางกรณี นี่อาจเป็นข้อมูลหลักที่ผู้ตอบแบบสอบถามให้ได้ </span>
<span style="color:blue"> ● หากผู้เสียชีวิตเพิ่งมีการเยี่ยมสถานพยาบาลเพื่อรับบริการสุขภาพ ให้จดรายละเอียดเกี่ยวกับการวินิจฉัยโรค การตรวจทางห้องปฏิบัติการ และการรักษา เป็นต้น ไว้ในส่วนคำบอกเล่าแบบเปิดของแบบสอบถาม</span>
<span style="color:blue"> ● หากมีข้อมูลเพิ่มเติมเกี่ยวกับบริการสุขภาพหรือความเห็นของแพทย์เกี่ยวกับสาเหตุการเสียชีวิตของผู้เสียชีวิตที่อาจเคยไปรับการรักษาทางการแพทย์ก่อนเสียชีวิต ให้บันทึกไว้ตรงนี้ </span>
<span style="color:blue"> ● หากผู้เสียชีวิตได้รับหรือจำเป็นต้องได้รับการรักษาหรืออาหารที่ให้ผ่านทางจมูก (สายให้อาหารทางจมูก) ให้ถามว่าให้อาหารทางสายนานแค่ไหน และมีสายคาอยู่ก่อนเสียชีวิตหรือไม่ แล้วบันทึกข้อมูลที่เกี่ยวข้องไว้ตรงนี้ </span>
<span style="color:blue"> ● หากผู้เสียชีวิตมีก้อนที่คอ ให้ถามว่ามีความเห็นทางการแพทย์เกี่ยวกับสาเหตุของก้อนนั้นหรือไม่ และได้รับการรักษาหรือไม่ แล้วบันทึกข้อมูลที่เกี่ยวข้องไว้ตรงนี้ </span>
<span style="color:blue"> ● หากผู้เสียชีวิตเคยได้รับการผ่าตัด ให้ถามผู้ตอบแบบสอบถามว่าทราบหรือไม่ว่าเป็นโรคหรือภาวะทางการแพทย์อะไร (เช่น มะเร็ง แผลเปื่อยในท้อง (กระเพาะอาหาร) โรคหัวใจ เป็นต้น) ที่เป็นเหตุให้ต้องผ่าตัด แล้วบันทึกรายละเอียดที่เกี่ยวข้องไว้ตรงนี้</span>
<span style="color:blue"> ข้อมูลเกี่ยวกับมารดาและการคลอด</span>
<span style="color:blue"> ● กรณีทารกเสียชีวิตในครรภ์หรือคลอดออกมาไม่มีชีวิต และทารกแรกเกิดเสียชีวิต (ภายใน 28 วันแรก) ให้บันทึกรายละเอียดเกี่ยวกับการตั้งครรภ์ เจ็บท้องคลอด และการคลอด </span>
<span style="color:blue"> ● หากน้ำเดิน (น้ำคร่ำแตก) ตอนคลอด และน้ำนั้นผิดปกติ ให้บันทึกลักษณะที่ได้รับแจ้งไว้ตรงนี้ </span>
<span style="color:blue"> ● หากมารดาเสียชีวิตและคุณได้ข้อมูลเพิ่มเติม ให้บันทึกสิ่งที่ทราบเกี่ยวกับการเสียชีวิตของมารดา (เช่น เสียชีวิตเมื่อไรเมื่อเทียบกับการคลอด อาการ เป็นต้น)</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue"> Ask the respondent to recount the events leading to death by reading: “Thank you for the information. Could you now tell me in your own words about the events that led to the death?” While the respondent speaks, take detailed notes of what is mentioned, or audio-record the response if possible. Be sure to capture key points such as signs and symptoms, timing of care-seeking, and points needing clarification. If using an electronic data capture system (such as ODK), type the notes into the system after finishing the interview. Once the respondent finishes their initial account, probe further as appropriate:</span>
<span style="color:blue"> ● Recognition of symptoms (when was the first symptom noticed, what other symptoms did the deceased have, when did the respondent/family realize the illness was severe, who noticed the first symptom and the most severe symptoms);</span>
<span style="color:blue"> ● Duration (how long did it take from the first symptom until realizing the illness was severe); </span>
<span style="color:blue"> ● Actions taken at home and outside the home (after the first symptom and after severe symptoms, how long before action was taken, what was done, was any treatment given, what treatment was it, who decided whether or not to seek care, reasons for that decision; if care was not sought outside the home, why);</span>
<span style="color:blue"> ● Travel (how long did it take from deciding to seek care outside the home until obtaining transport, what mode of transport was used to reach the first place of care and any referral facility, how long did travel take, were there any delays before reaching care); </span>
<span style="color:blue"> ● Provider actions (advice given, treatment provided, how long they waited to receive care after reaching the health facility, full referral history, timing of referrals, travel time to and between health facilities, reasons for not going or delays in referral, referral experience).</span>
<span style="color:blue"> When trying to determine whether a death might be due to COVID-19 (COVID-19), the open narrative is very useful for uncovering important details and information not covered in the closed-ended section of the VA (inquiring cause of death from relatives) questionnaire. For guidance on what to ask to elicit COVID-19-related information from respondents, see the PCVA (physician diagnosis of cause of death from relative-reported data) guidance manual (to be published on the WHO VA standards webpage). The checklist below lists additional topics that may be recorded in the open narrative if encountered during the interview. You may record additional topics even if they are not on the checklist. </span>
<span style="color:blue"> Checklist of additional topics to record in the open narrative space</span>
<span style="color:blue"> ● If there is an official opinion from police or a forensic doctor regarding the cause of death provided by local authorities (often in accident or injury cases). Additional information on injuries: if the family reports an injury, record details of the injury (type, cause or how it happened, location of incident, and injured body part);</span>
<span style="color:blue"> ● If it was self-harm, even if you did not ask;</span>
<span style="color:blue"> ● If it was a non-road transport accident, such as fatal injury from a train / boat / airplane; </span>
<span style="color:blue"> ● If it was a fall, record the injured body part; </span>
<span style="color:blue"> ● If it was poisoning from pesticide, kerosene, or other chemicals, record the type of poison;</span>
<span style="color:blue"> ● If it was drowning, record the place of drowning, e.g., river / lake / sea / swimming pool, etc.;</span>
<span style="color:blue"> ● If injured by burns (fire scald) / fire, record all burned body parts and how the burns occurred;</span>
<span style="color:blue"> ● If injured by a natural disaster, record the type of natural disaster (lightning, flood, earthquake, etc.). </span>
<span style="color:blue"> Additional observations about the deceased</span>
<span style="color:blue"> ● If the deceased had a congenital abnormality (abnormality since birth), describe which body part was affected and what it looked like, and/or if the deceased had ambiguous genitalia (unclear whether male or female)/congenital intersex. </span>
<span style="color:blue"> ● If you recorded a reported birthweight that was self-reported by the respondent (not verified from documents), note here that this birthweight was stated by the respondent. </span>
<span style="color:blue"> ● If the deceased appeared healthy and died suddenly (unexpected death within 24 hours after normal good health) and there are other details about the death, record them (e.g., occurred during sleep). In some cases, this may be the main information the respondent can provide. </span>
<span style="color:blue"> ● If the deceased recently visited a health facility for health services, note details on diagnosis, laboratory tests, treatment, etc. in the open narrative section of the questionnaire.</span>
<span style="color:blue"> ● If there is additional information about health services or a doctor's opinion on the cause of death for a deceased person who may have sought medical care before death, record it here. </span>
<span style="color:blue"> ● If the deceased received or needed treatment or food given through the nose (nasogastric feeding tube), ask how long tube feeding lasted and whether the tube was in place before death, and record relevant information here. </span>
<span style="color:blue"> ● If the deceased had a lump in the neck, ask whether there was a medical opinion on the cause of the lump and whether treatment was received, and record relevant information here. </span>
<span style="color:blue"> ● If the deceased had undergone surgery, ask the respondent if they know what disease or medical condition (e.g., cancer, stomach ulcer, heart disease, etc.) required the surgery, and record relevant details here.</span>
<span style="color:blue"> Maternal and delivery information</span>
<span style="color:blue"> ● For fetal deaths/stillbirths and neonatal deaths (within the first 28 days), record details about the pregnancy, labor, and delivery. </span>
<span style="color:blue"> ● If the waters broke (amniotic sac ruptured) at delivery and the fluid was abnormal, record the reported appearance here. </span>
<span style="color:blue"> ● If the mother died and you obtained additional information, record what is known about the mother's death (e.g., when she died relative to delivery, symptoms, etc.).</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue"> ให้ขอให้ผู้ตอบแบบสอบถามเล่าเหตุการณ์ที่นำไปสู่การเสียชีวิต โดยอ่านว่า “ขอบคุณสำหรับข้อมูลค่ะ/ครับ ตอนนี้ช่วยเล่าด้วยคำพูดของคุณเองเกี่ยวกับเหตุการณ์ที่นำไปสู่การเสียชีวิตได้ไหมคะ/ครับ” ระหว่างที่ผู้ตอบแบบสอบถามเล่า ให้จดบันทึกรายละเอียดของสิ่งที่พูดถึง หรืออัดเสียงคำตอบหากทำได้ ต้องแน่ใจว่าจับประเด็นสำคัญได้ เช่น สัญญาณและอาการ ช่วงเวลาที่ไปหาการรักษา และจุดที่ต้องถามให้ชัดเจนขึ้น หากใช้ระบบบันทึกข้อมูลอิเล็กทรอนิกส์ (เช่น โอดีเค) ให้พิมพ์บันทึกลงในระบบหลังจบการสัมภาษณ์ เมื่อผู้ตอบแบบสอบถามเล่าช่วงแรกจบแล้ว ให้ถามเพิ่มเติมตามความเหมาะสม:</span>
<span style="color:blue"> ● การสังเกตเห็นอาการ (เริ่มสังเกตเห็นอาการแรกเมื่อไร ผู้เสียชีวิตมีอาการอื่นอะไรอีก ผู้ตอบแบบสอบถาม/ครอบครัวรู้ว่าอาการรุนแรงเมื่อไร ใครเป็นคนสังเกตเห็นอาการแรกและอาการที่รุนแรงที่สุด);</span>
<span style="color:blue"> ● ระยะเวลา (ใช้เวลานานแค่ไหนจากอาการแรกจนรู้ว่าอาการรุนแรง); </span>
<span style="color:blue"> ● สิ่งที่ทำที่บ้านและนอกบ้าน (หลังจากมีอาการแรก และหลังจากมีอาการรุนแรง นานเท่าไรจึงทำอะไรสักอย่าง ทำอะไรบ้าง มีการให้การรักษาอะไรหรือไม่ เป็นการรักษาอะไร ใครเป็นคนตัดสินใจว่าจะพาไปหรือไม่พาไปรับการรักษา เหตุผลที่ตัดสินใจเช่นนั้น หากไม่ได้พาไปรับการรักษานอกบ้าน เพราะอะไร)</span>
<span style="color:blue"> ● การเดินทาง (ใช้เวลานานแค่ไหนตั้งแต่ตัดสินใจพาไปรับการรักษานอกบ้านจนได้พาหนะ ใช้พาหนะแบบไหนไปยังที่รักษาแห่งแรกและที่ที่อาจมีการส่งตัวไปรักษาต่อ ใช้เวลาเดินทางนานเท่าไร มีความล่าช้าอะไรเกิดขึ้นก่อนถึงที่รักษาหรือไม่) </span>
<span style="color:blue"> ● การปฏิบัติของผู้ให้บริการ (คำแนะนำที่ให้ การรักษาที่ให้ รอนานแค่ไหนกว่าจะได้รับการรักษาหลังไปถึงสถานบริการสุขภาพ ประวัติการส่งตัวไปรักษาต่อทั้งหมด เวลาที่ส่งตัวไปรักษาต่อ เวลาที่ใช้เดินทางไปและระหว่างสถานพยาบาล เหตุผลที่ไม่ไปหรือล่าช้าในการส่งตัวไปรักษาต่อ ประสบการณ์ในการส่งตัวไปรักษาต่อ)</span>
<span style="color:blue"> เมื่อพยายามหาว่าอาจเป็นการเสียชีวิตจากโควิด-19 หรือไม่ คำบอกเล่าแบบเปิดจะมีประโยชน์มากในการค้นหารายละเอียดและข้อมูลสำคัญที่ไม่อยู่ในส่วนคำถามปิดของแบบสอบถามการสัมภาษณ์หาสาเหตุการเสียชีวิต (การสอบถามสาเหตุการเสียชีวิตจากญาติ) สำหรับแนวทางว่าควรถามอะไรเพื่อหาข้อมูลที่เกี่ยวกับโควิด-19 จากผู้ตอบแบบสอบถาม ให้ดูคู่มือแนวทาง การวินิจฉัยสาเหตุการเสียชีวิตโดยแพทย์จากข้อมูลที่ญาติบอก (จะเผยแพร่ไว้ที่หน้าเว็บมาตรฐานการสัมภาษณ์หาสาเหตุการเสียชีวิต ขององค์การอนามัยโลก) รายการตรวจสอบด้านล่างเป็นรายการหัวข้อเพิ่มเติมที่อาจบันทึกไว้ในคำบอกเล่าแบบเปิด หากพบระหว่างการสัมภาษณ์ คุณสามารถบันทึกหัวข้อเพิ่มเติมได้เลย แม้จะไม่อยู่ในรายการตรวจสอบก็ตาม </span>
<span style="color:blue"> รายการตรวจสอบหัวข้อเพิ่มเติมที่ต้องบันทึกในช่องว่างของคำบอกเล่าแบบเปิด</span>
<span style="color:blue"> ● หากมีความเห็นอย่างเป็นทางการจากตำรวจหรือแพทย์นิติเวชเกี่ยวกับสาเหตุการเสียชีวิต ซึ่งเจ้าหน้าที่ในพื้นที่เป็นผู้ให้ (มักเป็นกรณีอุบัติเหตุหรือการบาดเจ็บ) ให้บันทึกไว้ด้วย ข้อมูลเพิ่มเติมเกี่ยวกับการบาดเจ็บ หากครอบครัวแจ้งว่ามีการบาดเจ็บ ให้บันทึกรายละเอียดของการบาดเจ็บ (ชนิด สาเหตุหรือวิธีที่เกิด สถานที่เกิดเหตุ และส่วนของร่างกายที่บาดเจ็บ);</span>
<span style="color:blue"> ● หากเป็นการทำร้ายตัวเอง แม้คุณจะไม่ได้ถาม;</span>
<span style="color:blue"> ● หากเป็นอุบัติเหตุจากการเดินทางที่ไม่ใช่บนท้องถนน เช่น การบาดเจ็บถึงแก่ชีวิตจากรถไฟ / เรือ / เครื่องบิน; </span>
<span style="color:blue"> ● หากเป็นการตกหรือหกล้ม ให้บันทึกส่วนของร่างกายที่บาดเจ็บ; </span>
<span style="color:blue"> ● หากเป็นการได้รับสารพิษจากยาฆ่าแมลง น้ำมันก๊าด หรือสารเคมีอื่นๆ ให้บันทึกชนิดของสารพิษ;</span>
<span style="color:blue"> ● หากเป็นการจมน้ำ ให้บันทึกสถานที่ที่จมน้ำ เช่น แม่น้ำ / ทะเลสาบ / ทะเล / สระว่ายน้ำ เป็นต้น;</span>
<span style="color:blue"> ● หากบาดเจ็บจากแผลไหม้ (ไฟลวก) / ไฟไหม้ ให้บันทึกส่วนของร่างกายทั้งหมดที่ได้รับแผลไหม้ (ไฟลวก) และแผลไหม้ (ไฟลวก) เกิดขึ้นได้อย่างไร;</span>
<span style="color:blue"> ● หากบาดเจ็บจากภัยธรรมชาติ ให้บันทึกชนิดของภัยธรรมชาติ (ฟ้าผ่า น้ำท่วม แผ่นดินไหว เป็นต้น) </span>
<span style="color:blue"> ข้อสังเกตเพิ่มเติมเกี่ยวกับผู้เสียชีวิต</span>
<span style="color:blue"> ● หากผู้เสียชีวิตมีความผิดปกติตั้งแต่เกิด ให้อธิบายว่าเป็นที่ส่วนไหนของร่างกายและมีลักษณะอย่างไร และ/หรือหากผู้เสียชีวิตมีอวัยวะเพศกำกวม (ไม่ชัดเจนว่าเป็นเพศชายหรือหญิง)/เป็นเพศกำกวมแต่กำเนิด </span>
<span style="color:blue"> ● หากคุณบันทึกน้ำหนักแรกเกิดที่ได้รับแจ้ง และเป็นน้ำหนักที่ผู้ตอบแบบสอบถามบอกเอง (ไม่ได้ตรวจสอบจากเอกสาร) ให้บันทึกตรงนี้ว่าน้ำหนักแรกเกิดนี้เป็นสิ่งที่ผู้ตอบแบบสอบถามบอก </span>
<span style="color:blue"> ● หากผู้เสียชีวิตดูแข็งแรงดีแล้วเสียชีวิตกะทันหัน (เสียชีวิตโดยไม่คาดคิดภายใน 24 ชั่วโมงหลังจากที่สุขภาพปกติดี) และมีรายละเอียดอื่นๆ เกี่ยวกับการเสียชีวิต ให้บันทึกไว้ (เช่น เกิดขึ้นขณะนอนหลับ) ในบางกรณี นี่อาจเป็นข้อมูลหลักที่ผู้ตอบแบบสอบถามให้ได้ </span>
<span style="color:blue"> ● หากผู้เสียชีวิตเพิ่งมีการเยี่ยมสถานพยาบาลเพื่อรับบริการสุขภาพ ให้จดรายละเอียดเกี่ยวกับการวินิจฉัยโรค การตรวจทางห้องปฏิบัติการ และการรักษา เป็นต้น ไว้ในส่วนคำบอกเล่าแบบเปิดของแบบสอบถาม</span>
<span style="color:blue"> ● หากมีข้อมูลเพิ่มเติมเกี่ยวกับบริการสุขภาพหรือความเห็นของแพทย์เกี่ยวกับสาเหตุการเสียชีวิตของผู้เสียชีวิตที่อาจเคยไปรับการรักษาทางการแพทย์ก่อนเสียชีวิต ให้บันทึกไว้ตรงนี้ </span>
<span style="color:blue"> ● หากผู้เสียชีวิตได้รับหรือจำเป็นต้องได้รับการรักษาหรืออาหารที่ให้ผ่านทางจมูก (สายให้อาหารทางจมูก) ให้ถามว่าให้อาหารทางสายนานแค่ไหน และมีสายคาอยู่ก่อนเสียชีวิตหรือไม่ แล้วบันทึกข้อมูลที่เกี่ยวข้องไว้ตรงนี้ </span>
<span style="color:blue"> ● หากผู้เสียชีวิตมีก้อนที่คอ ให้ถามว่ามีความเห็นทางการแพทย์เกี่ยวกับสาเหตุของก้อนนั้นหรือไม่ และได้รับการรักษาหรือไม่ แล้วบันทึกข้อมูลที่เกี่ยวข้องไว้ตรงนี้ </span>
<span style="color:blue"> ● หากผู้เสียชีวิตเคยได้รับการผ่าตัด ให้ถามผู้ตอบแบบสอบถามว่าทราบหรือไม่ว่าเป็นโรคหรือภาวะทางการแพทย์อะไร (เช่น มะเร็ง แผลเปื่อยในท้อง (กระเพาะอาหาร) โรคหัวใจ เป็นต้น) ที่เป็นเหตุให้ต้องผ่าตัด แล้วบันทึกรายละเอียดที่เกี่ยวข้องไว้ตรงนี้</span>
<span style="color:blue"> ข้อมูลเกี่ยวกับมารดาและการคลอด</span>
<span style="color:blue"> ● กรณีทารกเสียชีวิตในครรภ์หรือคลอดออกมาไม่มีชีวิต และทารกแรกเกิดเสียชีวิต (อายุน้อยกว่า 28 วัน) ให้บันทึกรายละเอียดเกี่ยวกับการตั้งครรภ์ เจ็บท้องคลอด และการคลอด </span>
<span style="color:blue"> ● หากน้ำเดิน (น้ำคร่ำแตก) ตอนคลอด และน้ำนั้นผิดปกติ ให้บันทึกลักษณะที่ได้รับแจ้งไว้ตรงนี้ </span>
<span style="color:blue"> ● หากมารดาเสียชีวิตและคุณได้ข้อมูลเพิ่มเติม ให้บันทึกสิ่งที่ทราบเกี่ยวกับการเสียชีวิตของมารดา (เช่น เสียชีวิตเมื่อไรเมื่อเทียบกับการคลอด อาการ เป็นต้น)</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue"> Ask the respondent to recount the events that led to the death by reading: “Thank you for the information [ค่ะ/ครับ]. Now could you please recount in your own words about the events that led to the death [คะ/ครับ]?” While the respondent is recounting, take notes of the details of what is mentioned, or audio-record the answer if possible. Make sure to capture key points, such as signs and symptoms, the period of going to seek treatment, and points that need to be asked for clarification. If using an electronic data capture system (such as ODK), type the notes into the system after the interview ends. When the respondent finishes recounting the initial part, ask further as appropriate:</span>
<span style="color:blue"> ● Observation of symptoms (When was the first symptom first noticed? What other symptoms did the deceased have? When did the respondent/family know that the symptoms were severe? Who noticed the first symptom and the most severe symptom?);</span>
<span style="color:blue"> ● Duration (How long did it take from the first symptom until knowing that the symptoms were severe?); </span>
<span style="color:blue"> ● Actions taken at home and outside the home (After having the first symptom, and after having severe symptoms, how long before doing something? What was done? Was any treatment given? What treatment was it? Who decided whether or not to take [the person] to receive treatment? What was the reason for deciding so? If [the person] was not taken to receive treatment outside the home, why?)</span>
<span style="color:blue"> ● Travel (How long did it take from deciding to take [the person] to receive treatment outside the home until getting a vehicle? What kind of vehicle was used to go to the first treatment place and the place where a referral for further treatment might have been made? How long did the travel take? Did any delays occur before reaching the treatment place?) </span>
<span style="color:blue"> ● Service provider practices (Advice given, treatment given, how long did [they] wait to receive treatment after arriving at the health service facility, complete history of referral for further treatment, time of referral, time spent traveling to and between health facilities, reasons for not going or delay in referral, experience during referral)</span>
<span style="color:blue"> When trying to find out whether it might be a death from COVID-19, the open narrative is very useful in finding details and important information that are not in the closed-ended questions section of the interview questionnaire to find the cause of death (inquiry into cause of death from relatives). For guidance on what to ask to find information related to COVID-19 from the respondent, see the guidance manual Medical Diagnosis of Cause of Death from Information Told by Relatives (to be published on the WHO standard cause-of-death interview webpage). The checklist below is a list of additional topics that may be recorded in the open narrative if encountered during the interview. You may record additional topics even if they are not on the checklist. </span>
<span style="color:blue"> Checklist of additional topics to record in the blank space of the open narrative</span>
<span style="color:blue"> ● If there is an official opinion from the police or forensic physician regarding the cause of death, provided by local officials (often in cases of accidents or injuries), record it as well. Additional information about injuries If the family reports that there was an injury, record the details of the injury (type, cause or how it occurred, place of occurrence, and part of the body injured);</span>
<span style="color:blue"> ● If it was self-harm, even if you did not ask;</span>
<span style="color:blue"> ● If it was a non-road transport accident, such as fatal injury from a train / boat / airplane; </span>
<span style="color:blue"> ● If it was a fall or slip-and-fall, record the part of the body injured; </span>
<span style="color:blue"> ● If it was poisoning from pesticides, kerosene, or other chemicals, record the type of poison;</span>
<span style="color:blue"> ● If it was drowning, record the place of drowning, such as river / lake / sea / swimming pool, etc.;</span>
<span style="color:blue"> ● If injured from burns (scalds/fire burns) / fire, record all parts of the body that received burns (scalds/fire burns) and how the burns (scalds/fire burns) occurred;</span>
<span style="color:blue"> ● If injured from a natural disaster, record the type of natural disaster (lightning, flood, earthquake, etc.) </span>
<span style="color:blue"> Additional observations about the deceased</span>
<span style="color:blue"> ● If the deceased had an abnormality from birth, describe which part of the body it was on and what it looked like, and/or if the deceased had ambiguous genitalia (unclear whether male or female)/was congenital ambiguous sex </span>
<span style="color:blue"> ● If you record a reported birth weight, and it is a weight told by the respondent themselves (not verified from a document), record here that this birth weight was told by the respondent </span>
<span style="color:blue"> ● If the deceased appeared healthy and then died suddenly (unexpected death within 24 hours after being in normal good health) and there are other details about the death, record them (e.g., occurred during sleep). In some cases, this may be the main information the respondent can provide </span>
<span style="color:blue"> ● If the deceased recently had a visit to a health facility to receive health services, write down details about the diagnosis, laboratory tests, and treatment, etc., in the open narrative section of the questionnaire</span>
<span style="color:blue"> ● If there is additional information about health services or a doctor's opinion about the cause of death of the deceased who may have previously gone to receive medical treatment before dying, record it here </span>
<span style="color:blue"> ● If the deceased received or needed treatment or food given through the nose (nasogastric feeding tube), ask how long tube feeding was given, and whether the tube was still in place before death, and record the relevant information here </span>
<span style="color:blue"> ● If the deceased had a lump in the neck, ask whether there was a medical opinion regarding the cause of that lump, and whether it was treated, and record the relevant information here </span>
<span style="color:blue"> ● If the deceased had ever undergone surgery, ask the respondent whether they know what disease or medical condition (such as cancer, ulcer in the abdomen (stomach), heart disease, etc.) was the reason for needing surgery, and record the relevant details here</span>
<span style="color:blue"> Information about mother and childbirth</span>
<span style="color:blue"> ● In cases of infant death in the womb or delivered without life and neonatal death (age less than 28 days), record details about pregnancy, labor pains, and delivery </span>
<span style="color:blue"> ● If water broke (amniotic fluid ruptured) during delivery, and that fluid was abnormal, record the reported characteristics here </span>
<span style="color:blue"> ● If the mother died and you obtain additional information, record what is known about the mother's death (such as when she died relative to childbirth, symptoms, etc.)</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ODK, COVID-19, VA, PCVA` inside Thai-script string; localize/transliterate into Thai script. Add main instruction verb ให้บันทึกไว้ด้วย to first checklist bullet. (BT note: Contains parenthetical '(COVID-19)' after โควิด-19.)

### M338. `question / social_group / hint`
- **Item:** `question / social_group / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Ask neutrally. Never infer the answer from name, surname or appearance.`
- **Previous Text:** `ถามอย่างเป็นกลาง ห้ามเดาคำตอบจากชื่อ นามสกุล หรือรูปลักษณ์ภายนอก`
- **Blind Back-Translation (Before):** `Ask neutrally. Do not guess the answer from first name, surname, or external appearance.`
- **Corrected Text:** `ถามด้วยท่าทีเป็นกลาง อย่าเดาคำตอบจากชื่อ นามสกุล หรือรูปลักษณ์ภายนอก`
- **Verified Back-Translation (After):** `Ask in a neutral manner. Do not guess the answer from first name, last name, or physical appearance`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|hint, 2 variants): standardize to canonical Thai phrasing (`ถามด้วยท่าทีเป็นกลาง อย่าเดาคำตอบจากชื่อ นามสกุล หรือรูปลักษณ์ภายนอก`).

### M339. `question / socialautopsy / label`
- **Item:** `question / socialautopsy / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Social Autopsy Questionnaire`
- **Previous Text:** `แบบสอบถามการชันสูตรทางสังคม`
- **Blind Back-Translation (Before):** `Social autopsy questionnaire`
- **Corrected Text:** `แบบสอบถามการสอบสวนสาเหตุการเสียชีวิตทางสังคม`
- **Verified Back-Translation (After):** `Social autopsy questionnaire`
- **Clinical / Verbal Autopsy Rationale:** Forensic autopsy register calque: `'แบบสอบถามการชันสูตรทางสังคม'` uses `'การชันสูตร'` (forensic post-mortem examination) instead of `'การสอบสวนสาเหตุการเสียชีวิตทางสังคม'` / `'การซักถามข้อมูลทางสังคม'`. (BT note: การชันสูตร literally means forensic post-mortem/autopsy.)

### M340. `question / visit_address / hint`
- **Item:** `question / visit_address / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Where the interview was attempted, so the household can be identified.`
- **Previous Text:** `สถานที่ที่ไปทำการสัมภาษณ์ เพื่อให้ระบุครัวเรือนได้`
- **Blind Back-Translation (Before):** `The place visited to conduct the interview, so that the household can be identified`
- **Corrected Text:** `สถานที่ที่ไปพยายามทำการสัมภาษณ์ เพื่อให้ระบุครัวเรือนได้`
- **Verified Back-Translation (After):** `The place visited to attempt to conduct the interview, in order to identify the household`
- **Clinical / Verbal Autopsy Rationale:** Omitted `'attempted'`: `'สถานที่ที่ไปทำการสัมภาษณ์'` ('place where the interview was conducted') omits `'ที่พยายาม'` ('where the interview was attempted'), contradicting visit-note use for unconsented/unavailable visits.

## Part 2: Queued Human/Site Corrections (`source = imported / edited`, 0 items)

No `imported` or `edited` human rows exist for Thai (`th`) in `MapInstrumentTranslations` (`0 / 1,633`). All `1,633` rows are `machine`-sourced (`MasInstrumentLocales` remains `draft`, `is_active=False`, `version=0`), and [`th_human_corrections.json`](./th_human_corrections.json) is intentionally `[]` (`apply-corrections` dry-run: `would apply 0, already 0, skipped (changed since) 0, failed 0`).
