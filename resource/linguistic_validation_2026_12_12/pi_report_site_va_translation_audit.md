# Linguistic Validation Audit Report: Site-Imported WHO 2022 Verbal Autopsy Translations

**Prepared for:** Principal Investigator & Site Study Leads  
**Instrument:** `WHO_2022_VA` (`1,633` translatable strings per locale)  
**Date:** `2026-12-13`  
**Audit Scope:** Completed blinded 4-stage validation across all **8 Indian target locales** — **7 site-imported locales** (`ta`, `or`, `kn`, `bn`, `mr`, `ml`, `hi`) plus **Gujarati (`gu`)** (`13,064` total item evaluations).

---

## Executive Summary

A full blinded back-translation and clinical Verbal Autopsy (VA) audit of the `WHO_2022_VA` translations across all **7 site-imported Indian locales** (`11,431` item evaluations across Tamil, Odia, Kannada, Bengali, Marathi, Malayalam, and Hindi) — alongside `1,633` Gujarati machine drafts (`13,064` total items) — confirmed that **serious semantic and clinical translation errors are heavily concentrated in the pre-existing `imported` site XLSForm workbooks**:

- **Nearly 9 out of 10 severe clinical errors come from the site workbooks:** Across the `7` site-imported locales, **`837` of `958` (`87.4%`) `CRITICAL_SEMANTIC`** defects and **`426` of `473` (`90.1%`) `CLINICAL_VA_CONTEXT`** defects (**`1,263 / 1,431 = 88.3%` combined**) reside in the **human/site workbooks** used by ICMR VA / DS field sites (`JIPMER_DS_WHOVA2022.xlsx`, `OD01_ICMRVA_WHOVA2022.xlsx`, `KA01_DS_WHOVA2022.xlsx`, `TR01_DS_WHOVA2022.xlsx`, `KEM_VAADU_WHOVA2022.xlsx`, `KL01_DS_WHOVA2022.xlsx`, `ND01_ICMRVA_WHOVA2022.xlsx`).
- **Pre-fix accuracy averaged just `58.46%` for human-imported rows:** Only `4,202 / 7,188` human-sourced items (`48.2%`–`72.6%` per locale) passed blinded back-translation unchanged, compared with `3,095 / 4,243` (`72.94%`) for `machine` rows in those 7 locales (`67.29%` including `gu`).
- **Examples pose direct VA coding & mortality-classification risks:** Audited site forms contained polarity reversals (*"if unclear or wrong"* -> *"if clear or wrong"*; *"try to terminate pregnancy"* -> *"try to stop an abortion"*), wrong organs (*placenta* -> *fallopian tube* in `mr` and *"distributed"* in `hi`; *groin* -> *genitals* in `bn`, *navel* in `ml`, *waist* in `hi`), inverted clinical/age actions (*blood transfusion* -> *blood donation*; *died from heavy blow* instead of *injured* in `ml`; `Id10094` *blunt force* -> *"frustrated force"* `कुंठित बल` in `hi`; `displayAge*` *"confirm age is correct"* -> *"confirm YOUR age is correct"* in `hi`), alcohol homonyms (*amniotic liquor* -> *alcoholic booze*), absurd lexical hallucinations (*diarrhoea* -> *alcohol policy*; *umbilical cord pus* -> *fried bread "puri"* or *wire/star*; *preterm delivery* -> *"delivering ahead of time"* in `hi`; *on and off* -> *"switched on/off"* in `hi`; *coffee grounds* -> *"coffee field"* in `hi`), and cross-module row-paste shifts (`Id10340` maternal hysterectomy carrying infant `< 1 year` death instructions in `mr`; `Id10343` shifted ID + *"normal delivery"* with forceps in `ml`).
- **Zero live/site human data altered:** Per governance rules, **zero** `imported` or `edited` human rows were modified in the database (`0` human mutations confirmed against backup across all 8 locales). All **`3,168`** proposed fixes for human rows across the `7` site locales are queued in non-destructive JSON review packages (`resource/linguistic_validation_2026_12_12/<loc>_human_corrections.json`) verified cleanly by `apply-corrections` dry-run (`failed 0`, `skipped 0` on every locale). Meanwhile, all **`2,010`** `machine` draft fixes across all `8` locales were updated in dev DB and verified (`100.0%` post-fix blinded pass across all `5,178` total fixes).

---

## 1. Provenance & Cross-Locale Scorecard (Human Site Workbooks vs. Machine Drafts)

In DigitVA (`docs/current-state/translations.md`), each `1,633`-item locale combines:
1. **Human (`imported` / `edited`) items (`990`–`1,105` rows in the 7 site locales; `0` in `gu`):** Question `label`s, interviewer `hint`s, and answer `choice`s imported directly from project XLSForm workbooks (collected without respondent data on `2026-09-19`).
2. **Machine (`machine`) items (`528`–`643` rows in site locales; `1,633` in `gu`):** `guidance_hint`s and `constraint_message`s not present in the site workbooks (plus full machine drafts in `gu`).

| Locale | Site Source Workbook / Project (`imported`) | Human Total (`imported` + `edited`) | Human Pre-Fix Pass (%) | Human Defects | Human `CRIT` / `CLIN` | Machine Pre-Fix Pass (%) | Machine Defects (`CRIT`/`CLIN`) | Total Post-Fix Verified (`Queued Human` + `DB Machine`) | Clinician Flags |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Tamil (`ta`)** | `JIPMER_DS_WHOVA2022.xlsx` (JIPMER DS) | `990` (`988`+`2`) | `719` (**`72.63%`**) | `271` | `99` / `68` | `550 / 643` (`85.54%`) | `93` (`8` / `0`) | **`399 / 399` PASS** (`299` queued + `100` DB) | `0` |
| **Odia (`or`)** | `OD01_ICMRVA_WHOVA2022.xlsx` (OD01 ICMR VA) | `1,056` | `687` (**`65.06%`**) | `369` | `114` / `37` | `411 / 577` (`71.23%`) | `166` (`13` / `5`) | **`588 / 588` PASS** (`407` queued + `181` DB) | `0` |
| **Kannada (`kn`)** | `KA01_DS_WHOVA2022.xlsx` (KA01 DS) | `992` (`985`+`7`) | `543` (**`54.74%`**) | `449` | `170` / `62` | `489 / 641` (`76.29%`) | `152` (`21` / `4`) | **`624 / 624` PASS** (`470` queued + `154` DB) | `0` |
| **Bengali (`bn`)** | `TR01_DS_WHOVA2022.xlsx` (TR01 DS) | `990` | `544` (**`54.95%`**) | `446` | `124` / `82` | `420 / 643` (`65.32%`) | `223` (`14` / `17`) | **`723 / 723` PASS** (`488` queued + `235` DB) | **`14`** |
| **Marathi (`mr`)** | `KEM_VAADU_WHOVA2022.xlsx` (KEM VAADU) | `1,065` (`1,060`+`5`) | `593` (**`55.68%`**) | `472` | `117` / `82` | `340 / 568` (`59.86%`) | `228` (`16` / `8`) | **`727 / 727` PASS** (`499` queued + `228` DB) | **`18`** |
| **Malayalam (`ml`)** | `KL01_DS_WHOVA2022.xlsx` (KL01 DS) | `990` | `477` (**`48.18%`**) | `513` | `99` / `30` | `484 / 643` (`75.27%`) | `159` (`17` / `9`) | **`696 / 696` PASS** (`535` queued + `161` DB) | **`20`** |
| **Hindi (`hi`)** | `ND01_ICMRVA_WHOVA2022.xlsx` (ND01 ICMR VA) | `1,105` (`1,057`+`48`) | `639` (**`57.83%`**) | `466` | `114` / `65` | `401 / 528` (`75.95%`) | `127` (`32` / `4`) | **`604 / 604` PASS** (`470` queued + `134` DB) | **`25`** |
| **Subtotal (`7` Site Workbooks)** | **`7` Site XLSForms (`11,431` items)** | **`7,188`** | **`4,202` (`58.46%`)** | **`2,986`** | **`837` / `426`** | **`3,095 / 4,243` (`72.94%`)** | **`1,148` (`121` / `47`)** | **`4,361 / 4,361` PASS (`3,168` + `1,193`)** | **`77`** |
| **Gujarati (`gu`)** | *No site workbook (`1,633` machine drafts)* | `0` | — | `0` | `0` / `0` | `859 / 1,633` (`52.60%`) | `774` (`185` / `97`) | **`817 / 817` PASS** (`0` queued + `817` DB) | **`29`** |
| **Grand Total (`8 / 8` Locales)** | **`8` Complete (`13,064` items)** | **`7,188`** | **`4,202` (`58.46%`)** | **`2,986`** | **`837` / `426`** | **`3,954 / 5,876` (`67.29%`)** | **`1,922` (`306` / `144`)** | **`5,178 / 5,178` PASS (`3,168` + `2,010`)** | **`106`** |

---

## 2. High-Impact Clinical & Coding Errors Found in Live Site Workbooks

All examples below are **verbatim `imported` rows from the site workbooks** (before any edits), alongside their blinded English back-translation and corrected wording:

### A. Maternal & Neonatal Survival Classification Risks
| Locale & Item | English Reference | Site Workbook Text (`imported`) | Blinded Back-Translation (Before) | Clinical / Coding Risk & Fix |
| --- | --- | --- | --- | --- |
| **`mr` `Id10330`** (`KEM_VAADU`) | `Was the placenta completely delivered?` | `गर्भनलिका पूर्णपणे बाहेर पडली का?` | *"Did the **fallopian tube** come out completely?"* | Confuses postpartum haemorrhage retained placenta (`वार / प्लॅसेंटा`) with fallopian tube. |
| **`hi` `Id10330`** (`ND01_ICMRVA`) | `Was the placenta completely delivered?` | `(Id10330)क्या प्लेसेंटा पूरी तरह से वितरित हो गया था?` | *"Was the placenta completely **distributed**?"* | Calques *"delivered"* as distribution (`वितरित`); fixed to `आँवल / खेड़ी (प्लेसेंटा) पूरी तरह से बाहर निकल आई थी?`. |
| **`mr` `Id10333`** (`KEM_VAADU`) | `Did she attempt to terminate the pregnancy?` | `तिने गर्भपात किंवा गळती थांबविण्याचा प्रयत्न केला का?` | *"Did she try to **stop** the abortion or leakage/miscarriage?"* | **Total polarity reversal:** respondents answer opposite to induced abortion (`गर्भधारणा संपवण्याचा प्रयत्न`). |
| **`mr` `Id10340\|hint`** (`KEM_VAADU`) | `Question is relevant for cases of obstructured labour and ruptured uterus.` | `हा प्रश्न फक्त तेव्हाच विचारावा, जेव्हा मूल 1 वर्षापेक्षा कमी वयाचे असताना मरण पावले असेल... बहुप्रसव (multiple birth)...` | *"Ask ONLY when the child died while under 1 year... multiple birth..."* | **Row-paste corruption:** adult maternal hysterectomy question carries `Id10354` infant multiple-birth note. |
| **`bn` `Id10287`** (`TR01_DS`) | `Did the baby have redness or pus oozing from the umbilical cord?` | `শিশুটির কি নাভির শিরা থেকে লালভাব বা পুরি বের হচ্ছিল?` | *"Was redness or **FRIED PUFFED BREAD ('puri'!)** coming out..."* | Lexical malapropism obscures neonatal sepsis / omphalitis (`পুঁজ`, pus). |
| **`mr` `Id10287`** (`KEM_VAADU`) | `Did the baby have redness or pus oozing from the umbilical cord?` | `बाळाच्या नाभीतील तारापासून लालसरपणा किंवा पूस सांडले का?` | *"Did redness or pus spill from the **wire/star** in the baby's navel?"* | Confuses neonatal umbilical cord (`नाळ / नाभी`) with *wire/star* (`तारा`). |
| **`ta` `Id10281`** (`JIPMER_DS`) | `Did the baby become unresponsive or unconscious?` | `குழந்தை பதிலளிக்காமல் போனதா அல்லது மயக்கமடைந்ததா?` | *"Did the baby **stop answering/replying** or become unconscious?"* | Literal homonym treats newborn lethargy/unresponsiveness as verbal speech (`உணர்வின்றி / அசைவின்றி`). |
| **`or` `Id10343` & `ml` `Id10343`/`10388`** | `Was the delivery vaginal, with forceps or vacuum?` | **OR:** `ସାଧାରଣ ଯୋନି ପ୍ରସବ ... ଫୋରସେପ୍ସ କିମ୍ବା ଭାକ୍ୟୁମ୍‌` / **ML:** `(ഐഡി10342) ... സാധാരണ പ്രസവമായിരുന്നോ?` | *"Was the delivery a **normal** vaginal delivery, with forceps or vacuum?"* | Contradicts instrumental assisted delivery with *"normal"* delivery; `ml` also shifted ID from `10343` to `10342`. |
| **`hi` `select_512/preterm_delivery`** (`ND01_ICMRVA`) | `Preterm delivery` | `समय से पहले पहुंचाना` | *"Delivering (shipping/transporting) ahead of time"* | Mistranslates childbirth delivery as parcel transport (`समय से पहले प्रसव`). |
| **`kn` `Id10383` & `Id10384`** (`KA01_DS`) | `...after the water broke?` / `Was the liquor foul smelling?` | `ನೀರಿನ ಚಿಮುಕುವಿಕೆಯ ನಂತರ...` / `ಮದ್ಯವು ಕೆಟ್ಟ ವಾಸನೆ ಬರುತ್ತಿತ್ತು?` | *"After **sprinkling/splashing of water**"* / *"**ALCOHOLIC LIQUOR / BOOZE** was smelling bad?"* | Obstetric `liquor` rendered as alcohol (`ಮದ್ಯ` in `kn`, `மதுபானம்` in `ta` `Id10385`); `water broke` became water sprinkling (`ಉಮ್ಮನೀರು / ನೀರಿನ ಚೀಲ ಒಡೆದ`). |

### B. Symptom Hallucinations, Negations & Clinical Traps
| Locale & Item | English Reference | Site Workbook Text (`imported`) | Blinded Back-Translation (Before) | Clinical / Coding Risk & Fix |
| --- | --- | --- | --- | --- |
| **`mr` `Id10181\|hint`** (`KEM_VAADU`) | `...explain to the respondent what is diarrhoea...` | `...प्रतिसाददात्यास दारूधोरण काय आहे हे समजावून सांगा. दारूधोरण म्हणजे लघवी किंवा पाणी घालणे अधिक वेळा होणे.` | *"Explain **ALCOHOL POLICY** [`दारूधोरण`!]. ALCOHOL POLICY means **URINATING OR POURING WATER**..."* | Severe hallucination misguides interviewer probe for acute diarrhoeal mortality. |
| **`hi` `Id10094`** (`ND01_ICMRVA`) | `Was (s)he injured by a blunt force?` | `(Id10094)क्या वो किसी कुंठित बल से घायल हुए थे?` | *"Were they injured by a blunt/**frustrated** force?"* | `कुंठित` means psychologically frustrated; fixed to everyday `किसी भारी या बिना धार वाली वस्तु के लगने से चोट`. |
| **`hi` `Id10192\|hint`** (`ND01_ICMRVA`) | `...that may look like coffee grounds.` | `...जो कॉफी के मैदान जैसा दिख सकता है।` | *"...which may look like a **coffee field/playground**."* | Literal mistranslation of `grounds` in GI bleeding vomit (`कॉफ़ी के चूरे या तलछट`). |
| **`hi` `Id10252`** (`ND01_ICMRVA`) | `Did (s)he have general swelling of the body?` | `(Id10252)क्या उसके पूरे शरीर पर सामान्य सूजन थी?` | *"Did he/she have **ordinary/general** swelling over the whole body?"* | Spoken Hindi `'सामान्य सूजन'` sounds like *"mild/normal swelling"*; tightened to `'पूरे शरीर पर सूजन थी'`. |
| **`hi` `displayAgeNeonate\|hint`** (`ND01_ICMRVA`) | `Please verify that the age is correct, before you proceed.` | `कृपया आगे बढ़ने से पहले पुष्टि कर लें कि आपकी उम्र सही है।` | *"Please confirm before proceeding that **YOUR** age is correct."* | Referent flip across all 3 age verification screens (`displayAgeNeonate`/`Child`/`Adult`): checks interviewer/respondent age instead of deceased's age. |
| **`mr` `Id10421`** (`KEM_VAADU`) | `Did (s)he receive (or need) a blood transfusion?` | `त्याला रक्तदान मिळाले (किंवा त्याला आवश्यकता होती) का?` | *"Did he receive (or need) **blood donation**?"* | Confuses receiving therapeutic blood transfusion (`रक्त चढवले`) with donating blood (`रक्तदान`). |
| **`ml` `Id10094`** (`KL01_DS`) | `Was (s)he injured by a blunt force?` | `(ഐഡി 10094) ... കനത്ത പ്രഹരമേറ്റാണോ ... മരണപ്പെട്ടത്?` | *"Did he/she **DIE** from a heavy blow?"* | Asked whether trauma caused *death* rather than injury (`പരിക്കേറ്റിരുന്നോ`), biasing injury attribution. |
| **`bn`, `ml`, `hi` `Id10257`** (`TR01_DS`/`KL01_DS`/`ND01`) | `Did (s)he have any lumps on the groin?` | **BN:** `গোপনাঙ্গে` / **ML:** `നാഭിപ്രദേശത്ത്` / **HI:** `कमर पर` | *"PRIVATE PARTS / GENITALS"* (`bn`), *"navel region"* (`ml`), *"waist / lower back"* (`hi`) | Wrong anatomical site across multiple site workbooks (fixed to thigh crease / groin). |
| **`or` `sas01/2`** (`OD01_ICMRVA`) | `Private Reimbursement` | `ଘରୋଇ ପ୍ରତିଶୋଧ (ପ୍ରାଇଭେଟ୍ ରେଇନ୍ଭର୍ସମେନ୍ଟ)` | *"Domestic/private **revenge / retaliation**"* | Insurance reimbursement mistranslated as **revenge** (`ପ୍ରତିଶୋଧ`). |
| **`ta` `Id10331\|hint`** (`JIPMER_DS`) | `...if unclear or wrong, explain...` | `...தெளிவாகவோ அல்லது தவறாகவோ இருந்தால்...` | *"If it is **clear** or wrong, explain..."* | Dropped negation (`தெளிவாக இல்லாமலோ`), inverting quality-check probing instructions. |

### C. Age Bounds, Units, Skip Logic & ODK Form Integrity
- **Missing ODK runtime placeholders (`displayAgeNeonate`, `displayAgeChild`, `displayAgeAdult`):** Tamil (`ta`) dropped `${ageInDays}`, `${ageInMonths}`, and `${ageInYears}` (hiding computed deceased age on verification screens), and both `ml` and `hi` `Id10013` packed raw multi-paragraph English study consent boilerplate (`<span style="color:red">CONSENT</span> **1.** I voluntarily agree...`).
- **Wrong age strata & duration units:** Tamil `age_group|hint` rendered *"above 12 years"* as *"> 12"* (excluding exact 12-year-olds); `ta` `Id10209_a`/`Id10209_b` dropped `'days'` vs. `'months'` making both questions byte-identical; Marathi `Id10250_a|hint` allowed months on a days-only field and `Id10205_unit|hint` copied `< 3 days` thresholds onto a `< 2 weeks` symptom; Hindi `Id10176`/`10190_units`/`10250_units` left `= 3 days` boundary gaps and `age_child_unit` biased unit selection toward *"How many YEARS old..."*.
- **Shifted / transliterated `Id######` codes:** Malayalam (`ml`) had `232` code mismatches (`Id10343` labeled `(ഐഡി10342)`, `Id10262_b` labeled `(ഐഡി10262 _ എ)`, transliterated skip IDs `ഐഡി10105`); Hindi (`hi`) had `4` code mismatches (`Id10010` -> `(Id100010)`, `Id10148_units` copied as `(Id10148_a)`). All `8` locales now have **`0`** code mismatches across all `13,064` effective post-fix items.
- **Unstandardized repeated options:** Single repeated strings (`Yes`, `No`, `Doesn't know`, `Refused to answer`, `Days`/`Months`/`Years`, `Gentle`/`Mild`/`Severe`) drifted into up to **`12×` variants per locale**, now converged to `distinct_variants == 1`.

---

## 3. Root Causes

1. **Unverified machine translation pasted directly into site XLSForms:** The presence of homonyms (*liquor* -> booze, *reimbursement* -> revenge, *diarrhoea* -> alcohol policy, *umbilical* -> *wire/star*, *placenta* -> *fallopian tube / distributed*, *pus* -> *puri*, *coffee grounds* -> *coffee field*) inside `imported` columns indicates portions of original site workbooks were populated via consumer translation tools without blinded back-translation review.
2. **Row-by-row spreadsheet editing without context bundling:** Translating isolated Excel cells severed question `label`s from `parent_q_en` and `sibling_options` (causing `Dry` season -> *summer* only, `Positive`/`Negative` test -> *optimistic/pessimistic*, `Pipe` -> plumbing pipe, `Preterm delivery` -> *delivering ahead of time*, `on and off` -> *switched on/off*) and introduced row-paste shifts (`Id10340` <- `Id10354`, `Id10343` <- `Id10342`, `Id10148_units` <- `Id10148_a`).
3. **Lack of lay interviewer ("Say-It-Aloud") field-testing:** Bookish Sanskritized terms (`सौम्य`, `अपस्मार`, `शरीराला कठोरता`, `തീവ്രത കുറഞ്ഞത്`, `സന്നിപാതം`, `कुंठित बल`) fail when read aloud by ASHAs / field interviewers compared with everyday idioms (*halka*, *mirgi*, *daura / fits*, *naal / nabhi*, *paani ki thaili phatna*, native-script *ORS* & *COVID-19*).
4. **Workbook coverage gaps vs. `machine` rows:** Because site workbooks primarily supplied `label`, `hint`, and `choice` rows while `guidance_hint` and `constraint_message` rows were added later (`machine`), clinical wording bugs surfaced disproportionately in the `imported` rows.

---

## 4. Methodology & Governance Safeguards Applied

The full living protocol is codified in `docs/policy/linguistic-validation-methodology.md`:

1. **Blinded 4-Stage Swarm Verification (Zero Vertex/Azure MT):** Independent blinded translators convert native strings back into English *without seeing the WHO English source*, followed by clinical/VA comparison, idiomatic correction, and a second blinded post-fix verification (`1,633 / 1,633` coverage across all 8 locales).
2. **Say-It-Aloud Patient-Sentence Probe Battery:** Tricky terms (*mild*, *stillbirth*, *macerated*, *ORS*, *tetanus vaccine*, *water broke / amniotic liquor*, *convulsions vs. epilepsy*, *blunt force*, *groin*, *placenta*, *blood transfusion*, *pregnancy termination*, *umbilical cord pus*, *wheezing*, *soles*, *coffee grounds*, *general swelling*, *Dialysis*, *Renal failure*) are read aloud in full patient sentences.
3. **Rule #33 Single-Variant Convergence & Structural Invariants:** Repeated option sets are unified to `distinct_variants == 1`, all `Id######` codes and `${...}` / `<span>` tags are kept in exact ASCII/HTML parity, and local scripts use ASCII numerals `0-9`.
4. **Strict Database Source Separation:** All verified `machine` fixes (`2,010` across all `8` locales) were applied cleanly in the dev DB after row backups. **All `7,188` `imported` and `edited` human rows in the database remain completely untouched** (`0` mutations verified against backup across all 8 locales); all `3,168` proposed human fixes sit in reviewable JSON/Markdown packages verified by `apply-corrections` dry-run (`failed 0`, `skipped 0` on every locale).

---

## 5. Recommended Actions for PI & Site Teams

1. **Prioritize native clinician sign-off on high-risk `imported` items:** Share the locale correction packages under `resource/linguistic_validation_2026_12_12/` with each site PI / bilingual medical officer, prioritizing `CRITICAL_SEMANTIC`, `CLINICAL_VA_CONTEXT`, and the **`77` human + `29` Gujarati = `106` explicitly flagged `needs_native_clinician_check` items**:
   - Tamil (`ta`): `ta_human_corrections.json` (`299` queued) & `ta_corrections_and_rationale.md`
   - Odia (`or`): `or_human_corrections.json` (`407` queued) & `or_corrections_and_rationale.md`
   - Kannada (`kn`): `kn_human_corrections.json` (`470` queued) & `kn_corrections_and_rationale.md`
   - Bengali (`bn`): `bn_human_corrections.json` (`488` queued, `14` clinician flags) & `bn_corrections_and_rationale.md`
   - Marathi (`mr`): `mr_human_corrections.json` (`499` queued, `18` clinician flags) & `mr_corrections_and_rationale.md`
   - Malayalam (`ml`): `ml_human_corrections.json` (`535` queued, `20` clinician flags) & `ml_corrections_and_rationale.md`
   - Hindi (`hi`): `hi_human_corrections.json` (`470` queued, `25` clinician flags) & `hi_corrections_and_rationale.md`
   - Gujarati (`gu` — `machine` drafts): `gu_machine_fixes.json` (`817` fixed in dev DB, `29` clinician flags prior to promoting out of `draft`) & `gu_corrections_and_rationale.md`
2. **Apply approved human packages atomically (never edit live DB manually):** Once a site team signs off on its `<loc>_human_corrections.json`, promote changes cleanly with the verified CLI workflow (`docs/current-state/translations.md`):
   ```bash
   docker compose exec -T minerva_app_service uv run --no-sync \
     flask instrument-translations apply-corrections WHO_2022_VA \
     resource/linguistic_validation_2026_12_12/<loc>_human_corrections.json --apply
   ```
3. **Optional Triage Split for Fast Clinician Sign-Off:** Because `~10%`–`32%` of queued human rows are repeated option sets/templates and another large share are mechanical tag/numeral fixes (`Id######`, `${...}`, `0-9`), packages can be split into **Pack A (technical/repeated batch sign-off)** and **Pack B (`~87`–`204` unique clinical strings per locale)** for ~30–45 minute physician review.
4. **Adopt blinded back-translation + `Id######` CI/dry-run checks before any future site XLSForm import** so unreviewed spreadsheet edits cannot re-enter production surveys.
