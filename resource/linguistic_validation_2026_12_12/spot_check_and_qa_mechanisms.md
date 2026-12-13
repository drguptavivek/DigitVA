# WHO_2022_VA Spot-Check Checklist & Translation Quality Mechanisms

**Based on empirical linguistic validation of Tamil (`ta`), Odia (`or`), Kannada (`kn`), and Bengali (`bn` Stage 1) across `1,633` items (`WHO_2022_VA`) + live 7-locale DB drift audit (`ta`, `or`, `kn`, `bn`, `mr`, `ml`, `gu`).**

Companion side-by-side matrix: [spot_check_matrix_7_locales.md](spot_check_matrix_7_locales.md)

---

## 1. Empirical Defect Profile (`ta` vs `or` vs `kn` Baseline)

| Metric | Tamil (`ta`) | Odia (`or`) | Kannada (`kn`) | 3-Locale Overlap (`ta ∩ or ∩ kn`) |
|---|---:|---:|---:|---:|
| Total items audited | 1,633 | 1,633 | 1,633 | 1,633 (`911` fail `>= 1` locale) |
| Total defects flagged (pre-fix) | **364** (22.3%) | **535** (32.8%) | **601** (36.8%) | **152 fail ALL 3** (`OR ∩ KN`: `304`, `TA ∩ KN`: `238`, `TA ∩ OR`: `199`) |
| Human (`imported`/`edited`) defects | 271 | 369 | 449 | — |
| Machine (`machine`) defects | 93 | 166 | 152 | — |
| Question `label` defects | 156 | 182 | 237 | **46** |
| Question `hint` defects | 61 | 157 | 141 | **52** |
| Question `guidance_hint` defects | 73 | 119 | 92 | **39** |
| Choice `label` defects | 70 | 51 | 117 | **12** |
| Question `constraint_message` defects | 4 | 26 | 14 | **3** |

### Why Errors Cluster Around the Same Terms
1. **Repeated strings translated inconsistently one row at a time:** `36` normalized English strings that appear `>= 3` times account for **`297` of the `1,633` items (18.2%)**. Across untouched locales in dev DB (`MapInstrumentTranslations`), the exact same English prompt/option splits into up to **`12` distinct Tamil variants** (`Refused to answer`), **`9` distinct Bengali/Marathi variants** (`If response was greater than 30 days...`), and **`8` distinct Malayalam variants** (`Enter 0-30 days...`).
2. **Untranslated context-free choice lists & clinical terms:** Translators (both human and NMT) saw isolated tokens like `Widowed`, `Dry`, `Wet`, `Pipe`, `Positive`, `Negative`, `Reimbursement`, or English abbreviations (`TT`, `ART`, `COPD`, `ORS`, `DK/Ref`, `COVID-19`) and picked wrong dictionary senses (`ପ୍ରତିଶୋଧ` = *revenge* for *reimbursement*; `ନଂ` = *No./Number* for *No*; `ಪ್ರತಿವಾದಿ`/`ପ୍ରତିବାଦୀ` = *court defendant* for *respondent*).
3. **Spreadsheet row-paste & broken structural invariants:** Row shifts (`Id10192`/`Id10194`/`Id10195` in `or`, `Id10343` citing `(ഐഡി10342)` in `ml`), dropped `${ageIn*}` placeholders (`ta`, `or`, `bn`), dropped negation flipping clinical/skip logic (`SOCIAL_GROUP/general` in `or` & `gu`, `Id10010a` in `or`, `Id10082` in `or`), cross-script bleed (`bn` `YES_NO_REF/yes` containing Malayalam `ഉയർന്ന`; `or` `Id10384`/`Id10385` containing Arabic `پ` / Burmese `သား`), and Wikipedia `[ସମ୍ପାଦନା]` edit artifacts.

---

## 2. Live 7-Locale Repeated-String Drift Summary

Number of **distinct** translations currently stored per locale for identical English strings in dev DB (`ideal = 1`):

| Occurrences | English String | `ta` | `or` | `kn` | `bn` | `mr` | `ml` | `gu` | Live Defect Examples Observed |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| **39** | `Refused to answer` | **12** | 2 | **5** | 1 | 2 | 1 | 1 | `ta`: 1st-person *I refused* (`மறுத்துவிட்டேன்`); `mr`: packed English + Marathi (`Refused to answer उत्तर देण्यास नकार दिला`) |
| **35** | `Doesn't know` | 2 | 2 | 2 | 2 | **4** | 2 | 1 | `mr`: 4 spelling variants (`माहीत`/`माहित`/`माहिती`) |
| **22** | `Remind the respondent that we are asking for the diagnosis assessed by...` | 1 | 2 | 1 | 1 | 1 | 2 | 1 | `ml`: `"നിങ്ങൾ ആവശ്യപ്പെടുന്നത്"` (*what YOU ask* vs *what WE ask*) |
| **17** | `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.` | 2 | 2 | **6** | 3 | **7** | **8** | 1 | `or`: literal ASCII `\|`; `bn`: mixes Bengali/ASCII digits (`০-৩০` vs `0-30`) |
| **17** | `Enter 1-60 months.` | 2 | 2 | 2 | 1 | **5** | **7** | 1 | `ml`: 7 punctuation/particle variants; `mr`: incomplete `1-60 महिने.` |
| **13** | `Days` | 1 | 2 | 1 | 1 | 2 | 2 | 1 | `mr`: packed English + whitespace `Days ... दिवस` |
| **11** | `If response was greater than 30 days, ask respondent to report time in months` | 1 | 1 | 1 | **9** | **9** | **5** | 1 | `bn`: `9` wording variants across `11` rows |
| **11** | `Months` | 1 | 2 | 1 | 1 | 2 | 2 | 1 | `or`: Wikipedia `ମାସ[ସମ୍ପାଦନା]` |
| **7** | `This question should be asked only if the child was less than 1 year old when it died.` | 1 | **5** | 1 | 1 | 1 | 2 | 1 | `or`: drops `"ବୟସ"` / age `< 1 year` in multiple items |
| **6** | `No` | 1 | **3** | 1 | **2** | 1 | 1 | 1 | `or`: `ନଂ` (*Number/No.*) vs `ନା` |
| **5** | `Yes` | 1 | 1 | 1 | **2** | 1 | 1 | 1 | `bn` `YES_NO_REF/yes` has Malayalam `ഉയർന്ന` (*high*) |
| **6** | `Years` | 1 | 2 | 2 | 1 | **3** | 1 | 1 | `or`/`mr`: singular vs plural drift |

---

## 3. Canonical 79-Key Spot-Check Checklist (15-Minute Locale Audit)

Run this exact **79-item** check (rendered side-by-side across all 7 locales in [spot_check_matrix_7_locales.md](spot_check_matrix_7_locales.md); expanded from 53 to 79 keys with proven `kn` and `bn` Stage 1 traps) on any new or edited locale before advancing past `in_review`:

### A. Core Response Options & Homonym-Prone Choices (`25` keys)
1. `choice|YES_NO/yes|label`, `choice|YES_NO/no|label`, `choice|YES_NO_DK/yes|label`, `choice|YES_NO_DK/no|label`, `choice|YES_NO_REF/yes|label`: Verify pure native *Yes/No* — catches `or` `ନଂ` (*No./Number*) and `bn` Malayalam `ഉയർന്ന`.
2. `choice|YES_NO_DK_REF/dk|label` & `choice|YES_NO_DK_REF/ref|label`: Must be grammatical **3rd-person past** (*"Respondent did not know"*, *"Refused to answer"*), never *"I refused"* (`ta`), truncated participle (`kn`), or packed English (`mr`).
3. `choice|SOCIAL_GROUP/general|label` (*None of these (general)*): Must preserve **"None of these"** negation — both `or` and `gu` flipped this to *"Any of these"*.
4. `choice|select_531/positive|label`, `choice|select_531/negative|label`: Medical test result (**positive / negative result**), not philosophical *optimistic / pessimistic* (`ta`, `or`, `kn`, `bn`, `gu`).
5. `choice|select_58/dry|label`, `choice|select_58/wet|label`: **Season** (`dry season` / `rainy/wet season`), not tactile dry/wet (`ta`, `or`, `kn`, `bn`, `gu` missed season context!).
6. `choice|select_19/widowed|label`: Gender-neutral (*widowed*, covering widow & widower), not female-only *widow* (`ta`, `or`, `kn`, `bn`, `ml`, `gu`).
7. `choice|select_306/pipe|label`: **Smoking pipe** (hookah/chilam/smoking pipe), not water plumbing pipe (`ta`, `or`, `ml`, `kn`, `bn`, `gu`).
8. `choice|sas01/1|label` (*Private Cashless*), `choice|sas01/2|label` (*Private Reimbursement*): Check insurance meaning — `or` translated `sas01/2` as `ପ୍ରତିଶୋଧ` (**revenge**) and `sas01/1` as *reimbursement*.
9. `choice|select_2/undetermined|label` (*Intersex*): Plain respectful biological-variation phrasing — `bn` wrote `অন্তরঙ্গ লিঙ্গ` (*intimate gender*); `mr`/`ml`/`gu` left phonetic `इंटरसेक्स`.
10. `choice|select_511/dehydration|label`, `choice|select_512/preterm_delivery|label`: `kn` turned dehydration into `ದೇಹದೃಢತೆ` (**physical fitness**) and preterm delivery into `ಅಲ್ಪಕಾಲಿಕ ಜರುವು` (**short-term landslide**).
11. `choice|select_100/upper_right|label`, `upper_left`, `lower_right`: Verify BOTH vertical (`upper/lower`) and horizontal (`right/left`) coordinates survive (`kn` dropped Right/Upper/Right).
12. `choice|sas04/1|label` (*Home*), `choice|RESIDENCE_TYPE/urban_slum|label`, `choice|select_500/naturalized_citizen|label`: Catch `kn` `ಮುಖಪುಟ` (*webpage homepage*), `ನಗರ ಬಡಾವಣೆ` (*residential suburb*), `bn` `স্বাভাবিক নাগরিক` (*normal citizen*), and `gu` transliterated `હોમ`.

### B. Units, Durations, Boundaries & Dates (`16` keys)
13. `choice|time_unit/days|label`, `choice|time_unit/months|label`, `choice|time_unit/years|label`, `choice|H_D_DK_REF/hours|label`: Check for Wikipedia tags (`or` `ମାସ[ସମ୍ପାଦନା]`) and consistent plural forms.
14. `question|Id10148_units|hint`: Verify `"< 1 week -> 6 days"`, `"< 2 weeks -> 13 days"` — `or` changed `6` days to `5` days.
15. `question|Id10190_units|hint`, `question|Id10196|hint`, `question|Id10077_b|label`: Verify exact numeric boundaries (`Enter 1-23 hours.` vs `0-23` in `kn`; `<= 7 days` vs `< 7` in `bn`; `= 3` edge in `Id10190_units` in `bn`).
16. `question|Id10262_b|label`, `question|Id10201_unit|label`, `question|Id10202|label`: Check **WH-question preservation** (*For how long*), **unit match** (`months` not `days` on `_b`), and matching `(Id...)` tag (`ml` `Id10262_b` had `(ഐഡി10262 _ എ)`).
17. `question|Id10274_units|guidance_hint`, `question|Id10276|label`: Verify `< 1 year old` neonatal framing (`kn` wrote *"close to 1 year"*, `or` dropped age) and *"convulsions starting > 24h AFTER birth"* (`kn` turned `Id10276` into *lasting > 24h*).
18. `question|Id10023_a|hint`, `question|Id10023_b|hint`: Verify `"enter the date of delivery as the date of death"` — `kn` reversed to `"date of death as date of birth"` / *"morsel date"*.
19. `question|displayAgeNeonate|label` (plus `displayAgeChild`, `displayAgeAdult`, etc.): Verify `${ageInDays}` placeholder preservation (`ta`, `or`, `bn` all dropped it!).

### C. VA Roles, Disease Presets, Birth History & Admin (`10` keys)
20. `question|Id10007b|label`, `question|Id10009|label`, `question|noteend|label`: Check **`respondent`** (*person giving answers*, NOT *court defendant* in `or`/`kn`/`gu`, NOT *questioner* in `bn` `noteend`, and polite register NOT informal `তোমার` in `bn` `Id10007b`).
21. `question|Id10013|label`: Verify concise question `[Did the respondent give consent?]` rather than pasted multi-paragraph English study consent script (`or`, `kn`, `bn`, `ml`).
22. `question|presets|label`, `question|Id10354|label`: Check `HIV-Malaria` (`kn` turned into **`ಟಿಬಿ-ಮಲೇರಿಯಾ` TB-malaria**) and `multiple birth` (`bn` wrote *multiple pregnancy*, `mr` garbled syntax).
23. `question|Id10002|hint`, `question|Id10010|guidance_hint`, `question|Id10077|guidance_hint`, `question|health_service_utilization|guidance_hint`: Verify `VA`, `HIV/AIDS`, `HIGH/LOW`, `DK/Ref`, `project office`, `discharge` are expanded cleanly (`kn` wrote `ಸುಮಾರು 0.1%` *"about 0.1%"* for `LOW`).

### D. Proven `ta` + `or` + `kn` + `bn` Clinical & Anatomical Traps (`23` keys)
24. `question|Id10082|label` (*non-road transport injury*): Verify `"non-"` is preserved (`or` flipped to *road transport injury*; `gu` uses opaque `નોન-રોડ`).
25. `question|Id10093|label` (*Was (s)he strangled?*): Verify **strangled** without presuming *murdered* (`ta`, `or`, `kn`, `ml` added *murder/killed*, biasing accidental strangulation/choking).
26. `question|Id10094|label` (*injured by a blunt force?*): Verify *heavy object without sharp edge/penetrating wound*, NOT *clear force* (`or`), *soft force* (`kn`), *faded force* (`bn`), *death by blow* (`ml`), or untranslated `બ્લન્ટ ફોર્સ` (`gu`).
27. `question|paindur|label`, `question|Id10138|label`: Verify general *chest pain* (NOT narrowed to *heart pain* as in `kn`) and plain narrative for *COPD*.
28. `question|Id10205_unit|hint` (*abdominal mass*), `question|Id10209_units|hint` (*stiff/painful neck*): Catch `bn` transliterated `মাস` (*"month"* for *mass*) and `bn` hallucinated *"along with stomach"* inside neck stiffness.
29. `question|Id10220|hint`, `question|Id10222|label` (*convulsions/fits*): Verify plain word for fits/seizures (`or` *injury*, `kn` *inspections* / *worms*).
30. `question|Id10237|label` (*shingles*): Replace opaque transliteration with local narrative (*painful blistering belt-like rash on one side of body*).
31. `question|Id10248_units|label` (*puffiness of the face*), `question|Id10255|label` (*lumps in neck*), `question|Id10257|label` (*lumps on groin*): Catch `kn` `ಮುಖದಲ್ಲಿ ತಿಕ್ಕುವಿಕೆ` (*face rubbing*), `kn` *chin/cheek* for neck, `or`/`bn` *genitals* for groin, and `ta` *hip* for groin.
32. `question|Id10287|label` (*redness or pus from umbilical cord*): Catch `bn` `পুরি` (**fried bread** for *pus*), `mr` `तारा` (*wire/star* for umbilical cord), and `gu` typo `નાળિ` / raw `પુસ`.
33. `question|Id10384|label`, `question|Id10385|label` (*foul-smelling / colour of amniotic liquor*): Verify amniotic fluid/water in the womb — BOTH **`kn` (`ಮದ್ಯ`)** and **`gu` (`દારૂ`)** translated *liquor* as **alcoholic beverage**!
34. `question|Id10274_units|label` (*Did the baby stop suckling*), `question|Id10343|label` (*vaginal delivery with forceps or vacuum*): Catch maternal breastfeeding inversion (`ta`, `kn`) and contradictory *"normal delivery"* (`or`, `ml`).
35. `question|Id10393|label` (*TT vaccine*), `question|Id10413|label` (*smoke tobacco*), `question|Id10419|label` (*ORS* — keep as native-script `ORS`, never awkward calques), `question|Id10424|label` (*ART*), `question|Id10483|label` (3rd-person deceased + native-script `COVID-19`).

### E. Negation, Row-Alignment & Formatting Guards (`5` keys)
36. `question|Id10010a|constraint_message`, `question|Id10192|label`, `Id10194|label`, `Id10195|label`, `question|Id10384|guidance_hint`: Verify preserved negation, `(Id...)` prefix-key match, zero cross-script bleed (e.g., `kn` 419-char Marathi paste/Hangul/Telugu/Arabic/Bengali, `bn` Malayalam, `or` Arabic/Burmese), and `<span...>` integrity.

---

## 4. Six Mechanisms to Produce & Guarantee Better Translations

### A. Immediate Guardrails (Active in This Swarm for `or` -> `gu`)
1. **Hard Repeated-String Consistency Rule (Canonical TM & Option-Set Lock):** Reused option sets and repeated strings MUST be corrected **just once** per locale and propagated across every matching occurrence. Before editing `discrepancies.json` items, `@linguist-fixer` defines **one** canonical local string per normalized repeated choice label (`Yes`, `No`, `Doesn't know`/`Don't know`/`Don’t know`, `Refused to answer`, `Prefer not to say`, `Other`/`Others`, `Days`, `Months`, `Years`, `Hours`, `Minutes`) and repeated hint/constraint template (`Remind the respondent...`, `Enter 0-30 days...`, `Enter 1-60 months.`, `< 1 year old`) in `canonical_options.json`, then propagates it programmatically across all matching `WHO_2022_VA` keys (`imported`/`edited` -> `<loc>_human_corrections.json`; `machine` -> dev DB + `<loc>_machine_fixes.json`).
2. **Owner Wording & Abbreviation Expansion Standard:** Plain everyday narrative phrasing understandable aloud; universally known **`COVID` / `COVID-19` and `ORS` kept directly in native script** (never Latin or awkward calques like *jeevan rakshak ghol*); expanded `TT`, `ART`, `COPD`, `DK`, `Ref`, `HCF`, `CRVS`, `VA` with no opaque Latin leftovers; plus the **18-Sentence Say-It-Aloud Patient-Sentence Test** (`docs/policy/linguistic-validation-methodology.md` Section 4.5 — testing *mild/severe + duration*, *stillbirth*, *macerated*, *ORS*, *tetanus vaccine*, *amniotic liquor*, *convulsions*, *blunt force*, *groin*, *forceps/vacuum*, *COPD*, *ART*, *shingles*, *abdominal mass*, *umbilical cord pus*, *smoking vs chewing / smoking pipe*, *respondent vs deceased*, and *cashless/reimbursement & positive/negative* inside real spoken sentences).
3. **Zero-Tolerance Mechanical & Context Gate (`@lv-verifier`):** Every fix batch must pass automated checks (`Id...` tag equality, `${...}` placeholder parity, `<span...>` parity, target Unicode script purity, zero Wikipedia/HTML escape junk, native `COVID`/`ORS`, polite interviewer register, Say-It-Aloud Patient-Sentence naturalness) PLUS blind post-fix back-translation.

### B. Systemic Mechanisms Recommended for the DigitVA Translation Pipeline
*(Recommendations for future engineering in `app/services/` / `app/commands/` — not implemented in this swarm's scope.)*

1. **Mechanism 1 — Normalize, Deduplicate & Link Reused Option Sets (Single-Correction Propagation):**
   - **Reused option sets corrected just once:** Many VA choice sets (`YES_NO`, `YES_NO_DK`, `YES_NO_REF`, `YES_NO_DK_REF`, `select_18`, `select_19`, `time_unit`, `H_D_DK_REF`, etc.) share identical options (`Yes`, `No`, `Doesn't know`, `Refused to answer`, `Days`, `Months`, `Years`, `Hours`). Normalize `source_text` (trim, collapse NBSP/whitespace) and group/alias shared choice options in the DB/UI/CLI so correcting one option updates or offers one-click propagation to all matching `choice|*|label` keys — **zero duplicate reviewer effort and zero option-set drift**.
   - **Repeated template TM lock:** For the **`36` high-frequency repeated strings (`297` rows)**, translate each string once in a master TM sheet and lock propagation across matching `item_key`s unless `field`/`context` requires a distinct sense. Eliminates `9–12×` variant drift automatically.
2. **Mechanism 2 — Controlled VA Glossary + Pre-Translation Homonym "Sense Cards":**
   - Inject a mandatory `sense_note` column into translator packs and NMT prompts for known traps:
     - `respondent` = *person being interviewed* (**NOT** court defendant / interviewer)
     - `Positive / Negative` (`select_531`) = *test detected / not detected* (**NOT** optimistic / pessimistic)
     - `Dry / Wet` (`select_58`) = *dry season / rainy season* (**NOT** dry/wet touch)
     - `Pipe` (`select_306`) = *tobacco smoking pipe* (**NOT** water pipe)
     - `Reimbursement` (`sas01/2`) = *getting paid back for bills* (**NOT** revenge)
     - `Blunt force` (`Id10094`), `Groin` (`Id10257`), `Strangled` (`Id10093`), `Vacuum/forceps` (`Id10343`), `Shingles` (`Id10237`), `COPD` (`Id10138`).
3. **Mechanism 3 — Context-Bundled Translation Payload (Never Translate Choice/Hint Rows Isolated):**
   - For every `choice`, `hint`, `guidance_hint`, and `constraint_message` row, bundle `parent_question_label`, `sibling_options`, `section`, and `target_addressee` (`interviewer_instruction` vs `read_aloud_about_deceased` vs `read_aloud_to_respondent`) in the prompt/XLSX row. Prevents `select_58` (*dry/wet*) or `Id10483` (*did YOU* vs *did (s)he*) errors at source.
4. **Mechanism 4 — Deterministic Pre-Import & Pre-Approval Linter (`validate_translation_text` Extension):**
   - Extend [instrument_translation_machine_job.py](file:///Users/vivekgupta/workspace/DigitVA/app/services/instrument_translation_machine_job.py) / import validators to **hard-block** on:
     - **Row-shift guard:** If `source_text` starts with `(IdXXXX)`, require `translated_text` prefix `(IdXXXX)` to match `item_key` (would have caught `or` `Id10192`–`10195` & `ml` `Id10343` before import!).
     - **Placeholder & HTML tag parity:** Exact set equality of `${...}` (`displayAge*`) and `<span ...>`/`</span>`.
     - **Non-target script & junk detector:** Flag any non-locale Indic/Arabic/Myanmar codepoints (`bn` Malayalam, `or` Arabic/Burmese), Wikipedia `[ସମ୍ପାଦନା]` / `[edit]`, literal `\n`, raw `|` pipes, or packed bilingual `"English / Local"` strings.
     - **Domain negation & unit parity check:** Flag missing negation markers when English contains `not`, `non-`, `None of these`, `without`; flag `months` vs `days` mismatch when question `item_key` ends in `_a`/`_b`/`_c` or explicitly specifies `[... in days/months]`.
     - **Numeric & Latin allowlist check:** Flag Latin words (`COVID`, `TT`, `ART`, `COPD`, `DK`, `Ref`, `YES`, `NO`) and inconsistent numeral systems (`০-৩০` vs `0-30`).
5. **Mechanism 5 — Mandatory 15-Minute Clinician Spot-Check Gate Before `approved`:**
   - Before toggling any locale from `in_review` to `approved`, generate the **53-key Spot-Check Matrix** + **Repeated-String Drift Table** and require bilingual clinical sign-off (e.g., catching `kn`'s `ಪರಿಶೀಲನೆಗಳು` for *convulsions* or `bn`'s Malayalam `ഉയർന്ന` in `YES_NO_REF/yes` in minutes).
6. **Mechanism 6 — Blind Back-Translation + Dual-Role Verification:**
   - Keep back-translators **blind to original English** (so translator hallucinations cannot pass through confirmation bias), paired with a clinical comparator who sees `English + parent_q_en + sibling_options + back_en + native_text`.

---

## 5. Early High-Signal Flags Spotted Live in Remaining Locales (`bn`, `mr`, `ml`, `gu`)

With `ta` (364), `or` (535), and `kn` (601) complete, the [spot_check_matrix_7_locales.md](spot_check_matrix_7_locales.md) (`79` keys) immediately surfaced:
- **Bengali (`bn`, Stage 2 active):** `YES_NO_REF/yes` contains Malayalam `ഉയർന്ന`; `Id10205_unit|hint` transliterates *mass* as `মাস` (*"month"*); `Id10287` writes `পুরি` (**fried bread** for *pus*); `select_2/undetermined` writes `অন্তরঙ্গ লিঙ্গ` (*intimate gender*); `Id10007b` uses informal `তোমার`; `noteend` addresses `প্রশ্নকারীকে` (*questioner*); `displayAgeNeonate` drops `${ageInDays}`; `Id10262_b` mixes *days* (`কতদিন`) with *months*; `Id10013` packed English consent; `9` variants on `> 30 days` hint.
- **Marathi (`mr`):** `Refused to answer` & `Days` contain packed English+Marathi; `Id10287` turns *umbilical cord* into `तारा` (*wire/star*); `Id10023_a/b` render stillborn as `अजन्मा बाळ` (*unborn baby*); `Id10354` has garbled *"multiple born at one time"*; `7`–`9` variants on time hints (`Enter 0-30 days`, `If > 30 days`).
- **Malayalam (`ml`):** `Id10343` shifted to `(ഐഡി10342)` and states *"normal delivery with forceps/vacuum"*; `Id10262_b` shifted to `(ഐഡി10262 _ എ)`; `Id10094` turns *injured by blunt force* into *"died from heavy blow"*; `Id10354` / `Id10255` / `Id10248_units` have malformed `(id...)` tags & unclosed brackets; `Id10013` packed English consent; `8` variants on `Enter 0-30 days`.
- **Gujarati (`gu`):** **`Id10384` & `Id10385` translate amniotic `liquor` as `દારૂ` ("alcoholic liquor")** (identical to `kn`!); `SOCIAL_GROUP/general` drops negation (*"Any of these"*); `Id10262_b` duplicates `ગળામાં ગળામાં`; `Id10287` has typo `નાળિ` + transliterated `પુસ`; raw transliterations (`ડિહાઇડ્રેશન`, `પ્રિટર્મ ડિલિવરી`, `હોમ`, `નોન-રોડ`, `બ્લન્ટ ફોર્સ`, `ગ્રોઇન`) & Latin acronyms throughout.
