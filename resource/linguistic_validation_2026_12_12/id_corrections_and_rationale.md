# Indonesian (`id`) WHO 2022 VA Linguistic Validation — Corrections & Rationale

- **Instrument:** `WHO_2022_VA`
- **Locale:** `id` (Indonesian) — SEAR Wave 3 / 11
- **Validation Date:** `2026-12-13`
- **Scope:** Complete row-by-row audit record of all **330** modified items out of **1,633** reference items (**324** modified pre-fix discrepancies + **6** consistency/Round-2 alignment rows: `Id10166|guidance_hint`, `Id10188|guidance_hint`, `Id10223|guidance_hint`, `Id10314|guidance_hint`, `Id10304_a|label`, and `Id10328|guidance_hint`; note `3` `discrepancies.json` Rule #33 constraint anchors — `Id10197_a|constraint_message`, `Id10232_a|constraint_message`, and `Id10266_a|constraint_message` — already matched the canonical string `"Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan"` in dev DB with `0` edits required; **330 / 330** modified items passed post-fix blind back-translation in `verified_after_bt.json`; **0** missing items).
- **Source Separation & DB State:**
  - **Part 1 — Machine Draft Fixes Applied (`source = machine`):** **330** items (**324** modified discrepancies + **6** alignment/Round-2 rows) updated directly in dev DB `MapInstrumentTranslations` (backed up in `db_backup_id.json`; `MasInstrumentLocales` remains `draft`, `is_active=False`, `version=0`; verified 1,633/1,633 machine rows pass `validate_translation_text`, `script_ok('id')`, `0` unassigned `Cn` codepoints, `0` non-ASCII digits, `${...}` and HTML tag parity, `0` `AV WHO`/unbalanced parens/duplicated words/opaque `TT`/`Tdk Jwb`/`Tolak` skip-code shorthands, and exact ASCII `Id######` parity; source manifest: [`id_machine_fixes.json`](./id_machine_fixes.json)).
  - **Part 2 — Queued Human/Site Corrections (`source = imported / edited`):** **0** items (all `1,633` Indonesian rows in dev DB are `machine`-drafted; [`id_human_corrections.json`](./id_human_corrections.json) is empty `[]`, and `apply-corrections WHO_2022_VA` dry-run passes: `would apply 0, already 0, skipped (changed since) 0, failed 0`).
- **Post-Fix Verification:** **330 / 330** items verified `PASS` in blinded post-fix back-translation (**44** clinical/obstetric/tobacco/MCCOD/Say-It-Aloud `machine` items flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off prior to promotion out of `draft`; `distinct_variants == 1` across repeated choice labels and templates per Rule #33).

## Summary Counts

| Group | Total Items | Pass (Pre-Fix) | Pre-Fix Defects | `CRITICAL_SEMANTIC` | `CLINICAL_VA_CONTEXT` | `MECHANICAL_DEFECT` | `GLOSSARY_REGISTER` | Total Fixes (incl. Alignments) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Machine (`machine`) — Applied in Dev DB | 1,633 | 1,306 (79.98%) | 327* | 89 | 121 | 36 | 81 | **330** *(324 modified + 6 alignments)* |
| Human (`imported` / `edited`) — Queued | 0 | — | 0 | 0 | 0 | 0 | 0 | **0** (`[]`) |
| **Total (`id`)** | **1,633** | **1,306 (79.98%)** | **327*** | **89** | **121** | **36** | **81** | **330** *(330/330 verified)* |

> *\*`question|Id10197_a|constraint_message`, `question|Id10232_a|constraint_message`, and `question|Id10266_a|constraint_message` (`machine`) were flagged in `discrepancies.json` as Rule #33 canonical anchors; their live DB text already equaled `"Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan"` verbatim (`0` edits required). Meanwhile, `6` additional alignment/Round-2 rows (`Id10166|guidance_hint`, `Id10188|guidance_hint`, `Id10223|guidance_hint`, `Id10314|guidance_hint`, `Id10304_a|label`, `Id10328|guidance_hint`) were updated alongside the `324` modified discrepancies for **330** total fixes (`89` `CRITICAL_SEMANTIC`, `123` `CLINICAL_VA_CONTEXT`, `36` `MECHANICAL_DEFECT`, `82` `GLOSSARY_REGISTER`), all **330 / 330** verified `PASS` in `verified_after_bt.json`.*

## Part 1: Machine Draft Fixes Applied (`source = machine`, 330 items)

### M1. `choice / SOCIAL_GROUP/obc / label`
- **Item:** `choice / SOCIAL_GROUP/obc / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Other Backward Class (OBC)`
- **Previous Text:** `Other Backward Class (OBC [kelompok masyarakat tertinggal lainnya])`
- **Blind Back-Translation (Before):** `Other Backward Class (OBC [other disadvantaged community group])`
- **Corrected Text:** `Kelompok Masyarakat Tertinggal Lainnya (OBC)`
- **Verified Back-Translation (After):** `Other Disadvantaged Community Groups (OBC)`
- **Clinical / Verbal Autopsy Rationale:** Leads with raw English `'Other Backward Class'`; put Indonesian explanation first (`'Kelompok Masyarakat Tertinggal Lainnya (OBC)'`). (BT note: Leads with raw English 'Other Backward Class'.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M2. `choice / SOCIAL_GROUP/sc / label`
- **Item:** `choice / SOCIAL_GROUP/sc / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Scheduled Caste (SC)`
- **Previous Text:** `Scheduled Caste (SC [kelompok kasta terdaftar])`
- **Blind Back-Translation (Before):** `Scheduled Caste (SC [registered caste group])`
- **Corrected Text:** `Kelompok Kasta Terdaftar (SC)`
- **Verified Back-Translation (After):** `Scheduled Caste Group (SC)`
- **Clinical / Verbal Autopsy Rationale:** Leads with raw English `'Scheduled Caste'`; put Indonesian explanation first (`'Kelompok Kasta Terdaftar (SC)'`). (BT note: Leads with raw English 'Scheduled Caste'.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M3. `choice / SOCIAL_GROUP/st / label`
- **Item:** `choice / SOCIAL_GROUP/st / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Scheduled Tribe (ST), including PVTG`
- **Previous Text:** `Scheduled Tribe (ST [kelompok suku terdaftar]), termasuk PVTG (kelompok suku yang sangat rentan)`
- **Blind Back-Translation (Before):** `Scheduled Tribe (ST [registered tribal group]), including PVTG (particularly vulnerable tribal group)`
- **Corrected Text:** `Kelompok Suku Terdaftar (ST), termasuk kelompok suku sangat rentan (PVTG)`
- **Verified Back-Translation (After):** `Scheduled Tribe Group (ST), including particularly vulnerable tribal groups (PVTG)`
- **Clinical / Verbal Autopsy Rationale:** Leads with raw English `'Scheduled Tribe'` and leaves `'PVTG'` unexpanded; put Indonesian explanation first (`'Kelompok Suku Terdaftar (ST), termasuk kelompok suku sangat rentan (PVTG)'`). (BT note: Leads with raw English 'Scheduled Tribe'.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M4. `choice / VULNERABLE_GROUP/poverty_programme / label`
- **Item:** `choice / VULNERABLE_GROUP/poverty_programme / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Enrolled in the national poverty or food-security programme (AAY or priority household ration card)`
- **Previous Text:** `Terdaftar dalam program kemiskinan atau ketahanan pangan nasional (kartu bantuan pangan AAY atau rumah tangga prioritas)`
- **Blind Back-Translation (Before):** `Registered in a national poverty or food security programme (AAY food aid card or priority household)`
- **Corrected Text:** `Terdaftar dalam program kemiskinan atau ketahanan pangan nasional (kartu bantuan pangan AAY [skema jaminan pangan Antyodaya Anna Yojana] atau kartu rumah tangga prioritas)`
- **Verified Back-Translation (After):** `Registered in a national poverty or food security programme (AAY food assistance card [Antyodaya Anna Yojana food security scheme] or priority household card)`
- **Clinical / Verbal Autopsy Rationale:** Leaves `'AAY'` acronym unexpanded (`'kartu bantuan pangan AAY'`); gloss plainly (`'AAY [skema jaminan pangan Antyodaya Anna Yojana]'`). [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M5. `choice / YES_NO_DK_REF2/no / label`
- **Item:** `choice / YES_NO_DK_REF2/no / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `No (SHE WAS PREGNANT OR SHE RECENTLY DELIVERED, HAD AN ABORTION OR MISCARRIED)`
- **Previous Text:** `Tidak (DIA HAMIL ATAU BARU SAJA MENJALANI PERSALINAN (MELAHIRKAN), MENGALAMI ABORSI (PENGGUGURAN KANDUNGAN), ATAU KEGUGURAN)`
- **Blind Back-Translation (Before):** `No (SHE WAS PREGNANT OR RECENTLY UNDERWENT DELIVERY (CHILDBIRTH), EXPERIENCED ABORTION (TERMINATION OF PREGNANCY), OR MISCARRIAGE)`
- **Corrected Text:** `Tidak (DIA HAMIL ATAU BARU SAJA MENJALANI PERSALINAN (MELAHIRKAN), MENGALAMI ABORSI (PENGHENTIAN KEHAMILAN), ATAU KEGUGURAN)`
- **Verified Back-Translation (After):** `No (SHE WAS PREGNANT OR HAD RECENTLY UNDERGONE CHILDBIRTH (GIVING BIRTH), EXPERIENCED AN ABORTION (TERMINATION OF PREGNANCY), OR MISCARRIAGE)`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`). (BT note: Nested parentheses inside outer parentheses.)

### M6. `choice / YES_NO_DK_REF2/yes / label`
- **Item:** `choice / YES_NO_DK_REF2/yes / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Yes (SHE WAS NOT PREGNANT; AND SHE DID NOT RECENTLY DELIVER, HAVE ABORTION, OR MISCARRY)`
- **Previous Text:** `Ya (DIA TIDAK HAMIL; DAN DIA TIDAK BARU SAJA MENJALANI PERSALINAN (MELAHIRKAN), MENGALAMI ABORSI (PENGGUGURAN KANDUNGAN), ATAU KEGUGURAN)`
- **Blind Back-Translation (Before):** `Yes (SHE WAS NOT PREGNANT; AND SHE DID NOT RECENTLY UNDERGO DELIVERY (CHILDBIRTH), EXPERIENCE ABORTION (TERMINATION OF PREGNANCY), OR MISCARRIAGE)`
- **Corrected Text:** `Ya (DIA TIDAK HAMIL; DAN DIA TIDAK BARU SAJA MENJALANI PERSALINAN (MELAHIRKAN), MENGALAMI ABORSI (PENGHENTIAN KEHAMILAN), ATAU KEGUGURAN)`
- **Verified Back-Translation (After):** `Yes (SHE WAS NOT PREGNANT; AND SHE HAD NOT RECENTLY UNDERGONE CHILDBIRTH (GIVING BIRTH), EXPERIENCED AN ABORTION (TERMINATION OF PREGNANCY), OR MISCARRIAGE)`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`). (BT note: Nested parentheses inside outer parentheses.)

### M7. `choice / sa_tu/na / label`
- **Item:** `choice / sa_tu/na / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Not Applicable`
- **Previous Text:** `Tidak Berlaku`
- **Blind Back-Translation (Before):** `Not Applicable`
- **Corrected Text:** `Tidak berlaku`
- **Verified Back-Translation (After):** `Not applicable`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x choice|label, 2 variants): standardize to single canonical Indonesian phrasing (`Tidak berlaku`). (BT note: Title Case 'Tidak Berlaku' vs 'Tidak berlaku' in sas06/6.)

### M8. `choice / sas01/5 / label`
- **Item:** `choice / sas01/5 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Employee based(ESI/CGHS/Others)`
- **Previous Text:** `Berdasarkan Pekerjaan/Karyawan (ESI/CGHS/Lainnya)`
- **Blind Back-Translation (Before):** `Employment/Employee-Based (ESI/CGHS/Other)`
- **Corrected Text:** `Berdasarkan Pekerjaan/Karyawan (asuransi pegawai ESI/CGHS/Lainnya)`
- **Verified Back-Translation (After):** `Employment/Employee-based (ESI/CGHS/Other employee insurance)`
- **Clinical / Verbal Autopsy Rationale:** Leaves `'ESI/CGHS'` unexpanded; gloss plainly as employee health scheme (`'Berdasarkan Pekerjaan/Karyawan (asuransi pegawai ESI/CGHS/Lainnya)'`). [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M9. `choice / sas07/1 / label`
- **Item:** `choice / sas07/1 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Lack of facility`
- **Previous Text:** `Kurangnya fasilitas kesehatan`
- **Blind Back-Translation (Before):** `Lack of health facilities`
- **Corrected Text:** `Kurangnya fasilitas/sarana medis di fasilitas kesehatan`
- **Verified Back-Translation (After):** `Lack of medical facilities/means at the health facility`
- **Clinical / Verbal Autopsy Rationale:** `'Kurangnya fasilitas kesehatan'` reads as lack of health centers rather than lack of medical equipment/facilities within the referring facility (`'Kurangnya fasilitas/sarana medis di fasilitas kesehatan'`). (BT note: 'Kurangnya fasilitas kesehatan' reads as lack of health centers/facilities rather than lack of equipment/care facilities within that hospital.)

### M10. `choice / select_501/grunting / label`
- **Item:** `choice / select_501/grunting / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Grunting`
- **Previous Text:** `Napas merintih (grunting)`
- **Blind Back-Translation (Before):** `Groaning/grunting breathing (grunting)`
- **Corrected Text:** `Napas merintih (bunyi rintihan saat mengembuskan napas)`
- **Verified Back-Translation (After):** `Grunting breath (groaning sound when exhaling)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English parenthetical `'(grunting)'`; explain in plain Indonesian (`'Napas merintih (bunyi rintihan saat mengembuskan napas)'`). (BT note: Retains parenthetical English '(grunting)'.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M11. `choice / select_502/ref / label`
- **Item:** `choice / select_502/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `Menolak untuk menjawab`
- **Blind Back-Translation (Before):** `Refused to answer`
- **Corrected Text:** `Menolak menjawab`
- **Verified Back-Translation (After):** `Refused to answer`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (39x choice|label, 2 variants): standardize to single canonical Indonesian phrasing (`Menolak menjawab`). (BT note: Uses 'Menolak untuk menjawab' whereas all other Ref choices use 'Menolak menjawab' (Rule #33 variant).)

### M12. `choice / select_502/wheezing / label`
- **Item:** `choice / select_502/wheezing / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Wheezing`
- **Previous Text:** `Mengi (napas berbunyi ngik-ngik)`
- **Blind Back-Translation (Before):** `Wheezing (breathing making a 'ngik-ngik' sound)`
- **Corrected Text:** `Mengi (bunyi napas 'ngik-ngik' saat mengembuskan napas)`
- **Verified Back-Translation (After):** `Wheezing ('ngik-ngik' breathing sound when exhaling)`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x choice|label, 2 variants): standardize to single canonical Indonesian phrasing (`Mengi (bunyi napas 'ngik-ngik' saat mengembuskan napas)`). [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M13. `question / Id10002 / label`
- **Item:** `question / Id10002 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10002) [Is this a region of high HIV/AIDS mortality?]`
- **Previous Text:** `(Id10002) [Apakah ini wilayah dengan tingkat kematian HIV/AIDS yang tinggi?]`
- **Blind Back-Translation (Before):** `(Id10002) [Is this a region with a high HIV/AIDS mortality rate?]`
- **Corrected Text:** `(Id10002) [Bagaimana tingkat kematian HIV/AIDS di wilayah ini?]`
- **Verified Back-Translation (After):** `(Id10002) [What is the HIV/AIDS mortality level in this area?]`
- **Clinical / Verbal Autopsy Rationale:** Yes/No question-frame mismatch with categorical `High / Low / Very low` options: `'Apakah ini wilayah dengan tingkat kematian HIV/AIDS yang tinggi?'` asks a Yes/No question instead of a level/category question (`'Bagaimana tingkat kematian HIV/AIDS di wilayah ini?'`). (BT note: Framed as Yes/No question ('Apakah ini...') while choices are High/Low/Very low.)

### M14. `question / Id10003 / label`
- **Item:** `question / Id10003 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10003) [Is this a region of high malaria mortality?]`
- **Previous Text:** `(Id10003) [Apakah ini wilayah dengan tingkat kematian malaria yang tinggi?]`
- **Blind Back-Translation (Before):** `(Id10003) [Is this a region with a high malaria mortality rate?]`
- **Corrected Text:** `(Id10003) [Bagaimana tingkat kematian malaria di wilayah ini?]`
- **Verified Back-Translation (After):** `(Id10003) [What is the malaria mortality level in this area?]`
- **Clinical / Verbal Autopsy Rationale:** Yes/No question-frame mismatch with categorical `High / Low / Very low` options: `'Apakah ini wilayah dengan tingkat kematian malaria yang tinggi?'` asks a Yes/No question instead of a level/category question (`'Bagaimana tingkat kematian malaria di wilayah ini?'`). (BT note: Framed as Yes/No question ('Apakah ini...') while choices are High/Low/Very low.)

### M15. `question / Id10004 / label`
- **Item:** `question / Id10004 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10004) [During which season did (s)he die?]`
- **Previous Text:** `(Id10004) [Pada musim apa beliau meninggal?]`
- **Blind Back-Translation (Before):** `(Id10004) [In which season did he/she (honorific) die?]`
- **Corrected Text:** `(Id10004) [Pada musim apa orang yang meninggal wafat?]`
- **Verified Back-Translation (After):** `(Id10004) [In what season did the deceased person pass away?]`
- **Clinical / Verbal Autopsy Rationale:** Uses elevated adult honorific `'beliau'` on age-agnostic question covering neonates and children; use neutral `'orang yang meninggal'` or `'almarhum/almarhumah'`. (BT note: Uses adult honorific 'beliau' (awkward if deceased is a newborn/child).)

### M16. `question / Id10018 / guidance_hint`
- **Item:** `question / Id10018 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Verify the name(s) of the deceased in the paperwork/electronic list on the assigned verbal autopsy case with what is reported by the respondent. If it is inconsistent, report this to the supervisor. If the name is consistent, record the name (if using paper form ensure it is legible). In Id10017 you are asked for the first or given name(s) of the deceased. In Id10018 you are asked for the surname(s) (or family name(s)) (i.e., multiple names can be added) of the deceased. </span>`
- **Previous Text:** `<span style="color:blue">Pastikan kecocokan nama orang yang meninggal pada dokumen/daftar elektronik untuk kasus autopsi verbal yang ditugaskan dengan yang dilaporkan oleh responden. Jika tidak cocok, laporkan hal ini kepada pengawas. Jika namanya cocok, catat namanya (jika menggunakan formulir kertas, pastikan terbaca jelas). Pada Id10017 Anda diminta mencatat nama depan atau nama diri orang yang meninggal. Pada Id10018 Anda diminta mencatat nama belakang (atau nama keluarga) (yaitu, beberapa nama dapat ditambahkan) dari orang yang meninggal. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Confirm that the name of the deceased person on the document/electronic list for the assigned verbal autopsy case matches what is reported by the respondent. If it does not match, report this to the supervisor. If the name matches, record the name (if using a paper form, make sure it is clearly legible). At Id10017 you are asked to record the first name or given name of the deceased person. At Id10018 you are asked to record the last name (or family name) (i.e., multiple names can be added) of the deceased person. </span>`
- **Corrected Text:** `<span style="color:blue">Pastikan kesesuaian nama orang yang meninggal di dalam dokumen/daftar elektronik pada kasus autopsi verbal yang ditugaskan dengan yang dilaporkan oleh responden. Jika tidak sesuai, laporkan hal ini kepada pengawas. Jika namanya sesuai, catat nama tersebut (jika menggunakan formulir kertas pastikan dapat terbaca dengan jelas). Pada Id10017 Anda diminta untuk mencatat nama depan atau nama diri orang yang meninggal. Pada Id10018 Anda diminta untuk mencatat nama belakang (atau nama keluarga) (yaitu, dapat memasukkan beberapa nama) orang yang meninggal. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ensure the matching of the deceased person's name in the document/electronic list of the assigned verbal autopsy case with that reported by the respondent. If it does not match, report this to the supervisor. If the name matches, record that name (if using a paper form make sure it can be read clearly). In Id10017 you are asked to record the first name or given name of the deceased person. In Id10018 you are asked to record the last name (or family name) (i.e., may enter multiple names) of the deceased person. </span>`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|guidance_hint, 2 variants): standardize to single canonical Indonesian phrasing (`<span style="color:blue">Pastikan kesesuaian nama orang yang meninggal di dalam ...`).

### M17. `question / Id10023 / label`
- **Item:** `question / Id10023 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10023) When did (s)he die?`
- **Previous Text:** `(Id10023) Kapan beliau meninggal?`
- **Blind Back-Translation (Before):** `(Id10023) When did he/she (honorific) die?`
- **Corrected Text:** `(Id10023) Kapan orang yang meninggal wafat?`
- **Verified Back-Translation (After):** `(Id10023) When did the deceased person pass away?`
- **Clinical / Verbal Autopsy Rationale:** Uses elevated adult honorific `'beliau'` on age-agnostic question covering neonates and children; use neutral `'orang yang meninggal'` or `'almarhum/almarhumah'`. (BT note: Uses adult honorific 'beliau'.)

### M18. `question / Id10023_a / guidance_hint`
- **Item:** `question / Id10023_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The death information from the paperwork on the assigned verbal autopsy should have this information. You should still ask the respondent and then record their response for the date of death using the day/month/year (dd/mm/yyyy) format. This will be a calendar format for ODK, so you will need to put in the full date. For the paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, record the year of death. If the deceased was a stillborn baby, enter the date of delivery as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate, child or adult. Therefore, be very careful in completing the date of birth and date of death. If you make a mistake in the date of birth or death you will fill in a wrong questionnaire. </span>`
- **Previous Text:** `<span style="color:blue">Informasi kematian dari dokumen pada tugas autopsi verbal seharusnya memuat informasi ini. Anda tetap harus bertanya kepada responden lalu mencatat jawabannya untuk tanggal meninggal menggunakan format hari/bulan/tahun (hh/bb/tttt). Ini akan berupa format kalender untuk ODK, jadi Anda perlu memasukkan tanggal lengkap. Untuk kuesioner kertas, Anda akan mengisi kotak yang disediakan. Jika mereka tidak yakin dengan tanggal pastinya, catat tahun kematian. Jika orang yang meninggal adalah bayi lahir mati, masukkan tanggal persalinan (melahirkan) sebagai tanggal meninggal. Jika Anda telah mencatat tanggal kelahiran lengkap dan tanggal meninggal lengkap, perangkat elektronik akan secara otomatis memilih kuesioner yang sesuai dengan salah satu dari tiga kelompok usia: neonatus (bayi baru lahir usia 0-28 hari), anak, atau dewasa. Oleh karena itu, berhati-hatilah dalam mengisi tanggal kelahiran dan tanggal meninggal. Jika Anda membuat kesalahan pada tanggal kelahiran atau kematian, Anda akan mengisi kuesioner yang salah. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Death information from the documents on the verbal autopsy assignment should contain this information. You must still ask the respondent and record their answer for the date of death using the day/month/year (dd/mm/yyyy [hh/bb/tttt]) format. This will be a calendar format for ODK, so you need to enter the full date. For the paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, record the year of death. If the deceased person is a stillborn infant, enter the date of delivery (childbirth) as the date of death. If you have recorded the full date of birth and full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate (newborn infant aged 0-28 days [usia 0-28 hari]), child, or adult. Therefore, be careful in filling out the date of birth and date of death. If you make an error in the date of birth or death, you will fill out the wrong questionnaire. </span>`
- **Corrected Text:** `<span style="color:blue">Informasi kematian dari dokumen pada tugas autopsi verbal seharusnya memuat informasi ini. Anda tetap harus bertanya kepada responden lalu mencatat jawabannya untuk tanggal meninggal menggunakan format hari/bulan/tahun (hh/bb/tttt). Ini akan berupa format kalender untuk ODK, jadi Anda perlu memasukkan tanggal lengkap. Untuk kuesioner kertas, Anda akan mengisi kotak yang disediakan. Jika mereka tidak yakin dengan tanggal pastinya, catat tahun kematian. Jika orang yang meninggal adalah bayi lahir mati, masukkan tanggal persalinan (melahirkan) sebagai tanggal meninggal. Jika Anda telah mencatat tanggal kelahiran lengkap dan tanggal meninggal lengkap, perangkat elektronik akan secara otomatis memilih kuesioner yang sesuai dengan salah satu dari tiga kelompok usia: neonatus (bayi baru lahir usia 0-27 hari), anak, atau dewasa. Oleh karena itu, berhati-hatilah dalam mengisi tanggal kelahiran dan tanggal meninggal. Jika Anda membuat kesalahan pada tanggal kelahiran atau kematian, Anda akan mengisi kuesioner yang salah. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Death information from the document in the verbal autopsy assignment should contain this information. You still must ask the respondent and then record their answer for the date of death using the day/month/year (dd/mm/yyyy) format. This will be a calendar format for ODK, so you need to enter the full date. For the paper questionnaire, you will fill in the boxes provided. If they are not sure of the exact date, record the year of death. If the deceased person was a stillborn baby, enter the date of delivery (giving birth) as the date of death. If you have recorded the full date of birth and full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate (newborn baby aged 0-27 days), child, or adult. Therefore, be careful in filling in the date of birth and date of death. If you make an error in the date of birth or death, you will fill in the wrong questionnaire. </span>`
- **Clinical / Verbal Autopsy Rationale:** Strict `< 28` days neonatal boundary violation: inserted parenthetical gloss `'(bayi baru lahir usia 0-28 hari)'` says `0-28` days instead of `0-27` completed days / under 28 days (`'(bayi baru lahir usia 0-27 hari)'` or `'di bawah 28 hari'`). (BT note: NEONATAL BOUNDARY DEFECT: Added parenthetical gloss '(bayi baru lahir usia 0-28 hari)' saying '0-28 days' instead of '< 28 days / 0-27 completed days'!)

### M19. `question / Id10023_a / label`
- **Item:** `question / Id10023_a / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10023_a) When did (s)he die?`
- **Previous Text:** `(Id10023_a) Kapan beliau meninggal?`
- **Blind Back-Translation (Before):** `(Id10023_a) When did he/she (honorific) die?`
- **Corrected Text:** `(Id10023_a) Kapan orang yang meninggal wafat?`
- **Verified Back-Translation (After):** `(Id10023_a) When did the deceased person pass away?`
- **Clinical / Verbal Autopsy Rationale:** Uses elevated adult honorific `'beliau'` on age-agnostic question covering neonates and children; use neutral `'orang yang meninggal'` or `'almarhum/almarhumah'`. (BT note: Uses adult honorific 'beliau'.)

### M20. `question / Id10023_b / guidance_hint`
- **Item:** `question / Id10023_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The death information from the paperwork on the assigned verbal autopsy should have this information. You should still ask the respondent and then record their response for the date of death using the day/month/year (dd/mm/yyyy) format. This will be a calendar format for ODK, so you will need to put in the full date. For the paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, record the year of death. If the deceased was a stillborn baby, enter the date of delivery as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate, child or adult. Therefore, be very careful in completing the date of birth and date of death. If you make a mistake in the date of birth or death you will fill in a wrong questionnaire. </span>`
- **Previous Text:** `<span style="color:blue">Informasi kematian dari dokumen pada tugas autopsi verbal seharusnya memuat informasi ini. Anda tetap harus bertanya kepada responden lalu mencatat jawabannya untuk tanggal meninggal menggunakan format hari/bulan/tahun (hh/bb/tttt). Ini akan berupa format kalender untuk ODK, jadi Anda perlu memasukkan tanggal lengkap. Untuk kuesioner kertas, Anda akan mengisi kotak yang disediakan. Jika mereka tidak yakin dengan tanggal pastinya, catat tahun kematian. Jika orang yang meninggal adalah bayi lahir mati, masukkan tanggal persalinan (melahirkan) sebagai tanggal meninggal. Jika Anda telah mencatat tanggal kelahiran lengkap dan tanggal meninggal lengkap, perangkat elektronik akan secara otomatis memilih kuesioner yang sesuai dengan salah satu dari tiga kelompok usia: neonatus (bayi baru lahir usia 0-28 hari), anak, atau dewasa. Oleh karena itu, berhati-hatilah dalam mengisi tanggal kelahiran dan tanggal meninggal. Jika Anda membuat kesalahan pada tanggal kelahiran atau kematian, Anda akan mengisi kuesioner yang salah. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Death information from the documents on the verbal autopsy assignment should contain this information. You must still ask the respondent and record their answer for the date of death using the day/month/year (dd/mm/yyyy [hh/bb/tttt]) format. This will be a calendar format for ODK, so you need to enter the full date. For the paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, record the year of death. If the deceased person is a stillborn infant, enter the date of delivery (childbirth) as the date of death. If you have recorded the full date of birth and full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate (newborn infant aged 0-28 days [usia 0-28 hari]), child, or adult. Therefore, be careful in filling out the date of birth and date of death. If you make an error in the date of birth or death, you will fill out the wrong questionnaire. </span>`
- **Corrected Text:** `<span style="color:blue">Informasi kematian dari dokumen pada tugas autopsi verbal seharusnya memuat informasi ini. Anda tetap harus bertanya kepada responden lalu mencatat jawabannya untuk tanggal meninggal menggunakan format hari/bulan/tahun (hh/bb/tttt). Ini akan berupa format kalender untuk ODK, jadi Anda perlu memasukkan tanggal lengkap. Untuk kuesioner kertas, Anda akan mengisi kotak yang disediakan. Jika mereka tidak yakin dengan tanggal pastinya, catat tahun kematian. Jika orang yang meninggal adalah bayi lahir mati, masukkan tanggal persalinan (melahirkan) sebagai tanggal meninggal. Jika Anda telah mencatat tanggal kelahiran lengkap dan tanggal meninggal lengkap, perangkat elektronik akan secara otomatis memilih kuesioner yang sesuai dengan salah satu dari tiga kelompok usia: neonatus (bayi baru lahir usia 0-27 hari), anak, atau dewasa. Oleh karena itu, berhati-hatilah dalam mengisi tanggal kelahiran dan tanggal meninggal. Jika Anda membuat kesalahan pada tanggal kelahiran atau kematian, Anda akan mengisi kuesioner yang salah. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Death information from the document in the verbal autopsy assignment should contain this information. You still must ask the respondent and then record their answer for the date of death using the day/month/year (dd/mm/yyyy) format. This will be a calendar format for ODK, so you need to enter the full date. For the paper questionnaire, you will fill in the boxes provided. If they are not sure of the exact date, record the year of death. If the deceased person was a stillborn baby, enter the date of delivery (giving birth) as the date of death. If you have recorded the full date of birth and full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate (newborn baby aged 0-27 days), child, or adult. Therefore, be careful in filling in the date of birth and date of death. If you make an error in the date of birth or death, you will fill in the wrong questionnaire. </span>`
- **Clinical / Verbal Autopsy Rationale:** Strict `< 28` days neonatal boundary violation: inserted parenthetical gloss `'(bayi baru lahir usia 0-28 hari)'` says `0-28` days instead of `0-27` completed days / under 28 days (`'(bayi baru lahir usia 0-27 hari)'` or `'di bawah 28 hari'`). (BT note: NEONATAL BOUNDARY DEFECT: Added parenthetical gloss '(bayi baru lahir usia 0-28 hari)' saying '0-28 days' instead of '< 28 days / 0-27 completed days'!)

### M21. `question / Id10023_b / label`
- **Item:** `question / Id10023_b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10023_b) When did (s)he die?`
- **Previous Text:** `(Id10023_b) Kapan beliau meninggal?`
- **Blind Back-Translation (Before):** `(Id10023_b) When did he/she (honorific) die?`
- **Corrected Text:** `(Id10023_b) Kapan orang yang meninggal wafat?`
- **Verified Back-Translation (After):** `(Id10023_b) When did the deceased person pass away?`
- **Clinical / Verbal Autopsy Rationale:** Uses elevated adult honorific `'beliau'` on age-agnostic question covering neonates and children; use neutral `'orang yang meninggal'` or `'almarhum/almarhumah'`. (BT note: Uses adult honorific 'beliau'.)

### M22. `question / Id10024 / label`
- **Item:** `question / Id10024 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10024) Please indicate the year of death.`
- **Previous Text:** `(Id10024) Sebutkan tahun kematian.`
- **Blind Back-Translation (Before):** `(Id10024) State the year of death.`
- **Corrected Text:** `(Id10024) Mohon sebutkan tahun kematian.`
- **Verified Back-Translation (After):** `(Id10024) Please state the year of death.`
- **Clinical / Verbal Autopsy Rationale:** Register omission: drops polite `'Please'` (`'Mohon'`/`'Silakan'`); align to `'Mohon sebutkan tahun kematian.'`. (BT note: Omits 'Please' (Mohon/Silakan).)

### M23. `question / Id10053 / guidance_hint`
- **Item:** `question / Id10053 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the reported ethnicity. Do not probe too much if the respondent is uncomfortable. Enter “-“, if this information is not available or if the respondent is not happy to report the ethnicity. </span>`
- **Previous Text:** `<span style="color:blue">Catat suku bangsa/etnis yang dilaporkan. Jangan menggali terlalu banyak jika responden merasa tidak nyaman. Masukkan “-“, jika informasi ini tidak tersedia atau jika responden keberatan untuk melaporkan suku bangsa/etnis tersebut.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record the reported ethnicity/tribe. Do not probe too much if the respondent feels uncomfortable. Enter “-“, if this information is unavailable or if the respondent objects to reporting the ethnicity/tribe.</span>`
- **Corrected Text:** `<span style="color:blue">Catat suku bangsa/etnis yang dilaporkan. Jangan menggali terlalu banyak jika responden merasa tidak nyaman. Masukkan "-", jika informasi ini tidak tersedia atau jika responden keberatan untuk melaporkan suku bangsa/etnis tersebut.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record the reported ethnicity/ethnic group. Do not probe too much if the respondent feels uncomfortable. Enter "-", if this information is not available or if the respondent objects to reporting that ethnicity/ethnic group.</span>`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Contains smart quotes “-“.)

### M24. `question / Id10053 / hint`
- **Item:** `question / Id10053 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `Masukkan tanda “-“ jika informasi ini tidak tersedia.`
- **Blind Back-Translation (Before):** `Enter the sign “-“ if this information is not available.`
- **Corrected Text:** `Masukkan "-" jika informasi ini tidak tersedia.`
- **Verified Back-Translation (After):** `Enter "-" if this information is not available.`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Curly quotes “-“ around hyphen.)

### M25. `question / Id10054 / guidance_hint`
- **Item:** `question / Id10054 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the reported place of birth. Specify here village and district. A question on the facility and circumstances will be asked later. Enter a “-“ if this information is not available or unknown. </span>`
- **Previous Text:** `<span style="color:blue">Catat tempat kelahiran yang dilaporkan. Sebutkan desa/kelurahan dan kecamatan/kabupaten di sini. Pertanyaan mengenai fasilitas kesehatan dan situasinya akan ditanyakan nanti. Masukkan tanda “-“ jika informasi ini tidak tersedia atau tidak diketahui.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record the reported place of birth. Mention the village/subdistrict (desa/kelurahan) and district/regency (kecamatan/kabupaten) here. Questions regarding health facilities and circumstances will be asked later. Enter the sign “-“ if this information is unavailable or unknown.</span>`
- **Corrected Text:** `<span style="color:blue">Catat tempat kelahiran yang dilaporkan. Sebutkan desa/kelurahan dan kecamatan/kabupaten di sini. Pertanyaan mengenai fasilitas kesehatan dan situasinya akan ditanyakan nanti. Masukkan tanda "-" jika informasi ini tidak tersedia atau tidak diketahui.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record the reported place of birth. State the village/sub-district (desa/kelurahan) and district/regency (kecamatan/kabupaten) here. Questions regarding the health facility and its situation will be asked later. Enter the sign "-" if this information is not available or unknown.</span>`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Contains smart quotes “-“.)

### M26. `question / Id10054 / hint`
- **Item:** `question / Id10054 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Specify here village and district. A question on the facility and circumstances will be asked later. Enter a “-“ if this information is not available.`
- **Previous Text:** `Sebutkan desa/kelurahan dan kecamatan/kabupaten di sini. Pertanyaan mengenai fasilitas kesehatan dan situasinya akan ditanyakan nanti. Masukkan tanda “-“ jika informasi ini tidak tersedia.`
- **Blind Back-Translation (Before):** `State the village/sub-district and district/regency here. Questions regarding health facilities and their situation will be asked later. Enter the sign “-“ if this information is not available.`
- **Corrected Text:** `Sebutkan desa/kelurahan dan kecamatan/kabupaten di sini. Pertanyaan mengenai fasilitas kesehatan dan situasinya akan ditanyakan nanti. Masukkan tanda "-" jika informasi ini tidak tersedia.`
- **Verified Back-Translation (After):** `State the village/sub-district (desa/kelurahan) and district/regency (kecamatan/kabupaten) here. Questions regarding the health facility and its situation will be asked later. Enter the sign "-" if this information is not available.`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Localized admin units (desa/kelurahan, kecamatan/kabupaten); curly quotes “-“.)

### M27. `question / Id10055 / guidance_hint`
- **Item:** `question / Id10055 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">For perinatal cases, just ask for the address of the health facility or if released and at home, the home address. For neonatal deaths, the place of residence will usually be the same location as where the death occurred.</span>`
- **Previous Text:** `<span style="color:blue">Untuk kasus perinatal (seputar masa kelahiran), cukup tanyakan alamat fasilitas kesehatan atau jika sudah diperbolehkan pulang dan berada di rumah, tanyakan alamat rumah. Untuk kematian neonatal (bayi baru lahir usia 0-28 hari), tempat tinggal biasanya sama dengan lokasi terjadinya kematian.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">For perinatal cases (around the time of birth), simply ask the address of the health facility or, if already discharged and at home, ask the home address. For neonatal deaths (newborn infant aged 0-28 days [usia 0-28 hari]), the place of residence is usually the same as the location where death occurred.</span>`
- **Corrected Text:** `<span style="color:blue">Untuk kasus perinatal (seputar masa kelahiran), cukup tanyakan alamat fasilitas kesehatan atau jika sudah diperbolehkan pulang dan berada di rumah, tanyakan alamat rumah. Untuk kematian neonatal (bayi baru lahir usia 0-27 hari), tempat tinggal biasanya sama dengan lokasi terjadinya kematian.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">For perinatal cases (around the time of birth), simply ask for the address of the health facility or if already discharged and at home, ask for the home address. For neonatal deaths (newborn babies aged 0-27 days), the place of residence is usually the same as the location where the death occurred.</span>`
- **Clinical / Verbal Autopsy Rationale:** Strict `< 28` days neonatal boundary violation: inserted parenthetical gloss `'(bayi baru lahir usia 0-28 hari)'` says `0-28` days instead of `0-27` completed days / under 28 days (`'(bayi baru lahir usia 0-27 hari)'` or `'di bawah 28 hari'`). (BT note: NEONATAL BOUNDARY DEFECT: Added parenthetical gloss '(bayi baru lahir usia 0-28 hari)' saying '0-28 days' instead of '< 28 days / 0-27 completed days'!)

### M28. `question / Id10059 / guidance_hint`
- **Item:** `question / Id10059 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Select the appropriate response. A life partner is similar to a common law partner. These terms indicate a partnership where people are living together continuously in a relationship equivalent to marriage. The response options provided are used by the algorithms. Note that setting specific terms may be relevant and where possible use local terminology to ascertain marital status as long as original meaning has not been altered. Response options should be customized specifically for the local context by the project team.</span>`
- **Previous Text:** `<span style="color:blue">Pilih jawaban yang sesuai. Pasangan hidup mirip dengan pasangan serumah tanpa nikah (common law partner). Istilah-istilah ini menunjukkan hubungan di mana pasangan tinggal bersama terus-menerus dalam hubungan yang setara dengan pernikahan. Pilihan jawaban yang disediakan digunakan oleh algoritme. Perhatikan bahwa istilah khusus setempat mungkin relevan dan jika memungkinkan gunakan istilah setempat untuk memastikan status perkawinan selama arti aslinya tidak berubah. Pilihan jawaban harus disesuaikan secara khusus untuk konteks setempat oleh tim proyek.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Select the appropriate answer. Life partner is similar to an unmarried cohabiting partner (common law partner). These terms indicate a relationship where partners live together continuously in a relationship equivalent to marriage. The provided answer options are used by the algorithm. Note that specific local terms may be relevant and where possible use local terms to confirm marital status so long as the original meaning does not change. Answer options should be specifically adapted to the local context by the project team.</span>`
- **Corrected Text:** `<span style="color:blue">Pilih jawaban yang sesuai. Pasangan hidup mirip dengan pasangan serumah tanpa nikah. Istilah-istilah ini menunjukkan hubungan di mana pasangan tinggal bersama terus-menerus dalam hubungan yang setara dengan pernikahan. Pilihan jawaban yang disediakan digunakan oleh algoritme. Perhatikan bahwa istilah khusus setempat mungkin relevan dan jika memungkinkan gunakan istilah setempat untuk memastikan status perkawinan selama arti aslinya tidak berubah. Pilihan jawaban harus disesuaikan secara khusus untuk konteks setempat oleh tim proyek.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Select the appropriate answer. Life partner is similar to cohabiting partner without marriage. These terms indicate a relationship in which a couple lives together continuously in a relationship equivalent to marriage. The answer choices provided are used by the algorithm. Note that specific local terms may be relevant and if possible use local terms to ascertain marital status as long as the original meaning does not change. Answer choices must be adapted specifically for the local context by the project team.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains redundant English parenthetical `'(common law partner)'`. (BT note: Contains parenthetical English '(common law partner)'.)

### M29. `question / Id10072 / guidance_hint`
- **Item:** `question / Id10072 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the full details of place of registration. This may include the name of the village/town/municipality where the death was registered. Enter “-“, if this information is not available. The project site may add a drop-down list of location options.</span>`
- **Previous Text:** `<span style="color:blue">Catat rincian lengkap tempat pendaftaran/registrasi. Ini dapat mencakup nama desa/kota/kotamadya tempat kematian didaftarkan. Masukkan “-“, jika informasi ini tidak tersedia. Lokasi proyek dapat menambahkan daftar pilihan lokasi.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record complete details of the place of registration. This may include the name of the village/city/municipality where the death was registered. Enter “-“, if this information is unavailable. The project site may add a list of location options.</span>`
- **Corrected Text:** `<span style="color:blue">Catat rincian lengkap tempat pendaftaran/registrasi. Ini dapat mencakup nama desa/kota/kotamadya tempat kematian didaftarkan. Masukkan "-", jika informasi ini tidak tersedia. Lokasi proyek dapat menambahkan daftar pilihan lokasi.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record full details of the place of registration. This may include the name of the village/city/municipality where the death was registered. Enter "-", if this information is not available. Project sites may add a location choice list.</span>`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Contains smart quotes “-“.)

### M30. `question / Id10072 / hint`
- **Item:** `question / Id10072 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `Masukkan “-“ jika informasi ini tidak tersedia.`
- **Blind Back-Translation (Before):** `Enter “-“ if this information is not available.`
- **Corrected Text:** `Masukkan "-" jika informasi ini tidak tersedia.`
- **Verified Back-Translation (After):** `Enter "-" if this information is not available.`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Curly quotes “-“.)

### M31. `question / Id10073 / guidance_hint`
- **Item:** `question / Id10073 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the National Identification Number. For new-borns that have no ID number, use the mother’s ID. If the mother’s ID is not available, use the father’s ID. If this information is unknown or not available, enter “-“. Note whose ID was entered in the blank after the ID has been recorded.</span>`
- **Previous Text:** `<span style="color:blue">Catat Nomor Induk Kependudukan (NIK/Nomor KTP). Untuk bayi baru lahir yang belum memiliki nomor identitas, gunakan nomor identitas ibu. Jika nomor identitas ibu tidak tersedia, gunakan nomor identitas ayah. Jika informasi ini tidak diketahui atau tidak tersedia, masukkan “-“. Catat nomor identitas siapa yang dimasukkan pada kolom kosong setelah nomor identitas dicatat.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record the Population Identification Number (NIK/KTP Number [National ID]). For newborn infants who do not yet have an identity number, use the mother's identity number. If the mother's identity number is unavailable, use the father's identity number. If this information is unknown or unavailable, enter “-“. Record whose identity number was entered in the blank space after the identity number is recorded.</span>`
- **Corrected Text:** `<span style="color:blue">Catat Nomor Induk Kependudukan (NIK/Nomor KTP). Untuk bayi baru lahir yang belum memiliki nomor identitas, gunakan nomor identitas ibu. Jika nomor identitas ibu tidak tersedia, gunakan nomor identitas ayah. Jika informasi ini tidak diketahui atau tidak tersedia, masukkan "-". Catat nomor identitas siapa yang dimasukkan pada kolom kosong setelah nomor identitas dicatat.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record the National Identification Number (NIK/KTP Number). For newborn babies who do not yet have an identity number, use the mother's identity number. If the mother's identity number is not available, use the father's identity number. If this information is unknown or unavailable, enter "-". Record whose identity number was entered in the blank field after the identity number is recorded.</span>`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Contains smart quotes “-“.)

### M32. `question / Id10073 / hint`
- **Item:** `question / Id10073 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Record the National Identification Number. For newborns that have no ID number, use the mother’s ID. If the mother’s ID is not available, use the father’s ID. If this information is unknown or not available, enter “-“. Note whose ID was entered in the blank after the ID has been recorded.`
- **Previous Text:** `Catat Nomor Induk Kependudukan (NIK/Nomor KTP). Untuk bayi baru lahir yang belum memiliki nomor identitas, gunakan nomor identitas ibu. Jika nomor identitas ibu tidak tersedia, gunakan nomor identitas ayah. Jika informasi ini tidak diketahui atau tidak tersedia, masukkan “-“. Catat nomor identitas siapa yang dimasukkan pada kolom kosong setelah nomor identitas dicatat.`
- **Blind Back-Translation (Before):** `Record the Population Identification Number (NIK/KTP Number). For newborn babies who do not yet have an ID number, use the mother's ID number. If the mother's ID number is not available, use the father's ID number. If this information is unknown or unavailable, enter “-“. Record whose ID number was entered in the blank field after the ID number is recorded.`
- **Corrected Text:** `Catat Nomor Induk Kependudukan (NIK/Nomor KTP). Untuk bayi baru lahir yang belum memiliki nomor identitas, gunakan nomor identitas ibu. Jika nomor identitas ibu tidak tersedia, gunakan nomor identitas ayah. Jika informasi ini tidak diketahui atau tidak tersedia, masukkan "-". Catat nomor identitas siapa yang dimasukkan pada kolom kosong setelah nomor identitas dicatat.`
- **Verified Back-Translation (After):** `Record the National Identification Number (NIK/KTP Number). For newborn babies who do not yet have an identity number, use the mother's identity number. If the mother's identity number is not available, use the father's identity number. If this information is unknown or unavailable, enter "-". Record whose identity number was entered in the blank field after the identity number is recorded.`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Localized to Indonesian NIK/KTP; curly quotes “-“.)

### M33. `question / Id10077 / guidance_hint`
- **Item:** `question / Id10077 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This is an opening question to check whether the death was associated with any injury or accident. If the response is “YES”, proceed with the following questions. These questions are generally straightforward and readily understood, with little potential for error in the response, except in the case of stigma or apprehension of involvement with police or other administration. Neonate: If the answer is "NO", then skip to Id10351. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. Children: If the answer is "NO", then skip to Id10408. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. Adult: If the answer is "NO", then skip to Id10120_unit. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions to Id10079.</span>`
- **Previous Text:** `<span style="color:blue">Ini adalah pertanyaan pembuka untuk memeriksa apakah kematian tersebut berhubungan dengan cedera (luka) atau kecelakaan. Jika jawabannya “YA”, lanjutkan dengan pertanyaan-pertanyaan berikut. Pertanyaan-pertanyaan ini umumnya jelas dan mudah dipahami, dengan kemungkinan kesalahan jawaban yang kecil, kecuali jika ada stigma atau rasa takut akan keterlibatan dengan polisi atau pihak berwenang lainnya. Bayi baru lahir (neonatus): Jika jawabannya "TIDAK", lewati ke Id10351. Namun, jika jawabannya "Tidak tahu/Menolak menjawab", pewawancara harus menggali lebih lanjut dan melanjutkan dengan pertanyaan-pertanyaan berikutnya. Anak-anak: Jika jawabannya "TIDAK", lewati ke Id10408. Namun, jika jawabannya "Tidak tahu/Menolak menjawab", pewawancara harus menggali lebih lanjut dan melanjutkan dengan pertanyaan-pertanyaan berikutnya. Dewasa: Jika jawabannya "TIDAK", lewati ke Id10120_unit. Namun, jika jawabannya "Tidak tahu/Menolak menjawab", pewawancara harus menggali lebih lanjut dan melanjutkan dengan pertanyaan-pertanyaan berikutnya hingga Id10079.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This is an opening question to check whether the death is related to an injury (wound) or accident. If the answer is “YES”, proceed with the following questions. These questions are generally clear and easy to understand, with a low likelihood of answer errors, unless there is stigma or fear of involvement with police or other authorities. Newborn infants (neonates): If the answer is "NO", skip to Id10351. However, if the answer is "Don't know/Refused to answer", the interviewer must probe further and continue with the next questions. Children: If the answer is "NO", skip to Id10408. However, if the answer is "Don't know/Refused to answer", the interviewer must probe further and continue with the next questions. Adults: If the answer is "NO", skip to Id10120_unit. However, if the answer is "Don't know/Refused to answer", the interviewer must probe further and continue with the next questions UP TO Id10079 [hingga Id10079].</span>`
- **Corrected Text:** `<span style="color:blue">Ini adalah pertanyaan pembuka untuk memeriksa apakah kematian tersebut berhubungan dengan cedera (luka) atau kecelakaan. Jika jawabannya “YA”, lanjutkan dengan pertanyaan-pertanyaan berikut. Pertanyaan-pertanyaan ini umumnya jelas dan mudah dipahami, dengan kemungkinan kesalahan jawaban yang kecil, kecuali jika ada stigma atau rasa takut akan keterlibatan dengan polisi atau pihak berwenang lainnya. Bayi baru lahir (neonatus): Jika jawabannya "TIDAK", lewati ke Id10351. Namun, jika jawabannya "Tidak tahu/Menolak menjawab", pewawancara harus menggali lebih lanjut dan melanjutkan dengan pertanyaan-pertanyaan berikutnya. Anak-anak: Jika jawabannya "TIDAK", lewati ke Id10408. Namun, jika jawabannya "Tidak tahu/Menolak menjawab", pewawancara harus menggali lebih lanjut dan melanjutkan dengan pertanyaan-pertanyaan berikutnya. Dewasa: Jika jawabannya "TIDAK", lewati ke Id10120_unit. Namun, jika jawabannya "Tidak tahu/Menolak menjawab", pewawancara harus menggali lebih lanjut dan melanjutkan dengan pertanyaan-pertanyaan berikutnya mulai dari Id10079 dan seterusnya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This is an opening question to check whether the death was related to an injury (wound) or accident. If the answer is "YES", continue with the following questions. These questions are generally clear and easy to understand, with a small chance of response error, unless there is stigma or fear of involvement with the police or other authorities. Newborn (neonate): If the answer is "NO", skip to Id10351. However, if the answer is "Don't know/Refused to answer", the interviewer must probe further and continue with the next questions. Children: If the answer is "NO", skip to Id10408. However, if the answer is "Don't know/Refused to answer", the interviewer must probe further and continue with the next questions. Adult: If the answer is "NO", skip to Id10120_unit. However, if the answer is "Don't know/Refused to answer", the interviewer must probe further and continue with the next questions starting from Id10079 onwards.</span>`
- **Clinical / Verbal Autopsy Rationale:** Inverted skip direction on adult `DK/Ref`: `'melanjutkan dengan pertanyaan-pertanyaan berikutnya hingga Id10079'` literally says 'continue with the next questions UP TO Id10079' instead of 'from Id10079 onward' (`'melanjutkan dengan pertanyaan berikutnya mulai dari Id10079 dan seterusnya'`). (BT note: CRITICAL SKIP DIRECTION DEFECT: 'melanjutkan dengan pertanyaan-pertanyaan berikutnya hingga Id10079' literally means 'continue with the next questions UP TO Id10079' instead of 'from Id10079 onward' (mulai dari Id10079 dan seterusnya)!)

### M34. `question / Id10077_a / hint`
- **Item:** `question / Id10077_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Establish whether the deceased died within 7 days or more of the accident or injury that led to death. This is important as it will determine the length of the VA interview. If within 7 days then the deceased likely died from the accident or injury and only maternal questions will be asked in addition to the injury section. If more than 7 days, the full VA interview will be conducted.`
- **Previous Text:** `Pastikan apakah orang yang meninggal wafat dalam waktu 7 hari atau lebih setelah kecelakaan atau cedera (luka) yang menyebabkan kematian. Hal ini penting karena akan menentukan durasi wawancara otopsi verbal (VA). Jika dalam waktu 7 hari, kemungkinan besar orang yang meninggal wafat akibat kecelakaan atau cedera (luka) tersebut dan hanya pertanyaan tentang kesehatan ibu yang akan ditanyakan selain bagian cedera (luka). Jika lebih dari 7 hari, seluruh wawancara otopsi verbal (VA) lengkap akan dilakukan.`
- **Blind Back-Translation (Before):** `Confirm whether the deceased person died within 7 days or more after the accident or injury (wound) that caused death. This is important because it will determine the duration of the verbal autopsy (VA) interview. If within 7 days, most likely the deceased person died due to that accident or injury (wound) and only questions about maternal health will be asked besides the injury (wound) section. If more than 7 days, the entire complete verbal autopsy (VA) interview will be conducted.`
- **Corrected Text:** `Pastikan apakah orang yang meninggal wafat dalam waktu 7 hari atau lebih setelah kecelakaan atau cedera (luka) yang menyebabkan kematian. Hal ini penting karena akan menentukan durasi wawancara autopsi verbal (VA). Jika dalam waktu 7 hari, kemungkinan besar orang yang meninggal wafat akibat kecelakaan atau cedera (luka) tersebut dan hanya pertanyaan tentang kesehatan ibu yang akan ditanyakan selain bagian cedera (luka). Jika lebih dari 7 hari, seluruh wawancara autopsi verbal (VA) lengkap akan dilakukan.`
- **Verified Back-Translation (After):** `Confirm whether the deceased person passed away within 7 days or more after the accident or injury (wound) that caused death. This is important because it will determine the duration of the verbal autopsy (VA) interview. If within 7 days, it is very likely the deceased person passed away due to that accident or injury (wound) and only questions about maternal health will be asked in addition to the injury (wound) section. If more than 7 days, the entire full verbal autopsy (VA) interview will be conducted.`
- **Clinical / Verbal Autopsy Rationale:** Terminology inconsistency: `'otopsi'` here vs `'autopsi'` (KBBI standard) across `Id10010a..c`, `socialautopsy`, and `doris_autopsy_*`; standardize to `'autopsi'`. (BT note: Literally 'dalam waktu 7 hari atau lebih' ('within 7 days or more'); uses 'otopsi' vs 'autopsi'.)

### M35. `question / Id10077_b / label`
- **Item:** `question / Id10077_b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10077_b) [Interviewer click "OK" to confirm the answer: She/died less than or equal to 7 days after the accident]`
- **Previous Text:** `(Id10077_b) [Pewawancara klik "OK" untuk mengonfirmasi jawaban: Dia meninggal dunia kurang dari atau sama dengan 7 hari setelah kecelakaan]`
- **Blind Back-Translation (Before):** `(Id10077_b) [Interviewer click "OK" to confirm answer: He/she passed away less than or equal to 7 days after the accident]`
- **Corrected Text:** `(Id10077_b) [Pewawancara klik "OK" untuk mengonfirmasi jawaban: Dia meninggal dunia kurang dari atau sama dengan 7 hari setelah cedera (luka) atau kecelakaan]`
- **Verified Back-Translation (After):** `(Id10077_b) [Interviewer click "OK" to confirm answer: He/she died less than or equal to 7 days after the injury (wound) or accident]`
- **Clinical / Verbal Autopsy Rationale:** Confirm text says `'setelah kecelakaan'` ('after the accident'), omitting `'atau cedera (luka)'` ('or injury'); align with `Id10077_a` (`'setelah cedera (luka) atau kecelakaan'`). (BT note: Says 'kecelakaan' (accident), omitting 'injury'.)

### M36. `question / Id10083 / hint`
- **Item:** `question / Id10083 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `Ini mencakup kecelakaan dan kasus yang tidak diketahui apakah itu kecelakaan ataukah ada kekerasan yang disengaja.`
- **Blind Back-Translation (Before):** `This includes accidents and cases where it is unknown whether it was an accident or there was intentional violence.`
- **Corrected Text:** `Ini mencakup kecelakaan dan kasus-kasus yang tidak diketahui apakah itu kecelakaan atau ada tindak kekerasan yang disengaja.`
- **Verified Back-Translation (After):** `This includes accidents and cases where it is unknown whether it was an accident or there was intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (5x question|hint, 3 variants): standardize to single canonical Indonesian phrasing (`Ini mencakup kecelakaan dan kasus-kasus yang tidak diketahui apakah itu kecelaka...`).

### M37. `question / Id10096 / hint`
- **Item:** `question / Id10096 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `Ini mencakup kecelakaan dan kasus yang tidak diketahui apakah merupakan kecelakaan atau terdapat unsur kekerasan yang disengaja.`
- **Blind Back-Translation (Before):** `This includes accidents and cases where it is unknown whether it was an accident or contains an element of intentional violence.`
- **Corrected Text:** `Ini mencakup kecelakaan dan kasus-kasus yang tidak diketahui apakah itu kecelakaan atau ada tindak kekerasan yang disengaja.`
- **Verified Back-Translation (After):** `This includes accidents and cases where it is unknown whether it was an accident or there was intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (5x question|hint, 3 variants): standardize to single canonical Indonesian phrasing (`Ini mencakup kecelakaan dan kasus-kasus yang tidak diketahui apakah itu kecelaka...`).

### M38. `question / Id10104 / guidance_hint`
- **Item:** `question / Id10104 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Crying is a sign of breathing. If a baby cried at birth, it indicates that the baby was alive at birth. In some instances, the baby may not cry but still there may be a visible breathing effort, but this may be difficult to observe. Hence the reliance on the cry at birth, to signify breathing, and therefore life. There is a separate question on breathing later on in this section. This question only pertains to crying. This is an important filter question, as a negative response will point towards a stillbirth. Stillbirth refers to babies born with no signs of life at or after 28 weeks of gestation. Fetal death before 28 weeks is regarded as abortion or miscarriage. If "NO/DK/Ref", skip to Id10377. If "YES", proceed with the next question.</span>`
- **Previous Text:** `<span style="color:blue">Menangis adalah tanda pernapasan. Jika bayi menangis saat kelahiran, ini menandakan bahwa bayi masih hidup saat kelahiran. Dalam beberapa kasus, bayi mungkin tidak menangis tetapi masih ada usaha pernapasan yang terlihat, namun hal ini mungkin sulit diamati. Oleh karena itu, tangisan saat kelahiran menjadi acuan untuk menandakan pernapasan, dan dengan demikian kehidupan. Ada pertanyaan terpisah tentang pernapasan nanti di bagian ini. Pertanyaan ini hanya berkaitan dengan menangis. Ini adalah pertanyaan penyaring yang penting, karena jawaban negatif akan mengarah pada lahir mati. Lahir mati mengacu pada bayi yang lahir tanpa tanda-tanda kehidupan pada atau setelah 28 minggu usia kehamilan. Kematian janin sebelum 28 minggu dianggap sebagai aborsi (pengguguran kandungan) atau keguguran. Jika "TIDAK/TT/Menolak", lompat ke Id10377. Jika "YA", lanjutkan ke pertanyaan berikutnya.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Crying is a sign of breathing. If the baby cried at birth, this indicates that the baby was alive at birth. In some cases, the baby may not cry while there is still a visible breathing effort, though this may be difficult to observe. Therefore, crying at birth serves as a benchmark to indicate breathing, and thus life. There is a separate question about breathing later in this section. This question relates only to crying. This is an important filter question, as a negative answer will point toward stillbirth. Stillbirth refers to babies born without signs of life at or after 28 weeks of gestational age. Fetal death prior to 28 weeks is considered abortion (termination of pregnancy) or miscarriage. If "NO/DK [TT]/Refused", skip to Id10377. If "YES", proceed to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">Menangis adalah tanda pernapasan. Jika bayi menangis saat kelahiran, ini menandakan bahwa bayi masih hidup saat kelahiran. Dalam beberapa kasus, bayi mungkin tidak menangis tetapi masih ada usaha pernapasan yang terlihat, namun hal ini mungkin sulit diamati. Oleh karena itu, tangisan saat kelahiran menjadi acuan untuk menandakan pernapasan, dan dengan demikian kehidupan. Ada pertanyaan terpisah tentang pernapasan nanti di bagian ini. Pertanyaan ini hanya berkaitan dengan menangis. Ini adalah pertanyaan penyaring yang penting, karena jawaban negatif akan mengarah pada lahir mati. Lahir mati mengacu pada bayi yang lahir tanpa tanda-tanda kehidupan pada atau setelah 28 minggu usia kehamilan. Kematian janin sebelum 28 minggu dianggap sebagai aborsi (penghentian kehamilan) atau keguguran. Jika "TIDAK/Tidak tahu/Menolak menjawab", lompat ke Id10377. Jika "YA", lanjutkan ke pertanyaan berikutnya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Crying is a sign of breathing. If the baby cried at birth, this indicates that the baby was still alive at birth. In some cases, the baby may not cry but there is still visible breathing effort, however this may be difficult to observe. Therefore, crying at birth becomes the reference to indicate breathing, and thus life. There is a separate question about breathing later in this section. This question only relates to crying. This is an important screening question, because a negative answer will lead to stillbirth. Stillbirth refers to a baby born with no signs of life at or after 28 weeks of gestational age. Fetal death before 28 weeks is considered an abortion (termination of pregnancy) or miscarriage. If "NO/Don't know/Refuse to answer", jump to Id10377. If "YES", continue to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`). Expand opaque DK/Ref shorthand TT/Menolak.

### M39. `question / Id10105 / guidance_hint`
- **Item:** `question / Id10105 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The timing of the first cry is indicative of whether the baby’s health was affected by events during the pregnancy, labour or delivery. Probe carefully whether the baby cried immediately after birth, and if so, record the response as "YES". In some instances, there may have been some delay (from one to several minutes) between birth, and the first cry. In such a case, record the response as “NO”, and proceed with the next question. </span>`
- **Previous Text:** `<span style="color:blue">Waktu tangisan pertama menunjukkan apakah kesehatan bayi dipengaruhi oleh peristiwa selama kehamilan, nyeri persalinan, atau persalinan (melahirkan). Gali informasi secara saksama apakah bayi langsung menangis setelah kelahiran, dan jika ya, catat jawabannya sebagai "YA". Dalam beberapa kasus, mungkin ada jeda waktu (dari satu hingga beberapa menit) antara kelahiran dan tangisan pertama. Dalam kasus seperti itu, catat jawabannya sebagai “TIDAK”, dan lanjutkan ke pertanyaan berikutnya.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The timing of the first cry indicates whether the baby's health was affected by events during pregnancy, labor pains, or delivery (childbirth). Probe carefully whether the baby cried immediately after birth, and if yes, record the answer as "YES". In some cases, there may be a time delay (from one to several minutes) between birth and the first cry. In such a case, record the answer as “NO”, and proceed to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">Waktu tangisan pertama menunjukkan apakah kesehatan bayi dipengaruhi oleh peristiwa selama kehamilan, proses persalinan, atau persalinan (melahirkan). Gali informasi secara saksama apakah bayi langsung menangis setelah kelahiran, dan jika ya, catat jawabannya sebagai "YA". Dalam beberapa kasus, mungkin ada jeda waktu (dari satu hingga beberapa menit) antara kelahiran dan tangisan pertama. Dalam kasus seperti itu, catat jawabannya sebagai “TIDAK”, dan lanjutkan ke pertanyaan berikutnya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The time of the first cry indicates whether the baby's health was affected by events during pregnancy, labor, or delivery (giving birth). Probe carefully whether the baby cried immediately after birth, and if yes, record the answer as "YES". In some cases, there may be a time gap (from one to several minutes) between birth and the first cry. In such cases, record the answer as "NO", and continue to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M40. `question / Id10106 / guidance_hint`
- **Item:** `question / Id10106 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is relevant for both potential responses to the previous question. If the answer to Id10105 was "YES", then this question aims to confirm the timing. If the baby cried immediately, record as “0” (zero) minutes. However, if the cry was delayed, then the time it took between birth and the first cry is a helpful indicator to assess whether the baby died from events that occurred during labour or delivery. Probe carefully to find out the time and record in minutes. A valid response is between 0–60 minutes. If the respondent can’t recall the exact time interval between the birth and the first cry, prompt and record according to what is medically relevant to capture: if baby cried approximately within 5 minutes (interviewer to enter 4 minutes); or if baby cried approximately after more than 5 minutes (interviewer to enter 6 minutes). For “don’t know”, enter “99”. For “refused to answer”, enter “88”. If the respondent states that the baby never cried, revert back to Id10104 and enter the correct response.</span>`
- **Previous Text:** `<span style="color:blue">Pertanyaan ini relevan untuk kedua kemungkinan jawaban dari pertanyaan sebelumnya. Jika jawaban untuk Id10105 adalah "YA", maka pertanyaan ini bertujuan untuk memastikan waktunya. Jika bayi langsung menangis, catat sebagai “0” (nol) menit. Namun, jika tangisannya tertunda, maka waktu yang dibutuhkan antara kelahiran dan tangisan pertama merupakan indikator yang berguna untuk menilai apakah bayi meninggal akibat peristiwa yang terjadi selama nyeri persalinan atau persalinan (melahirkan). Gali informasi secara saksama untuk mengetahui waktunya dan catat dalam menit. Jawaban yang sah adalah antara 0–60 menit. Jika responden tidak dapat mengingat rentang waktu pasti antara kelahiran dan tangisan pertama, bantu arahkan dan catat sesuai dengan apa yang relevan secara medis: jika bayi menangis kira-kira dalam waktu 5 menit (pewawancara memasukkan 4 menit); atau jika bayi menangis kira-kira setelah lebih dari 5 menit (pewawancara memasukkan 6 menit). Untuk “tidak tahu”, masukkan “99”. Untuk “menolak menjawab”, masukkan “88”. Jika responden menyatakan bahwa bayi tidak pernah menangis, kembali ke Id10104 dan masukkan jawaban yang benar.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is relevant for both possible answers from the previous question. If the answer for Id10105 was "YES", then this question aims to confirm the timing. If the baby cried immediately, record as “0” (zero) minutes. However, if crying was delayed, then the time taken between birth and the first cry is a useful indicator to assess whether the baby died due to events occurring during labor pains or delivery (childbirth). Probe carefully to find out the time and record in minutes. A valid answer is between 0–60 minutes. If the respondent cannot recall the exact time interval between birth and the first cry, prompt and record according to what is medically relevant: if the baby cried roughly within 5 minutes (interviewer enters 4 minutes); or if the baby cried roughly after more than 5 minutes (interviewer enters 6 minutes). For “don't know”, enter “99”. For “refused to answer”, enter “88”. If the respondent states that the baby never cried, go back to Id10104 and enter the correct answer.</span>`
- **Corrected Text:** `<span style="color:blue">Pertanyaan ini relevan untuk kedua kemungkinan jawaban dari pertanyaan sebelumnya. Jika jawaban untuk Id10105 adalah "YA", maka pertanyaan ini bertujuan untuk memastikan waktunya. Jika bayi langsung menangis, catat sebagai “0” (nol) menit. Namun, jika tangisannya tertunda, maka waktu yang dibutuhkan antara kelahiran dan tangisan pertama merupakan indikator yang berguna untuk menilai apakah bayi meninggal akibat peristiwa yang terjadi selama proses persalinan atau persalinan (melahirkan). Gali informasi secara saksama untuk mengetahui waktunya dan catat dalam menit. Jawaban yang sah adalah antara 0–60 menit. Jika responden tidak dapat mengingat rentang waktu pasti antara kelahiran dan tangisan pertama, bantu arahkan dan catat sesuai dengan apa yang relevan secara medis: jika bayi menangis kira-kira dalam waktu 5 menit (pewawancara memasukkan 4 menit); atau jika bayi menangis kira-kira setelah lebih dari 5 menit (pewawancara memasukkan 6 menit). Untuk “tidak tahu”, masukkan “99”. Untuk “menolak menjawab”, masukkan “88”. Jika responden menyatakan bahwa bayi tidak pernah menangis, kembali ke Id10104 dan masukkan jawaban yang benar.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is relevant for both possible answers from the previous question. If the answer to Id10105 is "YES", then this question aims to confirm the time. If the baby cried immediately, record as "0" (zero) minutes. However, if the crying was delayed, then the time taken between birth and the first cry is a useful indicator to assess whether the baby died due to events occurring during labor or delivery (giving birth). Probe carefully to find out the time and record in minutes. Valid answers are between 0–60 minutes. If the respondent cannot remember the exact time span between birth and the first cry, help guide and record according to what is medically relevant: if the baby cried approximately within 5 minutes (interviewer enters 4 minutes); or if the baby cried approximately after more than 5 minutes (interviewer enters 6 minutes). For "don't know", enter "99". For "refused to answer", enter "88". If the respondent states that the baby never cried, return to Id10104 and enter the correct answer.</span>`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M41. `question / Id10116 / hint`
- **Item:** `question / Id10116 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Macerated means the body was pulpy. This indicates that the baby has been dead inside the mother for some time.`
- **Previous Text:** `Maserasi berarti tubuh bayi lembek. Hal ini menunjukkan bahwa bayi telah meninggal di dalam kandungan selama beberapa waktu.`
- **Blind Back-Translation (Before):** `Maceration means the baby's body is soft/mushy. This indicates that the baby had died in the womb for some time.`
- **Corrected Text:** `Kulit dan jaringan tubuh bayi yang melunak (maserasi) berarti tubuh bayi terasa lembek dan kulitnya mengelupas. Hal ini menunjukkan bahwa bayi telah meninggal di dalam kandungan selama beberapa waktu.`
- **Verified Back-Translation (After):** `Softening of the baby's skin and body tissue (maceration) means the baby's body feels soft/mushy and its skin is peeling. This indicates that the baby had died in the womb for some time.`
- **Clinical / Verbal Autopsy Rationale:** Say-It-Aloud clinical register: opens with opaque loanword `'Maserasi'` and omits the peeling-skin cue (`'tubuh bayi lembek'`); add plain spoken cues (`'tubuh bayi terasa lembek dan kulitnya mengelupas'`). (BT note: Starts with clinical loanword 'Maserasi'; mentions soft body only (no peeling skin cue in hint).) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M42. `question / Id10116 / label`
- **Item:** `question / Id10116 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10116)  Was the baby's body soft, discoloured and the skin peeling away?`
- **Previous Text:** `(Id10116)  Apakah tubuh bayi lembek, berubah warna, dan kulitnya mengelupas?`
- **Blind Back-Translation (Before):** `(Id10116)  Was the baby's body soft/mushy, discolored, and with peeling skin?`
- **Corrected Text:** `(Id10116) Apakah tubuh bayi lembek, berubah warna, dan kulitnya mengelupas?`
- **Verified Back-Translation (After):** `(Id10116) Was the baby's body soft/mushy, discolored, and its skin peeling?`
- **Clinical / Verbal Autopsy Rationale:** Double space after leading `(Id######)` code tag; normalize to a single space. (BT note: Double space after '(Id10116)'.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M43. `question / Id10120_0 / constraint_message`
- **Item:** `question / Id10120_0 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `Harap masukkan nilai yang lebih kecil dari usia neonatus (bayi baru lahir) dalam hitungan hari saat kematian.`
- **Blind Back-Translation (Before):** `Please enter a value smaller than the neonate's (newborn baby's) age in days at death.`
- **Corrected Text:** `Harap masukkan nilai yang kurang dari usia bayi baru lahir dalam hitungan hari saat kematian.`
- **Verified Back-Translation (After):** `Please enter a value that is less than the newborn baby's age in days at death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 5 variants): standardize to single canonical Indonesian phrasing (`Harap masukkan nilai yang kurang dari usia bayi baru lahir dalam hitungan hari s...`).

### M44. `question / Id10120_0 / hint`
- **Item:** `question / Id10120_0 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was s(h)e ill for less than 1 week - interviewer to enter 6 days; 1 to 2 weeks - interviewer to enter 13 days; 2 to 3 weeks - interviewer to enter 20 days;  3 to 4 weeks – interviewer to enter 27 days.`
- **Previous Text:** `Jika responden tidak dapat menjawab, beri arahan: Apakah almarhum/almarhumah sakit selama kurang dari 1 minggu - pewawancara memasukkan 6 hari; 1 hingga 2 minggu - pewawancara memasukkan 13 hari; 2 hingga 3 minggu - pewawancara memasukkan 20 hari; 3 hingga 4 minggu – pewawancara memasukkan 27 hari.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, give guidance: Was the deceased sick for less than 1 week - interviewer enters 6 days; 1 to 2 weeks - interviewer enters 13 days; 2 to 3 weeks - interviewer enters 20 days; 3 to 4 weeks – interviewer enters 27 days.`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah almarhum/almarhumah sakit selama kurang dari 1 minggu - pewawancara memasukkan 6 hari; 1 hingga 2 minggu - pewawancara memasukkan 13 hari; 2 hingga 3 minggu - pewawancara memasukkan 20 hari; 3 hingga 4 minggu – pewawancara memasukkan 27 hari.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Was the deceased ill for less than 1 week - interviewer enters 6 days; 1 to 2 weeks - interviewer enters 13 days; 2 to 3 weeks - interviewer enters 20 days; 3 to 4 weeks – interviewer enters 27 days.`
- **Clinical / Verbal Autopsy Rationale:** Fallback prompt outer-frame drift: uses `'beri arahan:'` / `'berikan petunjuk:'` instead of canonical spoken `'tanyakan:'` used across 21/31 fallback hints.

### M45. `question / Id10125 / guidance_hint`
- **Item:** `question / Id10125 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhirnya.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during their final illness.</span>`
- **Corrected Text:** `<span style="color:blue">Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). (BT note: MISSING LIFETIME SCOPE: Restricts to 'selama penyakit terakhirnya' ('during their final illness') only — omits 'atau sebelumnya' ('or earlier').)

### M46. `question / Id10125 / hint`
- **Item:** `question / Id10125 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhirnya.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during his/her final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhirnya' (during final illness) ONLY, missing 'or earlier'.)

### M47. `question / Id10125 / label`
- **Item:** `question / Id10125 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10125) Was there any diagnosis by a health professional of tuberculosis?`
- **Previous Text:** `(Id10125) Apakah ada diagnosis TBC (tuberkulosis) oleh tenaga kesehatan profesional?`
- **Blind Back-Translation (Before):** `(Id10125) Was there a diagnosis of TB (tuberculosis) by a health professional?`
- **Corrected Text:** `(Id10125) Apakah orang yang meninggal pernah didiagnosis menderita TBC (tuberkulosis) oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10125) Was the deceased person ever diagnosed with TB (tuberculosis) by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent ('for him/her / the deceased') and explicit 'ever' ('pernah').)

### M48. `question / Id10126 / hint`
- **Item:** `question / Id10126 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M49. `question / Id10126 / label`
- **Item:** `question / Id10126 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10126) Was an HIV test ever positive?`
- **Previous Text:** `(Id10126) Apakah hasil tes HIV pernah positif?`
- **Blind Back-Translation (Before):** `(Id10126) Was an HIV test result ever positive?`
- **Corrected Text:** `(Id10126) Apakah hasil tes HIV orang yang meninggal pernah positif?`
- **Verified Back-Translation (After):** `(Id10126) Was the deceased person's HIV test result ever positive?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. (BT note: Omits explicit deceased referent (whose HIV test).)

### M50. `question / Id10127 / guidance_hint`
- **Item:** `question / Id10127 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have AIDS, the final illness in HIV that leads to death. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita AIDS, yaitu tahap akhir penyakit HIV yang menyebabkan kematian. Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed as suffering from AIDS, namely the final stage of HIV disease that causes death. Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other health professional during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita AIDS, yaitu tahap akhir penyakit HIV yang menyebabkan kematian. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with AIDS, i.e., the late/final stage of HIV disease that leads to death. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). (BT note: MISSING LIFETIME SCOPE in reminder sentence: 'selama penyakit terakhir' ('during the final illness') omits 'atau sebelumnya' ('or earlier').)

### M51. `question / Id10127 / hint`
- **Item:** `question / Id10127 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M52. `question / Id10127 / label`
- **Item:** `question / Id10127 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10127) Was there any diagnosis by a health professional of AIDS?`
- **Previous Text:** `(Id10127) Apakah ada diagnosis AIDS dari tenaga kesehatan profesional?`
- **Blind Back-Translation (Before):** `(Id10127) Was there a diagnosis of AIDS from a health professional?`
- **Corrected Text:** `(Id10127) Apakah orang yang meninggal pernah didiagnosis menderita AIDS oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10127) Was the deceased person ever diagnosed with AIDS by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. (BT note: Omits explicit deceased referent.)

### M53. `question / Id10128 / guidance_hint`
- **Item:** `question / Id10128 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was done during the illness that led to death, and if “yes” whether the test was positive. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. If the response to this question is "YES", skip to Id10482.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah tes malaria (tes cepat/dipstick atau apusan darah) dilakukan selama penyakit yang menyebabkan kematian, dan jika “ya” apakah hasilnya positif. Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir. Jika jawaban untuk pertanyaan ini adalah "YA", lompat ke Id10482.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a malaria test (rapid/dipstick test or blood smear) was performed during the illness that led to death, and if “yes” whether the result was positive. Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other health professional during the final illness. If the answer to this question is "YES", skip to Id10482.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah tes malaria (tes cepat/dipstick atau apusan darah) dilakukan selama penyakit yang menyebabkan kematian, dan jika “ya” apakah hasilnya positif. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya. Jika jawaban untuk pertanyaan ini adalah "YA", lompat ke Id10482.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a malaria test (rapid test/dipstick or blood smear) was performed during the illness that led to death, and if "yes" whether the result was positive. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness. If the answer to this question is "YES", jump to Id10482.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). (BT note: Reminder says 'selama penyakit terakhir' (omits 'or earlier').)

### M54. `question / Id10128 / hint`
- **Item:** `question / Id10128 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M55. `question / Id10129 / guidance_hint`
- **Item:** `question / Id10129 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was done during the illness that led to death and if “yes” was it negative. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah tes malaria (tes cepat/dipstick atau apusan darah) dilakukan selama penyakit yang menyebabkan kematian dan jika “ya” apakah hasilnya negatif. Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a malaria test (rapid/dipstick test or blood smear) was performed during the illness that led to death and if “yes” whether the result was negative. Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other health professional during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah tes malaria (tes cepat/dipstick atau apusan darah) dilakukan selama penyakit yang menyebabkan kematian dan jika “ya” apakah hasilnya negatif. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a malaria test (rapid test/dipstick or blood smear) was performed during the illness that led to death and if "yes" whether the result was negative. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). (BT note: Reminder says 'selama penyakit terakhir' (omits 'or earlier').)

### M56. `question / Id10129 / hint`
- **Item:** `question / Id10129 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M57. `question / Id10130 / guidance_hint`
- **Item:** `question / Id10130 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a diagnosis of dengue was done during the illness that led to death. There may be a local term for dengue fever. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to ask about dengue fever. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah diagnosis demam berdarah (DBD) ditegakkan selama penyakit yang menyebabkan kematian. Mungkin ada istilah lokal untuk demam berdarah. Jika ada, pastikan istilah tersebut disebutkan dalam kuesioner terjemahan, dan gunakan istilah tersebut untuk menanyakan demam berdarah. Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a diagnosis of dengue hemorrhagic fever (DBD / dengue fever) was made during the illness that led to death. There may be a local term for dengue fever. If there is, make sure that term is mentioned in the translated questionnaire, and use that term to ask about dengue fever. Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other health professional during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah diagnosis demam berdarah (DBD) ditegakkan selama penyakit yang menyebabkan kematian. Mungkin ada istilah lokal untuk demam berdarah. Jika ada, pastikan istilah tersebut disebutkan dalam kuesioner terjemahan, dan gunakan istilah tersebut untuk menanyakan demam berdarah. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a diagnosis of dengue hemorrhagic fever (DBD) was made during the illness that led to death. There may be a local term for dengue fever. If there is, make sure that term is mentioned in the translated questionnaire, and use that term to ask about dengue fever. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). (BT note: Reminder says 'selama penyakit terakhir' (omits 'or earlier').)

### M58. `question / Id10130 / hint`
- **Item:** `question / Id10130 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M59. `question / Id10130 / label`
- **Item:** `question / Id10130 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10130) Was there any diagnosis by a health professional of dengue fever?`
- **Previous Text:** `(Id10130) Apakah ada diagnosis demam berdarah (DBD) dari tenaga kesehatan profesional?`
- **Blind Back-Translation (Before):** `(Id10130) Was there a diagnosis of dengue hemorrhagic fever (DBD) from a health professional?`
- **Corrected Text:** `(Id10130) Apakah orang yang meninggal pernah didiagnosis menderita demam berdarah (DBD) oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10130) Was the deceased person ever diagnosed with dengue hemorrhagic fever (DBD) by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent.)

### M60. `question / Id10131 / guidance_hint`
- **Item:** `question / Id10131 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a diagnosis of measles was done during the illness that led to death. There may be a local term for measles. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to ask about measles. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah diagnosis campak ditegakkan selama penyakit yang menyebabkan kematian. Mungkin ada istilah setempat untuk campak. Jika ada, pastikan istilah tersebut dicantumkan dalam kuesioner terjemahan, dan gunakan istilah tersebut untuk menanyakan tentang campak. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a diagnosis of measles was made during the illness that led to death. There may be a local term for measles. If there is, make sure that term is included in the translated questionnaire, and use that term to ask about measles. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah diagnosis campak ditegakkan selama penyakit yang menyebabkan kematian. Mungkin ada istilah setempat untuk campak. Jika ada, pastikan istilah tersebut dicantumkan dalam kuesioner terjemahan, dan gunakan istilah tersebut untuk menanyakan tentang campak. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a diagnosis of measles was made during the illness that led to death. There may be a local term for measles. If there is, make sure that term is included in the translated questionnaire, and use that term to ask about measles. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). (BT note: Reminder says 'selama penyakit terakhir' (omits 'or earlier').)

### M61. `question / Id10131 / hint`
- **Item:** `question / Id10131 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M62. `question / Id10131 / label`
- **Item:** `question / Id10131 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10131) Was there any diagnosis by a health professional of measles?`
- **Previous Text:** `(Id10131) Apakah pernah ada diagnosis campak oleh tenaga kesehatan profesional?`
- **Blind Back-Translation (Before):** `(Id10131) Had there ever been a diagnosis of measles by a health professional?`
- **Corrected Text:** `(Id10131) Apakah orang yang meninggal pernah didiagnosis menderita campak oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10131) Was the deceased person ever diagnosed with measles by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. (BT note: Omits explicit deceased referent.)

### M63. `question / Id10132 / guidance_hint`
- **Item:** `question / Id10132 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have high blood pressure by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for hypertension. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to probe.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita tekanan darah tinggi (hipertensi) oleh dokter atau petugas kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir. Mungkin ada istilah setempat untuk tekanan darah tinggi (hipertensi). Jika ada, pastikan istilah tersebut dicantumkan dalam kuesioner terjemahan, dan gunakan istilah tersebut untuk menggali informasi lebih lanjut.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed as suffering from high blood pressure (hypertension) by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for high blood pressure (hypertension). If there is, make sure that term is included in the translated questionnaire, and use that term to probe further.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita tekanan darah tinggi (hipertensi) oleh dokter atau petugas kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya. Mungkin ada istilah setempat untuk tekanan darah tinggi (hipertensi). Jika ada, pastikan istilah tersebut dicantumkan dalam kuesioner terjemahan, dan gunakan istilah tersebut untuk menggali informasi lebih lanjut.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with high blood pressure (hypertension) by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness. There may be a local term for high blood pressure (hypertension). If there is, make sure that term is included in the translated questionnaire, and use that term to probe for further information.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). (BT note: MISSING LIFETIME SCOPE in reminder: 'selama penyakit terakhir' omits 'atau sebelumnya' ('or earlier').)

### M64. `question / Id10132 / hint`
- **Item:** `question / Id10132 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M65. `question / Id10132 / label`
- **Item:** `question / Id10132 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10132) Was there any diagnosis by a health professional of high blood pressure?`
- **Previous Text:** `(Id10132) Apakah pernah ada diagnosis tekanan darah tinggi (hipertensi) oleh tenaga kesehatan profesional?`
- **Blind Back-Translation (Before):** `(Id10132) Had there ever been a diagnosis of high blood pressure (hypertension) by a health professional?`
- **Corrected Text:** `(Id10132) Apakah orang yang meninggal pernah didiagnosis menderita tekanan darah tinggi (hipertensi) oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10132) Was the deceased person ever diagnosed with high blood pressure (hypertension) by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. (BT note: Omits explicit deceased referent.)

### M66. `question / Id10133 / guidance_hint`
- **Item:** `question / Id10133 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have heart disease by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita penyakit jantung oleh dokter atau petugas kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed as suffering from heart disease by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita penyakit jantung oleh dokter atau petugas kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with heart disease by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). (BT note: MISSING LIFETIME SCOPE in reminder: 'selama penyakit terakhir' omits 'atau sebelumnya' ('or earlier').)

### M67. `question / Id10133 / hint`
- **Item:** `question / Id10133 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M68. `question / Id10133 / label`
- **Item:** `question / Id10133 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10133) Was there any diagnosis by a health professional of heart disease?`
- **Previous Text:** `(Id10133) Apakah pernah ada diagnosis penyakit jantung oleh tenaga kesehatan profesional?`
- **Blind Back-Translation (Before):** `(Id10133) Had there ever been a diagnosis of heart disease by a health professional?`
- **Corrected Text:** `(Id10133) Apakah orang yang meninggal pernah didiagnosis menderita penyakit jantung oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10133) Was the deceased person ever diagnosed with heart disease by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. (BT note: Omits explicit deceased referent.)

### M69. `question / Id10134 / guidance_hint`
- **Item:** `question / Id10134 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have diabetes by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for diabetes. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal didiagnosis menderita kencing manis (diabetes) oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang diperiksa oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhirnya. Mungkin ada istilah lokal untuk kencing manis (diabetes). Jika ada, pastikan istilah tersebut disebutkan dalam kuesioner terjemahan, dan gunakan istilah lokal tersebut untuk menggali informasi.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was diagnosed as suffering from diabetes mellitus (kencing manis / diabetes) by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis examined by a doctor, health worker, or other medical professional during their final illness. There may be a local term for diabetes. If there is, make sure that term is mentioned in the translated questionnaire, and use that local term to probe for information.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita kencing manis (diabetes) oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya. Mungkin ada istilah lokal untuk kencing manis (diabetes). Jika ada, pastikan istilah tersebut disebutkan dalam kuesioner terjemahan, dan gunakan istilah lokal tersebut untuk menggali informasi.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with diabetes (kencing manis) by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness. There may be a local term for diabetes (kencing manis). If there is, make sure that term is mentioned in the translated questionnaire, and use that local term to probe for information.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). Also omits `'pernah'` ('ever') in sentence 1. (BT note: MISSING LIFETIME SCOPE: Sentence 1 omits 'pernah' ('ever'), and sentence 2 restricts to 'selama penyakit terakhirnya' (omits 'or earlier').)

### M70. `question / Id10134 / hint`
- **Item:** `question / Id10134 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang diperiksa oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhirnya.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis examined by a doctor, health worker, or other medical professional during his/her final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'diperiksa' (examined) + 'selama penyakit terakhirnya' ONLY, missing 'or earlier'.)

### M71. `question / Id10134 / label`
- **Item:** `question / Id10134 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10134) Was there any diagnosis by a health professional of diabetes?`
- **Previous Text:** `(Id10134) Apakah ada diagnosis kencing manis (diabetes) oleh tenaga kesehatan profesional?`
- **Blind Back-Translation (Before):** `(Id10134) Was there a diagnosis of diabetes mellitus (diabetes) by a health professional?`
- **Corrected Text:** `(Id10134) Apakah orang yang meninggal pernah didiagnosis menderita kencing manis (diabetes) oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10134) Was the deceased person ever diagnosed with diabetes (kencing manis) by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent and 'pernah' (ever).)

### M72. `question / Id10135 / guidance_hint`
- **Item:** `question / Id10135 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have asthma by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for asthma. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe. You may have to demonstrate how a patient with asthma will struggle to breath.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal didiagnosis menderita asma (sesak napas) oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang diperiksa oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhirnya. Mungkin ada istilah lokal untuk asma. Jika ada, pastikan istilah tersebut disebutkan dalam kuesioner terjemahan, dan gunakan istilah lokal tersebut untuk menggali informasi. Anda mungkin perlu memperagakan bagaimana pasien asma mengalami kesulitan bernapas.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was diagnosed as suffering from asthma (shortness of breath) by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis examined by a doctor, health worker, or other medical professional during their final illness. There may be a local term for asthma. If there is, make sure that term is mentioned in the translated questionnaire, and use that local term to probe for information. You may need to demonstrate how an asthma patient experiences difficulty breathing.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita asma (sesak napas) oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya. Mungkin ada istilah lokal untuk asma. Jika ada, pastikan istilah tersebut disebutkan dalam kuesioner terjemahan, dan gunakan istilah lokal tersebut untuk menggali informasi. Anda mungkin perlu memperagakan bagaimana pasien asma mengalami kesulitan bernapas.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with asthma (shortness of breath) by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness. There may be a local term for asthma. If there is, make sure that term is mentioned in the translated questionnaire, and use that local term to probe for information. You may need to demonstrate how an asthma patient experiences difficulty breathing.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). Also omits `'pernah'` ('ever') in sentence 1. (BT note: MISSING LIFETIME SCOPE: Sentence 1 omits 'pernah' ('ever'), and sentence 2 restricts to 'selama penyakit terakhirnya' (omits 'or earlier').)

### M73. `question / Id10135 / hint`
- **Item:** `question / Id10135 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang diperiksa oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhirnya.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis examined by a doctor, health worker, or other medical professional during his/her final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'diperiksa' (examined) + 'selama penyakit terakhirnya' ONLY, missing 'or earlier'.)

### M74. `question / Id10135 / label`
- **Item:** `question / Id10135 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10135) Was there any diagnosis by a health professional of asthma?`
- **Previous Text:** `(Id10135) Apakah ada diagnosis asma oleh tenaga kesehatan profesional?`
- **Blind Back-Translation (Before):** `(Id10135) Was there a diagnosis of asthma by a health professional?`
- **Corrected Text:** `(Id10135) Apakah orang yang meninggal pernah didiagnosis menderita asma oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10135) Was the deceased person ever diagnosed with asthma by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent and 'pernah' (ever).)

### M75. `question / Id10136 / guidance_hint`
- **Item:** `question / Id10136 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have epilepsy by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for epilepsy. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe. You may have to demonstrate an episode of epilepsy.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal didiagnosis menderita epilepsi (ayan) oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang diperiksa oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhirnya. Mungkin ada istilah lokal untuk epilepsi. Jika ada, pastikan istilah tersebut disebutkan dalam kuesioner terjemahan, dan gunakan istilah lokal tersebut untuk menggali informasi. Anda mungkin perlu memperagakan serangan ayan (epilepsi).</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was diagnosed as suffering from epilepsy (ayan) by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis examined by a doctor, health worker, or other medical professional during their final illness. There may be a local term for epilepsy. If there is, make sure that term is mentioned in the translated questionnaire, and use that local term to probe for information. You may need to demonstrate an epileptic seizure (ayan).</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita epilepsi (ayan) oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya. Mungkin ada istilah lokal untuk epilepsi. Jika ada, pastikan istilah tersebut disebutkan dalam kuesioner terjemahan, dan gunakan istilah lokal tersebut untuk menggali informasi. Anda mungkin perlu memperagakan serangan ayan (epilepsi).</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with epilepsy (ayan) by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness. There may be a local term for epilepsy. If there is, make sure that term is mentioned in the translated questionnaire, and use that local term to probe for information. You may need to demonstrate an epileptic seizure.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). Also omits `'pernah'` ('ever') in sentence 1. (BT note: MISSING LIFETIME SCOPE: Sentence 1 omits 'pernah' ('ever'), and sentence 2 restricts to 'selama penyakit terakhirnya' (omits 'or earlier').)

### M76. `question / Id10136 / hint`
- **Item:** `question / Id10136 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang diperiksa oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhirnya.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis examined by a doctor, health worker, or other medical professional during his/her final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'diperiksa' (examined) + 'selama penyakit terakhirnya' ONLY, missing 'or earlier'.)

### M77. `question / Id10136 / label`
- **Item:** `question / Id10136 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10136) Was there any diagnosis by a health professional of epilepsy?`
- **Previous Text:** `(Id10136) Apakah ada diagnosis epilepsi (ayan) oleh tenaga kesehatan profesional?`
- **Blind Back-Translation (Before):** `(Id10136) Was there a diagnosis of epilepsy (epilepsy) by a health professional?`
- **Corrected Text:** `(Id10136) Apakah orang yang meninggal pernah didiagnosis menderita epilepsi (ayan) oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10136) Was the deceased person ever diagnosed with epilepsy (ayan) by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent and 'pernah' (ever).) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M78. `question / Id10137 / guidance_hint`
- **Item:** `question / Id10137 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have cancer by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for cancer. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita kanker oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang diperiksa oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhirnya. Mungkin ada istilah lokal untuk kanker. Jika ada, pastikan istilah tersebut disebutkan dalam kuesioner terjemahan, dan gunakan istilah lokal tersebut untuk menggali informasi.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed as suffering from cancer by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis examined by a doctor, health worker, or other medical professional during their final illness. There may be a local term for cancer. If there is, make sure that term is mentioned in the translated questionnaire, and use that local term to probe for information.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita kanker oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya. Mungkin ada istilah lokal untuk kanker. Jika ada, pastikan istilah tersebut disebutkan dalam kuesioner terjemahan, dan gunakan istilah lokal tersebut untuk menggali informasi.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with cancer by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness. There may be a local term for cancer. If there is, make sure that term is mentioned in the translated questionnaire, and use that local term to probe for information.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). (BT note: MISSING LIFETIME SCOPE in reminder: 'selama penyakit terakhirnya' omits 'atau sebelumnya' ('or earlier').)

### M79. `question / Id10137 / hint`
- **Item:** `question / Id10137 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang diperiksa oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhirnya.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis examined by a doctor, health worker, or other medical professional during his/her final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'diperiksa' (examined) + 'selama penyakit terakhirnya' ONLY, missing 'or earlier'.)

### M80. `question / Id10137 / label`
- **Item:** `question / Id10137 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10137) Was there any diagnosis by a health professional of cancer?`
- **Previous Text:** `(Id10137) Apakah ada diagnosis kanker oleh tenaga kesehatan profesional?`
- **Blind Back-Translation (Before):** `(Id10137) Was there a diagnosis of cancer by a health professional?`
- **Corrected Text:** `(Id10137) Apakah orang yang meninggal pernah didiagnosis menderita kanker oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10137) Was the deceased person ever diagnosed with cancer by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent and 'pernah' (ever).)

### M81. `question / Id10138 / guidance_hint`
- **Item:** `question / Id10138 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have COPD by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. Persons with COPD have frequent spells of breathlessness along with bouts of cough and sputum, often requiring medical attention for relief and treatment.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal didiagnosis menderita COPD (penyakit paru/pernapasan kronis) oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, tenaga kesehatan, atau profesional kesehatan lainnya selama penyakit terakhir. Penderita COPD sering mengalami serangan sesak napas yang disertai batuk dan dahak, yang sering kali membutuhkan perhatian medis untuk meredakannya dan untuk pengobatan.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was diagnosed as suffering from COPD (chronic lung/respiratory disease) by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness. COPD sufferers frequently experience bouts of shortness of breath accompanied by cough and phlegm, often requiring medical attention for relief and treatment.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita PPOK (penyakit paru/pernapasan kronis) oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya. Penderita PPOK sering mengalami serangan sesak napas yang disertai batuk dan dahak, yang sering kali membutuhkan perhatian medis untuk meredakannya dan untuk pengobatan.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with COPD (chronic lung/respiratory disease) by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness. COPD sufferers often experience attacks of shortness of breath accompanied by cough and phlegm, which often require medical attention for relief and for treatment.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). Also omits `'pernah'` ('ever') in sentence 1. Also uses English acronym `'COPD'` instead of Indonesian `'PPOK'`. Uses English acronym `'COPD'` whereas `Id10009|guidance_hint` and `Id10171|guidance_hint` use standard Indonesian `'PPOK'` (Penyakit Paru Obstruktif Kronis). (BT note: MISSING LIFETIME SCOPE: Sentence 1 omits 'pernah' ('ever'), sentence 2 restricts to 'selama penyakit terakhir' (omits 'or earlier'). Also uses English acronym 'COPD' instead of Indonesian 'PPOK' (used in Id10009).)

### M82. `question / Id10138 / hint`
- **Item:** `question / Id10138 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, tenaga kesehatan, atau profesional kesehatan lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M83. `question / Id10138 / label`
- **Item:** `question / Id10138 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10138) Was there any diagnosis by a health professional of Chronic Obstructive Pulmonary Disease (COPD)?`
- **Previous Text:** `(Id10138) Apakah ada diagnosis oleh tenaga kesehatan profesional mengenai Penyakit Paru Obstruktif Kronis (COPD / penyakit paru atau pernapasan kronis)?`
- **Blind Back-Translation (Before):** `(Id10138) Was there a diagnosis by a health professional of Chronic Obstructive Pulmonary Disease (COPD / chronic lung or respiratory disease)?`
- **Corrected Text:** `(Id10138) Apakah orang yang meninggal pernah didiagnosis menderita Penyakit Paru Obstruktif Kronis (PPOK / penyakit paru atau pernapasan kronis) oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10138) Was the deceased person ever diagnosed with Chronic Obstructive Pulmonary Disease (COPD / chronic lung or respiratory disease) by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. Also uses English acronym `'COPD'` instead of Indonesian `'PPOK'`. Uses English acronym `'COPD'` whereas `Id10009|guidance_hint` and `Id10171|guidance_hint` use standard Indonesian `'PPOK'` (Penyakit Paru Obstruktif Kronis). (BT note: Omits explicit deceased referent and 'pernah' (ever); uses English acronym 'COPD' rather than Indonesian 'PPOK'.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M84. `question / Id10139 / guidance_hint`
- **Item:** `question / Id10139 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have dementia by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for dementia. This is a condition where the person becomes more forgetful usually this happens for old people. If there is a local term, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita demensia (kepikunan) oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, tenaga kesehatan, atau profesional kesehatan lainnya selama penyakit terakhir. Anda mungkin perlu mencari tahu istilah setempat untuk demensia. Ini adalah kondisi di mana seseorang menjadi sangat pelupa dan biasanya terjadi pada orang lanjut usia. Jika ada istilah setempat, pastikan istilah tersebut dicantumkan dalam kuesioner terjemahan, dan gunakan istilah tersebut untuk menggali informasi.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed as suffering from dementia (senility/kepikunan) by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for dementia. This is a condition in which someone becomes very forgetful and usually occurs in elderly persons. If there is a local term, make sure that term is included in the translated questionnaire, and use that term to probe for information.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita demensia (kepikunan) oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya. Anda mungkin perlu mencari tahu istilah setempat untuk demensia. Ini adalah kondisi di mana seseorang menjadi sangat pelupa dan biasanya terjadi pada orang lanjut usia. Jika ada istilah setempat, pastikan istilah tersebut dicantumkan dalam kuesioner terjemahan, dan gunakan istilah tersebut untuk menggali informasi.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with dementia (senility/forgetfulness) by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness. You may need to find out the local term for dementia. This is a condition where a person becomes very forgetful and usually occurs in elderly people. If there is a local term, make sure that term is included in the translated questionnaire, and use that term to probe for information.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). (BT note: MISSING LIFETIME SCOPE in reminder: 'selama penyakit terakhir' omits 'atau sebelumnya' ('or earlier').)

### M85. `question / Id10139 / hint`
- **Item:** `question / Id10139 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, tenaga kesehatan, atau profesional kesehatan lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M86. `question / Id10139 / label`
- **Item:** `question / Id10139 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10139) Was there any diagnosis by a health professional of dementia?`
- **Previous Text:** `(Id10139) Apakah ada diagnosis oleh tenaga kesehatan profesional mengenai demensia (pikun)?`
- **Blind Back-Translation (Before):** `(Id10139) Was there a diagnosis by a health professional of dementia (senility)?`
- **Corrected Text:** `(Id10139) Apakah orang yang meninggal pernah didiagnosis menderita demensia (pikun) oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10139) Was the deceased person ever diagnosed with dementia (senility/forgetfulness) by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent and 'pernah' (ever).) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M87. `question / Id10140 / guidance_hint`
- **Item:** `question / Id10140 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have depression by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for depression. This is a condition where the person becomes more withdrawn from the family and community, isolated, less communicative and unhappy. If there is a local term for depression, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis mengalami depresi oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, tenaga kesehatan, atau profesional kesehatan lainnya selama penyakit terakhir. Anda mungkin perlu mencari tahu istilah setempat untuk depresi. Ini adalah kondisi di mana seseorang menjadi lebih menarik diri dari keluarga dan masyarakat, terisolasi, kurang komunikatif, dan tidak bahagia/murung berkepanjangan. Jika ada istilah setempat untuk depresi, pastikan istilah tersebut dicantumkan dalam kuesioner terjemahan, dan gunakan istilah tersebut untuk menggali informasi.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed as experiencing depression by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for depression. This is a condition in which someone becomes more withdrawn from family and society, isolated, less communicative, and unhappy/gloomy over a prolonged period. If there is a local term for depression, make sure that term is included in the translated questionnaire, and use that term to probe for information.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis mengalami depresi oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya. Anda mungkin perlu mencari tahu istilah setempat untuk depresi. Ini adalah kondisi di mana seseorang menjadi lebih menarik diri dari keluarga dan masyarakat, terisolasi, kurang komunikatif, dan tidak bahagia/murung berkepanjangan. Jika ada istilah setempat untuk depresi, pastikan istilah tersebut dicantumkan dalam kuesioner terjemahan, dan gunakan istilah tersebut untuk menggali informasi.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with experiencing depression by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness. You may need to find out the local term for depression. This is a condition where a person becomes more withdrawn from family and community, isolated, less communicative, and persistently unhappy/gloomy. If there is a local term for depression, make sure that term is included in the translated questionnaire, and use that term to probe for information.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). (BT note: MISSING LIFETIME SCOPE in reminder: 'selama penyakit terakhir' omits 'atau sebelumnya' ('or earlier').)

### M88. `question / Id10140 / hint`
- **Item:** `question / Id10140 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, tenaga kesehatan, atau profesional kesehatan lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M89. `question / Id10140 / label`
- **Item:** `question / Id10140 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10140) Was there any diagnosis by a health professional of depression?`
- **Previous Text:** `(Id10140) Apakah ada diagnosis oleh tenaga kesehatan profesional mengenai depresi?`
- **Blind Back-Translation (Before):** `(Id10140) Was there a diagnosis by a health professional of depression?`
- **Corrected Text:** `(Id10140) Apakah orang yang meninggal pernah didiagnosis mengalami depresi oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10140) Was the deceased person ever diagnosed with experiencing depression by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent and 'pernah' (ever).) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M90. `question / Id10141 / guidance_hint`
- **Item:** `question / Id10141 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have a stroke by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for stroke. This is a condition where the person suddenly becomes unconscious and/or has paralysis of one side of the body. If there is a local term for stroke, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita stroke oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhir. Mungkin ada istilah lokal untuk stroke. Ini adalah kondisi saat seseorang tiba-tiba kehilangan kesadaran dan/atau mengalami lumpuh pada satu sisi tubuh. Jika ada istilah lokal untuk stroke, pastikan istilah tersebut tercantum dalam kuesioner terjemahan, dan gunakan istilah lokal tersebut untuk menggali keterangan lebih lanjut.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed as suffering from stroke by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other medical professional during the final illness. There may be a local term for stroke. This is a condition when someone suddenly loses consciousness and/or experiences paralysis on one side of the body. If there is a local term for stroke, make sure that term is included in the translated questionnaire, and use that local term to probe for further details.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita stroke oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya. Mungkin ada istilah lokal untuk stroke. Ini adalah kondisi saat seseorang tiba-tiba kehilangan kesadaran dan/atau mengalami lumpuh pada satu sisi tubuh. Jika ada istilah lokal untuk stroke, pastikan istilah tersebut tercantum dalam kuesioner terjemahan, dan gunakan istilah lokal tersebut untuk menggali keterangan lebih lanjut.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with stroke by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness. There may be a local term for stroke. This is a condition when a person suddenly loses consciousness and/or experiences paralysis on one side of the body. If there is a local term for stroke, make sure that term is listed in the translated questionnaire, and use that local term to probe for further details.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). Also omits `'pernah'` ('ever') in sentence 1. (BT note: MISSING LIFETIME SCOPE in reminder: 'selama penyakit terakhir' omits 'atau sebelumnya' ('or earlier').)

### M91. `question / Id10141 / hint`
- **Item:** `question / Id10141 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other medical professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M92. `question / Id10141 / label`
- **Item:** `question / Id10141 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10141) Was there any diagnosis by a health professional of stroke?`
- **Previous Text:** `(Id10141) Apakah ada diagnosis stroke oleh tenaga kesehatan profesional?`
- **Blind Back-Translation (Before):** `(Id10141) Was there a diagnosis of stroke by a health professional?`
- **Corrected Text:** `(Id10141) Apakah orang yang meninggal pernah didiagnosis menderita stroke oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10141) Was the deceased person ever diagnosed with stroke by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent and 'pernah' (ever).) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M93. `question / Id10142 / guidance_hint`
- **Item:** `question / Id10142 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have sickle cell disease by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for sickle disease. This is a condition where the person has thinning of blood and becomes ill repeatedly and diagnosed by examining the blood. If there is a local term, ensure that it is mentioned in the translated questionnaire and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita penyakit sel sabit (sickle cell disease) oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhir. Mungkin ada istilah lokal untuk penyakit sel sabit. Ini adalah kondisi saat seseorang mengalami kurang darah dan berulang kali jatuh sakit serta didiagnosis melalui pemeriksaan darah. Jika ada istilah lokal, pastikan istilah tersebut tercantum dalam kuesioner terjemahan dan gunakan istilah lokal tersebut untuk menggali keterangan lebih lanjut.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed as suffering from sickle cell disease (sickle cell disease) by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other medical professional during the final illness. There may be a local term for sickle cell disease. This is a condition when someone experiences low blood (anemia) and repeatedly falls ill and is diagnosed via blood tests. If there is a local term, make sure that term is included in the translated questionnaire and use that local term to probe for further details.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita penyakit sel sabit oleh dokter atau tenaga kesehatan lainnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya. Mungkin ada istilah lokal untuk penyakit sel sabit. Ini adalah kondisi saat seseorang mengalami kurang darah dan berulang kali jatuh sakit serta didiagnosis melalui pemeriksaan darah. Jika ada istilah lokal, pastikan istilah tersebut tercantum dalam kuesioner terjemahan dan gunakan istilah lokal tersebut untuk menggali keterangan lebih lanjut.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with sickle cell disease by a doctor or other health worker. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness. There may be a local term for sickle cell disease. This is a condition when a person experiences anemia (lack of blood) and repeatedly falls ill and is diagnosed through a blood test. If there is a local term, make sure that term is listed in the translated questionnaire and use that local term to probe for further details.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). Retains redundant English parenthetical `'(sickle cell disease)'` after `'penyakit sel sabit'`. (BT note: MISSING LIFETIME SCOPE in reminder ('selama penyakit terakhir' omits 'or earlier'); includes parenthetical English '(sickle cell disease)'.)

### M94. `question / Id10142 / hint`
- **Item:** `question / Id10142 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other medical professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M95. `question / Id10142 / label`
- **Item:** `question / Id10142 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10142) Was there any diagnosis by a health professional of sickle cell disease?`
- **Previous Text:** `(Id10142) Apakah ada diagnosis penyakit sel sabit oleh tenaga kesehatan profesional?`
- **Blind Back-Translation (Before):** `(Id10142) Was there a diagnosis of sickle cell disease by a health professional?`
- **Corrected Text:** `(Id10142) Apakah orang yang meninggal pernah didiagnosis menderita penyakit sel sabit oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10142) Was the deceased person ever diagnosed with sickle cell disease by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent and 'pernah' (ever).) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M96. `question / Id10143 / guidance_hint`
- **Item:** `question / Id10143 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have kidney disease by a physician or any other health worker recently or during the final illness. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for kidney disease. If there is one, ensure that it is mentioned in the translated questionnaire and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal didiagnosis menderita penyakit ginjal oleh dokter atau tenaga kesehatan lainnya baru-baru ini atau selama penyakit terakhir. Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhir. Mungkin ada istilah lokal untuk penyakit ginjal. Jika ada, pastikan istilah tersebut tercantum dalam kuesioner terjemahan dan gunakan istilah lokal tersebut untuk menggali keterangan lebih lanjut.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was diagnosed as suffering from kidney disease by a doctor or other health worker recently or during the final illness. Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other medical professional during the final illness. There may be a local term for kidney disease. If there is, make sure that term is included in the translated questionnaire and use that local term to probe for further details.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita penyakit ginjal oleh dokter atau tenaga kesehatan lainnya selama penyakit terakhir atau sebelumnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya. Mungkin ada istilah lokal untuk penyakit ginjal. Jika ada, pastikan istilah tersebut tercantum dalam kuesioner terjemahan dan gunakan istilah lokal tersebut untuk menggali keterangan lebih lanjut.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with kidney disease by a doctor or other health worker during the final or previous illness. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness. There may be a local term for kidney disease. If there is, make sure that term is listed in the translated questionnaire and use that local term to probe for further details.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). Also omits `'pernah'` ('ever') in sentence 1. Also restricts sentence 1 to `'baru-baru ini atau selama penyakit terakhir'` ('recently or during the final illness'). (BT note: MISSING LIFETIME SCOPE in both sentence 1 ('baru-baru ini atau selama penyakit terakhir') and sentence 2 ('selama penyakit terakhir') — excludes earlier lifetime kidney diagnosis.)

### M97. `question / Id10143 / hint`
- **Item:** `question / Id10143 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang ditentukan oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis determined by a doctor, health worker, or other medical professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M98. `question / Id10143 / label`
- **Item:** `question / Id10143 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10143) Was there any diagnosis by a health professional of kidney disease?`
- **Previous Text:** `(Id10143) Apakah ada diagnosis penyakit ginjal oleh tenaga kesehatan profesional?`
- **Blind Back-Translation (Before):** `(Id10143) Was there a diagnosis of kidney disease by a health professional?`
- **Corrected Text:** `(Id10143) Apakah orang yang meninggal pernah didiagnosis menderita penyakit ginjal oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10143) Was the deceased person ever diagnosed with kidney disease by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent and 'pernah' (ever).)

### M99. `question / Id10144 / guidance_hint`
- **Item:** `question / Id10144 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have liver disease by a physician or any other health worker recently or during the final illness. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for liver disease. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal didiagnosis menderita penyakit hati (liver) oleh dokter atau tenaga kesehatan lainnya baru-baru ini atau selama penyakit terakhirnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhir. Mungkin ada istilah lokal untuk penyakit hati (liver). Jika ada, pastikan istilah tersebut disebutkan dalam kuesioner yang diterjemahkan, dan gunakan istilah lokal tersebut untuk menggali informasi.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was diagnosed as suffering from liver disease (penyakit hati / liver) by a doctor or other health worker recently or during their final illness. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other medical professional during the final illness. There may be a local term for liver disease. If there is, make sure that term is mentioned in the translated questionnaire, and use that local term to probe for information.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita penyakit hati (liver) oleh dokter atau tenaga kesehatan lainnya selama penyakit terakhir atau sebelumnya. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya. Mungkin ada istilah lokal untuk penyakit hati (liver). Jika ada, pastikan istilah tersebut disebutkan dalam kuesioner yang diterjemahkan, dan gunakan istilah lokal tersebut untuk menggali informasi.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with liver disease by a doctor or other health worker during the final or previous illness. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness. There may be a local term for liver disease. If there is, make sure that term is mentioned in the translated questionnaire, and use that local term to probe for information.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). Also omits `'pernah'` ('ever') in sentence 1. Also restricts sentence 1 to `'baru-baru ini atau selama penyakit terakhir'` ('recently or during the final illness'). (BT note: MISSING LIFETIME SCOPE in both sentence 1 ('baru-baru ini atau selama penyakit terakhirnya') and sentence 2 ('selama penyakit terakhir') — excludes earlier lifetime liver diagnosis.)

### M100. `question / Id10144 / hint`
- **Item:** `question / Id10144 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhir.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other medical professional during the final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final or previous illness.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhir' ONLY, missing 'or earlier'.)

### M101. `question / Id10144 / label`
- **Item:** `question / Id10144 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10144) Was there any diagnosis by a health professional of liver disease?`
- **Previous Text:** `(Id10144) Apakah ada diagnosis penyakit hati (liver) oleh tenaga medis profesional?`
- **Blind Back-Translation (Before):** `(Id10144) Was there a diagnosis of liver disease (liver) by a medical professional?`
- **Corrected Text:** `(Id10144) Apakah orang yang meninggal pernah didiagnosis menderita penyakit hati (liver) oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10144) Was the deceased person ever diagnosed with liver disease by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent and 'pernah' (ever); uses 'tenaga medis profesional' instead of 'tenaga kesehatan profesional'.)

### M102. `question / Id10148_b / constraint_message`
- **Item:** `question / Id10148_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyatakan waktu dalam bulan.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|constraint_message, 8 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam b...`).

### M103. `question / Id10148_c / constraint_message`
- **Item:** `question / Id10148_c / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `Kemungkinan jawaban di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, pastikan kembali jawaban tersebut lalu masukkan 60.`
- **Blind Back-Translation (Before):** `Likely answer is below 60 months. If the answer is more than 60 months, re-confirm that answer then enter 60.`
- **Corrected Text:** `Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, konfirmasikan kembali jawaban tersebut lalu masukkan 60.`
- **Verified Back-Translation (After):** `The answer is likely under 60 months. If the answer is more than 60 months, re-confirm that answer and then enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to single canonical Indonesian phrasing (`Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, konfirm...`).

### M104. `question / Id10148_units / hint`
- **Item:** `question / Id10148_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the fever last less than 1 week (interviewer to enter 6 days); less than two weeks (interviewer to enter 13 days); or more than 2 weeks( interviewer to enter 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `Jika responden tidak dapat menjawab, beri arahan: Apakah demam berlangsung kurang dari 1 minggu (pewawancara memasukkan 6 hari); kurang dari dua minggu (pewawancara memasukkan 13 hari); atau lebih dari 2 minggu (pewawancara memasukkan 15 hari)? Masukkan 1 satuan saja: 0-30 hari atau 1-60 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, give guidance: Did the fever last less than 1 week (interviewer enters 6 days); less than two weeks (interviewer enters 13 days); or more than 2 weeks (interviewer enters 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah demam berlangsung kurang dari 1 minggu (pewawancara memasukkan 6 hari); kurang dari dua minggu (pewawancara memasukkan 13 hari); atau setidaknya 2 minggu (pewawancara memasukkan 15 hari)? Masukkan 1 satuan saja: 0-30 hari atau 1-60 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the fever last less than 1 week (interviewer enters 6 days); less than two weeks (interviewer enters 13 days); or at least 2 weeks (interviewer enters 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap + outer-frame drift: contrasts `'kurang dari dua minggu'` (<2 weeks) vs `'lebih dari 2 minggu'` (>2 weeks), leaving exact 2 weeks excluded; change to `'2 minggu atau lebih'` / `'setidaknya 2 minggu'`, and standardize `'tanyakan:'`. (BT note: Says 'kurang dari dua minggu' (<2w) vs 'lebih dari 2 minggu' (>2w), omitting exact 2 weeks.)

### M105. `question / Id10154_a / constraint_message`
- **Item:** `question / Id10154_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyatakan waktu dalam bulan.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|constraint_message, 8 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam b...`).

### M106. `question / Id10154_b / constraint_message`
- **Item:** `question / Id10154_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, konfirmasikan jawabannya dan masukkan 60.`
- **Blind Back-Translation (Before):** `Answer is likely below 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Corrected Text:** `Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, konfirmasikan kembali jawaban tersebut lalu masukkan 60.`
- **Verified Back-Translation (After):** `The answer is likely under 60 months. If the answer is more than 60 months, re-confirm that answer and then enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to single canonical Indonesian phrasing (`Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, konfirm...`).

### M107. `question / Id10158 / guidance_hint`
- **Item:** `question / Id10158 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">In some instances, the child may make a loud whooping sound while breathing in before a bout of coughing. This is a characteristic sound which may be recalled by the respondent, particularly when the cough was termed to be severe.</span>`
- **Previous Text:** `<span style="color:blue">Dalam beberapa kasus, anak mungkin mengeluarkan suara melengking keras (whooping) saat menarik napas sebelum serangan batuk. Ini adalah suara khas yang mungkin diingat oleh responden, terutama bila batuknya dinyatakan parah.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In some cases, the child may emit a loud high-pitched sound (whooping) when inhaling before a coughing bout. This is a distinctive sound that may be remembered by the respondent, especially when the cough was stated to be severe.</span>`
- **Corrected Text:** `<span style="color:blue">Dalam beberapa kasus, anak mungkin mengeluarkan suara melengking keras (seperti batuk rejan) saat menarik napas sebelum serangan batuk. Ini adalah suara khas yang mungkin diingat oleh responden, terutama bila batuknya dinyatakan parah.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In some cases, a child may make a loud shrill/whooping sound (like whooping cough) when inhaling before a coughing attack. This is a distinctive sound that the respondent may remember, especially when the cough is stated to be severe.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English parenthetical `'(whooping)'`. (BT note: Contains parenthetical English '(whooping)'.)

### M108. `question / Id10158 / label`
- **Item:** `question / Id10158 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10158) Did (s)he make a whooping sound when coughing?`
- **Previous Text:** `(Id10158) Apakah dia mengeluarkan suara melengking (whooping) saat batuk?`
- **Blind Back-Translation (Before):** `(Id10158) Did he/she make a high-pitched sound (whooping) when coughing?`
- **Corrected Text:** `(Id10158) Apakah dia mengeluarkan suara melengking (seperti batuk rejan) saat batuk?`
- **Verified Back-Translation (After):** `(Id10158) Did he/she make a shrill/whooping sound (like whooping cough) when coughing?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English parenthetical `'(whooping)'`; use natural Indonesian `'suara melengking keras (seperti batuk rejan)'`. (BT note: Retains parenthetical English '(whooping)'.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M109. `question / Id10161 / label`
- **Item:** `question / Id10161 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10161) Calculated number of Days with illness`
- **Previous Text:** `(Id10161) Perhitungan jumlah hari menderita penyakit`
- **Blind Back-Translation (Before):** `(Id10161) Calculation of number of days suffering from the illness`
- **Corrected Text:** `(Id10161) Perhitungan jumlah hari mengalami kesulitan bernapas atau sesak napas`
- **Verified Back-Translation (After):** `(Id10161) Calculation of the number of days experiencing difficulty breathing or shortness of breath`
- **Clinical / Verbal Autopsy Rationale:** Wrong clinical symptom on calculated field: `'Perhitungan jumlah hari menderita penyakit'` ('days suffering from the illness') omits difficulty breathing/breathlessness (`'Perhitungan jumlah hari mengalami kesulitan bernapas atau sesak napas'`). (BT note: Says 'penyakit' (illness) rather than difficulty breathing.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M110. `question / Id10161_0 / constraint_message`
- **Item:** `question / Id10161_0 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `Masukkan nilai yang kurang dari usia bayi baru lahir dalam hitungan hari saat kematian.`
- **Blind Back-Translation (Before):** `Enter a value that is less than the newborn baby's age in days at death.`
- **Corrected Text:** `Harap masukkan nilai yang kurang dari usia bayi baru lahir dalam hitungan hari saat kematian.`
- **Verified Back-Translation (After):** `Please enter a value that is less than the newborn baby's age in days at death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 5 variants): standardize to single canonical Indonesian phrasing (`Harap masukkan nilai yang kurang dari usia bayi baru lahir dalam hitungan hari s...`).

### M111. `question / Id10161_1 / constraint_message`
- **Item:** `question / Id10161_1 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in another unit.`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam satuan lain.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in another unit.`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan kurun waktu dalam satuan lain.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time period in another unit.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|constraint_message, 2 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan kurun waktu d...`).

### M112. `question / Id10166 / guidance_hint`
- **Item:** `question / Id10166 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Fast breathing usually accompanies fever, and is one of the signs of pneumonia in neonates and children. This is a subtle sign, and may not be noticed to be independent of breathlessness or noisy breathing. This is usually a subjective observation of the respondent, so record the response as told, without further probing. Neonates and children if the response is "NO/DK/Ref", skip to Id10172. For ADULTS ONLY - if "NO/DK/Ref" skips to Id10173_a</span>`
- **Previous Text:** `<span style="color:blue">Napas cepat biasanya menyertai demam, dan merupakan salah satu tanda radang paru (pneumonia) pada bayi baru lahir dan anak-anak. Ini adalah tanda yang samar, dan mungkin tidak disadari terpisah dari sesak napas atau pernapasan berbunyi. Hal ini biasanya merupakan pengamatan subjektif dari responden, jadi catat jawaban sebagaimana disampaikan, tanpa mendesak lebih lanjut. Bayi baru lahir dan anak-anak jika jawabannya "TIDAK/TT/Menolak", lewati ke Id10172. KHUSUS DEWASA - jika "TIDAK/TT/Menolak", lewati ke Id10173_a</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Fast breathing usually accompanies fever, and is one sign of lung inflammation (pneumonia) in newborn infants and children. This is a subtle sign, and may not be noticed separately from shortness of breath or noisy breathing. This is usually a subjective observation of the respondent, so record the answer as conveyed, without pressing further. Newborn infants and children if the answer is "NO/DK [TT]/Refused", skip to Id10172. ADULTS ONLY - if "NO/DK [TT]/Refused", skip to Id10173_a</span>`
- **Corrected Text:** `<span style="color:blue">Napas cepat biasanya menyertai demam, dan merupakan salah satu tanda radang paru (pneumonia) pada bayi baru lahir dan anak-anak. Ini adalah tanda yang samar, dan mungkin tidak disadari terpisah dari sesak napas atau pernapasan berbunyi. Hal ini biasanya merupakan pengamatan subjektif dari responden, jadi catat jawaban sebagaimana disampaikan, tanpa mendesak lebih lanjut. Bayi baru lahir dan anak-anak jika jawabannya "TIDAK/Tidak tahu/Menolak menjawab", lewati ke Id10172. KHUSUS DEWASA - jika "TIDAK/Tidak tahu/Menolak menjawab", lewati ke Id10173_a</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Fast breathing usually accompanies fever, and is one of the signs of pneumonia in newborns and children. This is a subtle sign, and may not be noticed separately from shortness of breath or noisy breathing. This is usually a subjective observation from the respondent, so record the answer as reported, without probing further. Newborns and children if the answer is "NO/Don't know/Refuse to answer", skip to Id10172. ADULTS ONLY - if "NO/Don't know/Refuse to answer", skip to Id10173_a</span>`
- **Clinical / Verbal Autopsy Rationale:** Expand opaque DK/Ref shorthand TT/Menolak.

### M113. `question / Id10167_a / constraint_message`
- **Item:** `question / Id10167_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `Harap masukkan nilai yang kurang dari usia bayi baru lahir dalam hari saat meninggal.`
- **Blind Back-Translation (Before):** `Please enter a value that is less than the newborn baby's age in days at death.`
- **Corrected Text:** `Harap masukkan nilai yang kurang dari usia bayi baru lahir dalam hitungan hari saat kematian.`
- **Verified Back-Translation (After):** `Please enter a value that is less than the newborn's age in days at death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 5 variants): standardize to single canonical Indonesian phrasing (`Harap masukkan nilai yang kurang dari usia bayi baru lahir dalam hitungan hari s...`).

### M114. `question / Id10167_a / hint`
- **Item:** `question / Id10167_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `Jika kurang dari 1 hari atau 24 jam, masukkan 0 hari. Gunakan 1 minggu = 7 hari untuk menentukan jumlah hari. Untuk tidak tahu, masukkan "99." Untuk menolak, masukkan "88."`
- **Blind Back-Translation (Before):** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. For don't know, enter "99." For refusing, enter "88."`
- **Corrected Text:** `Jika kurang dari 1 hari atau 24 jam, masukkan 0 hari. Gunakan 1 minggu = 7 hari untuk menentukan jumlah hari. Untuk tidak tahu, masukkan "99." Untuk menolak menjawab, masukkan "88."`
- **Verified Back-Translation (After):** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. For don't know, enter "99." For refused to answer, enter "88."`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|hint, 2 variants): standardize to single canonical Indonesian phrasing (`Jika kurang dari 1 hari atau 24 jam, masukkan 0 hari. Gunakan 1 minggu = 7 hari ...`).

### M115. `question / Id10167_b / constraint_message`
- **Item:** `question / Id10167_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyatakan waktu dalam bulan.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|constraint_message, 8 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam b...`).

### M116. `question / Id10167_c / constraint_message`
- **Item:** `question / Id10167_c / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `Kemungkinan jawaban adalah di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, konfirmasikan jawaban tersebut dan masukkan 60.`
- **Blind Back-Translation (Before):** `Likely answer is below 60 months. If the answer is more than 60 months, confirm that answer and enter 60.`
- **Corrected Text:** `Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, konfirmasikan kembali jawaban tersebut lalu masukkan 60.`
- **Verified Back-Translation (After):** `The answer is likely under 60 months. If the answer is more than 60 months, confirm that answer again and then enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to single canonical Indonesian phrasing (`Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, konfirm...`).

### M117. `question / Id10167_units / guidance_hint`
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
<span style="color:blue">Biasanya durasi pernapasan cepat pada kasus radang paru (pneumonia) akan serupa dengan durasi penyakit terakhir. Jika responden melaporkan durasi pernapasan cepat kuesioner AV WHO 2022 untuk kematian anak usia di bawah 4 minggu hingga 11 tahun yang lebih lama daripada penyakit terakhir, jelaskan bahwa Anda menanyakan tentang pernapasan cepat selama penyakit terakhir. Pilih satuan yang paling sesuai dengan jawaban – hari atau bulan. Jawaban yang valid adalah antara 0–30 hari atau 1–60 bulan. Untuk kurang dari 1 hari atau 24 jam, masukkan “0” hari. Gunakan 1 minggu = 7 hari. Jawaban yang mungkin adalah kurang dari 60 bulan. Jika jawaban yang diberikan lebih dari 60 bulan, konfirmasikan jawaban tersebut, dan masukkan "60". Jika responden tidak dapat mengingat dengan tepat durasi pernapasan cepat tersebut, berikan petunjuk dan catat sesuai dengan apa yang relevan secara medis untuk dicatat. Jika pernapasan cepat berlangsung:</span>
<span style="color:blue">● kurang dari 2 minggu - pewawancara memasukkan 13 hari;</span>
<span style="color:blue">● setidaknya 2 minggu – pewawancara memasukkan 15 hari.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Usually the duration of fast breathing in cases of lung inflammation (pneumonia) will be similar to the duration of the final illness. If the respondent reports a duration of fast breathing [in the] 2022 WHO VA [AV] questionnaire for the death of a child aged UNDER 4 weeks to 11 years [usia di bawah 4 minggu hingga 11 tahun] that is longer than the final illness, explain that you are asking about fast breathing during the final illness. Select the unit most appropriate to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely answer is less than 60 months. If the given answer is more than 60 months, confirm that answer, and enter "60". If the respondent cannot recall the exact duration of that fast breathing, prompt and record according to what is medically relevant to record. If fast breathing lasted:</span>
<span style="color:blue">● less than 2 weeks - interviewer enters 13 days;</span>
<span style="color:blue">● at least 2 weeks – interviewer enters 15 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Biasanya durasi pernapasan cepat pada kasus radang paru (pneumonia) akan serupa dengan durasi penyakit terakhir. Jika responden melaporkan durasi pernapasan cepat yang lebih lama daripada penyakit terakhir (pada kuesioner VA WHO 2022 untuk kematian anak usia 4 minggu hingga 11 tahun), jelaskan bahwa Anda menanyakan tentang pernapasan cepat selama penyakit terakhir. Pilih satuan yang paling sesuai dengan jawaban – hari atau bulan. Jawaban yang valid adalah antara 0–30 hari atau 1–60 bulan. Untuk kurang dari 1 hari atau 24 jam, masukkan “0” hari. Gunakan 1 minggu = 7 hari. Jawaban yang mungkin adalah kurang dari 60 bulan. Jika jawaban yang diberikan lebih dari 60 bulan, konfirmasikan jawaban tersebut, dan masukkan "60". Jika responden tidak dapat mengingat dengan tepat durasi pernapasan cepat tersebut, berikan petunjuk dan catat sesuai dengan apa yang relevan secara medis untuk dicatat. Jika pernapasan cepat berlangsung:</span>
<span style="color:blue">● kurang dari 2 minggu - pewawancara memasukkan 13 hari;</span>
<span style="color:blue">● setidaknya 2 minggu – pewawancara memasukkan 15 hari.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Usually the duration of fast breathing in pneumonia cases will be similar to the duration of the final illness. If the respondent reports a duration of fast breathing that is longer than the final illness (in the 2022 WHO VA questionnaire for child deaths aged 4 weeks to 11 years), clarify that you are asking about fast breathing during the final illness. Select the unit that best fits the answer – days or months. Valid answers are between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. Possible answers are less than 60 months. If the answer given is more than 60 months, confirm that answer, and enter "60". If the respondent cannot recall the exact duration of the fast breathing, prompt and record according to what is medically relevant to record. If the fast breathing lasted:</span>
<span style="color:blue">● less than 2 weeks - interviewer enters 13 days;</span>
<span style="color:blue">● at least 2 weeks – interviewer enters 15 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Double defect: (1) garbled PDF header artifact spliced mid-sentence (`'durasi pernapasan cepat kuesioner AV WHO 2022 untuk kematian anak...'`); (2) wrong child lower bound `'usia di bawah 4 minggu hingga 11 tahun'` ('under 4 weeks') instead of `'usia 4 minggu hingga 11 tahun'`. Fix AV WHO 2022 typo -> VA WHO 2022. (BT note: AGE BOUNDARY + GARBLED INSERTION: 'durasi pernapasan cepat kuesioner AV WHO 2022 untuk kematian anak usia di bawah 4 minggu hingga 11 tahun' has an ungrammatical PDF header artifact spliced mid-sentence AND says 'under 4 weeks to 11 years' (di bawah 4 minggu) instead of child age group '4 weeks to 11 years'!)

### M118. `question / Id10167_units / hint`
- **Item:** `question / Id10167_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the difficulty breathing last for less than 2 weeks (interviewer to enter 13 days), or for at least 2 weeks (interviewer to enter 15 days)?`
- **Previous Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah kesulitan bernapas berlangsung kurang dari 2 minggu (pewawancara memasukkan 13 hari), atau setidaknya 2 minggu (pewawancara memasukkan 15 hari)?`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask: Did breathing difficulty last less than 2 weeks (interviewer enters 13 days), or at least 2 weeks (interviewer enters 15 days)?`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah napas cepat berlangsung kurang dari 2 minggu (pewawancara memasukkan 13 hari), atau setidaknya 2 minggu (pewawancara memasukkan 15 hari)?`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the fast breathing last less than 2 weeks (interviewer enters 13 days), or at least 2 weeks (interviewer enters 15 days)?`
- **Clinical / Verbal Autopsy Rationale:** Wrong clinical symptom in fallback prompt: asks `'Apakah kesulitan bernapas berlangsung...'` ('difficulty breathing') instead of fast breathing (`'Apakah napas cepat berlangsung...'`). (BT note: Says 'kesulitan bernapas' (breathing difficulty) instead of fast breathing (pernapasan cepat).)

### M119. `question / Id10173_nc / constraint_message`
- **Item:** `question / Id10173_nc / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select "Don't know" or "refuse" or "no" together with other options. Please go back and correct the selection.`
- **Previous Text:** `Pilihan "Tidak tahu", "Menolak", atau "Tidak" tidak dapat dipilih bersamaan dengan pilihan lainnya. Silakan kembali dan perbaiki pilihan Anda.`
- **Blind Back-Translation (Before):** `The choice "Don't know", "Refuse", or "No" cannot be selected together with other choices. Please go back and correct your choices.`
- **Corrected Text:** `Pilihan "Tidak tahu", "Menolak menjawab", atau "Tidak satu pun di atas" tidak dapat dipilih bersamaan dengan pilihan lainnya. Silakan kembali dan perbaiki pilihan tersebut.`
- **Verified Back-Translation (After):** `The options "Don't know", "Refused to answer", or "None of the above" cannot be selected together with other options. Please go back and correct those selections.`
- **Clinical / Verbal Autopsy Rationale:** Quoted choice mismatch: quotes `'"Tidak tahu", "Menolak", atau "Tidak"'` instead of exact `select_501` labels (`'"Tidak tahu"'`, `'"Menolak menjawab"'`, `'"Tidak satu pun di atas"'`).

### M120. `question / Id10175 / guidance_hint`
- **Item:** `question / Id10175 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Severity of chest pain can be judged from descriptions of extreme heaviness or tightness in central chest completely overwhelming all the individual’s functions and activities, with sweating and possibly collapse. Less severe chest pain is associated with breath movements or local tenderness on chest wall, and is often non-cardiac chest pain. This is usually tolerated, and brought to the attention of caregivers over time; in contrast to cardiac chest pain which is severe and dramatic in its effects.</span>`
- **Previous Text:** `<span style="color:blue">Tingkat keparahan nyeri (sakit) dada dapat dinilai dari gambaran rasa sangat berat atau tertekan di bagian tengah dada yang benar-benar mengganggu seluruh fungsi dan aktivitas seseorang, disertai keringat dingin dan kemungkinan pingsan. Nyeri (sakit) dada yang tidak terlalu parah berhubungan dengan gerakan napas atau nyeri tekan pada dinding dada, dan sering kali merupakan nyeri (sakit) dada bukan terkait jantung. Kondisi ini biasanya masih dapat ditahan dan baru diberitahukan kepada pengasuh/keluarga seiring berjalannya waktu; berbeda dengan nyeri (sakit) dada terkait jantung yang parah dan dampaknya sangat drastis.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The severity of chest pain can be judged from descriptions of extreme heaviness or tightness/pressure in the center of the chest that completely disrupts all functions and activities of a person, accompanied by cold sweat and possible fainting/collapse. Less severe chest pain is associated with breathing movements or tenderness on the chest wall, and is often non-heart-related chest pain. This condition is usually bearable and only brought to the attention of caregivers/family over time; unlike heart-related chest pain which is severe and drastic in impact.</span>`
- **Corrected Text:** `<span style="color:blue">Tingkat keparahan nyeri (sakit) dada dapat dinilai dari gambaran rasa sangat berat atau tertekan di bagian tengah dada yang benar-benar mengganggu seluruh fungsi dan aktivitas seseorang, disertai keringat dingin dan kemungkinan kolaps (tidak sadarkan diri). Nyeri (sakit) dada yang tidak terlalu parah berhubungan dengan gerakan napas atau nyeri tekan pada dinding dada, dan sering kali merupakan nyeri (sakit) dada bukan terkait jantung. Kondisi ini biasanya masih dapat ditahan dan baru diberitahukan kepada pengasuh/keluarga seiring berjalannya waktu; berbeda dengan nyeri (sakit) dada terkait jantung yang parah dan dampaknya sangat drastis.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The severity level of chest pain (ache) can be assessed from a description of a very heavy or pressed feeling in the center of the chest that completely disrupts all of a person's functions and activities, accompanied by cold sweats and possibly collapse (unconsciousness). Less severe chest pain (ache) is related to breathing movements or tenderness on the chest wall, and is often non-cardiac chest pain (ache). This condition can usually still be endured and is only reported to caregivers/family over time; unlike cardiac-related chest pain (ache) which is severe and has a very drastic impact.</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`).

### M121. `question / Id10176 / guidance_hint`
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
<span style="color:blue">Nyeri (sakit) dada yang berhubungan dengan penyakit jantung biasanya muncul mendadak dan berlangsung singkat. Hal ini sering terjadi dalam 24 jam sebelum kematian. Namun, mungkin pernah ada episode nyeri (sakit) dada mendadak sebelumnya, atau nyeri (sakit) dada menahun dalam pengobatan, yang mungkin muncul saat beraktivitas fisik. Jika terjadi beberapa episode, catat durasi sejak episode nyeri (sakit) dada parah yang terakhir sebelum kematian. Di sisi lain, nyeri (sakit) yang berhubungan dengan penyakit dada seperti radang paru (pneumonia) bisa berlangsung selama beberapa hari, berhubungan dengan pernapasan, dan tidak terlalu parah. Catat jawaban dalam jumlah hari; jika kurang dari 1 hari atau 24 jam, masukkan 0 hari. Gunakan 1 minggu = 7 hari untuk menentukan jumlah hari. Jika responden tidak dapat mengingat persis durasi nyeri (sakit) dada tersebut, beri arahan dan catat sesuai hal yang relevan secara medis untuk dicatat. Jika nyeri (sakit) dada berlangsung: </span>
<span style="color:blue">● kurang dari 3 hari sebelum kematian - pewawancara memasukkan 2 hari; </span>
<span style="color:blue">● setidaknya lebih dari 3 hari sebelum kematian – pewawancara memasukkan 4 hari. </span>
<span style="color:blue">Untuk tidak tahu, masukkan "99". Untuk menolak, masukkan "88". Jawaban yang sah adalah antara 0 dan 99. Jika jawabannya kebetulan 88 hari, masukkan "87" agar jawaban tidak secara otomatis dikodekan sebagai menolak menjawab.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Chest pain related to heart disease usually appears suddenly and lasts briefly. This often occurs within 24 hours prior to death. However, there may have been previous episodes of sudden chest pain, or chronic chest pain under medication, which may emerge during physical activity. If multiple episodes occurred, record the duration since the last episode of severe chest pain prior to death. On the other hand, pain related to chest diseases such as lung inflammation (pneumonia) can last for several days, is related to breathing, and is not as severe. Record the answer in number of days; if less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. If the respondent cannot recall the exact duration of that chest pain, prompt and record according to what is medically relevant to record. If chest pain lasted/occurred: </span>
<span style="color:blue">● less than 3 days before death - interviewer enters 2 days; </span>
<span style="color:blue">● at least MORE than 3 days [setidaknya lebih dari 3 hari] before death – interviewer enters 4 days. </span>
<span style="color:blue">For don't know, enter "99". For refused, enter "88". A valid answer is between 0 and 99. If the answer happens to be 88 days, enter "87" so the answer is not automatically coded as refused to answer.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Nyeri (sakit) dada yang berhubungan dengan penyakit jantung biasanya muncul mendadak dan berlangsung singkat. Hal ini sering terjadi dalam 24 jam sebelum kematian. Namun, mungkin pernah ada episode nyeri (sakit) dada mendadak sebelumnya, atau nyeri (sakit) dada menahun dalam pengobatan, yang mungkin muncul saat beraktivitas fisik. Jika terjadi beberapa episode, catat durasi sejak episode nyeri (sakit) dada parah yang terakhir sebelum kematian. Di sisi lain, nyeri (sakit) yang berhubungan dengan penyakit dada seperti radang paru (pneumonia) bisa berlangsung selama beberapa hari, berhubungan dengan pernapasan, dan tidak terlalu parah. Catat jawaban dalam jumlah hari; jika kurang dari 1 hari atau 24 jam, masukkan 0 hari. Gunakan 1 minggu = 7 hari untuk menentukan jumlah hari. Jika responden tidak dapat mengingat persis durasi nyeri (sakit) dada tersebut, beri arahan dan catat sesuai hal yang relevan secara medis untuk dicatat. Jika nyeri (sakit) dada berlangsung: </span>
<span style="color:blue">● kurang dari 3 hari sebelum kematian - pewawancara memasukkan 2 hari; </span>
<span style="color:blue">● setidaknya 3 hari sebelum kematian – pewawancara memasukkan 4 hari. </span>
<span style="color:blue">Untuk tidak tahu, masukkan "99". Untuk menolak, masukkan "88". Jawaban yang sah adalah antara 0 dan 99. Jika jawabannya kebetulan 88 hari, masukkan "87" agar jawaban tidak secara otomatis dikodekan sebagai menolak menjawab.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Chest pain (ache) related to heart disease usually appears suddenly and lasts briefly. This often occurs within 24 hours before death. However, there may have been previous episodes of sudden chest pain (ache), or chronic chest pain (ache) under treatment, which might appear during physical activity. If multiple episodes occurred, record the duration since the last severe chest pain (ache) episode before death. On the other hand, pain (ache) related to chest illnesses such as lung inflammation (pneumonia) can last for several days, is related to breathing, and is not very severe. Record the answer in number of days; if less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. If the respondent cannot remember the exact duration of that chest pain (ache), give guidance and record according to what is medically relevant to record. If the chest pain (ache) lasted: </span>
<span style="color:blue">● less than 3 days before death - interviewer enters 2 days; </span>
<span style="color:blue">● at least 3 days before death – interviewer enters 4 days. </span>
<span style="color:blue">For don't know, enter "99". For refused, enter "88". Valid answers are between 0 and 99. If the answer happens to be 88 days, enter "87" so that the answer is not automatically coded as refused to answer.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Contradictory duration threshold: `'setidaknya lebih dari 3 hari sebelum kematian'` ('at least MORE than 3 days') excludes exact day 3; fix to `'setidaknya 3 hari sebelum kematian'` (>=3 days). (BT note: THRESHOLD CONTRADICTION / BOUNDARY GAP: 'setidaknya lebih dari 3 hari' literally says 'at least MORE than 3 days' (contradictory phrasing excluding exact day 3, instead of 'setidaknya 3 hari' / 'at least 3 days').)

### M122. `question / Id10176 / hint`
- **Item:** `question / Id10176 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did s(h)e have chest paint for less than 3 days before death (interviewer to enter 2 days), or for at least more than 3 days before death (interviewer to enter 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `Jika responden tidak dapat menjawab, beri arahan: Apakah almarhum/ah mengalami nyeri (sakit) dada selama kurang dari 3 hari sebelum kematian (pewawancara memasukkan 2 hari), atau setidaknya lebih dari 3 hari sebelum kematian (pewawancara memasukkan 4 hari)? Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari. Untuk tidak tahu, masukkan "99." Untuk menolak, masukkan "88."`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, give guidance: Did the deceased experience chest pain (ache) for less than 3 days before death (interviewer enters 2 days), or at least more than 3 days before death (interviewer enters 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. For don't know, enter "99." For refusing, enter "88."`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah orang yang meninggal mengalami nyeri (sakit) dada selama kurang dari 3 hari sebelum kematian (pewawancara memasukkan 2 hari), atau setidaknya 3 hari sebelum kematian (pewawancara memasukkan 4 hari)? Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari. Untuk tidak tahu, masukkan "99." Untuk menolak, masukkan "88."`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the deceased person experience chest pain (ache) for less than 3 days before death (interviewer enters 2 days), or at least 3 days before death (interviewer enters 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. For don't know, enter "99." For refused, enter "88."`
- **Clinical / Verbal Autopsy Rationale:** Contradictory duration threshold: `'setidaknya lebih dari 3 hari sebelum kematian'` ('at least MORE than 3 days') excludes exact day 3; fix to `'setidaknya 3 hari sebelum kematian'` (>=3 days). Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`. (BT note: Literally 'setidaknya lebih dari 3 hari' = 'at least more than 3 days' (contradictory/excludes exact 3 days).)

### M123. `question / Id10176 / label`
- **Item:** `question / Id10176 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10176) How many days before death did (s)he have chest pain?`
- **Previous Text:** `(Id10176) Berapa hari sebelum kematian almarhum/ah mengalami nyeri (sakit) dada?`
- **Blind Back-Translation (Before):** `(Id10176) How many days before death did the deceased experience chest pain (ache)?`
- **Corrected Text:** `(Id10176) Berapa hari sebelum kematian orang yang meninggal mengalami nyeri (sakit) dada?`
- **Verified Back-Translation (After):** `(Id10176) How many days before death did the deceased person experience chest pain (ache)?`
- **Clinical / Verbal Autopsy Rationale:** Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`. (BT note: Uses abbreviated 'almarhum/ah'.)

### M124. `question / Id10178_unit / guidance_hint`
- **Item:** `question / Id10178_unit / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Sometimes, the bout of chest pain leads to unconsciousness and death, within a short period after the onset of chest pain. Acute chest pain of cardiac origin could last for 2–3 hours or so. Hence, the duration of chest pain is important for establishing the diagnosis. Select the best unit according to the response - hours or days. A valid response is between 1–23 hours, or days less than response for Id10176: How many days before death did (s)he have chest pain. Use 1 week = 7 days. Note that this question is not used by the automated analysis software, but it is important for physician review. If the respondent can’t recall exactly the duration of the chest pain, prompt and record according to what is medically relevant to capture. If the chest pain lasted for:</span>
<span style="color:blue">● 0-1 hour – enter 0 hours;</span>
<span style="color:blue">● 1-4 hours – enter 4 hours;</span>
<span style="color:blue">● 5-23 hours – enter 23 hours.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">Terkadang, serangan nyeri (sakit) dada menyebabkan kondisi tidak sadar (pingsan) dan kematian dalam waktu singkat setelah nyeri (sakit) dada mulai muncul. Nyeri (sakit) dada akut akibat masalah jantung dapat berlangsung sekitar 2–3 jam. Oleh karena itu, durasi nyeri (sakit) dada penting untuk menegakkan diagnosis. Pilih satuan yang paling sesuai dengan jawaban - jam atau hari. Jawaban yang valid adalah antara 1–23 jam, atau jumlah hari yang lebih kecil dari jawaban untuk Id10176: Berapa hari sebelum kematian almarhum/ah mengalami nyeri (sakit) dada. Gunakan 1 minggu = 7 hari. Perhatikan bahwa pertanyaan ini tidak digunakan oleh perangkat lunak analisis otomatis, tetapi penting untuk ditinjau oleh dokter. Jika responden tidak dapat mengingat dengan tepat durasi nyeri (sakit) dada, bantu arahkan dan catat sesuai dengan rincian medis yang relevan. Jika nyeri (sakit) dada berlangsung selama:</span>
<span style="color:blue">● 0-1 jam – masukkan 0 jam;</span>
<span style="color:blue">● 1-4 jam – masukkan 4 jam;</span>
<span style="color:blue">● 5-23 jam – masukkan 23 jam.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Sometimes, an attack of chest pain leads to unconsciousness (fainting) and death within a short time after chest pain begins to appear. Acute chest pain due to heart problems can last about 2–3 hours. Therefore, the duration of chest pain is important to establish a diagnosis. Select the unit most appropriate to the answer - hours or days. A valid answer is between 1–23 hours, or a number of days smaller than the answer for Id10176: How many days before death the deceased experienced chest pain. Use 1 week = 7 days. Note that this question is not used by automated analysis software, but is important for review by a physician. If the respondent cannot recall the exact duration of chest pain, prompt and record according to relevant medical details. If chest pain lasted for:</span>
<span style="color:blue">● 0-1 hours – enter 0 hours;</span>
<span style="color:blue">● 1-4 hours – enter 4 hours;</span>
<span style="color:blue">● 5-23 hours – enter 23 hours.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Terkadang, serangan nyeri (sakit) dada menyebabkan kondisi tidak sadarkan diri dan kematian dalam waktu singkat setelah nyeri (sakit) dada mulai muncul. Nyeri (sakit) dada akut akibat masalah jantung dapat berlangsung sekitar 2–3 jam. Oleh karena itu, durasi nyeri (sakit) dada penting untuk menegakkan diagnosis. Pilih satuan yang paling sesuai dengan jawaban - jam atau hari. Jawaban yang valid adalah antara 1–23 jam, atau jumlah hari yang lebih kecil dari jawaban untuk Id10176: Berapa hari sebelum kematian orang yang meninggal mengalami nyeri (sakit) dada. Gunakan 1 minggu = 7 hari. Perhatikan bahwa pertanyaan ini tidak digunakan oleh perangkat lunak analisis otomatis, tetapi penting untuk ditinjau oleh dokter. Jika responden tidak dapat mengingat dengan tepat durasi nyeri (sakit) dada, bantu arahkan dan catat sesuai dengan rincian medis yang relevan. Jika nyeri (sakit) dada berlangsung selama:</span>
<span style="color:blue">● 0-1 jam – masukkan 0 jam;</span>
<span style="color:blue">● 1-4 jam – masukkan 4 jam;</span>
<span style="color:blue">● 5-23 jam – masukkan 23 jam.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Sometimes, an attack of chest pain (ache) causes unconsciousness and death within a short time after the chest pain (ache) begins to appear. Acute chest pain (ache) due to heart problems can last about 2–3 hours. Therefore, the duration of chest pain (ache) is important to establish a diagnosis. Select the unit that best matches the answer - hours or days. Valid answers are between 1–23 hours, or a number of days smaller than the answer for Id10176: How many days before death did the deceased person experience chest pain (ache). Use 1 week = 7 days. Note that this question is not used by automatic analysis software, but is important for review by a physician. If the respondent cannot remember the exact duration of the chest pain (ache), help guide and record according to the relevant medical details. If the chest pain (ache) lasted for:</span>
<span style="color:blue">● 0-1 hours – enter 0 hours;</span>
<span style="color:blue">● 1-4 hours – enter 4 hours;</span>
<span style="color:blue">● 5-23 hours – enter 23 hours.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`. (BT note: Note: 'pingsan' added in parentheses for unconsciousness ('tidak sadar (pingsan)'); pingsan in Indonesian usually means temporary fainting/syncope rather than deep coma/unconsciousness.)

### M125. `question / Id10179_1 / constraint_message`
- **Item:** `question / Id10179_1 / constraint_message`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Response should be less than the response for ID10176.`
- **Previous Text:** `Jawaban harus lebih kecil dari jawaban untuk ID10176.`
- **Blind Back-Translation (Before):** `Answer must be smaller than the answer for ID10176.`
- **Corrected Text:** `Jawaban harus lebih kecil dari jawaban untuk Id10176.`
- **Verified Back-Translation (After):** `The answer must be smaller than the answer for Id10176.`
- **Clinical / Verbal Autopsy Rationale:** ID code casing mismatch: uses uppercase `'ID10176'` instead of exact ASCII `'Id10176'`. (BT note: Uppercase 'ID10176' instead of 'Id10176'.)

### M126. `question / Id10181 / label`
- **Item:** `question / Id10181 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10181)  Did (s)he have diarrhoea?`
- **Previous Text:** `(Id10181)  Apakah almarhum/ah mengalami diare?`
- **Blind Back-Translation (Before):** `(Id10181)  Did the deceased experience diarrhea?`
- **Corrected Text:** `(Id10181) Apakah orang yang meninggal mengalami diare?`
- **Verified Back-Translation (After):** `(Id10181) Did the deceased person have diarrhea?`
- **Clinical / Verbal Autopsy Rationale:** Double space after leading `(Id######)` code tag; normalize to a single space. Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`. (BT note: Double space after '(Id10181)'; uses abbreviated 'almarhum/ah'.)

### M127. `question / Id10182 / label`
- **Item:** `question / Id10182 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10182) For how many days did (s)he have diarrhoea?`
- **Previous Text:** `(Id10182) Selama berapa hari almarhum/ah mengalami diare?`
- **Blind Back-Translation (Before):** `(Id10182) For how many days did the deceased experience diarrhea?`
- **Corrected Text:** `(Id10182) Selama berapa hari orang yang meninggal mengalami diare?`
- **Verified Back-Translation (After):** `(Id10182) For how many days did the deceased person have diarrhea?`
- **Clinical / Verbal Autopsy Rationale:** Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`. (BT note: Uses abbreviated 'almarhum/ah'.)

### M128. `question / Id10182_a / constraint_message`
- **Item:** `question / Id10182_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyatakan waktu dalam bulan.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (17x question|constraint_message, 8 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam b...`).

### M129. `question / Id10182_a / label`
- **Item:** `question / Id10182_a / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10182_a) [Enter how long  (s)he have diarrhoea in days]:`
- **Previous Text:** `(Id10182_a) [Masukkan berapa lama almarhum/ah mengalami diare dalam hari]:`
- **Blind Back-Translation (Before):** `(Id10182_a) [Enter for how long the deceased experienced diarrhea in days]:`
- **Corrected Text:** `(Id10182_a) [Masukkan berapa lama orang yang meninggal mengalami diare dalam hari]:`
- **Verified Back-Translation (After):** `(Id10182_a) [Enter how long the deceased person had diarrhea in days]:`
- **Clinical / Verbal Autopsy Rationale:** Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`. (BT note: Uses abbreviated 'almarhum/ah'.)

### M130. `question / Id10183 / hint`
- **Item:** `question / Id10183 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `Jika tidak tahu, masukkan "99." Jika menolak menjawab, masukkan "88."`
- **Blind Back-Translation (Before):** `If don't know, enter "99." If refusing to answer, enter "88."`
- **Corrected Text:** `Untuk tidak tahu, masukkan "99." Untuk menolak menjawab, masukkan "88."`
- **Verified Back-Translation (After):** `For don't know, enter "99." For refused to answer, enter "88."`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|hint, 2 variants): standardize to single canonical Indonesian phrasing (`Untuk tidak tahu, masukkan "99." Untuk menolak menjawab, masukkan "88."`).

### M131. `question / Id10184_a / constraint_message`
- **Item:** `question / Id10184_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `Silakan masukkan nilai yang kurang dari usia neonatal (dalam hari) saat kematian.`
- **Blind Back-Translation (Before):** `Please enter a value that is less than the neonatal age (in days) at death.`
- **Corrected Text:** `Harap masukkan nilai yang kurang dari usia bayi baru lahir dalam hitungan hari saat kematian.`
- **Verified Back-Translation (After):** `Please enter a value that is less than the newborn's age in days at death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 5 variants): standardize to single canonical Indonesian phrasing (`Harap masukkan nilai yang kurang dari usia bayi baru lahir dalam hitungan hari s...`).

### M132. `question / Id10184_b / constraint_message`
- **Item:** `question / Id10184_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyatakan waktu dalam hitungan bulan.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 3 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyatakan waktu dalam bu...`).

### M133. `question / Id10184_c / constraint_message`
- **Item:** `question / Id10184_c / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, konfirmasikan kembali jawaban tersebut dan masukkan 60.`
- **Blind Back-Translation (Before):** `Answer is likely below 60 months. If the answer is more than 60 months, re-confirm that answer and enter 60.`
- **Corrected Text:** `Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, konfirmasikan kembali jawaban tersebut lalu masukkan 60.`
- **Verified Back-Translation (After):** `The answer is likely under 60 months. If the answer is more than 60 months, confirm that answer again and then enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to single canonical Indonesian phrasing (`Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, konfirm...`).

### M134. `question / Id10185 / guidance_hint`
- **Item:** `question / Id10185 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">A positive response to this question gives substantial basis for considering diarrhoea among the potential causes of death. However, in some instances, the deceased may have slipped into unconsciousness and not consumed food for some time before death, therefore the diarrhoea may have stopped before death. Then, the response to this question would need to be taken into consideration along with the responses to other questions in regard to formulating a diagnosis of diarrhoea as the cause of death.</span>`
- **Previous Text:** `<span style="color:blue">Jawaban positif untuk pertanyaan ini memberikan dasar yang kuat untuk mempertimbangkan diare sebagai salah satu kemungkinan penyebab kematian. Namun, dalam beberapa kasus, orang yang meninggal mungkin telah mengalami kondisi tidak sadar (pingsan) dan tidak mengonsumsi makanan selama beberapa waktu sebelum kematian, sehingga diare mungkin telah berhenti sebelum kematian. Oleh karena itu, jawaban untuk pertanyaan ini perlu dipertimbangkan bersama dengan jawaban atas pertanyaan lain dalam merumuskan diagnosis diare sebagai penyebab kematian.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">A positive answer to this question provides a strong basis for considering diarrhea as one of the possible causes of death. However, in some cases, the deceased person may have become unconscious (fainted [pingsan]) and not consumed food for some time prior to death, so diarrhea may have stopped prior to death. Therefore, the answer to this question needs to be considered together with answers to other questions in formulating a diagnosis of diarrhea as the cause of death.</span>`
- **Corrected Text:** `<span style="color:blue">Jawaban positif untuk pertanyaan ini memberikan dasar yang kuat untuk mempertimbangkan diare sebagai salah satu kemungkinan penyebab kematian. Namun, dalam beberapa kasus, orang yang meninggal mungkin telah mengalami kondisi tidak sadarkan diri dan tidak mengonsumsi makanan selama beberapa waktu sebelum kematian, sehingga diare mungkin telah berhenti sebelum kematian. Oleh karena itu, jawaban untuk pertanyaan ini perlu dipertimbangkan bersama dengan jawaban atas pertanyaan lain dalam merumuskan diagnosis diare sebagai penyebab kematian.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A positive answer to this question provides a strong basis for considering diarrhea as one of the possible causes of death. However, in some cases, the deceased person may have been unconscious and not consuming food for some time before death, so the diarrhea may have stopped before death. Therefore, the answer to this question needs to be considered together with the answers to other questions in formulating a diagnosis of diarrhea as the cause of death.</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`).

### M135. `question / Id10188 / guidance_hint`
- **Item:** `question / Id10188 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Vomiting is a well-recognised symptom common to abdominal disease, but can occur in other conditions such as meningitis, urinary tract infection or other systemic infections. Its association with other symptoms can assist with identification of the cause of death. Neonates: if "NO/DK/Ref", skip to Id10275. For ADULTS and CHILDREN ONLY - if "NO/DK/Ref", skip to Id10194 </span>`
- **Previous Text:** `<span style="color:blue">Muntah adalah gejala yang umum diketahui dari penyakit perut, tetapi dapat terjadi pada kondisi lain seperti meningitis (radang selaput otak), infeksi saluran kemih, atau infeksi sistemik lainnya. Hubungannya dengan gejala lain dapat membantu mengidentifikasi penyebab kematian. Bayi baru lahir (neonatus): jika "TIDAK/TT/Tolak", lewati ke Id10275. HANYA untuk DEWASA dan ANAK-ANAK - jika "TIDAK/TT/Tolak", lewati ke Id10194 </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Vomiting is a well-known symptom of stomach/abdominal disease, though it can occur in other conditions such as meningitis (inflammation of brain membranes), urinary tract infection, or other systemic infections. Its association with other symptoms can help identify the cause of death. Newborn infants (neonates): if "NO/DK [TT]/Refused [Tolak]", skip to Id10275. ONLY for ADULTS and CHILDREN - if "NO/DK [TT]/Refused [Tolak]", skip to Id10194 </span>`
- **Corrected Text:** `<span style="color:blue">Muntah adalah gejala yang umum diketahui dari penyakit perut, tetapi dapat terjadi pada kondisi lain seperti meningitis (radang selaput otak), infeksi saluran kemih, atau infeksi sistemik lainnya. Hubungannya dengan gejala lain dapat membantu mengidentifikasi penyebab kematian. Bayi baru lahir (neonatus): jika "TIDAK/Tidak tahu/Menolak menjawab", lewati ke Id10275. HANYA untuk DEWASA dan ANAK-ANAK - jika "TIDAK/Tidak tahu/Menolak menjawab", lewati ke Id10194 </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Vomiting is a commonly known symptom of abdominal/stomach illness, but can occur in other conditions such as meningitis (inflammation of the brain lining), urinary tract infection, or other systemic infections. Its association with other symptoms can help identify the cause of death. Newborns (neonates): if "NO/Don't know/Refuse to answer", skip to Id10275. ONLY for ADULTS and CHILDREN - if "NO/Don't know/Refuse to answer", skip to Id10194 </span>`
- **Clinical / Verbal Autopsy Rationale:** Expand opaque DK/Ref shorthand TT/Tolak.

### M136. `question / Id10188 / label`
- **Item:** `question / Id10188 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10188) Did (s)he vomit?`
- **Previous Text:** `(Id10188) Apakah almarhum(ah) muntah?`
- **Blind Back-Translation (Before):** `(Id10188) Did the deceased vomit?`
- **Corrected Text:** `(Id10188) Apakah orang yang meninggal muntah?`
- **Verified Back-Translation (After):** `(Id10188) Did the deceased person vomit?`
- **Clinical / Verbal Autopsy Rationale:** Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`. (BT note: Uses parenthetical 'almarhum(ah)' (awkward if read aloud).)

### M137. `question / Id10189 / guidance_hint`
- **Item:** `question / Id10189 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is asked to confirm whether the patient had an episode of vomiting specifically during the week preceding death. Although vomiting may not have been a prominent symptom of the illness that caused death, presence of an episode of vomiting in the preceding week could complicate or exacerbate the illness. </span>`
- **Previous Text:** `<span style="color:blue">Pertanyaan ini diajukan untuk memastikan apakah almarhum(ah) mengalami muntah khususnya selama seminggu menjelang kematian. Meskipun muntah mungkin bukan merupakan gejala utama dari penyakit yang menyebabkan kematian, adanya kejadian muntah pada minggu sebelumnya dapat mempersulit atau memperparah penyakit tersebut. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is asked to confirm whether the deceased experienced vomiting specifically during the week leading up to death. Although vomiting may not be a primary symptom of the illness that caused death, occurrence of vomiting in the preceding week could complicate or worsen that illness. </span>`
- **Corrected Text:** `<span style="color:blue">Pertanyaan ini diajukan untuk memastikan apakah orang yang meninggal mengalami muntah khususnya selama seminggu menjelang kematian. Meskipun muntah mungkin bukan merupakan gejala utama dari penyakit yang menyebabkan kematian, adanya kejadian muntah pada minggu sebelumnya dapat mempersulit atau memperparah penyakit tersebut. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is asked to ensure whether the deceased person experienced vomiting specifically during the week leading up to death. Although vomiting may not be the main symptom of the illness that caused death, the occurrence of vomiting in the preceding week could complicate or worsen the illness. </span>`
- **Clinical / Verbal Autopsy Rationale:** Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`.

### M138. `question / Id10189 / label`
- **Item:** `question / Id10189 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10189) Did (s)he vomit in the week preceding the death?`
- **Previous Text:** `(Id10189) Apakah almarhum(ah) muntah dalam kurun waktu seminggu menjelang kematiannya?`
- **Blind Back-Translation (Before):** `(Id10189) Did the deceased vomit within the week leading up to his/her death?`
- **Corrected Text:** `(Id10189) Apakah orang yang meninggal muntah dalam kurun waktu seminggu menjelang kematiannya?`
- **Verified Back-Translation (After):** `(Id10189) Did the deceased person vomit within a week leading up to their death?`
- **Clinical / Verbal Autopsy Rationale:** Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`.

### M139. `question / Id10189_1 / label`
- **Item:** `question / Id10189_1 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10189_1) Did s/he vomit every time s/he ate and/or drank?`
- **Previous Text:** `(Id10189_1) Apakah almarhum(ah) muntah setiap kali makan dan/atau minum?`
- **Blind Back-Translation (Before):** `(Id10189_1) Did the deceased vomit every time he/she ate and/or drank?`
- **Corrected Text:** `(Id10189_1) Apakah orang yang meninggal muntah setiap kali makan dan/atau minum?`
- **Verified Back-Translation (After):** `(Id10189_1) Did the deceased person vomit every time they ate and/or drank?`
- **Clinical / Verbal Autopsy Rationale:** Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`.

### M140. `question / Id10190_a / constraint_message`
- **Item:** `question / Id10190_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, mintalah responden untuk menyebutkan waktu dalam hitungan bulan.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 3 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyatakan waktu dalam bu...`).

### M141. `question / Id10190_a / label`
- **Item:** `question / Id10190_a / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10190_a) [Enter how long before death(s)he vomited in days]:`
- **Previous Text:** `(Id10190_a) [Masukkan berapa hari sebelum kematian almarhum(ah) muntah]:`
- **Blind Back-Translation (Before):** `(Id10190_a) [Enter how many days before death the deceased vomited]:`
- **Corrected Text:** `(Id10190_a) [Masukkan selama berapa hari sebelum kematian orang yang meninggal muntah]:`
- **Verified Back-Translation (After):** `(Id10190_a) [Enter for how many days before death the deceased person vomited]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch + `almarhum(ah)`: `Id10190_units` asks vomiting duration (`'Berapa lama ... muntah?'`), whereas this field omits `'selama'` and reads as onset before death (`'berapa hari/bulan sebelum kematian almarhum(ah) muntah'`). Align to duration before death (`'selama berapa hari/bulan sebelum kematian orang yang meninggal mengalami muntah'`). Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`. (BT note: Asks onset before death ('berapa hari sebelum kematian') whereas Id10190_units asks duration.)

### M142. `question / Id10190_b / constraint_message`
- **Item:** `question / Id10190_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `Jawaban kemungkinan kurang dari 60 bulan. Jika jawaban lebih dari 60 bulan, konfirmasikan jawaban tersebut dan masukkan 60.`
- **Blind Back-Translation (Before):** `Answer is likely less than 60 months. If the answer is more than 60 months, confirm that answer and enter 60.`
- **Corrected Text:** `Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, konfirmasikan kembali jawaban tersebut lalu masukkan 60.`
- **Verified Back-Translation (After):** `The answer is likely under 60 months. If the answer is more than 60 months, confirm that answer again and then enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (6x question|constraint_message, 6 variants): standardize to single canonical Indonesian phrasing (`Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60 bulan, konfirm...`).

### M143. `question / Id10190_b / label`
- **Item:** `question / Id10190_b / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10190_b) [Enter how long before death(s)he vomited in months]:`
- **Previous Text:** `(Id10190_b) [Masukkan berapa bulan sebelum kematian almarhum(ah) muntah]:`
- **Blind Back-Translation (Before):** `(Id10190_b) [Enter how many months before death the deceased vomited]:`
- **Corrected Text:** `(Id10190_b) [Masukkan selama berapa bulan sebelum kematian orang yang meninggal muntah]:`
- **Verified Back-Translation (After):** `(Id10190_b) [Enter for how many months before death the deceased person vomited]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch + `almarhum(ah)`: `Id10190_units` asks vomiting duration (`'Berapa lama ... muntah?'`), whereas this field omits `'selama'` and reads as onset before death (`'berapa hari/bulan sebelum kematian almarhum(ah) muntah'`). Align to duration before death (`'selama berapa hari/bulan sebelum kematian orang yang meninggal mengalami muntah'`). Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`. (BT note: Asks onset before death ('berapa bulan sebelum kematian') whereas Id10190_units asks duration.)

### M144. `question / Id10190_units / guidance_hint`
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
<span style="color:blue">Penting untuk mengetahui jangka waktu terjadinya muntah, guna memahami hubungan antara gejala ini dengan kemungkinan penyebabnya. Pilih satuan yang paling sesuai dengan jawaban – hari atau bulan. Jawaban yang valid adalah antara 0–30 hari atau 1–60 bulan. Untuk waktu kurang dari 1 hari atau 24 jam, masukkan “0” hari. Gunakan 1 minggu = 7 hari. Jawaban kemungkinan kurang dari 60 bulan. Jika jawaban yang diberikan lebih dari 60 bulan, konfirmasikan jawaban tersebut, dan masukkan “60”. Jika responden tidak dapat mengingat secara pasti jumlah harinya, berikan arahan dan catat sesuai dengan apa yang relevan secara medis. Jika muntah berlangsung:</span>
<span style="color:blue">● kurang dari 3 hari - pewawancara memasukkan 2 hari;</span>
<span style="color:blue">● lebih dari 3 hari – pewawancara memasukkan 4 hari.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">It is important to know the duration over which vomiting occurred, in order to understand the relationship between this symptom and its possible cause. Select the unit most appropriate to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For a time less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely answer is less than 60 months. If the given answer is more than 60 months, confirm that answer, and enter “60”. If the respondent cannot recall the exact number of days, prompt and record according to what is medically relevant. If vomiting lasted:</span>
<span style="color:blue">● less than 3 days - interviewer enters 2 days;</span>
<span style="color:blue">● more than 3 days – interviewer enters 4 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Penting untuk mengetahui jangka waktu terjadinya muntah, guna memahami hubungan antara gejala ini dengan kemungkinan penyebabnya. Pilih satuan yang paling sesuai dengan jawaban – hari atau bulan. Jawaban yang valid adalah antara 0–30 hari atau 1–60 bulan. Untuk waktu kurang dari 1 hari atau 24 jam, masukkan “0” hari. Gunakan 1 minggu = 7 hari. Jawaban kemungkinan kurang dari 60 bulan. Jika jawaban yang diberikan lebih dari 60 bulan, konfirmasikan jawaban tersebut, dan masukkan “60”. Jika responden tidak dapat mengingat secara pasti jumlah harinya, berikan arahan dan catat sesuai dengan apa yang relevan secara medis. Jika muntah berlangsung:</span>
<span style="color:blue">● kurang dari 3 hari - pewawancara memasukkan 2 hari;</span>
<span style="color:blue">● setidaknya 3 hari – pewawancara memasukkan 4 hari.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">It is important to know the time period during which vomiting occurred, in order to understand the relationship between this symptom and its possible cause. Select the unit that best matches the answer – days or months. Valid answers are between 0–30 days or 1–60 months. For a time of less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. The answer is likely less than 60 months. If the answer given is more than 60 months, confirm that answer, and enter “60”. If the respondent cannot remember the exact number of days, give guidance and record according to what is medically relevant. If the vomiting lasted:</span>
<span style="color:blue">● less than 3 days - interviewer enters 2 days;</span>
<span style="color:blue">● at least 3 days – interviewer enters 4 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'kurang dari 3 hari'` (<3 days) vs `'lebih dari 3 hari'` (>3 days), leaving exact 3 days excluded; change upper branch to `'setidaknya 3 hari'` (>=3 days). (BT note: ONSET vs DURATION + BOUNDARY GAP: Translates as duration ('jangka waktu terjadinya muntah' / 'Jika muntah berlangsung') AND CTX says 'Berapa lama almarhum(ah) muntah?' ('How long did the deceased vomit?' instead of 'How long before death did vomiting start?'); also bullet 2 says 'lebih dari 3 hari' (>3 days), leaving day 3 excluded.)

### M145. `question / Id10190_units / hint`
- **Item:** `question / Id10190_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did s(h)e vomit for less than 3 days (interviewer to enter 2 days), or for more than 3 days (interviewer to enter 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `Jika responden tidak dapat menjawab, berikan arahan: Apakah almarhum(ah) muntah kurang dari 3 hari (pewawancara memasukkan 2 hari), atau lebih dari 3 hari (pewawancara memasukkan 4 hari)? Masukkan 1 satuan saja: 0-30 hari atau 1-60 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, give guidance: Did the deceased vomit less than 3 days (interviewer enters 2 days), or more than 3 days (interviewer enters 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah orang yang meninggal muntah kurang dari 3 hari (pewawancara memasukkan 2 hari), atau setidaknya 3 hari (pewawancara memasukkan 4 hari)? Masukkan 1 satuan saja: 0-30 hari atau 1-60 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the deceased person vomit for less than 3 days (interviewer enters 2 days), or at least 3 days (interviewer enters 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'kurang dari 3 hari'` (<3 days) vs `'lebih dari 3 hari'` (>3 days), leaving exact 3 days excluded; change upper branch to `'setidaknya 3 hari'` (>=3 days). Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`. (BT note: Literally 'kurang dari 3 hari' (<3) vs 'lebih dari 3 hari' (>3), omitting exact 3 days.)

### M146. `question / Id10190_units / label`
- **Item:** `question / Id10190_units / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10190_units) For how long did (s)he vomit?`
- **Previous Text:** `(Id10190_units) Berapa lama almarhum(ah) muntah?`
- **Blind Back-Translation (Before):** `(Id10190_units) For how long did the deceased vomit?`
- **Corrected Text:** `(Id10190_units) Berapa lama orang yang meninggal muntah?`
- **Verified Back-Translation (After):** `(Id10190_units) How long did the deceased person vomit?`
- **Clinical / Verbal Autopsy Rationale:** Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`. (BT note: Asks duration ('Berapa lama ... muntah?') rather than onset before death (mismatch with Id10190_a/b).)

### M147. `question / Id10195 / guidance_hint`
- **Item:** `question / Id10195 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The severity of the pain can help formulating the diagnosis. Severe pain that resulted in collapse and required medical assistance would be recorded as a positive response. Probe carefully, and ensure that a negative response is recorded only if there was some non specific, transient pain. Any direct response from the respondent as a "YES" even without  qualification should be recorded as such, and proceed with the following questions.</span>`
- **Previous Text:** `<span style="color:blue">Tingkat keparahan nyeri (sakit) dapat membantu menentukan diagnosis. Nyeri (sakit) parah yang menyebabkan pingsan/kolaps dan membutuhkan bantuan medis harus dicatat sebagai jawaban positif. Gali informasi dengan cermat, dan pastikan jawaban negatif hanya dicatat jika nyeri (sakit) tersebut tidak spesifik dan hanya berlangsung sementara. Setiap jawaban langsung dari responden berupa "YA" meskipun tanpa penjelasan tambahan harus dicatat demikian, lalu lanjutkan ke pertanyaan berikutnya.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Severity of pain can help determine diagnosis. Severe pain causing fainting/collapse and requiring medical aid must be recorded as a positive answer. Probe carefully, and ensure a negative answer is only recorded if that pain was non-specific and only temporary. Any direct answer from the respondent of "YES" even without additional explanation must be recorded as such, then proceed to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">Tingkat keparahan nyeri (sakit) dapat membantu menentukan diagnosis. Nyeri (sakit) parah yang menyebabkan kolaps (tidak sadarkan diri) dan membutuhkan bantuan medis harus dicatat sebagai jawaban positif. Gali informasi dengan cermat, dan pastikan jawaban negatif hanya dicatat jika nyeri (sakit) tersebut tidak spesifik dan hanya berlangsung sementara. Setiap jawaban langsung dari responden berupa "YA" meskipun tanpa penjelasan tambahan harus dicatat demikian, lalu lanjutkan ke pertanyaan berikutnya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The severity level of pain (ache) can help determine the diagnosis. Severe pain (ache) that causes collapse (unconsciousness) and requires medical help should be recorded as a positive answer. Probe carefully, and ensure a negative answer is only recorded if the pain (ache) is non-specific and only temporary. Any direct answer from the respondent of "YES" even without additional explanation should be recorded as such, then proceed to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). (BT note: Note: 'menyebabkan pingsan/kolaps' = 'causing fainting/collapse' (check if original English was 'incapacitating').)

### M148. `question / Id10198 / constraint_message`
- **Item:** `question / Id10198 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `Kemungkinan jawaban di bawah 60 bulan. Jika jawaban lebih dari 60, konfirmasikan kembali jawabannya dan masukkan 60.`
- **Blind Back-Translation (Before):** `Likely answer is below 60 months. If the answer is more than 60, re-confirm the answer and enter 60.`
- **Corrected Text:** `Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60, konfirmasikan kembali jawaban tersebut dan masukkan 60.`
- **Verified Back-Translation (After):** `The answer is likely under 60 months. If the answer is more than 60, confirm that answer again and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (5x question|constraint_message, 4 variants): standardize to single canonical Indonesian phrasing (`Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60, konfirmasikan...`).

### M149. `question / Id10199 / constraint_message`
- **Item:** `question / Id10199 / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Not possible to choose "All over" together with other choices`
- **Previous Text:** `Tidak bisa memilih "Seluruh bagian" bersamaan dengan pilihan lainnya`
- **Blind Back-Translation (Before):** `Cannot select "All parts" together with other choices`
- **Corrected Text:** `Tidak dapat memilih "Di seluruh bagian perut" bersamaan dengan pilihan lainnya`
- **Verified Back-Translation (After):** `Cannot select "In all parts of the abdomen" together with other options`
- **Clinical / Verbal Autopsy Rationale:** Quoted choice mismatch: quotes `'"Seluruh bagian"'` instead of exact `select_100/all_over|label` (`'"Di seluruh bagian perut"'`).

### M150. `question / Id10200 / label`
- **Item:** `question / Id10200 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10200)  Did (s)he have a more than usually protruding abdomen?`
- **Previous Text:** `(Id10200)  Apakah perutnya membuncit lebih dari biasanya?`
- **Blind Back-Translation (Before):** `(Id10200)  Did his/her abdomen protrude/swell out more than usual?`
- **Corrected Text:** `(Id10200) Apakah perutnya membuncit lebih dari biasanya?`
- **Verified Back-Translation (After):** `(Id10200) Was their abdomen more swollen/protruding than usual?`
- **Clinical / Verbal Autopsy Rationale:** Double space after leading `(Id######)` code tag; normalize to a single space. (BT note: Double space after '(Id10200)'.)

### M151. `question / Id10201_a / constraint_message`
- **Item:** `question / Id10201_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam bulan`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 5 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam h...`).

### M152. `question / Id10201_a / label`
- **Item:** `question / Id10201_a / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10201_a) [Enter how long before death (s)he had a more than usually protruding abdomen in days]:`
- **Previous Text:** `(Id10201_a) [Masukkan berapa hari sebelum kematian perutnya membuncit lebih dari biasanya]:`
- **Blind Back-Translation (Before):** `(Id10201_a) [Enter how many days before death his/her abdomen protruded more than usual]:`
- **Corrected Text:** `(Id10201_a) [Masukkan selama berapa hari sebelum kematian perutnya membuncit lebih dari biasanya]:`
- **Verified Back-Translation (After):** `(Id10201_a) [Enter for how many days before death their abdomen was more swollen/protruding than usual]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10201_unit|hint/guidance_hint` and `Id10201` measure duration of protruding abdomen, whereas `'Berapa lama/hari/bulan sebelum kematian...'` without `'selama'` reads as onset ('how long before death'). Add `'selama'` (`'Selama berapa lama/hari/bulan sebelum kematian...'`). (BT note: 'berapa hari sebelum kematian' without 'selama' reads as onset ('how many days before death') rather than duration.)

### M153. `question / Id10201_unit / label`
- **Item:** `question / Id10201_unit / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10201_unit) For how long before death did (s)he have a more than usually protruding abdomen?`
- **Previous Text:** `(Id10201_unit) Berapa lama sebelum kematian perutnya membuncit lebih dari biasanya?`
- **Blind Back-Translation (Before):** `(Id10201_unit) How long before death did his/her abdomen protrude more than usual?`
- **Corrected Text:** `(Id10201_unit) Selama berapa lama sebelum kematian perutnya membuncit lebih dari biasanya?`
- **Verified Back-Translation (After):** `(Id10201_unit) For how long before death was their abdomen more swollen/protruding than usual?`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10201_unit|hint/guidance_hint` and `Id10201` measure duration of protruding abdomen, whereas `'Berapa lama/hari/bulan sebelum kematian...'` without `'selama'` reads as onset ('how long before death'). Add `'selama'` (`'Selama berapa lama/hari/bulan sebelum kematian...'`). (BT note: 'Berapa lama sebelum kematian' without 'Selama' reads as onset ('how long before death') rather than duration ('for how long before death').)

### M154. `question / Id10202 / constraint_message`
- **Item:** `question / Id10202 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `Jawaban yang mungkin adalah di bawah 60 bulan. Jika jawaban lebih dari 60, konfirmasikan jawaban tersebut dan masukkan 60.`
- **Blind Back-Translation (Before):** `Likely answer is below 60 months. If the answer is more than 60, confirm that answer and enter 60.`
- **Corrected Text:** `Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60, konfirmasikan kembali jawaban tersebut dan masukkan 60.`
- **Verified Back-Translation (After):** `The answer is likely under 60 months. If the answer is more than 60, confirm that answer again and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (5x question|constraint_message, 4 variants): standardize to single canonical Indonesian phrasing (`Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60, konfirmasikan...`).

### M155. `question / Id10202 / label`
- **Item:** `question / Id10202 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10202) [Enter how long before death (s)he had a more than usually protruding abdomen in months]:`
- **Previous Text:** `(Id10202) [Masukkan berapa bulan sebelum kematian perutnya membuncit lebih dari biasanya]:`
- **Blind Back-Translation (Before):** `(Id10202) [Enter how many months before death his/her abdomen protruded more than usual]:`
- **Corrected Text:** `(Id10202) [Masukkan selama berapa bulan sebelum kematian perutnya membuncit lebih dari biasanya]:`
- **Verified Back-Translation (After):** `(Id10202) [Enter for how many months before death their abdomen was more swollen/protruding than usual]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10201_unit|hint/guidance_hint` and `Id10201` measure duration of protruding abdomen, whereas `'Berapa lama/hari/bulan sebelum kematian...'` without `'selama'` reads as onset ('how long before death'). Add `'selama'` (`'Selama berapa lama/hari/bulan sebelum kematian...'`). (BT note: 'berapa bulan sebelum kematian' without 'selama' reads as onset ('how many months before death') rather than duration.)

### M156. `question / Id10205_a / constraint_message`
- **Item:** `question / Id10205_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyatakan waktu dalam bulan`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 5 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam h...`).

### M157. `question / Id10207 / guidance_hint`
- **Item:** `question / Id10207 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Headache is a common and relatively minor symptom. It is important for the interviewer to stress on the word “severe”, in order to relate the headache to the potential cause of death. Clarify the importance of severity to the respondent, and record the response accordingly. Severe headache can be reported in many conditions including meningitis and malaria. Sudden, severe headache followed by unconsciousness is sometimes observed in cerebrovascular disease/stroke. There may be a local term to describe it. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">Sakit kepala adalah gejala yang umum dan relatif ringan. Penting bagi pewawancara untuk menekankan kata “parah/hebat”, agar dapat menghubungkan sakit kepala tersebut dengan kemungkinan penyebab kematian. Jelaskan pentingnya tingkat keparahan kepada responden, dan catat jawabannya dengan sesuai. Sakit kepala parah dapat dilaporkan pada banyak kondisi termasuk meningitis (radang selaput otak) dan malaria. Sakit kepala parah yang muncul tiba-tiba dan diikuti dengan tidak sadar (pingsan) terkadang terlihat pada penyakit serebrovaskular/stroke. Mungkin ada istilah lokal untuk menggambarkan hal ini. Pastikan istilah lokal disertakan dalam versi kuesioner yang diterjemahkan, dan gunakan istilah lokal tersebut untuk menggali informasi lebih lanjut.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Headache is a common and relatively mild symptom. It is important for the interviewer to emphasize the word “severe/intense”, in order to link that headache to a possible cause of death. Explain the importance of severity to the respondent, and record the answer accordingly. Severe headache may be reported in many conditions including meningitis (inflammation of brain membranes) and malaria. Severe headache appearing suddenly and followed by unconsciousness (fainting) is sometimes seen in cerebrovascular disease/stroke. There may be a local term to describe this. Make sure the local term is included in the translated version of the questionnaire, and use that local term to probe for further information.</span>`
- **Corrected Text:** `<span style="color:blue">Sakit kepala adalah gejala yang umum dan relatif ringan. Penting bagi pewawancara untuk menekankan kata “parah/hebat”, agar dapat menghubungkan sakit kepala tersebut dengan kemungkinan penyebab kematian. Jelaskan pentingnya tingkat keparahan kepada responden, dan catat jawabannya dengan sesuai. Sakit kepala parah dapat dilaporkan pada banyak kondisi termasuk meningitis (radang selaput otak) dan malaria. Sakit kepala parah yang muncul tiba-tiba dan diikuti dengan tidak sadarkan diri terkadang terlihat pada penyakit serebrovaskular/stroke. Mungkin ada istilah lokal untuk menggambarkan hal ini. Pastikan istilah lokal disertakan dalam versi kuesioner yang diterjemahkan, dan gunakan istilah lokal tersebut untuk menggali informasi lebih lanjut.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Headache is a common and relatively mild symptom. It is important for the interviewer to emphasize the word “severe/intense”, in order to link the headache with a possible cause of death. Explain the importance of severity to the respondent, and record the answer accordingly. Severe headache can be reported in many conditions including meningitis (inflammation of the brain lining) and malaria. Severe headache that appears suddenly and is followed by unconsciousness is sometimes seen in cerebrovascular disease/stroke. There may be local terms to describe this. Make sure local terms are included in the translated version of the questionnaire, and use those local terms to probe for more information.</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`).

### M158. `question / Id10208 / guidance_hint`
- **Item:** `question / Id10208 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">A stiff neck is generally identified by the inability to bend the neck forward to touch the chin to the chest, or in difficulty in raising head from the pillow. It is an important feature of meningitis (a brain infection), particularly in children. This sign may not be easily observed or recalled by the respondent. For some, a stiff neck can also be reported as a painful neck. If required, clarify to the respondent the description as provided above, and record the response. If "NO/DK/Ref", skip to Id10212.</span>`
- **Previous Text:** `<span style="color:blue">Leher kaku umumnya ditandai dengan ketidakmampuan untuk menekuk leher ke depan hingga dagu menyentuh dada, atau kesulitan mengangkat kepala dari bantal. Ini adalah tanda penting meningitis (infeksi otak), terutama pada anak-anak. Tanda ini mungkin tidak mudah diamati atau diingat oleh responden. Bagi sebagian orang, leher kaku juga dapat dilaporkan sebagai leher yang nyeri/sakit. Jika diperlukan, jelaskan kepada responden gambaran seperti yang tertera di atas, dan catat jawabannya. Jika "TIDAK/TIDAK TAHU/MENOLAK", lewati ke Id10212.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Stiff neck is generally characterized by inability to bend the neck forward until the chin touches the chest, or difficulty lifting the head off the pillow. This is an important sign of meningitis (brain infection), especially in children. This sign may not be easily observed or remembered by the respondent. For some people, stiff neck may also be reported as a painful/sore neck. If needed, explain to the respondent the description as stated above, and record the answer. If "NO/DON'T KNOW/REFUSED", skip to Id10212.</span>`
- **Corrected Text:** `<span style="color:blue">Leher kaku umumnya dikenali dari ketidakmampuan untuk menekuk leher ke depan hingga dagu menyentuh dada, atau kesulitan mengangkat kepala dari bantal. Ini merupakan tanda penting dari meningitis (infeksi selaput otak), terutama pada anak-anak. Tanda ini mungkin tidak mudah diamati atau diingat oleh responden. Bagi sebagian orang, leher kaku juga dapat dilaporkan sebagai leher yang terasa nyeri. Jika diperlukan, jelaskan kepada responden gambaran seperti yang tertera di atas, lalu catat jawabannya. Jika "TIDAK/TIDAK TAHU/MENOLAK", lewati ke Id10212.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Stiff neck is generally recognized by the inability to bend the neck forward until the chin touches the chest, or difficulty lifting the head from a pillow. This is an important sign of meningitis (infection of the brain lining), especially in children. This sign may not be easily observed or remembered by the respondent. For some people, a stiff neck may also be reported as a neck that feels painful. If necessary, explain to the respondent the description as stated above, then record the answer. If "NO/DON'T KNOW/REFUSED", skip to Id10212.</span>`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|guidance_hint, 2 variants): standardize to single canonical Indonesian phrasing (`<span style="color:blue">Leher kaku umumnya dikenali dari ketidakmampuan untuk m...`).

### M159. `question / Id10209 / label`
- **Item:** `question / Id10209 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10209) For how many days before death did (s)he have stiff or painful neck?`
- **Previous Text:** `(Id10209) Berapa hari sebelum kematian almarhum/almarhumah mengalami leher kaku atau nyeri leher?`
- **Blind Back-Translation (Before):** `(Id10209) How many days before death did the deceased have a stiff neck or neck pain?`
- **Corrected Text:** `(Id10209) Selama berapa hari sebelum kematian orang yang meninggal mengalami leher kaku atau nyeri leher?`
- **Verified Back-Translation (After):** `(Id10209) For how many days before death did the deceased person have a stiff neck or neck pain?`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10209_units|hint` asks duration (`'selama kurang dari 1 minggu'`), whereas `'Berapa lama/hari/bulan sebelum kematian...'` without `'selama'` reads as onset ('how long before death'). Add `'selama'` and replace abbreviated `'almarhum/ah'` where present. (BT note: 'Berapa hari sebelum kematian' without 'Selama' reads as onset before death rather than duration.)

### M160. `question / Id10209_a / constraint_message`
- **Item:** `question / Id10209_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyatakan waktu dalam bulan`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 5 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam h...`).

### M161. `question / Id10209_a / label`
- **Item:** `question / Id10209_a / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10209_a) [Enter how long before death did (s)he have stiff or painful neck in days]:`
- **Previous Text:** `(Id10209_a) [Masukkan berapa lama sebelum kematian almarhum/almarhumah mengalami leher kaku atau nyeri leher dalam hari]:`
- **Blind Back-Translation (Before):** `(Id10209_a) [Enter how long before death the deceased had a stiff neck or neck pain in days]:`
- **Corrected Text:** `(Id10209_a) [Masukkan selama berapa lama sebelum kematian orang yang meninggal mengalami leher kaku atau nyeri leher dalam hari]:`
- **Verified Back-Translation (After):** `(Id10209_a) [Enter for how long before death the deceased person had a stiff neck or neck pain in days]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10209_units|hint` asks duration (`'selama kurang dari 1 minggu'`), whereas `'Berapa lama/hari/bulan sebelum kematian...'` without `'selama'` reads as onset ('how long before death'). Add `'selama'` and replace abbreviated `'almarhum/ah'` where present. (BT note: 'berapa lama sebelum kematian' without 'selama' reads as onset before death rather than duration.)

### M162. `question / Id10209_b / label`
- **Item:** `question / Id10209_b / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10209_b) [Enter how long before death did (s)he have stiff or painful neck in months]:`
- **Previous Text:** `(Id10209_b) [Masukkan berapa lama sebelum kematian almarhum/almarhumah mengalami leher kaku atau nyeri leher dalam bulan]:`
- **Blind Back-Translation (Before):** `(Id10209_b) [Enter how long before death the deceased had a stiff neck or neck pain in months]:`
- **Corrected Text:** `(Id10209_b) [Masukkan selama berapa lama sebelum kematian orang yang meninggal mengalami leher kaku atau nyeri leher dalam bulan]:`
- **Verified Back-Translation (After):** `(Id10209_b) [Enter for how long before death the deceased person had a stiff neck or neck pain in months]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10209_units|hint` asks duration (`'selama kurang dari 1 minggu'`), whereas `'Berapa lama/hari/bulan sebelum kematian...'` without `'selama'` reads as onset ('how long before death'). Add `'selama'` and replace abbreviated `'almarhum/ah'` where present. (BT note: 'berapa lama sebelum kematian' without 'selama' reads as onset before death rather than duration.)

### M163. `question / Id10209_units / hint`
- **Item:** `question / Id10209_units / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did s/he have a stiff or painful neck for less than 1 week (interviewer to enter 6 days), or for at least 1 week (interviewer to enter 8 days)?  Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah almarhum/ah mengalami leher kaku atau leher nyeri selama kurang dari 1 minggu (pewawancara memasukkan 6 hari), atau setidaknya selama 1 minggu (pewawancara memasukkan 8 hari)? Masukkan 1 satuan saja: 0-30 hari atau 1-60 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask: Did the deceased have a stiff neck or painful neck for less than 1 week (interviewer enters 6 days), or at least for 1 week (interviewer enters 8 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah orang yang meninggal mengalami leher kaku atau leher nyeri selama kurang dari 1 minggu (pewawancara memasukkan 6 hari), atau setidaknya selama 1 minggu (pewawancara memasukkan 8 hari)? Masukkan 1 satuan saja: 0-30 hari atau 1-60 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the deceased person have a stiff neck or painful neck for less than 1 week (interviewer enters 6 days), or for at least 1 week (interviewer enters 8 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`.

### M164. `question / Id10209_units / label`
- **Item:** `question / Id10209_units / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10209_units) How long before death did s/he have a stiff or painful neck?`
- **Previous Text:** `(Id10209_units) Berapa lama sebelum kematian almarhum/ah mengalami leher kaku atau leher nyeri?`
- **Blind Back-Translation (Before):** `(Id10209_units) How long before death did the deceased have a stiff neck or painful neck?`
- **Corrected Text:** `(Id10209_units) Selama berapa lama sebelum kematian orang yang meninggal mengalami leher kaku atau nyeri leher?`
- **Verified Back-Translation (After):** `(Id10209_units) For how long before death did the deceased person have a stiff neck or neck pain?`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10209_units|hint` asks duration (`'selama kurang dari 1 minggu'`), whereas `'Berapa lama/hari/bulan sebelum kematian...'` without `'selama'` reads as onset ('how long before death'). Add `'selama'` and replace abbreviated `'almarhum/ah'` where present. Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`. (BT note: 'Berapa lama sebelum kematian' without 'Selama' reads as onset before death rather than duration; uses 'almarhum/ah'.)

### M165. `question / Id10213_a / constraint_message`
- **Item:** `question / Id10213_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan durasi dalam bulan`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the duration in months`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 5 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam h...`).

### M166. `question / Id10213_b / constraint_message`
- **Item:** `question / Id10213_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `Jawaban yang mungkin adalah di bawah 60 bulan. Jika jawaban lebih dari 60, konfirmasikan jawabannya dan masukkan 60.`
- **Blind Back-Translation (Before):** `Likely answer is below 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60, konfirmasikan kembali jawaban tersebut dan masukkan 60.`
- **Verified Back-Translation (After):** `The answer is likely under 60 months. If the answer is more than 60, confirm that answer again and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (5x question|constraint_message, 4 variants): standardize to single canonical Indonesian phrasing (`Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60, konfirmasikan...`).

### M167. `question / Id10213_units / hint`
- **Item:** `question / Id10213_units / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the mental confusion last for less than 3 months (interviewer to enter 2 months), or for at least 3 months (interviewer to enter 4 months)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `Jika responden tidak dapat menjawab, beri arahan: Apakah kebingungan mental berlangsung kurang dari 3 bulan (pewawancara memasukkan 2 bulan), atau setidaknya 3 bulan (pewawancara memasukkan 4 bulan)? Masukkan 1 satuan saja: 0-30 hari atau 1-60 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, give guidance: Did the mental confusion last less than 3 months (interviewer enters 2 months), or at least 3 months (interviewer enters 4 months)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah kebingungan mental berlangsung kurang dari 3 bulan (pewawancara memasukkan 2 bulan), atau setidaknya 3 bulan (pewawancara memasukkan 4 bulan)? Masukkan 1 satuan saja: 0-30 hari atau 1-60 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the mental confusion last less than 3 months (interviewer enters 2 months), or at least 3 months (interviewer enters 4 months)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Fallback prompt outer-frame drift: uses `'beri arahan:'` / `'berikan petunjuk:'` instead of canonical spoken `'tanyakan:'` used across 21/31 fallback hints.

### M168. `question / Id10214 / guidance_hint`
- **Item:** `question / Id10214 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Unconsciousness means the complete inability to arouse the individual with no movement except for breathing. The individual does not respond even to physical stimuli including pain. Death due to any illness is usually preceded by a period of loss of consciousness. This series of questions is oriented toward identifying loss of consciousness as an important specific factor associated with the illness leading to death, usually indicating involvement of the brain. Sometimes there is some hesitation or uncertainty about this question. There may be a local term to describe unconsciousness. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to probe. If "NO/DK/Ref", skip to Id10220.</span>`
- **Previous Text:** `<span style="color:blue">Tidak sadar (pingsan) berarti ketidakmampuan total untuk membangunkan orang tersebut tanpa adanya gerakan apa pun kecuali pernapasan. Orang tersebut sama sekali tidak merespons bahkan terhadap rangsangan fisik termasuk nyeri (sakit). Kematian akibat penyakit apa pun biasanya didahului oleh periode hilang kesadaran. Rangkaian pertanyaan ini ditujukan untuk mengidentifikasi hilang kesadaran sebagai faktor khusus penting yang terkait dengan penyakit yang menyebabkan kematian, yang biasanya menunjukkan adanya keterlibatan otak. Terkadang ada keraguan atau ketidakpastian mengenai pertanyaan ini. Mungkin ada istilah lokal untuk menggambarkan kondisi tidak sadar (pingsan). Pastikan istilah lokal tersebut disertakan dalam versi kuesioner yang diterjemahkan, dan gunakan istilah lokal tersebut untuk menggali informasi. Jika "TIDAK/Tidak Tahu/Menolak menjawab", lewati ke Id10220.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Unconscious (fainted [pingsan]) means total inability to wake that person without any movement whatsoever except breathing. That person does not respond at all even to physical stimuli including pain. Death due to any illness is usually preceded by a period of loss of consciousness. This series of questions is aimed at identifying loss of consciousness as an important specific factor associated with the illness that caused death, which usually indicates brain involvement. Sometimes there is hesitation or uncertainty regarding this question. There may be a local term to describe an unconscious (fainted [pingsan]) state. Make sure that local term is included in the translated version of the questionnaire, and use that local term to probe for information. If "NO/Don't Know/Refused to answer", skip to Id10220.</span>`
- **Corrected Text:** `<span style="color:blue">Tidak sadarkan diri berarti ketidakmampuan total untuk membangunkan orang tersebut tanpa adanya gerakan apa pun kecuali pernapasan. Orang tersebut sama sekali tidak merespons bahkan terhadap rangsangan fisik termasuk nyeri (sakit). Kematian akibat penyakit apa pun biasanya didahului oleh periode hilang kesadaran. Rangkaian pertanyaan ini ditujukan untuk mengidentifikasi hilang kesadaran sebagai faktor khusus penting yang terkait dengan penyakit yang menyebabkan kematian, yang biasanya menunjukkan adanya keterlibatan otak. Terkadang ada keraguan atau ketidakpastian mengenai pertanyaan ini. Mungkin ada istilah lokal untuk menggambarkan kondisi tidak sadarkan diri. Pastikan istilah lokal tersebut disertakan dalam versi kuesioner yang diterjemahkan, dan gunakan istilah lokal tersebut untuk menggali informasi. Jika "TIDAK/Tidak Tahu/Menolak menjawab", lewati ke Id10220.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Unconsciousness means a total inability to wake the person up without any movement whatsoever except breathing. The person does not respond at all even to physical stimuli including pain (ache). Death from any illness is usually preceded by a period of loss of consciousness. This series of questions is intended to identify loss of consciousness as an important specific factor associated with the illness causing death, which usually indicates brain involvement. Sometimes there is doubt or uncertainty regarding this question. There may be local terms to describe the state of unconsciousness. Make sure those local terms are included in the translated version of the questionnaire, and use those local terms to probe for information. If "NO/Don't Know/Refused to answer", skip to Id10220.</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). (BT note: CLINICAL GLOSS HAZARD: Glosses deep unconsciousness ('tidak sadar') with '(pingsan)' = fainting/syncope across Id10214..10217, even while defining it as 'total inability to wake even with pain stimuli'!)

### M169. `question / Id10214 / label`
- **Item:** `question / Id10214 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10214) Was (s)he unconscious?`
- **Previous Text:** `(Id10214) Apakah almarhum/almarhumah dalam keadaan tidak sadar (pingsan)?`
- **Blind Back-Translation (Before):** `(Id10214) Was the deceased unconscious (fainted/passed out)?`
- **Corrected Text:** `(Id10214) Apakah almarhum/almarhumah dalam keadaan tidak sadarkan diri?`
- **Verified Back-Translation (After):** `(Id10214) Was the deceased in a state of unconsciousness?`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). (BT note: Glossed with '(pingsan)' (fainted).) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M170. `question / Id10216 / label`
- **Item:** `question / Id10216 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10216) How many hours before death did unconsciousness start?`
- **Previous Text:** `(Id10216) Berapa jam sebelum kematian kondisi tidak sadar (pingsan) dimulai?`
- **Blind Back-Translation (Before):** `(Id10216) How many hours before death did the unconscious (fainted) condition start?`
- **Corrected Text:** `(Id10216) Berapa jam sebelum kematian kondisi tidak sadarkan diri dimulai?`
- **Verified Back-Translation (After):** `(Id10216) How many hours before death did the state of unconsciousness begin?`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`).

### M171. `question / Id10216_a / guidance_hint`
- **Item:** `question / Id10216_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Select the best unit according to the response – hours or days. A valid response is between 0–23 hours or 1–99 days. Use 1 week = 7 days. A likely response is less than 99 days. If the response given was greater than 99 days, confirm the response, and enter “99”. If the respondent can’t recall when the unconsciousness started, prompt and record according to what is medically relevant to capture. If the unconsciousness started:</span>
<span style="color:blue">● less than 6 hours before death - interviewer to enter 5 hours;</span>
<span style="color:blue">● between 6 and 23 hours before death – interviewer to enter 23 hours;</span>
<span style="color:blue">● at least 24 hours before death – interviewer to enter 1 day.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">Pilih satuan yang paling sesuai dengan jawaban – jam atau hari. Jawaban yang valid adalah antara 0–23 jam atau 1–99 hari. Gunakan 1 minggu = 7 hari. Jawaban yang mungkin adalah kurang dari 99 hari. Jika jawaban yang diberikan lebih dari 99 hari, konfirmasi jawaban tersebut, dan masukkan “99”. Jika responden tidak dapat mengingat kapan kondisi tidak sadar (pingsan) dimulai, arahkan dan catat sesuai dengan apa yang relevan secara medis untuk dicatat. Jika kondisi tidak sadar (pingsan) dimulai:</span>
<span style="color:blue">● kurang dari 6 jam sebelum kematian - pewawancara memasukkan 5 jam;</span>
<span style="color:blue">● antara 6 dan 23 jam sebelum kematian – pewawancara memasukkan 23 jam;</span>
<span style="color:blue">● setidaknya 24 jam sebelum kematian – pewawancara memasukkan 1 hari.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the unit most appropriate to the answer – hours or days. A valid answer is between 0–23 hours or 1–99 days. Use 1 week = 7 days. A likely answer is less than 99 days. If the given answer is more than 99 days, confirm that answer, and enter “99”. If the respondent cannot recall when the unconscious (fainted [pingsan]) state started, prompt and record according to what is medically relevant to record. If the unconscious (fainted [pingsan]) state started:</span>
<span style="color:blue">● less than 6 hours before death - interviewer enters 5 hours;</span>
<span style="color:blue">● between 6 and 23 hours before death – interviewer enters 23 hours;</span>
<span style="color:blue">● at least 24 hours before death – interviewer enters 1 day.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Pilih satuan yang paling sesuai dengan jawaban – jam atau hari. Jawaban yang valid adalah antara 0–23 jam atau 1–99 hari. Gunakan 1 minggu = 7 hari. Jawaban yang mungkin adalah kurang dari 99 hari. Jika jawaban yang diberikan lebih dari 99 hari, konfirmasi jawaban tersebut, dan masukkan “99”. Jika responden tidak dapat mengingat kapan kondisi tidak sadarkan diri dimulai, arahkan dan catat sesuai dengan apa yang relevan secara medis untuk dicatat. Jika kondisi tidak sadarkan diri dimulai:</span>
<span style="color:blue">● kurang dari 6 jam sebelum kematian - pewawancara memasukkan 5 jam;</span>
<span style="color:blue">● antara 6 dan 23 jam sebelum kematian – pewawancara memasukkan 23 jam;</span>
<span style="color:blue">● setidaknya 24 jam sebelum kematian – pewawancara memasukkan 1 hari.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the unit that best matches the answer – hours or days. Valid answers are between 0–23 hours or 1–99 days. Use 1 week = 7 days. The likely answer is less than 99 days. If the answer given is more than 99 days, confirm that answer, and enter “99”. If the respondent cannot remember when the state of unconsciousness began, guide and record according to what is medically relevant to record. If the state of unconsciousness began:</span>
<span style="color:blue">● less than 6 hours before death - interviewer enters 5 hours;</span>
<span style="color:blue">● between 6 and 23 hours before death – interviewer enters 23 hours;</span>
<span style="color:blue">● at least 24 hours before death – interviewer enters 1 day.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). (BT note: Glosses tidak sadar with (pingsan = fainting).)

### M172. `question / Id10216_a / label`
- **Item:** `question / Id10216_a / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10216_a) [Enter how long before death unconsciousness started in hours]?`
- **Previous Text:** `(Id10216_a) [Masukkan berapa lama sebelum kematian kondisi tidak sadar (pingsan) dimulai dalam jam]?`
- **Blind Back-Translation (Before):** `(Id10216_a) [Enter how long before death the unconscious (fainted) condition started in hours]?`
- **Corrected Text:** `(Id10216_a) [Masukkan berapa lama sebelum kematian kondisi tidak sadarkan diri dimulai dalam jam]?`
- **Verified Back-Translation (After):** `(Id10216_a) [Enter how long before death the state of unconsciousness began in hours]?`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`).

### M173. `question / Id10216_b / label`
- **Item:** `question / Id10216_b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10216_b) [Enter how long before death unconsciousness started in days]?`
- **Previous Text:** `(Id10216_b) [Masukkan berapa lama sebelum kematian kondisi tidak sadar (pingsan) dimulai dalam hari]?`
- **Blind Back-Translation (Before):** `(Id10216_b) [Enter how long before death the unconscious (fainted) condition started in days]?`
- **Corrected Text:** `(Id10216_b) [Masukkan berapa lama sebelum kematian kondisi tidak sadarkan diri dimulai dalam hari]?`
- **Verified Back-Translation (After):** `(Id10216_b) [Enter how long before death the state of unconsciousness began in days]?`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`).

### M174. `question / Id10216_units / guidance_hint`
- **Item:** `question / Id10216_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">Select the best unit according to the response – hours or days. A valid response is between 0–23 hours or 1–99 days. Use 1 week = 7 days. A likely response is less than 99 days. If the response given was greater than 99 days, confirm the response, and enter “99”. If the respondent can’t recall when the unconsciousness started, prompt and record according to what is medically relevant to capture. If the unconsciousness started: </span>
<span style="color:blue">● less than 6 hours before death - interviewer to enter 5 hours;</span>
<span style="color:blue">● between 6 and 23 hours before death – interviewer to enter 23 hours;</span>
<span style="color:blue">● at least 24 hours before death – interviewer to enter 1 day.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">Pilih satuan yang paling sesuai dengan jawaban – jam atau hari. Jawaban yang valid adalah antara 0–23 jam atau 1–99 hari. Gunakan 1 minggu = 7 hari. Jawaban yang mungkin adalah kurang dari 99 hari. Jika jawaban yang diberikan lebih dari 99 hari, konfirmasikan jawabannya, dan masukkan “99”. Jika responden tidak dapat mengingat kapan kondisi tidak sadar (pingsan) dimulai, pancing dan catat sesuai dengan apa yang relevan secara medis. Jika kondisi tidak sadar (pingsan) dimulai: </span>
<span style="color:blue">● kurang dari 6 jam sebelum kematian - pewawancara memasukkan 5 jam;</span>
<span style="color:blue">● antara 6 dan 23 jam sebelum kematian – pewawancara memasukkan 23 jam;</span>
<span style="color:blue">● setidaknya 24 jam sebelum kematian – pewawancara memasukkan 1 hari.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the unit most appropriate to the answer – hours or days. A valid answer is between 0–23 hours or 1–99 days. Use 1 week = 7 days. A likely answer is less than 99 days. If the given answer is more than 99 days, confirm the answer, and enter “99”. If the respondent cannot recall when the unconscious (fainted [pingsan]) state started, prompt and record according to what is medically relevant. If the unconscious (fainted [pingsan]) state started: </span>
<span style="color:blue">● less than 6 hours before death - interviewer enters 5 hours;</span>
<span style="color:blue">● between 6 and 23 hours before death – interviewer enters 23 hours;</span>
<span style="color:blue">● at least 24 hours before death – interviewer enters 1 day.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Pilih satuan yang paling sesuai dengan jawaban – jam atau hari. Jawaban yang valid adalah antara 0–23 jam atau 1–99 hari. Gunakan 1 minggu = 7 hari. Jawaban yang mungkin adalah kurang dari 99 hari. Jika jawaban yang diberikan lebih dari 99 hari, konfirmasikan jawabannya, dan masukkan “99”. Jika responden tidak dapat mengingat kapan kondisi tidak sadarkan diri dimulai, pancing dan catat sesuai dengan apa yang relevan secara medis. Jika kondisi tidak sadarkan diri dimulai: </span>
<span style="color:blue">● kurang dari 6 jam sebelum kematian - pewawancara memasukkan 5 jam;</span>
<span style="color:blue">● antara 6 dan 23 jam sebelum kematian – pewawancara memasukkan 23 jam;</span>
<span style="color:blue">● setidaknya 24 jam sebelum kematian – pewawancara memasukkan 1 hari.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the unit that best matches the answer – hours or days. Valid answers are between 0–23 hours or 1–99 days. Use 1 week = 7 days. The likely answer is less than 99 days. If the answer given is more than 99 days, confirm the answer, and enter “99”. If the respondent cannot remember when the state of unconsciousness began, prompt and record according to what is medically relevant. If the state of unconsciousness began: </span>
<span style="color:blue">● less than 6 hours before death - interviewer enters 5 hours;</span>
<span style="color:blue">● between 6 and 23 hours before death – interviewer enters 23 hours;</span>
<span style="color:blue">● at least 24 hours before death – interviewer enters 1 day.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). (BT note: Glosses tidak sadar with (pingsan = fainting).)

### M175. `question / Id10216_units / hint`
- **Item:** `question / Id10216_units / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the unconsciousness start less than 6 hours before death (interviewer to enter 5 hours), did it start between 6 and 23 hours (interviewer to enter 23 hours); or did it start at least 24 hours before death (interviewer to enter 1 day)?  Enter 1 unit only: 0-23 hours or 1-99 days. 1 week = 7 days.`
- **Previous Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah kondisi tidak sadar (pingsan) dimulai kurang dari 6 jam sebelum kematian (pewawancara memasukkan 5 jam), apakah dimulai antara 6 dan 23 jam (pewawancara memasukkan 23 jam); atau apakah dimulai setidaknya 24 jam sebelum kematian (pewawancara memasukkan 1 hari)? Masukkan 1 satuan saja: 0-23 jam atau 1-99 hari. 1 minggu = 7 hari.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask: Did the unconscious (fainted) condition start less than 6 hours before death (interviewer enters 5 hours), did it start between 6 and 23 hours (interviewer enters 23 hours); or did it start at least 24 hours before death (interviewer enters 1 day)? Enter 1 unit only: 0-23 hours or 1-99 days. 1 week = 7 days.`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah kondisi tidak sadarkan diri dimulai kurang dari 6 jam sebelum kematian (pewawancara memasukkan 5 jam), apakah dimulai antara 6 dan 23 jam (pewawancara memasukkan 23 jam); atau apakah dimulai setidaknya 24 jam sebelum kematian (pewawancara memasukkan 1 hari)? Masukkan 1 satuan saja: 0-23 jam atau 1-99 hari. 1 minggu = 7 hari.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the state of unconsciousness begin less than 6 hours before death (interviewer enters 5 hours), did it begin between 6 and 23 hours (interviewer enters 23 hours); or did it begin at least 24 hours before death (interviewer enters 1 day)? Enter 1 unit only: 0-23 hours or 1-99 days. 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). (BT note: Includes parenthetical '(pingsan)' (fainted) after 'tidak sadar'.)

### M176. `question / Id10216_units / label`
- **Item:** `question / Id10216_units / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10216_units) How long before death did unconsciousness start?`
- **Previous Text:** `(Id10216_units) Berapa lama sebelum kematian kondisi tidak sadar (pingsan) dimulai?`
- **Blind Back-Translation (Before):** `(Id10216_units) How long before death did the unconscious (fainted) condition start?`
- **Corrected Text:** `(Id10216_units) Berapa lama sebelum kematian kondisi tidak sadarkan diri dimulai?`
- **Verified Back-Translation (After):** `(Id10216_units) How long before death did the state of unconsciousness begin?`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`).

### M177. `question / Id10217 / guidance_hint`
- **Item:** `question / Id10217 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Loss of consciousness could occur suddenly in the case of stroke (cerebrovascular disease), or more gradually occurring off and on over a period of hours/days in loss of consciousness associated with brain infections or other conditions. This is usually the case for infectious diseases. This question is aimed at ascertaining sudden loss of consciousness within at most a day, which occurs in cerebrovascular disease, which is rare in case of a children. Clarify this aspect with the respondent as required, and record the response.</span>`
- **Previous Text:** `<span style="color:blue">Kondisi tidak sadar (pingsan) dapat terjadi tiba-tiba pada kasus stroke (penyakit pembuluh darah otak), atau terjadi secara bertahap yang hilang timbul selama kurun waktu beberapa jam/hari pada kondisi tidak sadar (pingsan) yang berkaitan dengan infeksi otak atau kondisi lainnya. Hal ini biasanya terjadi pada penyakit menular. Pertanyaan ini bertujuan untuk memastikan terjadinya kondisi tidak sadar (pingsan) mendadak paling lama dalam waktu satu hari, yang terjadi pada penyakit pembuluh darah otak, yang jarang terjadi pada kasus anak-anak. Perjelas hal ini kepada responden sesuai kebutuhan, dan catat jawabannya.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The unconscious (fainted [pingsan]) state can occur suddenly in cases of stroke (cerebrovascular disease), or occur gradually and intermittently over a period of several hours/days in an unconscious (fainted [pingsan]) state related to brain infection or other conditions. This usually occurs in infectious diseases. This question aims to confirm occurrence of sudden unconsciousness (fainting) at most within one day, which occurs in cerebrovascular diseases, which rarely occur in pediatric cases. Clarify this to the respondent as needed, and record the answer.</span>`
- **Corrected Text:** `<span style="color:blue">Kondisi tidak sadarkan diri dapat terjadi tiba-tiba pada kasus stroke (penyakit pembuluh darah otak), atau terjadi secara bertahap yang hilang timbul selama kurun waktu beberapa jam/hari pada kondisi tidak sadarkan diri yang berkaitan dengan infeksi otak atau kondisi lainnya. Hal ini biasanya terjadi pada penyakit menular. Pertanyaan ini bertujuan untuk memastikan terjadinya kondisi tidak sadarkan diri mendadak paling lama dalam waktu satu hari, yang terjadi pada penyakit pembuluh darah otak, yang jarang terjadi pada kasus anak-anak. Perjelas hal ini kepada responden sesuai kebutuhan, dan catat jawabannya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A state of unconsciousness can occur suddenly in cases of stroke (cerebrovascular disease), or occur gradually coming and going over a period of several hours/days in states of unconsciousness related to brain infection or other conditions. This usually occurs in infectious diseases. This question aims to ascertain the occurrence of sudden unconsciousness within at most one day, which occurs in cerebrovascular disease, which rarely occurs in children's cases. Clarify this to the respondent as needed, and record the answer.</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). (BT note: Glosses tidak sadar with (pingsan); also CTX has 'setidaknya dalam kurun waktu satu hari' ('at least within one day') whereas guidance has 'paling lama dalam waktu satu hari' ('at most within one day').)

### M178. `question / Id10217 / label`
- **Item:** `question / Id10217 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10217) Did the unconsciousness start suddenly, quickly (at least within a single day)?`
- **Previous Text:** `(Id10217) Apakah kondisi tidak sadar (pingsan) dimulai secara tiba-tiba dan cepat (setidaknya dalam kurun waktu satu hari)?`
- **Blind Back-Translation (Before):** `(Id10217) Did the unconscious (fainted) condition start suddenly and quickly (at least within a period of one day)?`
- **Corrected Text:** `(Id10217) Apakah kondisi tidak sadarkan diri dimulai secara tiba-tiba dan cepat (dalam waktu paling lama satu hari)?`
- **Verified Back-Translation (After):** `(Id10217) Did the state of unconsciousness begin suddenly and rapidly (within at most one day)?`
- **Clinical / Verbal Autopsy Rationale:** Polarity/threshold inversion + fainting gloss: `'setidaknya dalam kurun waktu satu hari'` ('at least within one day') contradicts `Id10217|guidance_hint` (`'paling lama dalam waktu satu hari'`); align to `'dalam waktu paling lama satu hari'` and replace `'(pingsan)'` with `'tidak sadarkan diri'`. (BT note: 'setidaknya' means 'at least' (inverting 'within a single day / at most one day' if source means <= 1 day).) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M179. `question / Id10220 / guidance_hint`
- **Item:** `question / Id10220 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question refers to convulsions that affect the whole body, i.e. both arms and both legs, with considerable jerking, and usually subsiding in unconsciousness. In other forms, convulsions affect only one or two limbs, or sometimes only affect the eyeballs/face/clenching or chattering of teeth etc. This question refers only to convulsions affecting the whole body, so clarify this aspect, and record the response accordingly. Convulsions are rapid twitching or jerking movements of parts of the limbs or sometimes entire limbs, which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements. Appearance of such fits is indicative of certain illnesses, including epilepsy, and other diseases which cause abnormal levels of chemicals in the blood which causes fits. If necessary, demonstrate the convulsive movements of limbs (and eyeballs), and record the response accordingly. If "NO/DK/Ref", skip to Id10223.</span>`
- **Previous Text:** `<span style="color:blue">Pertanyaan ini merujuk pada kejang yang memengaruhi seluruh tubuh, yaitu kedua lengan dan kedua kaki, dengan sentakan/kelojotan yang hebat, dan biasanya mereda dengan kondisi tidak sadar (pingsan). Pada bentuk lain, kejang hanya memengaruhi satu atau dua anggota gerak, atau terkadang hanya memengaruhi bola mata/wajah/mengatupkan atau gemeletuk gigi dll. Pertanyaan ini hanya merujuk pada kejang yang memengaruhi seluruh tubuh, jadi perjelas hal ini, dan catat jawabannya dengan tepat. Kejang adalah gerakan berkedut atau menyentak cepat pada bagian anggota gerak atau terkadang seluruh anggota gerak, yang sering kali mereda dengan kondisi tidak sadar (pingsan). Istilah umum untuk kejang adalah 'step' atau ayan, dan sering kali ada istilah lokal untuk gerakan tersebut. Munculnya kejang semacam itu menunjukkan penyakit tertentu, termasuk epilepsi (ayan), dan penyakit lain yang menyebabkan kadar bahan kimia abnormal dalam darah yang memicu kejang. Jika perlu, peragakan gerakan kejang anggota tubuh (dan bola mata), dan catat jawabannya dengan tepat. Jika "TIDAK/TT/Tdk Jwb", lewati ke Id10223.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question refers to convulsions affecting the whole body, namely both arms and both legs, with violent jerking/thrashing, and usually subsiding with an unconscious (fainted [pingsan]) state. In other forms, convulsions affect only one or two limbs, or sometimes affect only eyeballs/face/clenching or grinding teeth etc. This question refers only to convulsions affecting the whole body, so clarify this, and record the answer accurately. Convulsions are rapid twitching or jerking movements in parts of limbs or sometimes entire limbs, often subsiding with an unconscious (fainted) state. Common terms for convulsions are 'step' or ayan (epilepsy), and often there are local terms for such movements. Occurrence of such convulsions indicates certain diseases, including epilepsy (ayan), and other diseases causing abnormal chemical levels in the blood that trigger convulsions. If needed, demonstrate convulsive movements of limbs (and eyeballs), and record the answer accurately. If "NO/DK [TT]/No Ans [Tdk Jwb]", skip to Id10223.</span>`
- **Corrected Text:** `<span style="color:blue">Pertanyaan ini merujuk pada kejang yang memengaruhi seluruh tubuh, yaitu kedua lengan dan kedua kaki, dengan sentakan/kelojotan yang hebat, dan biasanya mereda dengan kondisi tidak sadarkan diri. Pada bentuk lain, kejang hanya memengaruhi satu atau dua anggota gerak, atau terkadang hanya memengaruhi bola mata/wajah/mengatupkan atau gemeletuk gigi dll. Pertanyaan ini hanya merujuk pada kejang yang memengaruhi seluruh tubuh, jadi perjelas hal ini, dan catat jawabannya dengan tepat. Kejang adalah gerakan berkedut atau menyentak cepat pada bagian anggota gerak atau terkadang seluruh anggota gerak, yang sering kali mereda dengan kondisi tidak sadarkan diri. Istilah umum untuk kejang adalah 'step' atau kejang-kejang, dan sering kali ada istilah lokal untuk gerakan tersebut. Munculnya kejang semacam itu menunjukkan penyakit tertentu, termasuk epilepsi (ayan), dan penyakit lain yang menyebabkan kadar bahan kimia abnormal dalam darah yang memicu kejang. Jika perlu, peragakan gerakan kejang anggota tubuh (dan bola mata), dan catat jawabannya dengan tepat. Jika "TIDAK/Tidak tahu/Menolak menjawab", lewati ke Id10223.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question refers to convulsions affecting the whole body, namely both arms and both legs, with violent jerking/thrashing, and usually subsiding with a state of unconsciousness. In other forms, convulsions only affect one or two limbs, or sometimes only affect the eyeballs/face/clenching or chattering of teeth etc. This question only refers to convulsions affecting the whole body, so clarify this, and record the answer accordingly. Convulsions are rapid twitching or jerking movements of part of the limbs or sometimes all limbs, which often subside with a state of unconsciousness. Common terms for convulsions are 'step' or spasms/fits, and there are often local terms for those movements. The occurrence of such convulsions indicates specific diseases, including epilepsy, and other diseases that cause abnormal levels of chemicals in the blood that trigger convulsions. If necessary, demonstrate the convulsive movements of the limbs (and eyeballs), and record the answer accordingly. If "NO/Don't know/Refuse to answer", skip to Id10223.</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). Conflates acute convulsions with chronic epilepsy (`'ayan'`): cites `'ayan'` as a common term for acute convulsions (`'step' atau ayan`); reserve `'ayan'` for chronic epilepsy (`Id10136`) and use `'kejang-kejang' / 'step'` (or `'sawan'`) for acute fits. Expand opaque DK/Ref shorthand TT/Tdk Jwb. (BT note: Note: equates general convulsions ('kejang') with 'ayan' (chronic epilepsy) as a common term ('step atau ayan').)

### M180. `question / Id10220 / hint`
- **Item:** `question / Id10220 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Convulsions are rapid twitching or jerking movements of the whole body (i.e. both arms and both legs), which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements.`
- **Previous Text:** `Kejang adalah gerakan berkedut atau menyentak cepat pada seluruh tubuh (yaitu kedua lengan dan kedua kaki), yang sering kali mereda dengan kondisi tidak sadar (pingsan). Istilah umum untuk kejang adalah 'step' atau ayan, dan sering kali ada istilah lokal untuk gerakan tersebut.`
- **Blind Back-Translation (Before):** `Convulsions are rapid twitching or jerking movements of the whole body (namely both arms and both legs), which often subside with an unconscious (fainted) state. Common terms for convulsions are 'step' or epilepsy (ayan), and there are often local terms for those movements.`
- **Corrected Text:** `Kejang adalah gerakan berkedut atau menyentak cepat pada seluruh tubuh (yaitu kedua lengan dan kedua kaki), yang sering kali mereda dengan kondisi tidak sadarkan diri. Istilah umum untuk kejang adalah 'step' atau kejang-kejang, dan sering kali ada istilah lokal untuk gerakan tersebut.`
- **Verified Back-Translation (After):** `Convulsions are rapid twitching or jerking movements of the whole body (i.e. both arms and both legs), which often subside with a state of unconsciousness. Common terms for convulsions are 'step' or 'kejang-kejang' (seizures), and there are often local terms for such movements.`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). Conflates acute convulsions with chronic epilepsy (`'ayan'`): cites `'ayan'` as a common term for acute convulsions (`'step' atau ayan`); reserve `'ayan'` for chronic epilepsy (`Id10136`) and use `'kejang-kejang' / 'step'` (or `'sawan'`) for acute fits. (BT note: Says 'mereda dengan kondisi tidak sadar (pingsan)' (subsides with unconsciousness) and cites 'ayan' (epilepsy) as common term for convulsions.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M181. `question / Id10222 / guidance_hint`
- **Item:** `question / Id10222 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Loss of consciousness usually occurs after a generalised convulsion, so a positive response will confirm the occurrence, and thus help aid the diagnosis. </span>`
- **Previous Text:** `<span style="color:blue">Kondisi tidak sadar (pingsan) biasanya terjadi setelah kejang seluruh tubuh, sehingga jawaban ya akan mengonfirmasi kejadian tersebut, dan membantu menegakkan diagnosis. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">An unconscious (fainted [pingsan]) state usually occurs after generalized whole-body convulsions, so a yes answer will confirm that event, and help establish a diagnosis. </span>`
- **Corrected Text:** `<span style="color:blue">Kondisi tidak sadarkan diri biasanya terjadi setelah kejang seluruh tubuh, sehingga jawaban ya akan mengonfirmasi kejadian tersebut, dan membantu menegakkan diagnosis. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A state of unconsciousness usually occurs after a whole-body convulsion, so a yes answer will confirm that event, and help establish the diagnosis. </span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`).

### M182. `question / Id10222 / label`
- **Item:** `question / Id10222 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10222) Did (s)he become unconscious immediately after the convulsion?`
- **Previous Text:** `(Id10222) Apakah almarhum/almarhumah menjadi tidak sadar (pingsan) segera setelah kejang?`
- **Blind Back-Translation (Before):** `(Id10222) Did the deceased become unconscious (fainted) immediately after the convulsions/seizures?`
- **Corrected Text:** `(Id10222) Apakah almarhum/almarhumah menjadi tidak sadarkan diri segera setelah kejang?`
- **Verified Back-Translation (After):** `(Id10222) Did the deceased become unconscious immediately after the convulsion?`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M183. `question / Id10223 / guidance_hint`
- **Item:** `question / Id10223 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Explain to the respondent that urine problems refer to urinating a lot or not at all, and blood in the urine. This is a general question to identify if the deceased had any problems with urination. The key problems with urination that are related to specific causes of death are difficulty in passing urine, passing less or no urine for some period, increased frequency of urination, and passage of blood in the urine. Ask whether (s)he had any of these problems. If "NO/DK/Ref", skip to Id10230.</span>`
- **Previous Text:** `<span style="color:blue">Jelaskan kepada responden bahwa masalah air kencing merujuk pada buang air kencing terlalu banyak atau tidak sama sekali, dan adanya darah dalam air kencing. Ini adalah pertanyaan umum untuk mengidentifikasi apakah orang yang meninggal mengalami masalah buang air kencing. Masalah utama buang air kencing yang berkaitan dengan penyebab kematian tertentu adalah kesulitan buang air kencing, buang air kencing lebih sedikit atau tidak keluar air kencing sama sekali selama beberapa waktu, frekuensi buang air kencing meningkat, dan keluarnya darah dalam air kencing. Tanyakan apakah almarhum/almarhumah mengalami salah satu dari masalah ini. Jika "TIDAK/TT/Tdk Jwb", lewati ke Id10230.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Explain to the respondent that urine problems refer to passing urine too much or not at all, and presence of blood in the urine. This is a general question to identify whether the deceased person experienced problems passing urine. The main urine problems related to specific causes of death are difficulty passing urine, passing less urine or passing no urine at all for some time, increased frequency of passing urine, and passing blood in the urine. Ask whether the deceased experienced any of these problems. If "NO/DK [TT]/No Ans [Tdk Jwb]", skip to Id10230.</span>`
- **Corrected Text:** `<span style="color:blue">Jelaskan kepada responden bahwa masalah air kencing merujuk pada buang air kencing terlalu banyak atau tidak sama sekali, dan adanya darah dalam air kencing. Ini adalah pertanyaan umum untuk mengidentifikasi apakah orang yang meninggal mengalami masalah buang air kencing. Masalah utama buang air kencing yang berkaitan dengan penyebab kematian tertentu adalah kesulitan buang air kencing, buang air kencing lebih sedikit atau tidak keluar air kencing sama sekali selama beberapa waktu, frekuensi buang air kencing meningkat, dan keluarnya darah dalam air kencing. Tanyakan apakah almarhum/almarhumah mengalami salah satu dari masalah ini. Jika "TIDAK/Tidak tahu/Menolak menjawab", lewati ke Id10230.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Explain to the respondent that urine problems refer to urinating too much or not at all, and the presence of blood in the urine. This is a general question to identify whether the deceased person experienced urination problems. The main urination problems related to specific causes of death are difficulty urinating, urinating less or passing no urine at all for some time, increased urination frequency, and passing blood in the urine. Ask whether the deceased experienced any of these problems. If "NO/Don't know/Refuse to answer", skip to Id10230.</span>`
- **Clinical / Verbal Autopsy Rationale:** Expand opaque DK/Ref shorthand TT/Tdk Jwb.

### M184. `question / Id10227 / guidance_hint`
- **Item:** `question / Id10227 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Disorders of the skin are sometimes observed during the illness preceding death. These could have been in the form of sores or ulcers, or blisters, or infected or “septic” wounds, and could be associated with chronic ill health. In adolescents and adults, they may initially appear as blisters or raised patches of skin with fluid in them. In adults/elderly, there may be pressure sores on the back as a result of a long-standing bed ridden state. Clarify these points with the respondent, and record the response accordingly. There may be local terms to describe it. Ensure that the local terms are included in the translated version of the questionnaire, and use the local terms to probe. If "NO/DK/Ref", skip to Id10233.</span>`
- **Previous Text:** `<span style="color:blue">Gangguan pada kulit terkadang terlihat selama penyakit sebelum kematian. Hal ini bisa berupa luka lecet atau borok, lenting (kulit melepuh), atau luka yang terinfeksi ("bernanah"), dan bisa berhubungan dengan kondisi sakit yang menahun. Pada remaja dan dewasa, awalnya mungkin muncul sebagai lenting atau bercak kulit yang menonjol berisi cairan. Pada orang dewasa/lansia, mungkin terdapat luka lecet akibat tekanan (dekubitus) di punggung karena terlalu lama berbaring di tempat tidur. Jelaskan hal-hal ini kepada responden, dan catat jawabannya dengan tepat. Mungkin ada istilah lokal untuk menggambarkannya. Pastikan istilah lokal digunakan untuk menggali informasi lebih lanjut. Jika "TIDAK/Tidak Tahu/Menolak", lewati ke Id10233.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Skin disorders are sometimes seen during the illness prior to death. These may take the form of abrasions/grazes or ulcers (sores), vesicles (blistered skin), or infected wounds ("festering/purulent"), and may be related to a chronic illness condition. In adolescents and adults, they may initially appear as vesicles/blisters or raised skin patches filled with fluid. In adults/elderly people, there may be pressure sores (decubitus/bedsores) on the back due to lying in bed too long. Explain these things to the respondent, and record the answer accurately. There may be local terms to describe it. Make sure local terms are used to probe for further information. If "NO/Don't Know/Refused", skip to Id10233.</span>`
- **Corrected Text:** `<span style="color:blue">Gangguan pada kulit terkadang terlihat selama penyakit sebelum kematian. Hal ini bisa berupa luka terbuka atau borok, lenting (kulit melepuh), atau luka yang terinfeksi ("bernanah"), dan bisa berhubungan dengan kondisi sakit yang menahun. Pada remaja dan dewasa, awalnya mungkin muncul sebagai lenting atau bercak kulit yang menonjol berisi cairan. Pada orang dewasa/lansia, mungkin terdapat luka terbuka akibat tekanan (dekubitus) di punggung karena terlalu lama berbaring di tempat tidur. Jelaskan hal-hal ini kepada responden, dan catat jawabannya dengan tepat. Mungkin ada istilah lokal untuk menggambarkannya. Pastikan istilah lokal digunakan untuk menggali informasi lebih lanjut. Jika "TIDAK/Tidak Tahu/Menolak", lewati ke Id10233.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Skin disorders are sometimes seen during the illness before death. These can be open wounds or ulcers/sores, blisters (blistering skin), or infected wounds ("pus-filled"), and may be related to a chronic illness condition. In adolescents and adults, initially it may appear as blisters or raised skin patches filled with fluid. In adults/elderly, there may be open pressure sores (decubitus ulcers) on the back due to lying in bed for too long. Explain these things to the respondent, and record the answer accurately. There may be local terms to describe them. Make sure local terms are used to probe for further information. If "NO/Don't Know/Refused", skip to Id10233.</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register inaccuracy: translates `'sores'` as `'luka lecet'` (superficial scrapes/abrasions/chafing) instead of non-healing skin sores/open wounds (`'luka terbuka'` / `'koreng'`).

### M185. `question / Id10227 / hint`
- **Item:** `question / Id10227 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Ulcers and sores refer to breaking of the skin or mucous membranes that are slow to heal or keep returning.`
- **Previous Text:** `Borok dan luka lecet mengacu pada terkelupas atau terbukanya kulit atau selaput lendir yang lambat sembuh atau terus kambuh.`
- **Blind Back-Translation (Before):** `Ulcers and chafing/abrasion sores refer to peeling or opening of the skin or mucous membrane that is slow to heal or keeps recurring.`
- **Corrected Text:** `Borok dan luka terbuka mengacu pada terkelupas atau terbukanya kulit atau selaput lendir yang lambat sembuh atau terus kambuh.`
- **Verified Back-Translation (After):** `Ulcers and open sores refer to peeling or opening of the skin or mucous membranes that is slow to heal or keeps recurring.`
- **Clinical / Verbal Autopsy Rationale:** Clinical register inaccuracy: translates `'sores'` as `'luka lecet'` (superficial scrapes/abrasions/chafing) instead of non-healing skin sores/open wounds (`'luka terbuka'` / `'koreng'`).

### M186. `question / Id10227 / label`
- **Item:** `question / Id10227 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10227) Did (s)he have ulcers or sores anywhere else on the body?`
- **Previous Text:** `(Id10227) Apakah dia memiliki borok atau luka lecet di bagian tubuh lainnya?`
- **Blind Back-Translation (Before):** `(Id10227) Did he/she have ulcers/sores or abrasions/scrapes on other parts of the body?`
- **Corrected Text:** `(Id10227) Apakah dia memiliki borok atau luka terbuka di bagian tubuh lainnya?`
- **Verified Back-Translation (After):** `(Id10227) Did they have ulcers or open sores on any other part of the body?`
- **Clinical / Verbal Autopsy Rationale:** Clinical register inaccuracy: translates `'sores'` as `'luka lecet'` (superficial scrapes/abrasions/chafing) instead of non-healing skin sores/open wounds (`'luka terbuka'` / `'koreng'`). (BT note: 'luka lecet' means abrasion/scrape/chafing (check if source has 'pits' rather than abrasions).) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M187. `question / Id10229 / guidance_hint`
- **Item:** `question / Id10229 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Sores sometimes appear initially as tiny bubbles on the skin, called blisters. “Blisters” are raised skin that contains fluid. Such blisters may be observed in infants or young children, along with fever. Often, the clear fluid changes into pus. In other instances, the chronic pressure sore may get infected and be filled with pus. </span>`
- **Previous Text:** `<span style="color:blue">Luka terkadang awalnya muncul sebagai gelembung kecil di kulit yang disebut lenting (melepuh). "Lenting" adalah kulit menonjol yang berisi cairan. Lenting seperti ini dapat terlihat pada bayi atau anak kecil, disertai dengan demam. Sering kali, cairan bening tersebut berubah menjadi nanah. Pada kasus lain, luka lecet akibat tekanan yang sudah menahun dapat terinfeksi dan berisi nanah. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Sores sometimes initially appear as small bubbles on the skin called vesicles (blisters). "Vesicles" (lenting) are raised skin containing fluid. Vesicles like this may be seen in infants or young children, accompanied by fever. Often, that clear fluid turns into pus. In other cases, chronic pressure sores may become infected and contain pus. </span>`
- **Corrected Text:** `<span style="color:blue">Luka terkadang awalnya muncul sebagai gelembung kecil di kulit yang disebut lenting (melepuh). "Lenting" adalah kulit menonjol yang berisi cairan. Lenting seperti ini dapat terlihat pada bayi atau anak kecil, disertai dengan demam. Sering kali, cairan bening tersebut berubah menjadi nanah. Pada kasus lain, luka terbuka akibat tekanan yang sudah menahun dapat terinfeksi dan berisi nanah. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Wounds/sores sometimes initially appear as small bubbles on the skin called blisters (blistering). A "blister" is raised skin filled with fluid. Blisters like this can be seen in infants or young children, accompanied by fever. Often, the clear fluid turns into pus. In other cases, chronic pressure open sores can become infected and filled with pus. </span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register inaccuracy: translates `'sores'` as `'luka lecet'` (superficial scrapes/abrasions/chafing) instead of non-healing skin sores/open wounds (`'luka terbuka'` / `'koreng'`).

### M188. `question / Id10229 / label`
- **Item:** `question / Id10229 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10229) Did the ulcers or sores  have pus?`
- **Previous Text:** `(Id10229) Apakah luka (borok) atau lecet tersebut bernanah?`
- **Blind Back-Translation (Before):** `(Id10229) Did those wounds (ulcers/sores) or abrasions have pus?`
- **Corrected Text:** `(Id10229) Apakah luka (borok) atau luka terbuka tersebut bernanah?`
- **Verified Back-Translation (After):** `(Id10229) Were the sores (ulcers) or open wounds discharging pus / pus-filled?`
- **Clinical / Verbal Autopsy Rationale:** Clinical register inaccuracy: translates `'sores'` as `'luka lecet'` (superficial scrapes/abrasions/chafing) instead of non-healing skin sores/open wounds (`'luka terbuka'` / `'koreng'`). (BT note: 'lecet' = abrasion/scrape.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M189. `question / Id10230 / label`
- **Item:** `question / Id10230 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10230) Did (s)he have an ulcer on the foot?`
- **Previous Text:** `(Id10230) Apakah almarhum/ah memiliki luka (borok) di kaki?`
- **Blind Back-Translation (Before):** `(Id10230) Did the deceased have a wound (ulcer/sore) on the foot/leg?`
- **Corrected Text:** `(Id10230) Apakah orang yang meninggal memiliki luka (borok) di kaki?`
- **Verified Back-Translation (After):** `(Id10230) Did the deceased person have sores (ulcers) on the foot/leg?`
- **Clinical / Verbal Autopsy Rationale:** Uses written shorthand `'almarhum/ah'` or `'almarhum(ah)'` awkward when read aloud; replace with spoken `'almarhum/almarhumah'` or `'orang yang meninggal'`. (BT note: kaki = foot or leg; uses 'almarhum/ah'.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M190. `question / Id10232_b / constraint_message`
- **Item:** `question / Id10232_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `Kemungkinan jawaban kurang dari 60 bulan. Jika jawaban lebih dari 60, pastikan kembali jawabannya dan masukkan 60.`
- **Blind Back-Translation (Before):** `Likely answer is less than 60 months. If the answer is more than 60, re-confirm the answer and enter 60.`
- **Corrected Text:** `Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60, konfirmasikan jawaban tersebut dan masukkan 60.`
- **Verified Back-Translation (After):** `The answer is likely under 60 months. If the answer is more than 60, confirm that answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (5x question|constraint_message, 2 variants): standardize to single canonical Indonesian phrasing (`Jawaban kemungkinan di bawah 60 bulan. Jika jawaban lebih dari 60, konfirmasikan...`).

### M191. `question / Id10234 / constraint_message`
- **Item:** `question / Id10234 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value between 0 and 99.  If response was greater than 98 days, confirm the response and enter 98.`
- **Previous Text:** `Masukkan nilai antara 0 dan 99. Jika jawaban lebih dari 98 hari, konfirmasi jawaban tersebut dan masukkan 98.`
- **Blind Back-Translation (Before):** `Enter a value between 0 and 99. If the answer is more than 98 days, confirm that answer and enter 98.`
- **Corrected Text:** `Masukkan nilai antara 0 dan 99. Jika jawaban lebih dari 98 hari, konfirmasikan kembali jawaban tersebut lalu masukkan 98.`
- **Verified Back-Translation (After):** `Enter a value between 0 and 99. If the answer is more than 98 days, confirm that answer again and then enter 98.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|constraint_message, 2 variants): standardize to single canonical Indonesian phrasing (`Masukkan nilai antara 0 dan 99. Jika jawaban lebih dari 98 hari, konfirmasikan k...`).

### M192. `question / Id10234 / hint`
- **Item:** `question / Id10234 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the skin rash last for less than 1 week (interviewer to enter 6 days), or for at least 1 week (interviewer to enter 8 days)? . Less than 1 day or 24 hours = 0 days; 1 week=7 days; 1 month=30 days. Enter "99" for "don't know." Enter "88" for "refuse."`
- **Previous Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah ruam kulit berlangsung kurang dari 1 minggu (pewawancara memasukkan 6 hari), atau setidaknya 1 minggu (pewawancara memasukkan 8 hari)? . Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari; 1 bulan = 30 hari. Masukkan "99" untuk "tidak tahu." Masukkan "88" untuk "menolak."`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask: Did the skin rash last less than 1 week (interviewer enters 6 days), or at least 1 week (interviewer enters 8 days)? . Less than 1 day or 24 hours = 0 days; 1 week = 7 days; 1 month = 30 days. Enter "99" for "don't know." Enter "88" for "refuse."`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah ruam kulit berlangsung kurang dari 1 minggu (pewawancara memasukkan 6 hari), atau setidaknya 1 minggu (pewawancara memasukkan 8 hari)? Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari; 1 bulan = 30 hari. Masukkan "99" untuk "tidak tahu." Masukkan "88" untuk "menolak."`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the skin rash last less than 1 week (interviewer enters 6 days), or at least 1 week (interviewer enters 8 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days; 1 month = 30 days. Enter "99" for "don't know." Enter "88" for "refused."`
- **Clinical / Verbal Autopsy Rationale:** Stray copied punctuation artifact (`'? .'` / `')?.` / `':.'` / `';.'`); clean punctuation. (BT note: Has stray '? .' punctuation.)

### M193. `question / Id10248_a / constraint_message`
- **Item:** `question / Id10248_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyatakan waktu dalam bulan`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 5 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam h...`).

### M194. `question / Id10248_b / label`
- **Item:** `question / Id10248_b / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10248_b) [Enter how long (s)he had puffiness of the face in months]:`
- **Previous Text:** `(Id10248_b) [Masukkan berapa lama bengkak pada wajahnya berlangsung dalam hitungan bulan]:`
- **Blind Back-Translation (Before):** `(Id10248_b) [Enter for how long the swelling of his/her face lasted in months]:`
- **Corrected Text:** `(Id10248_b) [Masukkan berapa lama sembap pada wajahnya berlangsung dalam hitungan bulan]:`
- **Verified Back-Translation (After):** `(Id10248_b) [Enter how long the puffiness/swelling on their face lasted in months]:`
- **Clinical / Verbal Autopsy Rationale:** Terminology drift within face-puffiness series: switches from `'sembap pada wajah'` (`Id10247`, `Id10248_a`, `Id10248`) to generic `'bengkak pada wajah'`; standardize to `'sembap pada wajah'`.

### M195. `question / Id10248_units / guidance_hint`
- **Item:** `question / Id10248_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The duration of puffiness of the face before death is important, to understand the presence of chronic kidney disease. The patient may have been under treatment, in which case the puffiness could have been off and on over several months. Ask and record the duration of puffiness of face during the terminal illness. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 60 months. If the response given was greater than 60 months, confirm the response, and enter “60”. If the respondent can’t recall the duration, prompt and record according to what is medically relevant to capture. If the puffiness of the face lasted: </span>
<span style="color:blue">● for less than 1 week - interviewer to enter 6 days;</span>
<span style="color:blue">● for at least 1 week – interviewer to enter 8 days.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">Durasi bengkak pada wajah sebelum kematian penting diketahui untuk memahami adanya penyakit ginjal kronis. Pasien mungkin telah menjalani pengobatan, sehingga bengkak bisa saja hilang timbul selama beberapa bulan. Tanyakan dan catat durasi bengkak pada wajah selama penyakit terakhirnya. Pilih satuan yang paling sesuai dengan jawaban – hari atau bulan. Jawaban yang valid adalah antara 0–30 hari atau 1–60 bulan. Untuk kurang dari 1 hari atau 24 jam, masukkan “0” hari. Gunakan 1 minggu = 7 hari. Jawaban kemungkinan kurang dari 60 bulan. Jika jawaban yang diberikan lebih dari 60 bulan, konfirmasikan jawaban tersebut, dan masukkan “60”. Jika responden tidak dapat mengingat durasinya, berikan arahan dan catat sesuai dengan yang relevan secara medis. Jika bengkak pada wajah berlangsung: </span>
<span style="color:blue">● kurang dari 1 minggu - pewawancara memasukkan 6 hari;</span>
<span style="color:blue">● setidaknya 1 minggu – pewawancara memasukkan 8 hari.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The duration of facial swelling prior to death is important to know in order to understand the presence of chronic kidney disease. The patient may have undergone treatment, so swelling could have come and gone intermittently over several months. Ask and record the duration of facial swelling during their final illness. Select the unit most appropriate to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely answer is less than 60 months. If the given answer is more than 60 months, confirm that answer, and enter “60”. If the respondent cannot recall the duration, prompt and record according to what is medically relevant. If facial swelling lasted: </span>
<span style="color:blue">● less than 1 week - interviewer enters 6 days;</span>
<span style="color:blue">● at least 1 week – interviewer enters 8 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Durasi sembap pada wajah sebelum kematian penting diketahui untuk memahami adanya penyakit ginjal kronis. Pasien mungkin telah menjalani pengobatan, sehingga sembap bisa saja hilang timbul selama beberapa bulan. Tanyakan dan catat durasi sembap pada wajah selama penyakit terakhirnya. Pilih satuan yang paling sesuai dengan jawaban – hari atau bulan. Jawaban yang valid adalah antara 0–30 hari atau 1–60 bulan. Untuk kurang dari 1 hari atau 24 jam, masukkan “0” hari. Gunakan 1 minggu = 7 hari. Jawaban kemungkinan kurang dari 60 bulan. Jika jawaban yang diberikan lebih dari 60 bulan, konfirmasikan jawaban tersebut, dan masukkan “60”. Jika responden tidak dapat mengingat durasinya, berikan arahan dan catat sesuai dengan yang relevan secara medis. Jika sembap pada wajah berlangsung: </span>
<span style="color:blue">● kurang dari 1 minggu - pewawancara memasukkan 6 hari;</span>
<span style="color:blue">● setidaknya 1 minggu – pewawancara memasukkan 8 hari.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The duration of facial puffiness/swelling before death is important to know to understand the presence of chronic kidney disease. The patient may have undergone treatment, so the puffiness may have come and gone over several months. Ask and record the duration of facial puffiness during their final illness. Select the unit that best matches the answer – days or months. Valid answers are between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. The answer is likely less than 60 months. If the answer given is more than 60 months, confirm that answer, and enter “60”. If the respondent cannot remember the duration, give guidance and record according to what is medically relevant. If the facial puffiness lasted: </span>
<span style="color:blue">● less than 1 week - interviewer enters 6 days;</span>
<span style="color:blue">● at least 1 week – interviewer enters 8 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Terminology drift within face-puffiness series: switches from `'sembap pada wajah'` (`Id10247`, `Id10248_a`, `Id10248`) to generic `'bengkak pada wajah'`; standardize to `'sembap pada wajah'`.

### M196. `question / Id10248_units / hint`
- **Item:** `question / Id10248_units / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the puffiness of the face last for less than 1 week (interviewer to enter 6 days), or for at least 1 week (interviewer to enter 8 days)?  Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah bengkak pada wajah berlangsung kurang dari 1 minggu (pewawancara memasukkan 6 hari), atau setidaknya 1 minggu (pewawancara memasukkan 8 hari)? Masukkan 1 satuan saja: 0-30 hari atau 1-60 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask: Did the swelling on the face last less than 1 week (interviewer enters 6 days), or at least 1 week (interviewer enters 8 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah sembap pada wajah berlangsung kurang dari 1 minggu (pewawancara memasukkan 6 hari), atau setidaknya 1 minggu (pewawancara memasukkan 8 hari)? Masukkan 1 satuan saja: 0-30 hari atau 1-60 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the facial puffiness last less than 1 week (interviewer enters 6 days), or at least 1 week (interviewer enters 8 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Terminology drift within face-puffiness series: switches from `'sembap pada wajah'` (`Id10247`, `Id10248_a`, `Id10248`) to generic `'bengkak pada wajah'`; standardize to `'sembap pada wajah'`.

### M197. `question / Id10248_units / label`
- **Item:** `question / Id10248_units / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10248_units) How long did (s)he have puffiness of the face?`
- **Previous Text:** `(Id10248_units) Berapa lama almarhum/almarhumah mengalami bengkak pada wajah?`
- **Blind Back-Translation (Before):** `(Id10248_units) For how long did the deceased have swelling of the face?`
- **Corrected Text:** `(Id10248_units) Berapa lama almarhum/almarhumah mengalami sembap pada wajah?`
- **Verified Back-Translation (After):** `(Id10248_units) How long did the deceased experience puffiness/swelling on the face?`
- **Clinical / Verbal Autopsy Rationale:** Terminology drift within face-puffiness series: switches from `'sembap pada wajah'` (`Id10247`, `Id10248_a`, `Id10248`) to generic `'bengkak pada wajah'`; standardize to `'sembap pada wajah'`.

### M198. `question / Id10250_a / constraint_message`
- **Item:** `question / Id10250_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk melaporkan waktu dalam bulan`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to report the time in months`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 5 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam h...`).

### M199. `question / Id10250_units / guidance_hint`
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
<span style="color:blue">Lama terjadinya penumpukan cairan penting untuk memahami kronisitas dan tingkat keparahan kondisi tersebut. Kondisi ini bisa hilang timbul, terutama jika almarhum/almarhumah menerima pengobatan untuk kondisi tersebut. Gali informasi secara saksama dan catat jumlah hari terjadinya pergelangan kaki bengkak selama penyakit terakhir. Pilih satuan yang paling sesuai dengan jawaban – hari atau bulan. Jawaban yang valid adalah antara 0–30 hari atau 1–60 bulan. Untuk kurang dari 1 hari atau 24 jam, masukkan “0” hari. Gunakan 1 minggu = 7 hari. Jawaban kemungkinan kurang dari 60 bulan. Jika jawaban yang diberikan lebih dari 60 bulan, konfirmasikan jawaban tersebut, dan masukkan “60”. Jika responden tidak dapat mengingat durasi pastinya, berikan arahan dan catat sesuai dengan apa yang relevan secara medis. Jika bengkak berlangsung:</span>
<span style="color:blue">● selama kurang dari 3 hari - pewawancara memasukkan 2 hari;</span>
<span style="color:blue">● selama lebih dari 3 hari – pewawancara memasukkan 4 hari.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The duration of fluid accumulation is important for understanding the chronicity and severity of the condition. This condition can be intermittent, especially if the deceased received treatment for that condition. Probe carefully and record the number of days swollen ankles occurred during the final illness. Select the unit most appropriate to the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely answer is less than 60 months. If the given answer is more than 60 months, confirm that answer, and enter “60”. If the respondent cannot recall the exact duration, prompt and record according to what is medically relevant. If swelling lasted:</span>
<span style="color:blue">● for less than 3 days - interviewer enters 2 days;</span>
<span style="color:blue">● for more than 3 days – interviewer enters 4 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Lama terjadinya penumpukan cairan penting untuk memahami kronisitas dan tingkat keparahan kondisi tersebut. Kondisi ini bisa hilang timbul, terutama jika almarhum/almarhumah menerima pengobatan untuk kondisi tersebut. Gali informasi secara saksama dan catat jumlah hari terjadinya pergelangan kaki bengkak selama penyakit terakhir. Pilih satuan yang paling sesuai dengan jawaban – hari atau bulan. Jawaban yang valid adalah antara 0–30 hari atau 1–60 bulan. Untuk kurang dari 1 hari atau 24 jam, masukkan “0” hari. Gunakan 1 minggu = 7 hari. Jawaban kemungkinan kurang dari 60 bulan. Jika jawaban yang diberikan lebih dari 60 bulan, konfirmasikan jawaban tersebut, dan masukkan “60”. Jika responden tidak dapat mengingat durasi pastinya, berikan arahan dan catat sesuai dengan apa yang relevan secara medis. Jika bengkak berlangsung:</span>
<span style="color:blue">● selama kurang dari 3 hari - pewawancara memasukkan 2 hari;</span>
<span style="color:blue">● setidaknya selama 3 hari – pewawancara memasukkan 4 hari.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The duration of fluid accumulation is important to understand the chronicity and severity of the condition. This condition can come and go, especially if the deceased received treatment for the condition. Probe carefully and record the number of days swollen ankles occurred during the final illness. Select the unit that best matches the answer – days or months. Valid answers are between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. The answer is likely less than 60 months. If the answer given is more than 60 months, confirm that answer, and enter “60”. If the respondent cannot remember the exact duration, give guidance and record according to what is medically relevant. If the swelling lasted:</span>
<span style="color:blue">● for less than 3 days - interviewer enters 2 days;</span>
<span style="color:blue">● for at least 3 days – interviewer enters 4 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'kurang dari 3 hari'` (<3 days) vs `'lebih dari 3 hari'` (>3 days), leaving exact 3 days excluded; change upper branch to `'setidaknya 3 hari'` (>=3 days). (BT note: Note boundary gap: < 3 days vs > 3 days (excludes exact 3 days / 'setidaknya 3 hari').)

### M200. `question / Id10250_units / hint`
- **Item:** `question / Id10250_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the swelling last for less than 3 days (interviewer to enter 2 days), or for more than 3 days (interviewer to enter 4 days)?  Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `Jika responden tidak dapat menjawab, beri arahan: Apakah bengkak berlangsung selama kurang dari 3 hari (pewawancara memasukkan 2 hari), atau selama lebih dari 3 hari (pewawancara memasukkan 4 hari)? Masukkan 1 satuan saja: 0-30 hari atau 1-60 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, give guidance: Did the swelling last for less than 3 days (interviewer enters 2 days), or for more than 3 days (interviewer enters 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah bengkak berlangsung selama kurang dari 3 hari (pewawancara memasukkan 2 hari), atau setidaknya selama 3 hari (pewawancara memasukkan 4 hari)? Masukkan 1 satuan saja: 0-30 hari atau 1-60 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the swelling last for less than 3 days (interviewer enters 2 days), or for at least 3 days (interviewer enters 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'kurang dari 3 hari'` (<3 days) vs `'lebih dari 3 hari'` (>3 days), leaving exact 3 days excluded; change upper branch to `'setidaknya 3 hari'` (>=3 days). (BT note: Literally 'kurang dari 3 hari' (<3) vs 'lebih dari 3 hari' (>3), omitting exact 3 days.)

### M201. `question / Id10262 / label`
- **Item:** `question / Id10262 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262) For how many days before death did (s)he have difficulty swallowing?`
- **Previous Text:** `(Id10262) Berapa hari sebelum kematian dia mengalami kesulitan menelan?`
- **Blind Back-Translation (Before):** `(Id10262) How many days before death did he/she experience difficulty swallowing?`
- **Corrected Text:** `(Id10262) Selama berapa hari sebelum kematian dia mengalami kesulitan menelan?`
- **Verified Back-Translation (After):** `(Id10262) For how many days before death did they experience difficulty swallowing?`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10262_units` asks duration (`'Berapa lama ... mengalami kesulitan atau nyeri saat menelan?'`), whereas `'berapa hari/bulan sebelum kematian...'` without `'selama'` reads as onset ('how long before death'). Add `'selama'`. (BT note: 'Berapa hari sebelum kematian' without 'Selama' reads as onset before death rather than duration.)

### M202. `question / Id10262_a / constraint_message`
- **Item:** `question / Id10262_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk melaporkan waktu dalam bulan`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to report the time in months`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 5 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam h...`).

### M203. `question / Id10262_a / label`
- **Item:** `question / Id10262_a / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262_a) [Enter how long before death (s)he had difficulty or pain in swallowing in days]:`
- **Previous Text:** `(Id10262_a) [Masukkan berapa hari sebelum kematian dia mengalami kesulitan atau nyeri (sakit) saat menelan]:`
- **Blind Back-Translation (Before):** `(Id10262_a) [Enter how many days before death he/she experienced difficulty or pain (ache) when swallowing]:`
- **Corrected Text:** `(Id10262_a) [Masukkan selama berapa hari sebelum kematian dia mengalami kesulitan atau nyeri (sakit) saat menelan]:`
- **Verified Back-Translation (After):** `(Id10262_a) [Enter for how many days before death they experienced difficulty or pain (ache) when swallowing]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10262_units` asks duration (`'Berapa lama ... mengalami kesulitan atau nyeri saat menelan?'`), whereas `'berapa hari/bulan sebelum kematian...'` without `'selama'` reads as onset ('how long before death'). Add `'selama'`. (BT note: 'berapa hari sebelum kematian' without 'selama' reads as onset before death rather than duration (mismatch with Id10262_units).)

### M204. `question / Id10262_b / label`
- **Item:** `question / Id10262_b / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10262_b) [Enter how long before death (s)he had difficulty or pain in swallowing in months]:`
- **Previous Text:** `(Id10262_b) [Masukkan berapa bulan sebelum kematian dia mengalami kesulitan atau nyeri (sakit) saat menelan]:`
- **Blind Back-Translation (Before):** `(Id10262_b) [Enter how many months before death he/she experienced difficulty or pain (ache) when swallowing]:`
- **Corrected Text:** `(Id10262_b) [Masukkan selama berapa bulan sebelum kematian dia mengalami kesulitan atau nyeri (sakit) saat menelan]:`
- **Verified Back-Translation (After):** `(Id10262_b) [Enter for how many months before death they experienced difficulty or pain (ache) when swallowing]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset mismatch: `Id10262_units` asks duration (`'Berapa lama ... mengalami kesulitan atau nyeri saat menelan?'`), whereas `'berapa hari/bulan sebelum kematian...'` without `'selama'` reads as onset ('how long before death'). Add `'selama'`. (BT note: 'berapa bulan sebelum kematian' without 'selama' reads as onset before death rather than duration (mismatch with Id10262_units).)

### M205. `question / Id10262_units / hint`
- **Item:** `question / Id10262_units / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the difficulty or pain in swallowing last for less than 1 week (interviewer to enter 6 days), or for at least 1 week (interviewer to enter 8 days)?`
- **Previous Text:** `Jika responden tidak dapat menjawab, berikan petunjuk: Apakah kesulitan atau nyeri (sakit) saat menelan berlangsung kurang dari 1 minggu (pewawancara memasukkan 6 hari), atau setidaknya 1 minggu (pewawancara memasukkan 8 hari)?`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, give a prompt: Did difficulty or pain (ache) when swallowing last less than 1 week (interviewer enters 6 days), or at least 1 week (interviewer enters 8 days)?`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah kesulitan atau nyeri (sakit) saat menelan berlangsung kurang dari 1 minggu (pewawancara memasukkan 6 hari), atau setidaknya 1 minggu (pewawancara memasukkan 8 hari)?`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the difficulty or pain (ache) when swallowing last less than 1 week (interviewer enters 6 days), or at least 1 week (interviewer enters 8 days)?`
- **Clinical / Verbal Autopsy Rationale:** Fallback prompt outer-frame drift: uses `'beri arahan:'` / `'berikan petunjuk:'` instead of canonical spoken `'tanyakan:'` used across 21/31 fallback hints.

### M206. `question / Id10267 / guidance_hint`
- **Item:** `question / Id10267 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">In older children with black coloured hair, a change in the hair colour to red, dull brown or yellow is indicative of moderate to advanced malnutrition. This may occur in conjunction with other symptoms such as thinness, wasting, and infections. </span>`
- **Previous Text:** `<span style="color:blue">Pada anak yang lebih tua dengan rambut berwarna hitam, perubahan warna rambut menjadi merah, cokelat kusam, atau kuning menunjukkan malnutrisi (kurang gizi) tingkat sedang hingga lanjut. Hal ini dapat terjadi bersamaan dengan gejala lain seperti kurus, kurus kering (wasting), dan infeksi. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In older children with black hair, hair color changing to red, dull brown, or yellow indicates moderate to advanced malnutrition (undernutrition). This can occur alongside other symptoms such as thinness, severe emaciation (wasting), and infection. </span>`
- **Corrected Text:** `<span style="color:blue">Pada anak yang lebih tua dengan rambut berwarna hitam, perubahan warna rambut menjadi merah, cokelat kusam, atau kuning menunjukkan malnutrisi (kurang gizi) tingkat sedang hingga lanjut. Hal ini dapat terjadi bersamaan dengan gejala lain seperti kurus, kurus kering, dan infeksi. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In older children with black-colored hair, hair color change to red, dull brown, or yellow indicates moderate to advanced malnutrition (undernutrition). This can occur together with other symptoms such as thinness, wasting/emaciation, and infection. </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English parenthetical `'(wasting)'` after `'kurus kering'`. (BT note: Contains parenthetical English '(wasting)'.)

### M207. `question / Id10268 / guidance_hint`
- **Item:** `question / Id10268 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Long term deficiency of the blood results in a pale, whitish appearance of the lips, tongue, and eye sac. Sometimes it is referred to as thinning of blood. This can be due to chronic blood loss, destruction or decreased production of blood due to infection of cancer. Pale appearance could be recognized and recalled by respondents.</span>`
- **Previous Text:** `<span style="color:blue">Kekurangan darah jangka panjang menyebabkan bibir, lidah, dan kantung mata tampak pucat keputihan. Terkadang hal ini disebut sebagai darah encer atau kurang darah. Hal ini dapat disebabkan oleh kehilangan darah kronis, penghancuran atau penurunan produksi darah akibat infeksi atau kanker. Tampilan pucat dapat dikenali dan diingat oleh responden.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Long-term lack of blood causes the lips, tongue, and under-eye areas to appear pale whitish. Sometimes this is referred to as thin/watery blood or low blood. This can be caused by chronic blood loss, destruction or decreased production of blood due to infection or cancer. A pale appearance can be recognized and recalled by respondents.</span>`
- **Corrected Text:** `<span style="color:blue">Kekurangan darah jangka panjang menyebabkan bibir, lidah, dan kelopak mata bagian dalam tampak pucat keputihan. Terkadang hal ini disebut sebagai darah encer atau kurang darah. Hal ini dapat disebabkan oleh kehilangan darah kronis, penghancuran atau penurunan produksi darah akibat infeksi atau kanker. Tampilan pucat dapat dikenali dan diingat oleh responden.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Long-term lack of blood causes the lips, tongue, and inner eyelids to look whitish pale. Sometimes this is referred to as thin blood or lack of blood. This can be caused by chronic blood loss, destruction or decreased production of blood due to infection or cancer. A pale appearance can be recognized and remembered by the respondent.</span>`
- **Clinical / Verbal Autopsy Rationale:** Anatomical pallor imprecision: `'kantung mata'` means under-eye bags rather than the conjunctival `'eye sac'` (`'kelopak mata bagian dalam'` = inner lower eyelids, as used in `Id10401|guidance_hint`). [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M208. `question / Id10268 / hint`
- **Item:** `question / Id10268 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Long term deficiency of the blood results in a pale, whitish appearance of the lips, tongue, and eye sac. Sometime it is referred to as thinning or lack of blood, or pallor.`
- **Previous Text:** `Kekurangan darah jangka panjang menyebabkan bibir, lidah, dan kantung mata tampak pucat keputihan. Terkadang hal ini disebut sebagai darah encer atau kurang darah, atau pucat.`
- **Blind Back-Translation (Before):** `Long-term blood deficiency causes the lips, tongue, and eye bags/lower eyelids to look whitish pale. Sometimes this is called thin blood or lack of blood, or pale.`
- **Corrected Text:** `Kekurangan darah jangka panjang menyebabkan bibir, lidah, dan kelopak mata bagian dalam tampak pucat keputihan. Terkadang hal ini disebut sebagai darah encer atau kurang darah, atau pucat.`
- **Verified Back-Translation (After):** `Long-term lack of blood causes the lips, tongue, and inner eyelids to look whitish pale. Sometimes this is referred to as thin blood or lack of blood, or pale.`
- **Clinical / Verbal Autopsy Rationale:** Anatomical pallor imprecision: `'kantung mata'` means under-eye bags rather than the conjunctival `'eye sac'` (`'kelopak mata bagian dalam'` = inner lower eyelids, as used in `Id10401|guidance_hint`). (BT note: Uses 'kantung mata' (eye bags) for lower eyelids/conjunctiva.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M209. `question / Id10268 / label`
- **Item:** `question / Id10268 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10268)  Did (s)he look pale or have pale palms, eyes or nail beds?`
- **Previous Text:** `(Id10268)  Apakah almarhum/almarhumah terlihat pucat atau memiliki telapak tangan, mata, atau bantalan kuku yang pucat?`
- **Blind Back-Translation (Before):** `(Id10268)  Did the deceased look pale or have pale palms, eyes, or nail beds?`
- **Corrected Text:** `(Id10268) Apakah almarhum/almarhumah terlihat pucat atau memiliki telapak tangan, mata, atau bantalan kuku yang pucat?`
- **Verified Back-Translation (After):** `(Id10268) Did the deceased look pale or have pale palms, eyes, or nail beds?`
- **Clinical / Verbal Autopsy Rationale:** Double space after leading `(Id######)` code tag; normalize to a single space. (BT note: Double space after '(Id10268)'.)

### M210. `question / Id10274_a / guidance_hint`
- **Item:** `question / Id10274_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The number of days after birth the baby stopped sucking is an important indicator to diagnose neonatal tetanus. Probe carefully to get an accurate response. Less than 1 day = “0”. For don’t know, enter “99”. For refuse, enter “88”. Response should be no more than the neonatal age in days at death. If the respondent can’t recall exactly when the baby stopped suckling, prompt and record according to what is medically relevant to capture: if the baby stopped suckling within the first day of life - interviewer to enter 0 days; or if the baby stopped suckling at least by the second day of life – interviewer to enter 3 days</span>`
- **Previous Text:** `<span style="color:blue">Jumlah hari setelah kelahiran saat bayi berhenti menyusu merupakan indikator penting untuk mendiagnosis tetanus pada bayi baru lahir (tetanus neonatorum). Gali informasi secara cermat untuk mendapatkan jawaban yang akurat. Kurang dari 1 hari = “0”. Untuk tidak tahu, masukkan “99”. Untuk menolak, masukkan “88”. Jawaban tidak boleh lebih dari usia bayi baru lahir dalam hitungan hari saat kematian. Jika responden tidak dapat mengingat secara pasti kapan bayi berhenti menyusu, bantu arahkan dan catat sesuai dengan hal yang relevan secara medis: jika bayi berhenti menyusu dalam hari pertama kehidupannya - pewawancara memasukkan 0 hari; atau jika bayi berhenti menyusu setidaknya pada hari kedua kehidupannya – pewawancara memasukkan 3 hari</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The number of days after birth when the baby stopped suckling is an important indicator for diagnosing tetanus in newborn infants (neonatal tetanus). Probe carefully to get an accurate answer. Less than 1 day = “0”. For don't know, enter “99”. For refused, enter “88”. The answer must not exceed the newborn infant's age in days at death. If the respondent cannot recall exactly when the baby stopped suckling, prompt and record according to what is medically relevant: if the baby stopped suckling within the first day of life - interviewer enters 0 days; or if the baby stopped suckling at least on the second day of life [setidaknya pada hari kedua kehidupannya] – interviewer enters 3 days</span>`
- **Corrected Text:** `<span style="color:blue">Jumlah hari setelah kelahiran saat bayi berhenti menyusu merupakan indikator penting untuk mendiagnosis tetanus pada bayi baru lahir (tetanus neonatorum). Gali informasi secara cermat untuk mendapatkan jawaban yang akurat. Kurang dari 1 hari = “0”. Untuk tidak tahu, masukkan “99”. Untuk menolak, masukkan “88”. Jawaban tidak boleh lebih dari usia bayi baru lahir dalam hitungan hari saat kematian. Jika responden tidak dapat mengingat secara pasti kapan bayi berhenti menyusu, bantu arahkan dan catat sesuai dengan hal yang relevan secara medis: jika bayi berhenti menyusu dalam hari pertama kehidupannya - pewawancara memasukkan 0 hari; atau jika bayi berhenti menyusu pada hari kedua kehidupannya atau setelahnya – pewawancara memasukkan 3 hari</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The number of days after birth when the baby stopped sucking/breastfeeding is an important indicator for diagnosing tetanus in newborns (neonatal tetanus). Probe carefully to get an accurate answer. Less than 1 day = “0”. For don't know, enter “99”. For refused, enter “88”. The answer must not be more than the newborn's age in days at death. If the respondent cannot remember exactly when the baby stopped sucking/breastfeeding, help guide and record according to what is medically relevant: if the baby stopped sucking/breastfeeding within the first day of life - interviewer enters 0 days; or if the baby stopped sucking/breastfeeding on the second day of life or later – interviewer enters 3 days</span>`
- **Clinical / Verbal Autopsy Rationale:** Neonatal tetanus threshold phrasing ambiguity: `'setidaknya pada hari kedua kehidupannya'` can be misread as 'by day 2'; clarify as `'pada hari kedua kehidupannya atau setelahnya'` ('on the second day of life or later', `>= 2nd day`). (BT note: Note phrasing: 'setidaknya pada hari kedua kehidupannya' = 'at least on the second day of life' (clearer as 'pada hari kedua kehidupan atau setelahnya' = on the second day of life or later).)

### M211. `question / Id10274_a / hint`
- **Item:** `question / Id10274_a / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the baby stop suckling within the first day of life (interviewer to enter 0 days), or at least by the second day of life (interviewer to enter 3 days)?`
- **Previous Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah bayi berhenti menyusu pada hari pertama kehidupannya (pewawancara memasukkan 0 hari), atau setidaknya pada hari kedua kehidupannya (pewawancara memasukkan 3 hari)?`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask: Did the baby stop breastfeeding/suckling on the first day of his/her life (interviewer enters 0 days), or at least on the second day of his/her life (interviewer enters 3 days)?`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah bayi berhenti menyusu pada hari pertama kehidupannya (pewawancara memasukkan 0 hari), atau pada hari kedua kehidupannya atau setelahnya (pewawancara memasukkan 3 hari)?`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the baby stop sucking/breastfeeding on the first day of life (interviewer enters 0 days), or on the second day of life or later (interviewer enters 3 days)?`
- **Clinical / Verbal Autopsy Rationale:** Neonatal tetanus threshold phrasing ambiguity: `'setidaknya pada hari kedua kehidupannya'` can be misread as 'by day 2'; clarify as `'pada hari kedua kehidupannya atau setelahnya'` ('on the second day of life or later', `>= 2nd day`). (BT note: Says 'pada hari kedua' with 'setidaknya' = at least on the second day (>=2nd day).) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M212. `question / Id10274_b / constraint_message`
- **Item:** `question / Id10274_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam bulan`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam hitungan bulan`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (11x question|constraint_message, 5 variants): standardize to single canonical Indonesian phrasing (`Jika jawaban lebih dari 30 hari, minta responden untuk menyebutkan waktu dalam h...`).

### M213. `question / Id10274_units / guidance_hint`
- **Item:** `question / Id10274_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:**
~~~text
<span style="color:blue">Ask only for deceased who were < 1 year old. The number of days after birth the baby stopped sucking is an important indicator to diagnose neonatal tetanus. Probe carefully to get an accurate response. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–11 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 12 months. If the response given was greater than 11 months, confirm the response, and enter “11”. If the respondent can’t recall exactly when the baby stopped suckling, prompt and record according to what is medically relevant to capture. If the baby stopped suckling:.</span>
<span style="color:blue">● within the first day of life - interviewer to enter 0 days;.</span>
<span style="color:blue">● at least by the second day of life – interviewer to enter 3 days.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">Tanyakan hanya untuk orang yang meninggal yang berusia < 1 tahun. Jumlah hari setelah kelahiran bayi berhenti menyusu adalah indikator penting untuk mendiagnosis tetanus neonatorum (tetanus pada bayi baru lahir). Gali informasi dengan cermat untuk mendapatkan jawaban yang akurat. Pilih satuan yang paling sesuai dengan jawaban – hari atau bulan. Jawaban yang valid adalah antara 0–30 hari atau 1–11 bulan. Untuk kurang dari 1 hari atau 24 jam, masukkan “0” hari. Gunakan 1 minggu = 7 hari. Jawaban yang mungkin adalah kurang dari 12 bulan. Jika jawaban yang diberikan lebih dari 11 bulan, konfirmasikan jawabannya, dan masukkan “11”. Jika responden tidak dapat mengingat dengan tepat kapan bayi berhenti menyusu, beri arahan dan catat sesuai dengan yang relevan secara medis. Jika bayi berhenti menyusu:.</span>
<span style="color:blue">● pada hari pertama kehidupannya - pewawancara memasukkan 0 hari;.</span>
<span style="color:blue">● setidaknya pada hari kedua kehidupannya – pewawancara memasukkan 3 hari.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask only for deceased persons aged < 1 year. The number of days after birth the baby stopped suckling is an important indicator for diagnosing neonatal tetanus (tetanus in newborn infants). Probe carefully to get an accurate answer. Select the unit most appropriate to the answer – days or months. A valid answer is between 0–30 days or 1–11 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely answer is less than 12 months. If the given answer is more than 11 months, confirm the answer, and enter “11”. If the respondent cannot recall exactly when the baby stopped suckling, prompt and record according to what is medically relevant. If the baby stopped suckling:.</span>
<span style="color:blue">● on the first day of life - interviewer enters 0 days;.</span>
<span style="color:blue">● at least on the second day of life – interviewer enters 3 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Tanyakan hanya untuk orang yang meninggal yang berusia < 1 tahun. Jumlah hari setelah kelahiran bayi berhenti menyusu adalah indikator penting untuk mendiagnosis tetanus neonatorum (tetanus pada bayi baru lahir). Gali informasi dengan cermat untuk mendapatkan jawaban yang akurat. Pilih satuan yang paling sesuai dengan jawaban – hari atau bulan. Jawaban yang valid adalah antara 0–30 hari atau 1–11 bulan. Untuk kurang dari 1 hari atau 24 jam, masukkan “0” hari. Gunakan 1 minggu = 7 hari. Jawaban yang mungkin adalah kurang dari 12 bulan. Jika jawaban yang diberikan lebih dari 11 bulan, konfirmasikan jawabannya, dan masukkan “11”. Jika responden tidak dapat mengingat dengan tepat kapan bayi berhenti menyusu, beri arahan dan catat sesuai dengan yang relevan secara medis. Jika bayi berhenti menyusu:</span>
<span style="color:blue">● pada hari pertama kehidupannya - pewawancara memasukkan 0 hari;</span>
<span style="color:blue">● pada hari kedua kehidupannya atau setelahnya – pewawancara memasukkan 3 hari.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask only for deceased persons aged < 1 year. The number of days after birth the baby stopped sucking/breastfeeding is an important indicator for diagnosing neonatal tetanus (tetanus in newborns). Probe carefully to get an accurate answer. Select the unit that best matches the answer – days or months. Valid answers are between 0–30 days or 1–11 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. The likely answer is less than 12 months. If the answer given is more than 11 months, confirm the answer, and enter “11”. If the respondent cannot remember exactly when the baby stopped sucking/breastfeeding, give guidance and record according to what is medically relevant. If the baby stopped sucking/breastfeeding:</span>
<span style="color:blue">● on the first day of life - interviewer enters 0 days;</span>
<span style="color:blue">● on the second day of life or later – interviewer enters 3 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Neonatal tetanus threshold phrasing ambiguity: `'setidaknya pada hari kedua kehidupannya'` can be misread as 'by day 2'; clarify as `'pada hari kedua kehidupannya atau setelahnya'` ('on the second day of life or later', `>= 2nd day`). Stray copied punctuation artifact (`'? .'` / `')?.` / `':.'` / `';.'`); clean punctuation. (BT note: Cleanly says 'bayi baru lahir' (newborn infant). Note trailing punctuation ':.' and ';.' copied from source.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M214. `question / Id10274_units / hint`
- **Item:** `question / Id10274_units / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the baby stop suckling within the first day of life (interview to enter 0 days), or at least by the second day of life (interviewer to enter 3 days)? Enter 1 unit only: 0-30 days or 1-11 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah bayi berhenti menyusu pada hari pertama kehidupannya (pewawancara memasukkan 0 hari), atau setidaknya pada hari kedua kehidupannya (pewawancara memasukkan 3 hari)? Masukkan 1 satuan saja: 0-30 hari atau 1-11 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask: Did the baby stop breastfeeding/suckling on the first day of his/her life (interviewer enters 0 days), or at least on the second day of his/her life (interviewer enters 3 days)? Enter 1 unit only: 0-30 days or 1-11 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah bayi berhenti menyusu pada hari pertama kehidupannya (pewawancara memasukkan 0 hari), atau pada hari kedua kehidupannya atau setelahnya (pewawancara memasukkan 3 hari)? Masukkan 1 satuan saja: 0-30 hari atau 1-11 bulan. Kurang dari 1 hari atau 24 jam = 0 hari; 1 minggu = 7 hari.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the baby stop sucking/breastfeeding on the first day of life (interviewer enters 0 days), or on the second day of life or later (interviewer enters 3 days)? Enter 1 unit only: 0-30 days or 1-11 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Neonatal tetanus threshold phrasing ambiguity: `'setidaknya pada hari kedua kehidupannya'` can be misread as 'by day 2'; clarify as `'pada hari kedua kehidupannya atau setelahnya'` ('on the second day of life or later', `>= 2nd day`). [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M215. `question / Id10277 / hint`
- **Item:** `question / Id10277 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `Pertanyaan ini hanya boleh ditanyakan jika anak berusia kurang dari 1 tahun saat meninggal dunia.`
- **Blind Back-Translation (Before):** `This question may only be asked if the child was aged less than 1 year when dying.`
- **Corrected Text:** `Pertanyaan ini hanya boleh ditanyakan jika anak tersebut berusia kurang dari 1 tahun saat meninggal.`
- **Verified Back-Translation (After):** `This question should only be asked if the child was less than 1 year old at death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (7x question|hint, 4 variants): standardize to single canonical Indonesian phrasing (`Pertanyaan ini hanya boleh ditanyakan jika anak tersebut berusia kurang dari 1 t...`).

### M216. `question / Id10278 / guidance_hint`
- **Item:** `question / Id10278 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Fontanelle is the soft spot toward the front of an baby/infant's head which can get swollen and raised when there is an infection of the brain. Bulging means that it was swollen and pushed out and tense when the infant was in a sitting position. Mothers can recognise and report this correctly if it was present. Probe carefully in order to get an accurate response.  Ask only for deceased who were < 1 year old. For Children: If "YES", skip to Id10354. For Neonate: If "YES", skip to id10281.</span>`
- **Previous Text:** `<span style="color:blue">Ubun-ubun (fontanel) adalah bagian lunak di bagian depan kepala bayi yang dapat membengkak dan menonjol ketika terjadi infeksi pada otak. Menonjol berarti bagian tersebut bengkak, terdorong keluar, dan tegang saat bayi dalam posisi duduk. Ibu dapat mengenali dan melaporkan hal ini dengan benar jika hal tersebut terjadi. Gali informasi secara saksama untuk mendapatkan jawaban yang akurat. Tanyakan hanya untuk orang yang meninggal yang berusia < 1 tahun. Untuk Anak-anak: Jika "YA", lewati ke Id10354. Untuk Bayi Baru Lahir: Jika "YA", lewati ke id10281.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The fontanelle (ubun-ubun / fontanel) is the soft spot on the front part of the baby's head that can swell and bulge when a brain infection occurs. Bulging means that spot is swollen, pushed outward, and tense when the baby is in a sitting position. Mothers can recognize and report this accurately if it occurred. Probe carefully to get an accurate answer. Ask only for deceased persons aged < 1 year. For Children: If "YES", skip to Id10354. For Newborn Infants: If "YES", skip to id10281.</span>`
- **Corrected Text:** `<span style="color:blue">Ubun-ubun (fontanel) adalah bagian lunak di bagian depan kepala bayi yang dapat membengkak dan menonjol ketika terjadi infeksi pada otak. Menonjol berarti bagian tersebut bengkak, terdorong keluar, dan tegang saat bayi dalam posisi duduk. Ibu dapat mengenali dan melaporkan hal ini dengan benar jika hal tersebut terjadi. Gali informasi secara saksama untuk mendapatkan jawaban yang akurat. Tanyakan hanya untuk orang yang meninggal yang berusia < 1 tahun. Untuk Anak-anak: Jika "YA", lewati ke Id10354. Untuk Bayi Baru Lahir: Jika "YA", lewati ke Id10281.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The fontanelle (ubun-ubun) is the soft spot at the front of a baby's head that can swell and bulge when a brain infection occurs. Bulging means that part is swollen, pushed outward, and tense when the baby is in a sitting position. Mothers can recognize and report this accurately if it occurs. Probe carefully to get an accurate answer. Ask only for deceased persons aged < 1 year. For Children: If "YES", skip to Id10354. For Newborns: If "YES", skip to Id10281.</span>`
- **Clinical / Verbal Autopsy Rationale:** ID code casing mismatch (copied WHO source typo): skip target says `'id10281'` instead of `'Id10281'`. (BT note: Note lowercase 'id10281' in skip target.)

### M217. `question / Id10279 / hint`
- **Item:** `question / Id10279 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Show photo if available.`
- **Previous Text:** `Tunjukkan foto jika ada.`
- **Blind Back-Translation (Before):** `Show a photo if any.`
- **Corrected Text:** `Tunjukkan foto jika tersedia.`
- **Verified Back-Translation (After):** `Show a photo if available.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|hint, 2 variants): standardize to single canonical Indonesian phrasing (`Tunjukkan foto jika tersedia.`).

### M218. `question / Id10281 / guidance_hint`
- **Item:** `question / Id10281 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Unconsciousness means the complete inability to arouse the neonate with no movement except for breathing. The child does not respond even to physical stimuli including pain. Sick neonates could be sleeping for long periods, but need to check if they could not be aroused even for feeding. The identification of unconsciousness is largely in regard to its suggestion of brain or central nervous system disease or disorder. A short period of unconsciousness usually precedes death. In the case of neonates, delineating unconsciousness as a specific symptom of brain or nervous system involvement is difficult. If "NO/DK/Ref" to Id10281, skip to Id10284</span>`
- **Previous Text:** `<span style="color:blue">Kondisi tidak sadar (pingsan) berarti bayi baru lahir sama sekali tidak dapat dibangunkan dan tidak ada gerakan selain pernapasan. Anak tidak merespons bahkan terhadap rangsangan fisik termasuk nyeri (sakit). Bayi baru lahir yang sakit mungkin tidur dalam waktu lama, tetapi perlu dipastikan apakah mereka tidak dapat dibangunkan bahkan saat hendak disusui atau diberi makan. Pengenalan kondisi tidak sadar (pingsan) terutama terkait dengan dugaan penyakit atau gangguan pada otak atau sistem saraf pusat. Periode singkat tidak sadar (pingsan) biasanya mendahului kematian. Pada bayi baru lahir, mengenali kondisi tidak sadar (pingsan) sebagai gejala spesifik gangguan otak atau sistem saraf cukup sulit. Jika "TIDAK/TIDAK TAHU/MENOLAK" untuk Id10281, lompat ke Id10284</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">An unconscious (fainted [pingsan]) state means the newborn infant cannot be woken at all and there is no movement other than breathing. The child does not respond even to physical stimuli including pain. Sick newborn infants may sleep for a long time, so it needs to be confirmed whether they could not be woken even when about to be breastfed or fed. Recognition of an unconscious (fainted [pingsan]) state is primarily related to suspected disease or disorder of the brain or central nervous system. A brief period of unconsciousness (fainting) usually precedes death. In newborn infants, recognizing an unconscious (fainted) state as a specific symptom of brain or nervous system disorder is quite difficult. If "NO/DON'T KNOW/REFUSED" for Id10281, skip to Id10284</span>`
- **Corrected Text:** `<span style="color:blue">Kondisi tidak sadarkan diri berarti bayi baru lahir sama sekali tidak dapat dibangunkan dan tidak ada gerakan selain pernapasan. Anak tidak merespons bahkan terhadap rangsangan fisik termasuk nyeri (sakit). Bayi baru lahir yang sakit mungkin tidur dalam waktu lama, tetapi perlu dipastikan apakah mereka tidak dapat dibangunkan bahkan saat hendak disusui atau diberi makan. Pengenalan kondisi tidak sadarkan diri terutama terkait dengan dugaan penyakit atau gangguan pada otak atau sistem saraf pusat. Periode singkat tidak sadarkan diri biasanya mendahului kematian. Pada bayi baru lahir, mengenali kondisi tidak sadarkan diri sebagai gejala spesifik gangguan otak atau sistem saraf cukup sulit. Jika "TIDAK/TIDAK TAHU/MENOLAK" untuk Id10281, lompat ke Id10284</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A state of unconsciousness means the newborn cannot be woken up at all and there is no movement other than breathing. The child does not respond even to physical stimuli including pain (ache). A sick newborn may sleep for a long time, but it needs to be confirmed whether they cannot be woken up even when about to be breastfed or fed. Recognition of unconsciousness is mainly related to suspected disease or disorder of the brain or central nervous system. A brief period of unconsciousness usually precedes death. In newborns, recognizing unconsciousness as a specific symptom of brain or nervous system disorder is quite difficult. If "NO/DON'T KNOW/REFUSED" for Id10281, jump to Id10284</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). (BT note: Glosses tidak sadar with '(pingsan)' = fainting (inappropriate/confusing for neonatal coma/unresponsiveness).)

### M219. `question / Id10281 / hint`
- **Item:** `question / Id10281 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `Pertanyaan ini hanya diajukan jika anak berusia kurang dari 1 tahun saat meninggal dunia.`
- **Blind Back-Translation (Before):** `This question is only asked if the child was aged less than 1 year when dying.`
- **Corrected Text:** `Pertanyaan ini hanya boleh ditanyakan jika anak tersebut berusia kurang dari 1 tahun saat meninggal.`
- **Verified Back-Translation (After):** `This question should only be asked if the child was less than 1 year old at death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (7x question|hint, 4 variants): standardize to single canonical Indonesian phrasing (`Pertanyaan ini hanya boleh ditanyakan jika anak tersebut berusia kurang dari 1 t...`).

### M220. `question / Id10281 / label`
- **Item:** `question / Id10281 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10281) Did the baby become unresponsive or unconscious?`
- **Previous Text:** `(Id10281) Apakah bayi menjadi tidak merespons atau tidak sadar (pingsan)?`
- **Blind Back-Translation (Before):** `(Id10281) Did the baby become unresponsive or unconscious (fainted)?`
- **Corrected Text:** `(Id10281) Apakah bayi menjadi tidak merespons atau tidak sadarkan diri?`
- **Verified Back-Translation (After):** `(Id10281) Did the baby become unresponsive or unconscious?`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`).

### M221. `question / Id10282 / guidance_hint`
- **Item:** `question / Id10282 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Unconsciousness means the complete inability to arouse the neonate with no movement except for breathing. The child does not respond even to physical stimuli including pain. Sick neonates could be sleeping for long periods, but need to check if they could not be aroused even for feeding. The identification of unconsciousness is largely in regard to its suggestion of brain or central nervous system disease or disorder. A short period of unconsciousness usually precedes death. In the case of neonates, delineating unconsciousness as a specific symptom of brain or nervous system involvement is difficult. If "YES" to Id10282, skip to Id10284.</span>`
- **Previous Text:** `<span style="color:blue">Kondisi tidak sadar (pingsan) berarti bayi baru lahir sama sekali tidak dapat dibangunkan dan tidak ada gerakan selain pernapasan. Anak tidak merespons bahkan terhadap rangsangan fisik termasuk nyeri (sakit). Bayi baru lahir yang sakit mungkin tidur dalam waktu lama, tetapi perlu dipastikan apakah mereka tidak dapat dibangunkan bahkan saat hendak disusui atau diberi makan. Pengenalan kondisi tidak sadar (pingsan) terutama terkait dengan dugaan penyakit atau gangguan pada otak atau sistem saraf pusat. Periode singkat tidak sadar (pingsan) biasanya mendahului kematian. Pada bayi baru lahir, mengenali kondisi tidak sadar (pingsan) sebagai gejala spesifik gangguan otak atau sistem saraf cukup sulit. Jika "YA" untuk Id10282, lompat ke Id10284.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">An unconscious (fainted [pingsan]) state means the newborn infant cannot be woken at all and there is no movement other than breathing. The child does not respond even to physical stimuli including pain. Sick newborn infants may sleep for a long time, so it needs to be confirmed whether they could not be woken even when about to be breastfed or fed. Recognition of an unconscious (fainted [pingsan]) state is primarily related to suspected disease or disorder of the brain or central nervous system. A brief period of unconsciousness (fainting) usually precedes death. In newborn infants, recognizing an unconscious (fainted) state as a specific symptom of brain or nervous system disorder is quite difficult. If "YES" for Id10282, skip to Id10284.</span>`
- **Corrected Text:** `<span style="color:blue">Kondisi tidak sadarkan diri berarti bayi baru lahir sama sekali tidak dapat dibangunkan dan tidak ada gerakan selain pernapasan. Anak tidak merespons bahkan terhadap rangsangan fisik termasuk nyeri (sakit). Bayi baru lahir yang sakit mungkin tidur dalam waktu lama, tetapi perlu dipastikan apakah mereka tidak dapat dibangunkan bahkan saat hendak disusui atau diberi makan. Pengenalan kondisi tidak sadarkan diri terutama terkait dengan dugaan penyakit atau gangguan pada otak atau sistem saraf pusat. Periode singkat tidak sadarkan diri biasanya mendahului kematian. Pada bayi baru lahir, mengenali kondisi tidak sadarkan diri sebagai gejala spesifik gangguan otak atau sistem saraf cukup sulit. Jika "YA" untuk Id10282, lompat ke Id10284.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The state of unconsciousness means the newborn cannot be woken up at all and there is no movement other than breathing. The child does not respond even to physical stimuli including pain (soreness). Sick newborns may sleep for a long time, but it needs to be confirmed whether they cannot be woken up even when about to be breastfed or fed. Recognition of the state of unconsciousness is mainly related to suspected disease or disorder of the brain or central nervous system. A brief period of unconsciousness usually precedes death. In newborns, recognizing the state of unconsciousness as a specific symptom of brain or nervous system disorder is quite difficult. If "YES" for Id10282, skip to Id10284.</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). (BT note: Glosses tidak sadar with '(pingsan)'.)

### M222. `question / Id10282 / hint`
- **Item:** `question / Id10282 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `Pertanyaan ini hanya diajukan jika anak berusia kurang dari 1 tahun saat meninggal dunia.`
- **Blind Back-Translation (Before):** `This question is only asked if the child was aged less than 1 year when dying.`
- **Corrected Text:** `Pertanyaan ini hanya boleh ditanyakan jika anak tersebut berusia kurang dari 1 tahun saat meninggal.`
- **Verified Back-Translation (After):** `This question may only be asked if the child was aged less than 1 year at death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (7x question|hint, 4 variants): standardize to single canonical Indonesian phrasing (`Pertanyaan ini hanya boleh ditanyakan jika anak tersebut berusia kurang dari 1 t...`). (BT note: target_context has typo '(Id0282)'.)

### M223. `question / Id10282 / label`
- **Item:** `question / Id10282 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id0282) Did the baby become unresponsive or unconscious within 24 hours after birth?`
- **Previous Text:** `(Id0282) Apakah bayi menjadi tidak merespons atau tidak sadar (pingsan) dalam waktu 24 jam setelah kelahiran?`
- **Blind Back-Translation (Before):** `(Id0282) Did the baby become unresponsive or unconscious (fainted) within 24 hours after birth?`
- **Corrected Text:** `(Id10282) Apakah bayi menjadi tidak merespons atau tidak sadarkan diri dalam waktu 24 jam setelah kelahiran?`
- **Verified Back-Translation (After):** `(Id10282) Did the baby become unresponsive or unconscious within 24 hours after birth?`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). ID code typo (copied WHO source typo): prefix says `'(Id0282)'` missing `'1'` instead of `'(Id10282)'`. (BT note: ID CODE DEFECT: Prefix says '(Id0282)' instead of '(Id10282)' (missing '1').)

### M224. `question / Id10283 / guidance_hint`
- **Item:** `question / Id10283 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Unconsciousness means the complete inability to arouse the neonate with no movement except for breathing. The child does not respond even to physical stimuli including pain. Sick neonates could be sleeping for long periods, but need to check if they could not be aroused even for feeding. The identification of unconsciousness is largely in regard to its suggestion of brain or central nervous system disease or disorder. A short period of unconsciousness usually precedes death. In the case of neonates, delineating unconsciousness as a specific symptom of brain or nervous system involvement is difficult. If "NO/DK/Ref" to Id10281, skip to Id10284. If "YES" to Id10282, skip to Id10284.</span>`
- **Previous Text:** `<span style="color:blue">Kondisi tidak sadar (pingsan) berarti ketidakmampuan total untuk membangunkan bayi baru lahir tanpa ada gerakan selain pernapasan. Anak tidak merespons bahkan terhadap rangsangan fisik termasuk nyeri (sakit). Bayi baru lahir yang sakit mungkin tidur dalam waktu lama, tetapi perlu dipastikan apakah mereka tidak dapat dibangunkan bahkan untuk menyusu. Penentuan kondisi tidak sadar (pingsan) terutama berkaitan dengan dugaan penyakit atau gangguan otak atau sistem saraf pusat. Periode singkat tidak sadar (pingsan) biasanya mendahului kematian. Pada bayi baru lahir, membedakan kondisi tidak sadar (pingsan) sebagai gejala spesifik dari gangguan otak atau sistem saraf adalah hal yang sulit. Jika "TIDAK/Tidak Tahu/Tolak" untuk Id10281, lewati ke Id10284. Jika "YA" untuk Id10282, lewati ke Id10284.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">An unconscious (fainted [pingsan]) state means total inability to wake the newborn infant without any movement other than breathing. The child does not respond even to physical stimuli including pain. Sick newborn infants may sleep for a long time, so it needs to be confirmed whether they could not be woken even to breastfeed. Determination of an unconscious (fainted) state primarily relates to suspected disease or disorder of the brain or central nervous system. A brief period of unconsciousness (fainting) usually precedes death. In newborn infants, distinguishing an unconscious (fainted) state as a specific symptom of brain or nervous system disorder is difficult. If "NO/Don't Know/Refused" for Id10281, skip to Id10284. If "YES" for Id10282, skip to Id10284.</span>`
- **Corrected Text:** `<span style="color:blue">Kondisi tidak sadarkan diri berarti ketidakmampuan total untuk membangunkan bayi baru lahir tanpa ada gerakan selain pernapasan. Anak tidak merespons bahkan terhadap rangsangan fisik termasuk nyeri (sakit). Bayi baru lahir yang sakit mungkin tidur dalam waktu lama, tetapi perlu dipastikan apakah mereka tidak dapat dibangunkan bahkan untuk menyusu. Penentuan kondisi tidak sadarkan diri terutama berkaitan dengan dugaan penyakit atau gangguan otak atau sistem saraf pusat. Periode singkat tidak sadarkan diri biasanya mendahului kematian. Pada bayi baru lahir, membedakan kondisi tidak sadarkan diri sebagai gejala spesifik dari gangguan otak atau sistem saraf adalah hal yang sulit. Jika "TIDAK/Tidak tahu/Menolak menjawab" untuk Id10281, lewati ke Id10284. Jika "YA" untuk Id10282, lewati ke Id10284.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Unconsciousness means a total inability to wake the newborn with no movement other than breathing. The child does not respond even to physical stimuli including pain. Sick newborns may sleep for a long time, but it needs to be ascertained whether they cannot be woken even to feed/breastfeed. Determining unconsciousness is mainly related to suspected disease or disorder of the brain or central nervous system. A brief period of unconsciousness usually precedes death. In newborns, distinguishing unconsciousness as a specific symptom of a brain or nervous system disorder is difficult. If "NO/Don't know/Refuse to answer" for Id10281, skip to Id10284. If "YES" for Id10282, skip to Id10284.</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`). Expand opaque DK/Ref shorthand Tolak. (BT note: Glosses tidak sadar with '(pingsan)'.)

### M225. `question / Id10283 / hint`
- **Item:** `question / Id10283 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `Pertanyaan ini hanya boleh diajukan jika anak berusia kurang dari 1 tahun saat meninggal dunia.`
- **Blind Back-Translation (Before):** `This question may only be asked if the child was aged less than 1 year when dying.`
- **Corrected Text:** `Pertanyaan ini hanya boleh ditanyakan jika anak tersebut berusia kurang dari 1 tahun saat meninggal.`
- **Verified Back-Translation (After):** `This question may only be asked if the child was aged less than 1 year at death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (7x question|hint, 4 variants): standardize to single canonical Indonesian phrasing (`Pertanyaan ini hanya boleh ditanyakan jika anak tersebut berusia kurang dari 1 t...`).

### M226. `question / Id10283 / label`
- **Item:** `question / Id10283 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10283) Did the baby become unresponsive or unconscious more than 24 hours after birth?`
- **Previous Text:** `(Id10283) Apakah bayinya menjadi tidak responsif atau tidak sadar (pingsan) lebih dari 24 jam setelah kelahiran?`
- **Blind Back-Translation (Before):** `(Id10283) Did the baby become unresponsive or unconscious (fainted) more than 24 hours after birth?`
- **Corrected Text:** `(Id10283) Apakah bayinya menjadi tidak responsif atau tidak sadarkan diri lebih dari 24 jam setelah kelahiran?`
- **Verified Back-Translation (After):** `(Id10283) Did the baby become unresponsive or unconscious more than 24 hours after birth?`
- **Clinical / Verbal Autopsy Rationale:** Clinical register hazard: glosses deep unconsciousness (`'tidak sadar'` / `'tidak sadarkan diri'`) with `'(pingsan)'` (brief fainting/syncope), which conflicts with coma/neonatal unresponsiveness; remove `'(pingsan)'` and use `'tidak sadarkan diri'` (keeping `'pingsan'` only for `'faint'` in `Id10304_a`).

### M227. `question / Id10288 / guidance_hint`
- **Item:** `question / Id10288 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Presence of skin ulcer(s) or sores, particularly if they are filled with a yellowish fluid (pus), indicates the sign of serious skin infection, which could be related to the cause of death.</span>`
- **Previous Text:** `<span style="color:blue">Adanya luka (borok) atau luka lecet pada kulit, terutama jika berisi cairan kekuningan (nanah), menandakan infeksi kulit serius yang mungkin berkaitan dengan penyebab kematian.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Presence of ulcers (sores) or abrasions on the skin, especially if filled with yellowish fluid (pus), indicates a serious skin infection that may be related to the cause of death.</span>`
- **Corrected Text:** `<span style="color:blue">Adanya luka (borok) atau luka terbuka pada kulit, terutama jika berisi cairan kekuningan (nanah), menandakan infeksi kulit serius yang mungkin berkaitan dengan penyebab kematian.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The presence of sores (ulcers) or open wounds on the skin, especially if containing yellowish fluid (pus), indicates a serious skin infection that may be related to the cause of death.</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinical register inaccuracy: translates `'sores'` as `'luka lecet'` (superficial scrapes/abrasions/chafing) instead of non-healing skin sores/open wounds (`'luka terbuka'` / `'koreng'`).

### M228. `question / Id10288 / label`
- **Item:** `question / Id10288 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10288) Did the baby have skin ulcer(s) or sore(s)?`
- **Previous Text:** `(Id10288) Apakah bayinya memiliki luka (borok) atau luka lecet pada kulit?`
- **Blind Back-Translation (Before):** `(Id10288) Did the baby have wounds (ulcers/sores) or abrasions/scrapes on the skin?`
- **Corrected Text:** `(Id10288) Apakah bayinya memiliki luka (borok) atau luka terbuka pada kulit?`
- **Verified Back-Translation (After):** `(Id10288) Did the baby have sores (ulcers) or open wounds on the skin?`
- **Clinical / Verbal Autopsy Rationale:** Clinical register inaccuracy: translates `'sores'` as `'luka lecet'` (superficial scrapes/abrasions/chafing) instead of non-healing skin sores/open wounds (`'luka terbuka'` / `'koreng'`). (BT note: 'luka lecet' = abrasions/scrapes (check if source has pits/pustules).) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M229. `question / Id10301 / guidance_hint`
- **Item:** `question / Id10301 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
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
<span style="color:blue">Perdarahan vagina yang berlebihan dalam seminggu sebelum kematian bisa berhubungan dengan penyakit tahap akhir. Perdarahan berlebihan ini bisa berhubungan dengan kehamilan, nyeri persalinan, persalinan (melahirkan), atau tidak berhubungan dengan hal-hal tersebut. Apa pun kondisinya, catat jawaban mengenai perdarahan vagina dalam seminggu menjelang kematian di sini. Sedikit perdarahan terjadi secara alami selama dan segera setelah persalinan (melahirkan), yang biasanya dapat dikendalikan dengan prosedur standar oleh penolong kelahiran. Perdarahan yang tidak mudah dikendalikan dan terus-menerus serta berkepanjangan selama beberapa jam dapat dianggap berlebihan, dan diberitahukan seperti itu oleh tim penolong kelahiran kepada anggota rumah tangga, dan hal ini kemungkinan dapat diingat, terutama jika terjadi pada minggu segera setelah persalinan (melahirkan). Di sisi lain, dapat terjadi perdarahan berlebihan yang tidak berhubungan dengan kehamilan atau persalinan (melahirkan), pada usia berapa pun. Terkait perdarahan menstruasi, hal ini dapat dianggap berlebihan jika seorang wanita mengalami perdarahan lebih dari 7 hari (1 minggu), atau menggunakan lebih dari enam pembalut yang basah kuyup per hari. Jelaskan istilah “berlebihan” serta kejadiannya dalam beberapa hari tepat sebelum kematian, dan catat jawabannya dengan tepat.</span>
<span style="color:blue">CATATAN:</span>
<span style="color:blue">● Untuk wanita yang dilaporkan tidak pernah mengalami menstruasi (yaitu, Id10296=TIDAK), lewati ke Id10305. Pertanyaan Id10305-10308 ditanyakan untuk memastikan ini bukan kematian ibu dan menghindari jawaban negatif palsu pada Id10296.</span>
<span style="color:blue">● Untuk wanita berusia 50 tahun atau lebih yang dilaporkan sudah menopause (yaitu, Id10299=YA), setelah Id10301 lewati ke Id10340.</span>
<span style="color:blue">● Untuk wanita berusia 40 hingga 50 tahun yang dilaporkan sudah menopause (yaitu, Id10299=YA), lewati ke Id10305. Pertanyaan Id10305-10308 ditanyakan untuk memastikan ini bukan kematian ibu dan menghindari jawaban positif palsu pada Id10299. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Excessive vaginal bleeding in the week prior to death can be related to terminal illness. This excessive bleeding can be related to pregnancy, labor pains, delivery (childbirth), or unrelated to those things. Whatever the condition, record the answer regarding vaginal bleeding in the week leading up to death here. Slight bleeding occurs naturally during and immediately after delivery (childbirth), which can usually be controlled with standard procedures by birth attendants. Bleeding that is not easily controlled and is continuous and prolonged over several hours may be considered excessive, and communicated as such by the birth attendance team to household members, and this is likely remembered, especially if occurring in the week immediately after delivery (childbirth). On the other hand, excessive bleeding unrelated to pregnancy or delivery (childbirth) can occur, at any age. Regarding menstrual bleeding, this may be considered excessive if a woman experiences bleeding for more than 7 days (1 week), or uses more than six thoroughly soaked sanitary pads per day. Explain the term “excessive” as well as its occurrence within the few days right before death, and record the answer accurately.</span>
<span style="color:blue">NOTE:</span>
<span style="color:blue">● For women reported to have never experienced menstruation (i.e., Id10296=NO), skip to Id10305. Questions Id10305-10308 are asked to confirm this is not a maternal death and avoid false negative answers on Id10296.</span>
<span style="color:blue">● For women aged 50 years or older reported to have reached menopause (i.e., Id10299=YES), after Id10301 skip to Id10340.</span>
<span style="color:blue">● For women aged 40 to 50 years reported to have reached menopause (i.e., Id10299=YES), skip to Id10305. Questions Id10305-10308 are asked to confirm this is not a maternal death and avoid false positive answers on Id10299. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Perdarahan vagina yang berlebihan dalam seminggu sebelum kematian bisa berhubungan dengan penyakit tahap akhir. Perdarahan berlebihan ini bisa berhubungan dengan kehamilan, proses persalinan, persalinan (melahirkan), atau tidak berhubungan dengan hal-hal tersebut. Apa pun kondisinya, catat jawaban mengenai perdarahan vagina dalam seminggu menjelang kematian di sini. Sedikit perdarahan terjadi secara alami selama dan segera setelah persalinan (melahirkan), yang biasanya dapat dikendalikan dengan prosedur standar oleh penolong kelahiran. Perdarahan yang tidak mudah dikendalikan dan terus-menerus serta berkepanjangan selama beberapa jam dapat dianggap berlebihan, dan diberitahukan seperti itu oleh tim penolong kelahiran kepada anggota rumah tangga, dan hal ini kemungkinan dapat diingat, terutama jika terjadi pada minggu segera setelah persalinan (melahirkan). Di sisi lain, dapat terjadi perdarahan berlebihan yang tidak berhubungan dengan kehamilan atau persalinan (melahirkan), pada usia berapa pun. Terkait perdarahan menstruasi, hal ini dapat dianggap berlebihan jika seorang wanita mengalami perdarahan lebih dari 7 hari (1 minggu), atau menggunakan lebih dari enam pembalut yang basah kuyup per hari. Jelaskan istilah “berlebihan” serta kejadiannya dalam beberapa hari tepat sebelum kematian, dan catat jawabannya dengan tepat.</span>
<span style="color:blue">CATATAN:</span>
<span style="color:blue">● Untuk wanita yang dilaporkan tidak pernah mengalami menstruasi (yaitu, Id10296=TIDAK), lewati ke Id10305. Pertanyaan Id10305-10308 ditanyakan untuk memastikan ini bukan kematian ibu dan menghindari jawaban negatif palsu pada Id10296.</span>
<span style="color:blue">● Untuk wanita berusia 50 tahun atau lebih yang dilaporkan sudah menopause (yaitu, Id10299=YA), setelah Id10301 lewati ke Id10340.</span>
<span style="color:blue">● Untuk wanita berusia 40 hingga 50 tahun yang dilaporkan sudah menopause (yaitu, Id10299=YA), lewati ke Id10305. Pertanyaan Id10305-10308 ditanyakan untuk memastikan ini bukan kematian ibu dan menghindari jawaban positif palsu pada Id10299. </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Excessive vaginal bleeding within a week before death could be related to terminal illness. This excessive bleeding could be related to pregnancy, the labor process, delivery (giving birth), or unrelated to those things. Whatever the condition, record the answer regarding vaginal bleeding within the week approaching death here. A little bleeding occurs naturally during and immediately after delivery (giving birth), which can usually be controlled with standard procedures by the birth attendant. Bleeding that is not easily controlled and is continuous and prolonged for several hours can be considered excessive, and is informed as such by the birth attendant team to household members, and this can likely be remembered, especially if it occurred in the week immediately after delivery (giving birth). On the other hand, excessive bleeding unrelated to pregnancy or delivery (giving birth) can occur, at any age. Regarding menstrual bleeding, this can be considered excessive if a woman experiences bleeding for more than 7 days (1 week), or uses more than six soaked sanitary pads per day. Explain the term “excessive” as well as its occurrence in the days just before death, and record the answer accordingly.</span>
<span style="color:blue">NOTE:</span>
<span style="color:blue">● For women reported to have never experienced menstruation (i.e., Id10296=NO), skip to Id10305. Questions Id10305-10308 are asked to ensure this is not a maternal death and avoid a false negative answer on Id10296.</span>
<span style="color:blue">● For women aged 50 years or older reported to have already reached menopause (i.e., Id10299=YES), after Id10301 skip to Id10340.</span>
<span style="color:blue">● For women aged 40 to 50 years reported to have already reached menopause (i.e., Id10299=YES), skip to Id10305. Questions Id10305-10308 are asked to ensure this is not a maternal death and avoid a false positive answer on Id10299. </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M230. `question / Id10302 / guidance_hint`
- **Item:** `question / Id10302 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is to identify if the deceased was known to be pregnant or could have potentially been pregnant at the time of death. In some instances of early pregnancy, the overdue period may not be known even to close female relatives. However, in more advanced pregnancies, beyond 2–3 months, this is generally known by members of the household. Probe carefully and record the response. If the woman was known to be pregnant at death or died during labour or delivery, then the answer to the question should be “YES”. If "NO/DK/Ref", skip to Id10305.</span>`
- **Previous Text:** `<span style="color:blue">Pertanyaan ini bertujuan untuk mengetahui apakah orang yang meninggal diketahui sedang hamil atau kemungkinan berpotensi hamil pada saat kematian. Pada beberapa kasus awal kehamilan, terlambat haid mungkin tidak diketahui bahkan oleh kerabat perempuan terdekat. Namun, pada kehamilan yang lebih lanjut, di atas 2–3 bulan, hal ini umumnya diketahui oleh anggota rumah tangga. Gali informasi dengan cermat dan catat jawabannya. Jika wanita tersebut diketahui sedang hamil saat kematian atau meninggal selama nyeri persalinan atau persalinan (melahirkan), maka jawaban untuk pertanyaan ini harus “YA”. Jika "TIDAK/TIDAK TAHU/MENOLAK", lewati ke Id10305.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question aims to find out whether the deceased person was known to be pregnant or potentially pregnant at the time of death. In some cases of early pregnancy, a late/missed period (terlambat haid) might go unknown even to closest female relatives. However, in more advanced pregnancy, beyond 2–3 months, this is generally known to household members. Probe carefully and record the answer. If that woman was known to be pregnant at death or died during labor pains or delivery (childbirth), then the answer to this question must be “YES”. If "NO/DON'T KNOW/REFUSED", skip to Id10305.</span>`
- **Corrected Text:** `<span style="color:blue">Pertanyaan ini bertujuan untuk mengetahui apakah orang yang meninggal diketahui sedang hamil atau kemungkinan berpotensi hamil pada saat kematian. Pada beberapa kasus awal kehamilan, terlambat haid mungkin tidak diketahui bahkan oleh kerabat perempuan terdekat. Namun, pada kehamilan yang lebih lanjut, di atas 2–3 bulan, hal ini umumnya diketahui oleh anggota rumah tangga. Gali informasi dengan cermat dan catat jawabannya. Jika wanita tersebut diketahui sedang hamil saat kematian atau meninggal selama proses persalinan atau persalinan (melahirkan), maka jawaban untuk pertanyaan ini harus “YA”. Jika "TIDAK/TIDAK TAHU/MENOLAK", lewati ke Id10305.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question aims to find out whether the deceased person was known to be pregnant or possibly potentially pregnant at the time of death. In some cases of early pregnancy, a missed period might not be known even by the closest female relatives. However, in a more advanced pregnancy, above 2–3 months, this is generally known by household members. Probe for information carefully and record the answer. If the woman was known to be pregnant at death or died during the labor process or delivery (giving birth), then the answer to this question must be “YES”. If "NO/DON'T KNOW/REFUSE", skip to Id10305.</span>`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`. (BT note: Cleanly uses 'terlambat haid' (late/delayed period).)

### M231. `question / Id10303 / hint`
- **Item:** `question / Id10303 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was the period overdue for less than 4 weeks (interviewer to enter 3 weeks) or for at least 4 weeks (interviewer to enter 5 weeks)?. Less than 1 week=0. 7 days=1 week. Enter "99" for "don't know." Enter "88" for "refuse."`
- **Previous Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah terlambat haid kurang dari 4 minggu (pewawancara memasukkan 3 minggu) atau setidaknya 4 minggu (pewawancara memasukkan 5 minggu)?. Kurang dari 1 minggu=0. 7 hari=1 minggu. Masukkan "99" untuk "tidak tahu." Masukkan "88" untuk "menolak menjawab."`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask: Was the period late for less than 4 weeks (interviewer enters 3 weeks) or at least 4 weeks (interviewer enters 5 weeks)?. Less than 1 week=0. 7 days=1 week. Enter "99" for "don't know." Enter "88" for "refuse to answer."`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah terlambat haid kurang dari 4 minggu (pewawancara memasukkan 3 minggu) atau setidaknya 4 minggu (pewawancara memasukkan 5 minggu)? Kurang dari 1 minggu=0. 7 hari=1 minggu. Masukkan "99" untuk "tidak tahu." Masukkan "88" untuk "menolak menjawab."`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Was the period overdue by less than 4 weeks (interviewer enters 3 weeks) or at least 4 weeks (interviewer enters 5 weeks)? Less than 1 week=0. 7 days=1 week. Enter "99" for "don't know." Enter "88" for "refuses to answer."`
- **Clinical / Verbal Autopsy Rationale:** Stray copied punctuation artifact (`'? .'` / `')?.` / `':.'` / `';.'`); clean punctuation. Restore missing closing parenthesis on 5 minggu. (BT note: Has ')?.' punctuation.)

### M232. `question / Id10304_a / label`
- **Item:** `question / Id10304_a / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10304_a)  Did she faint when she had the sharp abdominal pain?`
- **Previous Text:** `(Id10304_a)  Apakah ia pingsan saat mengalami nyeri (sakit) perut yang menusuk tersebut?`
- **Blind Back-Translation (Before):** `(Id10304_a)  Did she faint when experiencing that sharp/stabbing abdominal/stomach pain (ache)?`
- **Corrected Text:** `(Id10304_a) Apakah ia pingsan saat mengalami nyeri (sakit) perut yang menusuk tersebut?`
- **Verified Back-Translation (After):** `(Id10304_a) Did she faint while experiencing that stabbing abdominal pain (ache)?`
- **Clinical / Verbal Autopsy Rationale:** Consistency / living-checklist sweep.

### M233. `question / Id10305 / guidance_hint`
- **Item:** `question / Id10305 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question aims to determine if the deceased was pregnant at the time of death. That is, a “YES” response to this question means a foetus or baby remained in the mother’s body after she died. If she was already in labour or actively aborting - please answer “NO” to this question. Knowledge of pregnancy may be obvious after about 3 months. However, earlier than this, when the period is overdue only by a few weeks, it may be known to only immediate relatives such as the husband or sister. Confirmation of pregnancy is an important diagnostic contribution to the cause of death. Note that the question will be asked even following a “NO” response to Id10296 (Did she ever have a period or menstruate). This is to ensure that all pregnant women are captured, such as the case of a young woman getting pregnant before observing her first period, or in the case of a false negative response to Id10296. If the response to Id10305 is "YES", then skip to question Id10304. If the respondent states that she was not pregnant or that the death occurred during or after delivery when she was already not carrying the foetus/baby, record the answer to this question as "NO"; and proceed to the next question. If the response to Id10305 is "DK/Ref", continue to the next question. </span>`
- **Previous Text:** `<span style="color:blue">Pertanyaan ini bertujuan untuk mengetahui apakah orang yang meninggal sedang hamil pada saat kematian. Artinya, jawaban “YA” untuk pertanyaan ini berarti janin atau bayi masih berada di dalam tubuh ibu setelah ia meninggal. Jika ia sudah mengalami nyeri persalinan atau sedang dalam proses aborsi (pengguguran kandungan) - harap jawab “TIDAK” untuk pertanyaan ini. Informasi mengenai kehamilan mungkin terlihat jelas setelah sekitar 3 bulan. Namun, sebelum waktu ini, saat telat haid baru beberapa minggu, hal ini mungkin hanya diketahui oleh kerabat dekat seperti suami atau saudara perempuan. Kepastian kehamilan merupakan petunjuk penting untuk menentukan penyebab kematian. Perhatikan bahwa pertanyaan ini akan tetap ditanyakan meskipun jawaban untuk Id10296 (Apakah ia pernah mengalami menstruasi atau haid) adalah “TIDAK”. Hal ini untuk memastikan semua perempuan hamil tercakup, seperti kasus perempuan muda yang hamil sebelum mengalami menstruasi pertamanya, atau jika ada jawaban negatif yang keliru pada Id10296. Jika jawaban untuk Id10305 adalah "YA", lanjutkan ke pertanyaan Id10304. Jika responden menyatakan bahwa ia tidak hamil atau bahwa kematian terjadi saat atau setelah persalinan (melahirkan) ketika ia sudah tidak lagi mengandung janin/bayi, catat jawaban untuk pertanyaan ini sebagai "TIDAK"; dan lanjutkan ke pertanyaan berikutnya. Jika jawaban untuk Id10305 adalah "Tidak Tahu/Menolak menjawab", lanjutkan ke pertanyaan berikutnya. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question aims to find out whether the deceased person was pregnant at the time of death. Meaning, a “YES” answer to this question means the fetus or baby was still inside the mother's body after she died. If she was already experiencing labor pains or was in the process of abortion (termination of pregnancy) - please answer “NO” to this question. Information regarding pregnancy may be clearly apparent after about 3 months. However, prior to this time, when a period is only delayed by a few weeks, this might only be known by close relatives such as a husband or sister. Confirmation of pregnancy is an important clue for determining the cause of death. Note that this question will still be asked even if the answer for Id10296 (Did she ever experience menstruation or periods) is “NO”. This is to ensure all pregnant women are covered, such as cases of a young woman becoming pregnant before experiencing her first menstruation, or if there was an erroneous negative answer on Id10296. If the answer for Id10305 is "YES", proceed to question Id10304. If the respondent states that she was not pregnant or that death occurred during or after delivery (childbirth) when she was no longer carrying the fetus/baby, record the answer to this question as "NO"; and proceed to the next question. If the answer for Id10305 is "Don't Know/Refused to answer", proceed to the next question. </span>`
- **Corrected Text:** `<span style="color:blue">Pertanyaan ini bertujuan untuk mengetahui apakah orang yang meninggal sedang hamil pada saat kematian. Artinya, jawaban “YA” untuk pertanyaan ini berarti janin atau bayi masih berada di dalam tubuh ibu setelah ia meninggal. Jika ia sudah mengalami proses persalinan atau sedang dalam proses aborsi (penghentian kehamilan) - harap jawab “TIDAK” untuk pertanyaan ini. Informasi mengenai kehamilan mungkin terlihat jelas setelah sekitar 3 bulan. Namun, sebelum waktu ini, saat telat haid baru beberapa minggu, hal ini mungkin hanya diketahui oleh kerabat dekat seperti suami atau saudara perempuan. Kepastian kehamilan merupakan petunjuk penting untuk menentukan penyebab kematian. Perhatikan bahwa pertanyaan ini akan tetap ditanyakan meskipun jawaban untuk Id10296 (Apakah ia pernah mengalami menstruasi atau haid) adalah “TIDAK”. Hal ini untuk memastikan semua perempuan hamil tercakup, seperti kasus perempuan muda yang hamil sebelum mengalami menstruasi pertamanya, atau jika ada jawaban negatif yang keliru pada Id10296. Jika jawaban untuk Id10305 adalah "YA", lanjutkan ke pertanyaan Id10304. Jika responden menyatakan bahwa ia tidak hamil atau bahwa kematian terjadi saat atau setelah persalinan (melahirkan) ketika ia sudah tidak lagi mengandung janin/bayi, catat jawaban untuk pertanyaan ini sebagai "TIDAK"; dan lanjutkan ke pertanyaan berikutnya. Jika jawaban untuk Id10305 adalah "Tidak Tahu/Menolak menjawab", lanjutkan ke pertanyaan berikutnya. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question aims to find out whether the deceased person was pregnant at the time of death. That is, a “YES” answer to this question means the fetus or baby was still inside the mother's body after she died. If she had already undergone the labor process or was in the process of an abortion (termination of pregnancy) - please answer “NO” for this question. Information about pregnancy may be clearly visible after about 3 months. However, before this time, when the missed period is only a few weeks, this may only be known by close relatives such as a husband or sister. Certainty of pregnancy is an important clue for determining the cause of death. Note that this question will still be asked even if the answer to Id10296 (Did she ever experience menstruation or period) is “NO”. This is to ensure all pregnant women are covered, such as the case of a young woman who became pregnant before experiencing her first menstruation, or if there was an erroneous negative answer on Id10296. If the answer to Id10305 is "YES", continue to question Id10304. If the respondent states that she was not pregnant or that death occurred during or after delivery (giving birth) when she was no longer carrying the fetus/baby, record the answer to this question as "NO"; and continue to the next question. If the answer to Id10305 is "Don't Know/Refuse to answer", continue to the next question. </span>`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`). Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M234. `question / Id10305 / hint`
- **Item:** `question / Id10305 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `A "Yes" response to this question means a foetus or baby remained in the mother's body after she died. If she was already in labour or actively aborting  - please answer "NO" to Id10305.`
- **Previous Text:** `Jawaban "Ya" untuk pertanyaan ini berarti janin atau bayi masih berada di dalam tubuh ibu setelah ia meninggal. Jika ia sudah mengalami nyeri persalinan atau sedang dalam proses aborsi (pengguguran kandungan) - harap jawab "TIDAK" untuk Id10305.`
- **Blind Back-Translation (Before):** `An answer of "Yes" to this question means the fetus or baby was still inside the mother's body after she died. If she was already experiencing labor pains or was in the process of an abortion (pregnancy termination) - please answer "NO" for Id10305.`
- **Corrected Text:** `Jawaban "Ya" untuk pertanyaan ini berarti janin atau bayi masih berada di dalam tubuh ibu setelah ia meninggal. Jika ia sudah mengalami proses persalinan atau sedang dalam proses aborsi (penghentian kehamilan) - harap jawab "TIDAK" untuk Id10305.`
- **Verified Back-Translation (After):** `A "Yes" answer to this question means the fetus or baby was still inside the mother's body after she died. If she had already undergone the labor process or was in the process of an abortion (termination of pregnancy) - please answer "NO" for Id10305.`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`). Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M235. `question / Id10305 / label`
- **Item:** `question / Id10305 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10305) Was she pregnant  and not yet in labour at the time of death?`
- **Previous Text:** `(Id10305) Apakah ia sedang hamil dan belum mengalami nyeri persalinan pada saat kematian?`
- **Blind Back-Translation (Before):** `(Id10305) Was she pregnant and not yet experiencing labor pains at the time of death?`
- **Corrected Text:** `(Id10305) Apakah ia sedang hamil dan belum mengalami proses persalinan pada saat kematian?`
- **Verified Back-Translation (After):** `(Id10305) Was she pregnant and had not yet undergone the labor process at the time of death?`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M236. `question / Id10308 / label`
- **Item:** `question / Id10308 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10308) Did she die less than 1 year after delivery, abortion or miscarriage?`
- **Previous Text:** `(Id10308) Apakah ia meninggal kurang dari 1 tahun setelah persalinan (melahirkan), aborsi (pengguguran kandungan), atau keguguran?`
- **Blind Back-Translation (Before):** `(Id10308) Did she die less than 1 year after delivery (childbirth), abortion (termination of pregnancy), or miscarriage?`
- **Corrected Text:** `(Id10308) Apakah ia meninggal kurang dari 1 tahun setelah persalinan (melahirkan), aborsi (penghentian kehamilan), atau keguguran?`
- **Verified Back-Translation (After):** `(Id10308) Did she die less than 1 year after delivery (giving birth), abortion (termination of pregnancy), or miscarriage?`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`). [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M237. `question / Id10309 / guidance_hint`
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
<span style="color:blue">Pertanyaan ini ditujukan untuk mencatat durasi sebenarnya dari kehamilan dalam hitungan bulan, pada saat kematian. Tuliskan jumlah bulan lengkap dari kehamilan, mis. 7,5 bulan ditulis sebagai 7 bulan. Jawaban yang valid adalah antara 0 dan 11. Jika jawabannya lebih dari 11 bulan, konfirmasi jawabannya dan masukkan “11”. Jika responden tidak dapat mengingat durasinya secara pasti, bantu arahkan dan catat sesuai dengan apa yang relevan secara medis untuk dicatat. Jika kehamilan berlangsung:</span>
<span style="color:blue">● kurang dari 6 bulan - pewawancara memasukkan 5 bulan;</span>
<span style="color:blue">● atau lebih dari 6 bulan – pewawancara memasukkan 7 bulan.</span>
<span style="color:blue">Untuk tidak tahu, masukkan “99”. Untuk menolak menjawab, masukkan “88”.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This question is aimed at recording the actual duration of pregnancy in months, at the time of death. Write the number of completed months of pregnancy, e.g. 7.5 [7,5] months is written as 7 months. A valid answer is between 0 and 11. If the answer is more than 11 months, confirm the answer and enter “11”. If the respondent cannot recall the duration exactly, prompt and record according to what is medically relevant to record. If pregnancy lasted:</span>
<span style="color:blue">● less than 6 months - interviewer enters 5 months;</span>
<span style="color:blue">● or more than 6 months – interviewer enters 7 months.</span>
<span style="color:blue">For don't know, enter “99”. For refused to answer, enter “88”.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Pertanyaan ini ditujukan untuk mencatat durasi sebenarnya dari kehamilan dalam hitungan bulan, pada saat kematian. Tuliskan jumlah bulan lengkap dari kehamilan, mis. 7,5 bulan ditulis sebagai 7 bulan. Jawaban yang valid adalah antara 0 dan 11. Jika jawabannya lebih dari 11 bulan, konfirmasi jawabannya dan masukkan “11”. Jika responden tidak dapat mengingat durasinya secara pasti, bantu arahkan dan catat sesuai dengan apa yang relevan secara medis untuk dicatat. Jika kehamilan berlangsung:</span>
<span style="color:blue">● kurang dari 6 bulan - pewawancara memasukkan 5 bulan;</span>
<span style="color:blue">● atau setidaknya 6 bulan – pewawancara memasukkan 7 bulan.</span>
<span style="color:blue">Untuk tidak tahu, masukkan “99”. Untuk menolak menjawab, masukkan “88”.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question is intended to record the actual duration of the pregnancy in months, at the time of death. Write the number of completed months of pregnancy, e.g., 7.5 months is written as 7 months. Valid answers are between 0 and 11. If the answer is more than 11 months, confirm the answer and enter “11”. If the respondent cannot remember the exact duration, help guide them and record according to what is medically relevant to record. If the pregnancy lasted:</span>
<span style="color:blue">● less than 6 months - interviewer enters 5 months;</span>
<span style="color:blue">● or at least 6 months – interviewer enters 7 months.</span>
<span style="color:blue">For don't know, enter “99”. For refuse to answer, enter “88”.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'kurang dari 6 bulan'` (<6 months) vs `'lebih dari 6 bulan'` (>6 months), leaving exact 6 months excluded; change upper branch to `'setidaknya 6 bulan'` (>=6 months). (BT note: Note boundary gap: < 6 months vs > 6 months (excludes exact 6 months).)

### M238. `question / Id10309 / hint`
- **Item:** `question / Id10309 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was she pregnant for less than 6 months (interviewer to enter 5 months) or for more than 6 months (interviewer to enter 7 months)?.  For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `Jika responden tidak dapat menjawab, bantu arahkan: Apakah almarhumah hamil kurang dari 6 bulan (pewawancara memasukkan 5 bulan) atau lebih dari 6 bulan (pewawancara memasukkan 7 bulan)?. Untuk tidak tahu, masukkan "99." Untuk menolak menjawab, masukkan "88."`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, help guide: Was the deceased pregnant less than 6 months (interviewer enters 5 months) or more than 6 months (interviewer enters 7 months)?. For don't know, enter "99." For refusing to answer, enter "88."`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah almarhumah hamil kurang dari 6 bulan (pewawancara memasukkan 5 bulan) atau setidaknya 6 bulan (pewawancara memasukkan 7 bulan)? Untuk tidak tahu, masukkan "99." Untuk menolak menjawab, masukkan "88."`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Was the deceased (female) pregnant for less than 6 months (interviewer enters 5 months) or at least 6 months (interviewer enters 7 months)? For don't know, enter "99." For refuses to answer, enter "88."`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'kurang dari 6 bulan'` (<6 months) vs `'lebih dari 6 bulan'` (>6 months), leaving exact 6 months excluded; change upper branch to `'setidaknya 6 bulan'` (>=6 months). Stray copied punctuation artifact (`'? .'` / `')?.` / `':.'` / `';.'`); clean punctuation. Restore missing closing parenthesis on 7 bulan. (BT note: Literally 'kurang dari 6 bulan' (<6) vs 'lebih dari 6 bulan' (>6), omitting exact 6 months; has ')?.' punctuation.)

### M239. `question / Id10310 / label`
- **Item:** `question / Id10310 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `[ Please confirm that in the 12 months prior to her death, the woman was not pregnant, she did not have a delivery and she also did not have an abortion or miscarriage.]`
- **Previous Text:** `[ Mohon konfirmasi bahwa dalam 12 bulan sebelum kematiannya, wanita tersebut tidak hamil, tidak menjalani persalinan (melahirkan), dan juga tidak mengalami aborsi (pengguguran kandungan) atau keguguran. ]`
- **Blind Back-Translation (Before):** `[ Please confirm that in the 12 months before her death, the woman was not pregnant, did not undergo delivery (childbirth), and also did not experience an abortion (termination of pregnancy) or miscarriage. ]`
- **Corrected Text:** `[ Mohon konfirmasi bahwa dalam 12 bulan sebelum kematiannya, wanita tersebut tidak hamil, tidak menjalani persalinan (melahirkan), dan juga tidak mengalami aborsi (penghentian kehamilan) atau keguguran. ]`
- **Verified Back-Translation (After):** `[ Please confirm that within the 12 months before her death, the woman was not pregnant, did not undergo delivery (giving birth), and also did not experience an abortion (termination of pregnancy) or miscarriage. ]`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`).

### M240. `question / Id10312 / guidance_hint`
- **Item:** `question / Id10312 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is to confirm whether the death occurred during the process of delivering the baby, i.e. the death occurred after the labour pains had started and some signs of progression of labour had been observed. However, the death occurred before the delivery was completed. Complete delivery is defined as delivery of the baby. Cases in which death occurs from incomplete placental delivery should be considered post partum. This determination may be sometimes difficult for respondents who are not familiar with the process of labour – hence the choice of respondent is important – where available, a female relative with close proximity should be chosen as the respondent, even if not a member of the household. A “YES” response to this question excludes women dying during abortion or miscarriage. If the answer is "YES", then skip to Id10309. If the answer is "NO/DK/Ref", continue to Id10313. </span>`
- **Previous Text:** `<span style="color:blue">Pertanyaan ini untuk memastikan apakah kematian terjadi selama proses persalinan (melahirkan) bayi, yaitu kematian terjadi setelah nyeri persalinan dimulai dan beberapa tanda kemajuan persalinan telah terlihat. Namun, kematian terjadi sebelum persalinan (melahirkan) selesai. Persalinan selesai didefinisikan sebagai lahirnya bayi. Kasus di mana kematian terjadi karena keluarnya plasenta (ari-ari) yang tidak lengkap harus dianggap sebagai pascapersalinan. Penentuan ini terkadang sulit bagi responden yang tidak memahami proses nyeri persalinan – oleh karena itu pemilihan responden sangat penting – jika ada, kerabat perempuan yang dekat harus dipilih sebagai responden, meskipun bukan anggota rumah tangga. Jawaban "YA" untuk pertanyaan ini mengecualikan wanita yang meninggal saat aborsi (pengguguran kandungan) atau keguguran. Jika jawabannya "YA", lewati ke Id10309. Jika jawabannya "TIDAK/TIDAK TAHU/MENOLAK", lanjutkan ke Id10313.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is to confirm whether death occurred during the process of delivery (childbirth) of the baby, i.e. death occurred after labor pains started and some signs of labor progress had been seen. However, death occurred before delivery (childbirth) was completed. Completed delivery is defined as the birth of the baby. Cases where death occurs due to incomplete expulsion of the placenta (afterbirth / ari-ari) must be counted as postpartum. This determination is sometimes difficult for respondents unfamiliar with the labor process – therefore respondent selection is very important – if available, a close female relative should be selected as respondent, even if not a household member. A "YES" answer to this question excludes women dying during abortion (termination of pregnancy) or miscarriage. If the answer is "YES", skip to Id10309. If the answer is "NO/DON'T KNOW/REFUSED", proceed to Id10313.</span>`
- **Corrected Text:** `<span style="color:blue">Pertanyaan ini untuk memastikan apakah kematian terjadi selama proses persalinan (melahirkan) bayi, yaitu kematian terjadi setelah nyeri persalinan dimulai dan beberapa tanda kemajuan persalinan telah terlihat. Namun, kematian terjadi sebelum persalinan (melahirkan) selesai. Persalinan selesai didefinisikan sebagai lahirnya bayi. Kasus di mana kematian terjadi karena keluarnya plasenta (ari-ari) yang tidak lengkap harus dianggap sebagai pascapersalinan. Penentuan ini terkadang sulit bagi responden yang tidak memahami proses persalinan – oleh karena itu pemilihan responden sangat penting – jika ada, kerabat perempuan yang dekat harus dipilih sebagai responden, meskipun bukan anggota rumah tangga. Jawaban "YA" untuk pertanyaan ini mengecualikan wanita yang meninggal saat aborsi (penghentian kehamilan) atau keguguran. Jika jawabannya "YA", lewati ke Id10309. Jika jawabannya "TIDAK/TIDAK TAHU/MENOLAK", lanjutkan ke Id10313.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is to ascertain whether the death occurred during the process of labor (giving birth) of the baby, namely death occurred after labor pains began and some signs of labor progress were seen. However, death occurred before labor (delivery) was completed. Completed delivery is defined as the birth of the baby. Cases where death occurred due to incomplete expulsion of the placenta (afterbirth) should be considered postpartum. This determination is sometimes difficult for respondents who do not understand the labor process – therefore respondent selection is very important – if available, a close female relative should be selected as the respondent, even if not a household member. A "YES" answer to this question excludes women who died during an abortion (termination of pregnancy) or miscarriage. If the answer is "YES", skip to Id10309. If the answer is "NO/DON'T KNOW/REFUSE", continue to Id10313.</span>`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`). Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`. Remove duplicated word proses in proses persalinan.

### M241. `question / Id10312 / hint`
- **Item:** `question / Id10312 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `A "Yes" response to this question excludes women dying during abortion or miscarriage.`
- **Previous Text:** `Jawaban "Ya" untuk pertanyaan ini mengecualikan wanita yang meninggal saat aborsi (pengguguran kandungan) atau keguguran.`
- **Blind Back-Translation (Before):** `An answer of "Yes" to this question excludes women who died during an abortion (pregnancy termination) or miscarriage.`
- **Corrected Text:** `Jawaban "Ya" untuk pertanyaan ini mengecualikan wanita yang meninggal saat aborsi (penghentian kehamilan) atau keguguran.`
- **Verified Back-Translation (After):** `A "Yes" answer to this question excludes women who died during an abortion (termination of pregnancy) or miscarriage.`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`).

### M242. `question / Id10312 / label`
- **Item:** `question / Id10312 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10312) Did she die during labour or delivery?`
- **Previous Text:** `(Id10312) Apakah almarhumah meninggal saat mengalami nyeri persalinan atau saat persalinan (melahirkan)?`
- **Blind Back-Translation (Before):** `(Id10312) Did the deceased woman die while experiencing labor pains or during delivery (childbirth)?`
- **Corrected Text:** `(Id10312) Apakah almarhumah meninggal saat mengalami proses persalinan atau saat persalinan (melahirkan)?`
- **Verified Back-Translation (After):** `(Id10312) Did the deceased woman die while experiencing the labor process or during delivery (giving birth)?`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`. [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M243. `question / Id10313 / guidance_hint`
- **Item:** `question / Id10313 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Most maternal deaths occur just after the delivery. This question is to confirm that the death occurred after the baby was delivered, and not during pregnancy or labour (period of delivery).Note that a maternal death is relevant up to 1 year after delivering a baby. If "YES", proceed to Id10314. If "NO/DK/Ref", skip to Id10334.</span>`
- **Previous Text:** `<span style="color:blue">Sebagian besar kematian maternal (kematian ibu) terjadi tepat setelah persalinan (melahirkan). Pertanyaan ini untuk memastikan bahwa kematian terjadi setelah bayi dilahirkan, dan bukan selama kehamilan atau nyeri persalinan (periode persalinan). Perhatikan bahwa kematian maternal relevan hingga 1 tahun setelah melahirkan bayi. Jika "YA", lanjutkan ke Id10314. Jika "TIDAK/TIDAK TAHU/MENOLAK", lewati ke Id10334.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Most maternal deaths occur right after delivery (childbirth). This question is to confirm that death occurred after the baby was delivered, and not during pregnancy or labor pains (the delivery period). Note that maternal death is relevant up to 1 year after delivering a baby. If "YES", proceed to Id10314. If "NO/DON'T KNOW/REFUSED", skip to Id10334.</span>`
- **Corrected Text:** `<span style="color:blue">Sebagian besar kematian maternal (kematian ibu) terjadi tepat setelah persalinan (melahirkan). Pertanyaan ini untuk memastikan bahwa kematian terjadi setelah bayi dilahirkan, dan bukan selama kehamilan atau proses persalinan (periode persalinan). Perhatikan bahwa kematian maternal relevan hingga 1 tahun setelah melahirkan bayi. Jika "YA", lanjutkan ke Id10314. Jika "TIDAK/TIDAK TAHU/MENOLAK", lewati ke Id10334.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Most maternal deaths (mother deaths) occur right after delivery (giving birth). This question is to ensure that death occurred after the baby was born, and not during pregnancy or the labor process (labor period). Note that maternal death is relevant up to 1 year after giving birth to a baby. If "YES", continue to Id10314. If "NO/DON'T KNOW/REFUSE", skip to Id10334.</span>`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M244. `question / Id10314 / guidance_hint`
- **Item:** `question / Id10314 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is used to ascertain the time period between delivery and death. Several maternal causes are known to cause death within the first day after delivery, most importantly bleeding that occurs after delivery of the baby. If "YES", skip to Id10309. If "NO/DK/Ref", continue to the next question. </span>`
- **Previous Text:** `<span style="color:blue">Pertanyaan ini digunakan untuk memastikan rentang waktu antara persalinan (melahirkan) dan kematian. Beberapa penyebab pada ibu diketahui menyebabkan kematian dalam hari pertama setelah persalinan (melahirkan), terutama perdarahan yang terjadi setelah persalinan (melahirkan) bayi. Jika "YA", lewati ke Id10309. Jika "TIDAK/TT/Tolak", lanjutkan ke pertanyaan berikutnya. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is used to confirm the time interval between delivery (childbirth) and death. Several maternal causes are known to cause death within the first day after delivery (childbirth), especially bleeding occurring after delivering the baby. If "YES", skip to Id10309. If "NO/DK [TT]/Refused [Tolak]", proceed to the next question. </span>`
- **Corrected Text:** `<span style="color:blue">Pertanyaan ini digunakan untuk memastikan rentang waktu antara persalinan (melahirkan) dan kematian. Beberapa penyebab pada ibu diketahui menyebabkan kematian dalam hari pertama setelah persalinan (melahirkan), terutama perdarahan yang terjadi setelah persalinan (melahirkan) bayi. Jika "YA", lewati ke Id10309. Jika "TIDAK/Tidak tahu/Menolak menjawab", lanjutkan ke pertanyaan berikutnya. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is used to ascertain the time interval between delivery (giving birth) and death. Several maternal causes are known to cause death within the first day after delivery (giving birth), especially bleeding that occurs after delivery (birth) of the baby. If "YES", skip to Id10309. If "NO/Don't know/Refuse to answer", continue to the next question. </span>`
- **Clinical / Verbal Autopsy Rationale:** Expand opaque DK/Ref shorthand TT/Tolak.

### M245. `question / Id10320 / guidance_hint`
- **Item:** `question / Id10320 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask and record whether any of the child births had taken place through operations. The history of previous Caesarean sections increases the risk of certain maternal causes of death. Some respondents may not be aware of the term Caesarean section so you can also ask about a surgical or operative abdominal delivery.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan dan catat apakah ada kelahiran anak yang dilakukan melalui operasi. Riwayat operasi sesar sebelumnya meningkatkan risiko penyebab kematian ibu tertentu. Beberapa responden mungkin belum tahu istilah operasi sesar (Caesarean section), sehingga Anda juga dapat menanyakan tentang persalinan (melahirkan) melalui operasi bedah perut.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask and record whether any childbirths were performed via surgery. A history of previous Caesarean surgery increases the risk of certain maternal causes of death. Some respondents may not know the term Caesarean surgery (Caesarean section), so you may also ask about delivery (childbirth) via abdominal surgery.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan dan catat apakah ada kelahiran anak yang dilakukan melalui operasi. Riwayat operasi sesar sebelumnya meningkatkan risiko penyebab kematian ibu tertentu. Beberapa responden mungkin belum tahu istilah operasi sesar, sehingga Anda juga dapat menanyakan tentang persalinan (melahirkan) melalui operasi bedah perut.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask and record whether any childbirth was performed through surgery. A history of previous cesarean section increases the risk of certain causes of maternal death. Some respondents may not yet know the term cesarean section, so you can also ask about delivery (giving birth) through abdominal surgery.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English parenthetical `'(Caesarean section)'`. (BT note: Contains parenthetical English '(Caesarean section)'.)

### M246. `question / Id10322_b / guidance_hint`
- **Item:** `question / Id10322_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Foul smelling vaginal discharge is indicative of infection of the birth canal, and can be noticed after delivery or abortion. There may be accompanying signs of pain in the lower abdomen and fever. Probe carefully and record the responses. For women that had an abortion or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) skip to Id10319. Otherwise, continue to Id10331. NOTE: The following questions Id10331-Id10337 are only relevant for women that died during or post-delivery (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES).</span>`
- **Previous Text:** `<span style="color:blue">Cairan vagina yang berbau busuk menandakan adanya infeksi pada jalan lahir, dan dapat terlihat setelah persalinan (melahirkan) atau aborsi (pengguguran kandungan). Gejala ini mungkin disertai dengan tanda-tanda nyeri (sakit) di perut bagian bawah dan demam. Gali informasi secara seksama dan catat jawabannya. Untuk wanita yang mengalami aborsi (pengguguran kandungan) atau keguguran (yaitu, Id10334=YA; (Id10313=TIDAK dan Id10308=YA)) lewati ke Id10319. Jika tidak, lanjutkan ke Id10331. CATATAN: Pertanyaan-pertanyaan berikut (Id10331-Id10337) hanya relevan untuk wanita yang meninggal selama atau setelah persalinan (melahirkan) (yaitu, Id10312=YA; Id10313=YA; Id10313=YA dan Id10308=YA).</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Foul-smelling vaginal discharge indicates an infection in the birth canal, and may be seen after delivery (childbirth) or abortion (termination of pregnancy). This symptom may be accompanied by signs of pain in the lower belly and fever. Probe carefully and record the answer. For women who experienced abortion (termination of pregnancy) or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) skip to Id10319. Otherwise, proceed to Id10331. NOTE: The following questions (Id10331-Id10337) are only relevant for women who died during or after delivery (childbirth) (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES).</span>`
- **Corrected Text:** `<span style="color:blue">Cairan vagina yang berbau busuk menandakan adanya infeksi pada jalan lahir, dan dapat terlihat setelah persalinan (melahirkan) atau aborsi (penghentian kehamilan). Gejala ini mungkin disertai dengan tanda-tanda nyeri (sakit) di perut bagian bawah dan demam. Gali informasi secara seksama dan catat jawabannya. Untuk wanita yang mengalami aborsi (penghentian kehamilan) atau keguguran (yaitu, Id10334=YA; (Id10313=TIDAK dan Id10308=YA)) lewati ke Id10319. Jika tidak, lanjutkan ke Id10331. CATATAN: Pertanyaan-pertanyaan berikut (Id10331-Id10337) hanya relevan untuk wanita yang meninggal selama atau setelah persalinan (melahirkan) (yaitu, Id10312=YA; Id10313=YA; Id10313=YA dan Id10308=YA).</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Foul-smelling vaginal discharge indicates an infection in the birth canal, and may be seen after delivery (giving birth) or abortion (termination of pregnancy). This symptom may be accompanied by signs of pain (ache) in the lower abdomen and fever. Probe information carefully and record the answer. For women who experienced an abortion (termination of pregnancy) or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) skip to Id10319. Otherwise, continue to Id10331. NOTE: The following questions (Id10331-Id10337) are only relevant for women who died during or after delivery (giving birth) (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES).</span>`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`).

### M247. `question / Id10322_b / label`
- **Item:** `question / Id10322_b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10322_b) Did she have foul smelling vaginal discharge after delivery/abortion?`
- **Previous Text:** `(Id10322_b) Apakah almarhumah mengeluarkan cairan vagina yang berbau busuk setelah persalinan (melahirkan)/aborsi (pengguguran kandungan)?`
- **Blind Back-Translation (Before):** `(Id10322_b) Did the deceased woman have a foul-smelling vaginal discharge after delivery (childbirth)/abortion (termination of pregnancy)?`
- **Corrected Text:** `(Id10322_b) Apakah almarhumah mengeluarkan cairan vagina yang berbau busuk setelah persalinan (melahirkan)/aborsi (penghentian kehamilan)?`
- **Verified Back-Translation (After):** `(Id10322_b) Did the deceased woman have foul-smelling vaginal discharge after delivery (giving birth)/abortion (termination of pregnancy)?`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`). (BT note: Omits explicit 'atau keguguran' (or miscarriage) here.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M248. `question / Id10323 / guidance_hint`
- **Item:** `question / Id10323 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Convulsions are rapid twitching or jerking movements of parts of the limbs or sometimes the entire limbs which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements. Convulsions are a serious sign, and are usually remembered by observers, and hence reported by respondents. Confirm the definition of convulsions carefully, if necessary with a demonstration, and record the response accordingly. Convulsions can indicate eclampsia (toxaemia of pregnancy), epilepsy, or several other serious medical conditions. The timing of the onset of these convulsions is important to distinguish the condition. Note that the last 3 months of pregnancy refers to the 7th-9th months of a full-term pregnancy.</span>`
- **Previous Text:** `<span style="color:blue">Kejang adalah gerakan menyentak atau kedutan cepat pada sebagian atau terkadang seluruh anggota tubuh yang sering kali mereda dengan hilangnya kesadaran. Istilah umum untuk kejang adalah 'step' atau ayan, dan sering kali ada istilah lokal untuk gerakan semacam itu. Kejang adalah tanda yang serius, dan biasanya diingat oleh orang yang melihatnya, sehingga dilaporkan oleh responden. Pastikan definisi kejang secara seksama, jika perlu dengan peragaan, dan catat jawabannya dengan tepat. Kejang dapat mengindikasikan eklamsia (keracunan kehamilan), epilepsi, atau beberapa kondisi medis serius lainnya. Waktu terjadinya kejang ini penting untuk membedakan kondisinya. Perhatikan bahwa 3 bulan terakhir kehamilan mengacu pada bulan ke-7 hingga ke-9 dari kehamilan cukup bulan.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Convulsions are rapid jerking or twitching movements in parts of or sometimes entire limbs that often subside with loss of consciousness. Common terms for convulsions are 'step' or ayan (epilepsy), and often there are local terms for movements like that. Convulsions are a serious sign, and are usually remembered by those who saw them, and thus reported by respondents. Confirm the definition of convulsions carefully, if necessary with a demonstration, and record the answer accurately. Convulsions can indicate eclampsia (pregnancy toxemia), epilepsy, or several other serious medical conditions. The timing of these convulsions is important to distinguish the condition. Note that the last 3 months of pregnancy refer to the 7th to 9th months of a full-term pregnancy.</span>`
- **Corrected Text:** `<span style="color:blue">Kejang adalah gerakan menyentak atau kedutan cepat pada sebagian atau terkadang seluruh anggota tubuh yang sering kali mereda dengan hilangnya kesadaran. Istilah umum untuk kejang adalah 'step' atau kejang-kejang, dan sering kali ada istilah lokal untuk gerakan semacam itu. Kejang adalah tanda yang serius, dan biasanya diingat oleh orang yang melihatnya, sehingga dilaporkan oleh responden. Pastikan definisi kejang secara seksama, jika perlu dengan peragaan, dan catat jawabannya dengan tepat. Kejang dapat mengindikasikan eklamsia (keracunan kehamilan), epilepsi, atau beberapa kondisi medis serius lainnya. Waktu terjadinya kejang ini penting untuk membedakan kondisinya. Perhatikan bahwa 3 bulan terakhir kehamilan mengacu pada bulan ke-7 hingga ke-9 dari kehamilan cukup bulan.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Convulsions are rapid jerking or twitching movements of part or sometimes all of the body limbs that often subside with loss of consciousness. Common terms for convulsions are 'step' or fits/convulsions, and there are often local terms for such movements. Convulsions are a serious sign, and are usually remembered by those who see them, so they are reported by respondents. Confirm the definition of convulsions carefully, if necessary with demonstration, and record the answer accurately. Convulsions can indicate eclampsia (pregnancy poisoning), epilepsy, or several other serious medical conditions. The timing of these convulsions is important to distinguish the condition. Note that the last 3 months of pregnancy refers to the 7th to 9th months of a full-term pregnancy.</span>`
- **Clinical / Verbal Autopsy Rationale:** Conflates acute convulsions with chronic epilepsy (`'ayan'`): cites `'ayan'` as a common term for acute convulsions (`'step' atau ayan`); reserve `'ayan'` for chronic epilepsy (`Id10136`) and use `'kejang-kejang' / 'step'` (or `'sawan'`) for acute fits.

### M249. `question / Id10324 / guidance_hint`
- **Item:** `question / Id10324 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Blurred vision means dimness of sight in normal light. This may or may not be accompanied by convulsions. Blurred vision is a subjective symptom, and may not be reported by the patient to her relatives. Explain the meaning of blurred vision, and record the response accordingly. The last 3 months of pregnancy refers to the 7th-9th months of a full-term pregnancy. For women that died during pregnancy (i.e., Id10305=YES), skip to Id10319. For women that had an abortion or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) skip to Id10329_b. For women that died during or post-delivery (i.e.,  Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES), continue to Id10328.</span>`
- **Previous Text:** `<span style="color:blue">Penglihatan kabur berarti penglihatan menjadi buram atau meredup dalam pencahayaan normal. Hal ini bisa disertai atau tidak disertai dengan kejang. Penglihatan kabur merupakan gejala subjektif, dan mungkin tidak diceritakan oleh almarhumah kepada keluarganya. Jelaskan arti penglihatan kabur, dan catat jawabannya dengan sesuai. 3 bulan terakhir kehamilan mengacu pada bulan ke-7 sampai ke-9 dari kehamilan cukup bulan. Untuk perempuan yang meninggal selama masa kehamilan (yaitu, Id10305=YA), lewati ke Id10319. Untuk perempuan yang mengalami aborsi (pengguguran kandungan) atau keguguran (yaitu, Id10334=YA; (Id10313=TIDAK dan Id10308=YA)), lewati ke Id10329_b. Untuk perempuan yang meninggal saat atau setelah persalinan (melahirkan) (yaitu, Id10312=YA; Id10313=YA; Id10313=YA dan Id10308=YA), lanjutkan ke Id10328.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Blurred vision means vision becomes blurry or dimmed in normal lighting. This may or may not be accompanied by convulsions. Blurred vision is a subjective symptom, and might not have been told by the deceased to her family. Explain the meaning of blurred vision, and record the answer accordingly. The last 3 months of pregnancy refer to months 7 to 9 of a full-term pregnancy. For women who died during pregnancy (i.e., Id10305=YES), skip to Id10319. For women who experienced abortion (termination of pregnancy) or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)), skip to Id10329_b. For women who died during or after delivery (childbirth) (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES), proceed to Id10328.</span>`
- **Corrected Text:** `<span style="color:blue">Penglihatan kabur berarti penglihatan menjadi buram atau meredup dalam pencahayaan normal. Hal ini bisa disertai atau tidak disertai dengan kejang. Penglihatan kabur merupakan gejala subjektif, dan mungkin tidak diceritakan oleh almarhumah kepada keluarganya. Jelaskan arti penglihatan kabur, dan catat jawabannya dengan sesuai. 3 bulan terakhir kehamilan mengacu pada bulan ke-7 sampai ke-9 dari kehamilan cukup bulan. Untuk perempuan yang meninggal selama masa kehamilan (yaitu, Id10305=YA), lewati ke Id10319. Untuk perempuan yang mengalami aborsi (penghentian kehamilan) atau keguguran (yaitu, Id10334=YA; (Id10313=TIDAK dan Id10308=YA)), lewati ke Id10329_b. Untuk perempuan yang meninggal saat atau setelah persalinan (melahirkan) (yaitu, Id10312=YA; Id10313=YA; Id10313=YA dan Id10308=YA), lanjutkan ke Id10328.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Blurred vision means vision becomes blurry or dims in normal lighting. This may or may not be accompanied by convulsions. Blurred vision is a subjective symptom, and may not have been told by the deceased woman to her family. Explain the meaning of blurred vision, and record the answer accordingly. The last 3 months of pregnancy refers to the 7th to 9th months of a full-term pregnancy. For women who died during pregnancy (i.e., Id10305=YES), skip to Id10319. For women who experienced an abortion (termination of pregnancy) or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)), skip to Id10329_b. For women who died during or after delivery (giving birth) (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES), continue to Id10328.</span>`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`).

### M250. `question / Id10324 / hint`
- **Item:** `question / Id10324 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The last 3 months of pregnancy refers to the 7th-9th months of a full term pregnancy.`
- **Previous Text:** `3 bulan terakhir kehamilan mengacu pada bulan ke-7 sampai ke-9 dari kehamilan cukup bulan.`
- **Blind Back-Translation (Before):** `The last 3 months of pregnancy refers to the 7th to 9th months of a full-term pregnancy.`
- **Corrected Text:** `3 bulan terakhir kehamilan mengacu pada bulan ke-7 hingga ke-9 dari kehamilan cukup bulan.`
- **Verified Back-Translation (After):** `The last 3 months of pregnancy refers to the 7th to 9th months of a full-term pregnancy.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (3x question|hint, 2 variants): standardize to single canonical Indonesian phrasing (`3 bulan terakhir kehamilan mengacu pada bulan ke-7 hingga ke-9 dari kehamilan cu...`).

### M251. `question / Id10325 / guidance_hint`
- **Item:** `question / Id10325 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question enquires about bleeding from the birth canal during the duration of pregnancy BEFORE the onset of birth pains or delivery. During pregnancy, the presence and timing of the bleeding is indicative of specific conditions. Note that the bleeding occurs while the deceased was still carrying the pregnancy. If bleeding was present, there will be following questions attempting to clarify more specific details of the timing of the bleeding during pregnancy. If "NO/DK/Ref", then skip to Id10323. NOTE: Questions Id10327, Id10323 and Id10324 are only relevant in the third trimester of pregnancy (and/or after delivery for Id10323-10324). It is important to cross check responses to these questions against the length of the pregnancy (Id10309). In the electronic version of the instrument, the questions will be skipped if pregnancy duration is below 6 months. In case of a “DK/Ref” answer to Id10309, questions Id10327, Id10323 and Id10324 should be asked as lack of exact awareness of pregnancy duration occurs not infrequently and these questions may have useful pertinent positive responses.</span>`
- **Previous Text:** `<span style="color:blue">Pertanyaan ini menanyakan tentang perdarahan dari jalan lahir selama masa kehamilan SEBELUM timbulnya rasa sakit melahirkan atau persalinan (melahirkan). Selama kehamilan, adanya dan waktu terjadinya perdarahan menunjukkan kondisi tertentu. Perhatikan bahwa perdarahan terjadi saat orang yang meninggal masih mengandung kehamilan tersebut. Jika ada perdarahan, akan ada pertanyaan lanjutan untuk memperjelas rincian waktu terjadinya perdarahan selama kehamilan. Jika "TIDAK/TT/Menolak" (NO/DK/Ref), lewati ke Id10323. CATATAN: Pertanyaan Id10327, Id10323, dan Id10324 hanya relevan pada trimester ketiga kehamilan (dan/atau setelah persalinan (melahirkan) untuk Id10323-10324). Penting untuk memeriksa silang jawaban atas pertanyaan-pertanyaan ini dengan usia kehamilan (Id10309). Pada instrumen versi elektronik, pertanyaan akan dilewati jika usia kehamilan di bawah 6 bulan. Jika jawaban Id10309 adalah "TT/Menolak" (DK/Ref), pertanyaan Id10327, Id10323, dan Id10324 harus tetap ditanyakan karena ketidaktahuan pasti mengenai usia kehamilan cukup sering terjadi dan pertanyaan-pertanyaan ini mungkin memberikan jawaban positif yang berguna.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question asks about bleeding from the birth canal during pregnancy BEFORE the onset of childbirth pains or delivery (childbirth). During pregnancy, the presence and timing of bleeding indicate specific conditions. Note that bleeding occurred while the deceased person was still carrying that pregnancy. If there was bleeding, there will be follow-up questions to clarify details of when bleeding occurred during pregnancy. If "NO/DK [TT]/Refused" (NO/DK/Ref), skip to Id10323. NOTE: Questions Id10327, Id10323, and Id10324 are only relevant in the third trimester of pregnancy (and/or after delivery (childbirth) for Id10323-10324). It is important to cross-check answers to these questions against gestational age (Id10309). In the electronic version of the instrument, questions will be skipped if gestational age is under 6 months. If the answer to Id10309 is "DK [TT]/Refused" (DK/Ref), questions Id10327, Id10323, and Id10324 must still be asked because uncertainty regarding exact gestational age occurs fairly frequently and these questions may yield useful positive answers.</span>`
- **Corrected Text:** `<span style="color:blue">Pertanyaan ini menanyakan tentang perdarahan dari jalan lahir selama masa kehamilan SEBELUM timbulnya rasa sakit melahirkan atau persalinan (melahirkan). Selama kehamilan, adanya dan waktu terjadinya perdarahan menunjukkan kondisi tertentu. Perhatikan bahwa perdarahan terjadi saat orang yang meninggal masih mengandung kehamilan tersebut. Jika ada perdarahan, akan ada pertanyaan lanjutan untuk memperjelas rincian waktu terjadinya perdarahan selama kehamilan. Jika "TIDAK/Tidak tahu/Menolak menjawab", lewati ke Id10323. CATATAN: Pertanyaan Id10327, Id10323, dan Id10324 hanya relevan pada trimester ketiga kehamilan (dan/atau setelah persalinan (melahirkan) untuk Id10323-10324). Penting untuk memeriksa silang jawaban atas pertanyaan-pertanyaan ini dengan usia kehamilan (Id10309). Pada instrumen versi elektronik, pertanyaan akan dilewati jika usia kehamilan di bawah 6 bulan. Jika jawaban Id10309 adalah "Tidak tahu/Menolak menjawab", pertanyaan Id10327, Id10323, dan Id10324 harus tetap ditanyakan karena ketidaktahuan pasti mengenai usia kehamilan cukup sering terjadi dan pertanyaan-pertanyaan ini mungkin memberikan jawaban positif yang berguna.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question asks about bleeding from the birth canal during pregnancy BEFORE the onset of labor pains or delivery (giving birth). During pregnancy, the presence and timing of bleeding indicate specific conditions. Note that the bleeding occurred while the deceased person was still carrying that pregnancy. If there was bleeding, there will be follow-up questions to clarify the details of when the bleeding occurred during pregnancy. If "NO/Don't know/Refuse to answer", skip to Id10323. NOTE: Questions Id10327, Id10323, and Id10324 are only relevant in the third trimester of pregnancy (and/or after delivery (giving birth) for Id10323-10324). It is important to cross-check the answers to these questions with gestational age (Id10309). In the electronic version of the instrument, the questions will be skipped if gestational age is under 6 months. If the answer to Id10309 is "Don't know/Refuse to answer", questions Id10327, Id10323, and Id10324 should still be asked because lack of exact knowledge regarding gestational age is quite common and these questions may provide useful positive answers.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains redundant English codes `'(NO/DK/Ref)'` and `'(DK/Ref)'` after Indonesian labels. Expand opaque DK/Ref shorthand TT/Menolak. (BT note: Contains parenthetical English '(NO/DK/Ref)' and '(DK/Ref)'.)

### M252. `question / Id10327 / label`
- **Item:** `question / Id10327 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10327) Was there vaginal bleeding during the last 3 months of pregnancy but before labour started?`
- **Previous Text:** `(Id10327) Apakah terjadi perdarahan dari vagina selama 3 bulan terakhir kehamilan tetapi sebelum nyeri persalinan dimulai?`
- **Blind Back-Translation (Before):** `(Id10327) Did bleeding from the vagina occur during the last 3 months of pregnancy but before labor pains started?`
- **Corrected Text:** `(Id10327) Apakah terjadi perdarahan dari vagina selama 3 bulan terakhir kehamilan tetapi sebelum proses persalinan dimulai?`
- **Verified Back-Translation (After):** `(Id10327) Was there bleeding from the vagina during the last 3 months of pregnancy but before the labor process began?`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M253. `question / Id10328 / guidance_hint`
- **Item:** `question / Id10328 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question refers to bleeding during the birth process AFTER the onset of labour pains but before the complete delivery of the birth. Excessive bleeding during labour and delivery could be due to injury to the uterus (use local term) or birth canal. Confirm the timing of the bleeding as having started AFTER the onset of birth pains, and during labour before delivering the baby, and record the response accordingly. For women that died during labour or delivery (i.e., Id10312=YES), skip to Id10331. For women that died post-delivery (i.e., Id10313=YES and Id10308=YES), continue to Id10329_a. </span>`
- **Previous Text:** `<span style="color:blue">Pertanyaan ini mengacu pada perdarahan selama proses kelahiran SETELAH timbulnya rasa sakit nyeri persalinan tetapi sebelum persalinan (melahirkan) selesai sepenuhnya. Perdarahan berlebihan selama nyeri persalinan dan persalinan (melahirkan) bisa disebabkan oleh cedera (luka) pada rahim (kandungan) atau jalan lahir. Pastikan waktu perdarahan dimulai SETELAH timbulnya rasa sakit melahirkan, dan selama nyeri persalinan sebelum melahirkan bayi, lalu catat jawabannya sesuai dengan itu. Untuk perempuan yang meninggal saat nyeri persalinan atau persalinan (melahirkan) (yaitu, Id10312=YA), lewati ke Id10331. Untuk perempuan yang meninggal setelah persalinan (melahirkan) (yaitu, Id10313=YA dan Id10308=YA), lanjutkan ke Id10329_a.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question refers to bleeding during the birth process AFTER the onset of labor pains but before delivery (childbirth) is completely finished. Excessive bleeding during labor pains and delivery (childbirth) can be caused by injury (wound) to the uterus (womb) or birth canal. Confirm the timing of bleeding started AFTER the onset of childbirth pains, and during labor pains prior to delivering the baby, then record the answer accordingly. For women who died during labor pains or delivery (childbirth) (i.e., Id10312=YES), skip to Id10331. For women who died after delivery (childbirth) (i.e., Id10313=YES and Id10308=YES), proceed to Id10329_a.</span>`
- **Corrected Text:** `<span style="color:blue">Pertanyaan ini mengacu pada perdarahan selama proses kelahiran SETELAH timbulnya nyeri persalinan tetapi sebelum persalinan (melahirkan) selesai sepenuhnya. Perdarahan berlebihan selama proses persalinan dan persalinan (melahirkan) bisa disebabkan oleh cedera (luka) pada rahim (kandungan) atau jalan lahir. Pastikan waktu perdarahan dimulai SETELAH timbulnya rasa sakit melahirkan, dan selama proses persalinan sebelum melahirkan bayi, lalu catat jawabannya sesuai dengan itu. Untuk perempuan yang meninggal saat proses persalinan atau persalinan (melahirkan) (yaitu, Id10312=YA), lewati ke Id10331. Untuk perempuan yang meninggal setelah persalinan (melahirkan) (yaitu, Id10313=YA dan Id10308=YA), lanjutkan ke Id10329_a.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question refers to bleeding during the birth process AFTER the onset of labor pains but before delivery (giving birth) is completely finished. Excessive bleeding during the labor process and delivery (giving birth) can be caused by injury (wound) to the uterus (womb) or birth canal. Ensure the timing of bleeding started AFTER the onset of childbirth pain, and during the labor process before delivering the baby, then record the answer accordingly. For women who died during the labor process or delivery (giving birth) (i.e., Id10312=YES), skip to Id10331. For women who died after delivery (giving birth) (i.e., Id10313=YES and Id10308=YES), continue to Id10329_a.</span>`
- **Clinical / Verbal Autopsy Rationale:** Consistency / living-checklist sweep.

### M254. `question / Id10328 / label`
- **Item:** `question / Id10328 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10328) Did she have excessive bleeding during labour or delivery?`
- **Previous Text:** `(Id10328) Apakah dia mengalami perdarahan berlebihan selama nyeri persalinan atau persalinan (melahirkan)?`
- **Blind Back-Translation (Before):** `(Id10328) Did she experience excessive bleeding during labor pains or delivery (childbirth)?`
- **Corrected Text:** `(Id10328) Apakah dia mengalami perdarahan berlebihan selama proses persalinan atau persalinan (melahirkan)?`
- **Verified Back-Translation (After):** `(Id10328) Did she experience excessive bleeding during the labor process or delivery (giving birth)?`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M255. `question / Id10329_b / guidance_hint`
- **Item:** `question / Id10329_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Some bleeding is normal immediately (up to 1–2 hours) after the abortion or spontaneous abortion (miscarriage). However, excessive bleeding (above around 300ml or an excessive changing of pads/clothing used) leading to death within 1–2 days of abortion/miscarriage is usually distinctly remembered and reported as such by family respondents. In such cases, even if the death was at home, the excessive bleeding would be reported by an attending midwife, and would have led to an attempt to seek health care, which would also be recalled. Use these probes to confirm excessive bleeding. </span>`
- **Previous Text:** `<span style="color:blue">Sedikit perdarahan adalah hal yang normal segera (hingga 1–2 jam) setelah aborsi (pengguguran kandungan) atau keguguran spontan. Namun, perdarahan hebat/berlebihan (lebih dari sekitar 300 ml atau terlalu sering mengganti pembalut/kain yang digunakan) yang menyebabkan kematian dalam 1–2 hari setelah aborsi (pengguguran kandungan)/keguguran biasanya diingat dengan jelas dan dilaporkan oleh responden dari pihak keluarga. Dalam kasus seperti ini, meskipun kematian terjadi di rumah, perdarahan hebat akan dilaporkan oleh bidan yang mendampingi, dan akan memicu upaya untuk mencari pertolongan medis, yang juga biasanya diingat. Gunakan pertanyaan pendalaman ini untuk memastikan adanya perdarahan hebat.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Slight bleeding is normal immediately (for up to 1–2 hours) after abortion (termination of pregnancy) or spontaneous miscarriage. However, heavy/excessive bleeding (more than about 300 ml or changing used pads/cloths too frequently) causing death within 1–2 days after abortion (termination of pregnancy)/miscarriage is usually clearly remembered and reported by family respondents. In cases like this, even if death occurred at home, heavy bleeding will be reported by an attending midwife, and will trigger efforts to seek medical help, which is also usually remembered. Use these probing questions to confirm heavy bleeding.</span>`
- **Corrected Text:** `<span style="color:blue">Sedikit perdarahan adalah hal yang normal segera (hingga 1–2 jam) setelah aborsi (penghentian kehamilan) atau keguguran spontan. Namun, perdarahan hebat/berlebihan (lebih dari sekitar 300 ml atau terlalu sering mengganti pembalut/kain yang digunakan) yang menyebabkan kematian dalam 1–2 hari setelah aborsi (penghentian kehamilan)/keguguran biasanya diingat dengan jelas dan dilaporkan oleh responden dari pihak keluarga. Dalam kasus seperti ini, meskipun kematian terjadi di rumah, perdarahan hebat akan dilaporkan oleh bidan yang mendampingi, dan akan memicu upaya untuk mencari pertolongan medis, yang juga biasanya diingat. Gunakan pertanyaan pendalaman ini untuk memastikan adanya perdarahan hebat.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A little bleeding is normal immediately (up to 1–2 hours) after an abortion (termination of pregnancy) or spontaneous miscarriage. However, heavy/excessive bleeding (more than about 300 ml or too frequently changing the sanitary pad/cloth used) that causes death within 1–2 days after abortion (termination of pregnancy)/miscarriage is usually clearly remembered and reported by respondents from the family side. In such cases, even if death occurred at home, heavy bleeding would be reported by the accompanying midwife, and would trigger efforts to seek medical help, which is also usually remembered. Use this probing question to confirm the presence of heavy bleeding.</span>`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`).

### M256. `question / Id10329_b / hint`
- **Item:** `question / Id10329_b / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Here the excessive quantity of blood AFTER abortion or misscarriage is what we ask for`
- **Previous Text:** `Yang ditanyakan di sini adalah jumlah darah yang keluar secara berlebihan/hebat SETELAH aborsi (pengguguran kandungan) atau keguguran`
- **Blind Back-Translation (Before):** `What is asked here is the amount of blood coming out excessively/heavily AFTER an abortion (pregnancy termination) or miscarriage`
- **Corrected Text:** `Yang ditanyakan di sini adalah jumlah darah yang keluar secara berlebihan/hebat SETELAH aborsi (penghentian kehamilan) atau keguguran`
- **Verified Back-Translation (After):** `What is asked here is the amount of blood that came out excessively/heavily AFTER an abortion (termination of pregnancy) or miscarriage`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`).

### M257. `question / Id10329_b / label`
- **Item:** `question / Id10329_b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10329_b) Did she have excessive bleeding during or after abortion or miscarriage?`
- **Previous Text:** `(Id10329_b) Apakah almarhumah mengalami perdarahan hebat selama atau setelah aborsi (pengguguran kandungan) atau keguguran?`
- **Blind Back-Translation (Before):** `(Id10329_b) Did the deceased woman experience heavy/excessive bleeding during or after abortion (termination of pregnancy) or miscarriage?`
- **Corrected Text:** `(Id10329_b) Apakah almarhumah mengalami perdarahan hebat selama atau setelah aborsi (penghentian kehamilan) atau keguguran?`
- **Verified Back-Translation (After):** `(Id10329_b) Did the deceased woman experience heavy bleeding during or after an abortion (termination of pregnancy) or miscarriage?`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`). [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M258. `question / Id10332 / guidance_hint`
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
<span style="color:blue">Lamanya waktu dari awal mula nyeri persalinan sampai terjadinya persalinan (melahirkan) bayi merupakan indikator penting mengenai kemungkinan penyebab kematian. Pada kehamilan pertama, durasi ini umumnya berkisar antara 6–12 jam (rata-rata 8 jam); dan pada kehamilan berikutnya berlangsung lebih singkat. Nyeri persalinan berkepanjangan yang berlangsung lebih dari 12 jam biasanya diingat oleh kerabat. Jawaban dapat diberikan dalam satuan lain, tetapi untuk entri data gunakan satuan jam. Kurang dari 60 menit = 0 jam. 1 hari = 24 jam. Masukkan "99" untuk tidak tahu. Masukkan "88" untuk menolak menjawab. Jawaban yang valid adalah antara 0 dan 99. Jika jawaban lebih dari 98 jam, konfirmasikan kembali jawaban tersebut dan masukkan “98”. Jika jawaban durasi kebetulan 88 jam, masukkan “87” agar jawaban tidak secara otomatis terkodekan sebagai menolak menjawab. Jika responden tidak dapat mengingat durasinya secara pasti, bantu arahkan dan catat sesuai dengan apa yang relevan secara medis untuk dicatat. Jika nyeri persalinan berlangsung:</span>
<span style="color:blue">● kurang dari 24 jam - pewawancara memasukkan 23 jam; </span>
<span style="color:blue">● lebih dari 24 jam – pewawancara memasukkan 25 jam.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The length of time from the onset of labor pains until delivery (childbirth) of the baby occurs is an important indicator regarding possible causes of death. In a first pregnancy, this duration generally ranges between 6–12 hours (average 8 hours); and in subsequent pregnancies lasts more briefly. Prolonged labor pains lasting more than 12 hours are usually remembered by relatives. The answer may be given in another unit, yet for data entry use hours. Less than 60 minutes = 0 hours. 1 day = 24 hours. Enter "99" for don't know. Enter "88" for refused to answer. A valid answer is between 0 and 99. If the answer is more than 98 hours, re-confirm that answer and enter “98”. If the duration answer happens to be 88 hours, enter “87” so the answer is not automatically coded as refused to answer. If the respondent cannot recall the duration exactly, prompt and record according to what is medically relevant to record. If labor pains lasted:</span>
<span style="color:blue">● less than 24 hours - interviewer enters 23 hours; </span>
<span style="color:blue">● more than 24 hours – interviewer enters 25 hours.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Lamanya waktu dari awal mula proses persalinan sampai terjadinya persalinan (melahirkan) bayi merupakan indikator penting mengenai kemungkinan penyebab kematian. Pada kehamilan pertama, durasi ini umumnya berkisar antara 6–12 jam (rata-rata 8 jam); dan pada kehamilan berikutnya berlangsung lebih singkat. Nyeri persalinan berkepanjangan yang berlangsung lebih dari 12 jam biasanya diingat oleh kerabat. Jawaban dapat diberikan dalam satuan lain, tetapi untuk entri data gunakan satuan jam. Kurang dari 60 menit = 0 jam. 1 hari = 24 jam. Masukkan "99" untuk tidak tahu. Masukkan "88" untuk menolak menjawab. Jawaban yang valid adalah antara 0 dan 99. Jika jawaban lebih dari 98 jam, konfirmasikan kembali jawaban tersebut dan masukkan “98”. Jika jawaban durasi kebetulan 88 jam, masukkan “87” agar jawaban tidak secara otomatis terkodekan sebagai menolak menjawab. Jika responden tidak dapat mengingat durasinya secara pasti, bantu arahkan dan catat sesuai dengan apa yang relevan secara medis untuk dicatat. Jika proses persalinan berlangsung:</span>
<span style="color:blue">● kurang dari 24 jam - pewawancara memasukkan 23 jam; </span>
<span style="color:blue">● setidaknya 24 jam – pewawancara memasukkan 25 jam.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The length of time from the beginning of the labor process until the delivery (giving birth) of the baby occurs is an important indicator of the possible cause of death. In a first pregnancy, this duration generally ranges between 6–12 hours (average 8 hours); and in subsequent pregnancies it lasts shorter. Prolonged labor pains lasting more than 12 hours are usually remembered by relatives. Answers can be given in other units, but for data entry use the unit of hours. Less than 60 minutes = 0 hours. 1 day = 24 hours. Enter "99" for don't know. Enter "88" for refuse to answer. Valid answers are between 0 and 99. If the answer is more than 98 hours, reconfirm the answer and enter “98”. If the duration answer happens to be 88 hours, enter “87” so that the answer is not automatically coded as refuse to answer. If the respondent cannot remember the exact duration, help guide them and record according to what is medically relevant to record. If the labor process lasted:</span>
<span style="color:blue">● less than 24 hours - interviewer enters 23 hours; </span>
<span style="color:blue">● at least 24 hours – interviewer enters 25 hours.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap + `'nyeri persalinan'` for `'labour'`: contrasts `'kurang dari 24 jam'` (<24h) vs `'lebih dari 24 jam'` (>24h), leaving exact 24h excluded; change upper branch to `'setidaknya 24 jam'` and use `'proses persalinan'`. (BT note: Note boundary gap: < 24 hours vs > 24 hours (excludes exact 24 hours).)

### M259. `question / Id10332 / hint`
- **Item:** `question / Id10332 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was she in labour for less than 24 hours (interviewer to enter 23 hours), or for more than 24 hours (interviewer to enter 25 hours). Less than 60 minutes = 0 hours. 1 day=24 hours. Enter "99" for "don't know." Enter "88" for "refuse."`
- **Previous Text:** `Jika responden tidak dapat menjawab, bantu arahkan: Apakah almarhumah mengalami nyeri persalinan selama kurang dari 24 jam (pewawancara memasukkan 23 jam), atau selama lebih dari 24 jam (pewawancara memasukkan 25 jam). Kurang dari 60 menit = 0 jam. 1 hari=24 jam. Masukkan "99" untuk "tidak tahu." Masukkan "88" untuk "menolak menjawab."`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, help guide: Did the deceased experience labor pain for less than 24 hours (interviewer enters 23 hours), or for more than 24 hours (interviewer enters 25 hours). Less than 60 minutes = 0 hours. 1 day=24 hours. Enter "99" for "don't know." Enter "88" for "refuse to answer."`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah almarhumah mengalami proses persalinan selama kurang dari 24 jam (pewawancara memasukkan 23 jam), atau selama setidaknya 24 jam (pewawancara memasukkan 25 jam). Kurang dari 60 menit = 0 jam. 1 hari=24 jam. Masukkan "99" untuk "tidak tahu." Masukkan "88" untuk "menolak menjawab."`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the deceased woman experience the labor process for less than 24 hours (interviewer enters 23 hours), or for at least 24 hours (interviewer enters 25 hours). Less than 60 minutes = 0 hours. 1 day=24 hours. Enter "99" for "don't know." Enter "88" for "refuse to answer."`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap + `'nyeri persalinan'` for `'labour'`: contrasts `'kurang dari 24 jam'` (<24h) vs `'lebih dari 24 jam'` (>24h), leaving exact 24h excluded; change upper branch to `'setidaknya 24 jam'` and use `'proses persalinan'`. (BT note: Literally 'kurang dari 24 jam' (<24) vs 'lebih dari 24 jam' (>24), omitting exact 24 hours.)

### M260. `question / Id10332 / label`
- **Item:** `question / Id10332 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10332) For how many hours was she in labour?`
- **Previous Text:** `(Id10332) Berapa jam almarhumah mengalami nyeri persalinan?`
- **Blind Back-Translation (Before):** `(Id10332) For how many hours did the deceased woman experience labor pains?`
- **Corrected Text:** `(Id10332) Berapa jam almarhumah mengalami proses persalinan?`
- **Verified Back-Translation (After):** `(Id10332) How many hours did the deceased woman experience the labor process?`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M261. `question / Id10334 / guidance_hint`
- **Item:** `question / Id10334 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is specifically targeted to identify if the death was associated with an abortion. The word “spontaneous” implies that the abortion occurred naturally (by itself); and the word “induced” means that the abortion was specifically caused by some external action. Miscarriage is broadly defined for the purpose of this interview as a natural, spontaneous failure of pregnancy, usually in the first or second trimester. Spontaneous abortion may overlap somewhat with miscarriage but usually captures later second trimester abortions. Most resource-limited countries use a 28 week cut-off for determination of stillbirth. This means that those that died before 28 weeks in utero are intrauterine fetal deaths, and when expelled are abortions. An induced abortion refers to an intervention used to terminate the pregnancy. Where necessary, clarify the terms miscarriage and abortion. A “YES” response to this question means that a foetus or baby was lost or removed or delivered (vaginally or by C-section) within 6 weeks before she died. If "NO/DK/Ref", then skip to question Id10337. </span>`
- **Previous Text:** `<span style="color:blue">Pertanyaan ini secara khusus ditujukan untuk mengidentifikasi apakah kematian tersebut berkaitan dengan aborsi (pengguguran kandungan). Kata “spontan” berarti bahwa aborsi (pengguguran kandungan) terjadi secara alami (dengan sendirinya); dan kata “diinduksi” berarti bahwa aborsi (pengguguran kandungan) secara khusus disebabkan oleh tindakan dari luar. Keguguran secara luas didefinisikan untuk keperluan wawancara ini sebagai kegagalan kehamilan yang alami dan spontan, biasanya pada trimester pertama atau kedua. Aborsi spontan mungkin sedikit tumpang tindih dengan keguguran, tetapi biasanya mencakup aborsi pada trimester kedua akhir. Sebagian besar negara dengan sumber daya terbatas menggunakan batas 28 minggu untuk penentuan lahir mati. Ini berarti janin yang meninggal sebelum 28 minggu di dalam kandungan adalah kematian janin dalam kandungan, dan ketika keluar tergolong aborsi (pengguguran kandungan). Aborsi yang diinduksi mengacu pada tindakan atau intervensi yang digunakan untuk mengakhiri kehamilan. Jika diperlukan, perjelas istilah keguguran dan aborsi (pengguguran kandungan). Jawaban “YA” untuk pertanyaan ini berarti bahwa janin atau bayi hilang, dikeluarkan, atau dilahirkan (melalui vagina atau operasi sesar) dalam waktu 6 minggu sebelum almarhumah meninggal. Jika "TIDAK/TIDAK TAHU/MENOLAK", lewati ke pertanyaan Id10337. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is specifically aimed at identifying whether the death is related to abortion (termination of pregnancy). The word “spontaneous” means that the abortion (termination of pregnancy) occurred naturally (on its own); and the word “induced” means that the abortion (termination of pregnancy) was specifically caused by external action. Miscarriage is broadly defined for the purpose of this interview as a natural and spontaneous pregnancy failure, usually in the first or second trimester. Spontaneous abortion may overlap slightly with miscarriage, though usually covers abortions in the late second trimester. Most resource-limited countries use the 28-week cutoff for determining stillbirth. This means fetuses dying prior to 28 weeks inside the womb are intrauterine fetal deaths, and when expelled are classified as abortions (terminations of pregnancy). Induced abortion refers to actions or interventions used to end a pregnancy. Where needed, clarify the terms miscarriage and abortion (termination of pregnancy). A “YES” answer to this question means that a fetus or baby was lost, removed, or delivered (vaginally or by Caesarean surgery) within 6 weeks prior to the deceased dying. If "NO/DON'T KNOW/REFUSED", skip to question Id10337. </span>`
- **Corrected Text:** `<span style="color:blue">Pertanyaan ini secara khusus ditujukan untuk mengidentifikasi apakah kematian tersebut berkaitan dengan aborsi (penghentian kehamilan). Kata “spontan” berarti bahwa aborsi (penghentian kehamilan) terjadi secara alami (dengan sendirinya); dan kata “diinduksi” berarti bahwa aborsi (penghentian kehamilan) secara khusus disebabkan oleh tindakan dari luar. Keguguran secara luas didefinisikan untuk keperluan wawancara ini sebagai kegagalan kehamilan yang alami dan spontan, biasanya pada trimester pertama atau kedua. Aborsi spontan mungkin sedikit tumpang tindih dengan keguguran, tetapi biasanya mencakup aborsi pada trimester kedua akhir. Sebagian besar negara dengan sumber daya terbatas menggunakan batas 28 minggu untuk penentuan lahir mati. Ini berarti janin yang meninggal sebelum 28 minggu di dalam kandungan adalah kematian janin dalam kandungan, dan ketika keluar tergolong aborsi (penghentian kehamilan). Aborsi yang diinduksi mengacu pada tindakan atau intervensi yang digunakan untuk mengakhiri kehamilan. Jika diperlukan, perjelas istilah keguguran dan aborsi (penghentian kehamilan). Jawaban “YA” untuk pertanyaan ini berarti bahwa janin atau bayi hilang, dikeluarkan, atau dilahirkan (melalui vagina atau operasi sesar) dalam waktu 6 minggu sebelum almarhumah meninggal. Jika "TIDAK/TIDAK TAHU/MENOLAK", lewati ke pertanyaan Id10337. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is specifically intended to identify whether the death was related to an abortion (termination of pregnancy). The word “spontaneous” means that the abortion (termination of pregnancy) occurred naturally (by itself); and the word “induced” means that the abortion (termination of pregnancy) was specifically caused by external action. Miscarriage is broadly defined for the purposes of this interview as a natural and spontaneous pregnancy failure, usually in the first or second trimester. Spontaneous abortion may slightly overlap with miscarriage, but usually includes abortions in the late second trimester. Most resource-limited countries use a 28-week cutoff for determining stillbirth. This means a fetus that dies before 28 weeks in the womb is an intrauterine fetal death, and when expelled is classified as an abortion (termination of pregnancy). Induced abortion refers to actions or interventions used to end a pregnancy. If necessary, clarify the terms miscarriage and abortion (termination of pregnancy). A “YES” answer to this question means that the fetus or baby was lost, expelled, or born (vaginally or by cesarean section) within 6 weeks before the deceased woman died. If "NO/DON'T KNOW/REFUSE", skip to question Id10337. </span>`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`). (BT note: Note: glossing 'aborsi' everywhere including 'aborsi spontan' with '(pengguguran kandungan)' is slightly delicate because 'pengguguran kandungan' in everyday Indonesian implies deliberate induced abortion rather than spontaneous miscarriage ('keguguran').)

### M262. `question / Id10334 / label`
- **Item:** `question / Id10334 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10334) Did she have a pregnancy that ended in an abortion or miscarriage within 6 weeks before her death?`
- **Previous Text:** `(Id10334) Apakah almarhumah mengalami kehamilan yang berakhir dengan aborsi (pengguguran kandungan) atau keguguran dalam waktu 6 minggu sebelum kematiannya?`
- **Blind Back-Translation (Before):** `(Id10334) Did the deceased woman have a pregnancy that ended in abortion (termination of pregnancy) or miscarriage within 6 weeks before her death?`
- **Corrected Text:** `(Id10334) Apakah almarhumah mengalami kehamilan yang berakhir dengan aborsi (penghentian kehamilan) atau keguguran dalam waktu 6 minggu sebelum kematiannya?`
- **Verified Back-Translation (After):** `(Id10334) Did the deceased woman have a pregnancy that ended in an abortion (termination of pregnancy) or miscarriage within 6 weeks before her death?`
- **Clinical / Verbal Autopsy Rationale:** Stigmatizing/inaccurate gloss `'pengguguran kandungan'` (deliberate induced abortion) applied to spontaneous/general `'abortion'`; replace with neutral `'penghentian kehamilan'` (reserving deliberate termination wording for `Id10333`). [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M263. `question / Id10340 / guidance_hint`
- **Item:** `question / Id10340 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">In some instances, there could be prolonged labour, and this might be due to some obstruction of delivery, leading to a tear of the uterus. This is dealt with by an emergency operation in which the torn uterus is either repaired or removed. The uterus may also be removed if the woman is bleeding heavily and the bleeding cannot be stabilized any other way. However, despite this action, the mother is sometimes already in a critical condition, and death can occur even after the operation. Though rare, relatives are known to recall such events, so clarify if required and record the response accordingly. Post-menopausal women may have the uterus removed due to a cancer of the reproductive tract.</span>`
- **Previous Text:** `<span style="color:blue">Dalam beberapa kasus, dapat terjadi nyeri persalinan yang berkepanjangan, dan hal ini mungkin disebabkan oleh adanya hambatan persalinan (melahirkan), yang menyebabkan robekan pada rahim. Kondisi ini ditangani dengan operasi darurat di mana rahim yang robek diperbaiki atau diangkat. Rahim juga dapat diangkat jika wanita tersebut mengalami perdarahan hebat dan perdarahan tersebut tidak dapat distabilkan dengan cara lain. Namun, terlepas dari tindakan ini, ibu terkadang sudah dalam kondisi kritis, dan kematian dapat terjadi bahkan setelah operasi. Meski jarang terjadi, kerabat biasanya mengingat peristiwa semacam itu, jadi mintalah kejelasan jika diperlukan dan catat jawabannya dengan sesuai. Wanita pascamenopause mungkin menjalani pengangkatan rahim akibat kanker pada saluran reproduksi.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In some cases, prolonged labor pains may occur, and this might be caused by obstructed labor/delivery, causing rupture/tearing of the uterus. This condition is managed with emergency surgery where the ruptured uterus is repaired or removed. The uterus may also be removed if the woman experiences heavy bleeding and that bleeding cannot be stabilized by other means. However, despite these interventions, the mother is sometimes already in critical condition, and death can occur even after surgery. Although rare, relatives usually remember events like that, so ask for clarification if needed and record the answer accordingly. Postmenopausal women may undergo removal of the uterus due to cancer of the reproductive tract.</span>`
- **Corrected Text:** `<span style="color:blue">Dalam beberapa kasus, dapat terjadi proses persalinan yang berkepanjangan, dan hal ini mungkin disebabkan oleh adanya hambatan persalinan (melahirkan), yang menyebabkan robekan pada rahim. Kondisi ini ditangani dengan operasi darurat di mana rahim yang robek diperbaiki atau diangkat. Rahim juga dapat diangkat jika wanita tersebut mengalami perdarahan hebat dan perdarahan tersebut tidak dapat distabilkan dengan cara lain. Namun, terlepas dari tindakan ini, ibu terkadang sudah dalam kondisi kritis, dan kematian dapat terjadi bahkan setelah operasi. Meski jarang terjadi, kerabat biasanya mengingat peristiwa semacam itu, jadi mintalah kejelasan jika diperlukan dan catat jawabannya dengan sesuai. Wanita pascamenopause mungkin menjalani pengangkatan rahim akibat kanker pada saluran reproduksi.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In some cases, a prolonged labor process can occur, and this may be caused by obstructed delivery (giving birth), which causes a tear in the uterus. This condition is treated with emergency surgery in which the torn uterus is repaired or removed. The uterus may also be removed if the woman experiences heavy bleeding and that bleeding cannot be stabilized by other means. However, regardless of this action, the mother is sometimes already in critical condition, and death can occur even after surgery. Although rare, relatives usually remember such events, so ask for clarification if needed and record the answer accordingly. Postmenopausal women may undergo removal of the uterus due to cancer of the reproductive tract.</span>`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M264. `question / Id10340 / hint`
- **Item:** `question / Id10340 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Question is relevant for cases of obstructured labour and ruptured uterus.`
- **Previous Text:** `Pertanyaan ini relevan untuk kasus nyeri persalinan yang terhambat dan rahim robek.`
- **Blind Back-Translation (Before):** `This question is relevant for cases of obstructed labor pain and ruptured uterus.`
- **Corrected Text:** `Pertanyaan ini relevan untuk kasus proses persalinan yang terhambat dan rahim robek.`
- **Verified Back-Translation (After):** `This question is relevant for cases of obstructed labor process and ruptured uterus.`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M265. `question / Id10344 / guidance_hint`
- **Item:** `question / Id10344 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Difficult deliveries and pregnancy in women with other medical problems is often managed by conducting an operative delivery known as Caesarean section. Again, family members would be well aware if such an operation had been conducted to deliver the baby, and will be reported by the respondent.</span>`
- **Previous Text:** `<span style="color:blue">Persalinan (melahirkan) yang sulit dan kehamilan pada wanita dengan masalah medis lainnya sering kali ditangani dengan melakukan persalinan melalui operasi yang dikenal sebagai operasi caesar. Anggota keluarga tentu mengetahui jika operasi semacam itu telah dilakukan untuk melahirkan bayi, dan akan dilaporkan oleh responden.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Difficult deliveries (childbirths) and pregnancies in women with other medical problems are often managed by performing delivery via surgery known as Caesarean surgery (operasi caesar). Family members certainly know if surgery like that was performed to deliver the baby, and it will be reported by the respondent.</span>`
- **Corrected Text:** `<span style="color:blue">Persalinan (melahirkan) yang sulit dan kehamilan pada wanita dengan masalah medis lainnya sering kali ditangani dengan melakukan persalinan melalui operasi yang dikenal sebagai operasi sesar. Anggota keluarga tentu mengetahui jika operasi semacam itu telah dilakukan untuk melahirkan bayi, dan akan dilaporkan oleh responden.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Difficult delivery (giving birth) and pregnancy in women with other medical problems are often managed by performing delivery through surgery known as cesarean section. Family members certainly know if such surgery was performed to deliver the baby, and it will be reported by the respondent.</span>`
- **Clinical / Verbal Autopsy Rationale:** Spelling inconsistency: `'operasi caesar'` here vs `'operasi sesar'` in `Id10320` and `Id10389`; standardize to KBBI `'operasi sesar'`. (BT note: Note spelling variation: 'operasi caesar' here vs 'operasi sesar' in Id10320.)

### M266. `question / Id10344 / label`
- **Item:** `question / Id10344 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10344) Was the delivery a Caesarean section?`
- **Previous Text:** `(Id10344) Apakah persalinan (melahirkan) dilakukan melalui operasi caesar?`
- **Blind Back-Translation (Before):** `(Id10344) Was delivery (childbirth) performed via Caesarean operation?`
- **Corrected Text:** `(Id10344) Apakah persalinan (melahirkan) dilakukan melalui operasi sesar?`
- **Verified Back-Translation (After):** `(Id10344) Was the delivery (giving birth) performed via cesarean section?`
- **Clinical / Verbal Autopsy Rationale:** Spelling inconsistency: `'operasi caesar'` here vs `'operasi sesar'` in `Id10320` and `Id10389`; standardize to KBBI `'operasi sesar'`. (BT note: Spelled 'operasi caesar' here whereas Id10320/Id10389 spell 'operasi sesar'.)

### M267. `question / Id10369 / guidance_hint`
- **Item:** `question / Id10369 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Complications during labour or delivery refer to a fever or infection, the occurrence of leakage of fluid from the birth canal before onset of pain; or very slow progression or obstruction of labour: or occurrence of birth canal injuries to the mother; or heavy bleeding, among others. Ask carefully, giving these examples if required. Ask for all children. If the child is under 1 year, proceed with the next questions. If the child is 1 year or older, skip to Id10418.</span>`
- **Previous Text:** `<span style="color:blue">Komplikasi selama nyeri persalinan atau persalinan (melahirkan) merujuk pada demam atau infeksi, keluarnya cairan dari jalan lahir sebelum timbulnya rasa nyeri (sakit); atau proses nyeri persalinan yang sangat lambat atau macet; atau terjadinya cedera jalan lahir pada ibu; atau perdarahan hebat, antara lain. Tanyakan secara berhati-hati, berikan contoh-contoh ini jika diperlukan. Tanyakan untuk semua anak. Jika anak berusia di bawah 1 tahun, lanjutkan ke pertanyaan berikutnya. Jika anak berusia 1 tahun atau lebih, lompat ke Id10418.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Complications during labor pains or delivery (childbirth) refer to fever or infection, fluid leaking from the birth canal prior to onset of pains; or very slow or obstructed progress of labor pains; or birth canal injury occurring in the mother; or heavy bleeding, among others. Ask carefully, giving these examples if needed. Ask for all children. If the child is aged under 1 year, proceed to the next question. If the child is aged 1 year or older, skip to Id10418.</span>`
- **Corrected Text:** `<span style="color:blue">Komplikasi selama proses persalinan atau persalinan (melahirkan) merujuk pada demam atau infeksi, keluarnya cairan dari jalan lahir sebelum timbulnya rasa nyeri (sakit); atau proses persalinan yang sangat lambat atau macet; atau terjadinya cedera jalan lahir pada ibu; atau perdarahan hebat, antara lain. Tanyakan secara berhati-hati, berikan contoh-contoh ini jika diperlukan. Tanyakan untuk semua anak. Jika anak berusia di bawah 1 tahun, lanjutkan ke pertanyaan berikutnya. Jika anak berusia 1 tahun atau lebih, lompat ke Id10418.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Complications during the labor process or delivery (giving birth) refer to fever or infection, discharge of fluid from the birth canal before the onset of pain (ache); or a very slow or stalled labor process; or birth canal injury to the mother; or heavy bleeding, among others. Ask carefully, give these examples if needed. Ask for all children. If the child is under 1 year old, continue to the next question. If the child is 1 year old or older, skip to Id10418.</span>`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M268. `question / Id10369 / label`
- **Item:** `question / Id10369 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10369) Were there any complications during labour or delivery?`
- **Previous Text:** `(Id10369) Apakah ada komplikasi selama nyeri persalinan atau persalinan (melahirkan)?`
- **Blind Back-Translation (Before):** `(Id10369) Were there complications during labor pains or delivery (childbirth)?`
- **Corrected Text:** `(Id10369) Apakah ada komplikasi selama proses persalinan atau persalinan (melahirkan)?`
- **Verified Back-Translation (After):** `(Id10369) Were there any complications during the labor process or delivery (giving birth)?`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M269. `question / Id10370 / guidance_hint`
- **Item:** `question / Id10370 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">An abnormal shape of limb due to physical deformity, or any external physical abnormality can cause difficult labour, and can also be associated with other congenital malformations of internal organs which could be the cause of death. If the answer is "NO", skip to Id10382. If "YES/DK/Ref" proceed with the next questions.</span>`
- **Previous Text:** `<span style="color:blue">Bentuk anggota tubuh yang tidak normal akibat kelainan fisik, atau kelainan fisik luar apa pun dapat menyebabkan nyeri persalinan yang sulit, dan juga dapat berhubungan dengan kelainan bawaan pada organ dalam lainnya yang mungkin menjadi penyebab kematian. Jika jawabannya "TIDAK", lompat ke Id10382. Jika "YA/TIDAK TAHU/MENOLAK", lanjutkan ke pertanyaan berikutnya.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Abnormal limb shape due to physical abnormality, or any external physical abnormality can cause difficult labor pains, and can also be associated with congenital abnormalities of other internal organs that may be the cause of death. If the answer is "NO", skip to Id10382. If "YES/DON'T KNOW/REFUSED", proceed to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">Bentuk anggota tubuh yang tidak normal akibat kelainan fisik, atau kelainan fisik luar apa pun dapat menyebabkan proses persalinan yang sulit, dan juga dapat berhubungan dengan kelainan bawaan pada organ dalam lainnya yang mungkin menjadi penyebab kematian. Jika jawabannya "TIDAK", lompat ke Id10382. Jika "YA/TIDAK TAHU/MENOLAK", lanjutkan ke pertanyaan berikutnya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Abnormal body limb shape due to physical abnormality, or any external physical abnormality can cause a difficult labor process, and may also be associated with congenital abnormalities in other internal organs which may be the cause of death. If the answer is "NO", skip to Id10382. If "YES/DON'T KNOW/REFUSE", continue to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M270. `question / Id10376 / label`
- **Item:** `question / Id10376 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10376) Did the baby stop moving before or after the onset of labour?`
- **Previous Text:** `(Id10376) Apakah bayi berhenti bergerak sebelum atau sesudah mulainya nyeri persalinan?`
- **Blind Back-Translation (Before):** `(Id10376) Did the baby stop moving before or after labor pains started?`
- **Corrected Text:** `(Id10376) Apakah bayi berhenti bergerak sebelum atau sesudah mulainya proses persalinan?`
- **Verified Back-Translation (After):** `(Id10376) Did the baby stop moving before or after the start of the labor process?`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M271. `question / Id10382 / guidance_hint`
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
<span style="color:blue">Durasi nyeri persalinan memiliki pengaruh penting bagi kesehatan dan keselamatan bayi baru lahir maupun sang ibu. Tanyakan dan catat total durasi nyeri persalinan dari mulai timbulnya rasa nyeri/mulas hingga keluarnya persalinan (melahirkan) ari-ari (plasenta) dalam satuan jam. Jawaban ini sebagian besar diperkirakan berupa perkiraan, bukan pengukuran yang pasti. Jika kurang dari 1 jam, masukkan "0" jam. Jawaban yang sah adalah antara 0 dan 99. Jika jawabannya lebih dari 98 jam, konfirmasi jawabannya dan masukkan “98”. Jika responden tidak dapat mengingat durasi pastinya, berikan petunjuk dan catat sesuai hal yang penting secara medis: Jika nyeri persalinan dan persalinan (melahirkan) berlangsung:</span>
<span style="color:blue">● kurang dari 24 jam - pewawancara memasukkan 23 jam;</span>
<span style="color:blue">● lebih dari 24 jam – pewawancara memasukkan 25 jam.</span>
<span style="color:blue">Untuk tidak tahu, masukkan “99”. Untuk menolak menjawab, masukkan “88”. Jika durasi yang diberikan kebetulan 88 jam, masukkan "87" agar jawaban tidak secara otomatis terkodekan sebagai menolak menjawab.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The duration of labor pains has an important impact on the health and survival of both the newborn infant and the mother. Ask and record the total duration of labor pains from the onset of pain/contractions until expulsion of delivery (childbirth) [keluarnya persalinan (melahirkan) ari-ari (plasenta)] of the placenta in hours. This answer is expected mostly to be an approximation rather than an exact measurement. If less than 1 hour, enter "0" hours. A valid answer is between 0 and 99. If the answer is more than 98 hours, confirm the answer and enter “98”. If the respondent cannot recall the exact duration, prompt and record according to what is medically important: If labor pains and delivery (childbirth) lasted:</span>
<span style="color:blue">● less than 24 hours - interviewer enters 23 hours;</span>
<span style="color:blue">● more than 24 hours – interviewer enters 25 hours.</span>
<span style="color:blue">For don't know, enter “99”. For refused to answer, enter “88”. If the given duration happens to be 88 hours, enter "87" so the answer is not automatically coded as refused to answer.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Durasi proses persalinan memiliki pengaruh penting bagi kesehatan dan keselamatan bayi baru lahir maupun sang ibu. Tanyakan dan catat total durasi proses persalinan dari mulai timbulnya rasa nyeri/mulas hingga keluarnya ari-ari (plasenta) dalam satuan jam. Jawaban ini sebagian besar diperkirakan berupa perkiraan, bukan pengukuran yang pasti. Jika kurang dari 1 jam, masukkan "0" jam. Jawaban yang sah adalah antara 0 dan 99. Jika jawabannya lebih dari 98 jam, konfirmasi jawabannya dan masukkan “98”. Jika responden tidak dapat mengingat durasi pastinya, berikan petunjuk dan catat sesuai hal yang penting secara medis: Jika proses persalinan dan persalinan (melahirkan) berlangsung:</span>
<span style="color:blue">● kurang dari 24 jam - pewawancara memasukkan 23 jam;</span>
<span style="color:blue">● setidaknya 24 jam – pewawancara memasukkan 25 jam.</span>
<span style="color:blue">Untuk tidak tahu, masukkan “99”. Untuk menolak menjawab, masukkan “88”. Jika durasi yang diberikan kebetulan 88 jam, masukkan "87" agar jawaban tidak secara otomatis terkodekan sebagai menolak menjawab.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The duration of the labor process has an important impact on the health and safety of both the newborn and the mother. Ask and record the total duration of the labor process from the onset of pain/contractions until the expulsion of the afterbirth (placenta) in hours. These answers are mostly expected to be estimates, rather than exact measurements. If less than 1 hour, enter "0" hours. Valid answers are between 0 and 99. If the answer is more than 98 hours, confirm the answer and enter “98”. If the respondent cannot remember the exact duration, give prompts and record according to what is medically important: If the labor process and delivery (giving birth) lasted:</span>
<span style="color:blue">● less than 24 hours - interviewer enters 23 hours;</span>
<span style="color:blue">● at least 24 hours – interviewer enters 25 hours.</span>
<span style="color:blue">For don't know, enter “99”. For refuse to answer, enter “88”. If the given duration happens to be 88 hours, enter "87" so the answer is not automatically coded as refuse to answer.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap + garbled placenta phrase: contrasts `'kurang dari 24 jam'` vs `'lebih dari 24 jam'` (omitting exact 24h), and writes garbled `'keluarnya persalinan (melahirkan) ari-ari (plasenta)'` ('expulsion of childbirth of the placenta') instead of `'keluarnya ari-ari (plasenta)'`. (BT note: Awkward duplicate gloss 'keluarnya persalinan (melahirkan) ari-ari (plasenta)' (over-translated 'delivery of the placenta' as 'expulsion of childbirth of the placenta'!). Also boundary gap <24 vs >24 hours.)

### M272. `question / Id10382 / hint`
- **Item:** `question / Id10382 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the labour last for less than 24 hours (interviewer to enter 23 hours), or for more than 24 hours (interviewer to enter 25 hours)? If less than one hour enter 0. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `Jika responden tidak dapat menjawab, berikan petunjuk: Apakah nyeri persalinan berlangsung kurang dari 24 jam (pewawancara memasukkan 23 jam), atau lebih dari 24 jam (pewawancara memasukkan 25 jam)? Jika kurang dari satu jam masukkan 0. Untuk tidak tahu, masukkan "99". Untuk menolak menjawab, masukkan "88".`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, give a prompt: Did labor pain last less than 24 hours (interviewer enters 23 hours), or more than 24 hours (interviewer enters 25 hours)? If less than one hour enter 0. For don't know, enter "99". For refusing to answer, enter "88".`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah proses persalinan berlangsung kurang dari 24 jam (pewawancara memasukkan 23 jam), atau setidaknya 24 jam (pewawancara memasukkan 25 jam)? Jika kurang dari satu jam masukkan 0. Untuk tidak tahu, masukkan "99". Untuk menolak menjawab, masukkan "88".`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Did the labor process last less than 24 hours (interviewer enters 23 hours), or at least 24 hours (interviewer enters 25 hours)? If less than one hour enter 0. For don't know, enter "99". For refuse to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap + `'nyeri persalinan'`: contrasts `'kurang dari 24 jam'` (<24h) vs `'lebih dari 24 jam'` (>24h), leaving exact 24h excluded; change upper branch to `'setidaknya 24 jam'` and use `'proses persalinan'`. (BT note: Literally 'kurang dari 24 jam' (<24) vs 'lebih dari 24 jam' (>24), omitting exact 24 hours.)

### M273. `question / Id10382 / label`
- **Item:** `question / Id10382 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10382) How many hours did labour and delivery take?`
- **Previous Text:** `(Id10382) Berapa jam proses nyeri persalinan dan persalinan (melahirkan) berlangsung?`
- **Blind Back-Translation (Before):** `(Id10382) For how many hours did the process of labor pains and delivery (childbirth) last?`
- **Corrected Text:** `(Id10382) Berapa jam proses persalinan dan persalinan (melahirkan) berlangsung?`
- **Verified Back-Translation (After):** `(Id10382) How many hours did the labor process and delivery (giving birth) last?`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M274. `question / Id10387 / label`
- **Item:** `question / Id10387 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10387) Was the delivery normal vaginal, without forceps or vacuum?`
- **Previous Text:** `(Id10387) Apakah persalinan (melahirkan) berlangsung normal melalui vagina, tanpa bantuan forsep atau vakum?`
- **Blind Back-Translation (Before):** `(Id10387) Did delivery (childbirth) take place normally through the vagina, without the assistance of forceps or vacuum?`
- **Corrected Text:** `(Id10387) Apakah persalinan (melahirkan) berlangsung normal melalui vagina, tanpa bantuan forseps atau vakum?`
- **Verified Back-Translation (After):** `(Id10387) Did the delivery (giving birth) occur normally through the vagina, without forceps or vacuum assistance?`
- **Clinical / Verbal Autopsy Rationale:** Spelling inconsistency: `'forsep'` here vs `'forseps'` in `Id10342`–`Id10343` and guidance hints; standardize to `'forseps'`. (BT note: Spelled 'forsep' here vs 'forseps' in Id10342/Id10343.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M275. `question / Id10388 / label`
- **Item:** `question / Id10388 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10388) Was the delivery vaginal, with forceps or vacuum?`
- **Previous Text:** `(Id10388) Apakah persalinan (melahirkan) berlangsung melalui vagina, dengan bantuan forsep atau vakum?`
- **Blind Back-Translation (Before):** `(Id10388) Did delivery (childbirth) take place through the vagina, with the assistance of forceps or vacuum?`
- **Corrected Text:** `(Id10388) Apakah persalinan (melahirkan) berlangsung melalui vagina, dengan bantuan forseps atau vakum?`
- **Verified Back-Translation (After):** `(Id10388) Did the delivery (giving birth) occur through the vagina, with forceps or vacuum assistance?`
- **Clinical / Verbal Autopsy Rationale:** Spelling inconsistency: `'forsep'` here vs `'forseps'` in `Id10342`–`Id10343` and guidance hints; standardize to `'forseps'`. [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M276. `question / Id10389 / guidance_hint`
- **Item:** `question / Id10389 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The term “Caesarean” refers to an abdominal operation that is used to cut open the womb and extract the child from the abdomen. This term “Caesarean” is commonly known to members of the community, but where necessary, the local words or terms for delivery of child through abdominal operation could be used.</span>`
- **Previous Text:** `<span style="color:blue">Istilah "Sesar" (Caesarean) merujuk pada operasi perut yang dilakukan untuk menyayat rahim dan mengeluarkan bayi dari dalam perut. Istilah "Sesar" ini umumnya dikenal oleh masyarakat, tetapi jika diperlukan, kata atau istilah setempat untuk persalinan (melahirkan) anak melalui operasi perut dapat digunakan.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The term "Sesar" (Caesarean) refers to abdominal surgery performed to incise the uterus and deliver the baby out of the abdomen. This term "Sesar" is commonly known by the community, though if needed, local words or terms for delivering a child via abdominal surgery may be used.</span>`
- **Corrected Text:** `<span style="color:blue">Istilah "Sesar" merujuk pada operasi perut yang dilakukan untuk menyayat rahim dan mengeluarkan bayi dari dalam perut. Istilah "Sesar" ini umumnya dikenal oleh masyarakat, tetapi jika diperlukan, kata atau istilah setempat untuk persalinan (melahirkan) anak melalui operasi perut dapat digunakan.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The term "Cesarean" refers to abdominal surgery performed to incise the uterus and take the baby out from inside the abdomen. This term "Cesarean" is generally known by the community, but if needed, a local word or term for delivery (giving birth) of a child via abdominal surgery can be used.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English parenthetical `'(Caesarean)'`. (BT note: Contains parenthetical English '(Caesarean)'.)

### M277. `question / Id10395 / label`
- **Item:** `question / Id10395 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10395) During labour, did the you/the baby's mother suffer from fever?`
- **Previous Text:** `(Id10395) Selama nyeri persalinan, apakah Anda/ibu dari bayi tersebut mengalami demam?`
- **Blind Back-Translation (Before):** `(Id10395) During labor pains, did you/the mother of the baby experience a fever?`
- **Corrected Text:** `(Id10395) Selama proses persalinan, apakah Anda/ibu dari bayi tersebut mengalami demam?`
- **Verified Back-Translation (After):** `(Id10395) During the labor process, did you/the mother of the baby experience a fever?`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M278. `question / Id10396 / guidance_hint`
- **Item:** `question / Id10396 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Blood pressure is checked during periodic antenatal care visits, and if high, the health worker would inform the pregnant women about high blood pressure and advise them to reduce salt in the diet, and possibly prescribe some medications. High blood pressure during pregnancy may be associated with low birth weight and premature delivery and other complications. In some instances, high blood pressure may manifest only during labour or delivery. Mothers and/or their relative would be able to recall and report about high blood pressure and so probe carefully. </span>`
- **Previous Text:** `<span style="color:blue">Tekanan darah diperiksa selama kunjungan pemeriksaan kehamilan berkala, dan jika tinggi, petugas kesehatan akan memberi tahu ibu hamil mengenai tekanan darah tinggi dan menyarankan untuk mengurangi garam dalam makanan, serta mungkin meresepkan beberapa obat. Tekanan darah tinggi selama kehamilan dapat berhubungan dengan berat badan lahir rendah, persalinan (melahirkan) prematur, dan komplikasi lainnya. Pada beberapa kasus, tekanan darah tinggi mungkin baru terlihat selama nyeri persalinan atau persalinan (melahirkan). Ibu dan/atau kerabatnya biasanya dapat mengingat dan melaporkan tentang tekanan darah tinggi tersebut, sehingga galilah informasi dengan saksama. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Blood pressure is checked during periodic antenatal checkup visits, and if high, the health worker will inform the pregnant woman regarding high blood pressure and advise reducing salt in food, as well as possibly prescribing some medicines. High blood pressure during pregnancy may be associated with low birth weight, premature delivery (childbirth), and other complications. In some cases, high blood pressure might only become apparent during labor pains or delivery (childbirth). Mothers and/or their relatives can usually recall and report about that high blood pressure, so probe carefully. </span>`
- **Corrected Text:** `<span style="color:blue">Tekanan darah diperiksa selama kunjungan pemeriksaan kehamilan berkala, dan jika tinggi, petugas kesehatan akan memberi tahu ibu hamil mengenai tekanan darah tinggi dan menyarankan untuk mengurangi garam dalam makanan, serta mungkin meresepkan beberapa obat. Tekanan darah tinggi selama kehamilan dapat berhubungan dengan berat badan lahir rendah, persalinan (melahirkan) prematur, dan komplikasi lainnya. Pada beberapa kasus, tekanan darah tinggi mungkin baru terlihat selama proses persalinan atau persalinan (melahirkan). Ibu dan/atau kerabatnya biasanya dapat mengingat dan melaporkan tentang tekanan darah tinggi tersebut, sehingga galilah informasi dengan saksama. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Blood pressure is checked during routine antenatal check-up visits, and if high, health workers will inform the pregnant mother about high blood pressure and advise reducing salt in food, and may prescribe some medicine. High blood pressure during pregnancy can be associated with low birth weight, premature delivery (giving birth), and other complications. In some cases, high blood pressure may only become apparent during the labor process or delivery (giving birth). The mother and/or her relatives can usually remember and report about that high blood pressure, so probe the information carefully. </span>`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M279. `question / Id10396 / label`
- **Item:** `question / Id10396 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10396) During the last 3 months of pregnancy, labour or delivery, did you/the baby's mother suffer from high blood pressure?`
- **Previous Text:** `(Id10396) Selama 3 bulan terakhir masa kehamilan, nyeri persalinan, atau persalinan (melahirkan), apakah Anda/ibu dari bayi tersebut mengalami tekanan darah tinggi?`
- **Blind Back-Translation (Before):** `(Id10396) During the last 3 months of pregnancy, labor pains, or delivery (childbirth), did you/the mother of the baby have high blood pressure?`
- **Corrected Text:** `(Id10396) Selama 3 bulan terakhir masa kehamilan, proses persalinan, atau persalinan (melahirkan), apakah Anda/ibu dari bayi tersebut mengalami tekanan darah tinggi?`
- **Verified Back-Translation (After):** `(Id10396) During the last 3 months of pregnancy, the labor process, or delivery (giving birth), did you/the mother of the baby experience high blood pressure?`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M280. `question / Id10399 / guidance_hint`
- **Item:** `question / Id10399 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Convulsions are rapid twitching or jerking movements of parts of the limbs or sometimes entire limbs, that usually lasts for few minutes and stops when the person becomes unconscious. The common term for convulsions is fits, and there is often a local term for such movements. In some instances, high blood pressure during pregnancy can lead to such fits, particularly in the last 3 months. In the absence of proper antenatal care, such convulsions may be the only major sign of underlying high blood pressure in pregnant women, with its known risks to the neonate as described above. Convulsions may also only occur during labour or delivery, which is a serious and dramatic event, and would be readily recalled. Clarify the meaning of the term convulsions, the period of interest (last 3 months) and record the response.</span>`
- **Previous Text:** `<span style="color:blue">Kejang adalah gerakan menyentak atau kelojotan cepat pada bagian anggota badan atau terkadang seluruh anggota badan, yang biasanya berlangsung selama beberapa menit dan berhenti ketika orang tersebut tidak sadarkan diri. Istilah umum untuk kejang adalah 'step' atau sawan, dan sering kali ada istilah lokal untuk gerakan tersebut. Dalam beberapa kasus, tekanan darah tinggi selama kehamilan dapat menyebabkan kejang tersebut, terutama dalam 3 bulan terakhir. Tanpa pemeriksaan kehamilan yang tepat, kejang tersebut mungkin menjadi satu-satunya tanda utama dari tekanan darah tinggi yang mendasari pada wanita hamil, dengan risiko yang diketahui bagi bayi baru lahir seperti dijelaskan di atas. Kejang juga mungkin hanya terjadi selama nyeri persalinan atau persalinan (melahirkan), yang merupakan peristiwa serius serta dramatis, dan akan mudah diingat. Jelaskan arti istilah kejang, periode yang dimaksud (3 bulan terakhir), dan catat jawabannya.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Convulsions are rapid jerking or thrashing movements in parts of limbs or sometimes entire limbs, which usually last for a few minutes and stop when that person becomes unconscious. Common terms for convulsions are 'step' or sawan (infantile/convulsive fits), and often there are local terms for such movements. In some cases, high blood pressure during pregnancy can cause those convulsions, especially in the last 3 months. Without proper antenatal checkups, those convulsions might be the sole primary sign of underlying high blood pressure in pregnant women, with known risks to newborn infants as explained above. Convulsions might also only occur during labor pains or delivery (childbirth), which is a serious as well as dramatic event, and will be easily remembered. Explain the meaning of the term convulsions, the period referred to (last 3 months), and record the answer.</span>`
- **Corrected Text:** `<span style="color:blue">Kejang adalah gerakan menyentak atau kelojotan cepat pada bagian anggota badan atau terkadang seluruh anggota badan, yang biasanya berlangsung selama beberapa menit dan berhenti ketika orang tersebut tidak sadarkan diri. Istilah umum untuk kejang adalah 'step' atau sawan, dan sering kali ada istilah lokal untuk gerakan tersebut. Dalam beberapa kasus, tekanan darah tinggi selama kehamilan dapat menyebabkan kejang tersebut, terutama dalam 3 bulan terakhir. Tanpa pemeriksaan kehamilan yang tepat, kejang tersebut mungkin menjadi satu-satunya tanda utama dari tekanan darah tinggi yang mendasari pada wanita hamil, dengan risiko yang diketahui bagi bayi baru lahir seperti dijelaskan di atas. Kejang juga mungkin hanya terjadi selama proses persalinan atau persalinan (melahirkan), yang merupakan peristiwa serius serta dramatis, dan akan mudah diingat. Jelaskan arti istilah kejang, periode yang dimaksud (3 bulan terakhir), dan catat jawabannya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Convulsions are rapid jerking or twitching movements of part of the limbs or sometimes all limbs, which usually last for several minutes and stop when the person is unconscious. Common terms for convulsions are 'step' or fits (sawan), and there are often local terms for those movements. In some cases, high blood pressure during pregnancy can cause such convulsions, especially in the last 3 months. Without proper antenatal check-ups, such convulsions may be the only main sign of underlying high blood pressure in a pregnant woman, with known risks for the newborn as explained above. Convulsions may also only occur during the labor process or delivery (giving birth), which is a serious and dramatic event, and will be easily remembered. Explain the meaning of the term convulsions, the period meant (last 3 months), and record the answer.</span>`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M281. `question / Id10399 / label`
- **Item:** `question / Id10399 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10399) During the last 3 months of pregnancy, labour or delivery, did you/the baby's mother suffer from convulsions?`
- **Previous Text:** `(Id10399) Selama 3 bulan terakhir kehamilan, nyeri persalinan, atau persalinan (melahirkan), apakah Anda/ibu dari bayi tersebut mengalami kejang?`
- **Blind Back-Translation (Before):** `(Id10399) During the last 3 months of pregnancy, labor pains, or delivery (childbirth), did you/the mother of the baby experience convulsions/seizures?`
- **Corrected Text:** `(Id10399) Selama 3 bulan terakhir kehamilan, proses persalinan, atau persalinan (melahirkan), apakah Anda/ibu dari bayi tersebut mengalami kejang?`
- **Verified Back-Translation (After):** `(Id10399) During the last 3 months of pregnancy, the labor process, or delivery (giving birth), did you/the mother of the baby experience convulsions?`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M282. `question / Id10402 / guidance_hint`
- **Item:** `question / Id10402 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Bleeding from the birth canal before the start of labour is an important sign, and is often associated with a disorder of the placenta (use local term). Excessive bleeding endangers the life of both the mother and the neonate. This is usually readily recalled and reported by the mother.</span>`
- **Previous Text:** `<span style="color:blue">Perdarahan dari jalan lahir sebelum nyeri persalinan dimulai merupakan tanda penting, dan sering kali berkaitan dengan gangguan pada ari-ari (plasenta). Perdarahan berlebih membahayakan nyawa ibu maupun bayi baru lahir. Hal ini biasanya mudah diingat dan dilaporkan oleh ibu.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Bleeding from the birth canal before labor pains start is an important sign, and is often related to disorders of the placenta (afterbirth / ari-ari). Excessive bleeding endangers the lives of both mother and newborn infant. This is usually easily remembered and reported by the mother.</span>`
- **Corrected Text:** `<span style="color:blue">Perdarahan dari jalan lahir sebelum proses persalinan dimulai merupakan tanda penting, dan sering kali berkaitan dengan gangguan pada ari-ari (plasenta). Perdarahan berlebih membahayakan nyawa ibu maupun bayi baru lahir. Hal ini biasanya mudah diingat dan dilaporkan oleh ibu.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Bleeding from the birth canal before the labor process begins is an important sign, and is often related to a disorder of the afterbirth (placenta). Excessive bleeding endangers the lives of both the mother and the newborn. This is usually easily remembered and reported by the mother.</span>`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M283. `question / Id10402 / label`
- **Item:** `question / Id10402 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10402) Did you/the baby's mother have vaginal bleeding during the last 3 months of pregnancy but before labour started?`
- **Previous Text:** `(Id10402) Apakah Anda/ibu bayi mengalami perdarahan dari vagina selama 3 bulan terakhir masa kehamilan tetapi sebelum nyeri persalinan dimulai?`
- **Blind Back-Translation (Before):** `(Id10402) Did you/the baby's mother experience bleeding from the vagina during the last 3 months of pregnancy but before labor pains started?`
- **Corrected Text:** `(Id10402) Apakah Anda/ibu bayi mengalami perdarahan dari vagina selama 3 bulan terakhir masa kehamilan tetapi sebelum proses persalinan dimulai?`
- **Verified Back-Translation (After):** `(Id10402) Did you/the baby's mother experience bleeding from the vagina during the last 3 months of pregnancy but before the labor process began?`
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`.

### M284. `question / Id10413 / guidance_hint`
- **Item:** `question / Id10413 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The term “smoke” is used in this question to specifically capture kinds of tobacco that are smoked. Smoking tobacco is related to lung cancer, oral cancer, and chronic asthma, among others. This question does not aim to capture use or consumption of chewing tobacco. The series inquires about smoking tobacco about any period during life (i.e. not only the current status before death). If the response is "NO/DK/Ref", skip to Id10414.</span>`
- **Previous Text:** `<span style="color:blue">Istilah “merokok” digunakan dalam pertanyaan ini untuk secara khusus mencakup jenis tembakau yang dihisap. Merokok tembakau berkaitan dengan kanker paru-paru, kanker mulut, dan asma kronis, antara lain. Pertanyaan ini tidak bertujuan untuk mencakup penggunaan atau konsumsi tembakau kunyah. Rangkaian pertanyaan ini menanyakan tentang merokok tembakau pada periode mana pun selama hidup (yaitu tidak hanya status menjelang kematian). Jika jawabannya "TIDAK/TIDAK TAHU/MENOLAK" (NO/DK/Ref), lewati ke Id10414.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The term “smoking” is used in this question to specifically cover types of tobacco that are inhaled/smoked. Smoking tobacco is associated with lung cancer, oral cancer, and chronic asthma [asma kronis], among others. This question does not aim to cover the use or consumption of chewing tobacco. This series of questions asks about smoking tobacco at any period during life (i.e. not only status leading up to death). If the answer is "NO/DON'T KNOW/REFUSED" (NO/DK/Ref), skip to Id10414.</span>`
- **Corrected Text:** `<span style="color:blue">Istilah “merokok” digunakan dalam pertanyaan ini untuk secara khusus mencakup jenis tembakau yang dihisap. Merokok tembakau berkaitan dengan kanker paru-paru, kanker mulut, dan asma kronis, antara lain. Pertanyaan ini tidak bertujuan untuk mencakup penggunaan atau konsumsi tembakau kunyah. Rangkaian pertanyaan ini menanyakan tentang merokok tembakau pada periode mana pun selama hidup (yaitu tidak hanya status menjelang kematian). Jika jawabannya "TIDAK/TIDAK TAHU/MENOLAK", lewati ke Id10414.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The term “smoking” is used in this question to specifically cover types of tobacco that are smoked. Smoking tobacco is associated with lung cancer, oral cancer, and chronic asthma, among others. This question does not aim to cover the use or consumption of chewing tobacco. This series of questions asks about smoking tobacco at any period during life (i.e., not only status approaching death). If the answer is "NO/DON'T KNOW/REFUSE", skip to Id10414.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains redundant English code `'(NO/DK/Ref)'` after Indonesian label. (BT note: Contains parenthetical English '(NO/DK/Ref)'; says 'asma kronis' (chronic asthma).)

### M285. `question / Id10413 / hint`
- **Item:** `question / Id10413 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `To clarify, the series inquires about tobacco consumption about any period during life (i.e. not only the current status before death).`
- **Previous Text:** `Untuk memperjelas, rangkaian pertanyaan ini menanyakan tentang konsumsi tembakau pada periode mana pun selama hidup (yaitu tidak hanya status menjelang kematian).`
- **Blind Back-Translation (Before):** `To clarify, this series of questions asks about tobacco consumption at any period during life (that is, not only the status leading up to death).`
- **Corrected Text:** `Sebagai penjelasan, rangkaian pertanyaan ini menanyakan tentang konsumsi tembakau pada periode mana pun selama hidupnya (yaitu tidak hanya status menjelang kematian).`
- **Verified Back-Translation (After):** `As an explanation, this series of questions asks about tobacco consumption at any period during their life (i.e., not only status approaching death).`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|hint, 2 variants): standardize to single canonical Indonesian phrasing (`Sebagai penjelasan, rangkaian pertanyaan ini menanyakan tentang konsumsi tembaka...`).

### M286. `question / Id10413_a / hint`
- **Item:** `question / Id10413_a / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `[ If deceased smoked for less than 1 month, enter 1 month as duration for the VA interview. ]`
- **Previous Text:** `[ Jika orang yang meninggal merokok kurang dari 1 bulan, masukkan 1 bulan sebagai durasi untuk wawancara VA. ]`
- **Blind Back-Translation (Before):** `[ If the deceased person smoked for less than 1 month, enter 1 month as the duration for the VA interview. ]`
- **Corrected Text:** `[ Jika orang yang meninggal merokok kurang dari 1 bulan, masukkan 1 bulan sebagai durasi merokok untuk wawancara VA. ]`
- **Verified Back-Translation (After):** `[ If the deceased person smoked for less than 1 month, enter 1 month as the smoking duration for the VA interview. ]`
- **Clinical / Verbal Autopsy Rationale:** Ambiguous duration referent: `'masukkan 1 bulan sebagai durasi untuk wawancara VA'` could read as VA interview duration; specify `'sebagai durasi merokok untuk wawancara VA'`.

### M287. `question / Id10414 / constraint_message`
- **Item:** `question / Id10414 / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `Tidak mungkin memilih rokok atau pipa rokok dan menjawab "tidak" untuk "Apakah dia merokok tembakau?". Silakan kembali dan perbaiki pilihan tersebut.`
- **Blind Back-Translation (Before):** `It is impossible to select cigarettes or tobacco pipe and answer "no" to "Did he/she smoke tobacco?". Please go back and correct that choice.`
- **Corrected Text:** `Tidak dapat memilih Rokok atau Pipa tembakau (cangklong) sekaligus menjawab "Tidak" untuk pertanyaan "Apakah dia pernah merokok tembakau?". Silakan kembali dan perbaiki pilihan tersebut.`
- **Verified Back-Translation (After):** `Cannot select Cigarettes or Tobacco pipe (cangklong) while also answering "No" to the question "Did he/she ever smoke tobacco?". Please go back and fix that selection.`
- **Clinical / Verbal Autopsy Rationale:** Quoted question/choice mismatch + Rule #33 divergence: quotes `'"Apakah dia/beliau merokok tembakau?"'` omitting `'pernah'` ('ever') from `Id10413|label`, says `'pipa rokok'`/`'pipa'` instead of `'Pipa tembakau (cangklong)'`, and diverges (`dia` vs `beliau`). (BT note: Quoted question omits 'pernah' ('ever'), reading 'Did he/she smoke tobacco?'.)

### M288. `question / Id10414 / guidance_hint`
- **Item:** `question / Id10414 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The question aims to capture consumption of smokeless tobacco products in the form of chewing and/or sniffing. If the response is "NO/DK/Ref", skip to Id10418.</span>`
- **Previous Text:** `<span style="color:blue">Pertanyaan ini bertujuan untuk mencatat konsumsi produk tembakau tanpa asap berupa mengunyah dan/atau menghirup tembakau. Jika jawabannya "TIDAK/Tidak tahu/Menolak", lewati ke Id10418.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question aims to record consumption of smokeless tobacco products in the form of chewing and/or sniffing/snuffing tobacco. If the answer is "NO/Don't know/Refused", skip to Id10418.</span>`
- **Corrected Text:** `<span style="color:blue">Pertanyaan ini bertujuan untuk mencatat konsumsi produk tembakau tanpa asap berupa mengunyah dan/atau menghirup tembakau sedot lewat hidung. Jika jawabannya "TIDAK/Tidak tahu/Menolak", lewati ke Id10418.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question aims to record the consumption of smokeless tobacco products in the form of chewing and/or inhaling snuff tobacco through the nose. If the answer is "NO/Don't know/Refuse", skip to Id10418.</span>`
- **Clinical / Verbal Autopsy Rationale:** Smoking-vs-sniffing ambiguity: `'menghirup tembakau'` ('inhaling tobacco') can be confused with inhaling tobacco smoke (`Id10413`); clarify nasal snuff (`'menghirup tembakau sedot lewat hidung'`).

### M289. `question / Id10414 / label`
- **Item:** `question / Id10414 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10414) Did s/he ever chew and/or sniff tobacco?`
- **Previous Text:** `(Id10414) Apakah beliau pernah mengunyah dan/atau menghirup tembakau?`
- **Blind Back-Translation (Before):** `(Id10414) Did he/she (honorific) ever chew and/or inhale/snuff tobacco?`
- **Corrected Text:** `(Id10414) Apakah beliau pernah mengunyah dan/atau menghirup tembakau sedot lewat hidung?`
- **Verified Back-Translation (After):** `(Id10414) Did he/she ever chew and/or inhale snuff tobacco through the nose?`
- **Clinical / Verbal Autopsy Rationale:** Smoking-vs-sniffing ambiguity: `'menghirup tembakau'` ('inhaling tobacco') can be confused with inhaling tobacco smoke (`Id10413`); clarify nasal snuff (`'menghirup tembakau sedot lewat hidung'`). (BT note: Uses adult honorific 'beliau'; 'menghirup tembakau' literally 'inhale tobacco' (could be confused with smoking unless nasal snuff is specified).) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M290. `question / Id10414_a / constraint_message`
- **Item:** `question / Id10414_a / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `Tidak dapat memilih rokok atau pipa dan memilih "tidak" untuk pertanyaan "Apakah beliau merokok tembakau?". Silakan kembali dan perbaiki pilihan tersebut.`
- **Blind Back-Translation (Before):** `Cannot select cigarettes or pipe and select "no" for the question "Did he/she smoke tobacco?". Please go back and correct that choice.`
- **Corrected Text:** `Tidak dapat memilih Rokok atau Pipa tembakau (cangklong) sekaligus menjawab "Tidak" untuk pertanyaan "Apakah dia pernah merokok tembakau?". Silakan kembali dan perbaiki pilihan tersebut.`
- **Verified Back-Translation (After):** `Cannot select Cigarettes or Tobacco pipe (cangklong) while also answering "No" to the question "Did he/she ever smoke tobacco?". Please go back and fix that selection.`
- **Clinical / Verbal Autopsy Rationale:** Quoted question/choice mismatch + Rule #33 divergence: quotes `'"Apakah dia/beliau merokok tembakau?"'` omitting `'pernah'` ('ever') from `Id10413|label`, says `'pipa rokok'`/`'pipa'` instead of `'Pipa tembakau (cangklong)'`, and diverges (`dia` vs `beliau`). (BT note: Quoted question omits 'pernah' ('ever') and uses 'beliau' vs 'dia' in Id10414|constraint_message.)

### M291. `question / Id10414_a / guidance_hint`
- **Item:** `question / Id10414_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Enter the duration for which the deceased chewed and/or sniffed tobacco in number of months or years. If the deceased chewed and/or sniffed tobacco for less than 1 month, enter 1 month as duration.</span>`
- **Previous Text:** `<span style="color:blue">Masukkan durasi orang yang meninggal mengunyah dan/atau menghirup tembakau dalam hitungan bulan atau tahun. Jika orang yang meninggal mengunyah dan/atau menghirup tembakau selama kurang dari 1 bulan, masukkan 1 bulan sebagai durasinya.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the duration the deceased person chewed and/or snuffed tobacco in months or years. If the deceased person chewed and/or snuffed tobacco for less than 1 month, enter 1 month as the duration.</span>`
- **Corrected Text:** `<span style="color:blue">Masukkan durasi orang yang meninggal mengunyah dan/atau menghirup tembakau sedot lewat hidung dalam hitungan bulan atau tahun. Jika orang yang meninggal mengunyah dan/atau menghirup tembakau sedot lewat hidung selama kurang dari 1 bulan, masukkan 1 bulan sebagai durasinya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the duration the deceased person chewed and/or inhaled snuff tobacco through the nose in months or years. If the deceased person chewed and/or inhaled snuff tobacco through the nose for less than 1 month, enter 1 month as the duration.</span>`
- **Clinical / Verbal Autopsy Rationale:** Smoking-vs-sniffing ambiguity: `'menghirup tembakau'` ('inhaling tobacco') can be confused with inhaling tobacco smoke (`Id10413`); clarify nasal snuff (`'menghirup tembakau sedot lewat hidung'`).

### M292. `question / Id10414_a / label`
- **Item:** `question / Id10414_a / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10414_a) For how long did s/he chew and/or sniff  tobacco?`
- **Previous Text:** `(Id10414_a) Berapa lama beliau mengunyah dan/atau menghirup tembakau?`
- **Blind Back-Translation (Before):** `(Id10414_a) For how long did he/she (honorific) chew and/or inhale/snuff tobacco?`
- **Corrected Text:** `(Id10414_a) Berapa lama beliau mengunyah dan/atau menghirup tembakau sedot lewat hidung?`
- **Verified Back-Translation (After):** `(Id10414_a) How long did he/she chew and/or inhale snuff tobacco through the nose?`
- **Clinical / Verbal Autopsy Rationale:** Smoking-vs-sniffing ambiguity: `'menghirup tembakau'` ('inhaling tobacco') can be confused with inhaling tobacco smoke (`Id10413`); clarify nasal snuff (`'menghirup tembakau sedot lewat hidung'`). (BT note: Uses 'beliau'; 'menghirup tembakau' = inhale tobacco.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M293. `question / Id10414_b / constraint_message`
- **Item:** `question / Id10414_b / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `Tidak dapat memilih rokok atau pipa dan memilih "tidak" untuk pertanyaan "Apakah beliau merokok tembakau?". Silakan kembali dan perbaiki pilihan tersebut.`
- **Blind Back-Translation (Before):** `Cannot select cigarettes or pipe and select "no" for the question "Did he/she smoke tobacco?". Please go back and correct that choice.`
- **Corrected Text:** `Tidak dapat memilih Rokok atau Pipa tembakau (cangklong) sekaligus menjawab "Tidak" untuk pertanyaan "Apakah dia pernah merokok tembakau?". Silakan kembali dan perbaiki pilihan tersebut.`
- **Verified Back-Translation (After):** `Cannot select Cigarettes or Tobacco pipe (cangklong) while also answering "No" to the question "Did he/she ever smoke tobacco?". Please go back and fix that selection.`
- **Clinical / Verbal Autopsy Rationale:** Quoted question/choice mismatch + Rule #33 divergence: quotes `'"Apakah dia/beliau merokok tembakau?"'` omitting `'pernah'` ('ever') from `Id10413|label`, says `'pipa rokok'`/`'pipa'` instead of `'Pipa tembakau (cangklong)'`, and diverges (`dia` vs `beliau`). (BT note: Quoted question omits 'pernah' ('ever').)

### M294. `question / Id10414_b / guidance_hint`
- **Item:** `question / Id10414_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The question intends to know if there was ever a period in the life of the deceased when (s)he was chewing and/or sniffing tobacco daily (i.e. at least 1 time per day) – even if it was not continuous or if the deceased was not chewing and/or sniffing in the period leading to death.</span>`
- **Previous Text:** `<span style="color:blue">Pertanyaan ini bertujuan untuk mengetahui apakah pernah ada masa dalam hidup orang yang meninggal ketika beliau mengunyah dan/atau menghirup tembakau setiap hari (yaitu setidaknya 1 kali per hari) – meskipun tidak terus-menerus atau jika orang yang meninggal tidak mengunyah dan/atau menghirup tembakau pada masa menjelang kematian.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question aims to find out whether there was ever a period in the deceased person's life when they chewed and/or snuffed tobacco every day (i.e. at least 1 time per day) – even if not continuously or if the deceased person did not chew and/or snuff tobacco in the period leading up to death.</span>`
- **Corrected Text:** `<span style="color:blue">Pertanyaan ini bertujuan untuk mengetahui apakah pernah ada masa dalam hidup orang yang meninggal ketika beliau mengunyah dan/atau menghirup tembakau sedot lewat hidung setiap hari (yaitu setidaknya 1 kali per hari) – meskipun tidak terus-menerus atau jika orang yang meninggal tidak mengunyah dan/atau menghirup tembakau sedot lewat hidung pada masa menjelang kematian.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question aims to find out whether there was ever a time in the deceased person's life when he/she chewed and/or inhaled snuff tobacco through the nose every day (i.e., at least 1 time per day) – even if not continuously or if the deceased person did not chew and/or inhale snuff tobacco through the nose during the period approaching death.</span>`
- **Clinical / Verbal Autopsy Rationale:** Smoking-vs-sniffing ambiguity: `'menghirup tembakau'` ('inhaling tobacco') can be confused with inhaling tobacco smoke (`Id10413`); clarify nasal snuff (`'menghirup tembakau sedot lewat hidung'`).

### M295. `question / Id10414_b / hint`
- **Item:** `question / Id10414_b / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The question intends to know if there was ever a period in the life of the deceased when (s)he was chewing and/or sniffing tobacco daily - even if it was not continuous or if the deceased was not chewing and/or sniffing in the period leading to death.`
- **Previous Text:** `Pertanyaan ini bertujuan untuk mengetahui apakah pernah ada masa dalam hidup orang yang meninggal ketika beliau mengunyah dan/atau menghirup tembakau setiap hari - meskipun tidak terus-menerus atau jika orang yang meninggal tidak mengunyah dan/atau menghirup tembakau pada masa menjelang kematian.`
- **Blind Back-Translation (Before):** `This question aims to find out whether there was ever a time in the deceased person's life when he/she chewed and/or inhaled/snuffed tobacco every day - even if not continuously or if the deceased person did not chew and/or inhale/snuff tobacco in the period leading up to death.`
- **Corrected Text:** `Pertanyaan ini bertujuan untuk mengetahui apakah pernah ada masa dalam hidup orang yang meninggal ketika beliau mengunyah dan/atau menghirup tembakau sedot lewat hidung setiap hari - meskipun tidak terus-menerus atau jika orang yang meninggal tidak mengunyah dan/atau menghirup tembakau sedot lewat hidung pada masa menjelang kematian.`
- **Verified Back-Translation (After):** `This question aims to find out whether there was ever a time in the deceased person's life when he/she chewed and/or inhaled snuff tobacco through the nose every day - even if not continuously or if the deceased person did not chew and/or inhale snuff tobacco through the nose during the period approaching death.`
- **Clinical / Verbal Autopsy Rationale:** Smoking-vs-sniffing ambiguity: `'menghirup tembakau'` ('inhaling tobacco') can be confused with inhaling tobacco smoke (`Id10413`); clarify nasal snuff (`'menghirup tembakau sedot lewat hidung'`).

### M296. `question / Id10414_b / label`
- **Item:** `question / Id10414_b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10414_b) Did s/he ever chew and/or sniff tobacco daily?`
- **Previous Text:** `(Id10414_b) Apakah beliau pernah mengunyah dan/atau menghirup tembakau setiap hari?`
- **Blind Back-Translation (Before):** `(Id10414_b) Did he/she (honorific) ever chew and/or inhale/snuff tobacco every day?`
- **Corrected Text:** `(Id10414_b) Apakah beliau pernah mengunyah dan/atau menghirup tembakau sedot lewat hidung setiap hari?`
- **Verified Back-Translation (After):** `(Id10414_b) Did he/she ever chew and/or inhale snuff tobacco through the nose every day?`
- **Clinical / Verbal Autopsy Rationale:** Smoking-vs-sniffing ambiguity: `'menghirup tembakau'` ('inhaling tobacco') can be confused with inhaling tobacco smoke (`Id10413`); clarify nasal snuff (`'menghirup tembakau sedot lewat hidung'`). (BT note: Uses 'beliau'; 'menghirup tembakau' = inhale tobacco.) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M297. `question / Id10466 / label`
- **Item:** `question / Id10466 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10466) [Record the first antecedent cause of death from the certificate  (line 1b)]`
- **Previous Text:** `(Id10466) [Catat penyebab pendahulu pertama kematian dari surat keterangan kematian (baris 1b)]`
- **Blind Back-Translation (Before):** `(Id10466) [Record the first antecedent cause of death from the death certificate (line 1b)]`
- **Corrected Text:** `(Id10466) [Catat penyebab pendahulu pertama kematian dari surat keterangan medis penyebab kematian (baris 1b)]`
- **Verified Back-Translation (After):** `(Id10466) [Record the first antecedent cause of death from the medical certificate of cause of death (line 1b)]`
- **Clinical / Verbal Autopsy Rationale:** Says `'surat keterangan kematian'` (civil death certificate wording) instead of `'surat keterangan medis penyebab kematian'` (MCCOD), blurring civil certificate (`Id10069_a`) with MCCOD (`Id10462`–`Id10473`). (BT note: Says 'surat keterangan kematian' (death certificate, omitting 'medis penyebab kematian').) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M298. `question / Id10468 / guidance_hint`
- **Item:** `question / Id10468 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Copy the cause from the third line of the death certificate if there is one listed as well as its duration.</span>`
- **Previous Text:** `<span style="color:blue">Salin penyebab dari baris ketiga surat keterangan kematian jika tercantum beserta durasinya.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Copy the cause from the third line of the death certificate if listed along with its duration.</span>`
- **Corrected Text:** `<span style="color:blue">Salin penyebab kematian dari baris ketiga surat keterangan kematian jika tercantum, beserta durasinya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Copy the cause of death from the third line of the death certificate if listed, along with its duration.</span>`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (2x question|guidance_hint, 2 variants): standardize to single canonical Indonesian phrasing (`<span style="color:blue">Salin penyebab kematian dari baris ketiga surat keteran...`).

### M299. `question / Id10468 / hint`
- **Item:** `question / Id10468 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `Jika rincian ini tidak ada, catat "-” (tidak tersedia).`
- **Blind Back-Translation (Before):** `If these details do not exist, record "-” (not available).`
- **Corrected Text:** `Jika rincian ini tidak ada, catat "-" (tidak tersedia).`
- **Verified Back-Translation (After):** `If this detail is not present, record "-" (not available).`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Mixed straight+curly quote "-”.)

### M300. `question / Id10468 / label`
- **Item:** `question / Id10468 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10468) [Record the second antecedent cause of death from the certificate (line 1c)]`
- **Previous Text:** `(Id10468) [Catat penyebab kematian yang mendahului kedua dari surat keterangan kematian (baris 1c)]`
- **Blind Back-Translation (Before):** `(Id10468) [Record the second antecedent cause of death from the death certificate (line 1c)]`
- **Corrected Text:** `(Id10468) [Catat penyebab kematian yang mendahului kedua dari surat keterangan medis penyebab kematian (baris 1c)]`
- **Verified Back-Translation (After):** `(Id10468) [Record the second antecedent cause of death from the medical certificate of cause of death (line 1c)]`
- **Clinical / Verbal Autopsy Rationale:** Says `'surat keterangan kematian'` (civil death certificate wording) instead of `'surat keterangan medis penyebab kematian'` (MCCOD), blurring civil certificate (`Id10069_a`) with MCCOD (`Id10462`–`Id10473`). (BT note: Says 'surat keterangan kematian' (omitting 'medis penyebab kematian').) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M301. `question / Id10469 / hint`
- **Item:** `question / Id10469 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `Jika rincian ini tidak ada, catat "-” (tidak tersedia).`
- **Blind Back-Translation (Before):** `If these details do not exist, record "-” (not available).`
- **Corrected Text:** `Jika rincian ini tidak ada, catat "-" (tidak tersedia).`
- **Verified Back-Translation (After):** `If this detail is not present, record "-" (not available).`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Mixed straight+curly quote "-”.)

### M302. `question / Id10470 / hint`
- **Item:** `question / Id10470 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `Jika rincian ini tidak ada, catat "-” (tidak tersedia).`
- **Blind Back-Translation (Before):** `If these details do not exist, record "-” (not available).`
- **Corrected Text:** `Jika rincian ini tidak ada, catat "-" (tidak tersedia).`
- **Verified Back-Translation (After):** `If this detail is not present, record "-" (not available).`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Mixed straight+curly quote "-”.)

### M303. `question / Id10470 / label`
- **Item:** `question / Id10470 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10470) [Record the third antecedent cause of death from the certificate (line 1d)]`
- **Previous Text:** `(Id10470) [Catat penyebab kematian yang mendahului ketiga dari surat keterangan kematian (baris 1d)]`
- **Blind Back-Translation (Before):** `(Id10470) [Record the third antecedent cause of death from the death certificate (line 1d)]`
- **Corrected Text:** `(Id10470) [Catat penyebab kematian yang mendahului ketiga dari surat keterangan medis penyebab kematian (baris 1d)]`
- **Verified Back-Translation (After):** `(Id10470) [Record the third antecedent cause of death from the medical certificate of cause of death (line 1d)]`
- **Clinical / Verbal Autopsy Rationale:** Says `'surat keterangan kematian'` (civil death certificate wording) instead of `'surat keterangan medis penyebab kematian'` (MCCOD), blurring civil certificate (`Id10069_a`) with MCCOD (`Id10462`–`Id10473`). (BT note: Says 'surat keterangan kematian' (omitting 'medis penyebab kematian').) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M304. `question / Id10471 / hint`
- **Item:** `question / Id10471 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `Jika rincian ini tidak ada, catat "-” (tidak tersedia).`
- **Blind Back-Translation (Before):** `If these details do not exist, record "-” (not available).`
- **Corrected Text:** `Jika rincian ini tidak ada, catat "-" (tidak tersedia).`
- **Verified Back-Translation (After):** `If this detail is not present, record "-" (not available).`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Mixed straight+curly quote "-”.)

### M305. `question / Id10472 / hint`
- **Item:** `question / Id10472 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `Jika rincian ini tidak ada, catat "-” (tidak tersedia).`
- **Blind Back-Translation (Before):** `If these details do not exist, record "-” (not available).`
- **Corrected Text:** `Jika rincian ini tidak ada, catat "-" (tidak tersedia).`
- **Verified Back-Translation (After):** `If this detail is not present, record "-" (not available).`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Mixed straight+curly quote "-”.)

### M306. `question / Id10472 / label`
- **Item:** `question / Id10472 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10472) [Record the contributing cause(s) of death from the certificate (part 2)]`
- **Previous Text:** `(Id10472) [Catat penyebab kematian yang berkontribusi dari surat keterangan kematian (bagian 2)]`
- **Blind Back-Translation (Before):** `(Id10472) [Record the contributory cause(s) of death from the death certificate (part 2)]`
- **Corrected Text:** `(Id10472) [Catat penyebab kematian yang berkontribusi dari surat keterangan medis penyebab kematian (bagian 2)]`
- **Verified Back-Translation (After):** `(Id10472) [Record the contributing cause of death from the medical certificate of cause of death (part 2)]`
- **Clinical / Verbal Autopsy Rationale:** Says `'surat keterangan kematian'` (civil death certificate wording) instead of `'surat keterangan medis penyebab kematian'` (MCCOD), blurring civil certificate (`Id10069_a`) with MCCOD (`Id10462`–`Id10473`). (BT note: Says 'surat keterangan kematian' (omitting 'medis penyebab kematian').) [Flagged `needs_native_clinician_check=true` for native Indonesian clinician sign-off.]

### M307. `question / Id10473 / hint`
- **Item:** `question / Id10473 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If this detail is not present, record "-” (not available).`
- **Previous Text:** `Jika rincian ini tidak ada, catat "-” (tidak tersedia).`
- **Blind Back-Translation (Before):** `If these details do not exist, record "-” (not available).`
- **Corrected Text:** `Jika rincian ini tidak ada, catat "-" (tidak tersedia).`
- **Verified Back-Translation (After):** `If this detail is not present, record "-" (not available).`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote punctuation around hyphen (`“-“` inverted opening quotes or `"-”` mixed straight+curly quote); standardize to plain ASCII `'"-"'`. (BT note: Mixed straight+curly quote "-”.)

### M308. `question / Id10479 / constraint_message`
- **Item:** `question / Id10479 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select "Don't know" or "None of the above" together with other options.`
- **Previous Text:** `Pilihan "Tidak tahu" atau "Tidak satu pun di atas" tidak dapat dipilih bersamaan dengan pilihan lainnya.`
- **Blind Back-Translation (Before):** `The choice "Don't know" or "None of the above" cannot be selected together with other choices.`
- **Corrected Text:** `Pilihan "Tidak tahu" atau "Tidak ada yang di atas" tidak dapat dipilih bersamaan dengan pilihan lainnya.`
- **Verified Back-Translation (After):** `The option "Don't know" or "None of the above" cannot be selected together with other options.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (3x question|constraint_message, 2 variants): standardize to single canonical Indonesian phrasing (`Pilihan "Tidak tahu" atau "Tidak ada yang di atas" tidak dapat dipilih bersamaan...`). (BT note: Uses phrasing 'Tidak satu pun di atas' vs 'Tidak ada yang di atas' in Id10477/78.)

### M309. `question / Id10482 / guidance_hint`
- **Item:** `question / Id10482 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have COVID-19. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita COVID-19. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhirnya.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed as suffering from COVID-19. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other medical professional during their final illness.</span>`
- **Corrected Text:** `<span style="color:blue">Tanyakan apakah orang yang meninggal pernah didiagnosis menderita COVID-19. Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with COVID-19. Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness or earlier.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier'). (BT note: Reminder says 'selama penyakit terakhirnya' (omits 'or earlier').)

### M310. `question / Id10482 / hint`
- **Item:** `question / Id10482 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhirnya.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other medical professional during his/her final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhirnya' ONLY, missing 'or earlier'; uses 'tenaga medis profesional'.)

### M311. `question / Id10482 / label`
- **Item:** `question / Id10482 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10482) Was there any diagnosis by a health professional of COVID-19?`
- **Previous Text:** `(Id10482) Apakah ada diagnosis COVID-19 oleh tenaga medis profesional?`
- **Blind Back-Translation (Before):** `(Id10482) Was there a diagnosis of COVID-19 by a medical professional?`
- **Corrected Text:** `(Id10482) Apakah orang yang meninggal pernah didiagnosis menderita COVID-19 oleh tenaga kesehatan profesional?`
- **Verified Back-Translation (After):** `(Id10482) Was the deceased person ever diagnosed with COVID-19 by a health professional?`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. Also omits explicit `'pernah'` ('ever') for lifetime diagnosis. (BT note: Omits explicit deceased referent; uses 'tenaga medis profesional' (medical professional) instead of 'tenaga kesehatan profesional'.)

### M312. `question / Id10483 / hint`
- **Item:** `question / Id10483 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, tenaga kesehatan, atau tenaga medis profesional lainnya selama penyakit terakhirnya.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other medical professional during his/her final illness.`
- **Corrected Text:** `Ingatkan responden bahwa kita menanyakan diagnosis yang dinilai oleh dokter, petugas kesehatan, atau tenaga kesehatan profesional lainnya selama penyakit terakhir atau sebelumnya.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis assessed by a doctor, health worker, or other health professional during the final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction + Rule #33 8-variant drift: restricts diagnosis history to `'selama penyakit terakhir[nya]'` ('during the final illness' ONLY), omitting `'atau sebelumnya'` ('or earlier' lifetime scope). Converge all 22 hints to one canonical Indonesian sentence including `'selama penyakit terakhir atau sebelumnya'`. (BT note: Says 'selama penyakit terakhirnya' ONLY, missing 'or earlier'; uses 'tenaga medis profesional'.)

### M313. `question / Id10483 / label`
- **Item:** `question / Id10483 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10483) Did s(h)e have a recent test for COVID-19?`
- **Previous Text:** `(Id10483) Apakah beliau baru-baru ini menjalani tes COVID-19?`
- **Blind Back-Translation (Before):** `(Id10483) Did he/she (honorific) recently undergo a COVID-19 test?`
- **Corrected Text:** `(Id10483) Apakah orang yang meninggal baru-baru ini menjalani tes COVID-19?`
- **Verified Back-Translation (After):** `(Id10483) Did the deceased person recently undergo a COVID-19 test?`
- **Clinical / Verbal Autopsy Rationale:** Uses elevated adult honorific `'beliau'` on age-agnostic question covering neonates and children; use neutral `'orang yang meninggal'` or `'almarhum/almarhumah'`. (BT note: Uses adult honorific 'beliau'.)

### M314. `question / Id10487 / guidance_hint`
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
<span style="color:blue">Memiliki riwayat baru-baru ini tinggal bersama, melakukan kunjungan ke, atau merawat seseorang yang menderita COVID-19 dapat mengindikasikan bahwa orang yang meninggal mungkin juga menderita COVID-19. Harap perhatikan bahwa untuk bayi baru lahir (neonatus) atau anak kecil, Anda harus menghilangkan kata "merawat" dari pertanyaan. Responden mungkin tidak tahu apakah orang yang meninggal pernah melakukan kontak dengan orang yang terinfeksi COVID-19. Namun, Anda dapat menggali secara perlahan. Pertama, tanyakan apakah ada orang yang tinggal bersama atau melakukan kunjungan ke orang yang meninggal yang hasil tesnya positif COVID-19. Terkadang orang yang memiliki gejala yang mengarah ke COVID-19 mungkin tidak melakukan tes untuk memastikan COVID-19. Jika responden mengatakan bahwa tidak ada orang yang tinggal bersama atau melakukan kunjungan ke orang yang meninggal yang menjalani tes COVID, maka gali secara perlahan apakah ada yang mengalami gejala berikut: demam tinggi, kesulitan pernapasan, batuk, rasa lelah yang luar biasa, dan perubahan pada penciuman dan/atau pengecapan rasa. Jika ada yang hasil tesnya positif atau memiliki setidaknya 4 dari gejala-gejala ini, maka pilih jawaban "YA".</span>
<span style="color:blue">CATATAN: Pertanyaan dari Id10051 sampai Id10073 berkaitan dengan kewarganegaraan, sosial ekonomi tidak diperlukan untuk menilai penyebab kematian.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Having a recent history of living with, visiting, or caring for someone suffering from COVID-19 may indicate that the deceased person might also have suffered from COVID-19. Please note that for newborn infants (neonates) or young children, you must omit the word "caring for" from the question. The respondent might not know whether the deceased person ever had contact with someone infected with COVID-19. However, you can probe gently. First, ask whether anyone who lived with or visited the deceased person tested positive for COVID-19. Sometimes people who have symptoms pointing to COVID-19 might not take a test to confirm COVID-19. If the respondent says that no one who lived with or visited the deceased person underwent a COVID test, then gently probe whether anyone experienced the following symptoms: high fever, difficulty breathing, cough, extreme fatigue, and changes in smell and/or taste. If anyone tested positive or had at least 4 of these symptoms, then select the "YES" answer.</span>
<span style="color:blue">NOTE: Questions from Id10051 to Id10073 relate to citizenship, socio-economics [missing conjunction 'and'] are not required to assess the cause of death.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Memiliki riwayat baru-baru ini tinggal bersama, melakukan kunjungan ke, atau merawat seseorang yang menderita COVID-19 dapat mengindikasikan bahwa orang yang meninggal mungkin juga menderita COVID-19. Harap perhatikan bahwa untuk bayi baru lahir (neonatus) atau anak kecil, Anda harus menghilangkan kata "merawat" dari pertanyaan. Responden mungkin tidak tahu apakah orang yang meninggal pernah melakukan kontak dengan orang yang terinfeksi COVID-19. Namun, Anda dapat menggali secara perlahan. Pertama, tanyakan apakah ada orang yang tinggal bersama atau melakukan kunjungan ke orang yang meninggal yang hasil tesnya positif COVID-19. Terkadang orang yang memiliki gejala yang mengarah ke COVID-19 mungkin tidak melakukan tes untuk memastikan COVID-19. Jika responden mengatakan bahwa tidak ada orang yang tinggal bersama atau melakukan kunjungan ke orang yang meninggal yang menjalani tes COVID, maka gali secara perlahan apakah ada yang mengalami gejala berikut: demam tinggi, kesulitan pernapasan, batuk, rasa lelah yang luar biasa, dan perubahan pada penciuman dan/atau pengecapan rasa. Jika ada yang hasil tesnya positif atau memiliki setidaknya 4 dari gejala-gejala ini, maka pilih jawaban "YA".</span>
<span style="color:blue">CATATAN: Pertanyaan dari Id10051 sampai Id10073 berkaitan dengan kewarganegaraan dan sosial ekonomi tidak diperlukan untuk menilai penyebab kematian.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Having a recent history of living with, visiting, or caring for someone who has COVID-19 may indicate that the deceased person may also have had COVID-19. Please note that for a newborn (neonate) or young child, you must omit the word "caring for" from the question. The respondent may not know whether the deceased person ever had contact with someone infected with COVID-19. However, you can probe gently. First, ask whether anyone living with or visiting the deceased person tested positive for COVID-19. Sometimes people who have symptoms suggestive of COVID-19 may not take a test to confirm COVID-19. If the respondent says that no one living with or visiting the deceased person took a COVID test, then probe gently whether anyone experienced the following symptoms: high fever, breathing difficulty, cough, extreme fatigue, and changes in smell and/or taste. If anyone tested positive or had at least 4 of these symptoms, then select the answer "YES".</span>
<span style="color:blue">NOTE: Questions from Id10051 to Id10073 relating to citizenship and socioeconomics are not required to assess the cause of death.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Missing conjunction in NOTE (`'berkaitan dengan kewarganegaraan, sosial ekonomi tidak diperlukan'` -> `'berkaitan dengan kewarganegaraan dan sosial ekonomi tidak diperlukan'`). (BT note: Minor syntax splice in NOTE: 'berkaitan dengan kewarganegaraan, sosial ekonomi tidak diperlukan' (missing 'dan ... serta' / 'and are not required').)

### M315. `question / Interviewer / label`
- **Item:** `question / Interviewer / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `VA interviewer`
- **Previous Text:** `Pewawancara VA (otopsi verbal)`
- **Blind Back-Translation (Before):** `VA (verbal autopsy) Interviewer`
- **Corrected Text:** `Pewawancara VA (autopsi verbal)`
- **Verified Back-Translation (After):** `VA (verbal autopsy) interviewer`
- **Clinical / Verbal Autopsy Rationale:** Terminology inconsistency: `'otopsi'` here vs `'autopsi'` (KBBI standard) across `Id10010a..c`, `socialautopsy`, and `doris_autopsy_*`; standardize to `'autopsi'`. (BT note: Uses 'otopsi verbal' here whereas Id10010a..c use 'autopsi verbal'.)

### M316. `question / abha_address / hint`
- **Item:** `question / abha_address / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `e.g. name@abdm`
- **Previous Text:** `misalnya nama@abdm`
- **Blind Back-Translation (Before):** `for example nama@abdm`
- **Corrected Text:** `misalnya name@abdm`
- **Verified Back-Translation (After):** `for example name@abdm`
- **Clinical / Verbal Autopsy Rationale:** Translated literal ASCII handle example: `'nama@abdm'` translates `'name'` inside `'name@abdm'`; preserve literal ASCII `'name@abdm'`. (BT note: Literal 'nama@abdm' translates 'name' in the @abdm address example.)

### M317. `question / ageInDays / label`
- **Item:** `question / ageInDays / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Age in Days`
- **Previous Text:** `Usia dalam Hari`
- **Blind Back-Translation (Before):** `Age in Days`
- **Corrected Text:** `Usia dalam hari`
- **Verified Back-Translation (After):** `Age in days`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (3x question|label, 2 variants): standardize to single canonical Indonesian phrasing (`Usia dalam hari`).

### M318. `question / ageInDays2 / label`
- **Item:** `question / ageInDays2 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Age in Days`
- **Previous Text:** `Usia dalam Hari`
- **Blind Back-Translation (Before):** `Age in Days`
- **Corrected Text:** `Usia dalam hari`
- **Verified Back-Translation (After):** `Age in days`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template drift (3x question|label, 2 variants): standardize to single canonical Indonesian phrasing (`Usia dalam hari`).

### M319. `question / age_child_days / constraint_message`
- **Item:** `question / age_child_days / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Child's age is above 28 days; If response was greater than 60 days, ask respondent to report time in another unit.`
- **Previous Text:** `Usia anak di atas 28 hari; Jika jawaban lebih dari 60 hari, minta responden untuk menyebutkan waktu dalam satuan lain.`
- **Blind Back-Translation (Before):** `Child age is above 28 days; If the answer is more than 60 days, ask the respondent to state the time in another unit.`
- **Corrected Text:** `Usia anak 28 hari atau lebih; Jika jawaban lebih dari 60 hari, minta responden untuk menyebutkan waktu dalam satuan lain.`
- **Verified Back-Translation (After):** `Child's age is 28 days or more; If the answer is more than 60 days, ask the respondent to state the time in another unit.`
- **Clinical / Verbal Autopsy Rationale:** Age boundary gap: `'Usia anak di atas 28 hari'` ('above 28 days') excludes day 28; change to `'Usia anak 28 hari atau lebih'` (`>= 28 days`). (BT note: Literally 'di atas 28 hari' = above 28 days (>28, excluding day 28).)

### M320. `question / age_group / hint`
- **Item:** `question / age_group / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(1) Neonatal 0-27 completed days; (2) Child 28 days - through 11 years; (3) Adult - above 12 years.`
- **Previous Text:** `(1) Bayi baru lahir (neonatal) genap 0-27 hari; (2) Anak 28 hari - sampai 11 tahun; (3) Dewasa - di atas 12 tahun.`
- **Blind Back-Translation (Before):** `(1) Newborn baby (neonatal) exact/completed 0-27 days; (2) Child 28 days - up to 11 years; (3) Adult - above 12 years.`
- **Corrected Text:** `(1) Bayi baru lahir (neonatal) genap 0-27 hari; (2) Anak 28 hari - sampai 11 tahun; (3) Dewasa - 12 tahun ke atas.`
- **Verified Back-Translation (After):** `(1) Newborn (neonatal) completed 0-27 days; (2) Child 28 days - up to 11 years; (3) Adult - 12 years and older.`
- **Clinical / Verbal Autopsy Rationale:** Age boundary gap: `'(3) Dewasa - di atas 12 tahun'` ('above 12 years') leaves 12-year-olds orphaned between Child (`28 hari - sampai 11 tahun`) and Adult (`> 12`); change to `'(3) Dewasa - 12 tahun ke atas'` (`>= 12 years`). (BT note: Literally 'di atas 12 tahun' = above 12 years (strictly >12 rather than 12 years or older/above 11).)

### M321. `question / comment / guidance_hint`
- **Item:** `question / comment / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record any additional details about the interviewer here.</span>`
- **Previous Text:** `<span style="color:blue">Catat rincian tambahan tentang pewawancara di sini.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record additional details ABOUT the interviewer [tentang pewawancara] here.</span>`
- **Corrected Text:** `<span style="color:blue">Catat rincian atau pengamatan tambahan dari pewawancara mengenai wawancara ini di sini.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record any additional details or observations from the interviewer regarding this interview here.</span>`
- **Clinical / Verbal Autopsy Rationale:** Role/referent mistranslation (from WHO source `'about the interviewer'`): `'Catat rincian tambahan tentang pewawancara di sini.'` instructs recording details ABOUT the interviewer instead of additional comments/observations BY the interviewer about the interview. (BT note: CRITICAL PERSON/ROLE MISTRANSLATION: 'Catat rincian tambahan tentang pewawancara di sini' literally means 'Record additional details ABOUT the interviewer here' instead of 'additional observations/comments BY the interviewer (about the interview)'! Also note CTX has '(komentar) Komentar' translating the code prefix '(comment)' into '(komentar)'.)

### M322. `question / comment / label`
- **Item:** `question / comment / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(comment) Comment`
- **Previous Text:** `(komentar) Komentar`
- **Blind Back-Translation (Before):** `(komentar) Comments`
- **Corrected Text:** `(comment) Komentar`
- **Verified Back-Translation (After):** `(comment) Comment`
- **Clinical / Verbal Autopsy Rationale:** Translated leading code identifier: `'(komentar) Komentar'` translates variable prefix `(comment)` into Indonesian; restore `'(comment) Komentar'`. (BT note: Translated '(comment)' prefix into '(komentar)'.)

### M323. `question / id10120_unit / guidance_hint`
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
<span style="color:blue">Pilih satuan yang paling sesuai dengan jawaban – hari, bulan, atau tahun. Jika kurang dari 24 jam, pilih hari dan masukkan “0”. Jika jawabannya lebih dari 30 hari, minta responden untuk menyatakannya dalam bulan atau tahun. Jika jawabannya lebih dari 11 bulan, minta responden untuk menyatakannya dalam tahun. Jawaban yang sah harus lebih kecil dari usia saat meninggal anak tersebut. Jika responden tidak dapat mengingat dengan tepat lama sakitnya, berikan petunjuk dan catat sesuai dengan yang relevan secara medis:</span>
<span style="color:blue">● jika orang yang meninggal sakit kurang dari 3 minggu - pewawancara memasukkan 14 hari;</span>
<span style="color:blue">● jika orang yang meninggal sakit lebih dari 3 minggu - pewawancara memasukkan 1 bulan.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the unit most appropriate to the answer – days, months, or years. If less than 24 hours, select days and enter “0”. If the answer is more than 30 days, ask the respondent to state it in months or years. If the answer is more than 11 months, ask the respondent to state it in years. A valid answer must be smaller than the child's age at death. If the respondent cannot recall the exact duration of illness, prompt and record according to what is medically relevant:</span>
<span style="color:blue">● if the deceased person was sick for less than 3 weeks - interviewer enters 14 days;</span>
<span style="color:blue">● if the deceased person was sick for more than 3 weeks - interviewer enters 1 month.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">Pilih satuan yang paling sesuai dengan jawaban – hari, bulan, atau tahun. Jika kurang dari 24 jam, pilih hari dan masukkan “0”. Jika jawabannya lebih dari 30 hari, minta responden untuk menyatakannya dalam bulan atau tahun. Jika jawabannya lebih dari 11 bulan, minta responden untuk menyatakannya dalam tahun. Jawaban yang sah harus lebih kecil dari usia saat meninggal anak tersebut. Jika responden tidak dapat mengingat dengan tepat lama sakitnya, berikan petunjuk dan catat sesuai dengan yang relevan secara medis:</span>
<span style="color:blue">● jika orang yang meninggal sakit kurang dari 3 minggu - pewawancara memasukkan 14 hari;</span>
<span style="color:blue">● jika orang yang meninggal sakit setidaknya 3 minggu - pewawancara memasukkan 1 bulan.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the unit that best fits the answer – days, months, or years. If less than 24 hours, select days and enter “0”. If the answer is more than 30 days, ask the respondent to state it in months or years. If the answer is more than 11 months, ask the respondent to state it in years. A valid answer must be smaller than the child's age at death. If the respondent cannot remember the exact duration of the illness, give prompts and record according to what is medically relevant:</span>
<span style="color:blue">● if the deceased person was sick for less than 3 weeks - interviewer enters 14 days;</span>
<span style="color:blue">● if the deceased person was sick for at least 3 weeks - interviewer enters 1 month.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'kurang dari 3 minggu'` (<3 weeks) vs `'lebih dari tiga/3 minggu'` (>3 weeks), leaving exact 3 weeks excluded; change upper branch to `'setidaknya 3 minggu'` (>=3 weeks). (BT note: Note boundary gap: < 3 weeks vs > 3 weeks (omits exact 3 weeks / 'setidaknya 3 minggu').)

### M324. `question / id10120_unit / hint`
- **Item:** `question / id10120_unit / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was s(h)e ill for less than 3 weeks (interviewer enter 14 days); or more that three weeks (interviewer to enter 1 month) before death?`
- **Previous Text:** `Jika responden tidak dapat menjawab, berikan petunjuk: Apakah dia sakit selama kurang dari 3 minggu (pewawancara masukkan 14 hari); atau lebih dari tiga minggu (pewawancara masukkan 1 bulan) sebelum kematian?`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, give a prompt: Was he/she sick for less than 3 weeks (interviewer enters 14 days); or more than three weeks (interviewer enters 1 month) before death?`
- **Corrected Text:** `Jika responden tidak dapat menjawab, tanyakan: Apakah dia sakit selama kurang dari 3 minggu (pewawancara masukkan 14 hari); atau setidaknya 3 minggu (pewawancara masukkan 1 bulan) sebelum kematian?`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask: Was he/she sick for less than 3 weeks (interviewer enters 14 days); or at least 3 weeks (interviewer enters 1 month) before death?`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'kurang dari 3 minggu'` (<3 weeks) vs `'lebih dari tiga/3 minggu'` (>3 weeks), leaving exact 3 weeks excluded; change upper branch to `'setidaknya 3 minggu'` (>=3 weeks). (BT note: Literally 'kurang dari 3 minggu' (<3 weeks) vs 'lebih dari tiga minggu' (>3 weeks), omitting exact 3 weeks.)

### M325. `question / interview_outcome / hint`
- **Item:** `question / interview_outcome / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Set on submit: Refused when consent was not given, Completed when every required question is answered. Otherwise choose Partially completed or Respondent unavailable.`
- **Previous Text:** `Tetapkan saat mengirimkan: Ditolak jika persetujuan tidak diberikan, Selesai jika setiap pertanyaan wajib telah dijawab. Jika tidak, pilih Selesai sebagian atau Responden tidak tersedia.`
- **Blind Back-Translation (Before):** `Set when submitting: Refused if consent was not given, Completed if every mandatory question has been answered. Otherwise, select Partially completed or Respondent unavailable.`
- **Corrected Text:** `Diatur otomatis saat pengiriman: "Menolak" jika persetujuan tidak diberikan, "Selesai" jika setiap pertanyaan wajib telah dijawab. Jika tidak, pilih "Selesai sebagian" atau "Responden tidak ada".`
- **Verified Back-Translation (After):** `Automatically set upon submission: "Refused" if consent is not given, "Completed" if every mandatory question has been answered. Otherwise, select "Partially completed" or "Respondent absent".`
- **Clinical / Verbal Autopsy Rationale:** Triple defect: (1) turns passive `'Set on submit:'` into imperative `'Tetapkan saat mengirimkan:'` instead of auto-set `'Diatur otomatis saat pengiriman:'`; (2) quotes `'Ditolak'` instead of `INTERVIEW_OUTCOME/refused` (`'Menolak'`); (3) quotes `'Responden tidak tersedia'` instead of `INTERVIEW_OUTCOME/respondent_unavailable` (`'Responden tidak ada'`). (BT note: Imperative 'Tetapkan' (Set) instead of passive/auto-set; localized outcome option names.)

### M326. `question / language / guidance_hint`
- **Item:** `question / language / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Select the language used for the interview. The options of answers for this field are programmable at the project level. For instructions on how to modify the answer options for the questions, please refer to the ODK for VA: A quick guide. For changing the answers, in the choice worksheet of the ODK VA instrument at lines 3-5 it is possible to replace the values in the label column (currently English, Language 2, Language 3) with the languages used in the VA settings. If less than 3 languages are used, is it possible to remove one or more rows, or if more than 3 are used, is it possible to add one or more rows with the other languages (e.g language 4 Language 4).</span>`
- **Previous Text:** `<span style="color:blue">Pilih bahasa yang digunakan untuk wawancara. Pilihan jawaban untuk bagian ini dapat diprogram pada tingkat proyek. Untuk petunjuk mengenai cara mengubah pilihan jawaban pertanyaan, silakan lihat ODK for VA: A quick guide. Untuk mengubah jawaban, pada lembar kerja pilihan (choice worksheet) instrumen ODK VA pada baris 3-5 dapat diganti nilai pada kolom label (saat ini English, Language 2, Language 3) dengan bahasa yang digunakan dalam pengaturan VA. Jika bahasa yang digunakan kurang dari 3, dapat menghapus satu baris atau lebih, atau jika lebih dari 3 bahasa digunakan, dapat menambahkan satu baris atau lebih dengan bahasa lainnya (mis. language 4 Language 4).</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Select the language used for the interview. Answer options for this field can be programmed at the project level. For instructions on how to change question answer options, please see ODK for VA: A quick guide. To change answers, in the choice worksheet (lembar kerja pilihan) of the ODK VA instrument on rows 3-5, the values in the label column (currently English, Language 2, Language 3) can be replaced with the languages used in the VA setting. If fewer than 3 languages are used, one or more rows can be deleted, or if more than 3 languages are used, one or more rows with other languages can be added (e.g. language 4 Language 4).</span>`
- **Corrected Text:** `<span style="color:blue">Pilih bahasa yang digunakan untuk wawancara. Pilihan jawaban untuk bagian ini dapat diprogram pada tingkat proyek. Untuk petunjuk mengenai cara mengubah pilihan jawaban pertanyaan, silakan lihat ODK for VA: A quick guide (Panduan Singkat ODK untuk VA). Untuk mengubah jawaban, pada lembar kerja pilihan instrumen ODK VA pada baris 3-5 dapat diganti nilai pada kolom label (saat ini Bahasa Inggris, Bahasa 2, Bahasa 3) dengan bahasa yang digunakan dalam pengaturan VA. Jika bahasa yang digunakan kurang dari 3, dapat menghapus satu baris atau lebih, atau jika lebih dari 3 bahasa digunakan, dapat menambahkan satu baris atau lebih dengan bahasa lainnya (mis. bahasa 4 Bahasa 4).</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Select the language used for the interview. Answer choices for this section can be programmed at the project level. For instructions on how to change the question answer choices, please see ODK for VA: A quick guide (Quick Guide to ODK for VA). To change answers, on the choices worksheet of the ODK VA instrument in rows 3-5 the values in the label column (currently English, Language 2, Language 3) can be replaced with the languages used in the VA setting. If fewer than 3 languages are used, one or more rows can be deleted, or if more than 3 languages are used, one or more rows can be added with other languages (e.g., language 4 Language 4).</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains untranslated English strings `'(choice worksheet)'`, `'English, Language 2, Language 3'`, `'language 4 Language 4'`.

### M327. `question / note_s_s / label`
- **Item:** `question / note_s_s / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Explain to the respondent that the following section contains a series of questions on whether diagnosis from a health professional was obtained for a number of illnesses. Clarify that the aim of this series is on medical diagnosis of specific illnesses, and not on signs and symptoms or the perceived cause of death by the respondent.`
- **Previous Text:** `Jelaskan kepada responden bahwa bagian berikut berisi rangkaian pertanyaan mengenai apakah diagnosis dari tenaga kesehatan telah diperoleh untuk sejumlah penyakit. Jelaskan bahwa tujuan dari rangkaian pertanyaan ini adalah untuk mengetahui diagnosis medis atas penyakit-penyakit tertentu, dan bukan mengenai tanda dan gejala atau perkiraan penyebab kematian menurut responden.`
- **Blind Back-Translation (Before):** `Explain to the respondent that the following section contains a series of questions regarding whether a diagnosis from a health worker had been obtained for a number of illnesses. Explain that the purpose of this series of questions is to find out medical diagnoses of specific illnesses, and not about signs and symptoms or the estimated cause of death according to the respondent.`
- **Corrected Text:** `Jelaskan kepada responden bahwa bagian berikut berisi rangkaian pertanyaan mengenai apakah diagnosis dari tenaga kesehatan telah diperoleh untuk orang yang meninggal terkait sejumlah penyakit. Jelaskan bahwa tujuan dari rangkaian pertanyaan ini adalah untuk mengetahui diagnosis medis atas penyakit-penyakit tertentu, dan bukan mengenai tanda dan gejala atau perkiraan penyebab kematian menurut responden.`
- **Verified Back-Translation (After):** `Explain to the respondent that the following section contains a series of questions regarding whether a diagnosis from a health worker was obtained for the deceased person regarding a number of diseases. Explain that the purpose of this series of questions is to find out the medical diagnosis of specific diseases, and not about signs and symptoms or the respondent's assumed cause of death.`
- **Clinical / Verbal Autopsy Rationale:** Omits explicit deceased referent (`'orang yang meninggal'` / `'almarhum/almarhumah'`): asks impersonally without specifying who was diagnosed. (BT note: Omits explicit deceased referent ('for the deceased').)

### M328. `question / noteend / guidance_hint`
- **Item:** `question / noteend / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Record any additional details about the interviewer here.`
- **Previous Text:** `Catat rincian tambahan apa pun mengenai pewawancara di sini.`
- **Blind Back-Translation (Before):** `Record any additional details REGARDING/ABOUT the interviewer [mengenai pewawancara] here.`
- **Corrected Text:** `Catat rincian atau pengamatan tambahan apa pun dari pewawancara mengenai wawancara ini di sini.`
- **Verified Back-Translation (After):** `Record any additional details or observations from the interviewer regarding this interview here.`
- **Clinical / Verbal Autopsy Rationale:** Role/referent mistranslation (from WHO source `'about the interviewer'`): `'Catat rincian tambahan apa pun mengenai pewawancara di sini.'` instructs recording details ABOUT the interviewer instead of additional observations/notes BY the interviewer about the interview (`'Catat rincian atau pengamatan tambahan apa pun dari pewawancara mengenai wawancara ini di sini.'`). (BT note: CRITICAL PERSON/ROLE MISTRANSLATION: 'Catat rincian tambahan apa pun mengenai pewawancara di sini' literally means 'Record any additional details ABOUT/REGARDING the interviewer here' instead of 'additional observations/comments BY the interviewer (about the interview)'!)

### M329. `question / noteon / guidance_hint`
- **Item:** `question / noteon / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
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
<span style="color:blue"> Minta responden untuk menceritakan peristiwa-peristiwa yang menyebabkan kematian. Anda akan membacakan “Terima kasih atas keterangan Anda. Sekarang, dapatkah Anda menceritakan dengan kata-kata Anda sendiri mengenai peristiwa-peristiwa yang menyebabkan kematian tersebut?” Selama jawaban diberikan, catat rincian tertulis tentang apa yang disampaikan atau rekam suara jawaban jika opsinya tersedia. Pastikan untuk mencatat hal-hal penting seperti tanda dan gejala, waktu mencari perawatan/pengobatan, serta hal apa pun yang perlu diperjelas. Jika menggunakan sistem pengumpulan data elektronik (misalnya ODK), masukkan catatan tersebut ke dalam sistem elektronik setelah menyelesaikan wawancara. Setelah responden selesai memberikan jawaban awal, tanyakan informasi tambahan sesuai kebutuhan:</span>
<span style="color:blue"> ● Pengenalan gejala (kapan gejala pertama kali dikenali, gejala lain apa yang dialami orang yang meninggal, kapan responden/keluarga menyadari bahwa keadaannya parah, siapa yang pertama kali mengenali gejala awal dan gejala yang paling parah);</span>
<span style="color:blue"> ● Waktu kejadian (berapa lama waktu dari gejala pertama hingga menyadari bahwa keadaannya parah); </span>
<span style="color:blue"> ● Tindakan yang diambil di rumah dan di luar rumah (berapa lama setelah gejala pertama dan gejala parah tindakan diambil, tindakan apa saja, apakah ada pengobatan yang diberikan, pengobatan apa, siapa yang membuat keputusan untuk mencari atau tidak mencari perawatan/pengobatan, alasan atas tindakan ini, jika perawatan di luar rumah tidak dicari – mengapa?)</span>
<span style="color:blue"> ● Transportasi (waktu yang dihabiskan sejak membuat keputusan untuk mencari perawatan di luar rumah hingga mendapatkan transportasi, jenis transportasi yang digunakan untuk mencapai fasilitas perawatan pertama dan rujukan (dikirim ke rumah sakit lain) yang mungkin ada, waktu yang dihabiskan selama perjalanan, keterlambatan apa pun yang mungkin terjadi sebelum mencapai perawatan). </span>
<span style="color:blue"> ● Perilaku tenaga/fasilitas kesehatan (saran yang diberikan, pengobatan yang diberikan, berapa lama waktu yang dibutuhkan untuk menerima perawatan setelah sampai di layanan kesehatan, riwayat rujukan (dikirim ke rumah sakit lain) yang lengkap, waktu rujukan, waktu yang dihabiskan dalam perjalanan ke dan antarfasilitas, alasan tidak pergi atau menunda rujukan, pengalaman selama rujukan).</span>
<span style="color:blue"> Saat berupaya mengidentifikasi dugaan kematian akibat COVID-19, cerita (narasi) terbuka dapat sangat berguna untuk mengungkap rincian penting dan informasi yang tidak tercakup dalam bagian pertanyaan tertutup pada kuesioner VA. Untuk panduan tentang pertanyaan berguna yang dapat digunakan untuk menggali informasi relevan mengenai COVID-19 dari responden, lihat manual panduan PCVA (yang akan disediakan di situs web standar WHO VA). Daftar periksa di bawah ini memberikan daftar hal-hal tambahan yang dapat dimasukkan ke dalam cerita (narasi) terbuka jika teridentifikasi dalam wawancara. Anda dipersilakan mencatat hal-hal tambahan lainnya meskipun tidak tercantum dalam daftar periksa. </span>
<span style="color:blue"> DAFTAR PERIKSA HAL-HAL TAMBAHAN UNTUK DICATAT DALAM RUANG CERITA (NARASI) TERBUKA</span>
<span style="color:blue"> ● Jika terdapat pernyataan resmi kepolisian atau medikolegal mengenai penyebab kematian – yang diberikan oleh pihak berwenang setempat (biasanya untuk kecelakaan atau cedera (luka)). Informasi tambahan tentang cedera (luka) Jika keluarga melaporkan adanya cedera (luka), catat rincian dari cedera (luka) tersebut (jenis, cara kejadian, lokasi kejadian, dan bagian tubuh yang terkena cedera (luka));</span>
<span style="color:blue"> ● Jika hal tersebut melukai diri sendiri meskipun Anda tidak menanyakannya;</span>
<span style="color:blue"> ● jika terjadi kecelakaan transportasi selain di jalan raya, misalnya cedera (luka) fatal akibat kereta api / perahu / pesawat terbang; </span>
<span style="color:blue"> ● Jika terjatuh, catat bagian tubuh yang mengalami cedera (luka); </span>
<span style="color:blue"> ● Jika terjadi keracunan akibat pestisida, minyak tanah, atau bahan kimia lainnya, catat jenis racunnya;</span>
<span style="color:blue"> ● Jika tenggelam, catat lokasi terjadinya peristiwa tenggelam – sungai / danau / laut / kolam renang, dll.;</span>
<span style="color:blue"> ● Jika mengalami cedera (luka) akibat luka bakar / kebakaran, catat semua bagian tubuh yang terkena luka bakar dan bagaimana luka bakar tersebut terjadi;</span>
<span style="color:blue"> ● Jika mengalami cedera (luka) akibat bencana alam, catat jenis bencana alamnya (tersambar petir, banjir, gempa bumi, dll.). </span>
<span style="color:blue"> Temuan tambahan pada orang yang meninggal</span>
<span style="color:blue"> ● Jika orang yang meninggal memiliki kelainan bawaan saat kelahiran, jelaskan bagian tubuhnya dan seperti apa bentuknya, dan/atau jika orang yang meninggal memiliki kelamin ganda/ambigu (interseks). </span>
<span style="color:blue"> ● Jika Anda mencatat berat badan kelahiran yang diberitahukan kepada Anda dan hal itu dilaporkan sendiri (tidak diverifikasi dari catatan medis), maka catat di sini bahwa berat badan kelahiran dilaporkan oleh responden. </span>
<span style="color:blue"> ● Jika orang yang meninggal tampak sehat dan meninggal mendadak (tidak terduga dalam waktu 24 jam setelah berada dalam kondisi kesehatan biasa) dan ada rincian lain tentang kematian tersebut, catatlah (misalnya terjadi saat tidur). Dalam beberapa kasus, hal ini mungkin merupakan informasi utama yang diberikan oleh responden. </span>
<span style="color:blue"> ● Jika orang yang meninggal baru-baru ini melakukan kunjungan kesehatan, catat rincian apa pun mengenai diagnosis, tes laboratorium, dan pengobatan dll. di bagian cerita (narasi) terbuka pada kuesioner.</span>
<span style="color:blue"> ● Jika ada informasi tambahan mengenai layanan kesehatan atau pendapat medis yang diberikan terkait penyebab kematian bagi orang yang meninggal yang mungkin sempat mendapatkan perawatan medis sebelum kematiannya, catat di sini. </span>
<span style="color:blue"> ● Jika orang yang meninggal menerima atau membutuhkan pengobatan atau makanan yang dimasukkan melalui hidung, tanyakan berapa lama pemberian makanan melalui selang diberikan dan apakah selang masih terpasang sebelum kematian, lalu catat informasi yang relevan di sini. </span>
<span style="color:blue"> ● Jika pada orang yang meninggal terdapat benjolan di leher, jika ada keterangan mengenai penyebab medis benjolan tersebut dan orang yang meninggal menerima pengobatan, catat informasi yang relevan di sini. </span>
<span style="color:blue"> ● Jika orang yang meninggal pernah menjalani operasi, tanyakan kepada responden apakah ia mengetahui kondisi medisnya (misalnya kanker, luka (borok) perut, penyakit jantung, dll.) yang menjadi alasan dilakukannya operasi; catat rincian yang relevan di sini.</span>
<span style="color:blue"> Informasi ibu dan persalinan (melahirkan)</span>
<span style="color:blue"> ● Untuk bayi lahir mati dan kematian bayi baru lahir, catat semua rincian tentang kehamilan, nyeri persalinan, dan persalinan (melahirkan). </span>
<span style="color:blue"> ● Jika air ketuban pecah untuk persalinan (melahirkan), dan air ketubannya tidak normal, catat penjelasannya di sini. </span>
<span style="color:blue"> ● Jika ibu meninggal dan Anda memperoleh informasi tambahan, catat apa yang Anda ketahui tentang kematian ibu tersebut (misalnya waktu kematian yang berhubungan dengan persalinan (melahirkan), gejala, dll.).</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue"> Ask the respondent to narrate the events that led to the death. You will read out “Thank you for your information. Now, could you tell me in your own words about the events that led to the death?” While the answer is given, take detailed written notes of what is conveyed or audio-record the answer if the option is available. Make sure to note key points such as signs and symptoms, timing of seeking care/treatment, and anything needing clarification. If using an electronic data collection system (for example ODK), enter those notes into the electronic system after completing the interview. After the respondent finishes giving the initial answer, ask for additional information as needed:</span>
<span style="color:blue"> ● Symptom recognition (when symptoms were first recognized, what other symptoms the deceased person experienced, when the respondent/family realized that the condition was serious, who first recognized the initial symptoms and the most severe symptoms);</span>
<span style="color:blue"> ● Timing (how much time elapsed from the first symptom until realizing that the condition was serious); </span>
<span style="color:blue"> ● Actions taken at home and outside the home (how long after the first symptom and severe symptom action was taken, what actions, whether any treatment was given, what treatment, who made the decision to seek or not seek care/treatment, reason for this action, if care outside the home was not sought – why?)</span>
<span style="color:blue"> ● Transport (time spent from making the decision to seek care outside the home until obtaining transport, mode of transport used to reach the first care facility and any referral (sent to another hospital) that there may have been, time spent during travel, any delays that may have occurred before reaching care). </span>
<span style="color:blue"> ● Behavior/actions of healthcare workers/facilities (advice given, treatment given, how long it took to receive care after arriving at the health service, full referral (sent to another hospital) history, time of referral, time spent traveling to and between facilities, reasons for not going or delaying referral, experience during referral).</span>
<span style="color:blue"> When attempting to identify suspected deaths due to COVID-19, the open story (narrative) can be very useful to uncover important details and information not covered in the closed-ended questions section of the VA questionnaire. For guidance on useful questions that can be used to probe relevant information regarding COVID-19 from respondents, see the PCVA guidance manual (which will be provided on the WHO VA standards website). The checklist below provides a list of additional items that can be included in the open story (narrative) if identified in the interview. You are welcome to record other additional items even if not listed in the checklist. </span>
<span style="color:blue"> CHECKLIST OF ADDITIONAL ITEMS TO RECORD IN THE OPEN STORY (NARRATIVE) SPACE</span>
<span style="color:blue"> ● If there is an official police or medicolegal statement regarding the cause of death – given by local authorities (usually for accidents or injuries (wounds)). Additional information on injuries (wounds) If the family reports an injury (wound), record details of that injury (wound) (type, manner of occurrence, location of incident, and injured body parts);</span>
<span style="color:blue"> ● If it was self-inflicted even though you did not ask about it;</span>
<span style="color:blue"> ● if a transport accident occurred other than on a roadway, for example fatal injury (wound) due to train / boat / airplane; </span>
<span style="color:blue"> ● If a fall occurred, record the body parts that sustained injury (wound); </span>
<span style="color:blue"> ● If poisoning occurred due to pesticides, kerosene, or other chemicals, record the type of poison;</span>
<span style="color:blue"> ● If drowning occurred, record the location where the drowning incident took place – river / lake / sea / swimming pool, etc.;</span>
<span style="color:blue"> ● If injured due to burns / fire, record all body parts affected by burns and how those burns occurred;</span>
<span style="color:blue"> ● If injured due to a natural disaster, record the type of natural disaster (struck by lightning, flood, earthquake, etc.). </span>
<span style="color:blue"> Additional findings in the deceased person</span>
<span style="color:blue"> ● If the deceased person had congenital abnormalities at birth, describe the body parts and what they looked like, and/or if the deceased person had dual/ambiguous genitalia (intersex). </span>
<span style="color:blue"> ● If you recorded a birth weight told to you and it was self-reported (not verified from medical records), then note here that the birth weight was reported by the respondent. </span>
<span style="color:blue"> ● If the deceased person appeared healthy and died suddenly (unexpectedly within 24 hours after being in normal health) and there are other details about the death, record them (for example occurred during sleep). In some cases, this may be the primary information provided by the respondent. </span>
<span style="color:blue"> ● If the deceased person recently had a health visit, record any details regarding diagnosis, laboratory tests, and treatment etc. in the open story (narrative) section of the questionnaire.</span>
<span style="color:blue"> ● If there is additional information regarding health services or medical opinions given regarding the cause of death for a deceased person who may have received medical care prior to death, record here. </span>
<span style="color:blue"> ● If the deceased person received or needed treatment or feeding inserted through the nose, ask how long tube feeding was given and whether the tube was still in place before death, then record the relevant information here. </span>
<span style="color:blue"> ● If there was a lump on the neck (leher = external neck) in the deceased person, if there is information regarding the medical cause of that lump and the deceased person received treatment, record the relevant information here. </span>
<span style="color:blue"> ● If the deceased person ever underwent surgery, ask the respondent whether they know the medical condition (for example cancer, stomach ulcer, heart disease, etc.) that was the reason for performing surgery; record the relevant details here.</span>
<span style="color:blue"> Maternal and delivery (childbirth) information</span>
<span style="color:blue"> ● For stillborn infants and newborn infant deaths, record all details about pregnancy, labor pains, and delivery (childbirth). </span>
<span style="color:blue"> ● If the amniotic waters broke for delivery (childbirth), and the amniotic water was abnormal, record the explanation here. </span>
<span style="color:blue"> ● If the mother died and you obtained additional information, record what you learned about that mother's death (for example timing of death in relation to delivery (childbirth), symptoms, etc.).</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue"> Minta responden untuk menceritakan peristiwa-peristiwa yang menyebabkan kematian. Anda akan membacakan “Terima kasih atas keterangan Anda. Sekarang, dapatkah Anda menceritakan dengan kata-kata Anda sendiri mengenai peristiwa-peristiwa yang menyebabkan kematian tersebut?” Selama jawaban diberikan, catat rincian tertulis tentang apa yang disampaikan atau rekam suara jawaban jika opsinya tersedia. Pastikan untuk mencatat hal-hal penting seperti tanda dan gejala, waktu mencari perawatan/pengobatan, serta hal apa pun yang perlu diperjelas. Jika menggunakan sistem pengumpulan data elektronik (misalnya ODK), masukkan catatan tersebut ke dalam sistem elektronik setelah menyelesaikan wawancara. Setelah responden selesai memberikan jawaban awal, tanyakan informasi tambahan sesuai kebutuhan:</span>
<span style="color:blue"> ● Pengenalan gejala (kapan gejala pertama kali dikenali, gejala lain apa yang dialami orang yang meninggal, kapan responden/keluarga menyadari bahwa keadaannya parah, siapa yang pertama kali mengenali gejala awal dan gejala yang paling parah);</span>
<span style="color:blue"> ● Waktu kejadian (berapa lama waktu dari gejala pertama hingga menyadari bahwa keadaannya parah); </span>
<span style="color:blue"> ● Tindakan yang diambil di rumah dan di luar rumah (berapa lama setelah gejala pertama dan gejala parah tindakan diambil, tindakan apa saja, apakah ada pengobatan yang diberikan, pengobatan apa, siapa yang membuat keputusan untuk mencari atau tidak mencari perawatan/pengobatan, alasan atas tindakan ini, jika perawatan di luar rumah tidak dicari – mengapa?)</span>
<span style="color:blue"> ● Transportasi (waktu yang dihabiskan sejak membuat keputusan untuk mencari perawatan di luar rumah hingga mendapatkan transportasi, jenis transportasi yang digunakan untuk mencapai fasilitas perawatan pertama dan rujukan (dikirim ke rumah sakit lain) yang mungkin ada, waktu yang dihabiskan selama perjalanan, keterlambatan apa pun yang mungkin terjadi sebelum mencapai perawatan). </span>
<span style="color:blue"> ● Perilaku tenaga/fasilitas kesehatan (saran yang diberikan, pengobatan yang diberikan, berapa lama waktu yang dibutuhkan untuk menerima perawatan setelah sampai di layanan kesehatan, riwayat rujukan (dikirim ke rumah sakit lain) yang lengkap, waktu rujukan, waktu yang dihabiskan dalam perjalanan ke dan antarfasilitas, alasan tidak pergi atau menunda rujukan, pengalaman selama rujukan).</span>
<span style="color:blue"> Saat berupaya mengidentifikasi dugaan kematian akibat COVID-19, cerita (narasi) terbuka dapat sangat berguna untuk mengungkap rincian penting dan informasi yang tidak tercakup dalam bagian pertanyaan tertutup pada kuesioner VA. Untuk panduan tentang pertanyaan berguna yang dapat digunakan untuk menggali informasi relevan mengenai COVID-19 dari responden, lihat manual panduan PCVA (yang akan disediakan di situs web standar WHO VA). Daftar periksa di bawah ini memberikan daftar hal-hal tambahan yang dapat dimasukkan ke dalam cerita (narasi) terbuka jika teridentifikasi dalam wawancara. Anda dipersilakan mencatat hal-hal tambahan lainnya meskipun tidak tercantum dalam daftar periksa. </span>
<span style="color:blue"> DAFTAR PERIKSA HAL-HAL TAMBAHAN UNTUK DICATAT DALAM RUANG CERITA (NARASI) TERBUKA</span>
<span style="color:blue"> ● Jika terdapat pernyataan resmi kepolisian atau medikolegal mengenai penyebab kematian – yang diberikan oleh pihak berwenang setempat (biasanya untuk kecelakaan atau cedera (luka)). Informasi tambahan tentang cedera (luka) Jika keluarga melaporkan adanya cedera (luka), catat rincian dari cedera (luka) tersebut (jenis, cara kejadian, lokasi kejadian, dan bagian tubuh yang terkena cedera (luka));</span>
<span style="color:blue"> ● Jika hal tersebut melukai diri sendiri meskipun Anda tidak menanyakannya;</span>
<span style="color:blue"> ● jika terjadi kecelakaan transportasi selain di jalan raya, misalnya cedera (luka) fatal akibat kereta api / perahu / pesawat terbang; </span>
<span style="color:blue"> ● Jika terjatuh, catat bagian tubuh yang mengalami cedera (luka); </span>
<span style="color:blue"> ● Jika terjadi keracunan akibat pestisida, minyak tanah, atau bahan kimia lainnya, catat jenis racunnya;</span>
<span style="color:blue"> ● Jika tenggelam, catat lokasi terjadinya peristiwa tenggelam – sungai / danau / laut / kolam renang, dll.;</span>
<span style="color:blue"> ● Jika mengalami cedera (luka) akibat luka bakar / kebakaran, catat semua bagian tubuh yang terkena luka bakar dan bagaimana luka bakar tersebut terjadi;</span>
<span style="color:blue"> ● Jika mengalami cedera (luka) akibat bencana alam, catat jenis bencana alamnya (tersambar petir, banjir, gempa bumi, dll.). </span>
<span style="color:blue"> Temuan tambahan pada orang yang meninggal</span>
<span style="color:blue"> ● Jika orang yang meninggal memiliki kelainan bawaan saat kelahiran, jelaskan bagian tubuhnya dan seperti apa bentuknya, dan/atau jika orang yang meninggal memiliki kelamin ganda/ambigu (interseks). </span>
<span style="color:blue"> ● Jika Anda mencatat berat badan kelahiran yang diberitahukan kepada Anda dan hal itu dilaporkan sendiri (tidak diverifikasi dari catatan medis), maka catat di sini bahwa berat badan kelahiran dilaporkan oleh responden. </span>
<span style="color:blue"> ● Jika orang yang meninggal tampak sehat dan meninggal mendadak (tidak terduga dalam waktu 24 jam setelah berada dalam kondisi kesehatan biasa) dan ada rincian lain tentang kematian tersebut, catatlah (misalnya terjadi saat tidur). Dalam beberapa kasus, hal ini mungkin merupakan informasi utama yang diberikan oleh responden. </span>
<span style="color:blue"> ● Jika orang yang meninggal baru-baru ini melakukan kunjungan kesehatan, catat rincian apa pun mengenai diagnosis, tes laboratorium, dan pengobatan dll. di bagian cerita (narasi) terbuka pada kuesioner.</span>
<span style="color:blue"> ● Jika ada informasi tambahan mengenai layanan kesehatan atau pendapat medis yang diberikan terkait penyebab kematian bagi orang yang meninggal yang mungkin sempat mendapatkan perawatan medis sebelum kematiannya, catat di sini. </span>
<span style="color:blue"> ● Jika orang yang meninggal menerima atau membutuhkan pengobatan atau makanan yang dimasukkan melalui hidung, tanyakan berapa lama pemberian makanan melalui selang diberikan dan apakah selang masih terpasang sebelum kematian, lalu catat informasi yang relevan di sini. </span>
<span style="color:blue"> ● Jika pada orang yang meninggal terdapat benjolan di leher, jika ada keterangan mengenai penyebab medis benjolan tersebut dan orang yang meninggal menerima pengobatan, catat informasi yang relevan di sini. </span>
<span style="color:blue"> ● Jika orang yang meninggal pernah menjalani operasi, tanyakan kepada responden apakah ia mengetahui kondisi medisnya (misalnya kanker, luka (borok) perut, penyakit jantung, dll.) yang menjadi alasan dilakukannya operasi; catat rincian yang relevan di sini.</span>
<span style="color:blue"> Informasi ibu dan persalinan (melahirkan)</span>
<span style="color:blue"> ● Untuk bayi lahir mati dan kematian bayi baru lahir, catat semua rincian tentang kehamilan, proses persalinan, dan persalinan (melahirkan). </span>
<span style="color:blue"> ● Jika air ketuban pecah untuk persalinan (melahirkan), dan air ketubannya tidak normal, catat penjelasannya di sini. </span>
<span style="color:blue"> ● Jika ibu meninggal dan Anda memperoleh informasi tambahan, catat apa yang Anda ketahui tentang kematian ibu tersebut (misalnya waktu kematian yang berhubungan dengan persalinan (melahirkan), gejala, dll.).</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue"> Ask the respondent to narrate the events leading to death. You will read out “Thank you for your information. Now, can you tell in your own words about the events that led to the death?” While the answer is being given, record written details about what is stated or voice-record the answer if the option is available. Be sure to record important things such as signs and symptoms, time of seeking care/treatment, as well as anything that needs clarification. If using an electronic data collection system (e.g., ODK), enter those notes into the electronic system after completing the interview. After the respondent finishes giving the initial answer, ask for additional information as needed:</span>
<span style="color:blue"> ● Symptom recognition (when symptoms were first recognized, what other symptoms the deceased person experienced, when the respondent/family realized that the condition was severe, who first recognized the initial symptoms and the most severe symptoms);</span>
<span style="color:blue"> ● Timing of events (how long it took from the first symptom until realizing that the condition was severe); </span>
<span style="color:blue"> ● Actions taken at home and outside the home (how long after the first symptoms and severe symptoms actions were taken, what actions, whether any treatment was given, what treatment, who made the decision to seek or not seek care/treatment, reasons for this action, if care outside the home was not sought – why?)</span>
<span style="color:blue"> ● Transportation (time spent from making the decision to seek care outside the home until getting transportation, type of transportation used to reach the first care facility and any referral (sent to another hospital) that may have existed, time spent during the trip, any delays that may have occurred before reaching care). </span>
<span style="color:blue"> ● Behavior of health workers/facilities (advice given, treatment given, how long it took to receive care after arriving at health services, complete referral (sent to another hospital) history, referral time, time spent traveling to and between facilities, reasons for not going or delaying referral, experience during referral).</span>
<span style="color:blue"> When attempting to identify suspected deaths due to COVID-19, the open narrative (story) can be very useful to uncover important details and information not covered in the closed-ended question section of the VA questionnaire. For guidance on useful questions that can be used to probe relevant information regarding COVID-19 from the respondent, see the PCVA guidance manual (which will be provided on the standard WHO VA website). The checklist below provides a list of additional items that can be included in the open narrative (story) if identified in the interview. You are welcome to record other additional items even if not listed in the checklist. </span>
<span style="color:blue"> CHECKLIST OF ADDITIONAL ITEMS TO RECORD IN THE OPEN NARRATIVE (STORY) SPACE</span>
<span style="color:blue"> ● If there is an official police or medicolegal statement regarding the cause of death – given by local authorities (usually for accidents or injuries (wounds)). Additional information about injuries (wounds) If the family reports an injury (wound), record details of that injury (wound) (type, manner of occurrence, location of occurrence, and body part affected by the injury (wound));</span>
<span style="color:blue"> ● If it was self-harm even if you did not ask about it;</span>
<span style="color:blue"> ● if a transport accident occurred other than on the road, e.g. fatal injury (wound) due to train / boat / airplane; </span>
<span style="color:blue"> ● If there was a fall, record the body part that suffered injury (wound); </span>
<span style="color:blue"> ● If poisoning occurred due to pesticides, kerosene, or other chemicals, record the type of poison;</span>
<span style="color:blue"> ● If drowning occurred, record the location where the drowning event occurred – river / lake / sea / swimming pool, etc.;</span>
<span style="color:blue"> ● If suffering injury (wound) due to burns / fire, record all body parts affected by burns and how the burns occurred;</span>
<span style="color:blue"> ● If suffering injury (wound) due to natural disaster, record the type of natural disaster (struck by lightning, flood, earthquake, etc.). </span>
<span style="color:blue"> Additional findings in the deceased person</span>
<span style="color:blue"> ● If the deceased person had a congenital abnormality at birth, explain the body part and what it looked like, and/or if the deceased person had ambiguous/dual genitalia (intersex). </span>
<span style="color:blue"> ● If you record a birth weight told to you and it is self-reported (not verified from medical records), then record here that the birth weight was reported by the respondent. </span>
<span style="color:blue"> ● If the deceased person appeared healthy and died suddenly (unexpectedly within 24 hours after being in usual health condition) and there are other details about the death, record them (e.g., occurred during sleep). In some cases, this may be the main information provided by the respondent. </span>
<span style="color:blue"> ● If the deceased person recently made a health visit, record any details regarding diagnosis, laboratory tests, and treatment etc. in the open narrative (story) section of the questionnaire.</span>
<span style="color:blue"> ● If there is additional information regarding health services or medical opinions given regarding the cause of death for a deceased person who may have received medical care before their death, record it here. </span>
<span style="color:blue"> ● If the deceased person received or needed medication or food inserted through the nose, ask how long tube feeding was given and whether the tube was still in place before death, then record relevant information here. </span>
<span style="color:blue"> ● If the deceased person had a lump on the neck, if there is information regarding the medical cause of the lump and the deceased person received treatment, record relevant information here. </span>
<span style="color:blue"> ● If the deceased person ever underwent surgery, ask the respondent whether they know the medical condition (e.g., cancer, stomach ulcer (sore), heart disease, etc.) that was the reason for performing the surgery; record relevant details here.</span>
<span style="color:blue"> Mother and delivery (giving birth) information</span>
<span style="color:blue"> ● For stillbirths and newborn deaths, record all details about pregnancy, the labor process, and delivery (giving birth). </span>
<span style="color:blue"> ● If amniotic fluid broke for delivery (giving birth), and the amniotic fluid was abnormal, record the explanation here. </span>
<span style="color:blue"> ● If the mother died and you obtained additional information, record what you know about the mother's death (e.g., timing of death related to delivery (giving birth), symptoms, etc.).</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Translates `'labour'` (process of childbirth) as `'nyeri persalinan'` ('labor pains'), creating phrases like `'nyeri persalinan yang terhambat'` ('obstructed labor pain') or `'nyeri persalinan atau persalinan'`; use `'proses persalinan'` (or `'persalinan'`) for `'labour'`. (BT note: Uses leher (external neck) cleanly.)

### M330. `question / noteon / label`
- **Item:** `question / noteon / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Record detailed notes of response or audio record the response if the option is available. If needed, probe the respondent for additional details on when the deceased recognized symptoms, abnormalities, care sought, etc. Ask the respondent if any medical records from the time preceding death are available and record any relevant information. Some of the following questions may be repetetive or irrelevant to the respondent but they are very important in the COD assignment process.`
- **Previous Text:** `Catat rincian jawaban atau rekam audio jawaban tersebut jika tersedia. Jika perlu, gali keterangan lebih lanjut dari responden mengenai kapan orang yang meninggal mulai menyadari gejala, kelainan, perawatan yang dicari, dll. Tanyakan kepada responden apakah ada catatan medis dari waktu sebelum kematian dan catat informasi yang relevan. Beberapa pertanyaan berikut mungkin terdengar berulang atau kurang relevan bagi responden, tetapi sangat penting dalam proses penentuan penyebab kematian (COD).`
- **Blind Back-Translation (Before):** `Record the details of the answer or audio-record the answer if available. If necessary, probe further from the respondent regarding when the deceased person first noticed symptoms, abnormalities, care sought, etc. Ask the respondent whether there are medical records from the time before death and note down relevant information. Some of the following questions may sound repetitive or less relevant to the respondent, but are very important in the process of determining the cause of death (COD).`
- **Corrected Text:** `Catat rincian jawaban atau rekam audio jawaban tersebut jika tersedia. Jika perlu, gali keterangan lebih lanjut dari responden mengenai kapan orang yang meninggal mulai menyadari gejala, kelainan, perawatan yang dicari, dll. Tanyakan kepada responden apakah ada catatan medis dari waktu sebelum kematian dan catat informasi yang relevan. Beberapa pertanyaan berikut mungkin terdengar berulang atau kurang relevan bagi responden, tetapi sangat penting dalam proses penentuan penyebab kematian.`
- **Verified Back-Translation (After):** `Record the details of the answer or audio-record the answer if available. If necessary, probe further information from the respondent regarding when the deceased person first noticed symptoms, abnormalities, care sought, etc. Ask the respondent whether there are medical records from the time before death and record relevant information. Some of the following questions may sound repetitive or less relevant to the respondent, but are very important in the process of determining the cause of death.`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English acronym `'(COD)'`; expand to Indonesian (`'penyebab kematian'`). (BT note: Retains English acronym '(COD)'.)

## Part 2: Queued Human/Site Corrections (`source = imported / edited`, 0 items)

No `imported` or `edited` human rows exist for Indonesian (`id`) in `MapInstrumentTranslations` (`0 / 1,633`). All `1,633` rows are `machine`-sourced (`MasInstrumentLocales` remains `draft`, `is_active=False`, `version=0`), and [`id_human_corrections.json`](./id_human_corrections.json) is intentionally `[]` (`apply-corrections` dry-run: `would apply 0, already 0, skipped (changed since) 0, failed 0`).
