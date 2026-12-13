# Telugu (`te`) WHO 2022 VA Linguistic Validation — Corrections & Rationale

- **Instrument:** `WHO_2022_VA`
- **Locale:** `te` (Telugu) — SEAR Wave 6 / 11
- **Validation Date:** `2026-12-13`
- **Scope:** Complete row-by-row audit record of all **411** modified items out of **1,633** reference items (**377** modified pre-fix discrepancies + **34** consistency/Rule #33/Round-2 alignment rows; note `5` `discrepancies.json` items — `question|mother_deliv|label` already carrying whitelisted `(mother_deliv)` prefix plus canonical Rule #33 anchors `question|Id10096|hint`, `question|Id10179_1|hint`, `question|Id10182_a|constraint_message`, and `question|Id10190_a|constraint_message` — required `0` edits in dev DB; **411 / 411** modified items passed post-fix blind back-translation in `verified_after_bt.json`; **0** missing items).
- **Source Separation & DB State:**
  - **Part 1 — Machine Draft Fixes Applied (`source = machine`):** **411** items (**377** modified discrepancies + **34** alignment/Round-2 rows) updated directly in dev DB `MapInstrumentTranslations` (backed up in `db_backup_te.json`; `MasInstrumentLocales` remains `draft`, `is_active=False`, `version=0`; verified 1,633/1,633 machine rows pass `validate_translation_text`, `script_ok('te')`, `0` unassigned `Cn` codepoints, `0` Telugu digits `౦-౯`, `0` stray Latin outside whitelisted identifiers `(comment)`, `(mother_deliv)`, `(neonatal_childB)`, `name@abdm`, `"NA"`, `JPEG`/`PNG`/`PDF`, `0` banned bookish/calque hits [`సౌమ్య`, *jeevan rakshak*, `ప్రతివాద`, `రోడ్డుతర`, `ఇంటర్‌సెక్స్`, obstetric `మూత్ర మార్గ`], `${...}` and HTML tag parity, `(1a)-(1d)` parity, and `distinct_variants == 1` except intentional `Child` `పిల్లవాడు/పిల్ల` vs `బిడ్డ (కుమారుడు/కుమార్తె)` and `Id10208` vs `Id10209_units|guidance_hint` splits; source manifest: [`te_machine_fixes.json`](./te_machine_fixes.json)).
  - **Part 2 — Queued Human/Site Corrections (`source = imported / edited`):** **0** items (all `1,633` Telugu rows in dev DB are `machine`-drafted; [`te_human_corrections.json`](./te_human_corrections.json) is empty `[]`, and `apply-corrections WHO_2022_VA` dry-run passes: `would apply 0, already 0, skipped (changed since) 0, failed 0`).
- **Post-Fix Verification:** **411 / 411** items verified `PASS` in blinded post-fix back-translation (**85** clinical/obstetric/tobacco/MCCOD/social-group/Say-It-Aloud `machine` items flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off prior to promotion out of `draft`).

## Summary Counts

| Group | Total Items | Pass (Pre-Fix) | Pre-Fix Defects | `CRITICAL_SEMANTIC` | `CLINICAL_VA_CONTEXT` | `MECHANICAL_DEFECT` | `GLOSSARY_REGISTER` | Total Fixes (incl. Alignments) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Machine (`machine`) — Applied in Dev DB | 1,633 | 1,251 (76.61%) | 382* | 85 | 140 | 74 | 83 | **411** *(377 modified + 34 alignments)* |
| Human (`imported` / `edited`) — Queued | 0 | — | 0 | 0 | 0 | 0 | 0 | **0** (`[]`) |
| **Total (`te`)** | **1,633** | **1,251 (76.61%)** | **382*** | **85** | **140** | **74** | **83** | **411** *(411/411 verified)* |

> *\*`question|mother_deliv|label` (`(mother_deliv)` prefix) and Rule #33 canonical anchors `question|Id10096|hint`, `question|Id10179_1|hint`, `question|Id10182_a|constraint_message`, and `question|Id10190_a|constraint_message` (`machine`) were flagged in `discrepancies.json` with `0` edits required in dev DB. Meanwhile, `34` sibling/consistency/Round-2 alignment rows were updated alongside the `377` modified discrepancies for **411** total fixes (`88` `CRITICAL_SEMANTIC`, `141` `CLINICAL_VA_CONTEXT`, `79` `MECHANICAL_DEFECT`, `103` `GLOSSARY_REGISTER`), all **411 / 411** verified `PASS` in `verified_after_bt.json`.*

## Part 1: Machine Draft Fixes Applied (`source = machine`, 411 items)

### M1. `question / Id10017 / guidance_hint`
- **Item:** `question / Id10017 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Verify the name(s) of the deceased in the paperwork/electronic list on the assigned verbal autopsy case with what is reported by the respondent. If it is inconsistent, report this to the supervisor. If the name is consistent, record the name (if using paper form ensure it is legible). In Id10017 you are asked for the first or given name(s) of the deceased. In Id10018 you are asked for the surname(s) (or family name(s)) (i.e., multiple names can be added) of the deceased. </span>`
- **Previous Text:** `<span style="color:blue">కేటాయించిన వెర్బల్ ఆటాప్సీ కేసుకు సంబంధించిన కాగితాలు/ఎలక్ట్రానిక్ జాబితాలోని మరణించిన వ్యక్తి పేరు(ల)ను సమాధానమిచ్చే వ్యక్తి చెప్పిన పేరుతో సరిచూసుకోండి. తేడా ఉంటే, దీన్ని సూపర్‌వైజర్‌కు తెలియజేయండి. పేరు సరిపోలితే, పేరును నమోదు చేయండి (పేపర్ ఫారమ్ వాడుతుంటే అది స్పష్టంగా చదవగలిగేలా ఉండేలా చూసుకోండి). Id10017 లో మరణించిన వ్యక్తి మొదటి పేరు లేదా పిలిచే పేరును నమోదు చేయాలి. Id10018 లో మరణించిన వ్యక్తి ఇంటిపేరు (లేదా కుటుంబం పేరు) (అంటే, ఒకటి కంటే ఎక్కువ పేర్లను జోడించవచ్చు) నమోదు చేయాలి. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Check the deceased person's name(s) in the papers/electronic list of the assigned Verbal Autopsy case against the name stated by the respondent. If there is a discrepancy, inform the supervisor about this. If the name matches, enter the name (if using a paper form ensure it is clearly legible). In Id10017 the deceased person's first name or given/called name must be entered. In Id10018 the deceased person's surname (or family name) (i.e., more than one name can be added) must be entered. </span>`
- **Corrected Text:** `<span style="color:blue">కేటాయించిన వెర్బల్ ఆటాప్సీ కేసుకు సంబంధించిన కాగితాలు/ఎలక్ట్రానిక్ జాబితాలోని మరణించిన వ్యక్తి పేరు(ల)ను సమాధానమిచ్చే వ్యక్తి చెప్పిన వివరాలతో సరిచూసుకోండి. తేడా ఉంటే, దీన్ని సూపర్‌వైజర్‌కు తెలియజేయండి. పేరు సరిపోలితే, పేరును నమోదు చేయండి (పేపర్ ఫారమ్ వాడుతుంటే అది స్పష్టంగా చదవగలిగేలా ఉండేలా చూసుకోండి). Id10017 లో మరణించిన వ్యక్తి మొదటి పేరు లేదా పిలిచే పేరు(లు) నమోదు చేయాలి. Id10018 లో మరణించిన వ్యక్తి ఇంటిపేరు(లు) (లేదా కుటుంబ పేరు(లు)) (అంటే, ఒకటి కంటే ఎక్కువ పేర్లను జోడించవచ్చు) నమోదు చేయాలి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Verify the deceased person's name(s) in the papers/electronic list for the assigned verbal autopsy case against the details stated by the respondent. If there is a difference, inform the supervisor about this. If the name matches, enter the name (if using a paper form, ensure it is clearly legible). In Id10017, the deceased person's first name or given/called name(s) should be entered. In Id10018, the deceased person's surname(s) (or family name(s)) (meaning more than one name can be added) should be entered.</span>`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (Id10017/Id10018 guidance_hint).

### M2. `question / Id10018 / guidance_hint`
- **Item:** `question / Id10018 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Verify the name(s) of the deceased in the paperwork/electronic list on the assigned verbal autopsy case with what is reported by the respondent. If it is inconsistent, report this to the supervisor. If the name is consistent, record the name (if using paper form ensure it is legible). In Id10017 you are asked for the first or given name(s) of the deceased. In Id10018 you are asked for the surname(s) (or family name(s)) (i.e., multiple names can be added) of the deceased. </span>`
- **Previous Text:** `<span style="color:blue">కేటాయించిన వెర్బల్ ఆటాప్సీ కేసు కాగితాలు/ఎలక్ట్రానిక్ జాబితాలోని మరణించిన వ్యక్తి పేరు(ల)ను, సమాధానమిచ్చే వ్యక్తి చెప్పిన వివరాలతో సరిచూసుకోండి. తేడా ఉంటే, దీన్ని సూపర్‌వైజర్‌కు తెలియజేయండి. పేరు సరిపోలితే, పేరును నమోదు చేయండి (పేపర్ ఫారమ్ ఉపయోగిస్తుంటే స్పష్టంగా రాసేలా చూసుకోండి). Id10017 లో మీరు మరణించిన వ్యక్తి మొదటి పేరు లేదా అసలు పేరు(లు) నమోదు చేయాలి. Id10018 లో మీరు మరణించిన వ్యక్తి ఇంటిపేరు(లు) (లేదా కుటుంబ పేరు(లు)) (అనగా, ఒకటి కంటే ఎక్కువ పేర్లను జోడించవచ్చు) నమోదు చేయాలి. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Check the deceased person's name(s) in the assigned Verbal Autopsy case papers/electronic list against the details stated by the respondent. If there is a discrepancy, inform the supervisor about this. If the name matches, enter the name (if using a paper form ensure it is written clearly). In Id10017 you must enter the deceased person's first name or given/real name(s). In Id10018 you must enter the deceased person's surname(s) (or family name(s)) (that is, more than one name can be added). </span>`
- **Corrected Text:** `<span style="color:blue">కేటాయించిన వెర్బల్ ఆటాప్సీ కేసుకు సంబంధించిన కాగితాలు/ఎలక్ట్రానిక్ జాబితాలోని మరణించిన వ్యక్తి పేరు(ల)ను సమాధానమిచ్చే వ్యక్తి చెప్పిన వివరాలతో సరిచూసుకోండి. తేడా ఉంటే, దీన్ని సూపర్‌వైజర్‌కు తెలియజేయండి. పేరు సరిపోలితే, పేరును నమోదు చేయండి (పేపర్ ఫారమ్ వాడుతుంటే అది స్పష్టంగా చదవగలిగేలా ఉండేలా చూసుకోండి). Id10017 లో మరణించిన వ్యక్తి మొదటి పేరు లేదా పిలిచే పేరు(లు) నమోదు చేయాలి. Id10018 లో మరణించిన వ్యక్తి ఇంటిపేరు(లు) (లేదా కుటుంబ పేరు(లు)) (అంటే, ఒకటి కంటే ఎక్కువ పేర్లను జోడించవచ్చు) నమోదు చేయాలి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Verify the deceased person's name(s) in the papers/electronic list for the assigned verbal autopsy case against the details stated by the respondent. If there is a difference, inform the supervisor about this. If the name matches, enter the name (if using a paper form, ensure it is clearly legible). In Id10017, the deceased person's first name or given/called name(s) should be entered. In Id10018, the deceased person's surname(s) (or family name(s)) (meaning more than one name can be added) should be entered.</span>`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (Id10017/Id10018 guidance_hint).

### M3. `question / Id10053 / hint`
- **Item:** `question / Id10053 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `ఈ సమాచారం అందుబాటులో లేకపోతే “-“ అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If this information is not available, enter “-“.`
- **Corrected Text:** `ఈ సమాచారం అందుబాటులో లేకపోతే “-” అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If this information is not available, enter “-”.`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed opening curly quote pair '“-“' -> '“-”' and unify 3x question|hint. (BT note: Uses curly quotes “-“.)

### M4. `question / vulnerable_group / hint`
- **Item:** `question / vulnerable_group / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Ask neutrally. Never infer the answer from name, surname or appearance.`
- **Previous Text:** `తటస్థంగా అడగండి. పేరు, ఇంటిపేరు లేదా రూపాన్ని బట్టి సమాధానాన్ని ఎప్పుడూ ఊహించవద్దు.`
- **Blind Back-Translation (Before):** `Ask neutrally. Never assume/guess the answer based on name, surname, or appearance.`
- **Corrected Text:** `ఎలాంటి పక్షపాతం లేకుండా నిష్పక్షపాతంగా అడగండి. పేరు, ఇంటిపేరు లేదా రూపాన్ని బట్టి సమాధానాన్ని ఎప్పుడూ ఊహించవద్దు.`
- **Verified Back-Translation (After):** `Ask impartially without any bias. Never assume the answer based on name, surname, or appearance.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (2x question|hint): standardize neutral asking instruction. (BT note: Slightly different wording for 'Ask neutrally' ('తటస్థంగా అడగండి') vs social_group|hint ('ఎలాంటి పక్షపాతం లేకుండా నిష్పక్షపాతంగా అడగండి').)

### M5. `choice / EQUITY_YES_NO_DK_REF/ref / label`
- **Item:** `choice / EQUITY_YES_NO_DK_REF/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Prefer not to say`
- **Previous Text:** `చెప్పడానికి ఇష్టపడలేదు`
- **Blind Back-Translation (Before):** `Preferred not to say`
- **Corrected Text:** `చెప్పడానికి ఇష్టపడటం లేదు`
- **Verified Back-Translation (After):** `Do not prefer to tell / Not willing to say`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (4x choice|label): standardize 'Prefer not to say' to canonical 'చెప్పడానికి ఇష్టపడటం లేదు'. (BT note: చెప్పడానికి ఇష్టపడలేదు (past tense variant vs చెప్పడానికి ఇష్టపడటం లేదు in SOCIAL_GROUP/VULNERABLE_GROUP).)

### M6. `choice / HEALTH_COVERAGE/ref / label`
- **Item:** `choice / HEALTH_COVERAGE/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Prefer not to say`
- **Previous Text:** `చెప్పడానికి ఇష్టపడలేదు`
- **Blind Back-Translation (Before):** `Preferred not to say`
- **Corrected Text:** `చెప్పడానికి ఇష్టపడటం లేదు`
- **Verified Back-Translation (After):** `Do not prefer to tell / Not willing to say`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (4x choice|label): standardize 'Prefer not to say' to canonical 'చెప్పడానికి ఇష్టపడటం లేదు'. (BT note: చెప్పడానికి ఇష్టపడలేదు)

### M7. `question / Id10476 / label`
- **Item:** `question / Id10476 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10476) Thank you for your information. Now can you please tell me in your own words about the events that led to the death?`
- **Previous Text:** `(Id10476) వివరాలు అందించినందుకు ధన్యవాదాలు. ఇప్పుడు వారి మరణానికి దారితీసిన పరిస్థితుల గురించి మీ స్వంత మాటల్లో చెప్పగలరా?`
- **Blind Back-Translation (Before):** `(Id10476) Thank you for providing the details. Could you now tell in your own words about the circumstances that led to his/her death?`
- **Corrected Text:** `(Id10476) సమాచారం అందించినందుకు ధన్యవాదాలు. ఇప్పుడు వారి మరణానికి దారితీసిన పరిస్థితుల గురించి మీ స్వంత మాటల్లో చెప్పగలరా?`
- **Verified Back-Translation (After):** `(Id10476) Thank you for providing the information. Could you now tell in your own words about the circumstances/events that led to their death?`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification with Id10476_audio|label ('సమాచారం అందించినందుకు'). (BT note: Uses వివరాలు ('details') whereas Id10476_audio uses సమాచారం ('information').)

### M8. `question / Id10125 / hint`
- **Item:** `question / Id10125 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వ్యాధి గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a disease diagnosed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Note: says 'during the final illness' ('చివరి అనారోగ్యం సమయంలో')! Check if original English says 'at any time, not only during the final illness' or 'during the final illness'; also multiple slight wording variants across Id10125..Id10144.)

### M9. `question / Id10126 / hint`
- **Item:** `question / Id10126 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Uses 'నిర్ధారించిన వివరాల గురించే' ('only about details confirmed') and 'చివరి అనారోగ్యం సమయంలో' ('during the final illness').)

### M10. `question / Id10127 / hint`
- **Item:** `question / Id10127 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10126|hint.)

### M11. `question / Id10128 / hint`
- **Item:** `question / Id10128 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10126|hint.)

### M12. `question / Id10129 / hint`
- **Item:** `question / Id10129 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10126|hint.)

### M13. `question / Id10482 / hint`
- **Item:** `question / Id10482 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made for the deceased person by a doctor, health worker, or other health professional during the final illness or at any time earlier.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10126|hint.)

### M14. `question / Id10483 / hint`
- **Item:** `question / Id10483 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made for the deceased person by a doctor, health worker, or other health professional during the final illness or at any time earlier.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Slightly different variant ('చేసిన రోగనిర్ధారణ గురించి') vs Id10126 ('నిర్ధారించిన వివరాల గురించే').)

### M15. `question / Id10130 / hint`
- **Item:** `question / Id10130 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10126|hint.)

### M16. `question / Id10131 / hint`
- **Item:** `question / Id10131 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Variant with 'వివరాల గురించి మాత్రమే' instead of 'వివరాల గురించే'.)

### M17. `question / Id10132 / hint`
- **Item:** `question / Id10132 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10131|hint; note 'చివరి అనారోగ్యం సమయంలో' ('during the final illness').)

### M18. `question / Id10133 / hint`
- **Item:** `question / Id10133 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10131|hint.)

### M19. `question / Id10134 / hint`
- **Item:** `question / Id10134 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వ్యాధి వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about disease details diagnosed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Variant with 'వ్యాధి వివరాల గురించి మాత్రమే'.)

### M20. `question / Id10135 / hint`
- **Item:** `question / Id10135 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వ్యాధి వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about disease details diagnosed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10134|hint.)

### M21. `question / Id10136 / hint`
- **Item:** `question / Id10136 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వ్యాధి వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about disease details diagnosed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10134|hint.)

### M22. `question / Id10137 / hint`
- **Item:** `question / Id10137 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వ్యాధి వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about disease details diagnosed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10134|hint.)

### M23. `question / Id10138 / hint`
- **Item:** `question / Id10138 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తు చేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Variant with space in 'గుర్తు చేయండి' vs 'గుర్తుచేయండి'.)

### M24. `question / Id10139 / hint`
- **Item:** `question / Id10139 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తు చేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10138|hint.)

### M25. `question / Id10140 / hint`
- **Item:** `question / Id10140 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తు చేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional at any time during the deceased person's final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10138|hint.)

### M26. `question / Id10141 / hint`
- **Item:** `question / Id10141 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తు చేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional at any time during the deceased person's final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10138|hint.)

### M27. `question / Id10142 / hint`
- **Item:** `question / Id10142 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తు చేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional at any time during the deceased person's final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10138|hint.)

### M28. `question / Id10143 / hint`
- **Item:** `question / Id10143 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తు చేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional at any time during the deceased person's final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Same variant as Id10138|hint.)

### M29. `question / Id10144 / hint`
- **Item:** `question / Id10144 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.`
- **Previous Text:** `చివరి అనారోగ్య సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Blind Back-Translation (Before):** `Remind the respondent that we are asking only about details diagnosed/confirmed by a doctor, health worker, or other health professional during the final illness.`
- **Corrected Text:** `మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.`
- **Verified Back-Translation (After):** `Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional at any time during the deceased person's final illness or earlier.`
- **Clinical / Verbal Autopsy Rationale:** Chronic diagnosis temporal-scope fix (add 'లేదా అంతకుముందు ఎప్పుడైనా' lifetime scope) + Rule #33 unification across all 22x question|hint items. (BT note: Variant with 'చివరి అనారోగ్య సమయంలో' (without ం on అనారోగ్య).)

### M30. `question / Id10083 / hint`
- **Item:** `question / Id10083 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేదా కావాలని చేసిన హింస వల్ల జరిగిందా అని తెలియని సందర్భాలు ఉంటాయి.`
- **Blind Back-Translation (Before):** `This includes accidents and situations where it is not known whether it happened by accident or due to intentional violence.`
- **Corrected Text:** `ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక ఉద్దేశపూర్వకంగా చేసిన హింసా అనేది తెలియనటువంటి సందర్భాలు కూడా ఉంటాయి.`
- **Verified Back-Translation (After):** `This also includes accidents and cases where it is not known whether it was an accident or intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|hint): standardize accidental/intentional violence note. (BT note: Slightly different phrasing from Id10084-Id10086 and Id10096.)

### M31. `question / Id10084 / hint`
- **Item:** `question / Id10084 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక ఉద్దేశపూర్వక హింస జరిగిందా అనేది తెలియనటువంటి కేసులు కూడా కలిసి ఉంటాయి.`
- **Blind Back-Translation (Before):** `This also includes accidents and cases where it is not known whether it was an accident or intentional violence occurred.`
- **Corrected Text:** `ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక ఉద్దేశపూర్వకంగా చేసిన హింసా అనేది తెలియనటువంటి సందర్భాలు కూడా ఉంటాయి.`
- **Verified Back-Translation (After):** `This also includes accidents and cases where it is not known whether it was an accident or intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|hint): standardize accidental/intentional violence note.

### M32. `question / Id10085 / hint`
- **Item:** `question / Id10085 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక ఉద్దేశపూర్వక హింస జరిగిందా అనేది తెలియనటువంటి కేసులు కూడా కలిసి ఉంటాయి.`
- **Blind Back-Translation (Before):** `This also includes accidents and cases where it is not known whether it was an accident or intentional violence occurred.`
- **Corrected Text:** `ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక ఉద్దేశపూర్వకంగా చేసిన హింసా అనేది తెలియనటువంటి సందర్భాలు కూడా ఉంటాయి.`
- **Verified Back-Translation (After):** `This also includes accidents and cases where it is not known whether it was an accident or intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|hint): standardize accidental/intentional violence note.

### M33. `question / Id10086 / hint`
- **Item:** `question / Id10086 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.`
- **Previous Text:** `ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక ఉద్దేశపూర్వక హింస జరిగిందా అనేది తెలియనటువంటి కేసులు కూడా కలిసి ఉంటాయి.`
- **Blind Back-Translation (Before):** `This also includes accidents and cases where it is not known whether it was an accident or intentional violence occurred.`
- **Corrected Text:** `ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక ఉద్దేశపూర్వకంగా చేసిన హింసా అనేది తెలియనటువంటి సందర్భాలు కూడా ఉంటాయి.`
- **Verified Back-Translation (After):** `This also includes accidents and cases where it is not known whether it was an accident or intentional violence.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|hint): standardize accidental/intentional violence note.

### M34. `question / Id10122 / constraint_message`
- **Item:** `question / Id10122 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Duration entered exceeds age at death.`
- **Previous Text:** `నమోదు చేసిన సమయం మరణించినప్పటి వయసు కంటే ఎక్కువగా ఉంది.`
- **Blind Back-Translation (Before):** `The entered time is greater than the age at death.`
- **Corrected Text:** `నమోదు చేసిన కాలవ్యవధి మరణించినప్పటి వయస్సు కంటే ఎక్కువగా ఉంది.`
- **Verified Back-Translation (After):** `The entered duration is greater than the age at death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (2x question|constraint_message): standardize duration > age at death message.

### M35. `question / Id10120_1 / constraint_message`
- **Item:** `question / Id10120_1 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in another unit.`
- **Previous Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువ ఉంటే, సమయాన్ని వేరే రూపంలో (నెలలు లేదా సంవత్సరాలలో) చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in another form (in months or years).`
- **Corrected Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమయాన్ని వేరే ప్రమాణంలో (నెలలు లేదా సంవత్సరాలలో) చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in another unit (in months or years).`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (2x question|constraint_message): standardize >30 days another unit prompt.

### M36. `question / Id10148_a / hint`
- **Item:** `question / Id10148_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine number of days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `1 రోజు లేదా 24 గంటల కంటే తక్కువ ఉంటే, 0 రోజులు అని నమోదు చేయండి. రోజుల సంఖ్యను నిర్ణయించడానికి 1 వారం = 7 రోజులుగా తీసుకోండి. తెలియకపోతే, “99” అని నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే, “88” అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If less than 1 day or 24 hours, enter 0 days. Take 1 week = 7 days to determine the number of days. If unknown, enter “99”. If refusing to answer, enter “88”.`
- **Corrected Text:** `1 రోజు లేదా 24 గంటల కంటే తక్కువైతే, 0 రోజులు అని నమోదు చేయండి. రోజుల సంఖ్యను లెక్కించడానికి 1 వారం = 7 రోజులుగా తీసుకోండి. తెలియకపోతే, "99" అని నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే, "88" అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If less than 1 day or 24 hours, enter 0 days. Take 1 week = 7 days to calculate the number of days. If unknown, enter "99". If refused to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Unify Id10148_a/Id10161_0 hint phrasing and ASCII quotes.

### M37. `question / Id10148_a / constraint_message`
- **Item:** `question / Id10148_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `దయచేసి మరణం సంభవించిన నాటికి నవజాత శిశువు వయస్సు (రోజులలో) కంటే తక్కువ విలువను నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Please enter a value less than the newborn infant's age (in days) at the time of death.`
- **Corrected Text:** `దయచేసి మరణం సమయానికి నవజాత శిశువు వయస్సు (రోజులలో) కంటే తక్కువ విలువను నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Please enter a value less than the newborn's age at the time of death (in days).`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize neonatal age upper bound message. (BT note: Strict '<' ('కంటే తక్కువ విలువను' = less than); slight wording variant from Id10120_0|constraint_message ('మరణం సంభవించిన నాటికి' vs 'మరణం సమయానికి').)

### M38. `choice / units_2/ref / label`
- **Item:** `choice / units_2/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `సమాధానం ఇవ్వడానికి నిరాకరించారు`
- **Blind Back-Translation (Before):** `Refused to give an answer`
- **Corrected Text:** `సమాధానం చెప్పడానికి నిరాకరించారు`
- **Verified Back-Translation (After):** `Refused to give an answer`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (39x choice|label): standardize 'Refused to answer' to canonical 'సమాధానం చెప్పడానికి నిరాకరించారు'. (BT note: సమాధానం ఇవ్వడానికి నిరాకరించారు (Rule #33 variant: ఇవ్వడానికి vs చెప్పడానికి elsewhere!).)

### M39. `question / Id10148_b / hint`
- **Item:** `question / Id10148_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `0-30 రోజులు అని నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `0-30 రోజులు నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Verified Back-Translation (After):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 0-30 days...' phrasing.

### M40. `question / Id10148_b / constraint_message`
- **Item:** `question / Id10148_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువ ఉంటే, ఆ సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state that time in months.`
- **Corrected Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize >30 days months prompt.

### M41. `question / Id10148_c / hint`
- **Item:** `question / Id10148_c / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `1-60 నెలలు అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Enter 1-60 months.`
- **Corrected Text:** `1-60 నెలలు నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 1-60 months.' phrasing.

### M42. `question / Id10148_c / constraint_message`
- **Item:** `question / Id10148_c / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `సమాధానం సాధారణంగా 60 నెలల లోపు ఉండవచ్చు. సమాధానం 60 నెలల కంటే ఎక్కువ ఉంటే, సమాధానాన్ని సరిచూసుకుని, 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `The answer may usually be within 60 months. If the answer is more than 60 months, verify the answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize >60 months confirmation message.

### M43. `question / Id10154_a / constraint_message`
- **Item:** `question / Id10154_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువ ఉంటే, సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Corrected Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize >30 days months prompt.

### M44. `question / Id10154_b / constraint_message`
- **Item:** `question / Id10154_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `సమాధానం 60 నెలల లోపు ఉండే అవకాశం ఉంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువ ఉంటే, సమాధానాన్ని ధృవీకరించి 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `The answer is likely to be within 60 months. If the answer is more than 60 months, verify the answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize >60 months confirmation message. (BT note: Wording variant ('60 నెలల లోపు ఉండే అవకాశం ఉంది... ధృవీకరించి') vs Id10148_c|constraint_message.)

### M45. `question / Id10161_0 / hint`
- **Item:** `question / Id10161_0 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If less than 1 day or 24 hours, enter 0 days. Use 1 week = 7 days to determine the number of days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `1 రోజు లేదా 24 గంటల కంటే తక్కువైతే, 0 రోజులు అని నమోదు చేయండి. రోజుల సంఖ్యను లెక్కించడానికి 1 వారం = 7 రోజులుగా తీసుకోండి. తెలియకపోతే, "99" అని నమోదు చేయండి. నిరాకరిస్తే, "88" అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If less than 1 day or 24 hours, enter 0 days. Take 1 week = 7 days to calculate the number of days. If unknown, enter "99". If refused, enter "88".`
- **Corrected Text:** `1 రోజు లేదా 24 గంటల కంటే తక్కువైతే, 0 రోజులు అని నమోదు చేయండి. రోజుల సంఖ్యను లెక్కించడానికి 1 వారం = 7 రోజులు అని తీసుకోండి. తెలియకపోతే, "99" అని నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే, "88" అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If less than 1 day or 24 hours, enter 0 days. Take 1 week = 7 days to calculate the number of days. If unknown, enter "99". If refused to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Unify Id10161_0/Id10167_a hint phrasing and canonical 'సమాధానం చెప్పడానికి నిరాకరిస్తే'. (BT note: Straight quotes vs curly quotes in Id10148_a|hint.)

### M46. `question / Id10161_0 / constraint_message`
- **Item:** `question / Id10161_0 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `దయచేసి మరణం సమయానికి శిశువు వయస్సు (రోజులలో) కంటే తక్కువ విలువను నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Please enter a value less than the infant's age (in days) at the time of death.`
- **Corrected Text:** `దయచేసి మరణం సమయానికి నవజాత శిశువు వయస్సు (రోజులలో) కంటే తక్కువ విలువను నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Please enter a value less than the newborn's age at the time of death (in days).`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize neonatal age upper bound message. (BT note: Strict '<' ('కంటే తక్కువ విలువను' = less than); uses 'శిశువు' rather than 'నవజాత శిశువు'.)

### M47. `question / Id10161_1 / constraint_message`
- **Item:** `question / Id10161_1 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in another unit.`
- **Previous Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమయాన్ని మరొక యూనిట్‌లో తెలియజేయమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to report the time in another unit.`
- **Corrected Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమయాన్ని వేరే ప్రమాణంలో (నెలలు లేదా సంవత్సరాలలో) చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in another unit (in months or years).`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (2x question|constraint_message): standardize >30 days another unit prompt. (BT note: Transliterates 'unit' as 'యూనిట్‌లో'.)

### M48. `question / Id10163 / constraint_message`
- **Item:** `question / Id10163 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Duration entered exceeds age at death.`
- **Previous Text:** `నమోదు చేసిన కాలవ్యవధి మరణించినప్పటి వయసు కంటే ఎక్కువగా ఉంది.`
- **Blind Back-Translation (Before):** `The entered duration is greater than the age at death.`
- **Corrected Text:** `నమోదు చేసిన కాలవ్యవధి మరణించినప్పటి వయస్సు కంటే ఎక్కువగా ఉంది.`
- **Verified Back-Translation (After):** `The entered duration is greater than the age at death.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (2x question|constraint_message): standardize duration > age at death message.

### M49. `question / Id10161 / label`
- **Item:** `question / Id10161 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10161) Calculated number of Days with illness`
- **Previous Text:** `(Id10161) అనారోగ్యం ఉన్న రోజుల సంఖ్య (లెక్కించబడినది)`
- **Blind Back-Translation (Before):** `(Id10161) Number of days of illness (calculated)`
- **Corrected Text:** `(Id10161) శ్వాస తీసుకోవడంలో ఇబ్బంది ఉన్న రోజుల లెక్కించబడిన సంఖ్య`
- **Verified Back-Translation (After):** `(Id10161) Calculated number of days with difficulty breathing`
- **Clinical / Verbal Autopsy Rationale:** Fix copied EN template error ('అనారోగ్యం' -> 'శ్వాస తీసుకోవడంలో ఇబ్బంది') on breathdur calculated field. (BT note: Says 'Number of days of illness' (అనారోగ్యం ఉన్న రోజుల సంఖ్య).) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M50. `question / Id10167_a / constraint_message`
- **Item:** `question / Id10167_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `దయచేసి నవజాత శిశువు మరణించినప్పటి వయసు రోజుల కంటే తక్కువ విలువను నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Please enter a value less than the newborn infant's age in days at death.`
- **Corrected Text:** `దయచేసి మరణం సమయానికి నవజాత శిశువు వయస్సు (రోజులలో) కంటే తక్కువ విలువను నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Please enter a value less than the newborn's age at the time of death (in days).`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize neonatal age upper bound message. (BT note: Strict '<' ('కంటే తక్కువ విలువను' = less than); slight wording variant from Id10120_0 / Id10148_a.)

### M51. `question / Id10167_units / label`
- **Item:** `question / Id10167_units / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10167_units) How long did the fast breathing last?`
- **Previous Text:** `(Id10167_units) వేగంగా శ్వాస తీసుకోవడం ఎంత కాలం పాటు ఉంది?`
- **Blind Back-Translation (Before):** `(Id10167_units) For how long was fast breathing present?`
- **Corrected Text:** `(Id10167_units) వేగంగా శ్వాస తీసుకోవడం ఎంతకాలం పాటు కొనసాగింది?`
- **Verified Back-Translation (After):** `(Id10167_units) For how long did the fast breathing continue?`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification with Id10167|label.

### M52. `question / Id10167_b / constraint_message`
- **Item:** `question / Id10167_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువైతే, సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Corrected Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize >30 days months prompt.

### M53. `question / Id10167_c / constraint_message`
- **Item:** `question / Id10167_c / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువైతే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Usually the answer is within 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize >60 months confirmation message.

### M54. `question / Id10176 / constraint_message`
- **Item:** `question / Id10176 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value between 0 and 99.  If response was greater than 98 days, confirm the response and enter 98.`
- **Previous Text:** `దయచేసి 0 మరియు 99 మధ్య సంఖ్యను నమోదు చేయండి. సమాధానం 98 రోజుల కంటే ఎక్కువగా ఉంటే, ఆ సమాధానాన్ని నిర్ధారించుకుని 98 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Please enter a number between 0 and 99. If the answer is more than 98 days, confirm that answer and enter 98.`
- **Corrected Text:** `దయచేసి 0 మరియు 99 మధ్య సంఖ్యను నమోదు చేయండి. సమాధానం 98 రోజుల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 98 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Please enter a number between 0 and 99. If the answer is more than 98 days, confirm the answer and enter 98.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (2x question|constraint_message): standardize 0-99 / >98 days message.

### M55. `question / Id10182_b / hint`
- **Item:** `question / Id10182_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `1-60 నెలల మధ్య నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Enter between 1-60 months.`
- **Corrected Text:** `1-60 నెలలు నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 1-60 months.' phrasing. (BT note: Slight wording variant ('1-60 నెలల మధ్య నమోదు చేయండి').)

### M56. `question / Id10182_b / constraint_message`
- **Item:** `question / Id10182_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `సాధారణంగా సమాధానం 60 నెలల కంటే తక్కువగా ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువైతే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Usually the answer is less than 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize >60 months confirmation message.

### M57. `question / Id10184_b / hint`
- **Item:** `question / Id10184_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `0-30 రోజులు అని నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `0-30 రోజులు నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Verified Back-Translation (After):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 0-30 days...' phrasing.

### M58. `question / Id10184_b / constraint_message`
- **Item:** `question / Id10184_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months.`
- **Previous Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమాధానమిచ్చే వ్యక్తిని సమయాన్ని నెలల్లో చెప్పమని అడగండి.`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Corrected Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize >30 days months prompt.

### M59. `question / Id10184_c / hint`
- **Item:** `question / Id10184_c / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `1-60 నెలలు అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Enter 1-60 months.`
- **Corrected Text:** `1-60 నెలలు నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 1-60 months.' phrasing.

### M60. `question / Id10184_c / constraint_message`
- **Item:** `question / Id10184_c / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `వచ్చే సమాధానం 60 నెలల లోపు ఉండే అవకాశం ఉంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని ధృవీకరించుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `The resulting answer is likely to be within 60 months. If the answer is more than 60 months, verify the answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize >60 months confirmation message.

### M61. `question / Id10190_a / hint`
- **Item:** `question / Id10190_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `0-30 రోజులను నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `0-30 రోజులు నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Verified Back-Translation (After):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 0-30 days...' phrasing. (BT note: Variant '0-30 రోజులను నమోదు చేయండి'.)

### M62. `question / Id10190_b / hint`
- **Item:** `question / Id10190_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `1-60 నెలలను నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Enter 1-60 months.`
- **Corrected Text:** `1-60 నెలలు నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 1-60 months.' phrasing. (BT note: Variant '1-60 నెలలను నమోదు చేయండి'.)

### M63. `question / Id10190_b / constraint_message`
- **Item:** `question / Id10190_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response was greater than 60 months, confirm the response and enter 60.`
- **Previous Text:** `సాధారణంగా వచ్చే సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువ ఉంటే, ఆ సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Usually the resulting answer is within 60 months. If the answer is more than 60 months, confirm that answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize >60 months confirmation message.

### M64. `question / Id10197_a / hint`
- **Item:** `question / Id10197_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. 1 week = 7 days.`
- **Previous Text:** `0-30 రోజులను నమోదు చేయండి. 1 వారం = 7 రోజులు.`
- **Blind Back-Translation (Before):** `Enter 0-30 days. 1 week = 7 days.`
- **Corrected Text:** `0-30 రోజులు నమోదు చేయండి. 1 వారం = 7 రోజులు.`
- **Verified Back-Translation (After):** `Enter 0-30 days. 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (2x question|hint): standardize '0-30 days. 1 week = 7 days.' phrasing.

### M65. `question / Id10198 / hint`
- **Item:** `question / Id10198 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `1-60 నెలలను నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Enter 1-60 months.`
- **Corrected Text:** `1-60 నెలలు నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 1-60 months.' phrasing.

### M66. `question / Id10198 / constraint_message`
- **Item:** `question / Id10198 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `సమాధానం సాధారణంగా 60 నెలల కంటే తక్కువగా ఉంటుంది. సమాధానం 60 కంటే ఎక్కువ ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `The answer is usually less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|constraint_message): standardize >60 months confirmation message.

### M67. `question / Id10201_a / hint`
- **Item:** `question / Id10201_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `0-30 రోజులను నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `0-30 రోజులు నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Verified Back-Translation (After):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 0-30 days...' phrasing.

### M68. `question / Id10202 / hint`
- **Item:** `question / Id10202 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `1-60 నెలలను నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Enter 1-60 months.`
- **Corrected Text:** `1-60 నెలలు నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 1-60 months.' phrasing.

### M69. `question / Id10202 / constraint_message`
- **Item:** `question / Id10202 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `సమాధానం సాధారణంగా 60 నెలల కంటే తక్కువగా ఉంటుంది. సమాధానం 60 కంటే ఎక్కువ ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `The answer is usually less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|constraint_message): standardize >60 months confirmation message.

### M70. `question / Id10205_a / hint`
- **Item:** `question / Id10205_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `0-30 రోజులను నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `0-30 రోజులు నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Verified Back-Translation (After):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 0-30 days...' phrasing.

### M71. `question / Id10205_a / constraint_message`
- **Item:** `question / Id10205_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `ఒకవేళ సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, ఆ సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state that time in months`
- **Corrected Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (11x question|constraint_message): standardize >30 days months prompt.

### M72. `question / Id10206 / constraint_message`
- **Item:** `question / Id10206 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `సమాధానం 60 నెలల కంటే తక్కువగా ఉండే అవకాశం ఉంది. ఒకవేళ సమాధానం 60 కంటే ఎక్కువ ఉంటే, దాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `The answer is likely to be less than 60 months. If the answer is more than 60, confirm it and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|constraint_message): standardize >60 months confirmation message.

### M73. `question / Id10209_a / constraint_message`
- **Item:** `question / Id10209_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `ఒకవేళ సమాధానం 30 రోజుల కంటే ఎక్కువ ఉంటే, ఆ సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state that time in months`
- **Corrected Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (11x question|constraint_message): standardize >30 days months prompt.

### M74. `question / Id10209_b / constraint_message`
- **Item:** `question / Id10209_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `సమాధానం 60 నెలల కంటే తక్కువగా ఉండే అవకాశం ఉంది. ఒకవేళ సమాధానం 60 కంటే ఎక్కువ ఉంటే, దాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `The answer is likely to be less than 60 months. If the answer is more than 60, confirm it and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|constraint_message): standardize >60 months confirmation message.

### M75. `question / Id10213_b / constraint_message`
- **Item:** `question / Id10213_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months. If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `సమాధానం 60 నెలల కంటే తక్కువగా ఉండే అవకాశం ఉంది. ఒకవేళ సమాధానం 60 కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని సరిచూసుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `The answer is likely to be less than 60 months. If the answer is more than 60, verify the answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|constraint_message): standardize >60 months confirmation message.

### M76. `choice / units_3/ref / label`
- **Item:** `choice / units_3/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `సమాధానం ఇవ్వడానికి నిరాకరించారు`
- **Blind Back-Translation (Before):** `Refused to give an answer`
- **Corrected Text:** `సమాధానం చెప్పడానికి నిరాకరించారు`
- **Verified Back-Translation (After):** `Refused to give an answer`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (39x choice|label): standardize 'Refused to answer' to canonical 'సమాధానం చెప్పడానికి నిరాకరించారు'. (BT note: సమాధానం ఇవ్వడానికి నిరాకరించారు (Rule #33 variant vs చెప్పడానికి).)

### M77. `question / Id10216_a / constraint_message`
- **Item:** `question / Id10216_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 23 hours, ask respondent to report time in days.`
- **Previous Text:** `సమాధానం 23 గంటల కంటే ఎక్కువ ఉంటే, సమయాన్ని రోజులలో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Blind Back-Translation (Before):** `If the answer is more than 23 hours, ask the respondent to state the time in days.`
- **Corrected Text:** `సమాధానం 23 గంటల కంటే ఎక్కువగా ఉంటే, సమయాన్ని రోజుల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Verified Back-Translation (After):** `If the answer is more than 23 hours, ask the respondent to state the time in days.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (2x question|constraint_message): standardize >23 hours prompt.

### M78. `question / Id10232_a / constraint_message`
- **Item:** `question / Id10232_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమాధానమిచ్చే వ్యక్తిని సమయాన్ని నెలల్లో చెప్పమని అడగండి`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (11x question|constraint_message): standardize >30 days months prompt.

### M79. `question / Id10232_b / constraint_message`
- **Item:** `question / Id10232_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `రాగల సమాధానం 60 నెలల కంటే తక్కువగా ఉండవచ్చు. సమాధానం 60 కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `The possible answer may be less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|constraint_message): standardize >60 months confirmation message.

### M80. `question / Id10234 / constraint_message`
- **Item:** `question / Id10234 / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value between 0 and 99.  If response was greater than 98 days, confirm the response and enter 98.`
- **Previous Text:** `దయచేసి 0 మరియు 99 మధ్య సంఖ్యను నమోదు చేయండి. సమాధానం 98 రోజుల కంటే ఎక్కువ ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 98 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Please enter a number between 0 and 99. If the answer is more than 98 days, confirm the answer and enter 98.`
- **Corrected Text:** `దయచేసి 0 మరియు 99 మధ్య సంఖ్యను నమోదు చేయండి. సమాధానం 98 రోజుల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 98 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Please enter a number between 0 and 99. If the answer is more than 98 days, confirm the answer and enter 98.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (2x question|constraint_message): standardize 0-99 / >98 days message.

### M81. `question / Id10248_a / hint`
- **Item:** `question / Id10248_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `0-30 రోజులను నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `0-30 రోజులు నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Verified Back-Translation (After):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 0-30 days...' phrasing.

### M82. `question / Id10248_b / constraint_message`
- **Item:** `question / Id10248_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `సమాధానం 60 నెలల లోపు ఉండే అవకాశం ఉంది. ఒకవేళ సమాధానం 60 కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `The answer is likely to be within 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|constraint_message): standardize >60 months confirmation message.

### M83. `question / Id10250_b / constraint_message`
- **Item:** `question / Id10250_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `సమాధానం 60 నెలల లోపు ఉండే అవకాశం ఉంది. ఒకవేళ సమాధానం 60 కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `The answer is likely to be within 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|constraint_message): standardize >60 months confirmation message.

### M84. `choice / units_5/ref / label`
- **Item:** `choice / units_5/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `సమాధానం ఇవ్వడానికి నిరాకరించారు`
- **Blind Back-Translation (Before):** `Refused to give an answer`
- **Corrected Text:** `సమాధానం చెప్పడానికి నిరాకరించారు`
- **Verified Back-Translation (After):** `Refused to give an answer`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (39x choice|label): standardize 'Refused to answer' to canonical 'సమాధానం చెప్పడానికి నిరాకరించారు'. (BT note: సమాధానం ఇవ్వడానికి నిరాకరించారు (Rule #33 variant).)

### M85. `question / Id10262_a / constraint_message`
- **Item:** `question / Id10262_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువ ఉంటే, ఆ సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state that time in months`
- **Corrected Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (11x question|constraint_message): standardize >30 days months prompt.

### M86. `question / Id10262_b / constraint_message`
- **Item:** `question / Id10262_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `సమాధానం సాధారణంగా 60 నెలల కంటే తక్కువగా ఉంటుంది. సమాధానం 60 కంటే ఎక్కువ ఉంటే, ఆ సమాధానాన్ని సరిచూసుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `The answer is usually less than 60 months. If the answer is more than 60, verify that answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|constraint_message): standardize >60 months confirmation message.

### M87. `question / Id10266_a / hint`
- **Item:** `question / Id10266_a / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `0-30 రోజులు అని నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Blind Back-Translation (Before):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `0-30 రోజులు నమోదు చేయండి. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Verified Back-Translation (After):** `Enter 0-30 days. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 0-30 days...' phrasing.

### M88. `question / Id10266_a / constraint_message`
- **Item:** `question / Id10266_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువైతే, సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Corrected Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (11x question|constraint_message): standardize >30 days months prompt.

### M89. `question / Id10266_b / hint`
- **Item:** `question / Id10266_b / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter 1-60 months.`
- **Previous Text:** `1-60 నెలలు అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Enter 1-60 months.`
- **Corrected Text:** `1-60 నెలలు నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Enter 1-60 months.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (17x question|hint): standardize 'Enter 1-60 months.' phrasing.

### M90. `question / Id10266_b / constraint_message`
- **Item:** `question / Id10266_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Likely response is under 60 months.If response is greater then 60, confirm the response and enter 60.`
- **Previous Text:** `సమాధానం 60 నెలల కంటే తక్కువగా ఉండే అవకాశం ఉంది. ఒకవేళ సమాధానం 60 కంటే ఎక్కువైతే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `The answer is likely to be less than 60 months. If the answer is more than 60, confirm the answer and enter 60.`
- **Corrected Text:** `సాధారణంగా సమాధానం 60 నెలల లోపు ఉంటుంది. ఒకవేళ సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని 60 అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Usually the answer is under 60 months. If the answer is more than 60 months, confirm the answer and enter 60.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (5x question|constraint_message): standardize >60 months confirmation message.

### M91. `question / Id10274_a / constraint_message`
- **Item:** `question / Id10274_a / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Please enter a value less then neonatal age in days at death.`
- **Previous Text:** `దయచేసి మరణం సంభవించినప్పుడు నవజాత శిశువు వయస్సు (రోజులలో) కంటే తక్కువ సంఖ్యను నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Please enter a number less than the newborn infant's age (in days) when death occurred.`
- **Corrected Text:** `దయచేసి మరణం సమయానికి నవజాత శిశువు వయస్సు (రోజులలో) కంటే తక్కువ విలువను నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Please enter a value less than the newborn's age at the time of death (in days).`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (6x question|constraint_message): standardize neonatal age upper bound message. (BT note: Strict '<' ('కంటే తక్కువ సంఖ్యను' = less than).)

### M92. `question / Id10274_b / constraint_message`
- **Item:** `question / Id10274_b / constraint_message`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If response was greater than 30 days, ask respondent to report time in months`
- **Previous Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువైతే, సమాధానమిచ్చే వ్యక్తిని ఆ సమయాన్ని నెలల్లో చెప్పమని అడగండి`
- **Blind Back-Translation (Before):** `If the answer is more than 30 days, ask the respondent to state that time in months`
- **Corrected Text:** `సమాధానం 30 రోజుల కంటే ఎక్కువగా ఉంటే, సమయాన్ని నెలల్లో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి`
- **Verified Back-Translation (After):** `If the answer is more than 30 days, ask the respondent to state the time in months`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (11x question|constraint_message): standardize >30 days months prompt.

### M93. `question / Id10277 / hint`
- **Item:** `question / Id10277 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `బిడ్డ మరణించిన సమయంలో 1 సంవత్సరం కంటే తక్కువ వయస్సు ఉన్నట్లయితే మాత్రమే ఈ ప్రశ్న అడగాలి.`
- **Blind Back-Translation (Before):** `This question should be asked only if the baby was less than 1 year of age at the time of death.`
- **Corrected Text:** `బిడ్డ మరణించిన సమయంలో వయస్సు 1 సంవత్సరం కంటే తక్కువగా ఉన్నట్లయితే మాత్రమే ఈ ప్రశ్నను అడగాలి.`
- **Verified Back-Translation (After):** `This question should be asked only if the child's age at the time of death was less than 1 year.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (7x question|hint): standardize '< 1 year old' instruction phrasing. (BT note: Slight wording variant from Id10271-Id10273 and Id10281-Id10283.)

### M94. `question / Id10281 / hint`
- **Item:** `question / Id10281 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `బిడ్డ మరణించినప్పుడు దాని వయస్సు 1 సంవత్సరం కంటే తక్కువగా ఉంటేనే ఈ ప్రశ్న అడగాలి.`
- **Blind Back-Translation (Before):** `This question should be asked only if the baby's age when it died was less than 1 year.`
- **Corrected Text:** `బిడ్డ మరణించిన సమయంలో వయస్సు 1 సంవత్సరం కంటే తక్కువగా ఉన్నట్లయితే మాత్రమే ఈ ప్రశ్నను అడగాలి.`
- **Verified Back-Translation (After):** `This question should be asked only if the child's age at the time of death was less than 1 year.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (7x question|hint): standardize '< 1 year old' instruction phrasing. (BT note: Slight wording variant from Id10271-Id10273 and Id10277.)

### M95. `question / Id10282 / hint`
- **Item:** `question / Id10282 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `బిడ్డ మరణించినప్పుడు దాని వయస్సు 1 సంవత్సరం కంటే తక్కువగా ఉంటేనే ఈ ప్రశ్న అడగాలి.`
- **Blind Back-Translation (Before):** `This question should be asked only if the baby's age when it died was less than 1 year.`
- **Corrected Text:** `బిడ్డ మరణించిన సమయంలో వయస్సు 1 సంవత్సరం కంటే తక్కువగా ఉన్నట్లయితే మాత్రమే ఈ ప్రశ్నను అడగాలి.`
- **Verified Back-Translation (After):** `This question should be asked only if the child's age at the time of death was less than 1 year.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (7x question|hint): standardize '< 1 year old' instruction phrasing.

### M96. `question / Id10283 / hint`
- **Item:** `question / Id10283 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `బిడ్డ మరణించినప్పుడు దాని వయస్సు 1 సంవత్సరం కంటే తక్కువగా ఉంటేనే ఈ ప్రశ్న అడగాలి.`
- **Blind Back-Translation (Before):** `This question should be asked only if the baby's age when it died was less than 1 year.`
- **Corrected Text:** `బిడ్డ మరణించిన సమయంలో వయస్సు 1 సంవత్సరం కంటే తక్కువగా ఉన్నట్లయితే మాత్రమే ఈ ప్రశ్నను అడగాలి.`
- **Verified Back-Translation (After):** `This question should be asked only if the child's age at the time of death was less than 1 year.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (7x question|hint): standardize '< 1 year old' instruction phrasing.

### M97. `question / Id10327 / hint`
- **Item:** `question / Id10327 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The last 3 months of pregnancy refers to the 7th-9th months of a full term pregnancy.`
- **Previous Text:** `గర్భధారణ చివరి 3 నెలలు అంటే నెలలు నిండిన గర్భధారణలోని 7 నుండి 9వ నెలలను సూచిస్తుంది.`
- **Blind Back-Translation (Before):** `The last 3 months of pregnancy refers to months 7 to 9 of a full-term pregnancy.`
- **Corrected Text:** `గర్భధారణ చివరి 3 నెలలు అంటే పూర్తి కాల గర్భధారణలోని 7వ నుండి 9వ నెలలను సూచిస్తుంది.`
- **Verified Back-Translation (After):** `The last 3 months of pregnancy refers to the 7th to 9th months of a full-term pregnancy.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (3x question|hint): standardize 7th-9th months of full-term pregnancy note. (BT note: Slight wording variant ('నెలలు నిండిన గర్భధారణలోని 7 నుండి 9వ నెలలను') vs Id10323/Id10324 ('పూర్తి కాల గర్భధారణ యొక్క 7వ నుండి 9వ నెలలను').)

### M98. `question / Id10323 / hint`
- **Item:** `question / Id10323 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The last 3 months of pregnancy refers to the 7th-9th months of a full term pregnancy.`
- **Previous Text:** `గర్భధారణ చివరి 3 నెలలు అంటే పూర్తి కాల గర్భధారణ యొక్క 7వ నుండి 9వ నెలలను సూచిస్తుంది.`
- **Blind Back-Translation (Before):** `The last 3 months of pregnancy refers to the 7th to 9th months of a full-term pregnancy.`
- **Corrected Text:** `గర్భధారణ చివరి 3 నెలలు అంటే పూర్తి కాల గర్భధారణలోని 7వ నుండి 9వ నెలలను సూచిస్తుంది.`
- **Verified Back-Translation (After):** `The last 3 months of pregnancy refers to the 7th to 9th months of a full-term pregnancy.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (3x question|hint): standardize 7th-9th months of full-term pregnancy note.

### M99. `question / Id10324 / hint`
- **Item:** `question / Id10324 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The last 3 months of pregnancy refers to the 7th-9th months of a full term pregnancy.`
- **Previous Text:** `గర్భధారణ చివరి 3 నెలలు అంటే పూర్తి కాల గర్భధారణ యొక్క 7వ నుండి 9వ నెలలను సూచిస్తుంది.`
- **Blind Back-Translation (Before):** `The last 3 months of pregnancy refers to the 7th to 9th months of a full-term pregnancy.`
- **Corrected Text:** `గర్భధారణ చివరి 3 నెలలు అంటే పూర్తి కాల గర్భధారణలోని 7వ నుండి 9వ నెలలను సూచిస్తుంది.`
- **Verified Back-Translation (After):** `The last 3 months of pregnancy refers to the 7th to 9th months of a full-term pregnancy.`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (3x question|hint): standardize 7th-9th months of full-term pregnancy note.

### M100. `question / Id10342 / label`
- **Item:** `question / Id10342 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10342) Was the delivery normal vaginal, without forceps or vacuum?`
- **Previous Text:** `(Id10342) ప్రసవం ఫోర్సెప్స్ లేదా వాక్యూమ్ లేకుండా సాధారణ యోని ప్రసవమా?`
- **Blind Back-Translation (Before):** `(Id10342) Was the delivery a normal vaginal delivery without forceps or vacuum?`
- **Corrected Text:** `(Id10342) ప్రసవం ఫోర్సెప్స్ (పటకారు) లేదా వాక్యూమ్ (సక్షన్ పంపు) లేకుండా జరిగిన సాధారణ యోని ప్రసవమా?`
- **Verified Back-Translation (After):** `(Id10342) Was the delivery a normal vaginal delivery without forceps (tongs) or vacuum (suction pump)?`
- **Clinical / Verbal Autopsy Rationale:** Add Say-It-Aloud gloss for forceps/vacuum and unify with Id10387|label. (BT note: Transliterates ఫోర్సెప్స్ and వాక్యూమ్ without native Say-It-Aloud gloss.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M101. `question / Id10343 / label`
- **Item:** `question / Id10343 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10343) Was the delivery vaginal, with forceps or vacuum?`
- **Previous Text:** `(Id10343) ప్రసవం ఫోర్సెప్స్ లేదా వాక్యూమ్ ఉపయోగించి చేసిన యోని ప్రసవమా?`
- **Blind Back-Translation (Before):** `(Id10343) Was the delivery a vaginal delivery performed using forceps or vacuum?`
- **Corrected Text:** `(Id10343) ప్రసవం ఫోర్సెప్స్ (పటకారు) లేదా వాక్యూమ్ (సక్షన్ పంపు) ఉపయోగించి జరిగిన యోని ప్రసవమా?`
- **Verified Back-Translation (After):** `(Id10343) Was the delivery a vaginal delivery using forceps (tongs) or vacuum (suction pump)?`
- **Clinical / Verbal Autopsy Rationale:** Add Say-It-Aloud gloss for forceps/vacuum and unify with Id10388|label. (BT note: Transliterates ఫోర్సెప్స్ and వాక్యూమ్ without native gloss.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M102. `question / Id10319 / hint`
- **Item:** `question / Id10319 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `తెలియకపోతే, "99" నమోదు చేయండి. నిరాకరిస్తే, "88" నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If unknown, enter "99". If refused, enter "88".`
- **Corrected Text:** `తెలియకపోతే, "99" అని నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే, "88" అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If unknown, enter "99". If they refuse to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (2x question|hint): standardize 99/88 coding note with canonical 'నిరాకరిస్తే'.

### M103. `question / Id10363 / hint`
- **Item:** `question / Id10363 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Show photos if available. This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `ఫోటోలు అందుబాటులో ఉంటే చూపించండి. పిల్లవాడు మరణించిన సమయానికి 1 సంవత్సరం కంటే తక్కువ వయస్సు ఉంటేనే ఈ ప్రశ్న అడగాలి.`
- **Blind Back-Translation (Before):** `Show photos if available. This question should be asked only if the child was less than 1 year of age at the time of death.`
- **Corrected Text:** `ఫోటోలు అందుబాటులో ఉంటే చూపించండి. బిడ్డ మరణించిన సమయంలో వయస్సు 1 సంవత్సరం కంటే తక్కువగా ఉన్నట్లయితే మాత్రమే ఈ ప్రశ్నను అడగాలి.`
- **Verified Back-Translation (After):** `Show photos if available. This question should be asked only if the child's age at the time of death was less than 1 year.`
- **Clinical / Verbal Autopsy Rationale:** Neutralize masculine 'పిల్లవాడు' -> 'బిడ్డ' and align '< 1 year old' instruction across both items.

### M104. `question / Id10365 / hint`
- **Item:** `question / Id10365 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Show photos if available. This question should be asked only if the child was less than 1 year old when it died.`
- **Previous Text:** `ఫోటోలు అందుబాటులో ఉంటే చూపించండి. పిల్లవాడు మరణించిన సమయానికి 1 సంవత్సరం కంటే తక్కువ వయస్సు ఉంటేనే ఈ ప్రశ్న అడగాలి.`
- **Blind Back-Translation (Before):** `Show photos if available. This question should be asked only if the child was less than 1 year of age at the time of death.`
- **Corrected Text:** `ఫోటోలు అందుబాటులో ఉంటే చూపించండి. బిడ్డ మరణించిన సమయంలో వయస్సు 1 సంవత్సరం కంటే తక్కువగా ఉన్నట్లయితే మాత్రమే ఈ ప్రశ్నను అడగాలి.`
- **Verified Back-Translation (After):** `Show photos if available. This question should be asked only if the child's age at the time of death was less than 1 year.`
- **Clinical / Verbal Autopsy Rationale:** Neutralize masculine 'పిల్లవాడు' -> 'బిడ్డ' and align '< 1 year old' instruction across both items.

### M105. `question / Id10387 / label`
- **Item:** `question / Id10387 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10387) Was the delivery normal vaginal, without forceps or vacuum?`
- **Previous Text:** `(Id10387) ఫోర్సెప్స్ లేదా వాక్యూమ్ పరికరాలు లేకుండా సాధారణ యోని ప్రసవం జరిగిందా?`
- **Blind Back-Translation (Before):** `(Id10387) Did a normal vaginal delivery take place without forceps or vacuum instruments?`
- **Corrected Text:** `(Id10387) ప్రసవం ఫోర్సెప్స్ (పటకారు) లేదా వాక్యూమ్ (సక్షన్ పంపు) లేకుండా జరిగిన సాధారణ యోని ప్రసవమా?`
- **Verified Back-Translation (After):** `(Id10387) Was the delivery a normal vaginal delivery without forceps (tongs) or vacuum (suction pump)?`
- **Clinical / Verbal Autopsy Rationale:** Add Say-It-Aloud gloss for forceps/vacuum and unify with Id10342|label. (BT note: Transliterates ఫోర్సెప్స్ and వాక్యూమ్ without descriptive Say-It-Aloud gloss.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M106. `question / Id10388 / label`
- **Item:** `question / Id10388 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10388) Was the delivery vaginal, with forceps or vacuum?`
- **Previous Text:** `(Id10388) ప్రసవం ఫోర్సెప్స్ లేదా వాక్యూమ్ ఉపయోగించి యోని ద్వారా జరిగిందా?`
- **Blind Back-Translation (Before):** `(Id10388) Did the delivery take place vaginally using forceps or vacuum?`
- **Corrected Text:** `(Id10388) ప్రసవం ఫోర్సెప్స్ (పటకారు) లేదా వాక్యూమ్ (సక్షన్ పంపు) ఉపయోగించి జరిగిన యోని ప్రసవమా?`
- **Verified Back-Translation (After):** `(Id10388) Was the delivery a vaginal delivery using forceps (tongs) or vacuum (suction pump)?`
- **Clinical / Verbal Autopsy Rationale:** Add Say-It-Aloud gloss for forceps/vacuum and unify with Id10343|label. (BT note: Transliterates ఫోర్సెప్స్ and వాక్యూమ్ without descriptive gloss.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M107. `question / Id10389 / label`
- **Item:** `question / Id10389 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10389) Was the delivery a Caesarean section?`
- **Previous Text:** `(Id10389) ప్రసవం సిజేరియన్ సెక్షన్ ద్వారా జరిగిందా?`
- **Blind Back-Translation (Before):** `(Id10389) Did the delivery take place by Caesarean section?`
- **Corrected Text:** `(Id10389) ఆ ప్రసవం సిజేరియన్ సెక్షన్ (ఆపరేషన్) ద్వారా జరిగిందా?`
- **Verified Back-Translation (After):** `(Id10389) Did that delivery take place via Caesarean section (operation)?`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification with Id10344|label.

### M108. `question / Id10414 / constraint_message`
- **Item:** `question / Id10414 / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `సిగరెట్లు లేదా పైపును ఎంచుకుని, అదే సమయంలో "వారు పొగాకు తాగారా?" అనే ప్రశ్నకు "కాదు" అని ఎంచుకోవడం కుదరదు. దయచేసి వెనక్కి వెళ్లి మీ ఎంపికలను సరిదిద్దండి.`
- **Blind Back-Translation (Before):** `It is not possible to select cigarettes or pipe while at the same time selecting "No" ("కాదు") for the question "Did they smoke tobacco?" ("వారు పొగాకు తాగారా?"). Please go back and correct your selections.`
- **Corrected Text:** `సిగరెట్లు లేదా పైప్ (పొగతాగే పైపు) ఎంచుకుని, అదే సమయంలో "వారు ఎప్పుడైనా పొగాకు తాగారా?" అనే ప్రశ్నకు "లేదు" అని ఎంచుకోవడం సాధ్యం కాదు. దయచేసి వెనక్కి వెళ్లి మీ ఎంపికలను సరిచేయండి.`
- **Verified Back-Translation (After):** `It is not possible to select cigarettes or pipe (smoking pipe) and at the same time select "No" to the question "Did they ever smoke tobacco?". Please go back and correct your selections.`
- **Clinical / Verbal Autopsy Rationale:** Align quoted 'Id10413' label ('వారు ఎప్పుడైనా పొగాకు తాగారా?') and canonical 'లేదు' choice, and unify 3x constraint_message (Id10414/10414_a/10414_b). (BT note: Check exact parity with Id10413 question label ('వారు ఎప్పుడైనా పొగాకు తాగారా?' vs 'వారు పొగాకు తాగారా?') and 'No' choice ('కాదు' vs 'లేదు').)

### M109. `question / Id10414_a / constraint_message`
- **Item:** `question / Id10414_a / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `సిగరెట్లు లేదా పైపును ఎంచుకుని, అదే సమయంలో "వారు పొగాకు తాగారా?" అనే ప్రశ్నకు "కాదు" అని ఎంచుకోవడం కుదరదు. దయచేసి వెనక్కి వెళ్లి మీ ఎంపికలను సరిదిద్దండి.`
- **Blind Back-Translation (Before):** `It is not possible to select cigarettes or pipe while at the same time selecting "No" ("కాదు") for the question "Did they smoke tobacco?" ("వారు పొగాకు తాగారా?"). Please go back and correct your selections.`
- **Corrected Text:** `సిగరెట్లు లేదా పైప్ (పొగతాగే పైపు) ఎంచుకుని, అదే సమయంలో "వారు ఎప్పుడైనా పొగాకు తాగారా?" అనే ప్రశ్నకు "లేదు" అని ఎంచుకోవడం సాధ్యం కాదు. దయచేసి వెనక్కి వెళ్లి మీ ఎంపికలను సరిచేయండి.`
- **Verified Back-Translation (After):** `It is not possible to select cigarettes or pipe (smoking pipe) and at the same time select "No" to the question "Did they ever smoke tobacco?". Please go back and correct your selections.`
- **Clinical / Verbal Autopsy Rationale:** Align quoted 'Id10413' label ('వారు ఎప్పుడైనా పొగాకు తాగారా?') and canonical 'లేదు' choice, and unify 3x constraint_message (Id10414/10414_a/10414_b). (BT note: Identical to Id10414|constraint_message.)

### M110. `question / Id10414_b / constraint_message`
- **Item:** `question / Id10414_b / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select cigarettes or pipe and "no" to "Did (s)he smoke tobacco?". Please go back and correct the selections.`
- **Previous Text:** `సిగరెట్లు లేదా పైపును ఎంచుకుని, అదే సమయంలో "ఆయన/ఆమె పొగాకు తాగేవారా?" అనే ప్రశ్నకు "లేదు" అని ఎంచుకోవడం సాధ్యం కాదు. దయచేసి వెనక్కి వెళ్లి మీ ఎంపికలను సరిచేయండి.`
- **Blind Back-Translation (Before):** `It is not possible to select cigarettes or pipe while at the same time selecting "No" ("లేదు") for the question "Did he/she use to smoke tobacco?" ("ఆయన/ఆమె పొగాకు తాగేవారా?"). Please go back and correct your selections.`
- **Corrected Text:** `సిగరెట్లు లేదా పైప్ (పొగతాగే పైపు) ఎంచుకుని, అదే సమయంలో "వారు ఎప్పుడైనా పొగాకు తాగారా?" అనే ప్రశ్నకు "లేదు" అని ఎంచుకోవడం సాధ్యం కాదు. దయచేసి వెనక్కి వెళ్లి మీ ఎంపికలను సరిచేయండి.`
- **Verified Back-Translation (After):** `It is not possible to select cigarettes or pipe (smoking pipe) and at the same time select "No" to the question "Did they ever smoke tobacco?". Please go back and correct your selections.`
- **Clinical / Verbal Autopsy Rationale:** Align quoted 'Id10413' label ('వారు ఎప్పుడైనా పొగాకు తాగారా?') and canonical 'లేదు' choice, and unify 3x constraint_message (Id10414/10414_a/10414_b). (BT note: Differs in wording and quoted 'No' ("లేదు" vs "కాదు") from Id10414 and Id10414_a constraint messages!)

### M111. `question / Id10070 / hint`
- **Item:** `question / Id10070 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `ఈ సమాచారం అందుబాటులో లేకపోతే “-“ అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If this information is not available, enter “-“.`
- **Corrected Text:** `ఈ సమాచారం అందుబాటులో లేకపోతే “-” అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If this information is not available, enter “-”.`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed opening curly quote pair '“-“' -> '“-”' and unify 3x question|hint.

### M112. `question / Id10072 / hint`
- **Item:** `question / Id10072 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter a “-“ if this information is not available.`
- **Previous Text:** `ఈ సమాచారం అందుబాటులో లేకపోతే “-“ అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If this information is not available, enter “-“.`
- **Corrected Text:** `ఈ సమాచారం అందుబాటులో లేకపోతే “-” అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If this information is not available, enter “-”.`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed opening curly quote pair '“-“' -> '“-”' and unify 3x question|hint.

### M113. `question / Id10466 / guidance_hint`
- **Item:** `question / Id10466 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Copy the cause from the second line of the death certificate if there is one listed as well as its duration.</span>`
- **Previous Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రం యొక్క రెండవ లైన్‌లో ఏదైనా కారణం మరియు దాని వ్యవధి పేర్కొనబడి ఉంటే, వాటిని చూసి రాయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If any cause and its duration are mentioned on the second line of the death certificate, copy them.</span>`
- **Corrected Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలోని రెండవ లైనులో ఏదైనా కారణం మరియు అది ఎంతకాలం ఉందో రాసి ఉంటే, దాన్ని ఇక్కడ రాయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If any cause and how long it was present are written on the second line of the death certificate, write it here.</span>`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (Id10466/Id10467 guidance_hint).

### M114. `question / Id10467 / guidance_hint`
- **Item:** `question / Id10467 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Copy the cause from the second line of the death certificate if there is one listed as well as its duration.</span>`
- **Previous Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలో రెండవ లైనులో ఏదైనా కారణం మరియు అది ఎంతకాలం ఉందో రాసి ఉంటే, దాన్ని ఇక్కడ రాయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If any cause and how long it lasted are written on the second line of the death certificate, write it here.</span>`
- **Corrected Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలోని రెండవ లైనులో ఏదైనా కారణం మరియు అది ఎంతకాలం ఉందో రాసి ఉంటే, దాన్ని ఇక్కడ రాయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If any cause and how long it was present are written on the second line of the death certificate, write it here.</span>`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (Id10466/Id10467 guidance_hint).

### M115. `question / Id10472 / guidance_hint`
- **Item:** `question / Id10472 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">List any contributing causes recorded in Part II of the death certificate.</span>`
- **Previous Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలోని పార్ట్ II లో నమోదు చేసిన ఇతర దోహదపడే కారణాలను రాయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Write other contributing causes recorded in Part II of the death certificate.</span>`
- **Corrected Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలోని పార్ట్ 2 లో నమోదు చేసిన ఇతర దోహదపడే కారణాలను రాయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Write the other contributing causes recorded in Part 2 of the death certificate.</span>`
- **Clinical / Verbal Autopsy Rationale:** Align MCCOD Part 2 notation with labels ('పార్ట్ 2') across Id10472/Id10473 guidance_hint.

### M116. `question / Id10473 / guidance_hint`
- **Item:** `question / Id10473 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">List any contributing causes recorded in Part II of the death certificate.</span>`
- **Previous Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలోని పార్ట్ II లో నమోదు చేసిన ఇతర దోహదపడే కారణాలను రాయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Write other contributing causes recorded in Part II of the death certificate.</span>`
- **Corrected Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలోని పార్ట్ 2 లో నమోదు చేసిన ఇతర దోహదపడే కారణాలను రాయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Write the other contributing causes recorded in Part 2 of the death certificate.</span>`
- **Clinical / Verbal Autopsy Rationale:** Align MCCOD Part 2 notation with labels ('పార్ట్ 2') across Id10472/Id10473 guidance_hint.

### M117. `choice / sas05/8 / label`
- **Item:** `choice / sas05/8 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Others`
- **Previous Text:** `ఇతరమైనవి`
- **Blind Back-Translation (Before):** `Others`
- **Corrected Text:** `ఇతరాలు`
- **Verified Back-Translation (After):** `Others`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (4x choice|label): standardize 'Others' to canonical 'ఇతరాలు'. (BT note: ఇతరమైనవి (another Rule #33 variant for 'Other' vs ఇతర / ఇతరాలు).)

### M118. `choice / select_502/wheezing / label`
- **Item:** `choice / select_502/wheezing / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Wheezing`
- **Previous Text:** `పిల్లికూతలు`
- **Blind Back-Translation (Before):** `Wheezing`
- **Corrected Text:** `పిల్లికూతలు (వీజింగ్/శ్వాసలో పిల్లికూతలు)`
- **Verified Back-Translation (After):** `Wheezing / whistling sounds (wheezing / whistling sounds in breath)`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (2x choice|label): standardize 'Wheezing' to canonical 'పిల్లికూతలు (వీజింగ్/శ్వాసలో పిల్లికూతలు)'. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M119. `choice / units_4/ref / label`
- **Item:** `choice / units_4/ref / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Refused to answer`
- **Previous Text:** `సమాధానం ఇవ్వడానికి నిరాకరించారు`
- **Blind Back-Translation (Before):** `Refused to give an answer`
- **Corrected Text:** `సమాధానం చెప్పడానికి నిరాకరించారు`
- **Verified Back-Translation (After):** `Refused to give an answer`
- **Clinical / Verbal Autopsy Rationale:** Rule #33 repeated-template unification (39x choice|label): standardize 'Refused to answer' to canonical 'సమాధానం చెప్పడానికి నిరాకరించారు'. (BT note: సమాధానం ఇవ్వడానికి నిరాకరించారు (Rule #33 variant vs చెప్పడానికి).)

### M120. `choice / select_2/undetermined / label`
- **Item:** `choice / select_2/undetermined / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Ambiguous/Intersex`
- **Previous Text:** `అస్పష్టమైనది/ఇంటర్‌సెక్స్`
- **Blind Back-Translation (Before):** `Ambiguous/Intersex`
- **Corrected Text:** `అస్పష్టమైన లింగం (పుట్టుకతో లింగ భేదాలు స్పష్టంగా లేనిది)`
- **Verified Back-Translation (After):** `Ambiguous/unclear sex (where sex differences are not clear from birth)`
- **Clinical / Verbal Autopsy Rationale:** Opaque bare phonetic transliteration `'ఇంటర్‌సెక్స్'` for `'Ambiguous/Intersex'` without Telugu explanation. (BT note: Transliterates 'Intersex' as ఇంటర్‌సెక్స్.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M121. `choice / select_58/dry / label`
- **Item:** `choice / select_58/dry / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Dry`
- **Previous Text:** `ఎండాకాలం`
- **Blind Back-Translation (Before):** `Summer / hot season`
- **Corrected Text:** `పొడి కాలం`
- **Verified Back-Translation (After):** `Dry season`
- **Clinical / Verbal Autopsy Rationale:** Season narrowing: translates `'Dry'` season as `'ఎండాకాలం'` ('summer' only), omitting dry winter months; align with `Id10004|guidance_hint` (`'పొడి కాలం'`). (BT note: ఎండాకాలం means 'summer / hot sunny season' specifically (excluding dry winter శీతాకాలం, vs general 'dry season' పొడి కాలం).) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M122. `choice / SOCIAL_GROUP/obc / label`
- **Item:** `choice / SOCIAL_GROUP/obc / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Other Backward Class (OBC)`
- **Previous Text:** `ఇతర వెనుకబడిన తరగతి (OBC)`
- **Blind Back-Translation (Before):** `Other Backward Class (OBC)`
- **Corrected Text:** `ఇతర వెనుకబడిన తరగతి (ఓబీసీ)`
- **Verified Back-Translation (After):** `Other Backward Class (OBC)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `OBC` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin '(OBC)'.)

### M123. `choice / SOCIAL_GROUP/sc / label`
- **Item:** `choice / SOCIAL_GROUP/sc / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Scheduled Caste (SC)`
- **Previous Text:** `షెడ్యూల్డ్ కులం (SC)`
- **Blind Back-Translation (Before):** `Scheduled Caste (SC)`
- **Corrected Text:** `షెడ్యూల్డ్ కులం (ఎస్సీ)`
- **Verified Back-Translation (After):** `Scheduled Caste (SC)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `SC` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin '(SC)'.)

### M124. `choice / SOCIAL_GROUP/st / label`
- **Item:** `choice / SOCIAL_GROUP/st / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Scheduled Tribe (ST), including PVTG`
- **Previous Text:** `షెడ్యూల్డ్ తెగ (ST), PVTGతో సహా`
- **Blind Back-Translation (Before):** `Scheduled Tribe (ST), including PVTG`
- **Corrected Text:** `షెడ్యూల్డ్ తెగ (ఎస్టీ), ప్రత్యేకంగా దుర్బల గిరిజన సమూహాలు (పీవీటీజీ) తో సహా`
- **Verified Back-Translation (After):** `Scheduled Tribe (ST), including Particularly Vulnerable Tribal Groups (PVTG)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ST, PVTG` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin '(ST)' and 'PVTG'.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M125. `choice / RESIDENCE_TYPE/urban_slum / label`
- **Item:** `choice / RESIDENCE_TYPE/urban_slum / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Urban slum or informal settlement`
- **Previous Text:** `పట్టణ మురికివాడ లేదా తాత్కాలిక నివాసం`
- **Blind Back-Translation (Before):** `Urban slum or temporary settlement`
- **Corrected Text:** `పట్టణ మురికివాడ లేదా అనధికారిక నివాస ప్రాంతం`
- **Verified Back-Translation (After):** `Urban slum or informal residential area`
- **Clinical / Verbal Autopsy Rationale:** Semantic shift on informal settlement: translates `'informal settlement'` as `'తాత్కాలిక నివాసం'` ('temporary residence') instead of `'అనధికారిక నివాసం'`. (BT note: తాత్కాలిక నివాసం means 'temporary residence/dwelling' (rather than 'informal settlement' అనధికారిక నివాసం).) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M126. `choice / select_25/home-maker / label`
- **Item:** `choice / select_25/home-maker / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Home-maker`
- **Previous Text:** `గృహిణి`
- **Blind Back-Translation (Before):** `Housewife / Female homemaker`
- **Corrected Text:** `ఇంటి పనులు చేసేవారు / గృహ నిర్వహణ`
- **Verified Back-Translation (After):** `Person doing household chores / Home management`
- **Clinical / Verbal Autopsy Rationale:** Female-only term: `'గృహిణి'` ('housewife') excludes male homemakers; prefer gender-neutral `'ఇంటి పనులు చేసేవారు / గృహ నిర్వహణ'`. (BT note: గృహిణి is specifically female ('housewife').) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M127. `choice / VULNERABLE_GROUP/poverty_programme / label`
- **Item:** `choice / VULNERABLE_GROUP/poverty_programme / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Enrolled in the national poverty or food-security programme (AAY or priority household ration card)`
- **Previous Text:** `జాతీయ పేదరిక లేదా ఆహార భద్రతా పథకంలో నమోదైనవారు (AAY లేదా ప్రాధాన్యత కుటుంబ రేషన్ కార్డు)`
- **Blind Back-Translation (Before):** `Enrolled in national poverty or food security scheme (AAY or priority household ration card)`
- **Corrected Text:** `జాతీయ పేదరిక లేదా ఆహార భద్రతా పథకంలో నమోదైనవారు (అంత్యోదయ అన్న యోజన లేదా ప్రాధాన్యత కుటుంబ రేషన్ కార్డు)`
- **Verified Back-Translation (After):** `Those enrolled in a national poverty or food security scheme (Antyodaya Anna Yojana or Priority Household ration card)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `AAY` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin 'AAY'.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M128. `choice / HEALTH_COVERAGE/government_scheme / label`
- **Item:** `choice / HEALTH_COVERAGE/government_scheme / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `A government health scheme (Ayushman Bharat PM-JAY or a state scheme)`
- **Previous Text:** `ప్రభుత్వ ఆరోగ్య పథకం (ఆయుష్మాన్ భారత్ PM-JAY లేదా రాష్ట్ర పథకం)`
- **Blind Back-Translation (Before):** `Government health scheme (Ayushman Bharat PM-JAY or state scheme)`
- **Corrected Text:** `ప్రభుత్వ ఆరోగ్య పథకం (ఆయుష్మాన్ భారత్ పీఎం-జేఏవై లేదా రాష్ట్ర పథకం)`
- **Verified Back-Translation (After):** `Government health scheme (Ayushman Bharat PM-JAY or state scheme)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `PM-JAY` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin 'PM-JAY'.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M129. `choice / select_520/clear / label`
- **Item:** `choice / select_520/clear / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Clear (normal)`
- **Previous Text:** `స్వచ్ఛంగా (సాధారణంగా)`
- **Blind Back-Translation (Before):** `Clear (normal)`
- **Corrected Text:** `తేటగా (సాధారణంగా)`
- **Verified Back-Translation (After):** `Clear (normal/usual)`
- **Clinical / Verbal Autopsy Rationale:** Semantic inaccuracy on clear amniotic fluid: translates `'Clear (normal)'` as `'స్వచ్ఛంగా (సాధారణంగా)'` ('purely/cleanly') instead of `'తేటగా (సాధారణంగా)'` (compare `Id10385|guidance_hint` `'నిర్మలంగా'`). [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M130. `choice / sas01/5 / label`
- **Item:** `choice / sas01/5 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Employee based(ESI/CGHS/Others)`
- **Previous Text:** `ఉద్యోగుల ఆధారిత (ESI/CGHS/ఇతరాలు)`
- **Blind Back-Translation (Before):** `Employee-based (ESI/CGHS/others)`
- **Corrected Text:** `ఉద్యోగుల ఆధారిత (ఈఎస్ఐ/సీజీహెచ్ఎస్/ఇతరాలు)`
- **Verified Back-Translation (After):** `Employee-based (ESI/CGHS/Others)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ESI/CGHS/` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin 'ESI/CGHS'.)

### M131. `choice / sas04/2 / label`
- **Item:** `choice / sas04/2 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `HCF`
- **Previous Text:** `ఆరోగ్య కేంద్రం (HCF)`
- **Blind Back-Translation (Before):** `Health center (HCF)`
- **Corrected Text:** `ఆరోగ్య కేంద్రం లేదా ఆసుపత్రి`
- **Verified Back-Translation (After):** `Health centre or hospital`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HCF` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains raw Latin '(HCF)'.)

### M132. `question / Interviewer / label`
- **Item:** `question / Interviewer / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `VA interviewer`
- **Previous Text:** `VA ఇంటర్వ్యూయర్`
- **Blind Back-Translation (Before):** `VA Interviewer`
- **Corrected Text:** `వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్`
- **Verified Back-Translation (After):** `Verbal Autopsy Interviewer`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains raw Latin 'VA' without expansion/gloss.)

### M133. `question / presets / label`
- **Item:** `question / presets / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Preset HIV-Malaria mortality and season.`
- **Previous Text:** `ముందుగా నిర్ణయించిన HIV-మలేరియా మరణాలు మరియు కాలం.`
- **Blind Back-Translation (Before):** `Pre-determined HIV-malaria deaths (mortality) and season/period.`
- **Corrected Text:** `ముందుగా నిర్ణయించిన హెచ్‌ఐవి-మలేరియా మరణాల స్థాయి మరియు కాలం.`
- **Verified Back-Translation (After):** `Pre-determined HIV-malaria mortality level and season/period.`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIV-` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains raw Latin 'HIV'.)

### M134. `question / neonatal_childC / label`
- **Item:** `question / neonatal_childC / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Neonatal child questions part C`
- **Previous Text:** `నవజాత శిశువు, పిల్లల ప్రశ్నలు భాగం C`
- **Blind Back-Translation (Before):** `Newborn infant, child questions Part C`
- **Corrected Text:** `నవజాత శిశువు, పిల్లల ప్రశ్నలు భాగం సి`
- **Verified Back-Translation (After):** `Neonate, Child Questions Part C`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `C` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin 'C'.)

### M135. `question / neonatal_childA / label`
- **Item:** `question / neonatal_childA / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Neonatal child questions part A`
- **Previous Text:** `నవజాత శిశువు, పిల్లల ప్రశ్నలు భాగం A`
- **Blind Back-Translation (Before):** `Newborn infant, child questions Part A`
- **Corrected Text:** `నవజాత శిశువు, పిల్లల ప్రశ్నలు భాగం ఏ`
- **Verified Back-Translation (After):** `Neonate, Child Questions Part A`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `A` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin 'A'.)

### M136. `question / neonatal_childB / label`
- **Item:** `question / neonatal_childB / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(neonatal_childB) Neonatal child questions part B`
- **Previous Text:** `(neonatal_childB) నవజాత శిశువు, పిల్లల ప్రశ్నలు భాగం B`
- **Blind Back-Translation (Before):** `(neonatal_childB) Newborn infant, child questions Part B`
- **Corrected Text:** `(neonatal_childB) నవజాత శిశువు, పిల్లల ప్రశ్నలు భాగం బి`
- **Verified Back-Translation (After):** `(neonatal_childB) Neonate, Child Questions Part B`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `neonatal, childB, B` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Retains (neonatal_childB); contains Latin 'B'.)

### M137. `question / reachinghealthcare / label`
- **Item:** `question / reachinghealthcare / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Reaching health care facility (HCF)`
- **Previous Text:** `ఆరోగ్య కేంద్రం (HCF)కి చేరుకోవడం`
- **Blind Back-Translation (Before):** `Reaching a health center (HCF)`
- **Corrected Text:** `ఆరోగ్య కేంద్రం లేదా ఆసుపత్రికి చేరుకోవడం`
- **Verified Back-Translation (After):** `Reaching a health facility or hospital`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HCF` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains raw Latin '(HCF)'.)

### M138. `question / Id10010 / label`
- **Item:** `question / Id10010 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10010) [Name of VA interviewer]`
- **Previous Text:** `(Id10010) [VA ఇంటర్వ్యూయర్ పేరు]`
- **Blind Back-Translation (Before):** `(Id10010) [Name of VA interviewer]`
- **Corrected Text:** `(Id10010) [వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్ పేరు]`
- **Verified Back-Translation (After):** `(Id10010) [Verbal autopsy interviewer name]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains raw Latin 'VA' (inconsistent with Id10010a/b/c which transliterate వెర్బల్ ఆటాప్సీ).)

### M139. `question / Id10010c / label`
- **Item:** `question / Id10010c / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10010c) [ID of VA interviewer]`
- **Previous Text:** `(Id10010c) [వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్ ID]`
- **Blind Back-Translation (Before):** `(Id10010c) [Verbal Autopsy interviewer ID]`
- **Corrected Text:** `(Id10010c) [వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్ ఐడీ]`
- **Verified Back-Translation (After):** `(Id10010c) [Verbal autopsy interviewer ID]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ID` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains raw Latin 'ID'.)

### M140. `question / Id10002 / label`
- **Item:** `question / Id10002 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10002) [Is this a region of high HIV/AIDS mortality?]`
- **Previous Text:** `(Id10002) [ఇది హెచ్‌ఐవి/ఎయిడ్స్ (HIV/AIDS) మరణాలు ఎక్కువగా ఉండే ప్రాంతమా?]`
- **Blind Back-Translation (Before):** `(Id10002) [Is this an area where HIV/AIDS (HIV/AIDS) deaths are high?]`
- **Corrected Text:** `(Id10002) [ఈ ప్రాంతంలో హెచ్‌ఐవి/ఎయిడ్స్ మరణాల స్థాయి ఏమిటి?]`
- **Verified Back-Translation (After):** `(Id10002) [What is the HIV/AIDS mortality level in this area?]`
- **Clinical / Verbal Autopsy Rationale:** Yes/No polar question framing paired with categorical `High / Low / Very low` options + raw Latin: `'...మరణాలు ఎక్కువగా ఉండే ప్రాంతమా?'` asks a Yes/No question instead of a level question (`'...మరణాల స్థాయి ఏమిటి?'`), and retains raw `'(HIV/AIDS)'`. Retains raw English/Latin token(s) `HIV/AIDS` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Polar Yes/No framing ('...ఎక్కువగా ఉండే ప్రాంతమా?') paired with High/Low/Very low choices! Also contains Latin '(HIV/AIDS)'.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M141. `question / Id10003 / label`
- **Item:** `question / Id10003 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10003) [Is this a region of high malaria mortality?]`
- **Previous Text:** `(Id10003) [ఇది మలేరియా మరణాలు ఎక్కువగా ఉండే ప్రాంతమా?]`
- **Blind Back-Translation (Before):** `(Id10003) [Is this an area where malaria deaths are high?]`
- **Corrected Text:** `(Id10003) [ఈ ప్రాంతంలో మలేరియా మరణాల స్థాయి ఏమిటి?]`
- **Verified Back-Translation (After):** `(Id10003) [What is the malaria mortality level in this area?]`
- **Clinical / Verbal Autopsy Rationale:** Yes/No polar question framing paired with categorical `High / Low / Very low` options: `'...మరణాలు ఎక్కువగా ఉండే ప్రాంతమా?'` asks a Yes/No question instead of a level question (`'...మరణాల స్థాయి ఏమిటి?'`). (BT note: Polar Yes/No framing ('...ప్రాంతమా?') paired with High/Low/Very low choices.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M142. `question / Id10007 / label`
- **Item:** `question / Id10007 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10007) What is the full name of VA respondent?`
- **Previous Text:** `(Id10007) VA సమాధానమిచ్చే వ్యక్తి పూర్తి పేరు ఏమిటి?`
- **Blind Back-Translation (Before):** `(Id10007) What is the full name of the VA respondent?`
- **Corrected Text:** `(Id10007) వెర్బల్ ఆటాప్సీ సమాధానమిచ్చే వ్యక్తి పూర్తి పేరు ఏమిటి?`
- **Verified Back-Translation (After):** `(Id10007) What is the full name of the verbal autopsy respondent?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains raw Latin 'VA'.)

### M143. `question / Id10007a / label`
- **Item:** `question / Id10007a / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10007a) [What is the sex of VA respondent?]`
- **Previous Text:** `(Id10007a) [VA సమాధానమిచ్చే వ్యక్తి యొక్క లింగం ఏమిటి?]`
- **Blind Back-Translation (Before):** `(Id10007a) [What is the sex/gender of the VA respondent?]`
- **Corrected Text:** `(Id10007a) [వెర్బల్ ఆటాప్సీ సమాధానమిచ్చే వ్యక్తి లింగం ఏమిటి?]`
- **Verified Back-Translation (After):** `(Id10007a) [What is the sex/gender of the verbal autopsy respondent?]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains raw Latin 'VA'.)

### M144. `question / Id10007b / label`
- **Item:** `question / Id10007b / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10007b) What is the age of VA respondent?`
- **Previous Text:** `(Id10007b) VA సమాధానమిచ్చే వ్యక్తి వయస్సు ఎంత?`
- **Blind Back-Translation (Before):** `(Id10007b) What is the age of the VA respondent?`
- **Corrected Text:** `(Id10007b) వెర్బల్ ఆటాప్సీ సమాధానమిచ్చే వ్యక్తి వయస్సు ఎంత?`
- **Verified Back-Translation (After):** `(Id10007b) What is the age of the verbal autopsy respondent?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains raw Latin 'VA'.)

### M145. `question / abha_number / label`
- **Item:** `question / abha_number / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `ABHA number of the deceased (14 digits), if known`
- **Previous Text:** `తెలిసి ఉంటే, మరణించిన వ్యక్తి యొక్క ఆభా (ABHA) నంబర్ (14 అంకెలు)`
- **Blind Back-Translation (Before):** `If known, the deceased person's ABHA (ABHA) number (14 digits)`
- **Corrected Text:** `తెలిసి ఉంటే, మరణించిన వ్యక్తి యొక్క ఆభా నంబర్ (14 అంకెలు)`
- **Verified Back-Translation (After):** `If known, deceased person's ABHA number (14 digits)`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ABHA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin '(ABHA)'.)

### M146. `question / abha_address / label`
- **Item:** `question / abha_address / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `ABHA address of the deceased, if known`
- **Previous Text:** `మరణించిన వ్యక్తి యొక్క ఆభా (ABHA) చిరునామా, తెలిసినట్లయితే`
- **Blind Back-Translation (Before):** `The deceased person's ABHA (ABHA) address, if known`
- **Corrected Text:** `మరణించిన వ్యక్తి యొక్క ఆభా చిరునామా, తెలిసినట్లయితే`
- **Verified Back-Translation (After):** `Deceased person's ABHA address, if known`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ABHA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin '(ABHA)'.)

### M147. `question / isNeonatal1 / label`
- **Item:** `question / isNeonatal1 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The deceased person is a Neonate`
- **Previous Text:** `మరణించిన వ్యక్తి నవజాత శిశువు (పుట్టిన నెల లోపు బిడ్డ)`
- **Blind Back-Translation (Before):** `The deceased person is a newborn infant (baby under a month after birth)`
- **Corrected Text:** `మరణించిన వ్యక్తి నవజాత శిశువు (పుట్టిన 28 రోజుల లోపు బిడ్డ)`
- **Verified Back-Translation (After):** `Deceased person is a neonate (child within 28 days of birth)`
- **Clinical / Verbal Autopsy Rationale:** Imprecise neonatal threshold: `'(పుట్టిన నెల లోపు బిడ్డ)'` ('baby under a month after birth') blurs the strict `< 28` days (`0–27` days) WHO VA threshold (`'(పుట్టిన 28 రోజుల లోపు బిడ్డ)'`; compare `age_group/neonate`). (BT note: Says 'పుట్టిన నెల లోపు బిడ్డ' ('under a month after birth') instead of exact '< 28 days'!)

### M148. `question / isNeonatal2 / label`
- **Item:** `question / isNeonatal2 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The deceased person is a Neonate`
- **Previous Text:** `మరణించిన వ్యక్తి నవజాత శిశువు (పుట్టిన నెల లోపు బిడ్డ)`
- **Blind Back-Translation (Before):** `The deceased person is a newborn infant (baby under a month after birth)`
- **Corrected Text:** `మరణించిన వ్యక్తి నవజాత శిశువు (పుట్టిన 28 రోజుల లోపు బిడ్డ)`
- **Verified Back-Translation (After):** `Deceased person is a neonate (child within 28 days of birth)`
- **Clinical / Verbal Autopsy Rationale:** Imprecise neonatal threshold: `'(పుట్టిన నెల లోపు బిడ్డ)'` ('baby under a month after birth') blurs the strict `< 28` days (`0–27` days) WHO VA threshold (`'(పుట్టిన 28 రోజుల లోపు బిడ్డ)'`; compare `age_group/neonate`). (BT note: Says 'పుట్టిన నెల లోపు బిడ్డ' ('under a month') instead of '< 28 days'.)

### M149. `question / isNeonatal / label`
- **Item:** `question / isNeonatal / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `The deceased person is a Neonate`
- **Previous Text:** `మరణించిన వ్యక్తి నవజాత శిశువు (పుట్టిన నెల లోపు బిడ్డ)`
- **Blind Back-Translation (Before):** `The deceased person is a newborn infant (baby under a month after birth)`
- **Corrected Text:** `మరణించిన వ్యక్తి నవజాత శిశువు (పుట్టిన 28 రోజుల లోపు బిడ్డ)`
- **Verified Back-Translation (After):** `Deceased person is a neonate (child within 28 days of birth)`
- **Clinical / Verbal Autopsy Rationale:** Imprecise neonatal threshold: `'(పుట్టిన నెల లోపు బిడ్డ)'` ('baby under a month after birth') blurs the strict `< 28` days (`0–27` days) WHO VA threshold (`'(పుట్టిన 28 రోజుల లోపు బిడ్డ)'`; compare `age_group/neonate`). (BT note: Says 'పుట్టిన నెల లోపు బిడ్డ' ('under a month') instead of '< 28 days'.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M150. `question / notenarr / label`
- **Item:** `question / notenarr / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Some of the following questions may be repetetive or irrelevant to the respondent but they are very important in the COD assignment process.`
- **Previous Text:** `కింది ప్రశ్నలలో కొన్ని సమాధానమిచ్చే వ్యక్తికి మళ్లీ మళ్లీ అడిగినట్లుగా లేదా అసంబద్ధంగా అనిపించవచ్చు, కానీ మరణ కారణాన్ని (COD) నిర్ణయించే ప్రక్రియలో అవి చాలా ముఖ్యమైనవి.`
- **Blind Back-Translation (Before):** `Some of the following questions may seem repetitive or irrelevant to the respondent, but they are very important in the process of determining the cause of death (COD).`
- **Corrected Text:** `కింది ప్రశ్నలలో కొన్ని సమాధానమిచ్చే వ్యక్తికి మళ్లీ మళ్లీ అడిగినట్లుగా లేదా అసంబద్ధంగా అనిపించవచ్చు, కానీ మరణ కారణాన్ని నిర్ణయించే ప్రక్రియలో అవి చాలా ముఖ్యమైనవి.`
- **Verified Back-Translation (After):** `Some of the following questions may seem repetitive or irrelevant to the respondent, but they are very important in the process of determining the cause of death.`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COD` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains raw Latin '(COD)'.)

### M151. `question / Id10107 / label`
- **Item:** `question / Id10107 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10107) Did the baby stop being able to cry?`
- **Previous Text:** `(Id10107) బిడ్డ ఏడవడం ఆగిపోయిందా?`
- **Blind Back-Translation (Before):** `(Id10107) Did the baby stop crying?`
- **Corrected Text:** `(Id10107) బిడ్డ ఏడవగలగడం ఆగిపోయిందా (ఏడవలేకపోయిందా)?`
- **Verified Back-Translation (After):** `(Id10107) Did the baby stop being able to cry (become unable to cry)?`
- **Clinical / Verbal Autopsy Rationale:** Omitted modal `'being able to'`: `'బిడ్డ ఏడవడం ఆగిపోయిందా?'` asks 'Did the baby stop crying?' (which healthy babies do) instead of `'బిడ్డ ఏడవగలగడం ఆగిపోయిందా? / ఏడవలేకపోయిందా?'` ('stop being able to cry'). (BT note: ఏడవడం ఆగిపోయిందా? ('stop crying' rather than 'stop being able to cry' ఏడవలేకపోయిందా? — note healthy babies also 'stop crying'!).) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M152. `question / Id10125 / label`
- **Item:** `question / Id10125 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10125) Was there any diagnosis by a health professional of tuberculosis?`
- **Previous Text:** `(Id10125) ఆరోగ్య నిపుణులు ఎవరైనా క్షయ (టీబీ) వ్యాధి ఉన్నట్లు నిర్ధారించారా?`
- **Blind Back-Translation (Before):** `(Id10125) Did any health professionals diagnose tuberculosis (TB) disease?`
- **Corrected Text:** `(Id10125) మరణించిన వ్యక్తికి క్షయ (టీబీ) వ్యాధి ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10125) Did any health professional ever diagnose the deceased person as having tuberculosis (TB) disease?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`); omits `'ఎప్పుడైనా'` ('ever'). (BT note: Omits explicit referent ('in the deceased') and 'ever' (ఎప్పుడైనా).) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M153. `question / Id10126 / label`
- **Item:** `question / Id10126 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10126) Was an HIV test ever positive?`
- **Previous Text:** `(Id10126) ఎప్పుడైనా హెచ్ఐవి (HIV) పరీక్ష పాజిటివ్‌గా వచ్చిందా?`
- **Blind Back-Translation (Before):** `(Id10126) Did an HIV (HIV) test ever come back positive?`
- **Corrected Text:** `(Id10126) మరణించిన వ్యక్తికి హెచ్‌ఐవి పరీక్ష ఎప్పుడైనా పాజిటివ్‌గా వచ్చిందా?`
- **Verified Back-Translation (After):** `(Id10126) Did an HIV test ever come back positive for the deceased person?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`); retains raw Latin `'(HIV)'`. Retains raw English/Latin token(s) `HIV` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin '(HIV)'; omits explicit deceased referent.)

### M154. `question / Id10127 / label`
- **Item:** `question / Id10127 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10127) Was there any diagnosis by a health professional of AIDS?`
- **Previous Text:** `(Id10127) ఆరోగ్య నిపుణులు ఎవరైనా ఎయిడ్స్ (AIDS) ఉన్నట్లు నిర్ధారించారా?`
- **Blind Back-Translation (Before):** `(Id10127) Did any health professionals diagnose AIDS (AIDS)?`
- **Corrected Text:** `(Id10127) మరణించిన వ్యక్తికి ఎయిడ్స్ ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10127) Did any health professional ever diagnose the deceased person as having AIDS?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`); omits `'ఎప్పుడైనా'` ('ever'); retains raw Latin `'(AIDS)'`. Retains raw English/Latin token(s) `AIDS` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin '(AIDS)'; omits explicit deceased referent and 'ever'.)

### M155. `question / Id10482 / label`
- **Item:** `question / Id10482 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10482) Was there any diagnosis by a health professional of COVID-19?`
- **Previous Text:** `(Id10482) ఆరోగ్య నిపుణులు ఎవరైనా కోవిడ్-19 ఉన్నట్లు నిర్ధారించారా?`
- **Blind Back-Translation (Before):** `(Id10482) Did any health professionals diagnose COVID-19?`
- **Corrected Text:** `(Id10482) మరణించిన వ్యక్తికి కోవిడ్-19 ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10482) Did any health professional ever confirm/diagnose that the deceased person had COVID-19?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`); omits `'ఎప్పుడైనా'` ('ever'). (BT note: కోవిడ్-19; omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M156. `question / Id10483 / label`
- **Item:** `question / Id10483 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10483) Did s(h)e have a recent test for COVID-19?`
- **Previous Text:** `(Id10483) ఆయన/ఆమెకు ఇటీవల కోవిడ్-19 (COVID-19) పరీక్ష చేశారా?`
- **Blind Back-Translation (Before):** `(Id10483) Was a COVID-19 (COVID-19) test recently done for him/her?`
- **Corrected Text:** `(Id10483) మరణించిన వ్యక్తికి (ఆయన/ఆమెకు) ఇటీవల కోవిడ్-19 పరీక్ష చేశారా?`
- **Verified Back-Translation (After):** `(Id10483) Did the deceased person (he/she) recently have a COVID-19 test?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COVID-19` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains parenthetical Latin '(COVID-19)'.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M157. `question / Id10130 / label`
- **Item:** `question / Id10130 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10130) Was there any diagnosis by a health professional of dengue fever?`
- **Previous Text:** `(Id10130) ఆరోగ్య నిపుణులు ఎవరైనా డెంగ్యూ జ్వరం ఉన్నట్లు నిర్ధారించారా?`
- **Blind Back-Translation (Before):** `(Id10130) Did any health professionals diagnose dengue fever?`
- **Corrected Text:** `(Id10130) మరణించిన వ్యక్తికి డెంగ్యూ జ్వరం ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10130) Did any health professional ever diagnose the deceased person as having dengue fever?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`). (BT note: Omits explicit deceased referent.)

### M158. `question / Id10131 / label`
- **Item:** `question / Id10131 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10131) Was there any diagnosis by a health professional of measles?`
- **Previous Text:** `(Id10131) ఆరోగ్య నిపుణులు ఎవరైనా తట్టు ఉన్నట్లు నిర్ధారించారా?`
- **Blind Back-Translation (Before):** `(Id10131) Did any health professionals diagnose measles?`
- **Corrected Text:** `(Id10131) మరణించిన వ్యక్తికి తట్టు ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10131) Did any health professional ever diagnose the deceased person as having measles?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`); omits `'ఎప్పుడైనా'` ('ever'). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M159. `question / Id10132 / label`
- **Item:** `question / Id10132 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10132) Was there any diagnosis by a health professional of high blood pressure?`
- **Previous Text:** `(Id10132) ఆరోగ్య నిపుణులు ఎవరైనా అధిక రక్తపోటు (బీపీ) ఉన్నట్లు నిర్ధారించారా?`
- **Blind Back-Translation (Before):** `(Id10132) Did any health professionals diagnose high blood pressure (BP)?`
- **Corrected Text:** `(Id10132) మరణించిన వ్యక్తికి అధిక రక్తపోటు (బీపీ) ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10132) Did any health professional ever diagnose the deceased person as having high blood pressure (BP)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`). (BT note: Omits explicit deceased referent.)

### M160. `question / Id10133 / label`
- **Item:** `question / Id10133 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10133) Was there any diagnosis by a health professional of heart disease?`
- **Previous Text:** `(Id10133) ఆరోగ్య నిపుణులు ఎవరైనా గుండె జబ్బు ఉన్నట్లు నిర్ధారించారా?`
- **Blind Back-Translation (Before):** `(Id10133) Did any health professionals diagnose heart disease?`
- **Corrected Text:** `(Id10133) మరణించిన వ్యక్తికి గుండె జబ్బు ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10133) Did any health professional ever diagnose the deceased person as having heart disease?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`). (BT note: Omits explicit deceased referent.)

### M161. `question / Id10134 / label`
- **Item:** `question / Id10134 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10134) Was there any diagnosis by a health professional of diabetes?`
- **Previous Text:** `(Id10134) మధుమేహం (షుగర్) ఉన్నట్లు ఏదైనా ఆరోగ్య నిపుణుడి ద్వారా నిర్ధారించబడిందా?`
- **Blind Back-Translation (Before):** `(Id10134) Was diabetes (sugar) diagnosed by any health professional?`
- **Corrected Text:** `(Id10134) మరణించిన వ్యక్తికి మధుమేహం (షుగర్) ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10134) Did any health professional ever diagnose the deceased person as having diabetes (sugar)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`); uses neuter `'ఏదైనా ఆరోగ్య నిపుణుడి'` instead of `'ఎవరైనా ఆరోగ్య నిపుణులు'`. (BT note: ఏదైనా ఆరోగ్య నిపుణుడి (neuter ఏదైనా used with human noun నిపుణుడు instead of ఏవైనా/ఎవరైనా); omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M162. `question / Id10135 / label`
- **Item:** `question / Id10135 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10135) Was there any diagnosis by a health professional of asthma?`
- **Previous Text:** `(Id10135) ఉబ్బసం (ఆస్తమా) ఉన్నట్లు ఏదైనా ఆరోగ్య నిపుణుడి ద్వారా నిర్ధారించబడిందా?`
- **Blind Back-Translation (Before):** `(Id10135) Was asthma (asthma) diagnosed by any health professional?`
- **Corrected Text:** `(Id10135) మరణించిన వ్యక్తికి ఉబ్బసం (ఆస్తమా) ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10135) Did any health professional ever diagnose the deceased person as having asthma (asthma)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`); uses neuter `'ఏదైనా ఆరోగ్య నిపుణుడి'` instead of `'ఎవరైనా ఆరోగ్య నిపుణులు'`. (BT note: ఏదైనా ఆరోగ్య నిపుణుడి; omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M163. `question / Id10136 / label`
- **Item:** `question / Id10136 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10136) Was there any diagnosis by a health professional of epilepsy?`
- **Previous Text:** `(Id10136) మూర్ఛ వ్యాధి (ఫిట్స్) ఉన్నట్లు ఏదైనా ఆరోగ్య నిపుణుడి ద్వారా నిర్ధారించబడిందా?`
- **Blind Back-Translation (Before):** `(Id10136) Was epilepsy (fits) diagnosed by any health professional?`
- **Corrected Text:** `(Id10136) మరణించిన వ్యక్తికి మూర్ఛ వ్యాధి (ఫిట్స్) ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10136) Did any health professional ever diagnose the deceased person as having epilepsy (fits)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`); uses neuter `'ఏదైనా ఆరోగ్య నిపుణుడి'` instead of `'ఎవరైనా ఆరోగ్య నిపుణులు'`. (BT note: ఏదైనా ఆరోగ్య నిపుణుడి; omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M164. `question / Id10137 / label`
- **Item:** `question / Id10137 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10137) Was there any diagnosis by a health professional of cancer?`
- **Previous Text:** `(Id10137) క్యాన్సర్ ఉన్నట్లు ఏదైనా ఆరోగ్య నిపుణుడి ద్వారా నిర్ధారించబడిందా?`
- **Blind Back-Translation (Before):** `(Id10137) Was cancer diagnosed by any health professional?`
- **Corrected Text:** `(Id10137) మరణించిన వ్యక్తికి క్యాన్సర్ ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10137) Did any health professional ever diagnose the deceased person as having cancer?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`); uses neuter `'ఏదైనా ఆరోగ్య నిపుణుడి'` instead of `'ఎవరైనా ఆరోగ్య నిపుణులు'`. (BT note: ఏదైనా ఆరోగ్య నిపుణుడి; omits explicit deceased referent.)

### M165. `question / Id10138 / label`
- **Item:** `question / Id10138 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10138) Was there any diagnosis by a health professional of Chronic Obstructive Pulmonary Disease (COPD)?`
- **Previous Text:** `(Id10138) క్రానిక్ అబ్‌స్ట్రక్టివ్ పల్మనరీ డిసీజ్ (COPD - ఊపిరితిత్తుల దీర్ఘకాలిక జబ్బు) ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా నిర్ధారించారా?`
- **Blind Back-Translation (Before):** `(Id10138) Did any health professionals diagnose Chronic Obstructive Pulmonary Disease (COPD - chronic lung disease)?`
- **Corrected Text:** `(Id10138) మరణించిన వ్యక్తికి దీర్ఘకాలిక అడ్డంకి శ్వాసకోశ జబ్బు (సీఓపీడీ — దగ్గు, ఆయాసంతో కూడిన దీర్ఘకాలిక ఊపిరితిత్తుల సమస్య) ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10138) Did any health professional ever diagnose the deceased person as having chronic obstructive respiratory disease (COPD — chronic lung problem with cough and breathlessness)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`); omits `'obstructive'` in Telugu gloss (`ఊపిరితిత్తుల దీర్ఘకాలిక జబ్బు`); retains raw `'COPD'`. Retains raw English/Latin token(s) `COPD` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin 'COPD' inside parentheses; omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M166. `question / Id10139 / label`
- **Item:** `question / Id10139 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10139) Was there any diagnosis by a health professional of dementia?`
- **Previous Text:** `(Id10139) డిమెన్షియా (మతిమరుపు సమస్య) ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా నిర్ధారించారా?`
- **Blind Back-Translation (Before):** `(Id10139) Did any health professionals diagnose dementia (forgetfulness/memory problem)?`
- **Corrected Text:** `(Id10139) మరణించిన వ్యక్తికి డిమెన్షియా (మతిమరుపు సమస్య) ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10139) Did any health professional ever diagnose the deceased person as having dementia (forgetfulness/memory-loss problem)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M167. `question / Id10140 / label`
- **Item:** `question / Id10140 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10140) Was there any diagnosis by a health professional of depression?`
- **Previous Text:** `(Id10140) డిప్రెషన్ (తీవ్ర మానసిక కుంగుబాటు) ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా నిర్ధారించారా?`
- **Blind Back-Translation (Before):** `(Id10140) Did any health professionals diagnose depression (severe mental depression)?`
- **Corrected Text:** `(Id10140) మరణించిన వ్యక్తికి డిప్రెషన్ (తీవ్ర మానసిక కుంగుబాటు) ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10140) Did any health professional ever confirm/diagnose that the deceased person had depression (severe mental low mood/distress)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`). (BT note: Omits explicit deceased referent.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M168. `question / Id10142 / label`
- **Item:** `question / Id10142 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10142) Was there any diagnosis by a health professional of sickle cell disease?`
- **Previous Text:** `(Id10142) మరణించిన వ్యక్తికి సికిల్ సెల్ జబ్బు (sickle cell disease) ఉందని ఆరోగ్య నిపుణులు ఎవరైనా నిర్ధారించారా?`
- **Blind Back-Translation (Before):** `(Id10142) Did any health professionals diagnose that the deceased person had sickle cell disease (sickle cell disease)?`
- **Corrected Text:** `(Id10142) మరణించిన వ్యక్తికి సికిల్ సెల్ జబ్బు (కొడవలి ఆకారపు ఎర్ర రక్తకణాల జబ్బు) ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10142) Did any health professional ever confirm/diagnose that the deceased person had sickle cell disease (sickle-shaped red blood cell disease)?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: retains raw English `'(sickle cell disease)'` without Telugu clinical gloss (e.g., ఎర్ర రక్తకణాల జబ్బు). Retains raw English/Latin token(s) `sickle, cell, disease` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains parenthetical English '(sickle cell disease)' without native Telugu clinical gloss!) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M169. `question / Id10144 / label`
- **Item:** `question / Id10144 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10144) Was there any diagnosis by a health professional of liver disease?`
- **Previous Text:** `(Id10144) ఆరోగ్య నిపుణుల ద్వారా కాలేయం (లివర్) జబ్బు ఉన్నట్లు ఏమైనా నిర్ధారించబడిందా?`
- **Blind Back-Translation (Before):** `(Id10144) Was liver (liver) disease diagnosed by health professionals?`
- **Corrected Text:** `(Id10144) మరణించిన వ్యక్తికి కాలేయం (లివర్) జబ్బు ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10144) Did any health professional ever confirm/diagnose that the deceased person had liver disease?`
- **Clinical / Verbal Autopsy Rationale:** Diagnosis label defect: omits explicit deceased referent (`మరణించిన వ్యక్తికి`). (BT note: Omits explicit deceased referent.)

### M170. `question / Id10077_b / label`
- **Item:** `question / Id10077_b / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10077_b) [Interviewer click "OK" to confirm the answer: She/died less than or equal to 7 days after the accident]`
- **Previous Text:** `(Id10077_b) [సమాధానాన్ని నిర్ధారించడానికి ఇంటర్వ్యూయర్ "OK" క్లిక్ చేయండి: ప్రమాదం జరిగిన 7 రోజులు లేదా అంతకంటే తక్కువ సమయంలో చనిపోయారు]`
- **Blind Back-Translation (Before):** `(Id10077_b) [Interviewer click "OK" to confirm the answer: died in 7 days or less after the accident occurred]`
- **Corrected Text:** `(Id10077_b) [సమాధానాన్ని నిర్ధారించడానికి ఇంటర్వ్యూయర్ "సరే" క్లిక్ చేయండి: గాయం లేదా ప్రమాదం జరిగిన 7 రోజులు లేదా అంతకంటే తక్కువ సమయంలో చనిపోయారు]`
- **Verified Back-Translation (After):** `(Id10077_b) [Interviewer click "OK" to confirm the answer: Died in 7 days or less of the injury or accident occurring]`
- **Clinical / Verbal Autopsy Rationale:** Omitted `'injury'` + raw Latin `'"OK"'`: mentions only `'ప్రమాదం'` ('accident'), omitting `'గాయం లేదా'` ('injury or'); also localize `'"OK"'`. Retains raw English/Latin token(s) `OK` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin '"OK"'; mentions only ప్రమాదం ('accident'), omitting గాయం ('injury').) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M171. `question / Id10082 / label`
- **Item:** `question / Id10082 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10082) Was it a non-road transport injury?`
- **Previous Text:** `(Id10082) అది రోడ్డుతర రవాణా వల్ల జరిగిన గాయమా?`
- **Blind Back-Translation (Before):** `(Id10082) Was it an injury caused by non-road transport?`
- **Corrected Text:** `(Id10082) అది రోడ్డేతర రవాణా వల్ల జరిగిన గాయమా?`
- **Verified Back-Translation (After):** `(Id10082) Was it an injury caused by non-road transport?`
- **Clinical / Verbal Autopsy Rationale:** Sandhi typo: `'రోడ్డుతర'` misspells `'రోడ్డేతర'` ('non-road'). (BT note: రోడ్డుతర is a typo/misformed sandhi for రోడ్డేతర ('non-road' = రోడ్డు + ఇతర -> రోడ్డేతర)!) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M172. `question / Id10092 / label`
- **Item:** `question / Id10092 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10092) Was (s)he stabbed, cut or pierced?`
- **Previous Text:** `(Id10092) ఆయన/ఆమెను కత్తితో పొడవడం, కోయడం లేదా గుచ్చడం జరిగిందా?`
- **Blind Back-Translation (Before):** `(Id10092) Was he/she stabbed, cut, or pierced with a knife?`
- **Corrected Text:** `(Id10092) ఆయన/ఆమెను ఏదైనా పదునైన వస్తువుతో పొడవడం, కోయడం లేదా గుచ్చడం జరిగిందా?`
- **Verified Back-Translation (After):** `(Id10092) Was he/she stabbed, cut, or pierced with any sharp object?`
- **Clinical / Verbal Autopsy Rationale:** Narrowed instrument scope: `'కత్తితో'` ('with a knife') narrows `'stabbed, cut or pierced'` to knives only, omitting spears, glass, nails, or sharp tools. (BT note: Specifically adds కత్తితో ('with a knife') rather than any sharp object.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M173. `question / Id10408 / label`
- **Item:** `question / Id10408 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10408) Before the illness that led to death, was the baby/the child growing normally?`
- **Previous Text:** `(Id10408) మరణానికి దారితీసిన అనారోగ్యానికి ముందు, ఆ బిడ్డ/పిల్లవాడు సాధారణంగానే ఎదుగుతున్నారా?`
- **Blind Back-Translation (Before):** `(Id10408) Before the illness that led to death, was that baby/child growing normally?`
- **Corrected Text:** `(Id10408) మరణానికి దారితీసిన అనారోగ్యానికి ముందు, ఆ బిడ్డ/చిన్నారి సాధారణంగానే ఎదుగుతున్నారా?`
- **Verified Back-Translation (After):** `(Id10408) Before the illness that led to death, was that baby/child growing normally?`
- **Clinical / Verbal Autopsy Rationale:** Masculine child noun `'పిల్లవాడు'` ('boy/male child') on all-sex child item; prefer gender-neutral `'బిడ్డ / చిన్నారి'`.

### M174. `question / Id10170 / label`
- **Item:** `question / Id10170 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10170) Was (s)he unable to carry out daily routines due to breathlessness?`
- **Previous Text:** `(Id10170) శ్వాస ఆడకపోవడం వల్ల అతను/ఆమె రోజువారీ పనులను చేసుకోలేకపోయారా?`
- **Blind Back-Translation (Before):** `(Id10170) Because of breathlessness, was he/she unable to perform daily activities?`
- **Corrected Text:** `(Id10170) శ్వాస ఆడకపోవడం వల్ల ఆయన/ఆమెకు రోజువారీ పనులు చేసుకోవడానికి ఆటంకం కలిగిందా?`
- **Verified Back-Translation (After):** `(Id10170) Because of breathlessness / shortness of breath, was there interference with him/her doing daily activities?`
- **Clinical / Verbal Autopsy Rationale:** Negative-polar verb framing (`'చేసుకోలేకపోయారా?'` = 'was he/she unable to do?') risks Yes/No agreement confusion on `YES_NO_DK_REF`. (BT note: Negative polar framing (చేసుకోలేకపోయారా? = 'was he/she unable to do?').)

### M175. `question / Id10171 / label`
- **Item:** `question / Id10171 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10171) Was (s)he breathless while lying flat?`
- **Previous Text:** `(Id10171) నిటారుగా పడుకున్నప్పుడు అతనికి/ఆమెకు శ్వాస ఆడలేదా?`
- **Blind Back-Translation (Before):** `(Id10171) When lying straight/upright, was he/she unable to breathe?`
- **Corrected Text:** `(Id10171) వెల్లకిలా (సమతలంగా) పడుకున్నప్పుడు ఆయన/ఆమెకు శ్వాస తీసుకోవడంలో ఇబ్బంది కలిగిందా?`
- **Verified Back-Translation (After):** `(Id10171) Did he/she have difficulty breathing while lying on the back (flat)?`
- **Clinical / Verbal Autopsy Rationale:** Posture error + negative-polar question clashing with `YES_NO_DK_REF`: `'నిటారుగా పడుకున్నప్పుడు ... శ్వాస ఆడలేదా?'` uses `'నిటారుగా'` ('upright/straight') instead of flat (`'వెల్లకిలా / సమతలంగా'`) AND uses negative polar framing (`'could he/she not breathe?'`) risking Yes/No inversion. (BT note: నిటారుగా means 'upright/erect/straight' (often vertical!) rather than 'flat on the back' (వెల్లకిలా / సమతలంగా), AND uses negative polar question శ్వాస ఆడలేదా? ('could he/she not breathe?')!) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M176. `question / Id10172 / label`
- **Item:** `question / Id10172 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10172) Did you see the lower chest wall/ribs being pulled in as the child breathed in (chest in-drawing)?`
- **Previous Text:** `(Id10172) పిల్లవాడు శ్వాస లోపలికి పీల్చినప్పుడు ఛాతీ కింది భాగం/పక్కటెముకలు లోపలికి లాగబడటం (ఛాతీ లోపలికి పోవడం/డొక్కలు ఎగవేయడం) మీరు చూశారా?`
- **Blind Back-Translation (Before):** `(Id10172) When the child breathed in, did you see the lower part of the chest/ribs being pulled inward (chest indrawing/flanks pulling in)?`
- **Corrected Text:** `(Id10172) బిడ్డ శ్వాస లోపలికి పీల్చినప్పుడు ఛాతీ కింది భాగం/పక్కటెముకలు లోపలికి లాగబడటం (ఛాతీ లోపలికి పోవడం/డొక్కలు ఎగవేయడం) మీరు చూశారా?`
- **Verified Back-Translation (After):** `(Id10172) When the child breathed in, did you see the lower part of the chest/ribs being pulled inward (chest indrawing / flank/rib retraction)?`
- **Clinical / Verbal Autopsy Rationale:** Masculine child noun `'పిల్లవాడు'` ('boy/male child') on all-sex child item; prefer gender-neutral `'బిడ్డ / చిన్నారి'`. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M177. `question / Id10181 / label`
- **Item:** `question / Id10181 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10181)  Did (s)he have diarrhoea?`
- **Previous Text:** `(Id10181)  వారికి విరేచనాలు అయ్యాయా?`
- **Blind Back-Translation (Before):** `(Id10181)  Did he/she have diarrhea?`
- **Corrected Text:** `(Id10181) వారికి విరేచనాలు అయ్యాయా?`
- **Verified Back-Translation (After):** `(Id10181) Did they have diarrhoea?`
- **Clinical / Verbal Autopsy Rationale:** Double space after `(Id10181)` prefix; normalize spacing. (BT note: Double space after (Id10181); does not explicitly say 'more frequent or liquid stools than usual' if source had that.)

### M178. `question / Id10194 / label`
- **Item:** `question / Id10194 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10194)  Did (s)he have abdominal pain?`
- **Previous Text:** `(Id10194)  ఆమె/అతనికి పొట్ట నొప్పి ఉందా?`
- **Blind Back-Translation (Before):** `(Id10194)  Did she/he have abdominal/belly pain?`
- **Corrected Text:** `(Id10194) ఆమె/అతనికి పొట్ట నొప్పి ఉందా?`
- **Verified Back-Translation (After):** `(Id10194) Did she/he have abdominal/stomach pain?`
- **Clinical / Verbal Autopsy Rationale:** Double space after `(Id10194)` prefix; normalize spacing. (BT note: Double space after (Id10194).)

### M179. `question / Id10201_unit / label`
- **Item:** `question / Id10201_unit / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10201_unit) For how long before death did (s)he have a more than usually protruding abdomen?`
- **Previous Text:** `(Id10201_unit) మరణం కంటే ఎంత కాలం ముందు నుండి ఆయన/ఆమెకు సాధారణం కంటే ఎక్కువగా పొట్ట ఉబ్బి ఉండేది?`
- **Blind Back-Translation (Before):** `(Id10201_unit) Since how long before death did he/she have a more swollen abdomen than normal?`
- **Corrected Text:** `(Id10201_unit) మరణానికి ముందు ఎంతకాలం పాటు ఆయన/ఆమెకు సాధారణం కంటే ఎక్కువగా పొట్ట ఉబ్బి ఉంది?`
- **Verified Back-Translation (After):** `(Id10201_unit) For how long before death did he/she have a more than usually protruding/swollen abdomen?`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'మరణం కంటే ఎంత కాలం ముందు నుండి'` / `'మరణానికి ఎంతకాలం ముందు'` asks 'since when / how long before death' (onset) rather than duration (`'ఎంతకాలం పాటు'`, compare `Id10209_a`/`Id10209_b`). (BT note: Says 'మరణం కంటే ఎంత కాలం ముందు నుండి' ('since how long before death' = onset rather than duration if source was 'For how long before death did he/she have...').) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M180. `question / Id10201_a / label`
- **Item:** `question / Id10201_a / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10201_a) [Enter how long before death (s)he had a more than usually protruding abdomen in days]:`
- **Previous Text:** `(Id10201_a) [మరణం కంటే ఎంత కాలం ముందు నుండి ఆయన/ఆమెకు సాధారణం కంటే ఎక్కువగా పొట్ట ఉబ్బి ఉండేదో రోజుల్లో నమోదు చేయండి]:`
- **Blind Back-Translation (Before):** `(Id10201_a) [Enter in days since how long before death he/she had a more swollen abdomen than normal]:`
- **Corrected Text:** `(Id10201_a) [మరణానికి ముందు ఎంతకాలం పాటు ఆయన/ఆమెకు సాధారణం కంటే ఎక్కువగా పొట్ట ఉబ్బి ఉందో రోజుల్లో నమోదు చేయండి]:`
- **Verified Back-Translation (After):** `(Id10201_a) [Enter in days for how long before death he/she had a more than usually protruding/swollen abdomen]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'మరణం కంటే ఎంత కాలం ముందు నుండి'` / `'మరణానికి ఎంతకాలం ముందు'` asks 'since when / how long before death' (onset) rather than duration (`'ఎంతకాలం పాటు'`, compare `Id10209_a`/`Id10209_b`). (BT note: మరణం కంటే ఎంత కాలం ముందు నుండి ('since how long before death').)

### M181. `question / Id10202 / label`
- **Item:** `question / Id10202 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10202) [Enter how long before death (s)he had a more than usually protruding abdomen in months]:`
- **Previous Text:** `(Id10202) [మరణానికి ఎంత కాలం ముందు నుండి ఆ వ్యక్తికి పొట్ట సాధారణం కంటే ఎక్కువగా ముందుకు వచ్చిందో నెలల్లో నమోదు చేయండి]:`
- **Blind Back-Translation (Before):** `(Id10202) [Enter in months since how long before death that person's abdomen protruded more than normal]:`
- **Corrected Text:** `(Id10202) [మరణానికి ముందు ఎంతకాలం పాటు ఆయన/ఆమెకు సాధారణం కంటే ఎక్కువగా పొట్ట ఉబ్బి ఉందో నెలల్లో నమోదు చేయండి]:`
- **Verified Back-Translation (After):** `(Id10202) [Enter in months for how long before death he/she had a more than usually protruding/swollen abdomen]:`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'మరణం కంటే ఎంత కాలం ముందు నుండి'` / `'మరణానికి ఎంతకాలం ముందు'` asks 'since when / how long before death' (onset) rather than duration (`'ఎంతకాలం పాటు'`, compare `Id10209_a`/`Id10209_b`). (BT note: మరణానికి ఎంత కాలం ముందు నుండి ('since how long before death').) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M182. `question / Id10209_units / label`
- **Item:** `question / Id10209_units / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10209_units) How long before death did s/he have a stiff or painful neck?`
- **Previous Text:** `(Id10209_units) మరణానికి ఎంతకాలం ముందు వారికి మెడ పట్టేయడం లేదా మెడ నొప్పి ఉంది?`
- **Blind Back-Translation (Before):** `(Id10209_units) How long before death did he/she have a stiff neck or neck pain?`
- **Corrected Text:** `(Id10209_units) మరణానికి ముందు ఎంతకాలం పాటు వారికి మెడ పట్టేయడం లేదా మెడ నొప్పి ఉంది?`
- **Verified Back-Translation (After):** `(Id10209_units) For how long before death did they have a stiff neck or neck pain?`
- **Clinical / Verbal Autopsy Rationale:** Duration-vs-onset shift: `'మరణం కంటే ఎంత కాలం ముందు నుండి'` / `'మరణానికి ఎంతకాలం ముందు'` asks 'since when / how long before death' (onset) rather than duration (`'ఎంతకాలం పాటు'`, compare `Id10209_a`/`Id10209_b`). (BT note: Says మరణానికి ఎంతకాలం ముందు ('how long before death' = onset rather than duration పాటు used in Id10209_a/b).)

### M183. `question / Id10217 / label`
- **Item:** `question / Id10217 / label`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10217) Did the unconsciousness start suddenly, quickly (at least within a single day)?`
- **Previous Text:** `(Id10217) స్పృహ తప్పడం అకస్మాత్తుగా, వేగంగా (కనీసం ఒక్క రోజులోనే) ప్రారంభమైందా?`
- **Blind Back-Translation (Before):** `(Id10217) Did unconsciousness start suddenly, quickly (at least within a single day)?`
- **Corrected Text:** `(Id10217) స్పృహ తప్పడం అకస్మాత్తుగా, వేగంగా (ఒక్క రోజు లోపే) ప్రారంభమైందా?`
- **Verified Back-Translation (After):** `(Id10217) Did unconsciousness start suddenly, rapidly (within a single day)?`
- **Clinical / Verbal Autopsy Rationale:** Contradictory temporal bound (copied EN typo): `'కనీసం ఒక్క రోజులోనే'` ('at least within a single day') is ambiguous/contradictory for rapid-onset unconsciousness within `<= 1` day (`'ఒక్క రోజు లోపే'`). (BT note: కనీసం ఒక్క రోజులోనే means 'at least within a single day' (mistranslating 'at least within a single day' vs 'within a single day / at most within one day')!) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M184. `question / Id10237 / label`
- **Item:** `question / Id10237 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10237) Did (s)he ever have shingles or herpes zoster?`
- **Previous Text:** `(Id10237) ఆయనకు/ఆమెకు ఎప్పుడైనా షింగిల్స్ లేదా హెర్పెస్ జోస్టర్ (సర్పి వ్యాధి) వచ్చిందా?`
- **Blind Back-Translation (Before):** `(Id10237) Did he/she ever get shingles or herpes zoster (sarpi disease)?`
- **Corrected Text:** `(Id10237) ఆయనకు/ఆమెకు ఎప్పుడైనా షింగిల్స్ లేదా హెర్పెస్ జోస్టర్ (శరీరంలో ఒకే వైపు బొబ్బలతో మంటగా వచ్చే చర్మ వ్యాధి) వచ్చిందా?`
- **Verified Back-Translation (After):** `(Id10237) Did he/she ever have shingles or herpes zoster (a skin disease occurring with burning blisters on one side of the body)?`
- **Clinical / Verbal Autopsy Rationale:** Literary Sanskritised gloss `'(సర్పి వ్యాధి)'` paired with bare transliteration `'షింగిల్స్ లేదా హెర్పెస్ జోస్టర్'` instead of everyday descriptive phrasing (`'ఒకే వైపు బొబ్బలతో మంటగా వచ్చే చర్మ వ్యాధి'`). (BT note: Transliterates షింగిల్స్ and హెర్పెస్ జోస్టర్ + '(సర్పి వ్యాధి)' (Sanskritised term సర్పి వ్యాధి rather than everyday descriptive gloss).) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M185. `question / Id10260 / label`
- **Item:** `question / Id10260 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10260) Did she have paralysis of both legs?`
- **Previous Text:** `(Id10260) ఆమె రెండు కాళ్లకు పక్షవాతం వచ్చిందా?`
- **Blind Back-Translation (Before):** `(Id10260) Were both of her legs paralyzed?`
- **Corrected Text:** `(Id10260) ఆయన/ఆమె రెండు కాళ్లకు పక్షవాతం వచ్చిందా?`
- **Verified Back-Translation (After):** `(Id10260) Were both of his/her legs paralyzed?`
- **Clinical / Verbal Autopsy Rationale:** Gender-restricted pronoun (copied WHO EN `'she'` typo): `'ఆమె రెండు కాళ్లకు'` restricts all-sex paraplegia question to females; neutralize to `'ఆయన/ఆమె'` or `'వారి'`. (BT note: Uses female-only pronoun ఆమె ('her') instead of gender-neutral వారి / ఆయన/ఆమె!) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M186. `question / Id10268 / label`
- **Item:** `question / Id10268 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10268)  Did (s)he look pale or have pale palms, eyes or nail beds?`
- **Previous Text:** `(Id10268)  వారు పాలిపోయి కనిపించారా లేదా వారి అరచేతులు, కళ్ళు లేదా గోళ్ల కింద భాగం పాలిపోయి ఉన్నాయా?`
- **Blind Back-Translation (Before):** `(Id10268)  Did he/she look pale, or were his/her palms, eyes, or nail beds pale?`
- **Corrected Text:** `(Id10268) వారు పాలిపోయి కనిపించారా లేదా వారి అరచేతులు, కళ్ళు లేదా గోళ్ల కింద భాగం పాలిపోయి ఉన్నాయా?`
- **Verified Back-Translation (After):** `(Id10268) Did they look pale, or were their palms, eyes, or nail beds (underside of nails) pale?`
- **Clinical / Verbal Autopsy Rationale:** Double space after `(Id10268)` prefix; normalize spacing. (BT note: Double space after (Id10268).) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M187. `question / Id10282 / label`
- **Item:** `question / Id10282 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id0282) Did the baby become unresponsive or unconscious within 24 hours after birth?`
- **Previous Text:** `(Id0282) పుట్టుక తర్వాత 24 గంటల లోపు బిడ్డ స్పందించకుండా పోయిందా లేదా స్పృహ తప్పిందా?`
- **Blind Back-Translation (Before):** `(Id0282) Within 24 hours after birth, did the baby become unresponsive or unconscious?`
- **Corrected Text:** `(Id10282) పుట్టుక తర్వాత 24 గంటల లోపు బిడ్డ స్పందించకుండా పోయిందా లేదా స్పృహ తప్పిందా?`
- **Verified Back-Translation (After):** `(Id10282) Did the child become unresponsive or lose consciousness within 24 hours after birth?`
- **Clinical / Verbal Autopsy Rationale:** ID code typo (copied WHO EN source typo): prefix writes `'(Id0282)'` missing digit `'1'` instead of `'(Id10282)'`. (BT note: ID prefix typo: '(Id0282)' missing digit '1' (vs key Id10282)!)

### M188. `question / Id10305 / label`
- **Item:** `question / Id10305 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10305) Was she pregnant  and not yet in labour at the time of death?`
- **Previous Text:** `(Id10305) మరణం సంభవించిన సమయానికి ఆమె గర్భిణిగా ఉండి, ఇంకా పురిటి నొప్పులు రాలేదా?`
- **Blind Back-Translation (Before):** `(Id10305) By the time death occurred, was she pregnant and labor pains had not yet come?`
- **Corrected Text:** `(Id10305) మరణం సంభవించిన సమయానికి ఆమె గర్భిణిగా ఉండి, ప్రసవ నొప్పులు మొదలవ్వక ముందు దశలో ఉన్నారా?`
- **Verified Back-Translation (After):** `(Id10305) At the time death occurred, was she pregnant and at a stage before labor pains had started?`
- **Clinical / Verbal Autopsy Rationale:** Negative-polar trailing clause (`'ఇంకా పురిటి నొప్పులు రాలేదా?'` = 'and labour pains had not yet come?') risks Yes/No polarity split on `YES_NO_DK_REF`. (BT note: Negative polar framing (ఇంకా పురిటి నొప్పులు రాలేదా?) — verify against source Id10305 & YES_NO_DK_REF2!) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M189. `question / Id10304_a / label`
- **Item:** `question / Id10304_a / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10304_a)  Did she faint when she had the sharp abdominal pain?`
- **Previous Text:** `(Id10304_a)  ఆమెకు తీవ్రమైన పొట్ట నొప్పి వచ్చినప్పుడు స్పృహతప్పి పడిపోయారా?`
- **Blind Back-Translation (Before):** `(Id10304_a)  When she got severe abdominal pain, did she faint and collapse?`
- **Corrected Text:** `(Id10304_a) ఆమెకు తీవ్రమైన పొట్ట నొప్పి వచ్చినప్పుడు స్పృహతప్పి పడిపోయారా?`
- **Verified Back-Translation (After):** `(Id10304_a) Did she faint and collapse when she had severe abdominal pain?`
- **Clinical / Verbal Autopsy Rationale:** Double space after `(Id10304_a)` prefix; normalize spacing. (BT note: Double space after (Id10304_a).)

### M190. `question / Id10354 / label`
- **Item:** `question / Id10354 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10354) Was the child part of a multiple  birth?`
- **Previous Text:** `(Id10354) ఆ పిల్లవాడు బహుళ పుట్టుక (కవలలు లేదా ఒకే కాన్పులో ఎక్కువ మంది పుట్టడం) లో ఒకరా?`
- **Blind Back-Translation (Before):** `(Id10354) Was that child one of a multiple birth (twins or more than one born in a single delivery)?`
- **Corrected Text:** `(Id10354) ఆ బిడ్డ బహుళ పుట్టుక (కవలలు లేదా ఒకే కాన్పులో ఎక్కువ మంది పుట్టడం) లో ఒకరా?`
- **Verified Back-Translation (After):** `(Id10354) Was the child one of a multiple birth (twins or more born in a single delivery)?`
- **Clinical / Verbal Autopsy Rationale:** Masculine child noun `'పిల్లవాడు'` ('boy/male child') on all-sex child item; prefer gender-neutral `'బిడ్డ / చిన్నారి'`. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M191. `question / Id10393 / label`
- **Item:** `question / Id10393 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10393) Did you/the baby's mother receive tetanus toxoid (TT) vaccine?`
- **Previous Text:** `(Id10393) మీరు/ఆ బిడ్డ తల్లి టెటానస్ టాక్సాయిడ్ (టిటి) టీకా తీసుకున్నారా?`
- **Blind Back-Translation (Before):** `(Id10393) Did you/that baby's mother take Tetanus Toxoid (TT) vaccine?`
- **Corrected Text:** `(Id10393) మీరు/ఆ బిడ్డ తల్లి ధనుర్వాతం (టెటానస్ / టీటీ) టీకా తీసుకున్నారా?`
- **Verified Back-Translation (After):** `(Id10393) Did you/the baby's mother receive the tetanus (tetanus / TT) vaccine?`
- **Clinical / Verbal Autopsy Rationale:** Unexplained loanword `'టెటానస్ టాక్సాయిడ్ (టిటి)'` omits Telugu disease name `'ధనుర్వాతం (టెటానస్) టీకా'`. (BT note: Transliterates టెటానస్ టాక్సాయిడ్ (టిటి) without Telugu disease gloss (ధనుర్వాతం).) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M192. `question / Id10403 / label`
- **Item:** `question / Id10403 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10403) Did the baby's bottom, feet, arm or hand come out of the vagina before its head?`
- **Previous Text:** `(Id10403) బిడ్డ తల కంటే ముందు బిడ్డ పిరుదులు, పాదాలు, భుజం లేదా చేయి యోని నుండి బయటకు వచ్చాయా?`
- **Blind Back-Translation (Before):** `(Id10403) Did the baby's buttocks, feet, shoulder, or hand come out from the vagina before the baby's head?`
- **Corrected Text:** `(Id10403) బిడ్డ తల కంటే ముందు బిడ్డ పిరుదులు, పాదాలు, బాహువు లేదా చేయి యోని నుండి బయటకు వచ్చాయా?`
- **Verified Back-Translation (After):** `(Id10403) Did the baby's buttocks, feet, arm, or hand come out of the vagina before the baby's head?`
- **Clinical / Verbal Autopsy Rationale:** Anatomy drift: translates `'arm'` as `'భుజం'` ('shoulder') instead of `'బాహువు / చేయి'`. (BT note: భుజం means 'shoulder' (check whether source says 'arm' చేయి/భుజం).)

### M193. `question / Id10419 / label`
- **Item:** `question / Id10419 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10419) Did (s)he receive oral rehydration salts?`
- **Previous Text:** `(Id10419) ఆయన/ఆమె ఓరల్ రీహైడ్రేషన్ సాల్ట్స్ (ORS - విరేచనాల నివారణ పొడి ద్రావణం) తీసుకున్నారా?`
- **Blind Back-Translation (Before):** `(Id10419) Did he/she take Oral Rehydration Salts (ORS - diarrhea-prevention powder solution)?`
- **Corrected Text:** `(Id10419) ఆయన/ఆమె ఓఆర్ఎస్ (ఓరల్ రీహైడ్రేషన్ సాల్ట్స్ — ఉప్పు-చక్కెర ద్రావణం ప్యాకెట్) తీసుకున్నారా?`
- **Verified Back-Translation (After):** `(Id10419) Did he/she take ORS (Oral Rehydration Salts — salt-sugar solution packet)?`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ORS` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin 'ORS' and transliterates 'ఓరల్ రీహైడ్రేషన్ సాల్ట్స్'; gloss says 'విరేచనాల నివారణ పొడి ద్రావణం' (omitting explicit ఉప్పు-చక్కెర 'salt-sugar' gloss if required).) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M194. `question / Id10424 / label`
- **Item:** `question / Id10424 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10424) Did (s)he receive (or need) antiretroviral therapy (ART)?`
- **Previous Text:** `(Id10424) వారు యాంటీరెట్రోవైరల్ థెరపీ (ART) చికిత్స తీసుకున్నారా (లేదా వారికి అవసరమైందా)?`
- **Blind Back-Translation (Before):** `(Id10424) Did he/she take (or need) Antiretroviral Therapy (ART) treatment?`
- **Corrected Text:** `(Id10424) వారు హెచ్‌ఐవి/ఎయిడ్స్ చికిత్స మందులు (ఏఆర్టీ) తీసుకున్నారా (లేదా వారికి అవసరమైందా)?`
- **Verified Back-Translation (After):** `(Id10424) Did they take (or did they need) HIV/AIDS treatment medicines (ART)?`
- **Clinical / Verbal Autopsy Rationale:** Unexplained phonetic `'యాంటీరెట్రోవైరల్ థెరపీ (ART)'` omits plain HIV/AIDS medicine gloss (`హెచ్‌ఐవి చికిత్స మందులు`) + retains raw `'(ART)'`. Retains raw English/Latin token(s) `ART` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Transliterates 'యాంటీరెట్రోవైరల్ థెరపీ' + Latin '(ART)' without HIV/AIDS medicine gloss!) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M195. `question / Id10426 / label`
- **Item:** `question / Id10426 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10426) Did (s)he have the operation within 1 month before death?`
- **Previous Text:** `(Id10426) మరణం సంభవించడానికి 1 నెల ముందు వారికి ఆపరేషన్ జరిగిందా?`
- **Blind Back-Translation (Before):** `(Id10426) Did he/she undergo an operation within 1 month before death occurred?`
- **Corrected Text:** `(Id10426) మరణం సంభవించడానికి 1 నెల లోపు వారికి ఆపరేషన్ జరిగిందా?`
- **Verified Back-Translation (After):** `(Id10426) Did they have an operation within 1 month before death occurred?`
- **Clinical / Verbal Autopsy Rationale:** Omitted `'within'` boundary: `'1 నెల ముందు'` ('1 month before') drops `'లోపు'` ('within 1 month before death'). (BT note: Says '1 నెల ముందు' ('1 month before' — check whether 'within 1 month before' vs '1 month before').)

### M196. `question / Id10446 / label`
- **Item:** `question / Id10446 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10446) Has the deceased’s (biological) mother ever been told she had HIV/AIDS by a health worker?`
- **Previous Text:** `(Id10446) మరణించిన వ్యక్తి కన్నతల్లికి హెచ్‌ఐవి/ఎయిడ్స్ (HIV/AIDS) ఉందని ఆరోగ్య కార్యకర్త ఎప్పుడైనా చెప్పారా?`
- **Blind Back-Translation (Before):** `(Id10446) Did a health worker ever tell that the deceased person's biological mother had HIV/AIDS (HIV/AIDS)?`
- **Corrected Text:** `(Id10446) మరణించిన వ్యక్తి కన్నతల్లికి హెచ్‌ఐవి/ఎయిడ్స్ ఉందని ఆరోగ్య కార్యకర్త ఎప్పుడైనా ఆమెకు చెప్పారా?`
- **Verified Back-Translation (After):** `(Id10446) Did a health worker ever tell the deceased person's biological mother that she had HIV/AIDS?`
- **Clinical / Verbal Autopsy Rationale:** Ambiguous indirect-speech framing + raw Latin: `'...కన్నతల్లికి ... ఉందని ... చెప్పారా?'` drops whether the mother herself was told she had HIV/AIDS (`'ఆమెకు ... ఉందని ఆమెకు చెప్పారా?'`), plus retains raw `'(HIV/AIDS)'`. Retains raw English/Latin token(s) `HIV/AIDS` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains Latin '(HIV/AIDS)'. Also check indirect speech sense: 'మరణించిన వ్యక్తి కన్నతల్లికి హెచ్‌ఐవి/ఎయిడ్స్ ఉందని ఆరోగ్య కార్యకర్త ఎప్పుడైనా చెప్పారా?' ('Was the biological mother ever told by a health worker that she had HIV/AIDS?').) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M197. `question / Id10465 / label`
- **Item:** `question / Id10465 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10465) [Duration of the immediate cause of death (Ia):]`
- **Previous Text:** `(Id10465) [తక్షణ మరణ కారణం యొక్క వ్యవధి (Ia):]`
- **Blind Back-Translation (Before):** `(Id10465) [Duration of immediate cause of death (Ia):]`
- **Corrected Text:** `(Id10465) [తక్షణ మరణ కారణం ఎంతకాలం ఉంది (లైన్ 1a):]`
- **Verified Back-Translation (After):** `(Id10465) [How long was the immediate cause of death present (Line 1a):]`
- **Clinical / Verbal Autopsy Rationale:** MCCOD line-label inconsistency: uses Roman `'(Ia)'` whereas `Id10464/66/68/70` use `'లైన్ 1a'`..`'1d'`. (BT note: Uses '(Ia)' instead of '(1a)'.)

### M198. `question / Id10467 / label`
- **Item:** `question / Id10467 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10467) [Duration of  the first antecedent cause of death (Ib):]`
- **Previous Text:** `(Id10467) [మొదటి పూర్వగామి మరణ కారణం ఎంతకాలం ఉంది (Ib):]`
- **Blind Back-Translation (Before):** `(Id10467) [How long was the first antecedent cause of death present (Ib):]`
- **Corrected Text:** `(Id10467) [మొదటి పూర్వగామి మరణ కారణం ఎంతకాలం ఉంది (లైన్ 1b):]`
- **Verified Back-Translation (After):** `(Id10467) [How long was the first antecedent cause of death present (Line 1b):]`
- **Clinical / Verbal Autopsy Rationale:** MCCOD line-label inconsistency: uses Roman `'(Ib)'` whereas `Id10464/66/68/70` use `'లైన్ 1a'`..`'1d'`. (BT note: Uses '(Ib)' instead of '(1b)'.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M199. `question / Id10469 / label`
- **Item:** `question / Id10469 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10469) [Duration of second antecedent cause of death (Ic):]`
- **Previous Text:** `(Id10469) [రెండవ పూర్వగామి మరణ కారణం ఎంతకాలం ఉంది (Ic):]`
- **Blind Back-Translation (Before):** `(Id10469) [How long was the second antecedent cause of death present (Ic):]`
- **Corrected Text:** `(Id10469) [రెండవ పూర్వగామి మరణ కారణం ఎంతకాలం ఉంది (లైన్ 1c):]`
- **Verified Back-Translation (After):** `(Id10469) [How long was the second antecedent cause of death present (Line 1c):]`
- **Clinical / Verbal Autopsy Rationale:** MCCOD line-label inconsistency: uses Roman `'(Ic)'` whereas `Id10464/66/68/70` use `'లైన్ 1a'`..`'1d'`. (BT note: Uses '(Ic)' instead of '(1c)'.)

### M200. `question / Id10471 / label`
- **Item:** `question / Id10471 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10471) [Duration of  third antecedent cause of death (Id):]`
- **Previous Text:** `(Id10471) [మూడవ పూర్వగామి మరణ కారణం ఎంతకాలం ఉంది (Id):]`
- **Blind Back-Translation (Before):** `(Id10471) [How long was the third antecedent cause of death present (Id):]`
- **Corrected Text:** `(Id10471) [మూడవ పూర్వగామి మరణ కారణం ఎంతకాలం ఉంది (లైన్ 1d):]`
- **Verified Back-Translation (After):** `(Id10471) [How long was the third antecedent cause of death present (Line 1d):]`
- **Clinical / Verbal Autopsy Rationale:** MCCOD line-label inconsistency: uses Roman `'(Id)'` whereas `Id10464/66/68/70` use `'లైన్ 1a'`..`'1d'`. (BT note: Uses '(Id)' instead of '(1d)'.)

### M201. `question / noteend / label`
- **Item:** `question / noteend / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `[ Inform the respondent that the VA interview has come to an end. Thank the respondent for their time and answers, and ask if the respondent has any question(s) or comment(s) to make. Use this section to record any additional details you and/or the respondent have about the interview. ]`
- **Previous Text:** `[ VA ఇంటర్వ్యూ ముగిసిందని సమాధానమిచ్చే వ్యక్తికి తెలియజేయండి. సమాధానమిచ్చే వ్యక్తి తమ సమయాన్ని కేటాయించి సమాధానాలు ఇచ్చినందుకు వారికి ధన్యవాదాలు చెప్పండి, మరియు సమాధానమిచ్చే వ్యక్తికి ఏవైనా ప్రశ్న(లు) లేదా వ్యాఖ్య(లు) ఉన్నాయా అని అడగండి. ఇంటర్వ్యూ గురించి మీకు మరియు/లేదా సమాధానమిచ్చే వ్యక్తికి ఉన్న ఏవైనా అదనపు వివరాలను నమోదు చేయడానికి ఈ విభాగాన్ని ఉపయోగించండి. ]`
- **Blind Back-Translation (Before):** `[ Inform the respondent that the VA interview has ended. Thank the respondent for sparing their time and giving answers, and ask if the respondent has any question(s) or comment(s). Use this section to record any additional details that you and/or the respondent have about the interview. ]`
- **Corrected Text:** `[ వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూ ముగిసిందని సమాధానమిచ్చే వ్యక్తికి తెలియజేయండి. సమాధానమిచ్చే వ్యక్తి తమ సమయాన్ని కేటాయించి సమాధానాలు ఇచ్చినందుకు వారికి ధన్యవాదాలు చెప్పండి, మరియు సమాధానమిచ్చే వ్యక్తికి ఏవైనా ప్రశ్న(లు) లేదా వ్యాఖ్య(లు) ఉన్నాయా అని అడగండి. ఇంటర్వ్యూ గురించి మీకు మరియు/లేదా సమాధానమిచ్చే వ్యక్తికి ఉన్న ఏవైనా అదనపు వివరాలను నమోదు చేయడానికి ఈ విభాగాన్ని ఉపయోగించండి. ]`
- **Verified Back-Translation (After):** `[ Inform the respondent that the verbal autopsy interview has concluded. Thank the respondent for giving their time and answering, and ask whether the respondent has any question(s) or comment(s). Use this section to record any additional details that you and/or the respondent have about the interview. ]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains raw Latin 'VA'.)

### M202. `question / comment / label`
- **Item:** `question / comment / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(comment) Comment`
- **Previous Text:** `(వ్యాఖ్య) వ్యాఖ్య`
- **Blind Back-Translation (Before):** `(Comment) Comment`
- **Corrected Text:** `(comment) వ్యాఖ్య`
- **Verified Back-Translation (After):** `(comment) Comment`
- **Clinical / Verbal Autopsy Rationale:** Translated identifier prefix: converts `(comment)` to `'(వ్యాఖ్య) వ్యాఖ్య'` duplicating the Telugu word. (BT note: Translated '(comment)' prefix into Telugu '(వ్యాఖ్య) వ్యాఖ్య'!)

### M203. `question / sa02 / label`
- **Item:** `question / sa02 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `3. Was any health care sought for the illness that led to death?`
- **Previous Text:** `3. మరణానికి దారితీసిన అనారోగ్యం కోసం ఏదైనా ఆరోగ్య సంరక్షణ పొందారా?`
- **Blind Back-Translation (Before):** `3. Was any healthcare received/obtained for the illness that led to death?`
- **Corrected Text:** `3. మరణానికి దారితీసిన అనారోగ్యం కోసం వైద్య సహాయం కోసం ప్రయత్నించారా (ఆసుపత్రికి లేదా వైద్యుడి వద్దకు వెళ్లారా)?`
- **Verified Back-Translation (After):** `3. Was an attempt made to seek medical help (did they go to a hospital or a doctor) for the illness that led to death?`
- **Clinical / Verbal Autopsy Rationale:** Meaning shift (`received` vs `sought`): translates `'health care sought'` as `'ఆరోగ్య సంరక్షణ పొందారా?'` ('received/obtained care') instead of `'వైద్య సహాయం కోసం ప్రయత్నించారా / వెళ్లారా?'` ('sought'). (BT note: పొందారా ('obtained/received' vs 'sought' ప్రయత్నించారా).)

### M204. `question / sa07 / label`
- **Item:** `question / sa07 / label`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `6. What transport was used to reach HCF from home`
- **Previous Text:** `6. ఇంటి నుండి ఆరోగ్య కేంద్రం (HCF)కి చేరుకోవడానికి ఏ రవాణా సౌకర్యాన్ని ఉపయోగించారు`
- **Blind Back-Translation (Before):** `6. What transport facility was used to reach the health center (HCF) from home`
- **Corrected Text:** `6. ఇంటి నుండి ఆరోగ్య కేంద్రం లేదా ఆసుపత్రికి చేరుకోవడానికి ఏ రవాణా సౌకర్యాన్ని ఉపయోగించారు`
- **Verified Back-Translation (After):** `6. What transport facility/mode was used to reach the health facility or hospital from home`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HCF` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Contains raw Latin '(HCF)'.)

### M205. `question / Id10141 / label`
- **Item:** `question / Id10141 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `(Id10141) Was there any diagnosis by a health professional of stroke?`
- **Previous Text:** `(Id10141) మరణించిన వ్యక్తికి పక్షవాతం (స్ట్రోక్) ఉందని ఆరోగ్య నిపుణులు ఎవరైనా నిర్ధారించారా?`
- **Blind Back-Translation (Before):** `(Id10141) Did any health professionals diagnose that the deceased person had paralysis/stroke (stroke)?`
- **Corrected Text:** `(Id10141) మరణించిన వ్యక్తికి పక్షవాతం (స్ట్రోక్) ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10141) Did any health professional ever confirm/diagnose that the deceased person had paralysis (stroke)?`
- **Clinical / Verbal Autopsy Rationale:** Add 'ఎప్పుడైనా' ('ever') for consistency across chronic diagnosis labels. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M206. `question / Id10143 / label`
- **Item:** `question / Id10143 / label`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10143) Was there any diagnosis by a health professional of kidney disease?`
- **Previous Text:** `(Id10143) మరణించిన వ్యక్తికి కిడ్నీ జబ్బు ఉందని ఆరోగ్య నిపుణులు ఎవరైనా నిర్ధారించారా?`
- **Blind Back-Translation (Before):** `(Id10143) Did any health professionals diagnose that the deceased person had kidney disease?`
- **Corrected Text:** `(Id10143) మరణించిన వ్యక్తికి కిడ్నీ జబ్బు ఉన్నట్లు ఆరోగ్య నిపుణులు ఎవరైనా ఎప్పుడైనా నిర్ధారించారా?`
- **Verified Back-Translation (After):** `(Id10143) Did any health professional ever confirm/diagnose that the deceased person had kidney disease?`
- **Clinical / Verbal Autopsy Rationale:** Add 'ఎప్పుడైనా' ('ever') for consistency across chronic diagnosis labels.

### M207. `question / Id10464 / label`
- **Item:** `question / Id10464 / label`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(Id10464) [Record the immediate cause of death from the certificate (line 1a)]`
- **Previous Text:** `(Id10464) [ధృవీకరణ పత్రం నుండి తక్షణ మరణ కారణం నమోదు చేయండి (లైన్ 1a)]`
- **Blind Back-Translation (Before):** `(Id10464) [Record the immediate cause of death from the certificate (line 1a)]`
- **Corrected Text:** `(Id10464) [మరణ ధృవీకరణ పత్రం నుండి తక్షణ మరణ కారణం నమోదు చేయండి (లైన్ 1a)]`
- **Verified Back-Translation (After):** `(Id10464) [Record the immediate cause of death from the death certificate (Line 1a)]`
- **Clinical / Verbal Autopsy Rationale:** Align certificate phrasing ('మరణ ధృవీకరణ పత్రం నుండి') and '(లైన్ 1a)' across MCCOD labels.

### M208. `question / Id10010c / hint`
- **Item:** `question / Id10010c / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Enter "NA" if ID of interviewer is not available.`
- **Previous Text:** `ఇంటర్వ్యూయర్ ID అందుబాటులో లేకపోతే "NA" అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If the interviewer ID is not available, enter "NA".`
- **Corrected Text:** `ఇంటర్వ్యూయర్ ఐడీ అందుబాటులో లేకపోతే "NA" అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If the interviewer ID is not available, enter "NA".`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ID, NA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Retains Latin 'ID' and '"NA"'.)

### M209. `question / Id10002 / hint`
- **Item:** `question / Id10002 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:red">Should be completed by the central office.HIGH corresponds to more than 1% of deaths due to HIV/AIDS, LOW around 0.1%, VERY LOW  less than 0.01%. Filling in during the interview is not mandatory. Usually the value is predetermined for the region.</span>`
- **Previous Text:** `<span style="color:red">దీనిని సెంట్రల్ ఆఫీస్ పూర్తి చేయాలి. HIGH అంటే హెచ్‌ఐవి/ఎయిడ్స్ (HIV/AIDS) వల్ల సంభవించే మరణాలలో 1% కంటే ఎక్కువ, LOW అంటే దాదాపు 0.1%, VERY LOW అంటే 0.01% కంటే తక్కువ. ఇంటర్వ్యూ సమయంలో దీనిని పూరించడం తప్పనిసరి కాదు. సాధారణంగా ఈ విలువ ఆ ప్రాంతానికి ముందే నిర్ణయించబడుతుంది.</span>`
- **Blind Back-Translation (Before):** `<span style="color:red">This must be completed by the Central Office. HIGH means more than 1% of deaths caused by HIV/AIDS (హెచ్‌ఐవి/ఎయిడ్స్ (HIV/AIDS)), LOW means approximately 0.1%, VERY LOW means less than 0.01%. Filling this during the interview is not mandatory. Usually this value is predetermined for that area.</span>`
- **Corrected Text:** `<span style="color:red">దీనిని సెంట్రల్ ఆఫీస్ పూర్తి చేయాలి. ఎక్కువ అంటే మొత్తం మరణాలలో 1% కంటే ఎక్కువ హెచ్‌ఐవి/ఎయిడ్స్ వల్ల సంభవించడం, తక్కువ అంటే దాదాపు 0.1%, చాలా తక్కువ అంటే 0.01% కంటే తక్కువ. ఇంటర్వ్యూ సమయంలో దీనిని పూరించడం తప్పనిసరి కాదు. సాధారణంగా ఈ విలువ ఆ ప్రాంతానికి ముందే నిర్ణయించబడుతుంది.</span>`
- **Verified Back-Translation (After):** `<span style="color:red">This must be completed by the Central Office. High means more than 1% of total deaths occurring due to HIV/AIDS, low means approximately 0.1%, very low means less than 0.01%. Filling this during the interview is not mandatory. Usually this value is pre-determined for that area.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIGH, HIV/AIDS, LOW, VERY` inside Telugu-script string; localize/transliterate into Telugu script.; Round 2: fix HIV/AIDS >1% denominator inversion to >1% of total deaths. (BT note: Retains English tokens HIGH, LOW, VERY LOW, HIV/AIDS; transliterates 'Central Office' (సెంట్రల్ ఆఫీస్).) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M210. `question / Id10003 / hint`
- **Item:** `question / Id10003 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:red">Should be completed by the central office.HIGH corresponds to more than 1% of deaths due to malaria, LOW around 0.1%, VERY LOW less than 0.01%. Filling in during the interview is not mandatory. Usually the value is predetermined for the region.</span>`
- **Previous Text:** `<span style="color:red">దీనిని సెంట్రల్ ఆఫీస్ పూర్తి చేయాలి. HIGH అంటే మలేరియా వల్ల సంభవించే మరణాలలో 1% కంటే ఎక్కువ, LOW అంటే దాదాపు 0.1%, VERY LOW అంటే 0.01% కంటే తక్కువ. ఇంటర్వ్యూ సమయంలో దీనిని పూరించడం తప్పనిసరి కాదు. సాధారణంగా ఈ విలువ ఆ ప్రాంతానికి ముందే నిర్ణయించబడుతుంది.</span>`
- **Blind Back-Translation (Before):** `<span style="color:red">This must be completed by the Central Office. HIGH means more than 1% of deaths caused by malaria, LOW means approximately 0.1%, VERY LOW means less than 0.01%. Filling this during the interview is not mandatory. Usually this value is predetermined for that area.</span>`
- **Corrected Text:** `<span style="color:red">దీనిని సెంట్రల్ ఆఫీస్ పూర్తి చేయాలి. ఎక్కువ అంటే మొత్తం మరణాలలో 1% కంటే ఎక్కువ మలేరియా వల్ల సంభవించడం, తక్కువ అంటే దాదాపు 0.1%, చాలా తక్కువ అంటే 0.01% కంటే తక్కువ. ఇంటర్వ్యూ సమయంలో దీనిని పూరించడం తప్పనిసరి కాదు. సాధారణంగా ఈ విలువ ఆ ప్రాంతానికి ముందే నిర్ణయించబడుతుంది.</span>`
- **Verified Back-Translation (After):** `<span style="color:red">This must be completed by the Central Office. High means more than 1% of total deaths occurring due to malaria, low means approximately 0.1%, very low means less than 0.01%. Filling this during the interview is not mandatory. Usually this value is pre-determined for that area.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIGH, LOW, VERY` inside Telugu-script string; localize/transliterate into Telugu script.; Round 2: fix malaria >1% denominator inversion to >1% of total deaths. (BT note: Retains English tokens HIGH, LOW, VERY LOW; transliterates 'Central Office' (సెంట్రల్ ఆఫీస్).) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M211. `question / age_group / hint`
- **Item:** `question / age_group / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `(1) Neonatal 0-27 completed days; (2) Child 28 days - through 11 years; (3) Adult - above 12 years.`
- **Previous Text:** `(1) నవజాత శిశువు: 0-27 పూర్తి అయిన రోజులు; (2) చిన్నపిల్లలు: 28 రోజుల నుండి 11 సంవత్సరాలు; (3) పెద్దవారు: 12 సంవత్సరాలకు పైబడి.`
- **Blind Back-Translation (Before):** `(1) Newborn infant (neonate): 0-27 completed days; (2) Young children: from 28 days to 11 years; (3) Adults: above 12 years.`
- **Corrected Text:** `(1) నవజాత శిశువు: 0-27 పూర్తి అయిన రోజులు; (2) చిన్నపిల్లలు: 28 రోజుల నుండి 11 సంవత్సరాలు; (3) పెద్దవారు: 12 సంవత్సరాలు మరియు అంతకంటే ఎక్కువ.`
- **Verified Back-Translation (After):** `(1) Neonate: 0-27 completed days; (2) Child: 28 days to 11 years; (3) Adult: 12 years and above.`
- **Clinical / Verbal Autopsy Rationale:** Age boundary wording: `'12 సంవత్సరాలకు పైబడి'` ('above/over 12 years') sounds like `> 12` instead of `'12 సంవత్సరాలు మరియు అంతకంటే ఎక్కువ'` (`>= 12 years`). (BT note: Note boundary: '12 సంవత్సరాలకు పైబడి' literally means 'above/over 12 years' (rather than '12 years and above').)

### M212. `question / Id10051 / hint`
- **Item:** `question / Id10051 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If you choose 'No', this question allows to skip asking details about place of residence, education, and family. The question on marriage status will always be asked for adults.`
- **Previous Text:** `మీరు 'కాదు' అని ఎంచుకుంటే, నివాస స్థలం, విద్య మరియు కుటుంబ వివరాల గురించి అడగడాన్ని దాటవేయడానికి ఈ ప్రశ్న వీలు కల్పిస్తుంది. పెద్దవారికి వైవాహిక స్థితి గురించిన ప్రశ్న ఎల్లప్పుడూ అడగబడుతుంది.`
- **Blind Back-Translation (Before):** `If you select 'No' ('కాదు'), this question enables skipping asking about place of residence, education, and family details. For adults, the question about marital status is always asked.`
- **Corrected Text:** `మీరు 'లేదు' అని ఎంచుకుంటే, నివాస స్థలం, విద్య మరియు కుటుంబ వివరాల గురించి అడగడాన్ని దాటవేయడానికి ఈ ప్రశ్న వీలు కల్పిస్తుంది. పెద్దవారికి వైవాహిక స్థితి గురించిన ప్రశ్న ఎల్లప్పుడూ అడగబడుతుంది.`
- **Verified Back-Translation (After):** `If you select 'No', this question enables skipping asking about place of residence, education, and family/household details. For adults, the question about marital status is always asked.`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`. (BT note: Quotes 'కాదు' for 'No'.)

### M213. `question / Id10054 / hint`
- **Item:** `question / Id10054 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Specify here village and district. A question on the facility and circumstances will be asked later. Enter a “-“ if this information is not available.`
- **Previous Text:** `ఇక్కడ గ్రామం మరియు జిల్లాను పేర్కొనండి. ఆరోగ్య కేంద్రం మరియు పరిస్థితుల గురించిన ప్రశ్న తర్వాత అడగబడుతుంది. ఈ సమాచారం అందుబాటులో లేకపోతే “-“ అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Specify the village and district here. The question about the health facility and circumstances will be asked later. If this information is not available, enter “-“.`
- **Corrected Text:** `ఇక్కడ గ్రామం మరియు జిల్లాను పేర్కొనండి. ఆరోగ్య కేంద్రం మరియు పరిస్థితుల గురించిన ప్రశ్న తర్వాత అడగబడుతుంది. ఈ సమాచారం అందుబాటులో లేకపోతే “-” అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Specify the village and district here. The question about health facility and circumstances/conditions will be asked later. If this information is not available, enter “-”.`
- **Clinical / Verbal Autopsy Rationale:** Malformed quote pair `'“-“'` (two opening curly quotes); normalize to `'“-”'` or `'"-"'`.

### M214. `question / Id10057 / hint`
- **Item:** `question / Id10057 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:red">Should be completed as instructed by the central office.</span>`
- **Previous Text:** `<span style="color:red">ప్రధాన కార్యాలయం ఇచ్చిన సూచనల ప్రకారం పూర్తి చేయాలి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:red">Must be completed according to the instructions given by the head office.</span>`
- **Corrected Text:** `<span style="color:red">సెంట్రల్ ఆఫీస్ ఇచ్చిన సూచనల ప్రకారం పూర్తి చేయాలి.</span>`
- **Verified Back-Translation (After):** `<span style="color:red">Must be completed according to the instructions given by the central office.</span>`
- **Clinical / Verbal Autopsy Rationale:** Term drift vs `Id10002..04|hint`: uses `'ప్రధాన కార్యాలయం'` instead of `'సెంట్రల్ ఆఫీస్'`. (BT note: Uses 'ప్రధాన కార్యాలయం' (head/main office) here vs 'సెంట్రల్ ఆఫీస్' in Id10002-Id10004.)

### M215. `question / Id10106 / hint`
- **Item:** `question / Id10106 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the baby first cry within 5 minutes (interviewer to enter 4 minutes) or after more than 5 minutes (interviewer to enter 6 minutes)? For don't know, enter "99." For refused, enter "88." If the respondent says the baby never cried, go back and enter "No" to Id10104, "Did the baby ever cry?"`
- **Previous Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: బిడ్డ పుట్టిన 5 నిమిషాల్లోపు మొదటిసారి ఏడ్చిందా (ఇంటర్వ్యూయర్ 4 నిమిషాలు అని నమోదు చేయాలి) లేక 5 నిమిషాల కంటే ఎక్కువ సమయం తర్వాత ఏడ్చిందా (ఇంటర్వ్యూయర్ 6 నిమిషాలు అని నమోదు చేయాలి)? తెలియదు అయితే, "99" నమోదు చేయండి. నిరాకరిస్తే, "88" నమోదు చేయండి. బిడ్డ అసలు ఏడవలేదని సమాధానమిచ్చే వ్యక్తి చెబితే, వెనక్కి వెళ్లి Id10104, "బిడ్డ ఎప్పుడైనా ఏడ్చిందా?" అనే ప్రశ్నకు "కాదు/లేదు" అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask like this: Did the baby cry for the first time within 5 minutes of birth (interviewer should enter 4 minutes) or did it cry after more than 5 minutes (interviewer should enter 6 minutes)? If don't know, enter "99". If refused, enter "88". If the respondent says the baby did not cry at all, go back and enter "No" ("కాదు/లేదు") for question Id10104, "Did the baby ever cry?".`
- **Corrected Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: బిడ్డ పుట్టిన 5 నిమిషాల్లోపు మొదటిసారి ఏడ్చిందా (ఇంటర్వ్యూయర్ 4 నిమిషాలు అని నమోదు చేయాలి) లేక 5 నిమిషాల కంటే ఎక్కువ సమయం తర్వాత ఏడ్చిందా (ఇంటర్వ్యూయర్ 6 నిమిషాలు అని నమోదు చేయాలి)? తెలియదు అయితే, "99" అని నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే, "88" అని నమోదు చేయండి. బిడ్డ అసలు ఏడవలేదని సమాధానమిచ్చే వ్యక్తి చెబితే, వెనక్కి వెళ్లి Id10104, "బిడ్డ ఎప్పుడైనా ఏడ్చిందా?" అనే ప్రశ్నకు "లేదు" అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If the respondent cannot give an answer, ask like this: Did the baby cry for the first time within 5 minutes of birth (interviewer should enter 4 minutes) or did it cry after more than 5 minutes (interviewer should enter 6 minutes)? If don't know, enter "99". If refused to answer, enter "88". If the respondent says the baby did not cry at all, go back and enter "No" for the question Id10104, "Did the baby ever cry?".`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`. (BT note: Quotes "కాదు/లేదు" for No.)

### M216. `question / Id10116 / hint`
- **Item:** `question / Id10116 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Macerated means the body was pulpy. This indicates that the baby has been dead inside the mother for some time.`
- **Previous Text:** `మాసరేటెడ్ అంటే శరీరం గుజ్జులా మెత్తబడటం. బిడ్డ తల్లి గర్భంలోనే కొంత సమయం క్రితం మరణించిందని ఇది సూచిస్తుంది.`
- **Blind Back-Translation (Before):** `Macerated (మాసరేటెడ్) means the body becoming soft like pulp. This indicates that the baby died in the mother's womb some time ago.`
- **Corrected Text:** `చర్మం ఊడిపోతూ శరీరం మెత్తబడి, గుజ్జులా మారిపోవడం అంటే బిడ్డ తల్లి గర్భంలోనే కొంత సమయం క్రితం మరణించిందని ఇది సూచిస్తుంది.`
- **Verified Back-Translation (After):** `Skin peeling off and the body becoming soft and turning pulpy/mushy indicates that the baby died some time ago inside the mother's womb.`
- **Clinical / Verbal Autopsy Rationale:** Opaque phonetic transliteration `'మాసరేటెడ్'` without plain Telugu phrasing (`'శరీరం మృదువుగా/మెత్తబడిన స్థితి'`). (BT note: Starts with transliterated English medical term 'మాసరేటెడ్' (Macerated) followed by plain Telugu explanation.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M217. `question / Id10077_a / hint`
- **Item:** `question / Id10077_a / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Establish whether the deceased died within 7 days or more of the accident or injury that led to death. This is important as it will determine the length of the VA interview. If within 7 days then the deceased likely died from the accident or injury and only maternal questions will be asked in addition to the injury section. If more than 7 days, the full VA interview will be conducted.`
- **Previous Text:** `మరణానికి దారితీసిన ప్రమాదం లేదా గాయం జరిగిన 7 రోజుల్లోపు లేదా అంతకంటే ఎక్కువ రోజుల తర్వాత మరణించిన వ్యక్తి చనిపోయారా అనేది నిర్ధారించండి. ఇది చాలా ముఖ్యం ఎందుకంటే ఇది VA ఇంటర్వ్యూ సమయాన్ని నిర్ణయిస్తుంది. 7 రోజుల్లోపు అయితే, మరణించిన వ్యక్తి బహుశా ఆ ప్రమాదం లేదా గాయం వల్లే చనిపోయి ఉండవచ్చు మరియు గాయాల విభాగానికి అదనంగా కేవలం ప్రసూతి సంబంధిత ప్రశ్నలు మాత్రమే అడగబడతాయి. 7 రోజుల కంటే ఎక్కువైతే, పూర్తి VA ఇంటర్వ్యూ నిర్వహించబడుతుంది.`
- **Blind Back-Translation (Before):** `Confirm whether the deceased person died within 7 days or after more days than that following the accident or injury that led to death. This is very important because it determines the duration of the VA interview. If within 7 days, the deceased person probably died due to that accident or injury itself, and in addition to the injuries section, only maternity-related questions will be asked. If more than 7 days, a full VA interview will be conducted.`
- **Corrected Text:** `మరణానికి దారితీసిన ప్రమాదం లేదా గాయం జరిగిన 7 రోజుల్లోపు లేదా అంతకంటే ఎక్కువ రోజుల తర్వాత మరణించిన వ్యక్తి చనిపోయారా అనేది నిర్ధారించండి. ఇది చాలా ముఖ్యం ఎందుకంటే ఇది వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూ సమయాన్ని నిర్ణయిస్తుంది. 7 రోజుల్లోపు అయితే, మరణించిన వ్యక్తి బహుశా ఆ ప్రమాదం లేదా గాయం వల్లే చనిపోయి ఉండవచ్చు మరియు గాయాల విభాగానికి అదనంగా కేవలం ప్రసూతి సంబంధిత ప్రశ్నలు మాత్రమే అడగబడతాయి. 7 రోజుల కంటే ఎక్కువైతే, పూర్తి వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూ నిర్వహించబడుతుంది.`
- **Verified Back-Translation (After):** `Confirm whether the deceased person died within 7 days or after more days than that of the accident or injury that led to death. This is very important because it determines the duration/time of the verbal autopsy interview. If within 7 days, the deceased person probably died due to that accident or injury itself, and in addition to the injuries section, only maternity/obstetric-related questions will be asked. If more than 7 days, the full verbal autopsy interview will be conducted.`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Retains Latin abbreviation 'VA' twice.)

### M218. `question / Id10082 / hint`
- **Item:** `question / Id10082 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Non-road transport injuries include those involving air (e.g. plane), rail (e.g. train), sea or river (e.g. boat, canoe) transportation.`
- **Previous Text:** `రోడ్డుతర రవాణా గాయాలలో గగనతల (ఉదా. విమానం), రైలు (ఉదా. రైలుబండి), సముద్రం లేదా నది (ఉదా. పడవ, చిన్న పడవ) రవాణా వంటివి ఉంటాయి.`
- **Blind Back-Translation (Before):** `Non-road transport injuries include air (e.g. airplane), rail (e.g. train), sea or river (e.g. boat, small boat) transport.`
- **Corrected Text:** `రోడ్డేతర రవాణా గాయాలలో గగనతల (ఉదా. విమానం), రైలు (ఉదా. రైలుబండి), సముద్రం లేదా నది (ఉదా. పడవ, చిన్న పడవ) రవాణా వంటివి ఉంటాయి.`
- **Verified Back-Translation (After):** `Non-road transport injuries include air (e.g. aeroplane), rail (e.g. train), sea or river (e.g. boat, small boat/canoe) transport.`
- **Clinical / Verbal Autopsy Rationale:** Sandhi typo: `'రోడ్డుతర'` misspells `'రోడ్డేతర'` ('non-road'). (BT note: Note typo/neologism 'రోడ్డుతర' (intended 'రోడ్డేతర' = non-road).)

### M219. `question / id10120_unit / hint`
- **Item:** `question / id10120_unit / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was s(h)e ill for less than 3 weeks (interviewer enter 14 days); or more that three weeks (interviewer to enter 1 month) before death?`
- **Previous Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: మరణానికి ముందు ఆ వ్యక్తి 3 వారాల కంటే తక్కువ సమయం అనారోగ్యంతో ఉన్నారా (ఇంటర్వ్యూయర్ 14 రోజులు అని నమోదు చేయాలి); లేదా మూడు వారాల కంటే ఎక్కువ సమయం అనారోగ్యంతో ఉన్నారా (ఇంటర్వ్యూయర్ 1 నెల అని నమోదు చేయాలి)?`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask like this: Was the person ill for less than 3 weeks before death (interviewer should enter 14 days); or ill for more than three weeks (interviewer should enter 1 month)?`
- **Corrected Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: మరణానికి ముందు ఆ వ్యక్తి 3 వారాల కంటే తక్కువ సమయం అనారోగ్యంతో ఉన్నారా (ఇంటర్వ్యూయర్ 14 రోజులు అని నమోదు చేయాలి); లేదా కనీసం 3 వారాలు (3 వారాలు లేదా అంతకంటే ఎక్కువ) అనారోగ్యంతో ఉన్నారా (ఇంటర్వ్యూయర్ 1 నెల అని నమోదు చేయాలి)?`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask as follows: Before death, was the person ill for less than 3 weeks (the interviewer should enter 14 days); or ill for at least 3 weeks (3 weeks or more) (the interviewer should enter 1 month)?`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'3 వారాల కంటే తక్కువ'` (<3 weeks) vs `'3 వారాల కంటే ఎక్కువ'` (>3 weeks), leaving exact 3 weeks orphaned; align upper branch to `'కనీసం 3 వారాలు'` (>=3 weeks).

### M220. `question / Id10148_units / hint`
- **Item:** `question / Id10148_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the fever last less than 1 week (interviewer to enter 6 days); less than two weeks (interviewer to enter 13 days); or more than 2 weeks( interviewer to enter 15 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: జ్వరం 1 వారం కంటే తక్కువ రోజులు ఉందా (ఇంటర్వ్యూయర్ 6 రోజులు అని నమోదు చేయాలి); రెండు వారాల కంటే తక్కువ ఉందా (ఇంటర్వ్యూయర్ 13 రోజులు అని నమోదు చేయాలి); లేదా 2 వారాల కంటే ఎక్కువ ఉందా (ఇంటర్వ్యూయర్ 15 రోజులు అని నమోదు చేయాలి)? ఏదైనా 1 యూనిట్ మాత్రమే నమోదు చేయండి: 0-30 రోజులు లేదా 1-60 నెలలు. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask like this: Was the fever present for less than 1 week (interviewer should enter 6 days); was it less than two weeks (interviewer should enter 13 days); or was it more than 2 weeks (interviewer should enter 15 days)? Enter only any 1 unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: జ్వరం 1 వారం కంటే తక్కువ రోజులు ఉందా (ఇంటర్వ్యూయర్ 6 రోజులు అని నమోదు చేయాలి); రెండు వారాల కంటే తక్కువ ఉందా (ఇంటర్వ్యూయర్ 13 రోజులు అని నమోదు చేయాలి); లేదా కనీసం 2 వారాలు (2 వారాలు లేదా అంతకంటే ఎక్కువ) ఉందా (ఇంటర్వ్యూయర్ 15 రోజులు అని నమోదు చేయాలి)? ఏదైనా 1 యూనిట్ మాత్రమే నమోదు చేయండి: 0-30 రోజులు లేదా 1-60 నెలలు. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask like this: Did the fever last less than 1 week in days (interviewer should enter 6 days); did it last less than two weeks (interviewer should enter 13 days); or did it last at least 2 weeks (2 weeks or more) (interviewer should enter 15 days)? Enter only any 1 unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'2 వారాల కంటే తక్కువ'` (<2 weeks) vs `'2 వారాల కంటే ఎక్కువ'` (>2 weeks), leaving exact 2 weeks orphaned; align upper branch to `'కనీసం 2 వారాలు'` (>=2 weeks).

### M221. `question / Id10167_units / hint`
- **Item:** `question / Id10167_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the difficulty breathing last for less than 2 weeks (interviewer to enter 13 days), or for at least 2 weeks (interviewer to enter 15 days)?`
- **Previous Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: శ్వాస తీసుకోవడంలో ఇబ్బంది 2 వారాల కంటే తక్కువ సమయం ఉందా (ఇంటర్వ్యూయర్ 13 రోజులు అని నమోదు చేయాలి), లేదా కనీసం 2 వారాల పాటు ఉందా (ఇంటర్వ్యూయర్ 15 రోజులు అని నమోదు చేయాలి)?`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask like this: Was the difficulty in breathing present for less than 2 weeks (interviewer should enter 13 days), or was it present for at least 2 weeks (interviewer should enter 15 days)?`
- **Corrected Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: వేగంగా శ్వాస తీసుకోవడం 2 వారాల కంటే తక్కువ సమయం ఉందా (ఇంటర్వ్యూయర్ 13 రోజులు అని నమోదు చేయాలి), లేదా కనీసం 2 వారాల పాటు ఉందా (ఇంటర్వ్యూయర్ 15 రోజులు అని నమోదు చేయాలి)?`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask like this: Did the fast breathing last less than 2 weeks (interviewer should enter 13 days), or did it last for at least 2 weeks (interviewer should enter 15 days)?`
- **Clinical / Verbal Autopsy Rationale:** Wrong clinical symptom in fallback prompt (copied EN typo): prompts `'శ్వాస తీసుకోవడంలో ఇబ్బంది'` ('difficulty breathing') instead of fast breathing (`'వేగంగా శ్వాస తీసుకోవడం'`). (BT note: DEFECT: Target says 'శ్వాస తీసుకోవడంలో ఇబ్బంది' ('difficulty in breathing') instead of 'వేగంగా శ్వాస తీసుకోవడం' ('fast breathing', which is the question in CTX Id10167_units)!) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M222. `question / Id10176 / hint`
- **Item:** `question / Id10176 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `If the respondent is unable to answer, prompt: Did s(h)e have chest paint for less than 3 days before death (interviewer to enter 2 days), or for at least more than 3 days before death (interviewer to enter 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: వారికి మరణానికి ముందు 3 రోజుల కంటే తక్కువ సమయం ఛాతీ నొప్పి ఉందా (ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి), లేదా మరణానికి ముందు కనీసం 3 రోజుల కంటే ఎక్కువ సమయం ఉందా (ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి)? 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు. తెలియకపోతే, "99" అని నమోదు చేయండి. తిరస్కరిస్తే, "88" అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask like this: Did they have chest pain for less than 3 days before death (interviewer should enter 2 days), or for at least more than 3 days before death (interviewer should enter 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. If unknown, enter "99". If refused, enter "88".`
- **Corrected Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: వారికి మరణానికి ముందు 3 రోజుల కంటే తక్కువ సమయం ఛాతీ నొప్పి ఉందా (ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి), లేదా మరణానికి ముందు కనీసం 3 రోజుల పాటు ఉందా (ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి)? 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు. తెలియకపోతే, "99" అని నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే, "88" అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask like this: Did they have chest pain for less than 3 days before death (interviewer should enter 2 days), or did it last for at least 3 days before death (interviewer should enter 4 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days. If unknown, enter "99". If refused to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Conflated comparator `'కనీసం 3 రోజుల కంటే ఎక్కువ'` ('at least more than 3 days') leaving exact 3 days ambiguous/excluded, plus uses glossary-violating `'తిరస్కరిస్తే'` instead of `'నిరాకరిస్తే'`. Option-quote / skip-clause / refuse-term mismatch: uses rejected `'తిరస్కరించు'` instead of glossary `'నిరాకరించు'`. (BT note: Note conflated comparator 'కనీసం 3 రోజుల కంటే ఎక్కువ సమయం' ('at least more than 3 days' — mixing 'at least 3 days' and 'more than 3 days').) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M223. `question / Id10190_units / hint`
- **Item:** `question / Id10190_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did s(h)e vomit for less than 3 days (interviewer to enter 2 days), or for more than 3 days (interviewer to enter 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: ఆయన/ఆమెకు 3 రోజుల కంటే తక్కువ రోజులు వాంతులు అయ్యాయా (ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి), లేదా 3 రోజుల కంటే ఎక్కువ రోజులు అయ్యాయా (ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి)? ఏదైనా ఒక యూనిట్‌ను మాత్రమే నమోదు చేయండి: 0-30 రోజులు లేదా 1-60 నెలలు. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask like this: Did he/she vomit for less than 3 days (interviewer should enter 2 days), or for more than 3 days (interviewer should enter 4 days)? Enter only any one unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: ఆయన/ఆమెకు 3 రోజుల కంటే తక్కువ రోజులు వాంతులు అయ్యాయా (ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి), లేదా కనీసం 3 రోజులు (3 రోజులు లేదా అంతకంటే ఎక్కువ) వాంతులు అయ్యాయా (ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి)? ఏదైనా ఒక యూనిట్‌ను మాత్రమే నమోదు చేయండి: 0-30 రోజులు లేదా 1-60 నెలలు. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask like this: Did he/she have vomiting for less than 3 days (interviewer should enter 2 days), or did he/she have vomiting for at least 3 days (3 days or more) (interviewer should enter 4 days)? Enter only any one unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'3 రోజుల కంటే తక్కువ'` (<3 days) vs `'3 రోజుల కంటే ఎక్కువ'` (>3 days), leaving exact 3 days orphaned; align upper branch to `'కనీసం 3 రోజులు'` (>=3 days). (BT note: Note comparator '3 రోజుల కంటే ఎక్కువ రోజులు' ('more than 3 days', leaving exact 3 days uncovered, vs 'at least 3 days').)

### M224. `question / Id10192 / hint`
- **Item:** `question / Id10192 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `In some instances, there could be minor bleeding into the stomach that accumulates over some time before triggering vomiting. In these cases, the content of the vomit does not appear as bright red - as the blood gets mixed with other stomach contents, it changes colour to a blackish, semisolid substance - that may look like coffee grounds.`
- **Previous Text:** `కొన్ని సందర్భాల్లో, వాంతులు కావడానికి ముందు కొంత సమయం పాటు కడుపులోకి కొద్దిగా రక్తం కారడం జరిగి పేరుకుపోవచ్చు. ఇలాంటి సందర్భాలలో, వాంతిలోని పదార్థం ముదురు ఎరుపు రంగులో కనిపించదు - రక్తం కడుపులోని ఇతర పదార్థాలతో కలిసిపోవడం వల్ల, అది కాఫీ పొడిలా కనిపించే నల్లటి, ముద్దలాంటి పదార్థంగా రంగు మారుతుంది.`
- **Blind Back-Translation (Before):** `In some cases, before vomiting occurs, a small amount of blood may leak into the stomach and accumulate over some time. In such cases, the material in the vomit does not appear dark red - because the blood mixes with other substances in the stomach, it changes color into a black, lumpy substance that looks like coffee powder (grounds).`
- **Corrected Text:** `కొన్ని సందర్భాల్లో, వాంతులు కావడానికి ముందు కొంత సమయం పాటు కడుపులోకి కొద్దిగా రక్తం కారడం జరిగి పేరుకుపోవచ్చు. ఇలాంటి సందర్భాలలో, వాంతిలోని పదార్థం ప్రకాశవంతమైన ఎరుపు రంగులో కనిపించదు - రక్తం కడుపులోని ఇతర పదార్థాలతో కలిసిపోవడం వల్ల, అది కాఫీ పొడిలా కనిపించే నల్లటి, ముద్దలాంటి పదార్థంగా రంగు మారుతుంది.`
- **Verified Back-Translation (After):** `In some cases, a small amount of bleeding into the stomach may occur and accumulate for some time before vomiting occurs. In such cases, the vomited material does not appear bright red - because the blood mixes with other substances in the stomach, it changes colour into a black, lumpy/clotted substance that looks like coffee grounds.`
- **Clinical / Verbal Autopsy Rationale:** Color shift: translates `'bright red'` as `'ముదురు ఎరుపు'` ('dark red'!) instead of `'ప్రకాశవంతమైన ఎరుపు'`. (BT note: Says 'ముదురు ఎరుపు రంగులో కనిపించదు' ('does not appear dark red', probably translating 'bright red' as 'ముదురు ఎరుపు' = dark red!).) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M225. `question / Id10220 / hint`
- **Item:** `question / Id10220 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Convulsions are rapid twitching or jerking movements of the whole body (i.e. both arms and both legs), which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements.`
- **Previous Text:** `మూర్ఛ (ఫిట్స్) అంటే మొత్తం శరీరం (అనగా రెండు చేతులు మరియు రెండు కాళ్లు) వేగంగా కొట్టుకోవడం లేదా అదిరిపడటం, ఇది తరచుగా స్పృహ తప్పడంతో తగ్గుతుంది. మూర్ఛకి సాధారణ వాడుక పదం ఫిట్స్, మరియు అలాంటి కదలికలకు తరచుగా స్థానిక పదం ఉంటుంది.`
- **Blind Back-Translation (Before):** `Convulsions (fits) mean rapid thrashing or jerking of the entire body (i.e. both arms and both legs), which often subsides with loss of consciousness. The common colloquial word for convulsions is fits (ఫిట్స్), and there is often a local term for such movements.`
- **Corrected Text:** `మూర్ఛ (ఫిట్స్) అంటే మొత్తం శరీరం (అనగా రెండు చేతులు మరియు రెండు కాళ్లు) వేగంగా కొట్టుకోవడం లేదా అదిరిపడటం, దీనితో పాటు తరచుగా స్పృహ తప్పడం జరుగుతుంది. మూర్ఛకి సాధారణ వాడుక పదం ఫిట్స్, మరియు అలాంటి కదలికలకు తరచుగా స్థానిక పదం ఉంటుంది.`
- **Verified Back-Translation (After):** `Convulsions (fits) mean rapid jerking or twitching of the whole body (i.e. both arms and both legs), which is often accompanied by loss of consciousness. The common colloquial word for convulsions is fits, and there is often a local term for such movements.`
- **Clinical / Verbal Autopsy Rationale:** Clinically inverted seizure progression (literal `'subside with'`): `'స్పృహ తప్పడంతో తగ్గుతుంది'` literally says convulsions 'decrease/subside with loss of consciousness' rather than being accompanied by/progressing into unconsciousness. (BT note: Note 'ఇది తరచుగా స్పృహ తప్పడంతో తగ్గుతుంది' literally says 'which often subsides/decreases with loss of consciousness' (likely mistranslating 'often accompanied by loss of consciousness'!).) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M226. `question / Id10234 / hint`
- **Item:** `question / Id10234 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the skin rash last for less than 1 week (interviewer to enter 6 days), or for at least 1 week (interviewer to enter 8 days)? . Less than 1 day or 24 hours = 0 days; 1 week=7 days; 1 month=30 days. Enter "99" for "don't know." Enter "88" for "refuse."`
- **Previous Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: చర్మంపై దద్దుర్లు 1 వారం కంటే తక్కువ కాలం ఉన్నాయా (ఇంటర్వ్యూయర్ 6 రోజులు అని నమోదు చేయాలి), లేదా కనీసం 1 వారం పాటు ఉన్నాయా (ఇంటర్వ్యూయర్ 8 రోజులు అని నమోదు చేయాలి)? . 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు; 1 నెల = 30 రోజులు. "తెలియదు" అనే దానికి "99" అని నమోదు చేయండి. "నిరాకరించారు" అనే దానికి "88" అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask like this: Was the skin rash present for less than 1 week (interviewer should enter 6 days), or for at least 1 week (interviewer should enter 8 days)? . Less than 1 day or 24 hours = 0 days; 1 week = 7 days; 1 month = 30 days. Enter "99" for "Don't know". Enter "88" for "Refused".`
- **Corrected Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: చర్మంపై దద్దుర్లు 1 వారం కంటే తక్కువ కాలం ఉన్నాయా (ఇంటర్వ్యూయర్ 6 రోజులు అని నమోదు చేయాలి), లేదా కనీసం 1 వారం పాటు ఉన్నాయా (ఇంటర్వ్యూయర్ 8 రోజులు అని నమోదు చేయాలి)? 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు; 1 నెల = 30 రోజులు. "తెలియదు" అనే దానికి "99" అని నమోదు చేయండి. "సమాధానం చెప్పడానికి నిరాకరించారు" అనే దానికి "88" అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask like this: Did the skin rash last less than 1 week (interviewer should enter 6 days), or did it last for at least 1 week (interviewer should enter 8 days)? Less than 1 day or 24 hours = 0 days; 1 week = 7 days; 1 month = 30 days. For "Don't know", enter "99". For "Refused to answer", enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Stray terminal punctuation `'? .'` after Telugu question. (BT note: Has stray '? .' punctuation after the bracketed clause.)

### M227. `question / Id10250_units / hint`
- **Item:** `question / Id10250_units / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the swelling last for less than 3 days (interviewer to enter 2 days), or for more than 3 days (interviewer to enter 4 days)?  Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Previous Text:** `సమాధానమిచ్చే వ్యక్తి చెప్పలేకపోతే, ఇలా అడగండి: వాపు 3 రోజుల కంటే తక్కువ ఉందా (ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి), లేదా 3 రోజుల కంటే ఎక్కువ ఉందా (ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి)? 1 ప్రమాణాన్ని మాత్రమే నమోదు చేయండి: 0-30 రోజులు లేదా 1-60 నెలలు. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Blind Back-Translation (Before):** `If the respondent cannot tell, ask like this: Was the swelling present for less than 3 days (interviewer should enter 2 days), or for more than 3 days (interviewer should enter 4 days)? Enter only 1 unit: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Corrected Text:** `సమాధానమిచ్చే వ్యక్తి చెప్పలేకపోతే, ఇలా అడగండి: వాపు 3 రోజుల కంటే తక్కువ ఉందా (ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి), లేదా కనీసం 3 రోజులు (3 రోజులు లేదా అంతకంటే ఎక్కువ) ఉందా (ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి)? 1 ప్రమాణాన్ని మాత్రమే నమోదు చేయండి: 0-30 రోజులు లేదా 1-60 నెలలు. 1 రోజు లేదా 24 గంటల కంటే తక్కువ = 0 రోజులు; 1 వారం = 7 రోజులు.`
- **Verified Back-Translation (After):** `If the respondent cannot tell, ask like this: Did the swelling last less than 3 days (interviewer should enter 2 days), or did it last at least 3 days (3 days or more) (interviewer should enter 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.`
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'3 రోజుల కంటే తక్కువ'` (<3 days) vs `'3 రోజుల కంటే ఎక్కువ'` (>3 days), leaving exact 3 days orphaned; align upper branch to `'కనీసం 3 రోజులు'` (>=3 days). (BT note: Note comparator '3 రోజుల కంటే ఎక్కువ' ('more than 3 days', leaving exact 3 days uncovered vs 'at least 3 days').)

### M228. `question / Id10296 / hint`
- **Item:** `question / Id10296 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the answer is "NO", please ensure that there was no chance the deceased had recently been pregnant.`
- **Previous Text:** `సమాధానం "కాదు" అయితే, మరణించిన వ్యక్తి ఇటీవల గర్భిణి అయి ఉండే అవకాశం ఏమీ లేదని దయచేసి నిర్ధారించుకోండి.`
- **Blind Back-Translation (Before):** `If the answer is "No" ("కాదు"), please make sure there is no chance that the deceased person could have been recently pregnant.`
- **Corrected Text:** `సమాధానం "లేదు" అయితే, మరణించిన వ్యక్తి ఇటీవల గర్భిణి అయి ఉండే అవకాశం ఏమీ లేదని దయచేసి నిర్ధారించుకోండి.`
- **Verified Back-Translation (After):** `If the answer is "No", please confirm that there is no possibility that the deceased person was recently pregnant.`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`. (BT note: Quotes "కాదు" for No.)

### M229. `question / Id10303 / hint`
- **Item:** `question / Id10303 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was the period overdue for less than 4 weeks (interviewer to enter 3 weeks) or for at least 4 weeks (interviewer to enter 5 weeks)?. Less than 1 week=0. 7 days=1 week. Enter "99" for "don't know." Enter "88" for "refuse."`
- **Previous Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: నెలసరి (పీరియడ్) రావాల్సిన సమయం 4 వారాల కంటే తక్కువగా దాటిపోయిందా (ఇంటర్వ్యూయర్ 3 వారాలు అని నమోదు చేయాలి) లేదా కనీసం 4 వారాలుగా దాటిపోయిందా (ఇంటర్వ్యూయర్ 5 వారాలు అని నమోదు చేయాలి)?. 1 వారం కంటే తక్కువ = 0. 7 రోజులు = 1 వారం. "తెలియదు" అయితే "99" నమోదు చేయండి. "తిరస్కరించారు" అయితే "88" నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask like this: Was her menstrual period (పీరియడ్) overdue by less than 4 weeks (interviewer should enter 3 weeks) or overdue by at least 4 weeks (interviewer should enter 5 weeks)?. Less than 1 week = 0. 7 days = 1 week. If "Don't know" enter "99". If "Refused" enter "88".`
- **Corrected Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: నెలసరి (పీరియడ్) రావాల్సిన సమయం 4 వారాల కంటే తక్కువగా దాటిపోయిందా (ఇంటర్వ్యూయర్ 3 వారాలు అని నమోదు చేయాలి) లేదా కనీసం 4 వారాలుగా దాటిపోయిందా (ఇంటర్వ్యూయర్ 5 వారాలు అని నమోదు చేయాలి)? 1 వారం కంటే తక్కువ = 0. 7 రోజులు = 1 వారం. "తెలియదు" అయితే "99" నమోదు చేయండి. "సమాధానం చెప్పడానికి నిరాకరించారు" అయితే "88" నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask as follows: Was the monthly period overdue by less than 4 weeks (the interviewer should enter 3 weeks) or overdue by at least 4 weeks (the interviewer should enter 5 weeks)? Less than 1 week = 0. 7 days = 1 week. If "Don't know", enter "99". If "Refused to answer", enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Glossary violation (`'తిరస్కరించారు'` instead of `'నిరాకరించారు'`) + doubled punctuation `'?.'. Option-quote / skip-clause / refuse-term mismatch: uses rejected `'తిరస్కరించు'` instead of glossary `'నిరాకరించు'`. (BT note: Has double punctuation '?.' and uses 'తిరస్కరించారు' for Refused.)

### M230. `question / Id10305 / hint`
- **Item:** `question / Id10305 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `A "Yes" response to this question means a foetus or baby remained in the mother's body after she died. If she was already in labour or actively aborting  - please answer "NO" to Id10305.`
- **Previous Text:** `ఈ ప్రశ్నకు "అవును" అని సమాధానం వస్తే, ఆమె మరణించిన తర్వాత కూడా పిండం లేదా బిడ్డ తల్లి శరీరంలోనే ఉండిపోయిందని అర్థం. ఆమెకు అప్పటికే పురిటి నొప్పులు వస్తూ ఉంటే లేదా గర్భం పోతూ/తీయించుకుంటూ ఉంటే - దయచేసి Id10305 ప్రశ్నకు "కాదు" అని సమాధానం ఇవ్వండి.`
- **Blind Back-Translation (Before):** `If the answer to this question is "Yes" ("అవును"), it means the fetus or baby remained inside the mother's body even after she died. If she was already having labor pains or was having a miscarriage/induced abortion - please answer "No" ("కాదు") to question Id10305.`
- **Corrected Text:** `ఈ ప్రశ్నకు "అవును" అని సమాధానం వస్తే, ఆమె మరణించిన తర్వాత కూడా పిండం లేదా బిడ్డ తల్లి శరీరంలోనే ఉండిపోయిందని అర్థం. ఆమెకు అప్పటికే పురిటి నొప్పులు వస్తూ ఉంటే లేదా గర్భం పోతూ/తీయించుకుంటూ ఉంటే - దయచేసి Id10305 ప్రశ్నకు "లేదు" అని సమాధానం ఇవ్వండి.`
- **Verified Back-Translation (After):** `If the answer to this question is "Yes", it means the fetus or baby remained inside the mother's body even after she died. If she was already having labor pains or miscarrying/having an abortion - please answer "No" to question Id10305.`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`. (BT note: Quotes "అవును" and "కాదు".)

### M231. `question / Id10309 / hint`
- **Item:** `question / Id10309 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was she pregnant for less than 6 months (interviewer to enter 5 months) or for more than 6 months (interviewer to enter 7 months)?.  For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: ఆమె 6 నెలల కంటే తక్కువ కాలం గర్భిణిగా ఉన్నారా (ఇంటర్వ్యూయర్ 5 నెలలు అని నమోదు చేయాలి) లేదా 6 నెలల కంటే ఎక్కువ కాలం గర్భిణిగా ఉన్నారా (ఇంటర్వ్యూయర్ 7 నెలలు అని నమోదు చేయాలి)? తెలియకపోతే, "99" అని నమోదు చేయండి. నిరాకరిస్తే, "88" అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask like this: Was she pregnant for less than 6 months (interviewer should enter 5 months) or was she pregnant for more than 6 months (interviewer should enter 7 months)? If unknown, enter "99". If refused, enter "88".`
- **Corrected Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: ఆమె 6 నెలల కంటే తక్కువ కాలం గర్భిణిగా ఉన్నారా (ఇంటర్వ్యూయర్ 5 నెలలు అని నమోదు చేయాలి) లేదా కనీసం 6 నెలలు (6 నెలలు లేదా అంతకంటే ఎక్కువ కాలం) గర్భిణిగా ఉన్నారా (ఇంటర్వ్యూయర్ 7 నెలలు అని నమోదు చేయాలి)? తెలియకపోతే, "99" అని నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే, "88" అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask as follows: Was she pregnant for less than 6 months (the interviewer should enter 5 months) or pregnant for at least 6 months (6 months or more) (the interviewer should enter 7 months)? If unknown, enter "99". If they refuse to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Pregnancy duration boundary gap: contrasts `'6 నెలల కంటే తక్కువ'` (<6 months) vs `'6 నెలల కంటే ఎక్కువ'` (>6 months), leaving exact 6 months orphaned; align upper branch to `'కనీసం 6 నెలలు'` (>=6 months). (BT note: Note comparator '6 నెలల కంటే ఎక్కువ కాలం' ('more than 6 months', leaving exact 6 months uncovered if source was '>= 6 months' or '6 months or more').)

### M232. `question / Id10328 / hint`
- **Item:** `question / Id10328 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Here the excessive quantity of blood DURING birth is what we ask for.`
- **Previous Text:** `ఇక్కడ పుట్టుక సమయంలో అధిక పరిమాణంలో రక్తం పోవడం గురించి మేము అడుగుతున్నాము.`
- **Blind Back-Translation (Before):** `Here we (exclusive: మేము) are asking about excessive blood loss during birth.`
- **Corrected Text:** `ఇక్కడ ప్రసవం సమయంలో అధిక పరిమాణంలో రక్తం కారడం గురించి మనం అడుగుతున్నాము.`
- **Verified Back-Translation (After):** `Here we are asking about bleeding in excessive amounts during delivery.`
- **Clinical / Verbal Autopsy Rationale:** Exclusive first-person `'మేము'` ('we [excl.]') vs inclusive `'మనం'` on sibling `Id10329_a|hint`; standardize register. (BT note: Uses 'మేము' (exclusive we) vs 'మనం' (inclusive we) in Id10329_a/b.)

### M233. `question / Id10332 / hint`
- **Item:** `question / Id10332 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Was she in labour for less than 24 hours (interviewer to enter 23 hours), or for more than 24 hours (interviewer to enter 25 hours). Less than 60 minutes = 0 hours. 1 day=24 hours. Enter "99" for "don't know." Enter "88" for "refuse."`
- **Previous Text:** `సమాధానమిచ్చే వ్యక్తి చెప్పలేకపోతే, ఇలా అడగండి: ఆమెకు పురిటి నొప్పులు 24 గంటల కంటే తక్కువ సమయం ఉన్నాయా (ఇంటర్వ్యూయర్ 23 గంటలు నమోదు చేయాలి), లేదా 24 గంటల కంటే ఎక్కువ సమయం ఉన్నాయా (ఇంటర్వ్యూయర్ 25 గంటలు నమోదు చేయాలి). 60 నిమిషాల కంటే తక్కువ = 0 గంటలు. 1 రోజు=24 గంటలు. "తెలియదు" అయితే "99" నమోదు చేయండి. "నిరాకరిస్తే" "88" నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If the respondent cannot tell, ask like this: Did she have labor pains for less than 24 hours (interviewer should enter 23 hours), or for more than 24 hours (interviewer should enter 25 hours). Less than 60 minutes = 0 hours. 1 day=24 hours. If "Don't know" enter "99". "If refused" enter "88".`
- **Corrected Text:** `సమాధానమిచ్చే వ్యక్తి చెప్పలేకపోతే, ఇలా అడగండి: ఆమెకు పురిటి నొప్పులు 24 గంటల కంటే తక్కువ సమయం ఉన్నాయా (ఇంటర్వ్యూయర్ 23 గంటలు నమోదు చేయాలి), లేదా కనీసం 24 గంటలు (24 గంటలు లేదా అంతకంటే ఎక్కువ సమయం) ఉన్నాయా (ఇంటర్వ్యూయర్ 25 గంటలు నమోదు చేయాలి)? 60 నిమిషాల కంటే తక్కువ = 0 గంటలు. 1 రోజు=24 గంటలు. "తెలియదు" అయితే "99" నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే "88" నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If the respondent cannot tell, ask as follows: Did she have labor pains for less than 24 hours (the interviewer should enter 23 hours), or for at least 24 hours (24 hours or more) (the interviewer should enter 25 hours)? Less than 60 minutes = 0 hours. 1 day=24 hours. If "Don't know", enter "99". If they refuse to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Labour duration boundary gap: contrasts `'24 గంటల కంటే తక్కువ'` (<24h) vs `'24 గంటల కంటే ఎక్కువ'` (>24h), leaving exact 24 hours orphaned; align upper branch to `'కనీసం 24 గంటలు'` (>=24h).

### M234. `question / Id10354 / hint`
- **Item:** `question / Id10354 / hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `This question should be asked only if the child was less than 1 year old when it died. If two or more children are born at the same time, it is counted as a multiple birth, even if one or more of the babies are born dead.`
- **Previous Text:** `పిల్లవాడు మరణించిన సమయానికి 1 సంవత్సరం కంటే తక్కువ వయస్సు ఉంటేనే ఈ ప్రశ్నను అడగాలి. ఒకే సమయంలో ఇద్దరు లేదా అంతకంటే ఎక్కువ మంది పిల్లలు పుడితే, వారిలో ఒకరు లేదా అంతకంటే ఎక్కువ మంది శిశువులు చనిపోయి పుట్టినా కూడా దానిని బహుళ పుట్టుకగా పరిగణిస్తారు.`
- **Blind Back-Translation (Before):** `This question should be asked only if the child was less than 1 year of age at the time of death. If two or more children are born at the same time, even if one or more of those infants are stillborn, it is still considered a multiple birth.`
- **Corrected Text:** `బిడ్డ మరణించిన సమయంలో వయస్సు 1 సంవత్సరం కంటే తక్కువగా ఉన్నట్లయితే మాత్రమే ఈ ప్రశ్నను అడగాలి. ఒకే సమయంలో ఇద్దరు లేదా అంతకంటే ఎక్కువ మంది పిల్లలు పుడితే, వారిలో ఒకరు లేదా అంతకంటే ఎక్కువ మంది శిశువులు చనిపోయి పుట్టినా కూడా దానిని బహుళ పుట్టుకగా పరిగణిస్తారు.`
- **Verified Back-Translation (After):** `This question should be asked only if the child's age at the time of death was less than 1 year. If two or more children are born at the same time, even if one or more of those infants were stillborn, it is considered a multiple birth.`
- **Clinical / Verbal Autopsy Rationale:** Masculine child noun `'పిల్లవాడు'` ('boy/male child') on all-sex child item; prefer gender-neutral `'బిడ్డ / చిన్నారి'`.

### M235. `question / Id10367 / hint`
- **Item:** `question / Id10367 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the pregnancy last less for less than 8 months (interviewer to enter 7 months); did it last 8 or 9 months (interviewer to enter 9 months); or for more than 9 months (interviewer to enter 10 months)? For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: గర్భధారణ 8 నెలల కంటే తక్కువ కాలం ఉందా (ఇంటర్వ్యూయర్ 7 నెలలు అని నమోదు చేయాలి); ఇది 8 లేదా 9 నెలలు ఉందా (ఇంటర్వ్యూయర్ 9 నెలలు అని నమోదు చేయాలి); లేదా 9 నెలల కంటే ఎక్కువ కాలం ఉందా (ఇంటర్వ్యూయర్ 10 నెలలు అని నమోదు చేయాలి)? తెలియకపోతే, "99" అని నమోదు చేయండి. తిరస్కరిస్తే, "88" అని నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If the respondent cannot answer, ask like this: Did the pregnancy last less than 8 months (interviewer should enter 7 months); was it 8 or 9 months (interviewer should enter 9 months); or was it more than 9 months (interviewer should enter 10 months)? If unknown, enter "99". If refused, enter "88".`
- **Corrected Text:** `సమాధానమిచ్చే వ్యక్తి సమాధానం చెప్పలేకపోతే, ఇలా అడగండి: గర్భధారణ 8 నెలల కంటే తక్కువ కాలం ఉందా (ఇంటర్వ్యూయర్ 7 నెలలు అని నమోదు చేయాలి); ఇది 8 లేదా 9 నెలలు ఉందా (ఇంటర్వ్యూయర్ 9 నెలలు అని నమోదు చేయాలి); లేదా 9 నెలల కంటే ఎక్కువ కాలం ఉందా (ఇంటర్వ్యూయర్ 10 నెలలు అని నమోదు చేయాలి)? తెలియకపోతే, "99" అని నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే, "88" అని నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If the respondent cannot answer, ask as follows: Did the pregnancy last less than 8 months (the interviewer should enter 7 months); did it last 8 or 9 months (the interviewer should enter 9 months); or did it last more than 9 months (the interviewer should enter 10 months)? If unknown, enter "99". If they refuse to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: uses rejected `'తిరస్కరించు'` instead of glossary `'నిరాకరించు'`.

### M236. `question / Id10382 / hint`
- **Item:** `question / Id10382 / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `If the respondent is unable to answer, prompt: Did the labour last for less than 24 hours (interviewer to enter 23 hours), or for more than 24 hours (interviewer to enter 25 hours)? If less than one hour enter 0. For don't know, enter "99." For refused, enter "88."`
- **Previous Text:** `సమాధానమిచ్చే వ్యక్తి చెప్పలేకపోతే, ఇలా అడగండి: పురిటి నొప్పులు 24 గంటల కంటే తక్కువ సమయం ఉన్నాయా (ఇంటర్వ్యూయర్ 23 గంటలు నమోదు చేయాలి), లేదా 24 గంటల కంటే ఎక్కువ సమయం ఉన్నాయా (ఇంటర్వ్యూయర్ 25 గంటలు నమోదు చేయాలి)? ఒక గంట కంటే తక్కువైతే 0 అని నమోదు చేయండి. తెలియకపోతే, "99" నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే, "88" నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `If the respondent cannot tell, ask like this: Did labor pains last less than 24 hours (interviewer should enter 23 hours), or more than 24 hours (interviewer should enter 25 hours)? If less than one hour, enter 0. If unknown, enter "99". If refusing to answer, enter "88".`
- **Corrected Text:** `సమాధానమిచ్చే వ్యక్తి చెప్పలేకపోతే, ఇలా అడగండి: పురిటి నొప్పులు 24 గంటల కంటే తక్కువ సమయం ఉన్నాయా (ఇంటర్వ్యూయర్ 23 గంటలు నమోదు చేయాలి), లేదా కనీసం 24 గంటలు (24 గంటలు లేదా అంతకంటే ఎక్కువ సమయం) ఉన్నాయా (ఇంటర్వ్యూయర్ 25 గంటలు నమోదు చేయాలి)? ఒక గంట కంటే తక్కువైతే 0 అని నమోదు చేయండి. తెలియకపోతే, "99" నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే, "88" నమోదు చేయండి.`
- **Verified Back-Translation (After):** `If the respondent cannot tell, ask as follows: Did labor pains last less than 24 hours (the interviewer should enter 23 hours), or at least 24 hours (24 hours or more) (the interviewer should enter 25 hours)? If less than one hour, enter 0. If unknown, enter "99". If they refuse to answer, enter "88".`
- **Clinical / Verbal Autopsy Rationale:** Labour duration boundary gap: contrasts `'24 గంటల కంటే తక్కువ'` (<24h) vs `'24 గంటల కంటే ఎక్కువ'` (>24h), leaving exact 24 hours orphaned; align upper branch to `'కనీసం 24 గంటలు'` (>=24h).

### M237. `question / Id10413_a / hint`
- **Item:** `question / Id10413_a / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `[ If deceased smoked for less than 1 month, enter 1 month as duration for the VA interview. ]`
- **Previous Text:** `[ ఒకవేళ మరణించిన వ్యక్తి 1 నెల కంటే తక్కువ కాలం పొగ తాగినట్లయితే, VA ఇంటర్వ్యూ కొరకు 1 నెల అని నమోదు చేయండి. ]`
- **Blind Back-Translation (Before):** `[ If the deceased person smoked for less than 1 month, enter 1 month for the VA interview. ]`
- **Corrected Text:** `[ ఒకవేళ మరణించిన వ్యక్తి 1 నెల కంటే తక్కువ కాలం పొగ తాగినట్లయితే, వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూ కొరకు 1 నెల అని నమోదు చేయండి. ]`
- **Verified Back-Translation (After):** `[ If the deceased person smoked for less than 1 month, enter 1 month for the verbal autopsy interview. ]`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Retains Latin abbreviation 'VA'.)

### M238. `question / Id10423 / hint`
- **Item:** `question / Id10423 / hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `Injectable antibiotics exclude immunisations, vaccines and pain killers. Antibiotics are given against infection (i.e., germs).`
- **Previous Text:** `ఇంజెక్షన్ రూపంలో ఇచ్చే యాంటీబయాటిక్స్ లలో రోగనిరోధక టీకాలు, వ్యాక్సిన్లు మరియు నొప్పి నివారణ మందులు ఉండవు. యాంటీబయాటిక్స్ ఇన్ఫెక్షన్ (అంటే క్రిములు) నివారణకు ఇస్తారు.`
- **Blind Back-Translation (Before):** `Injectable antibiotics do not include immunization shots, vaccines, and pain-relief medicines. Antibiotics are given to prevent/treat infection (meaning germs).`
- **Corrected Text:** `ఇంజెక్షన్ రూపంలో ఇచ్చే యాంటీబయాటిక్స్ లలో రోగనిరోధక టీకాలు, వ్యాక్సిన్లు మరియు నొప్పి నివారణ మందులు ఉండవు. యాంటీబయాటిక్స్ ఇన్ఫెక్షన్ (అంటే క్రిముల) చికిత్సకు (వ్యతిరేకంగా) ఇస్తారు.`
- **Verified Back-Translation (After):** `Injectable antibiotics do not include immunization shots, vaccines, and pain-relief medicines. Antibiotics are given for the treatment of (against) infection (i.e., germs).`
- **Clinical / Verbal Autopsy Rationale:** Wrong therapeutic framing: `'ఇన్ఫెక్షన్ ... నివారణకు'` literally means 'for PREVENTION of infection' instead of `'ఇన్ఫెక్షన్ చికిత్సకు / వ్యతిరేకంగా'` ('against/treating infection'). (BT note: Note 'ఇన్ఫెక్షన్ ... నివారణకు' literally leans toward 'for prevention/curing of infection'.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M239. `question / Id10462 / hint`
- **Item:** `question / Id10462 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `The following information serves only to complete cause of death information in some environments. In routine CRVS this information could be skipped in the interview, and information be collected from other sources, if available.`
- **Previous Text:** `కింది సమాచారం కొన్ని పరిస్థితులలో మరణ కారణం గురించిన సమాచారాన్ని పూర్తి చేయడానికి మాత్రమే ఉపయోగపడుతుంది. సాధారణ CRVS లో ఈ సమాచారాన్ని ఇంటర్వ్యూలో దాటవేయవచ్చు, మరియు వీలైతే ఇతర వనరుల నుండి ఈ సమాచారాన్ని సేకరించవచ్చు.`
- **Blind Back-Translation (Before):** `The following information is only useful to supplement/complete information about the cause of death in some circumstances. In routine CRVS this information may be skipped in the interview, and if possible this information may be collected from other sources.`
- **Corrected Text:** `కింది సమాచారం కొన్ని పరిస్థితులలో మరణ కారణం గురించిన సమాచారాన్ని పూర్తి చేయడానికి మాత్రమే ఉపయోగపడుతుంది. సాధారణ జనన-మరణ నమోదు వ్యవస్థ (సీఆర్వీఎస్) లో ఈ సమాచారాన్ని ఇంటర్వ్యూలో దాటవేయవచ్చు, మరియు వీలైతే ఇతర వనరుల నుండి ఈ సమాచారాన్ని సేకరించవచ్చు.`
- **Verified Back-Translation (After):** `The following information is useful only in certain situations to complement/complete information about the cause of death. In a routine civil registration and vital statistics system (CRVS), this information may be skipped in the interview, and if possible, this information can be collected from other sources.`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `CRVS` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Retains unexpanded Latin acronym 'CRVS'.)

### M240. `question / sa05 / hint`
- **Item:** `question / sa05 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
Note:
Small Hospital(small nursing homes & clinics; <30 beds)
Medium Hospital (polyclinics; 30-200 beds)
Large Hospital (corporate hospitals, Government/private medical colleges; ≥ 200 beds)
~~~
- **Previous Text:** `గమనిక:\nచిన్న ఆసుపత్రి (చిన్న నర్సింగ్ హోమ్‌లు & క్లినిక్‌లు; <30 పడకలు)\nమధ్యస్థ ఆసుపత్రి (పాలీక్లినిక్‌లు; 30-200 పడకలు)\nపెద్ద ఆసుపత్రి (కార్పొరేట్ ఆసుపత్రులు, ప్రభుత్వ/ప్రైవేట్ వైద్య కళాశాలలు; ≥ 200 పడకలు)`
- **Blind Back-Translation (Before):**
~~~text
Note:
Small hospital (small nursing homes & clinics; <30 beds)
Medium hospital (polyclinics; 30-200 beds)
Large hospital (corporate hospitals, government/private medical colleges; ≥ 200 beds)
~~~
- **Corrected Text:**
~~~text
గమనిక:
చిన్న ఆసుపత్రి (చిన్న నర్సింగ్ హోమ్‌లు మరియు క్లినిక్‌లు; 30 పడకల కంటే తక్కువ)
మధ్యస్థ ఆసుపత్రి (పాలీక్లినిక్‌లు; 30-200 పడకలు)
పెద్ద ఆసుపత్రి (కార్పొరేట్ ఆసుపత్రులు, ప్రభుత్వ/ప్రైవేట్ వైద్య కళాశాలలు; 200 లేదా అంతకంటే ఎక్కువ పడకలు)
~~~
- **Verified Back-Translation (After):**
~~~text
Note:
Small hospital (small nursing homes and clinics; fewer than 30 beds)
Medium hospital (polyclinics; 30-200 beds)
Large hospital (corporate hospitals, government/private medical colleges; 200 or more beds)
~~~
- **Clinical / Verbal Autopsy Rationale:** Literal two-character `'\\n'` escape sequences in text (`'గమనిక:\\n...'`) instead of real line breaks, plus `'&'` symbol.

### M241. `question / interview_outcome / hint`
- **Item:** `question / interview_outcome / hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Set on submit: Refused when consent was not given, Completed when every required question is answered. Otherwise choose Partially completed or Respondent unavailable.`
- **Previous Text:** `సమర్పించేటప్పుడు ఇలా ఎంచుకోండి: సమ్మతి ఇవ్వనప్పుడు 'నిరాకరించబడింది' (Refused), అవసరమైన అన్ని ప్రశ్నలకు సమాధానాలు ఇచ్చినప్పుడు 'పూర్తయింది' (Completed) అని ఎంచుకోండి. లేకపోతే 'పాక్షికంగా పూర్తయింది' (Partially completed) లేదా 'సమాధానమిచ్చే వ్యక్తి అందుబాటులో లేరు' (Respondent unavailable) అని ఎంచుకోండి.`
- **Blind Back-Translation (Before):** `When submitting, select like this: when consent is not given select 'Refused' ('నిరాకరించబడింది' (Refused)), when answers are given to all required questions select 'Completed' ('పూర్తయింది' (Completed)). Otherwise select 'Partially completed' ('పాక్షికంగా పూర్తయింది' (Partially completed)) or 'Respondent unavailable' ('సమాధానమిచ్చే వ్యక్తి అందుబాటులో లేరు' (Respondent unavailable)).`
- **Corrected Text:** `సమర్పించినప్పుడు స్వయంచాలకంగా నమోదవుతుంది: సమ్మతి ఇవ్వనప్పుడు 'నిరాకరించారు', అవసరమైన అన్ని ప్రశ్నలకు సమాధానాలు ఇచ్చినప్పుడు 'పూర్తయింది' అని నమోదవుతుంది. లేకపోతే 'పాక్షికంగా పూర్తయింది' లేదా 'సమాధానమిచ్చే వ్యక్తి అందుబాటులో లేరు' అని ఎంచుకోండి.`
- **Verified Back-Translation (After):** `Recorded automatically upon submission: 'Refused' when consent is not given, and 'Completed' when all required questions are answered. Otherwise select 'Partially completed' or 'Respondent unavailable'.`
- **Clinical / Verbal Autopsy Rationale:** Quoted choice mismatch + manual-select framing + raw English labels: quotes `'నిరాకరించబడింది'` instead of exact `INTERVIEW_OUTCOME/refused` label `'నిరాకరించారు'`, retains 4 raw parenthetical English labels (`Refused`, `Completed`, `Partially completed`, `Respondent unavailable`), and instructs `'ఎంచుకోండి'` ('Select') on auto-set field. Option-quote / skip-clause / refuse-term mismatch: uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `Refused, Completed, Partially, completed, Respondent, unavailable` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Retains parenthetical English labels (Refused), (Completed), (Partially completed), (Respondent unavailable).)

### M242. `question / Id10073 / hint`
- **Item:** `question / Id10073 / hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Record the National Identification Number. For newborns that have no ID number, use the mother’s ID. If the mother’s ID is not available, use the father’s ID. If this information is unknown or not available, enter “-“. Note whose ID was entered in the blank after the ID has been recorded.`
- **Previous Text:** `జాతీయ గుర్తింపు సంఖ్యను నమోదు చేయండి. ఐడీ నంబర్ లేని నవజాత శిశువుల కోసం, తల్లి ఐడీని ఉపయోగించండి. తల్లి ఐడీ అందుబాటులో లేకపోతే, తండ్రి ఐడీని ఉపయోగించండి. ఈ సమాచారం తెలియకపోయినా లేదా అందుబాటులో లేకపోయినా “-“ అని నమోదు చేయండి. ఐడీని నమోదు చేసిన తర్వాత, ఖాళీ స్థలంలో ఎవరి ఐడీ నమోదు చేయబడిందో రాసుకోండి.`
- **Blind Back-Translation (Before):** `Enter the national identification number. For newborn infants without an ID number, use the mother's ID. If the mother's ID is not available, use the father's ID. If this information is unknown or not available, enter “-“. After entering the ID, write down in the blank space whose ID was entered.`
- **Corrected Text:** `జాతీయ గుర్తింపు సంఖ్యను నమోదు చేయండి. ఐడీ నంబర్ లేని నవజాత శిశువుల కోసం, తల్లి ఐడీని ఉపయోగించండి. తల్లి ఐడీ అందుబాటులో లేకపోతే, తండ్రి ఐడీని ఉపయోగించండి. ఈ సమాచారం తెలియకపోయినా లేదా అందుబాటులో లేకపోయినా “-” అని నమోదు చేయండి. ఐడీని నమోదు చేసిన తర్వాత, ఖాళీ స్థలంలో ఎవరి ఐడీ నమోదు చేయబడిందో రాసుకోండి.`
- **Verified Back-Translation (After):** `Enter the national identification number. For newborns without an ID number, use the mother's ID. If the mother's ID is not available, use the father's ID. If this information is unknown or unavailable, enter “-”. After entering the ID, write down in the blank space whose ID was entered.`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed opening curly quote pair '“-“' -> '“-”'.

### M243. `question / Id10010a / constraint_message`
- **Item:** `question / Id10010a / constraint_message`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Interviewer should be an adult and not older than 89`
- **Previous Text:** `ఇంటర్వ్యూయర్ వయోజనుడై ఉండాలి మరియు 89 సంవత్సరాల కంటే ఎక్కువ వయస్సు ఉండకూడదు`
- **Blind Back-Translation (Before):** `The interviewer must be an adult (masculine singular: వయోజనుడై) and must not be older than 89 years of age`
- **Corrected Text:** `ఇంటర్వ్యూయర్ వయోజనులై ఉండాలి మరియు 89 సంవత్సరాల కంటే ఎక్కువ వయస్సు ఉండకూడదు`
- **Verified Back-Translation (After):** `The interviewer must be an adult and must not be older than 89 years of age`
- **Clinical / Verbal Autopsy Rationale:** Masculine singular noun `'వయోజనుడై'` ('male adult'); neutralize to `'వయోజనులై ఉండాలి'`. (BT note: Uses masculine singular వయోజనుడై ('male adult').)

### M244. `question / age_child_days / constraint_message`
- **Item:** `question / age_child_days / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Child's age is above 28 days; If response was greater than 60 days, ask respondent to report time in another unit.`
- **Previous Text:** `పిల్లల వయస్సు 28 రోజుల కంటే ఎక్కువ; సమాధానం 60 రోజుల కంటే ఎక్కువ ఉంటే, సమయాన్ని వేరే ప్రమాణంలో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Blind Back-Translation (Before):** `A child's age is more than 28 days; if the answer is more than 60 days, ask the respondent to state the time in another unit.`
- **Corrected Text:** `పిల్లల వయస్సు 28 రోజులు లేదా అంతకంటే ఎక్కువ ఉండాలి; సమాధానం 60 రోజుల కంటే ఎక్కువ ఉంటే, సమయాన్ని వేరే ప్రమాణంలో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి.`
- **Verified Back-Translation (After):** `Child's age must be 28 days or more; if the answer is more than 60 days, ask the respondent to state the duration in another unit.`
- **Clinical / Verbal Autopsy Rationale:** Age boundary gap (`> 28` instead of `>= 28`): `'28 రోజుల కంటే ఎక్కువ ఉండాలి'` excludes exact day 28; change to `'28 రోజులు లేదా అంతకంటే ఎక్కువ ఉండాలి'`. (BT note: Note strict '>' ('28 రోజుల కంటే ఎక్కువ' = more than 28 days, whereas 28 days is valid for a child).)

### M245. `question / Id10173_nc / constraint_message`
- **Item:** `question / Id10173_nc / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select "Don't know" or "refuse" or "no" together with other options. Please go back and correct the selection.`
- **Previous Text:** `"తెలియదు" లేదా "తిరస్కరించారు" లేదా "కాదు" అనే వాటిని ఇతర ఆప్షన్‌లతో కలిపి ఎంచుకోవడం సాధ్యం కాదు. దయచేసి వెనక్కి వెళ్లి మీ ఎంపికను సరిచేయండి.`
- **Blind Back-Translation (Before):** `"Don't know" ("తెలియదు") or "Refused" ("తిరస్కరించారు") or "No" ("కాదు") cannot be selected together with other options. Please go back and correct your selection.`
- **Corrected Text:** `"తెలియదు" లేదా "సమాధానం చెప్పడానికి నిరాకరించారు" లేదా "పైవేవీ కావు" అనే వాటిని ఇతర ఆప్షన్‌లతో కలిపి ఎంచుకోవడం సాధ్యం కాదు. దయచేసి వెనక్కి వెళ్లి మీ ఎంపికను సరిచేయండి.`
- **Verified Back-Translation (After):** `"Don't know" or "Refused to answer" or "None of the above" cannot be selected together with other options. Please go back and correct your selection.`
- **Clinical / Verbal Autopsy Rationale:** Quoted choice mismatches: quotes `'"తిరస్కరించారు"'` instead of `'"సమాధానం చెప్పడానికి నిరాకరించారు"'` AND quotes `'"కాదు"'` instead of `select_501/no` label `'"పైవేవీ కావు"'` ('None of the above'). Option-quote / skip-clause / refuse-term mismatch: uses rejected `'తిరస్కరించు'` instead of glossary `'నిరాకరించు'`. (BT note: Quotes "తెలియదు", "తిరస్కరించారు", "కాదు"; check choice label parity for refused ('నిరాకరించారు' vs 'తిరస్కరించారు') and no ('లేదు'/'కాదు').)

### M246. `question / Id10179_1 / constraint_message`
- **Item:** `question / Id10179_1 / constraint_message`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Response should be less than the response for ID10176.`
- **Previous Text:** `సమాధానం ID10176 సమాధానం కంటే తక్కువగా ఉండాలి.`
- **Blind Back-Translation (Before):** `The answer must be less than the ID10176 answer.`
- **Corrected Text:** `సమాధానం Id10176 సమాధానం కంటే తక్కువగా ఉండాలి.`
- **Verified Back-Translation (After):** `The answer must be less than the answer to Id10176.`
- **Clinical / Verbal Autopsy Rationale:** ID code casing mismatch (copied WHO EN): uses uppercase `'ID10176'` instead of exact ASCII `'Id10176'`. (BT note: Note uppercase 'ID10176' (instead of 'Id10176') and strict '<' ('కంటే తక్కువగా' = less than, rather than less than or equal to).)

### M247. `question / Id10199 / constraint_message`
- **Item:** `question / Id10199 / constraint_message`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Not possible to choose "All over" together with other choices`
- **Previous Text:** `"అంతటా" అనే ఎంపికను ఇతర ఎంపికలతో కలిపి ఎంచుకోవడం సాధ్యం కాదు`
- **Blind Back-Translation (Before):** `The option "All over" ("అంతటా") cannot be selected together with other options`
- **Corrected Text:** `"పొట్ట అంతటా" అనే ఎంపికను ఇతర ఎంపికలతో కలిపి ఎంచుకోవడం సాధ్యం కాదు`
- **Verified Back-Translation (After):** `The option "All over the belly/abdomen" cannot be selected together with other options`
- **Clinical / Verbal Autopsy Rationale:** Truncated quoted choice label: quotes `'"అంతటా"'` ('everywhere') instead of exact `select_100/all_over` label `'"పొట్ట అంతటా"'` ('All over the abdomen'). (BT note: Quotes "అంతటా" — check exact choice label parity for Id10199.)

### M248. `question / Id10235 / constraint_message`
- **Item:** `question / Id10235 / constraint_message`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select "Doesn't Know" or "Refused to answer" together with other options. Please go back and correct the selection.`
- **Previous Text:** `ఇతర ఎంపికలతో పాటు "తెలియదు" లేదా "సమాధానం ఇవ్వడానికి నిరాకరించారు" అనే వాటిని ఎంచుకోవడం సాధ్యం కాదు. దయచేసి వెనక్కి వెళ్లి ఎంపికను సరిదిద్దండి.`
- **Blind Back-Translation (Before):** `Along with other options, "Don't know" ("తెలియదు") or "Refused to answer" ("సమాధానం ఇవ్వడానికి నిరాకరించారు") cannot be selected. Please go back and correct the selection.`
- **Corrected Text:** `ఇతర ఎంపికలతో పాటు "తెలియదు" లేదా "సమాధానం చెప్పడానికి నిరాకరించారు" అనే వాటిని ఎంచుకోవడం సాధ్యం కాదు. దయచేసి వెనక్కి వెళ్లి మీ ఎంపికను సరిచేయండి.`
- **Verified Back-Translation (After):** `It is not possible to select "Don't know" or "Refused to answer" along with other options. Please go back and correct your selection.`
- **Clinical / Verbal Autopsy Rationale:** Quoted choice mismatch: quotes `'"సమాధానం ఇవ్వడానికి నిరాకరించారు"'` instead of exact `select_135/Ref` label `'"సమాధానం చెప్పడానికి నిరాకరించారు"'`. Option-quote / skip-clause / refuse-term mismatch: quotes `'సమాధానం ఇవ్వడానికి నిరాకరించారు'` instead of `'సమాధానం చెప్పడానికి నిరాకరించారు'`. (BT note: Check exact choice label parity for refused ('సమాధానం ఇవ్వడానికి నిరాకరించారు' vs 'నిరాకరించారు' / 'తిరస్కరించారు').)

### M249. `question / Id10260 / constraint_message`
- **Item:** `question / Id10260 / constraint_message`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select "Doesn't Know" or "Refused to answer" together with other options or to select "only one side paralysed" and "left and right side" or  "whole body" together. . Please go back and correct the selection.`
- **Previous Text:** `"తెలియదు" లేదా "సమాధానం చెప్పడానికి నిరాకరించారు" అనే ఎంపికలను ఇతర ఎంపికలతో కలిపి ఎంచుకోవడం సాధ్యం కాదు, అలాగే "ఒక వైపు మాత్రమే పక్షవాతం వచ్చింది" మరియు "ఎడమ మరియు కుడి వైపు" లేదా "శరీరం మొత్తం" అనే ఎంపికలను కలిపి ఎంచుకోవడం సాధ్యం కాదు. దయచేసి వెనక్కి వెళ్లి సరైన ఎంపికను సరిచేయండి.`
- **Blind Back-Translation (Before):** `The options "Don't know" ("తెలియదు") or "Refused to answer" ("సమాధానం చెప్పడానికి నిరాకరించారు") cannot be selected together with other options, and likewise the options "Paralyzed on one side only" ("ఒక వైపు మాత్రమే పక్షవాతం వచ్చింది") and "Left and right side" ("ఎడమ మరియు కుడి వైపు") or "Whole body" ("శరీరం మొత్తం") cannot be selected together. Please go back and correct to the right selection.`
- **Corrected Text:** `"తెలియదు" లేదా "సమాధానం చెప్పడానికి నిరాకరించారు" అనే ఎంపికలను ఇతర ఎంపికలతో కలిపి ఎంచుకోవడం సాధ్యం కాదు, అలాగే "ఒక వైపు మాత్రమే పక్షవాతం వచ్చింది" మరియు "ఎడమ మరియు కుడి వైపు" లేదా "శరీరం మొత్తం" అనే ఎంపికలను కలిపి ఎంచుకోవడం సాధ్యం కాదు. దయచేసి వెనక్కి వెళ్లి మీ ఎంపికను సరిచేయండి.`
- **Verified Back-Translation (After):** `The options "Don't know" or "Refused to answer" cannot be selected together with other options, and likewise the options "Paralysis on one side only" and "Left and right side" or "Whole body" cannot be selected together. Please go back and correct your selection.`
- **Clinical / Verbal Autopsy Rationale:** Legacy EN multi-select constraint options retained on `YES_NO_DK_REF` question + unnatural phrase `'సరైన ఎంపికను సరిచేయండి'` ('correct the right selection'). (BT note: Check exact choice label parity for Id10260 options and 'సమాధానం చెప్పడానికి నిరాకరించారు'.)

### M250. `question / Id10389 / constraint_message`
- **Item:** `question / Id10389 / constraint_message`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `It is not possible to select "No" to all three previous questions. Please go back and review the answers.`
- **Previous Text:** `మునుపటి మూడు ప్రశ్నలన్నింటికీ "కాదు" అని ఎంచుకోవడం సాధ్యం కాదు. దయచేసి వెనక్కి వెళ్లి సమాధానాలను సమీక్షించండి.`
- **Blind Back-Translation (Before):** `It is not possible to select "No" ("కాదు") for all three previous questions. Please go back and review the answers.`
- **Corrected Text:** `మునుపటి మూడు ప్రశ్నలన్నింటికీ "లేదు" అని ఎంచుకోవడం సాధ్యం కాదు. దయచేసి వెనక్కి వెళ్లి సమాధానాలను సమీక్షించండి.`
- **Verified Back-Translation (After):** `It is not possible to select "No" for all three previous questions. Please go back and review the answers.`
- **Clinical / Verbal Autopsy Rationale:** Quoted choice mismatch: quotes `'"కాదు"'` instead of exact `YES_NO_DK_REF/no` label `'"లేదు"'`. Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`. (BT note: Quotes "కాదు" for No.)

### M251. `question / injuries_accidents_yes / guidance_hint`
- **Item:** `question / injuries_accidents_yes / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This is an opening question to check whether the death was associated with any injury or accident. If the response is “YES”, proceed with the following questions. These questions are generally straightforward and readily understood, with little potential for error in the response, except in the case of stigma or apprehension of involvement with police or other administration.If the answer is "NO", then skip to Id10351. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. </span>`
- **Previous Text:** `<span style="color:blue">మరణం ఏదైనా గాయం లేదా ప్రమాదంతో సంబంధం కలిగి ఉందో లేదో తెలుసుకోవడానికి ఇది ప్రారంభ ప్రశ్న. సమాధానం “అవును” అయితే, తర్వాతి ప్రశ్నలతో ముందుకు సాగండి. సమాజంలో చిన్నచూపు లేదా పోలీసులు లేదా ఇతర అధికారుల ప్రమేయం ఉంటుందనే భయం ఉన్న సందర్భాల్లో తప్ప, సాధారణంగా ఈ ప్రశ్నలు సూటిగా ఉంటాయి మరియు సులభంగా అర్థమవుతాయి, సమాధానంలో తప్పులు దొర్లే అవకాశం చాలా తక్కువ. ఒకవేళ సమాధానం "కాదు" అయితే, Id10351కి వెళ్లండి. అయితే, ఒకవేళ సమాధానం "తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, ఇంటర్వ్యూయర్ మరింత వివరంగా అడిగి తెలుసుకుని, తర్వాతి ప్రశ్నలను కొనసాగించాలి. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This is an initial question to find out whether the death was associated with any injury or accident. If the answer is “Yes”, proceed with the subsequent questions. Except in situations where there is fear of social stigma or involvement of police or other authorities, generally these questions are straightforward and easily understood, and the chance of errors creeping into the answer is very low. If the answer is "No", go to Id10351. However, if the answer is "Don't know/Refused to say", the interviewer should probe in greater detail and continue with the subsequent questions. </span>`
- **Corrected Text:** `<span style="color:blue">మరణం ఏదైనా గాయం లేదా ప్రమాదంతో సంబంధం కలిగి ఉందో లేదో తెలుసుకోవడానికి ఇది ప్రారంభ ప్రశ్న. సమాధానం “అవును” అయితే, తర్వాతి ప్రశ్నలతో ముందుకు సాగండి. సమాజంలో చిన్నచూపు లేదా పోలీసులు లేదా ఇతర అధికారుల ప్రమేయం ఉంటుందనే భయం ఉన్న సందర్భాల్లో తప్ప, సాధారణంగా ఈ ప్రశ్నలు సూటిగా ఉంటాయి మరియు సులభంగా అర్థమవుతాయి, సమాధానంలో తప్పులు దొర్లే అవకాశం చాలా తక్కువ. ఒకవేళ సమాధానం "లేదు" అయితే, Id10351 కి వెళ్లండి. అయితే, ఒకవేళ సమాధానం "తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, ఇంటర్వ్యూయర్ మరింత వివరంగా అడిగి తెలుసుకుని, తర్వాతి ప్రశ్నలను కొనసాగించాలి. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This is an opening question to find out whether the death was associated with any injury or accident. If the answer is “Yes”, proceed with the next questions. Except in situations where there is social stigma or fear of involvement of police or other authorities, these questions are usually straightforward and easily understood, and the chance of errors in the answer is very low. If the answer is "No", go to Id10351. However, if the answer is "Don't know/Refused to answer", the interviewer should probe in greater detail and continue with the next questions. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `Id10351` inside Telugu-script string; localize/transliterate into Telugu script.

### M252. `question / Id10010 / guidance_hint`
- **Item:** `question / Id10010 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the name of the main VA interviewer here. The project office may add a list of interviewer names or recommend a standard format for reporting names (e.g. first name,surname).</span>`
- **Previous Text:** `<span style="color:blue">ప్రధాన VA ఇంటర్వ్యూయర్ పేరును ఇక్కడ నమోదు చేయండి. ప్రాజెక్ట్ కార్యాలయం ఇంటర్వ్యూయర్ల పేర్ల జాబితాను జోడించవచ్చు లేదా పేర్లను నమోదు చేయడానికి ప్రామాణిక ఆకృతిని (ఉదాహరణకు మొదటి పేరు, ఇంటిపేరు) సూచించవచ్చు.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the name of the main VA interviewer here. The project office may add a list of interviewers' names or suggest a standard format for entering names (for example first name, surname).</span>`
- **Corrected Text:** `<span style="color:blue">ప్రధాన వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్ పేరును ఇక్కడ నమోదు చేయండి. ప్రాజెక్ట్ కార్యాలయం ఇంటర్వ్యూయర్ల పేర్ల జాబితాను జోడించవచ్చు లేదా పేర్లను నమోదు చేయడానికి ప్రామాణిక ఆకృతిని (ఉదాహరణకు మొదటి పేరు, ఇంటిపేరు) సూచించవచ్చు.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the name of the primary verbal autopsy interviewer here. The project office may add a list of interviewers' names or suggest a standard format for entering names (for example first name, surname/family name).</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Latin 'VA' retained in target ('ప్రధాన VA ఇంటర్వ్యూయర్').)

### M253. `question / Id10010a / guidance_hint`
- **Item:** `question / Id10010a / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the age in years of the main VA interviewer here. Once filled in ODK Collect, the answer to the field becomes pre-filled. The field is not associated with cause of death assignment; however, it is useful information to see how the VA system is working. If interviewers do not wish to answer, enter “99”.</span>`
- **Previous Text:** `<span style="color:blue">ప్రధాన వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్ వయస్సును సంవత్సరాలలో ఇక్కడ నమోదు చేయండి. ఒకసారి ODK Collect లో పూరించిన తర్వాత, ఈ ఫీల్డ్ సమాధానం ముందే నింపబడుతుంది. ఈ సమాచారం మరణ కారణం నిర్ణయించడంతో సంబంధం లేదు; కానీ వెర్బల్ ఆటాప్సీ వ్యవస్థ ఎలా పనిచేస్తుందో తెలుసుకోవడానికి ఉపయోగపడుతుంది. ఇంటర్వ్యూయర్లు తమ వయస్సు చెప్పడానికి ఇష్టపడకపోతే, “99” అని నమోదు చేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the age of the main Verbal Autopsy interviewer in years here. Once filled in ODK Collect, the answer for this field will be pre-filled. This information is unrelated to determining the cause of death; however, it is useful for knowing how the Verbal Autopsy system functions. If interviewers do not wish to state their age, enter “99”.</span>`
- **Corrected Text:** `<span style="color:blue">ప్రధాన వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్ వయస్సును సంవత్సరాలలో ఇక్కడ నమోదు చేయండి. ఒకసారి ఓడీకే కలెక్ట్ లో పూరించిన తర్వాత, ఈ ఫీల్డ్ సమాధానం ముందే నింపబడుతుంది. ఈ సమాచారం మరణ కారణం నిర్ణయించడంతో సంబంధం లేదు; కానీ వెర్బల్ ఆటాప్సీ వ్యవస్థ ఎలా పనిచేస్తుందో తెలుసుకోవడానికి ఉపయోగపడుతుంది. ఇంటర్వ్యూయర్లు తమ వయస్సు చెప్పడానికి ఇష్టపడకపోతే, “99” అని నమోదు చేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the primary verbal autopsy interviewer's age in years here. Once filled in ODK Collect, the answer to this field will be pre-filled. This information is not related to determining the cause of death; however, it helps to know how the verbal autopsy system is functioning. If interviewers prefer not to state their age, enter “99”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ODK, Collect` inside Telugu-script string; localize/transliterate into Telugu script.

### M254. `question / Id10010b / guidance_hint`
- **Item:** `question / Id10010b / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the sex of the main VA interviewer as female, male or ambiguous/intersex. Once filled in ODK Collect, the answer to the field becomes pre-filled.</span>`
- **Previous Text:** `<span style="color:blue">ప్రధాన వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్ లింగాన్ని స్త్రీ, పురుషుడు లేదా అస్పష్టమైనది/ఇంటర్‌సెక్స్ (ambiguous/intersex) గా నమోదు చేయండి. ఒకసారి ODK Collect లో పూరించిన తర్వాత, ఈ ఫీల్డ్ సమాధానం ముందే నింపబడుతుంది.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the sex of the main Verbal Autopsy interviewer as female, male, or ambiguous/intersex (ambiguous/intersex). Once filled in ODK Collect, the answer for this field will be pre-filled.</span>`
- **Corrected Text:** `<span style="color:blue">ప్రధాన వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్ లింగాన్ని స్త్రీ, పురుషుడు లేదా అస్పష్టమైన లింగం (పుట్టుకతో లింగ భేదాలు స్పష్టంగా లేనిది) గా నమోదు చేయండి. ఒకసారి ఓడీకే కలెక్ట్ లో పూరించిన తర్వాత, ఈ ఫీల్డ్ సమాధానం ముందే నింపబడుతుంది.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the primary verbal autopsy interviewer's sex/gender as female, male, or ambiguous/unclear sex (where sex differences are not clear from birth). Once filled in ODK Collect, the answer to this field will be pre-filled.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ambiguous/intersex, ODK, Collect` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical English '(ambiguous/intersex)' retained in target.)

### M255. `question / Id10010c / guidance_hint`
- **Item:** `question / Id10010c / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record a unique identifier code for the main VA interviewer. The interviewer ID can have numbers and letters. The kinds of IDs used for VA interviewers varies by sites. The project office should maintain a listing of the interviewer names and unique identifier codes.Once filled in ODK Collect, the answer to the field becomes pre-filled. Enter “NA” if ID of interviewer is not available.</span>`
- **Previous Text:** `<span style="color:blue">ప్రధాన వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్ యొక్క ప్రత్యేక గుర్తింపు కోడ్ (ID) ను నమోదు చేయండి. ఇంటర్వ్యూయర్ ID లో అంకెలు మరియు అక్షరాలు ఉండవచ్చు. వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్ల కోసం ఉపయోగించే ID ల రకాలు వేర్వేరు ప్రాంతాలను బట్టి మారవచ్చు. ప్రాజెక్ట్ కార్యాలయం ఇంటర్వ్యూయర్ల పేర్లు మరియు వారి ప్రత్యేక గుర్తింపు కోడ్‌ల జాబితాను నిర్వహించాలి. ఒకసారి ODK Collect లో పూరించిన తర్వాత, ఈ ఫీల్డ్ సమాధానం ముందే నింపబడుతుంది. ఇంటర్వ్యూయర్ ID అందుబాటులో లేకపోతే “NA” అని నమోదు చేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the unique identification code (ID) of the main Verbal Autopsy interviewer. The interviewer ID may contain numbers and letters. The types of IDs used for Verbal Autopsy interviewers may vary across different areas. The project office should maintain a list of interviewers' names and their unique identification codes. Once filled in ODK Collect, the answer for this field will be pre-filled. If the interviewer ID is not available, enter “NA”.</span>`
- **Corrected Text:** `<span style="color:blue">ప్రధాన వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్ యొక్క ప్రత్యేక గుర్తింపు కోడ్ (ఐడీ) ను నమోదు చేయండి. ఇంటర్వ్యూయర్ ఐడీ లో అంకెలు మరియు అక్షరాలు ఉండవచ్చు. వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్ల కోసం ఉపయోగించే ఐడీ ల రకాలు వేర్వేరు ప్రాంతాలను బట్టి మారవచ్చు. ప్రాజెక్ట్ కార్యాలయం ఇంటర్వ్యూయర్ల పేర్లు మరియు వారి ప్రత్యేక గుర్తింపు కోడ్‌ల జాబితాను నిర్వహించాలి. ఒకసారి ఓడీకే కలెక్ట్ లో పూరించిన తర్వాత, ఈ ఫీల్డ్ సమాధానం ముందే నింపబడుతుంది. ఇంటర్వ్యూయర్ ఐడీ అందుబాటులో లేకపోతే “NA” అని నమోదు చేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the unique identification code (ID) of the primary verbal autopsy interviewer. The interviewer ID may contain digits and letters. The types of IDs used for verbal autopsy interviewers may vary depending on different regions. The project office must maintain a list of interviewers' names and their unique identification codes. Once filled in ODK Collect, the answer to this field will be pre-filled. If the interviewer ID is not available, enter “NA”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ID, ODK, Collect, NA` inside Telugu-script string; localize/transliterate into Telugu script.

### M256. `question / language / guidance_hint`
- **Item:** `question / language / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Select the language used for the interview. The options of answers for this field are programmable at the project level. For instructions on how to modify the answer options for the questions, please refer to the ODK for VA: A quick guide. For changing the answers, in the choice worksheet of the ODK VA instrument at lines 3-5 it is possible to replace the values in the label column (currently English, Language 2, Language 3) with the languages used in the VA settings. If less than 3 languages are used, is it possible to remove one or more rows, or if more than 3 are used, is it possible to add one or more rows with the other languages (e.g language 4 Language 4).</span>`
- **Previous Text:** `<span style="color:blue">ఇంటర్వ్యూ కోసం ఉపయోగించే భాషను ఎంచుకోండి. ఈ ఫీల్డ్ సమాధానాల ఎంపికలను ప్రాజెక్ట్ స్థాయిలో మార్చుకోవచ్చు. ప్రశ్నల సమాధాన ఎంపికలను ఎలా మార్చాలో సూచనల కోసం, దయచేసి ODK for VA: A quick guide ను చూడండి. సమాధానాలను మార్చడానికి, ODK VA సాధనంలోని ఛాయిస్ వర్క్‌షీట్‌లో 3-5 లైన్లలో లేబుల్ కాలమ్‌లోని విలువలను (ప్రస్తుతం English, Language 2, Language 3) VA సెట్టింగ్‌లలో ఉపయోగించే భాషలతో మార్చడం సాధ్యమవుతుంది. 3 కంటే తక్కువ భాషలు ఉపయోగిస్తే, ఒకటి లేదా అంతకంటే ఎక్కువ వరుసలను తీసివేయవచ్చు, లేదా 3 కంటే ఎక్కువ ఉపయోగిస్తే, ఇతర భాషలతో ఒకటి లేదా అంతకంటే ఎక్కువ వరుసలను జోడించవచ్చు (ఉదా. language 4 Language 4).</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Select the language used for the interview. The answer options for this field can be modified at the project level. For instructions on how to modify answer options of questions, please refer to ODK for VA: A quick guide. To change the answers, in lines 3-5 of the choice worksheet in the ODK VA tool, it is possible to replace the values in the label column (currently English, Language 2, Language 3) with the languages used in the VA settings. If fewer than 3 languages are used, one or more rows can be removed, or if more than 3 are used, one or more rows with other languages can be added (e.g. language 4 Language 4).</span>`
- **Corrected Text:** `<span style="color:blue">ఇంటర్వ్యూ కోసం ఉపయోగించే భాషను ఎంచుకోండి. ఈ ఫీల్డ్ సమాధానాల ఎంపికలను ప్రాజెక్ట్ స్థాయిలో మార్చుకోవచ్చు. ప్రశ్నల సమాధాన ఎంపికలను ఎలా మార్చాలో సూచనల కోసం, దయచేసి ఓడీకే ఫర్ వీఏ: క్విక్ గైడ్ (ఓడీకే త్వరిత మార్గదర్శి) ను చూడండి. సమాధానాలను మార్చడానికి, ఓడీకే వెర్బల్ ఆటాప్సీ సాధనంలోని ఛాయిస్ వర్క్‌షీట్‌లో 3-5 లైన్లలో లేబుల్ కాలమ్‌లోని విలువలను (ప్రస్తుతం ఇంగ్లీష్, భాష 2, భాష 3) వెర్బల్ ఆటాప్సీ సెట్టింగ్‌లలో ఉపయోగించే భాషలతో మార్చడం సాధ్యమవుతుంది. 3 కంటే తక్కువ భాషలు ఉపయోగిస్తే, ఒకటి లేదా అంతకంటే ఎక్కువ వరుసలను తీసివేయవచ్చు, లేదా 3 కంటే ఎక్కువ ఉపయోగిస్తే, ఇతర భాషలతో ఒకటి లేదా అంతకంటే ఎక్కువ వరుసలను జోడించవచ్చు (ఉదా. భాష 4).</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Select the language used for the interview. The answer options for this field can be modified at the project level. For instructions on how to change answer options for questions, please see ODK for VA: Quick Guide (ODK Quick Guide). To change the answers, in the choices worksheet of the ODK Verbal Autopsy tool, it is possible to replace the values in the label column on lines 3-5 (currently English, Language 2, Language 3) with the languages used in the verbal autopsy settings. If fewer than 3 languages are used, one or more rows can be removed, or if more than 3 are used, one or more rows with other languages can be added (e.g., Language 4).</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ODK, for, VA, A, quick, guide, English, Language, language` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Latin 'VA' retained in 'ODK VA సాధనం' and 'VA సెట్టింగ్‌లలో'.)

### M257. `question / Id10002 / guidance_hint`
- **Item:** `question / Id10002 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The answer to this question should be decided by the project office prior to the VA interview. The high mortality of HIV/AIDS is not based on a specific mortality of HIV in the study population, but on the regional mortality where the population is located. Typically, all countries in East and Southern Africa are classified as high mortality and the rest of the regions in AFRO, SEARO, WPRO and PAHO as low or very low mortality. HIGH corresponds to >1% of deaths, LOW around 0.1% and VERY LOW <0.01%. Filling in during the interview is not mandatory; the project office may make this question hidden to the interviewers.</span>`
- **Previous Text:** `<span style="color:blue">VA ఇంటర్వ్యూకి ముందే ఈ ప్రశ్నకు సమాధానాన్ని ప్రాజెక్ట్ ఆఫీస్ నిర్ణయించాలి. హెచ్‌ఐవి/ఎయిడ్స్ (HIV/AIDS) యొక్క అధిక మరణాల రేటు అనేది అధ్యయన జనాభాలోని నిర్దిష్ట హెచ్‌ఐవి మరణాలపై ఆధారపడి ఉండదు, కానీ ఆ జనాభా ఉన్న ప్రాంతీయ మరణాల రేటుపై ఆధారపడి ఉంటుంది. సాధారణంగా, తూర్పు మరియు దక్షిణ ఆఫ్రికాలోని అన్ని దేశాలు అధిక మరణాల రేటు కలిగినవిగా వర్గీకరించబడ్డాయి మరియు AFRO, SEARO, WPRO, PAHO లలోని మిగిలిన ప్రాంతాలు తక్కువ లేదా చాలా తక్కువ మరణాల రేటు కలిగినవిగా వర్గీకరించబడ్డాయి. HIGH (అధికం) అంటే >1% మరణాలు, LOW (తక్కువ) అంటే దాదాపు 0.1% మరియు VERY LOW (చాలా తక్కువ) అంటే <0.01% మరణాలు అని అర్థం. ఇంటర్వ్యూ సమయంలో దీనిని పూరించడం తప్పనిసరి కాదు; ప్రాజెక్ట్ ఆఫీస్ ఈ ప్రశ్నను ఇంటర్వ్యూయర్లకు కనిపించకుండా దాచిపెట్టవచ్చు.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The project office must decide the answer to this question prior to the VA interview. A high mortality rate of HIV/AIDS (HIV/AIDS) does not depend on specific HIV deaths in the study population, rather it depends on the regional mortality rate where that population is located. Generally, all countries in East and Southern Africa are classified as having a high mortality rate and remaining regions in AFRO, SEARO, WPRO, PAHO are classified as having low or very low mortality rates. HIGH (high) means >1% deaths, LOW (low) means approximately 0.1%, and VERY LOW (very low) means <0.01% deaths. Filling this during the interview is not mandatory; the project office can hide this question so it is not visible to interviewers.</span>`
- **Corrected Text:** `<span style="color:blue">వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూకి ముందే ఈ ప్రశ్నకు సమాధానాన్ని ప్రాజెక్ట్ ఆఫీస్ నిర్ణయించాలి. హెచ్‌ఐవి/ఎయిడ్స్ యొక్క అధిక మరణాల రేటు అనేది అధ్యయన జనాభాలోని నిర్దిష్ట హెచ్‌ఐవి మరణాలపై ఆధారపడి ఉండదు, కానీ ఆ జనాభా ఉన్న ప్రాంతీయ మరణాల రేటుపై ఆధారపడి ఉంటుంది. సాధారణంగా, తూర్పు మరియు దక్షిణ ఆఫ్రికాలోని అన్ని దేశాలు అధిక మరణాల రేటు కలిగినవిగా వర్గీకరించబడ్డాయి మరియు ఆఫ్రో, సీరో, డబ్ల్యూపీఆర్ఓ, పాహో ప్రాంతాలలోని మిగిలిన ప్రాంతాలు తక్కువ లేదా చాలా తక్కువ మరణాల రేటు కలిగినవిగా వర్గీకరించబడ్డాయి. ఎక్కువ అంటే >1% మరణాలు, తక్కువ అంటే దాదాపు 0.1% మరియు చాలా తక్కువ అంటే <0.01% మరణాలు అని అర్థం. ఇంటర్వ్యూ సమయంలో దీనిని పూరించడం తప్పనిసరి కాదు; ప్రాజెక్ట్ ఆఫీస్ ఈ ప్రశ్నను ఇంటర్వ్యూయర్లకు కనిపించకుండా దాచిపెట్టవచ్చు.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The project office must decide the answer to this question prior to the verbal autopsy interview. A high mortality rate of HIV/AIDS does not depend on specific HIV deaths in the study population, but depends on the regional mortality rate where that population is located. Generally, all countries in East and Southern Africa are classified as having a high mortality rate, and the remaining areas in AFRO, SEARO, WPRO, PAHO regions are classified as having a low or very low mortality rate. High means >1% deaths, low means about 0.1%, and very low means <0.01% deaths. Filling this during the interview is not mandatory; the project office may hide this question from being visible to interviewers.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA, HIV/AIDS, AFRO, SEARO, WPRO, PAHO, HIGH, LOW, VERY` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Latin 'VA', 'HIV/AIDS', 'HIGH', 'LOW', 'VERY LOW' retained in target.)

### M258. `question / Id10003 / guidance_hint`
- **Item:** `question / Id10003 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The answer to this question should be decided by the project office prior to the VA interview. The high mortality of malaria is not based on a specific mortality of malaria in the study population, but on the regional prevalence where the population is located. Typically, all countries in East and Southern Africa are classified as high mortality and the rest of the regions in AFRO, SEARO, WPRO and PAHO as low or very low mortality. HIGH corresponds to more than 1% of deaths, LOW around 0.1% and VERY LOW <0.01%. Filling in during the interview is not mandatory; the project office may make this question hidden to the interviewers.</span>`
- **Previous Text:** `<span style="color:blue">VA ఇంటర్వ్యూకి ముందే ఈ ప్రశ్నకు సమాధానాన్ని ప్రాజెక్ట్ ఆఫీస్ నిర్ణయించాలి. మలేరియా యొక్క అధిక మరణాల రేటు అనేది అధ్యయన జనాభాలోని నిర్దిష్ట మలేరియా మరణాలపై ఆధారపడి ఉండదు, కానీ ఆ జనాభా ఉన్న ప్రాంతీయ ప్రాబల్యంపై ఆధారపడి ఉంటుంది. సాధారణంగా, తూర్పు మరియు దక్షిణ ఆఫ్రికాలోని అన్ని దేశాలు అధిక మరణాల రేటు కలిగినవిగా వర్గీకరించబడ్డాయి మరియు AFRO, SEARO, WPRO, PAHO లలోని మిగిలిన ప్రాంతాలు తక్కువ లేదా చాలా తక్కువ మరణాల రేటు కలిగినవిగా వర్గీకరించబడ్డాయి. HIGH (అధికం) అంటే 1% కంటే ఎక్కువ మరణాలు, LOW (తక్కువ) అంటే దాదాపు 0.1% మరియు VERY LOW (చాలా తక్కువ) అంటే <0.01% మరణాలు అని అర్థం. ఇంటర్వ్యూ సమయంలో దీనిని పూరించడం తప్పనిసరి కాదు; ప్రాజెక్ట్ ఆఫీస్ ఈ ప్రశ్నను ఇంటర్వ్యూయర్లకు కనిపించకుండా దాచిపెట్టవచ్చు.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The project office must decide the answer to this question prior to the VA interview. A high mortality rate of malaria does not depend on specific malaria deaths in the study population, rather it depends on the regional prevalence where that population is located. Generally, all countries in East and Southern Africa are classified as having a high mortality rate and remaining regions in AFRO, SEARO, WPRO, PAHO are classified as having low or very low mortality rates. HIGH (high) means more than 1% deaths, LOW (low) means approximately 0.1%, and VERY LOW (very low) means <0.01% deaths. Filling this during the interview is not mandatory; the project office can hide this question so it is not visible to interviewers.</span>`
- **Corrected Text:** `<span style="color:blue">వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూకి ముందే ఈ ప్రశ్నకు సమాధానాన్ని ప్రాజెక్ట్ ఆఫీస్ నిర్ణయించాలి. మలేరియా యొక్క అధిక మరణాల రేటు అనేది అధ్యయన జనాభాలోని నిర్దిష్ట మలేరియా మరణాలపై ఆధారపడి ఉండదు, కానీ ఆ జనాభా ఉన్న ప్రాంతీయ ప్రాబల్యంపై ఆధారపడి ఉంటుంది. సాధారణంగా, తూర్పు మరియు దక్షిణ ఆఫ్రికాలోని అన్ని దేశాలు అధిక మరణాల రేటు కలిగినవిగా వర్గీకరించబడ్డాయి మరియు ఆఫ్రో, సీరో, డబ్ల్యూపీఆర్ఓ, పాహో ప్రాంతాలలోని మిగిలిన ప్రాంతాలు తక్కువ లేదా చాలా తక్కువ మరణాల రేటు కలిగినవిగా వర్గీకరించబడ్డాయి. ఎక్కువ అంటే 1% కంటే ఎక్కువ మరణాలు, తక్కువ అంటే దాదాపు 0.1% మరియు చాలా తక్కువ అంటే <0.01% మరణాలు అని అర్థం. ఇంటర్వ్యూ సమయంలో దీనిని పూరించడం తప్పనిసరి కాదు; ప్రాజెక్ట్ ఆఫీస్ ఈ ప్రశ్నను ఇంటర్వ్యూయర్లకు కనిపించకుండా దాచిపెట్టవచ్చు.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The project office must decide the answer to this question prior to the verbal autopsy interview. A high mortality rate of malaria does not depend on specific malaria deaths in the study population, but depends on the regional prevalence where that population is located. Generally, all countries in East and Southern Africa are classified as having a high mortality rate, and the remaining areas in AFRO, SEARO, WPRO, PAHO regions are classified as having a low or very low mortality rate. High means more than 1% deaths, low means about 0.1%, and very low means <0.01% deaths. Filling this during the interview is not mandatory; the project office may hide this question from being visible to interviewers.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA, AFRO, SEARO, WPRO, PAHO, HIGH, LOW, VERY` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Latin 'VA', 'HIGH', 'LOW', 'VERY LOW' retained; note 'మరణాల రేటు' (mortality rate) paired with 'ప్రాబల్యం' (prevalence).)

### M259. `question / Id10004 / guidance_hint`
- **Item:** `question / Id10004 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The project team should provide a list of months classified as wet or dry. Select wet or dry according to the list provided. How the information is completed varies by site, but ideally it is filled by the central office; with interviewers being able to edit the information if verified differently in consultation with the central office.</span>`
- **Previous Text:** `<span style="color:blue">ప్రాజెక్ట్ బృందం వర్షాకాలం (wet) లేదా పొడి కాలం (dry) గా వర్గీకరించిన నెలల జాబితాను అందించాలి. అందించిన జాబితా ప్రకారం వర్షాకాలం లేదా పొడి కాలాన్ని ఎంచుకోండి. ఈ సమాచారాన్ని పూరించే విధానం ప్రాంతాన్ని బట్టి మారుతుంది, కానీ ఆదర్శవంతంగా దీనిని సెంట్రల్ ఆఫీస్ పూరిస్తుంది; సెంట్రల్ ఆఫీస్‌తో సంప్రదించి వేరే విధంగా నిర్ధారించుకుంటే ఇంటర్వ్యూయర్లు ఈ సమాచారాన్ని మార్చవచ్చు.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The project team must provide a list of months classified as rainy season (wet) or dry season (dry). Select rainy season or dry season according to the provided list. The way this information is filled varies by region, but ideally the central office fills it; interviewers may change this information if they verify otherwise in consultation with the central office.</span>`
- **Corrected Text:** `<span style="color:blue">ప్రాజెక్ట్ బృందం వర్షాకాలం లేదా పొడి కాలం గా వర్గీకరించిన నెలల జాబితాను అందించాలి. అందించిన జాబితా ప్రకారం వర్షాకాలం లేదా పొడి కాలాన్ని ఎంచుకోండి. ఈ సమాచారాన్ని పూరించే విధానం ప్రాంతాన్ని బట్టి మారుతుంది, కానీ ఆదర్శవంతంగా దీనిని సెంట్రల్ ఆఫీస్ పూరిస్తుంది; సెంట్రల్ ఆఫీస్‌తో సంప్రదించి వేరే విధంగా నిర్ధారించుకుంటే ఇంటర్వ్యూయర్లు ఈ సమాచారాన్ని మార్చవచ్చు.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The project team must provide a list of months classified as rainy season or dry season. Select rainy season or dry season according to the provided list. The method of filling this information varies depending on the region, but ideally the central office fills this; interviewers may change this information if they consult with the central office and confirm otherwise.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `wet, dry` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical English '(wet)' and '(dry)' retained.)

### M260. `question / Id10009 / guidance_hint`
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
<span style="color:blue">సరియైన సమాధానాన్ని ఎంచుకోండి. చనిపోయి పుట్టిన బిడ్డ లేదా నవజాత శిశువు మరణాల సందర్భంలో, సమాధానాన్ని నేరుగా ఎంచుకునే ముందు సమాధానమిచ్చే వ్యక్తి నుండి మరింత స్పష్టత అవసరం కావచ్చు.</span>
<span style="color:blue">● సమాధానమిచ్చే వ్యక్తి తల్లి అయ్యి, అది చనిపోయి పుట్టిన బిడ్డ అయితే, "అవును" అని నమోదు చేయండి.</span>
<span style="color:blue">● సమాధానమిచ్చే వ్యక్తి తల్లి అయ్యి, అది నవజాత శిశువు మరణం అయితే, సమాధానం దాదాపు "అవును" అయ్యే అవకాశం ఉంది, కానీ సమాధానమిచ్చే వ్యక్తి తన నవజాత శిశువుతో కలిసి ఉండని పరిస్థితిని తెలిపితే "కాదు" కావచ్చు.</span>
<span style="color:blue">● సమాధానమిచ్చే వ్యక్తి తల్లి కాకపోతే మరియు అది చనిపోయి పుట్టిన బిడ్డ అయితే, సమాధానమిచ్చే వ్యక్తి తాను మరణించిన వ్యక్తి యొక్క తల్లితో కలిసి నివసించినట్లు తెలిపితే "అవును" అని నమోదు చేయండి.</span>
<span style="color:blue">● సమాధానమిచ్చే వ్యక్తి తల్లి కాకపోతే మరియు అది నవజాత శిశువు అయితే, సమాధానమిచ్చే వ్యక్తి తల్లితో కలిసి నివసిస్తే సమాధానం దాదాపు "అవును" అయ్యే అవకాశం ఉంది. అయితే, ఇది పరిస్థితులపై ఆధారపడి ఉంటుంది (ఉదాహరణకు సమాధానమిచ్చే వ్యక్తి మరియు తల్లి ఆ నవజాత శిశువుతో కలిసి ఉండకపోవడం). కాబట్టి సమాధానమిచ్చే వ్యక్తి నుండి మరింత వివరణ అవసరం కావచ్చు.</span>
<span style="color:blue">గమనిక: ఏదైనా నిర్దిష్ట కాలవ్యవధిని పేర్కొనకపోతే, ప్రశ్నలు సాధారణంగా “మరణానికి దారితీసిన అనారోగ్యం సమయంలో” అనే కాలాన్ని సూచిస్తాయి. కొన్ని సమస్యలు (ఉదాహరణకు COPD లో శ్వాస తీసుకోవడంలో ఇబ్బందులు) ఎక్కువ కాలం పాటు నిరంతరం ఉండి, చివరకు మరణానికి దారితీయవచ్చు. ఇతర సమస్యలు లేదా అనారోగ్యాలు గతంలో లక్షణాలను చూపించి ఉండవచ్చు, కానీ మరణానికి ముందే ఆ వ్యక్తి ఆ లక్షణాల నుండి కోలుకుంటే, అవి మరణానికి సంబంధించినవి కాకపోవచ్చు.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the correct answer. In the case of stillbirth or neonatal deaths, further clarification from the respondent may be needed before directly selecting an answer.</span>
<span style="color:blue">● If the respondent is the mother and it is a stillbirth, record "Yes".</span>
<span style="color:blue">● If the respondent is the mother and it is a neonatal death, the answer is almost likely to be "Yes", but it may be "No" if the respondent reports a situation where she did not live together with her newborn.</span>
<span style="color:blue">● If the respondent is not the mother and it is a stillbirth, record "Yes" if the respondent states that they lived together with the deceased's mother.</span>
<span style="color:blue">● If the respondent is not the mother and it is a neonate, the answer is almost likely to be "Yes" if the respondent lives together with the mother. However, this depends on circumstances (for example the respondent and mother not living together with that newborn). Therefore further explanation from the respondent may be needed.</span>
<span style="color:blue">Note: Unless a specific time period is specified, questions generally refer to the period “during the illness leading to death”. Some problems (for example breathing difficulties in COPD) may persist continuously for a long period and eventually lead to death. Other problems or illnesses might have shown symptoms in the past, but if the person recovered from those symptoms before death, they may not be related to the death.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">సరియైన సమాధానాన్ని ఎంచుకోండి. చనిపోయి పుట్టిన బిడ్డ లేదా నవజాత శిశువు మరణాల సందర్భంలో, సమాధానాన్ని నేరుగా ఎంచుకునే ముందు సమాధానమిచ్చే వ్యక్తి నుండి మరింత స్పష్టత అవసరం కావచ్చు.</span>
<span style="color:blue">● సమాధానమిచ్చే వ్యక్తి తల్లి అయ్యి, అది చనిపోయి పుట్టిన బిడ్డ అయితే, "అవును" అని నమోదు చేయండి.</span>
<span style="color:blue">● సమాధానమిచ్చే వ్యక్తి తల్లి అయ్యి, అది నవజాత శిశువు మరణం అయితే, సమాధానం దాదాపు "అవును" అయ్యే అవకాశం ఉంది, కానీ సమాధానమిచ్చే వ్యక్తి తన నవజాత శిశువుతో కలిసి ఉండని పరిస్థితిని తెలిపితే "లేదు" కావచ్చు.</span>
<span style="color:blue">● సమాధానమిచ్చే వ్యక్తి తల్లి కాకపోతే మరియు అది చనిపోయి పుట్టిన బిడ్డ అయితే, సమాధానమిచ్చే వ్యక్తి తాను మరణించిన వ్యక్తి యొక్క తల్లితో కలిసి నివసించినట్లు తెలిపితే "అవును" అని నమోదు చేయండి.</span>
<span style="color:blue">● సమాధానమిచ్చే వ్యక్తి తల్లి కాకపోతే మరియు అది నవజాత శిశువు అయితే, సమాధానమిచ్చే వ్యక్తి తల్లితో కలిసి నివసిస్తే సమాధానం దాదాపు "అవును" అయ్యే అవకాశం ఉంది. అయితే, ఇది పరిస్థితులపై ఆధారపడి ఉంటుంది (ఉదాహరణకు సమాధానమిచ్చే వ్యక్తి మరియు తల్లి ఆ నవజాత శిశువుతో కలిసి ఉండకపోవడం). కాబట్టి సమాధానమిచ్చే వ్యక్తి నుండి మరింత వివరణ అవసరం కావచ్చు.</span>
<span style="color:blue">గమనిక: ఏదైనా నిర్దిష్ట కాలవ్యవధిని పేర్కొనకపోతే, ప్రశ్నలు సాధారణంగా “మరణానికి దారితీసిన అనారోగ్యం సమయంలో” అనే కాలాన్ని సూచిస్తాయి. కొన్ని సమస్యలు (ఉదాహరణకు దీర్ఘకాలిక అడ్డంకి శ్వాసకోశ జబ్బు (సీఓపీడీ) లో శ్వాస తీసుకోవడంలో ఇబ్బందులు) ఎక్కువ కాలం పాటు నిరంతరం ఉండి, చివరకు మరణానికి దారితీయవచ్చు. ఇతర సమస్యలు లేదా అనారోగ్యాలు గతంలో లక్షణాలను చూపించి ఉండవచ్చు, కానీ మరణానికి ముందే ఆ వ్యక్తి ఆ లక్షణాల నుండి కోలుకుంటే, అవి మరణానికి సంబంధించినవి కాకపోవచ్చు.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the correct answer. In the case of stillborn baby or newborn deaths, further clarity from the respondent may be needed before directly selecting an answer.</span>
<span style="color:blue">● If the respondent is the mother, and it is a stillborn baby, enter "Yes".</span>
<span style="color:blue">● If the respondent is the mother, and it is a newborn death, the answer is almost likely to be "Yes", but if the respondent reports a situation where she did not live together with her newborn baby, it could be "No".</span>
<span style="color:blue">● If the respondent is not the mother and it is a stillborn baby, enter "Yes" if the respondent states that they lived together with the deceased person's mother.</span>
<span style="color:blue">● If the respondent is not the mother and it is a newborn baby, if the respondent lives/lived together with the mother the answer is almost likely to be "Yes". However, this depends on circumstances (for example, the respondent and the mother not staying together with that newborn baby). Therefore further explanation from the respondent may be needed.</span>
<span style="color:blue">Note: Unless any specific time period is mentioned, questions generally refer to the period “during the illness that led to death”. Some problems (for example difficulties in breathing in chronic obstructive respiratory disease (COPD)) may remain continuously for a long time and finally lead to death. Other problems or illnesses may have shown symptoms in the past, but if the person recovered from those symptoms prior to death, they may not be related to the death.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`. Retains raw English/Latin token(s) `COPD` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Unexpanded Latin acronym 'COPD' present in final note.)

### M261. `question / Id10020 / guidance_hint`
- **Item:** `question / Id10020 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If you do not know the full date of birth, select the option “NO”; you will then skip the next question on date of birth (Id10021) to specify the date – and jump to the question on knowing the date of death (Id10022). This happens automatically in ODK. In some cases, particularly for elderly adults, the use of community calendars of significant historical events may facilitate the approximation of a year of birth.If the response is “YES”, complete the date of birth</span>`
- **Previous Text:** `<span style="color:blue">ఒకవేళ పూర్తి పుట్టిన తేదీ తెలియకపోతే, “కాదు” (NO) అనే ఎంపికను ఎంచుకోండి; అప్పుడు మీరు తేదీని నమోదు చేసే పుట్టిన తేదీ గురించిన తదుపరి ప్రశ్న (Id10021) ను దాటవేసి, మరణించిన తేదీ తెలిసి ఉండటానికి సంబంధించిన ప్రశ్నకు (Id10022) వెళ్తారు. ODK లో ఇది ఆటోమేటిక్‌గా జరుగుతుంది. కొన్ని సందర్భాలలో, ముఖ్యంగా వృద్ధుల విషయంలో, ముఖ్యమైన చారిత్రక సంఘటనల స్థానిక క్యాలెండర్‌లను ఉపయోగించడం ద్వారా పుట్టిన సంవత్సరాన్ని సుమారుగా అంచనా వేయడం సులభం కావచ్చు. సమాధానం “అవును” (YES) అయితే, పుట్టిన తేదీని నమోదు చేయండి</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If the complete date of birth is not known, select the option “No” (NO); then you will skip the next question on date of birth where the date is entered (Id10021) and go to the question regarding whether the date of death is known (Id10022). In ODK this happens automatically. In some cases, especially for elderly persons, it may be easier to approximately estimate the year of birth by using local calendars of important historical events. If the answer is “Yes” (YES), enter the date of birth</span>`
- **Corrected Text:** `<span style="color:blue">ఒకవేళ పూర్తి పుట్టిన తేదీ తెలియకపోతే, “లేదు” అనే ఎంపికను ఎంచుకోండి; అప్పుడు మీరు తేదీని నమోదు చేసే పుట్టిన తేదీ గురించిన తదుపరి ప్రశ్న (Id10021) ను దాటవేసి, మరణించిన తేదీ తెలిసి ఉండటానికి సంబంధించిన ప్రశ్నకు (Id10022) వెళ్తారు. ఓడీకే లో ఇది ఆటోమేటిక్‌గా జరుగుతుంది. కొన్ని సందర్భాలలో, ముఖ్యంగా వృద్ధుల విషయంలో, ముఖ్యమైన చారిత్రక సంఘటనల స్థానిక క్యాలెండర్‌లను ఉపయోగించడం ద్వారా పుట్టిన సంవత్సరాన్ని సుమారుగా అంచనా వేయడం సులభం కావచ్చు. సమాధానం “అవును” అయితే, పుట్టిన తేదీని నమోదు చేయండి</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If the complete date of birth is not known, select the “No” option; then you will skip the next question about date of birth where you enter the date (Id10021), and go to the question regarding whether the date of death is known (Id10022). In ODK this happens automatically. In some cases, especially for elderly persons, it may be easier to approximately estimate the year of birth by using local calendars of important historical events. If the answer is “Yes”, enter the date of birth</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`. Retains raw English/Latin token(s) `NO, ODK, YES` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical English '(NO)' and '(YES)' retained.)

### M262. `question / Id10021 / guidance_hint`
- **Item:** `question / Id10021 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the date of birth. The format for date is in day, month, year (dd/mm/yyyy). This will be a calendar format for ODK.</span>`
- **Previous Text:** `<span style="color:blue">పుట్టిన తేదీని నమోదు చేయండి. తేదీ ఫార్మాట్ రోజు, నెల, సంవత్సరం (dd/mm/yyyy) లో ఉండాలి. ODK లో ఇది క్యాలెండర్ ఫార్మాట్‌లో ఉంటుంది.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the date of birth. The date format should be day, month, year (dd/mm/yyyy). In ODK this will be in calendar format.</span>`
- **Corrected Text:** `<span style="color:blue">పుట్టిన తేదీని నమోదు చేయండి. తేదీ ఫార్మాట్ రోజు, నెల, సంవత్సరం (రోజు/నెల/సంవత్సరం) లో ఉండాలి. ఓడీకే లో ఇది క్యాలెండర్ ఫార్మాట్‌లో ఉంటుంది.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the date of birth. The date format should be in day, month, year (day/month/year). In ODK this will be in calendar format.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `dd/mm/yyyy, ODK` inside Telugu-script string; localize/transliterate into Telugu script.

### M263. `question / Id10022 / guidance_hint`
- **Item:** `question / Id10022 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The list of deaths in the paperwork on the assigned verbal autopsy case should have this information, but the question should also be asked of respondents. NOTE: For ODK you will need to have the full date of death to enter it. If you do not have the full date of death you should select “NO”. Then in ODK, you will be asked an additional question about the year of death. Fill in the year of death in four digits. For the paper version of the questionnaire, if they are unsure of the date enter the year of death if known. </span>`
- **Previous Text:** `<span style="color:blue">కేటాయించిన వెర్బల్ ఆటాప్సీ కేసు కాగితాలలోని మరణాల జాబితాలో ఈ సమాచారం ఉండాలి, కానీ సమాధానమిచ్చే వ్యక్తులను కూడా ఈ ప్రశ్న అడగాలి. గమనిక: ODK కోసం నమోదు చేయడానికి మీకు పూర్తి మరణించిన తేదీ అవసరం. మీ వద్ద పూర్తి మరణించిన తేదీ లేకపోతే మీరు “కాదు” (NO) ను ఎంచుకోవాలి. అప్పుడు ODK లో, మరణించిన సంవత్సరం గురించి అదనపు ప్రశ్న అడగబడుతుంది. మరణించిన సంవత్సరాన్ని నాలుగు అంకెలలో నమోదు చేయండి. పేపర్ ప్రశ్నాపత్రం విషయంలో, వారికి తేదీ ఖచ్చితంగా తెలియనప్పుడు, మరణించిన సంవత్సరం తెలిస్తే దాన్ని నమోదు చేయండి. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This information should be in the list of deaths in the assigned Verbal Autopsy case papers, however respondents must also be asked this question. Note: For ODK you need the complete date of death in order to enter it. If you do not have the complete date of death you must select “No” (NO). Then in ODK, an additional question about the year of death will be asked. Enter the year of death in four digits. In the case of a paper questionnaire, when they do not know the date exactly, enter the year of death if known. </span>`
- **Corrected Text:** `<span style="color:blue">కేటాయించిన వెర్బల్ ఆటాప్సీ కేసు కాగితాలలోని మరణాల జాబితాలో ఈ సమాచారం ఉండాలి, కానీ సమాధానమిచ్చే వ్యక్తులను కూడా ఈ ప్రశ్న అడగాలి. గమనిక: ఓడీకే కోసం నమోదు చేయడానికి మీకు పూర్తి మరణించిన తేదీ అవసరం. మీ వద్ద పూర్తి మరణించిన తేదీ లేకపోతే మీరు “లేదు” ను ఎంచుకోవాలి. అప్పుడు ఓడీకే లో, మరణించిన సంవత్సరం గురించి అదనపు ప్రశ్న అడగబడుతుంది. మరణించిన సంవత్సరాన్ని నాలుగు అంకెలలో నమోదు చేయండి. పేపర్ ప్రశ్నాపత్రం విషయంలో, వారికి తేదీ ఖచ్చితంగా తెలియనప్పుడు, మరణించిన సంవత్సరం తెలిస్తే దాన్ని నమోదు చేయండి. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This information should be in the list of deaths in the assigned verbal autopsy case papers, but you must also ask this question to the respondents. Note: For ODK, you need the complete date of death in order to enter it. If you do not have the complete date of death, you must select “No”. Then in ODK, an additional question about the year of death will be asked. Enter the year of death in four digits. In the case of a paper questionnaire, when they do not know the date exactly, if the year of death is known, enter it. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`. Retains raw English/Latin token(s) `ODK, NO` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical English '(NO)' retained.)

### M264. `question / Id10023_a / guidance_hint`
- **Item:** `question / Id10023_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The death information from the paperwork on the assigned verbal autopsy should have this information. You should still ask the respondent and then record their response for the date of death using the day/month/year (dd/mm/yyyy) format. This will be a calendar format for ODK, so you will need to put in the full date. For the paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, record the year of death. If the deceased was a stillborn baby, enter the date of delivery as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate, child or adult. Therefore, be very careful in completing the date of birth and date of death. If you make a mistake in the date of birth or death you will fill in a wrong questionnaire. </span>`
- **Previous Text:** `<span style="color:blue">కేటాయించిన వెర్బల్ ఆటాప్సీ కాగితాలలో మరణం గురించిన ఈ సమాచారం ఉండాలి. అయినప్పటికీ మీరు సమాధానమిచ్చే వ్యక్తిని అడిగి, వారు చెప్పిన మరణించిన తేదీని రోజు/నెల/సంవత్సరం (dd/mm/yyyy) ఫార్మాట్‌లో నమోదు చేయాలి. ఇది ODK లో క్యాలెండర్ ఫార్మాట్ అవుతుంది, కాబట్టి మీరు పూర్తి తేదీని నమోదు చేయాల్సి ఉంటుంది. పేపర్ ప్రశ్నాపత్రం అయితే, ఇచ్చిన బాక్సులలో వివరాలు నింపాలి. వారికి ఖచ్చితమైన తేదీ తెలియకపోతే, మరణించిన సంవత్సరాన్ని నమోదు చేయండి. మరణించిన వ్యక్తి కడుపులోనే చనిపోయి పుట్టిన బిడ్డ (స్టిల్‌బర్త్) అయితే, ప్రసవం జరిగిన తేదీని మరణించిన తేదీగా నమోదు చేయండి. మీరు పూర్తి పుట్టిన తేదీ మరియు పూర్తి మరణించిన తేదీని నమోదు చేస్తే, ఎలక్ట్రానిక్ పరికరం స్వయంచాలకంగా నవజాత శిశువు, పిల్లలు లేదా పెద్దలు అనే మూడు వయో వర్గాలలో ఒకదానికి సంబంధించిన ప్రశ్నాపత్రాన్ని ఎంచుకుంటుంది. కాబట్టి, పుట్టిన తేదీ మరియు మరణించిన తేదీని నమోదు చేసేటప్పుడు చాలా జాగ్రత్తగా ఉండండి. మీరు పుట్టిన తేదీ లేదా మరణించిన తేదీలో పొరపాటు చేస్తే తప్పుడు ప్రశ్నాపత్రాన్ని నింపాల్సి వస్తుంది. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This information about the death should be in the assigned Verbal Autopsy papers. Nevertheless you must ask the respondent and enter the date of death they state in day/month/year (dd/mm/yyyy) format. This becomes a calendar format in ODK, so you will need to enter the full date. If it is a paper questionnaire, details must be filled in the boxes provided. If they do not know the exact date, enter the year of death. If the deceased is a baby born dead in the womb (stillbirth), enter the date delivery occurred as the date of death. If you enter the complete date of birth and complete date of death, the electronic device automatically selects the questionnaire for one of the three age categories: neonate, child, or adult. Therefore, be very careful when entering the date of birth and date of death. If you make a mistake in the date of birth or date of death, you will end up filling out the wrong questionnaire. </span>`
- **Corrected Text:** `<span style="color:blue">కేటాయించిన వెర్బల్ ఆటాప్సీ కాగితాలలో మరణం గురించిన ఈ సమాచారం ఉండాలి. అయినప్పటికీ మీరు సమాధానమిచ్చే వ్యక్తిని అడిగి, వారు చెప్పిన మరణించిన తేదీని రోజు/నెల/సంవత్సరం (రోజు/నెల/సంవత్సరం) ఫార్మాట్‌లో నమోదు చేయాలి. ఇది ఓడీకే లో క్యాలెండర్ ఫార్మాట్ అవుతుంది, కాబట్టి మీరు పూర్తి తేదీని నమోదు చేయాల్సి ఉంటుంది. పేపర్ ప్రశ్నాపత్రం అయితే, ఇచ్చిన బాక్సులలో వివరాలు నింపాలి. వారికి ఖచ్చితమైన తేదీ తెలియకపోతే, మరణించిన సంవత్సరాన్ని నమోదు చేయండి. మరణించిన వ్యక్తి కడుపులోనే చనిపోయి పుట్టిన బిడ్డ (స్టిల్‌బర్త్) అయితే, ప్రసవం జరిగిన తేదీని మరణించిన తేదీగా నమోదు చేయండి. మీరు పూర్తి పుట్టిన తేదీ మరియు పూర్తి మరణించిన తేదీని నమోదు చేస్తే, ఎలక్ట్రానిక్ పరికరం స్వయంచాలకంగా నవజాత శిశువు, పిల్లలు లేదా పెద్దలు అనే మూడు వయో వర్గాలలో ఒకదానికి సంబంధించిన ప్రశ్నాపత్రాన్ని ఎంచుకుంటుంది. కాబట్టి, పుట్టిన తేదీ మరియు మరణించిన తేదీని నమోదు చేసేటప్పుడు చాలా జాగ్రత్తగా ఉండండి. మీరు పుట్టిన తేదీ లేదా మరణించిన తేదీలో పొరపాటు చేస్తే తప్పుడు ప్రశ్నాపత్రాన్ని నింపాల్సి వస్తుంది. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This information about the death should be in the assigned verbal autopsy papers. Nevertheless, you must ask the respondent and enter the date of death they state in day/month/year (day/month/year) format. This will be a calendar format in ODK, so you will have to enter the complete date. If it is a paper questionnaire, details must be filled in the given boxes. If they do not know the exact date, enter the year of death. If the deceased person is a baby born dead in the womb (stillbirth), enter the date of delivery as the date of death. If you enter the full date of birth and full date of death, the electronic device automatically selects the questionnaire corresponding to one of the three age categories: neonate/newborn, child, or adult. Therefore, be very careful when entering the date of birth and date of death. If you make a mistake in the date of birth or date of death, you will end up having to fill out the wrong questionnaire. </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `dd/mm/yyyy, ODK` inside Telugu-script string; localize/transliterate into Telugu script.

### M265. `question / Id10023_b / guidance_hint`
- **Item:** `question / Id10023_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The death information from the paperwork on the assigned verbal autopsy should have this information. You should still ask the respondent and then record their response for the date of death using the day/month/year (dd/mm/yyyy) format. This will be a calendar format for ODK, so you will need to put in the full date. For the paper questionnaire, you will fill in the boxes provided. If they are unsure of the exact date, record the year of death. If the deceased was a stillborn baby, enter the date of delivery as the date of death. If you have recorded the full date of birth and the full date of death, the electronic device will automatically select the questionnaire corresponding to one of the three age groups: neonate, child or adult. Therefore, be very careful in completing the date of birth and date of death. If you make a mistake in the date of birth or death you will fill in a wrong questionnaire. </span>`
- **Previous Text:** `<span style="color:blue">కేటాయించిన వెర్బల్ ఆటాప్సీ కాగితాలలో మరణం గురించిన ఈ సమాచారం ఉండాలి. అయినప్పటికీ మీరు సమాధానమిచ్చే వ్యక్తిని అడిగి, వారు చెప్పిన మరణించిన తేదీని రోజు/నెల/సంవత్సరం (dd/mm/yyyy) ఫార్మాట్‌లో నమోదు చేయాలి. ఇది ODK లో క్యాలెండర్ ఫార్మాట్ అవుతుంది, కాబట్టి మీరు పూర్తి తేదీని నమోదు చేయాల్సి ఉంటుంది. పేపర్ ప్రశ్నాపత్రం అయితే, ఇచ్చిన బాక్సులలో వివరాలు నింపాలి. వారికి ఖచ్చితమైన తేదీ తెలియకపోతే, మరణించిన సంవత్సరాన్ని నమోదు చేయండి. మరణించిన వ్యక్తి కడుపులోనే చనిపోయి పుట్టిన బిడ్డ (స్టిల్‌బర్త్) అయితే, ప్రసవం జరిగిన తేదీని మరణించిన తేదీగా నమోదు చేయండి. మీరు పూర్తి పుట్టిన తేదీ మరియు పూర్తి మరణించిన తేదీని నమోదు చేస్తే, ఎలక్ట్రానిక్ పరికరం స్వయంచాలకంగా నవజాత శిశువు, పిల్లలు లేదా పెద్దలు అనే మూడు వయో వర్గాలలో ఒకదానికి సంబంధించిన ప్రశ్నాపత్రాన్ని ఎంచుకుంటుంది. కాబట్టి, పుట్టిన తేదీ మరియు మరణించిన తేదీని నమోదు చేసేటప్పుడు చాలా జాగ్రత్తగా ఉండండి. మీరు పుట్టిన తేదీ లేదా మరణించిన తేదీలో పొరపాటు చేస్తే తప్పుడు ప్రశ్నాపత్రాన్ని నింపాల్సి వస్తుంది. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This information about the death should be in the assigned Verbal Autopsy papers. Nevertheless you must ask the respondent and enter the date of death they state in day/month/year (dd/mm/yyyy) format. This becomes a calendar format in ODK, so you will need to enter the full date. If it is a paper questionnaire, details must be filled in the boxes provided. If they do not know the exact date, enter the year of death. If the deceased is a baby born dead in the womb (stillbirth), enter the date delivery occurred as the date of death. If you enter the complete date of birth and complete date of death, the electronic device automatically selects the questionnaire for one of the three age categories: neonate, child, or adult. Therefore, be very careful when entering the date of birth and date of death. If you make a mistake in the date of birth or date of death, you will end up filling out the wrong questionnaire. </span>`
- **Corrected Text:** `<span style="color:blue">కేటాయించిన వెర్బల్ ఆటాప్సీ కాగితాలలో మరణం గురించిన ఈ సమాచారం ఉండాలి. అయినప్పటికీ మీరు సమాధానమిచ్చే వ్యక్తిని అడిగి, వారు చెప్పిన మరణించిన తేదీని రోజు/నెల/సంవత్సరం (రోజు/నెల/సంవత్సరం) ఫార్మాట్‌లో నమోదు చేయాలి. ఇది ఓడీకే లో క్యాలెండర్ ఫార్మాట్ అవుతుంది, కాబట్టి మీరు పూర్తి తేదీని నమోదు చేయాల్సి ఉంటుంది. పేపర్ ప్రశ్నాపత్రం అయితే, ఇచ్చిన బాక్సులలో వివరాలు నింపాలి. వారికి ఖచ్చితమైన తేదీ తెలియకపోతే, మరణించిన సంవత్సరాన్ని నమోదు చేయండి. మరణించిన వ్యక్తి కడుపులోనే చనిపోయి పుట్టిన బిడ్డ (స్టిల్‌బర్త్) అయితే, ప్రసవం జరిగిన తేదీని మరణించిన తేదీగా నమోదు చేయండి. మీరు పూర్తి పుట్టిన తేదీ మరియు పూర్తి మరణించిన తేదీని నమోదు చేస్తే, ఎలక్ట్రానిక్ పరికరం స్వయంచాలకంగా నవజాత శిశువు, పిల్లలు లేదా పెద్దలు అనే మూడు వయో వర్గాలలో ఒకదానికి సంబంధించిన ప్రశ్నాపత్రాన్ని ఎంచుకుంటుంది. కాబట్టి, పుట్టిన తేదీ మరియు మరణించిన తేదీని నమోదు చేసేటప్పుడు చాలా జాగ్రత్తగా ఉండండి. మీరు పుట్టిన తేదీ లేదా మరణించిన తేదీలో పొరపాటు చేస్తే తప్పుడు ప్రశ్నాపత్రాన్ని నింపాల్సి వస్తుంది. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This information about the death should be in the assigned verbal autopsy papers. Nevertheless, you must ask the respondent and enter the date of death they state in day/month/year (day/month/year) format. This will be a calendar format in ODK, so you will have to enter the complete date. If it is a paper questionnaire, details must be filled in the given boxes. If they do not know the exact date, enter the year of death. If the deceased person is a baby born dead in the womb (stillbirth), enter the date of delivery as the date of death. If you enter the full date of birth and full date of death, the electronic device automatically selects the questionnaire corresponding to one of the three age categories: neonate/newborn, child, or adult. Therefore, be very careful when entering the date of birth and date of death. If you make a mistake in the date of birth or date of death, you will end up having to fill out the wrong questionnaire. </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `dd/mm/yyyy, ODK` inside Telugu-script string; localize/transliterate into Telugu script.

### M266. `question / Id10051 / guidance_hint`
- **Item:** `question / Id10051 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The project site will determine if this information should be collected. If you choose "NO", you will skip details about the place of residence, education, and family. If you select "YES", proceed with the next question. Site programmers may make this question hidden to the interviewers.</span>`
- **Previous Text:** `<span style="color:blue">ఈ సమాచారాన్ని సేకరించాలా వద్దా అనేది ప్రాజెక్ట్ సైట్ నిర్ణయిస్తుంది. మీరు "కాదు" (NO) అని ఎంచుకుంటే, నివాస స్థలం, చదువు మరియు కుటుంబ వివరాలు దాటవేయబడతాయి. మీరు "అవును" (YES) అని ఎంచుకుంటే, తర్వాతి ప్రశ్నకు వెళ్లండి. సైట్ ప్రోగ్రామర్లు ఇంటర్వ్యూ చేసేవారికి ఈ ప్రశ్న కనిపించకుండా చేయవచ్చు.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Whether to collect this information or not is decided by the project site. If you select "No" (NO), place of residence, education, and household details will be skipped. If you select "Yes" (YES), proceed to the next question. Site programmers may hide this question from interviewers.</span>`
- **Corrected Text:** `<span style="color:blue">ఈ సమాచారాన్ని సేకరించాలా వద్దా అనేది ప్రాజెక్ట్ సైట్ నిర్ణయిస్తుంది. మీరు "లేదు" అని ఎంచుకుంటే, నివాస స్థలం, చదువు మరియు కుటుంబ వివరాలు దాటవేయబడతాయి. మీరు "అవును" అని ఎంచుకుంటే, తర్వాతి ప్రశ్నకు వెళ్లండి. సైట్ ప్రోగ్రామర్లు ఇంటర్వ్యూ చేసేవారికి ఈ ప్రశ్న కనిపించకుండా చేయవచ్చు.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The project site decides whether or not to collect this information. If you select "No", place of residence, education, and household/family details will be skipped. If you select "Yes", proceed to the next question. Site programmers can make this question invisible to interviewers.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`. Retains raw English/Latin token(s) `NO, YES` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical English '(NO)' and '(YES)' retained.)

### M267. `question / Id10052 / guidance_hint`
- **Item:** `question / Id10052 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Select the appropriate response according to the local definitions for citizenship. A naturalized citizen is an individual that was born elsewhere but now has become a citizen of the country. A foreign national is an individual who is not a citizen of the host country in which (s)he is residing or temporarily staying.</span>`
- **Previous Text:** `<span style="color:blue">పౌరసత్వానికి సంబంధించిన స్థానిక నిర్వచనాల ప్రకారం సరైన సమాధానాన్ని ఎంచుకోండి. వేరే చోట జన్మించి, ఇప్పుడు ఈ దేశ పౌరసత్వం పొందిన వ్యక్తిని సహజసిద్ధ పౌరుడు అంటారు. నివసిస్తున్న లేదా తాత్కాలికంగా ఉంటున్న దేశ పౌరసత్వం లేని వ్యక్తిని విదేశీయుడు అంటారు.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Select the appropriate answer according to local definitions related to citizenship. A person born elsewhere who has now obtained citizenship of this country is called a naturalized citizen. A person who does not hold citizenship of the country where they reside or stay temporarily is called a foreigner.</span>`
- **Corrected Text:** `<span style="color:blue">పౌరసత్వానికి సంబంధించిన స్థానిక నిర్వచనాల ప్రకారం సరైన సమాధానాన్ని ఎంచుకోండి. వేరే చోట జన్మించి, ఇప్పుడు ఈ దేశ పౌరసత్వం పొందిన వ్యక్తిని పౌరసత్వం పొందిన వ్యక్తి (న్యాచురలైజ్డ్ సిటిజన్) అంటారు. నివసిస్తున్న లేదా తాత్కాలికంగా ఉంటున్న దేశ పౌరసత్వం లేని వ్యక్తిని విదేశీయుడు అంటారు.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Select the appropriate answer according to local definitions of citizenship. A person born elsewhere who has now acquired citizenship of this country is called a person who acquired citizenship (naturalized citizen). A person who does not have citizenship of the country where they are residing or temporarily staying is called a foreigner/alien.</span>`
- **Clinical / Verbal Autopsy Rationale:** Inverted definition of `'naturalized citizen'`: defines someone born elsewhere who became a citizen as `'సహజసిద్ధ పౌరుడు'` ('natural/innate citizen') instead of `'పౌరసత్వం పొందిన వ్యక్తి'` (contradicting `select_500/naturalized_citizen`). [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M268. `question / noteon / guidance_hint`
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
<span style="color:blue"> మరణానికి దారితీసిన సంఘటనలను వివరించమని సమాధానమిచ్చే వ్యక్తులను అడగండి. మీరు ఇలా చదవాలి: “మీరు ఇచ్చిన సమాచారానికి ధన్యవాదాలు. ఇప్పుడు దయచేసి మరణానికి దారితీసిన సంఘటనల గురించి మీ స్వంత మాటల్లో చెప్పగలరా?” వారు సమాధానం చెబుతున్నప్పుడు, చెప్పిన విషయాలను వివరంగా రాసుకోండి లేదా ఆప్షన్ ఉంటే ఆడియో రికార్డ్ చేయండి. సంకేతాలు మరియు లక్షణాలు, చికిత్స/సంరక్షణ కోసం వెళ్లిన సమయం, ఇంకా స్పష్టత అవసరమైన ఏవైనా అంశాలు వంటి కీలక వివరాలను తప్పకుండా నమోదు చేయండి. ఒకవేళ ఎలక్ట్రానిక్ డేటా క్యాప్చర్ సిస్టమ్ (ఉదాహరణకు ODK) ఉపయోగిస్తుంటే, ఇంటర్వ్యూ ముగిసిన తర్వాత ఈ నోట్స్‌ను ఎలక్ట్రానిక్ సిస్టమ్‌లో నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ప్రాథమిక సమాధానం పూర్తి చేసిన తర్వాత, అవసరమైన మేరకు అదనపు సమాచారం కోసం వివరాలు అడగండి:</span>
<span style="color:blue"> ● లక్షణాలను గుర్తించడం (మొదటి లక్షణాలు ఎప్పుడు కనిపించాయి, అతనికి/ఆమెకు వేరే ఏ లక్షణాలు ఉన్నాయి, పరిస్థితి తీవ్రంగా ఉందని సమాధానమిచ్చే వ్యక్తి/కుటుంబ సభ్యులు ఎప్పుడు గ్రహించారు, మొదటి మరియు అత్యంత తీవ్రమైన లక్షణాలను ఎవరు గుర్తించారు);</span>
<span style="color:blue"> ● సమయం (మొదటి లక్షణాలు కనిపించినప్పటి నుండి పరిస్థితి తీవ్రంగా ఉందని గ్రహించడానికి ఎంత సమయం పట్టింది); </span>
<span style="color:blue"> ● ఇంట్లో మరియు ఇంటి బయట తీసుకున్న చర్యలు (మొదటి లక్షణం/లక్షణాలు మరియు తీవ్రమైన లక్షణం/లక్షణాలు కనిపించిన ఎంత సమయానికి ఏదైనా చర్య తీసుకున్నారు, ఎలాంటి చర్యలు తీసుకున్నారు, ఏదైనా చికిత్స అందించారా, ఏం చికిత్స ఇచ్చారు, సంరక్షణ/వైద్యం కోసం వెళ్లాలా వద్దా అనే నిర్ణయం ఎవరు తీసుకున్నారు, ఈ చర్యకు గల కారణం ఏమిటి, ఇంటి బయట సంరక్షణ/వైద్యం కోరకపోతే – ఎందుకు?)</span>
<span style="color:blue"> ● రవాణా (ఇంటి బయట వైద్యం కోసం వెళ్లాలని నిర్ణయం తీసుకున్నప్పటి నుండి వాహనం దొరకడానికి పట్టిన సమయం, మొదటి స్థాయి వైద్యం మరియు ఏదైనా రెఫరల్ (మరో ఆసుపత్రికి పంపడం) కు చేరుకోవడానికి ఉపయోగించిన రవాణా సాధనం రకం, ప్రయాణంలో గడిపిన సమయం, వైద్యం అందేలోపు ఏవైనా ఆలస్యాలు జరిగాయా). </span>
<span style="color:blue"> ● వైద్య సిబ్బంది ప్రవర్తన (ఇచ్చిన సలహా, అందించిన చికిత్స, ఆరోగ్య కేంద్రాలకు చేరుకున్న తర్వాత సంరక్షణ అందడానికి ఎంత సమయం పట్టింది, పూర్తి రెఫరల్ (మరో ఆసుపత్రికి పంపడం) వివరాలు, రెఫరల్ చేసిన సమయం, ఆసుపత్రుల మధ్య ప్రయాణానికి పట్టిన సమయం, రెఫరల్ కు వెళ్లకపోవడానికి లేదా ఆలస్యం కావడానికి కారణాలు, రెఫరల్ అనుభవం).</span>
<span style="color:blue"> కోవిడ్-19 (COVID-19) అనుమానిత మరణాలను గుర్తించే ప్రయత్నంలో, VA ప్రశ్నావళిలోని క్లోజ్డ్ ప్రశ్నల విభాగంలో లేని ముఖ్యమైన వివరాలు మరియు సమాచారాన్ని తెలుసుకోవడానికి ఓపెన్ కథనం చాలా ఉపయోగకరంగా ఉంటుంది. కోవిడ్-19 కు సంబంధించిన సమాచారం కోసం సమాధానమిచ్చే వ్యక్తులను అడగడానికి ఉపయోగపడే ప్రశ్నల మార్గదర్శకాల కొరకు, PCVA మార్గదర్శక మాన్యువల్‌ను చూడండి (ఇది WHO VA ప్రమాణాల వెబ్‌పేజీలో అందుబాటులో ఉంచబడుతుంది). ఇంటర్వ్యూలో తెలిసినట్లయితే ఓపెన్ కథనంలో చేర్చదగిన అదనపు అంశాల జాబితాను క్రింది చెక్‌లిస్ట్ అందిస్తుంది. ఈ చెక్‌లిస్ట్‌లో లేకపోయినా ఇతర అదనపు అంశాలను కూడా మీరు నిస్సందేహంగా నమోదు చేయవచ్చు. </span>
<span style="color:blue"> కథనం ఓపెన్ స్పేస్‌లో నమోదు చేయవలసిన అదనపు అంశాల చెక్‌లిస్ట్</span>
<span style="color:blue"> ● స్థానిక అధికారులు అందించిన మరణ కారణం గురించి అధికారిక పోలీసు లేదా మెడికో-లీగల్ అభిప్రాయం ఉంటే (సాధారణంగా ప్రమాదాలు లేదా గాయాలు జరిగినప్పుడు). గాయాల గురించి అదనపు సమాచారం: కుటుంబ సభ్యులు గాయం జరిగినట్లు చెబితే, ఆ గాయం వివరాలను నమోదు చేయండి (రకం, జరిగిన విధానం, జరిగిన ప్రదేశం మరియు గాయపడిన శరీర భాగాలు);</span>
<span style="color:blue"> ● మీరు అడగకపోయినా, అది తనకు తాను చేసుకున్నది (స్వయంగా కలిగించుకున్నది) అని చెబితే;</span>
<span style="color:blue"> ● రోడ్డు ప్రమాదం కాకుండా ఇతర రవాణా ప్రమాదం అయితే, ఉదాహరణకు రైలు / పడవ / విమానం వల్ల ప్రాణాంతక గాయం అయితే; </span>
<span style="color:blue"> ● పైనుండి పడిపోవడం వల్ల అయితే, గాయపడిన శరీర భాగాలను నమోదు చేయండి; </span>
<span style="color:blue"> ● క్రిమిసంహారక మందులు, కిరోసిన్ లేదా ఇతర రసాయనాల వల్ల విషబాధ అయితే, ఆ విషం రకాన్ని నమోదు చేయండి;</span>
<span style="color:blue"> ● నీటిలో మునిగిపోవడం వల్ల అయితే, అది ఎక్కడ జరిగిందో నమోదు చేయండి – నది / చెరువు / సముద్రం / స్విమ్మింగ్ పూల్ మొదలైనవి;</span>
<span style="color:blue"> ● కాలిన గాయాలు / అగ్ని ప్రమాదం వల్ల గాయం అయితే, కాలిన గాయం ప్రభావం పడిన అన్ని శరీర భాగాలను మరియు ఆ కాలిన గాయం ఎలా జరిగిందో నమోదు చేయండి;</span>
<span style="color:blue"> ● ప్రకృతి వైపరీత్యాల వల్ల గాయం అయితే, ఆ ప్రకృతి వైపరీత్యం రకాన్ని నమోదు చేయండి (పిడుగుపాటు, వరదలు, భూకంపం మొదలైనవి). </span>
<span style="color:blue"> మరణించిన వ్యక్తిలో గుర్తించిన అదనపు వివరాలు</span>
<span style="color:blue"> ● మరణించిన వ్యక్తికి పుట్టుకతో ఏవైనా లోపాలు ఉంటే, ఆ శరీర భాగం/భాగాలను మరియు అది ఎలా ఉందో వివరించండి, మరియు/లేదా మరణించిన వ్యక్తికి అస్పష్టమైన జననేంద్రియాలు/ఇంటర్‌సెక్స్ ఉంటే పేర్కొనండి. </span>
<span style="color:blue"> ● మీరు నమోదు చేసిన పుట్టుక బరువు కేవలం చెప్పినదై ఉండి (రికార్డులలో ధృవీకరించబడకపోతే), ఆ పుట్టుక బరువును సమాధానమిచ్చే వ్యక్తి చెప్పారని ఇక్కడ నమోదు చేయండి. </span>
<span style="color:blue"> ● మరణించిన వ్యక్తి ఆరోగ్యంగా ఉండి అకస్మాత్తుగా మరణిస్తే (సాధారణ ఆరోగ్యంతో ఉన్న 24 గంటల్లోనే ఊహించని విధంగా) మరియు మరణం గురించి ఏవైనా ఇతర వివరాలు ఉంటే, వాటిని నమోదు చేయండి (ఉదాహరణకు నిద్రలో జరిగింది). కొన్ని సందర్భాల్లో, సమాధానమిచ్చే వ్యక్తి అందించే ప్రధాన సమాచారం ఇదే కావచ్చు. </span>
<span style="color:blue"> ● మరణించిన వ్యక్తి ఇటీవల వైద్య పరీక్షల కోసం సందర్శన చేసి ఉంటే, రోగ నిర్ధారణ, ప్రయోగశాల (ల్యాబ్) పరీక్షలు మరియు చికిత్స మొదలైన వివరాలను ప్రశ్నావళిలోని ఓపెన్ కథనం విభాగంలో నమోదు చేయండి.</span>
<span style="color:blue"> ● మరణానికి ముందు వైద్య చికిత్స పొందిన మరణించిన వ్యక్తికి సంబంధించి, ఆరోగ్య సేవలు లేదా మరణ కారణం పై అందించిన వైద్యపరమైన అభిప్రాయాల గురించి ఏవైనా అదనపు సమాచారం ఉంటే, దానిని ఇక్కడ నమోదు చేయండి. </span>
<span style="color:blue"> ● మరణించిన వ్యక్తి ముక్కు ద్వారా చికిత్స లేదా ఆహారం తీసుకున్నట్లయితే లేదా తీసుకోవాల్సిన అవసరం వచ్చినట్లయితే, ట్యూబ్ ద్వారా ఎంత కాలం ఆహారం అందించారు మరియు మరణానికి ముందు ఆ ట్యూబ్ ఉందా అని అడిగి తెలుసుకుని, సంబంధిత సమాచారాన్ని ఇక్కడ నమోదు చేయండి. </span>
<span style="color:blue"> ● మరణించిన వ్యక్తి మెడపై ఏవైనా గడ్డలు ఉంటే, ఆ గడ్డకు గల వైద్యపరమైన కారణం గురించి ఏదైనా అభిప్రాయం ఉండి, అతను/ఆమె చికిత్స పొంది ఉంటే, సంబంధిత సమాచారాన్ని ఇక్కడ నమోదు చేయండి. </span>
<span style="color:blue"> ● మరణించిన వ్యక్తికి ఆపరేషన్ జరిగి ఉంటే, ఆ ఆపరేషన్‌కు గల వైద్య కారణం (ఉదాహరణకు క్యాన్సర్, కడుపు పుండు, గుండె జబ్బు మొదలైనవి) తెలుసా అని సమాధానమిచ్చే వ్యక్తిని అడిగి తెలుసుకోండి; సంబంధిత వివరాలను ఇక్కడ నమోదు చేయండి.</span>
<span style="color:blue"> తల్లి మరియు ప్రసవం సమాచారం</span>
<span style="color:blue"> ● మృతశిశు జననాలు మరియు నవజాత శిశువుల మరణాల కోసం, గర్భధారణ, పురిటి నొప్పులు మరియు ప్రసవం వివరాలను నమోదు చేయండి. </span>
<span style="color:blue"> ● ప్రసవం కోసం ఉమ్మనీరు పగిలి, ఆ నీరు అసాధారణంగా ఉన్నట్లయితే, ఆ వివరాలను ఇక్కడ నమోదు చేయండి. </span>
<span style="color:blue"> ● తల్లి మరణించి, మీకు ఏదైనా అదనపు సమాచారం తెలిస్తే, తల్లి మరణం గురించి మీకు తెలిసిన విషయాలను నమోదు చేయండి (ఉదాహరణకు ప్రసవానికి మరియు మరణానికి మధ్య సమయం, లక్షణాలు మొదలైనవి).</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue"> Ask respondents to describe the events leading to death. You should read thus: “Thank you for the information you have given. Now could you please tell me in your own words about the events that led to the death?” While they are answering, write down what is said in detail or record audio if the option exists. Be sure to record key details such as signs and symptoms, timing of seeking treatment/care, and any points needing further clarity. If using an electronic data capture system (for example ODK), enter these notes into the electronic system after the interview concludes. After the respondent completes the initial response, probe for additional information as needed:</span>
<span style="color:blue"> ● Recognition of symptoms (when did the first symptoms appear, what other symptoms did he/she have, when did the respondent/family members realize the condition was serious, who recognized the first and most severe symptoms);</span>
<span style="color:blue"> ● Timing (how much time elapsed from when first symptoms appeared until realizing the condition was serious); </span>
<span style="color:blue"> ● Actions taken inside and outside the home (how long after first symptom/symptoms and severe symptom/symptoms appeared was any action taken, what actions were taken, was any treatment provided, what treatment was given, who made the decision whether or not to go for care/medical treatment, what was the reason for this action, if care/treatment outside the home was not sought – why?)</span>
<span style="color:blue"> ● Transport (time taken to get a vehicle from when the decision was made to seek medical care outside the home, type of mode of transport used to reach first-level care and any referral (sending to another hospital), time spent in travel, whether any delays occurred before care was received). </span>
<span style="color:blue"> ● Behaviour of medical staff (advice given, treatment provided, how long it took to receive care after reaching health facilities, full referral (sending to another hospital) details, time referral was made, time taken for travel between hospitals, reasons for not going to referral or for delay, referral experience).</span>
<span style="color:blue"> In trying to identify suspected COVID-19 (COVID-19) deaths, the open narrative is very useful for capturing important details and information not present in the closed-questions section of the VA questionnaire. For guidance on questions useful for asking respondents for information related to COVID-19, refer to the PCVA guidance manual (this will be made available on the WHO VA standards webpage). The checklist below provides a list of additional items that can be included in the open narrative if learned during the interview. You may certainly also record other additional items even if not on this checklist. </span>
<span style="color:blue"> Checklist of additional items to record in the narrative open space</span>
<span style="color:blue"> ● If there is an official police or medico-legal opinion about the cause of death provided by local authorities (usually when accidents or injuries occur). Additional information about injuries: if family members report an injury occurred, record the details of that injury (type, how it happened, place it happened, and injured body parts);</span>
<span style="color:blue"> ● Even if you did not ask, if they say it was done to oneself (self-inflicted);</span>
<span style="color:blue"> ● If a transport accident other than a road accident, for example fatal injury due to train / boat / airplane; </span>
<span style="color:blue"> ● If due to falling from a height, record the injured body parts; </span>
<span style="color:blue"> ● If poisoning due to pesticides, kerosene, or other chemicals, record the type of poison;</span>
<span style="color:blue"> ● If due to drowning in water, record where it occurred – river / pond / sea / swimming pool etc.;</span>
<span style="color:blue"> ● If injury due to burns / fire accident, record all body parts affected by the burn and how that burn occurred;</span>
<span style="color:blue"> ● If injury due to natural disasters, record the type of natural disaster (lightning strike, floods, earthquake etc.). </span>
<span style="color:blue"> Additional details noted in the deceased person</span>
<span style="color:blue"> ● If the deceased had any birth defects, describe the body part/parts and how it looked, and/or mention if the deceased had ambiguous genitalia/intersex. </span>
<span style="color:blue"> ● If the birth weight you recorded is only reported (not verified in records), record here that the birth weight was stated by the respondent. </span>
<span style="color:blue"> ● If the deceased was healthy and died suddenly (unexpectedly within 24 hours of normal health) and there are any other details about the death, record them (for example happened during sleep). In some cases, this might be the main information the respondent provides. </span>
<span style="color:blue"> ● If the deceased had recently made a visit for medical check-ups/tests, record details such as diagnosis, laboratory (lab) tests, and treatment etc. in the open narrative section of the questionnaire.</span>
<span style="color:blue"> ● Regarding a deceased person who received medical treatment prior to death, if there is any additional information about health services or medical opinions provided on the cause of death, record it here. </span>
<span style="color:blue"> ● If the deceased received or needed to receive treatment or food through the nose, ask and find out how long feeding was provided through a tube and whether that tube was in place prior to death, and record the relevant information here. </span>
<span style="color:blue"> ● If the deceased had any lumps on the neck, if there was any opinion about the medical cause of that lump and he/she received treatment, record the relevant information here. </span>
<span style="color:blue"> ● If the deceased had an operation, ask the respondent whether the medical reason for that operation (for example cancer, stomach ulcer, heart disease etc.) is known; record the relevant details here.</span>
<span style="color:blue"> Mother and delivery information</span>
<span style="color:blue"> ● For stillbirths and neonatal deaths, record details of pregnancy, labour pains, and delivery. </span>
<span style="color:blue"> ● If the amniotic water broke for delivery and that fluid was abnormal, record those details here. </span>
<span style="color:blue"> ● If the mother died and you know any additional information, record what you know about the mother's death (for example time between delivery and death, symptoms etc.).</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue"> మరణానికి దారితీసిన సంఘటనలను వివరించమని సమాధానమిచ్చే వ్యక్తులను అడగండి. మీరు ఇలా చదవాలి: “మీరు ఇచ్చిన సమాచారానికి ధన్యవాదాలు. ఇప్పుడు దయచేసి మరణానికి దారితీసిన సంఘటనల గురించి మీ స్వంత మాటల్లో చెప్పగలరా?” వారు సమాధానం చెబుతున్నప్పుడు, చెప్పిన విషయాలను వివరంగా రాసుకోండి లేదా ఆప్షన్ ఉంటే ఆడియో రికార్డ్ చేయండి. సంకేతాలు మరియు లక్షణాలు, చికిత్స/సంరక్షణ కోసం వెళ్లిన సమయం, ఇంకా స్పష్టత అవసరమైన ఏవైనా అంశాలు వంటి కీలక వివరాలను తప్పకుండా నమోదు చేయండి. ఒకవేళ ఎలక్ట్రానిక్ డేటా క్యాప్చర్ సిస్టమ్ (ఉదాహరణకు ఓడీకే) ఉపయోగిస్తుంటే, ఇంటర్వ్యూ ముగిసిన తర్వాత ఈ నోట్స్‌ను ఎలక్ట్రానిక్ సిస్టమ్‌లో నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ప్రాథమిక సమాధానం పూర్తి చేసిన తర్వాత, అవసరమైన మేరకు అదనపు సమాచారం కోసం వివరాలు అడగండి:</span>
<span style="color:blue"> ● లక్షణాలను గుర్తించడం (మొదటి లక్షణాలు ఎప్పుడు కనిపించాయి, అతనికి/ఆమెకు వేరే ఏ లక్షణాలు ఉన్నాయి, పరిస్థితి తీవ్రంగా ఉందని సమాధానమిచ్చే వ్యక్తి/కుటుంబ సభ్యులు ఎప్పుడు గ్రహించారు, మొదటి మరియు అత్యంత తీవ్రమైన లక్షణాలను ఎవరు గుర్తించారు);</span>
<span style="color:blue"> ● సమయం (మొదటి లక్షణాలు కనిపించినప్పటి నుండి పరిస్థితి తీవ్రంగా ఉందని గ్రహించడానికి ఎంత సమయం పట్టింది); </span>
<span style="color:blue"> ● ఇంట్లో మరియు ఇంటి బయట తీసుకున్న చర్యలు (మొదటి లక్షణం/లక్షణాలు మరియు తీవ్రమైన లక్షణం/లక్షణాలు కనిపించిన ఎంత సమయానికి ఏదైనా చర్య తీసుకున్నారు, ఎలాంటి చర్యలు తీసుకున్నారు, ఏదైనా చికిత్స అందించారా, ఏం చికిత్స ఇచ్చారు, సంరక్షణ/వైద్యం కోసం వెళ్లాలా వద్దా అనే నిర్ణయం ఎవరు తీసుకున్నారు, ఈ చర్యకు గల కారణం ఏమిటి, ఇంటి బయట సంరక్షణ/వైద్యం కోరకపోతే – ఎందుకు?)</span>
<span style="color:blue"> ● రవాణా (ఇంటి బయట వైద్యం కోసం వెళ్లాలని నిర్ణయం తీసుకున్నప్పటి నుండి వాహనం దొరకడానికి పట్టిన సమయం, మొదటి స్థాయి వైద్యం మరియు ఏదైనా రెఫరల్ (మరో ఆసుపత్రికి పంపడం) కు చేరుకోవడానికి ఉపయోగించిన రవాణా సాధనం రకం, ప్రయాణంలో గడిపిన సమయం, వైద్యం అందేలోపు ఏవైనా ఆలస్యాలు జరిగాయా). </span>
<span style="color:blue"> ● వైద్య సిబ్బంది ప్రవర్తన (ఇచ్చిన సలహా, అందించిన చికిత్స, ఆరోగ్య కేంద్రాలకు చేరుకున్న తర్వాత సంరక్షణ అందడానికి ఎంత సమయం పట్టింది, పూర్తి రెఫరల్ (మరో ఆసుపత్రికి పంపడం) వివరాలు, రెఫరల్ చేసిన సమయం, ఆసుపత్రుల మధ్య ప్రయాణానికి పట్టిన సమయం, రెఫరల్ కు వెళ్లకపోవడానికి లేదా ఆలస్యం కావడానికి కారణాలు, రెఫరల్ అనుభవం).</span>
<span style="color:blue"> కోవిడ్-19 అనుమానిత మరణాలను గుర్తించే ప్రయత్నంలో, వెర్బల్ ఆటాప్సీ ప్రశ్నావళిలోని క్లోజ్డ్ ప్రశ్నల విభాగంలో లేని ముఖ్యమైన వివరాలు మరియు సమాచారాన్ని తెలుసుకోవడానికి ఓపెన్ కథనం చాలా ఉపయోగకరంగా ఉంటుంది. కోవిడ్-19 కు సంబంధించిన సమాచారం కోసం సమాధానమిచ్చే వ్యక్తులను అడగడానికి ఉపయోగపడే ప్రశ్నల మార్గదర్శకాల కొరకు, పీసీవీఏ (వైద్యులు సమీక్షించే వెర్బల్ ఆటాప్సీ) మార్గదర్శక మాన్యువల్‌ను చూడండి (ఇది డబ్ల్యూహెచ్ఓ వెర్బల్ ఆటాప్సీ ప్రమాణాల వెబ్‌పేజీలో అందుబాటులో ఉంచబడుతుంది). ఇంటర్వ్యూలో తెలిసినట్లయితే ఓపెన్ కథనంలో చేర్చదగిన అదనపు అంశాల జాబితాను క్రింది చెక్‌లిస్ట్ అందిస్తుంది. ఈ చెక్‌లిస్ట్‌లో లేకపోయినా ఇతర అదనపు అంశాలను కూడా మీరు నిస్సందేహంగా నమోదు చేయవచ్చు. </span>
<span style="color:blue"> కథనం ఓపెన్ స్పేస్‌లో నమోదు చేయవలసిన అదనపు అంశాల చెక్‌లిస్ట్</span>
<span style="color:blue"> ● స్థానిక అధికారులు అందించిన మరణ కారణం గురించి అధికారిక పోలీసు లేదా మెడికో-లీగల్ అభిప్రాయం ఉంటే (సాధారణంగా ప్రమాదాలు లేదా గాయాలు జరిగినప్పుడు), దానిని నమోదు చేయండి. గాయాల గురించి అదనపు సమాచారం: కుటుంబ సభ్యులు గాయం జరిగినట్లు చెబితే, ఆ గాయం వివరాలను నమోదు చేయండి (రకం, జరిగిన విధానం, జరిగిన ప్రదేశం మరియు గాయపడిన శరీర భాగాలు);</span>
<span style="color:blue"> ● మీరు అడగకపోయినా, అది తనకు తాను చేసుకున్నది (స్వయంగా కలిగించుకున్నది) అని చెబితే, దానిని నమోదు చేయండి;</span>
<span style="color:blue"> ● రోడ్డు ప్రమాదం కాకుండా ఇతర రవాణా ప్రమాదం అయితే, ఉదాహరణకు రైలు / పడవ / విమానం వల్ల ప్రాణాంతక గాయం అయితే, దానిని నమోదు చేయండి; </span>
<span style="color:blue"> ● పైనుండి పడిపోవడం వల్ల అయితే, గాయపడిన శరీర భాగాలను నమోదు చేయండి; </span>
<span style="color:blue"> ● క్రిమిసంహారక మందులు, కిరోసిన్ లేదా ఇతర రసాయనాల వల్ల విషబాధ అయితే, ఆ విషం రకాన్ని నమోదు చేయండి;</span>
<span style="color:blue"> ● నీటిలో మునిగిపోవడం వల్ల అయితే, అది ఎక్కడ జరిగిందో నమోదు చేయండి – నది / చెరువు / సముద్రం / స్విమ్మింగ్ పూల్ మొదలైనవి;</span>
<span style="color:blue"> ● కాలిన గాయాలు / అగ్ని ప్రమాదం వల్ల గాయం అయితే, కాలిన గాయం ప్రభావం పడిన అన్ని శరీర భాగాలను మరియు ఆ కాలిన గాయం ఎలా జరిగిందో నమోదు చేయండి;</span>
<span style="color:blue"> ● ప్రకృతి వైపరీత్యాల వల్ల గాయం అయితే, ఆ ప్రకృతి వైపరీత్యం రకాన్ని నమోదు చేయండి (పిడుగుపాటు, వరదలు, భూకంపం మొదలైనవి). </span>
<span style="color:blue"> మరణించిన వ్యక్తిలో గుర్తించిన అదనపు వివరాలు</span>
<span style="color:blue"> ● మరణించిన వ్యక్తికి పుట్టుకతో ఏవైనా లోపాలు ఉంటే, ఆ శరీర భాగం/భాగాలను మరియు అది ఎలా ఉందో వివరించండి, మరియు/లేదా మరణించిన వ్యక్తికి అస్పష్టమైన లింగం (పుట్టుకతో లింగ భేదాలు స్పష్టంగా లేనిది) ఉంటే పేర్కొనండి. </span>
<span style="color:blue"> ● మీరు నమోదు చేసిన పుట్టుక బరువు కేవలం చెప్పినదై ఉండి (రికార్డులలో ధృవీకరించబడకపోతే), ఆ పుట్టుక బరువును సమాధానమిచ్చే వ్యక్తి చెప్పారని ఇక్కడ నమోదు చేయండి. </span>
<span style="color:blue"> ● మరణించిన వ్యక్తి ఆరోగ్యంగా ఉండి అకస్మాత్తుగా మరణిస్తే (సాధారణ ఆరోగ్యంతో ఉన్న 24 గంటల్లోనే ఊహించని విధంగా) మరియు మరణం గురించి ఏవైనా ఇతర వివరాలు ఉంటే, వాటిని నమోదు చేయండి (ఉదాహరణకు నిద్రలో జరిగింది). కొన్ని సందర్భాల్లో, సమాధానమిచ్చే వ్యక్తి అందించే ప్రధాన సమాచారం ఇదే కావచ్చు. </span>
<span style="color:blue"> ● మరణించిన వ్యక్తి ఇటీవల వైద్య పరీక్షల కోసం సందర్శన చేసి ఉంటే, రోగ నిర్ధారణ, ప్రయోగశాల (ల్యాబ్) పరీక్షలు మరియు చికిత్స మొదలైన వివరాలను ప్రశ్నావళిలోని ఓపెన్ కథనం విభాగంలో నమోదు చేయండి.</span>
<span style="color:blue"> ● మరణానికి ముందు వైద్య చికిత్స పొందిన మరణించిన వ్యక్తికి సంబంధించి, ఆరోగ్య సేవలు లేదా మరణ కారణం పై అందించిన వైద్యపరమైన అభిప్రాయాల గురించి ఏవైనా అదనపు సమాచారం ఉంటే, దానిని ఇక్కడ నమోదు చేయండి. </span>
<span style="color:blue"> ● మరణించిన వ్యక్తి ముక్కు ద్వారా చికిత్స లేదా ఆహారం తీసుకున్నట్లయితే లేదా తీసుకోవాల్సిన అవసరం వచ్చినట్లయితే, ట్యూబ్ ద్వారా ఎంత కాలం ఆహారం అందించారు మరియు మరణానికి ముందు ఆ ట్యూబ్ ఉందా అని అడిగి తెలుసుకుని, సంబంధిత సమాచారాన్ని ఇక్కడ నమోదు చేయండి. </span>
<span style="color:blue"> ● మరణించిన వ్యక్తి మెడపై ఏవైనా గడ్డలు ఉంటే, ఆ గడ్డకు గల వైద్యపరమైన కారణం గురించి ఏదైనా అభిప్రాయం ఉండి, అతను/ఆమె చికిత్స పొంది ఉంటే, సంబంధిత సమాచారాన్ని ఇక్కడ నమోదు చేయండి. </span>
<span style="color:blue"> ● మరణించిన వ్యక్తికి ఆపరేషన్ జరిగి ఉంటే, ఆ ఆపరేషన్‌కు గల వైద్య కారణం (ఉదాహరణకు క్యాన్సర్, కడుపు పుండు, గుండె జబ్బు మొదలైనవి) తెలుసా అని సమాధానమిచ్చే వ్యక్తిని అడిగి తెలుసుకోండి; సంబంధిత వివరాలను ఇక్కడ నమోదు చేయండి.</span>
<span style="color:blue"> తల్లి మరియు ప్రసవం సమాచారం</span>
<span style="color:blue"> ● మృతశిశు జననాలు మరియు నవజాత శిశువుల మరణాల కోసం, గర్భధారణ, పురిటి నొప్పులు మరియు ప్రసవం వివరాలను నమోదు చేయండి. </span>
<span style="color:blue"> ● ప్రసవం కోసం ఉమ్మనీరు పగిలి, ఆ నీరు అసాధారణంగా ఉన్నట్లయితే, ఆ వివరాలను ఇక్కడ నమోదు చేయండి. </span>
<span style="color:blue"> ● తల్లి మరణించి, మీకు ఏదైనా అదనపు సమాచారం తెలిస్తే, తల్లి మరణం గురించి మీకు తెలిసిన విషయాలను నమోదు చేయండి (ఉదాహరణకు ప్రసవానికి మరియు మరణానికి మధ్య సమయం, లక్షణాలు మొదలైనవి).</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue"> Ask the people answering to explain the events that led to death. You should read like this: “Thank you for the information you gave. Now could you please tell in your own words about the events that led to the death?” While they are answering, write down the things told in detail or record audio if there is an option. Be sure to record key details such as signs and symptoms, time of going for treatment/care, and any points needing further clarity. If using an electronic data capture system (for example ODK), enter these notes into the electronic system after the interview is finished. After the person answering finishes the initial response, ask for details for additional information as needed:</span>
<span style="color:blue"> ● Recognizing symptoms (when the first symptoms appeared, what other symptoms he/she had, when the person answering/family members realized that the condition was severe, who recognized the first and most severe symptoms);</span>
<span style="color:blue"> ● Time (how much time it took from when the first symptoms appeared to realize that the condition was severe); </span>
<span style="color:blue"> ● Actions taken at home and outside the home (how long after the first symptom/symptoms and severe symptom/symptoms appeared was any action taken, what kind of actions were taken, was any treatment provided, what treatment was given, who made the decision whether or not to go for care/medical treatment, what was the reason for this action, if care/medical treatment was not sought outside the home – why?)</span>
<span style="color:blue"> ● Transport (time taken to find a vehicle from when the decision was made to go outside the home for medical treatment, type of means of transport used to reach first-level medical care and any referral (sending to another hospital), time spent in travel, did any delays occur before receiving medical care). </span>
<span style="color:blue"> ● Behavior of medical staff (advice given, treatment provided, how much time it took to receive care after reaching health centers, complete referral (sending to another hospital) details, time referral was made, time taken to travel between hospitals, reasons for not going to referral or for delay, referral experience).</span>
<span style="color:blue"> In an effort to identify suspected COVID-19 deaths, the open narrative is very useful to learn important details and information not present in the closed-questions section of the verbal autopsy questionnaire. For guidelines on questions useful for asking respondents for information related to COVID-19, see the PCVA (Physician-Certified/Reviewed Verbal Autopsy) guidance manual (this will be made available on the WHO Verbal Autopsy standards webpage). The checklist below provides a list of additional items that can be included in the open narrative if learned during the interview. You may certainly record other additional items as well even if they are not in this checklist. </span>
<span style="color:blue"> Checklist of additional items to be recorded in the narrative open space</span>
<span style="color:blue"> ● If there is an official police or medico-legal opinion about the cause of death provided by local authorities (usually when accidents or injuries occur), record it. Additional information about injuries: if family members say an injury occurred, record the details of that injury (type, manner in which it happened, place it happened, and injured body parts);</span>
<span style="color:blue"> ● Even if you did not ask, if they say it was done to oneself (self-inflicted), record it;</span>
<span style="color:blue"> ● If it is another transport accident other than a road accident, for example a fatal injury due to train / boat / airplane, record it; </span>
<span style="color:blue"> ● If due to falling from above, record the injured body parts; </span>
<span style="color:blue"> ● If poisoning due to pesticides/insecticides, kerosene, or other chemicals, record the type of poison;</span>
<span style="color:blue"> ● If due to drowning in water, record where it happened – river / pond/tank / sea / swimming pool etc.;</span>
<span style="color:blue"> ● If injury due to burns / fire accident, record all body parts affected by the burn injury and how that burn injury happened;</span>
<span style="color:blue"> ● If injury due to natural disasters, record the type of natural disaster (lightning strike, floods, earthquake etc.). </span>
<span style="color:blue"> Additional details identified in the deceased person</span>
<span style="color:blue"> ● If the deceased person had any birth defects, describe that body part/parts and how it was, and/or mention if the deceased person had ambiguous sex (where sex differences are not clear from birth). </span>
<span style="color:blue"> ● If the birth weight you recorded is only reported/spoken (not verified in records), record here that the person answering stated that birth weight. </span>
<span style="color:blue"> ● If the deceased person was healthy and died suddenly (unexpectedly within 24 hours of being in normal health) and there are any other details about the death, record them (for example happened in sleep). In some cases, this may be the main information provided by the person answering. </span>
<span style="color:blue"> ● If the deceased person recently made a visit for medical tests, record details such as diagnosis, laboratory (lab) tests, and treatment etc. in the open narrative section of the questionnaire.</span>
<span style="color:blue"> ● Regarding a deceased person who received medical treatment before death, if there is any additional information about health services or medical opinions provided on the cause of death, record it here. </span>
<span style="color:blue"> ● If the deceased person took or needed to take treatment or food through the nose, ask and find out how long food was provided through the tube and whether that tube was present before death, and record the relevant information here. </span>
<span style="color:blue"> ● If there were any lumps/masses on the neck of the deceased person, and if there was any opinion about the medical reason for that lump and he/she received treatment, record the relevant information here. </span>
<span style="color:blue"> ● If the deceased person had an operation, ask the person answering to find out whether the medical reason for that operation (for example cancer, stomach ulcer, heart disease etc.) is known; record the relevant details here.</span>
<span style="color:blue"> Mother and delivery information</span>
<span style="color:blue"> ● For stillbirths and neonatal deaths, record details of pregnancy, labor pains, and delivery. </span>
<span style="color:blue"> ● If amniotic fluid (waters) broke for delivery and that fluid/water was abnormal, record those details here. </span>
<span style="color:blue"> ● If the mother died and you know any additional information, record the things you know about the mother's death (for example time between delivery and death, symptoms etc.).</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ODK, COVID-19, VA, PCVA, WHO` inside Telugu-script string; localize/transliterate into Telugu script.; Round 2: add missing 'దానిని నమోదు చేయండి' action verbs on open-narrative checklist bullets 1-3. (BT note: Parenthetical '(COVID-19)' and Latin 'VA', 'PCVA', 'WHO VA' retained in target.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M269. `question / Id10104 / guidance_hint`
- **Item:** `question / Id10104 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Crying is a sign of breathing. If a baby cried at birth, it indicates that the baby was alive at birth. In some instances, the baby may not cry but still there may be a visible breathing effort, but this may be difficult to observe. Hence the reliance on the cry at birth, to signify breathing, and therefore life. There is a separate question on breathing later on in this section. This question only pertains to crying. This is an important filter question, as a negative response will point towards a stillbirth. Stillbirth refers to babies born with no signs of life at or after 28 weeks of gestation. Fetal death before 28 weeks is regarded as abortion or miscarriage. If "NO/DK/Ref", skip to Id10377. If "YES", proceed with the next question.</span>`
- **Previous Text:** `<span style="color:blue">ఏడవడం అనేది శ్వాస తీసుకుంటున్నదనడానికి సంకేతం. పుట్టుక సమయంలో బిడ్డ ఏడిస్తే, అది బిడ్డ బతికే పుట్టిందని సూచిస్తుంది. కొన్ని సందర్భాల్లో, బిడ్డ ఏడవకపోవచ్చు కానీ శ్వాస తీసుకోవడానికి ప్రయత్నిస్తున్నట్లు కనిపించవచ్చు, అయితే దీనిని గమనించడం కష్టం కావచ్చు. అందుకే శ్వాసను, తద్వారా ప్రాణాన్ని సూచించడానికి పుట్టుక సమయపు ఏడుపుపై ఆధారపడతారు. ఈ విభాగంలో శ్వాస గురించి తర్వాత ప్రత్యేక ప్రశ్న ఉంది. ఈ ప్రశ్న కేవలం ఏడుపుకు మాత్రమే సంబంధించింది. ఇది ఒక ముఖ్యమైన ఫిల్టర్ ప్రశ్న, ఎందుకంటే ప్రతికూల సమాధానం చనిపోయి పుట్టిన బిడ్డను సూచిస్తుంది. గర్భం దాల్చిన 28 వారాల వద్ద లేదా ఆ తర్వాత ఎటువంటి ప్రాణ సంకేతాలు లేకుండా జన్మించిన బిడ్డలను చనిపోయి పుట్టిన బిడ్డ అంటారు. 28 వారాల కంటే ముందు పిండం మరణిస్తే దానిని గర్భం తీయించడం (అబార్షన్) లేదా గర్భం పోవడం అంటారు. ఒకవేళ "NO/DK/Ref" అయితే, Id10377కి వెళ్లండి. "YES" అయితే, తర్వాతి ప్రశ్నతో కొనసాగించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Crying is a sign of breathing. If the baby cried at birth, it indicates the baby was born alive. In some cases, the baby might not cry but may appear to try to breathe, though this can be difficult to observe. That is why crying at birth is relied upon to indicate breathing, and thereby life. There is a separate question later in this section about breathing. This question relates solely to crying. This is an important filter question because a negative answer indicates a stillborn baby. Babies born at or after 28 weeks of pregnancy without any signs of life are called stillborn babies. If the fetus dies before 28 weeks, it is called termination of pregnancy (abortion) or pregnancy loss (miscarriage). If "NO/DK/Ref", go to Id10377. If "YES", continue with the next question.</span>`
- **Corrected Text:** `<span style="color:blue">ఏడవడం అనేది శ్వాస తీసుకుంటున్నదనడానికి సంకేతం. పుట్టుక సమయంలో బిడ్డ ఏడిస్తే, అది బిడ్డ బతికే పుట్టిందని సూచిస్తుంది. కొన్ని సందర్భాల్లో, బిడ్డ ఏడవకపోవచ్చు కానీ శ్వాస తీసుకోవడానికి ప్రయత్నిస్తున్నట్లు కనిపించవచ్చు, అయితే దీనిని గమనించడం కష్టం కావచ్చు. అందుకే శ్వాసను, తద్వారా ప్రాణాన్ని సూచించడానికి పుట్టుక సమయపు ఏడుపుపై ఆధారపడతారు. ఈ విభాగంలో శ్వాస గురించి తర్వాత ప్రత్యేక ప్రశ్న ఉంది. ఈ ప్రశ్న కేవలం ఏడుపుకు మాత్రమే సంబంధించింది. ఇది ఒక ముఖ్యమైన ఫిల్టర్ ప్రశ్న, ఎందుకంటే ప్రతికూల సమాధానం చనిపోయి పుట్టిన బిడ్డను సూచిస్తుంది. గర్భం దాల్చిన 28 వారాల వద్ద లేదా ఆ తర్వాత ఎటువంటి ప్రాణ సంకేతాలు లేకుండా జన్మించిన బిడ్డలను చనిపోయి పుట్టిన బిడ్డ అంటారు. 28 వారాల కంటే ముందు పిండం మరణిస్తే దానిని గర్భం తీయించడం (అబార్షన్) లేదా గర్భం పోవడం అంటారు. ఒకవేళ "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10377 కి వెళ్లండి. "అవును" అయితే, తర్వాతి ప్రశ్నతో కొనసాగించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Crying is a sign of breathing. If the baby cried at the time of birth, it indicates that the baby was born alive. In some cases, the baby might not cry but might appear to be trying to breathe, however this can be difficult to observe. That is why one relies on crying at birth to indicate breathing, and thereby life. There is a separate question about breathing later in this section. This question relates only to crying. This is an important filter question, because a negative answer indicates a stillborn baby. Babies born without any signs of life at or after 28 weeks of pregnancy are called stillborn babies. If the fetus dies before 28 weeks, it is called pregnancy termination (abortion) or pregnancy loss (miscarriage). If "No/Don't know/Refused to answer", go to Id10377. If "Yes", continue with the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `NO/DK/Ref, Id10377, YES` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English tokens '"NO/DK/Ref"' and '"YES"' left untranslated in skip instruction.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M270. `question / Id10105 / guidance_hint`
- **Item:** `question / Id10105 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The timing of the first cry is indicative of whether the baby’s health was affected by events during the pregnancy, labour or delivery. Probe carefully whether the baby cried immediately after birth, and if so, record the response as "YES". In some instances, there may have been some delay (from one to several minutes) between birth, and the first cry. In such a case, record the response as “NO”, and proceed with the next question. </span>`
- **Previous Text:** `<span style="color:blue">గర్భధారణ, పురిటి నొప్పులు లేదా ప్రసవం సమయంలో జరిగిన సంఘటనల వల్ల బిడ్డ ఆరోగ్యం దెబ్బతిన్నదా లేదా అనేది మొదటిసారి ఎప్పుడు ఏడ్చింది అనే సమయం సూచిస్తుంది. పుట్టుక జరిగిన వెంటనే బిడ్డ ఏడ్చిందా లేదా అని జాగ్రత్తగా అడిగి తెలుసుకోండి, ఒకవేళ ఏడిస్తే, సమాధానాన్ని "YES" అని నమోదు చేయండి. కొన్ని సందర్భాల్లో, పుట్టుకకు మరియు మొదటి ఏడుపుకు మధ్య కొంత ఆలస్యం (ఒకటి నుండి కొన్ని నిమిషాలు) జరిగి ఉండవచ్చు. అటువంటి సందర్భంలో, సమాధానాన్ని “NO” అని నమోదు చేసి, తర్వాతి ప్రశ్నతో కొనసాగించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The timing of when the baby first cried indicates whether the baby's health was impaired due to events occurring during pregnancy, labour pains, or delivery. Probe carefully whether the baby cried immediately after birth, and if it cried, record the answer as "YES". In some cases, there may have been some delay (from one to a few minutes) between birth and the first cry. In such a case, record the answer as “NO” and continue with the next question.</span>`
- **Corrected Text:** `<span style="color:blue">గర్భధారణ, పురిటి నొప్పులు లేదా ప్రసవం సమయంలో జరిగిన సంఘటనల వల్ల బిడ్డ ఆరోగ్యం దెబ్బతిన్నదా లేదా అనేది మొదటిసారి ఎప్పుడు ఏడ్చింది అనే సమయం సూచిస్తుంది. పుట్టుక జరిగిన వెంటనే బిడ్డ ఏడ్చిందా లేదా అని జాగ్రత్తగా అడిగి తెలుసుకోండి, ఒకవేళ ఏడిస్తే, సమాధానాన్ని "అవును" అని నమోదు చేయండి. కొన్ని సందర్భాల్లో, పుట్టుకకు మరియు మొదటి ఏడుపుకు మధ్య కొంత ఆలస్యం (ఒకటి నుండి కొన్ని నిమిషాలు) జరిగి ఉండవచ్చు. అటువంటి సందర్భంలో, సమాధానాన్ని “లేదు” అని నమోదు చేసి, తర్వాతి ప్రశ్నతో కొనసాగించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The timing of when the baby cried for the first time indicates whether or not the baby's health was harmed due to events during pregnancy, labour pains, or delivery. Carefully ask and find out whether or not the baby cried immediately after birth occurred; if it cried, enter the answer as "Yes". In some cases, some delay (from one to a few minutes) might have occurred between birth and the first cry. In such a case, enter the answer as “No” and continue with the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `YES, NO` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English tokens '"YES"' and '“NO”' left untranslated.)

### M271. `question / Id10106 / guidance_hint`
- **Item:** `question / Id10106 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is relevant for both potential responses to the previous question. If the answer to Id10105 was "YES", then this question aims to confirm the timing. If the baby cried immediately, record as “0” (zero) minutes. However, if the cry was delayed, then the time it took between birth and the first cry is a helpful indicator to assess whether the baby died from events that occurred during labour or delivery. Probe carefully to find out the time and record in minutes. A valid response is between 0–60 minutes. If the respondent can’t recall the exact time interval between the birth and the first cry, prompt and record according to what is medically relevant to capture: if baby cried approximately within 5 minutes (interviewer to enter 4 minutes); or if baby cried approximately after more than 5 minutes (interviewer to enter 6 minutes). For “don’t know”, enter “99”. For “refused to answer”, enter “88”. If the respondent states that the baby never cried, revert back to Id10104 and enter the correct response.</span>`
- **Previous Text:** `<span style="color:blue">మునుపటి ప్రశ్నకు వచ్చే రెండు రకాల సమాధానాలకూ ఈ ప్రశ్న వర్తిస్తుంది. Id10105 కి సమాధానం "YES" అయితే, సమయాన్ని నిర్ధారించడం ఈ ప్రశ్న యొక్క ముఖ్య ఉద్దేశం. బిడ్డ వెంటనే ఏడిస్తే, “0” (సున్నా) నిమిషాలుగా నమోదు చేయండి. అయితే, ఏడవడం ఆలస్యమైతే, పుట్టుకకు మరియు మొదటి ఏడుపుకు మధ్య పట్టిన సమయం, పురిటి నొప్పులు లేదా ప్రసవం సమయంలో జరిగిన సంఘటనల వల్ల బిడ్డ మరణించిందా అని అంచనా వేయడానికి సహాయపడే ఒక ముఖ్యమైన సూచిక. సమయాన్ని తెలుసుకోవడానికి జాగ్రత్తగా అడిగి నిమిషాల్లో నమోదు చేయండి. సరైన సమాధానం 0–60 నిమిషాల మధ్య ఉంటుంది. పుట్టుకకు మరియు మొదటి ఏడుపుకు మధ్య ఉన్న ఖచ్చితమైన సమయాన్ని సమాధానమిచ్చే వ్యక్తి గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా ముఖ్యమైన సమాచారాన్ని నమోదు చేయడానికి సూచించి ఇలా నమోదు చేయండి: బిడ్డ సుమారుగా 5 నిమిషాల లోపు ఏడ్చినట్లయితే (ఇంటర్వ్యూయర్ 4 నిమిషాలు నమోదు చేయాలి); లేదా బిడ్డ సుమారుగా 5 నిమిషాల కంటే ఎక్కువ సమయం తర్వాత ఏడ్చినట్లయితే (ఇంటర్వ్యూయర్ 6 నిమిషాలు నమోదు చేయాలి). “తెలియదు” అనుదానికి “99” నమోదు చేయండి. “సమాధానం ఇవ్వడానికి నిరాకరించారు” అనుదానికి “88” నమోదు చేయండి. బిడ్డ ఎప్పుడూ ఏడవలేదని సమాధానమిచ్చే వ్యక్తి చెబితే, తిరిగి Id10104 కి వెళ్లి సరైన సమాధానాన్ని నమోదు చేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question applies to both types of answers to the previous question. If the answer to Id10105 is "YES", the main purpose of this question is to confirm the timing. If the baby cried immediately, record as “0” (zero) minutes. However, if crying was delayed, the time taken between birth and the first cry is an important indicator helping assess whether the baby died due to events during labour pains or delivery. Probe carefully to find out the time and record in minutes. A valid answer is between 0–60 minutes. If the respondent cannot recall the exact time between birth and the first cry, prompt to capture medically important information and record as follows: if the baby cried within approximately 5 minutes (interviewer should enter 4 minutes); or if the baby cried after more than approximately 5 minutes (interviewer should enter 6 minutes). Enter “99” for “Don't know”. Enter “88” for “Refused to answer”. If the respondent says the baby never cried, go back to Id10104 and record the correct answer.</span>`
- **Corrected Text:** `<span style="color:blue">మునుపటి ప్రశ్నకు వచ్చే రెండు రకాల సమాధానాలకూ ఈ ప్రశ్న వర్తిస్తుంది. Id10105 కి సమాధానం "అవును" అయితే, సమయాన్ని నిర్ధారించడం ఈ ప్రశ్న యొక్క ముఖ్య ఉద్దేశం. బిడ్డ వెంటనే ఏడిస్తే, “0” (సున్నా) నిమిషాలుగా నమోదు చేయండి. అయితే, ఏడవడం ఆలస్యమైతే, పుట్టుకకు మరియు మొదటి ఏడుపుకు మధ్య పట్టిన సమయం, పురిటి నొప్పులు లేదా ప్రసవం సమయంలో జరిగిన సంఘటనల వల్ల బిడ్డ మరణించిందా అని అంచనా వేయడానికి సహాయపడే ఒక ముఖ్యమైన సూచిక. సమయాన్ని తెలుసుకోవడానికి జాగ్రత్తగా అడిగి నిమిషాల్లో నమోదు చేయండి. సరైన సమాధానం 0–60 నిమిషాల మధ్య ఉంటుంది. పుట్టుకకు మరియు మొదటి ఏడుపుకు మధ్య ఉన్న ఖచ్చితమైన సమయాన్ని సమాధానమిచ్చే వ్యక్తి గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా ముఖ్యమైన సమాచారాన్ని నమోదు చేయడానికి సూచించి ఇలా నమోదు చేయండి: బిడ్డ సుమారుగా 5 నిమిషాల లోపు ఏడ్చినట్లయితే (ఇంటర్వ్యూయర్ 4 నిమిషాలు నమోదు చేయాలి); లేదా బిడ్డ సుమారుగా 5 నిమిషాల కంటే ఎక్కువ సమయం తర్వాత ఏడ్చినట్లయితే (ఇంటర్వ్యూయర్ 6 నిమిషాలు నమోదు చేయాలి). “తెలియదు” అనుదానికి “99” నమోదు చేయండి. “సమాధానం చెప్పడానికి నిరాకరించారు” అనుదానికి “88” నమోదు చేయండి. బిడ్డ ఎప్పుడూ ఏడవలేదని సమాధానమిచ్చే వ్యక్తి చెబితే, తిరిగి Id10104 కి వెళ్లి సరైన సమాధానాన్ని నమోదు చేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question applies to both types of answers to the previous question. If the answer to Id10105 is "Yes", the main purpose of this question is to confirm the time. If the baby cried immediately, enter as “0” (zero) minutes. However, if crying was delayed, the time taken between birth and the first cry is an important indicator that helps assess whether the baby died due to events during labour pains or delivery. Ask carefully to find out the time and enter it in minutes. A valid answer is between 0–60 minutes. If the respondent cannot recall the exact time between birth and the first cry, prompt to capture medically important information and enter as follows: if the baby cried within approximately 5 minutes (interviewer should enter 4 minutes); or if the baby cried after more than approximately 5 minutes (interviewer should enter 6 minutes). Enter “99” for “Don't know”. Enter “88” for “Refused to answer”. If the respondent says the baby never cried, go back to Id10104 and enter the correct answer.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'సమాధానం ఇవ్వడానికి నిరాకరించారు'` instead of `'సమాధానం చెప్పడానికి నిరాకరించారు'`; retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `YES` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English token '"YES"' left untranslated.)

### M272. `question / Id10377 / guidance_hint`
- **Item:** `question / Id10377 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Reduced movements leading to complete absence of movement, particularly in the days to hours before the delivery, may be a sign that death occurred prior to delivery. At a minimum, it is a warning sign that there may be a problem with the health of the foetus. Mothers are usually aware of such changes, and can recall and report this sign. If the response is "NO/DK/Ref" skip to Id10109.</span>`
- **Previous Text:** `<span style="color:blue">కదలికలు తగ్గిపోయి పూర్తిగా ఆగిపోవడం, ముఖ్యంగా ప్రసవానికి కొన్ని రోజుల నుంచి కొన్ని గంటల ముందు జరగడం, ప్రసవానికి ముందే మరణం సంభవించిందనడానికి సంకేతం కావచ్చు. కనీసం, కడుపులోని బిడ్డ ఆరోగ్యానికి సమస్య ఉండవచ్చనే హెచ్చరిక సంకేతం. తల్లులకు సాధారణంగా ఇటువంటి మార్పులు తెలుస్తాయి, వారు ఈ సంకేతాన్ని గుర్తుచేసుకుని చెప్పగలరు. ఒకవేళ సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10109 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Movements decreasing and stopping completely, especially occurring a few days to a few hours before delivery, may be a sign that death occurred prior to delivery. At minimum, it is a warning sign that there may be a problem with the fetus's health in the womb. Mothers are usually aware of such changes and can remember and report this sign. If the answer is "No/Don't know/Refused to say", go to Id10109.</span>`
- **Corrected Text:** `<span style="color:blue">కదలికలు తగ్గిపోయి పూర్తిగా ఆగిపోవడం, ముఖ్యంగా ప్రసవానికి కొన్ని రోజుల నుంచి కొన్ని గంటల ముందు జరగడం, ప్రసవానికి ముందే మరణం సంభవించిందనడానికి సంకేతం కావచ్చు. కనీసం, కడుపులోని బిడ్డ ఆరోగ్యానికి సమస్య ఉండవచ్చనే హెచ్చరిక సంకేతం. తల్లులకు సాధారణంగా ఇటువంటి మార్పులు తెలుస్తాయి, వారు ఈ సంకేతాన్ని గుర్తుచేసుకుని చెప్పగలరు. ఒకవేళ సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10109 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Movements decreasing and stopping completely, especially occurring from a few days to a few hours before delivery, may be a sign that death occurred before delivery. At the very least, it is a warning sign that there may be a problem with the health of the baby in the womb. Mothers are usually aware of such changes and can recall and report this sign. If the answer is "No/Don't know/Refused to answer", go to Id10109.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M273. `question / Id10110 / guidance_hint`
- **Item:** `question / Id10110 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If the response to this question is "YES", it confirms that this was a live birth. As mentioned earlier, although the baby may not have cried at birth, the birth attendant or mother may have noticed a breathing effort. This question helps to understand if the infant was stillborn or alive at the time of birth. In some instances, there may be some hesitation or confusion on the part of the respondent, in the response to the previous question. This question helps also to confirm the presence of an effort at breathing, which may have been observed in the form of movement of the chest wall, or neck muscles or nostrils. These are subtle signs. A slight effort at breathing is a sign of life, and it distinguishes between live and stillbirth. If the answer is "NO", it is an important negative response, which could lead to the diagnosis of stillbirth. Hence, any negative, "DK/Ref" response should be clarified and confirmed. If "NO/DK/Ref" skip to Id10114.</span>`
- **Previous Text:** `<span style="color:blue">ఈ ప్రశ్నకు సమాధానం "అవును" అయితే, అది సజీవ పుట్టుక అని నిర్ధారిస్తుంది. ఇంతకుముందు చెప్పినట్లుగా, పుట్టుక సమయంలో బిడ్డ ఏడవకపోయినా, ప్రసవం చేసినవారు లేదా తల్లి శ్వాస తీసుకోవడానికి చేసిన ప్రయత్నాన్ని గమనించి ఉండవచ్చు. బిడ్డ పుట్టుక సమయంలో సజీవంగా ఉందా లేదా చనిపోయి పుట్టిన బిడ్డా అనేది అర్థం చేసుకోవడానికి ఈ ప్రశ్న సహాయపడుతుంది. కొన్ని సందర్భాల్లో, మునుపటి ప్రశ్నకు సమాధానం ఇచ్చేటప్పుడు సమాధానమిచ్చే వ్యక్తికి కొంత సంకోచం లేదా గందరగోళం ఉండవచ్చు. ఛాతీ కదలడం, లేదా మెడ కండరాలు లేదా ముక్కు రంధ్రాల కదలిక రూపంలో శ్వాస తీసుకోవడానికి చేసిన ప్రయత్నం జరిగిందో లేదో నిర్ధారించడానికి కూడా ఈ ప్రశ్న సహాయపడుతుంది. ఇవి సూక్ష్మమైన సంకేతాలు. శ్వాస కోసం చేసిన చిన్న ప్రయత్నమైనా సరే జీవించి ఉండటానికి సంకేతం, మరియు ఇది బతికి పుట్టడం లేదా చనిపోయి పుట్టిన బిడ్డ మధ్య తేడాను స్పష్టం చేస్తుంది. సమాధానం "కాదు/లేదు" అయితే, అది ఒక ముఖ్యమైన ప్రతికూల సమాధానం, ఇది చనిపోయి పుట్టిన బిడ్డ నిర్ధారణకు దారితీయవచ్చు. కాబట్టి, "కాదు/లేదు", "తెలియదు/నిరాకరణ" సమాధానాలను స్పష్టం చేసి నిర్ధారించుకోవాలి. ఒకవేళ "కాదు/తెలియదు/నిరాకరణ" అయితే Id10114 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If the answer to this question is "Yes", it confirms a live birth. As mentioned earlier, even if the baby did not cry at birth, the birth attendant or mother might have noticed an attempt to breathe. This question helps understand whether the baby was alive at birth or stillborn. In some cases, the respondent may have some hesitation or confusion while answering the previous question. This question also helps confirm whether an effort to breathe occurred in the form of chest movement, or movement of neck muscles or nostrils. These are subtle signs. Even a small effort to breathe is a sign of being alive, and clarifies the difference between live birth and stillbirth. If the answer is "No", it is an important negative answer, which can lead to confirmation of stillbirth. Therefore, "No" and "Don't know/Refused" answers must be clarified and confirmed. If "No/Don't know/Refused", go to Id10114.</span>`
- **Corrected Text:** `<span style="color:blue">ఈ ప్రశ్నకు సమాధానం "అవును" అయితే, అది సజీవ పుట్టుక అని నిర్ధారిస్తుంది. ఇంతకుముందు చెప్పినట్లుగా, పుట్టుక సమయంలో బిడ్డ ఏడవకపోయినా, ప్రసవం చేసినవారు లేదా తల్లి శ్వాస తీసుకోవడానికి చేసిన ప్రయత్నాన్ని గమనించి ఉండవచ్చు. బిడ్డ పుట్టుక సమయంలో సజీవంగా ఉందా లేదా చనిపోయి పుట్టిన బిడ్డా అనేది అర్థం చేసుకోవడానికి ఈ ప్రశ్న సహాయపడుతుంది. కొన్ని సందర్భాల్లో, మునుపటి ప్రశ్నకు సమాధానం ఇచ్చేటప్పుడు సమాధానమిచ్చే వ్యక్తికి కొంత సంకోచం లేదా గందరగోళం ఉండవచ్చు. ఛాతీ కదలడం, లేదా మెడ కండరాలు లేదా ముక్కు రంధ్రాల కదలిక రూపంలో శ్వాస తీసుకోవడానికి చేసిన ప్రయత్నం జరిగిందో లేదో నిర్ధారించడానికి కూడా ఈ ప్రశ్న సహాయపడుతుంది. ఇవి సూక్ష్మమైన సంకేతాలు. శ్వాస కోసం చేసిన చిన్న ప్రయత్నమైనా సరే జీవించి ఉండటానికి సంకేతం, మరియు ఇది బతికి పుట్టడం లేదా చనిపోయి పుట్టిన బిడ్డ మధ్య తేడాను స్పష్టం చేస్తుంది. సమాధానం "లేదు" అయితే, అది ఒక ముఖ్యమైన ప్రతికూల సమాధానం, ఇది చనిపోయి పుట్టిన బిడ్డ నిర్ధారణకు దారితీయవచ్చు. కాబట్టి, "లేదు", "తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" సమాధానాలను స్పష్టం చేసి నిర్ధారించుకోవాలి. ఒకవేళ "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే Id10114 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If the answer to this question is "Yes", it confirms that it was a live birth. As mentioned earlier, even if the baby did not cry at the time of birth, the person who conducted the delivery or the mother might have noticed an effort made to breathe. This question helps to understand whether the baby was alive at the time of birth or was a stillborn baby. In some cases, the respondent may have some hesitation or confusion while answering the previous question. This question also helps to confirm whether an effort to breathe took place in the form of chest movement, or movement of neck muscles or nostrils. These are subtle signs. Even a small effort for breath is a sign of being alive, and this clarifies the difference between a live birth or a stillborn baby. If the answer is "No", it is an important negative answer, which may lead to confirmation of a stillborn baby. Therefore, "No" and "Don't know/Refused to answer" answers must be clarified and confirmed. If "No/Don't know/Refused to answer", go to Id10114.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M274. `question / Id10111 / guidance_hint`
- **Item:** `question / Id10111 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question helps to confirm a positive response to the previous question. Probe carefully to get the true response in order to make this important distinction, and record “YES” if the baby breathed immediately after birth. On the other hand, if there was some delay in the onset of breathing, it is an important indicator regarding the potential cause of death. In which case, record the answer as “NO”, and proceed with the next question.</span>`
- **Previous Text:** `<span style="color:blue">మునుపటి ప్రశ్నకు వచ్చిన అనుకూల సమాధానాన్ని నిర్ధారించడానికి ఈ ప్రశ్న సహాయపడుతుంది. ఈ ముఖ్యమైన తేడాను గుర్తించడానికి సరైన సమాధానాన్ని రాబట్టేలా జాగ్రత్తగా వివరాలు అడిగి తెలుసుకోండి, మరియు పుట్టుక జరిగిన వెంటనే బిడ్డ శ్వాస తీసుకుంటే “అవును” అని నమోదు చేయండి. మరోవైపు, శ్వాస తీసుకోవడం ప్రారంభించడంలో కొంత ఆలస్యం జరిగి ఉంటే, అది మరణ కారణం అయ్యే అవకాశానికి ఒక ముఖ్యమైన సూచిక. అటువంటి సందర్భంలో, సమాధానాన్ని “కాదు/లేదు” అని నమోదు చేసి, తర్వాతి ప్రశ్నకు వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question helps confirm a positive answer received to the previous question. Probe carefully for details to elicit the right answer to identify this important distinction, and record “Yes” if the baby breathed immediately after birth. On the other hand, if there was some delay in starting to breathe, it is an important indicator of a potential cause of death. In such a case, record the answer as “No” and proceed to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">మునుపటి ప్రశ్నకు వచ్చిన అనుకూల సమాధానాన్ని నిర్ధారించడానికి ఈ ప్రశ్న సహాయపడుతుంది. ఈ ముఖ్యమైన తేడాను గుర్తించడానికి సరైన సమాధానాన్ని రాబట్టేలా జాగ్రత్తగా వివరాలు అడిగి తెలుసుకోండి, మరియు పుట్టుక జరిగిన వెంటనే బిడ్డ శ్వాస తీసుకుంటే “అవును” అని నమోదు చేయండి. మరోవైపు, శ్వాస తీసుకోవడం ప్రారంభించడంలో కొంత ఆలస్యం జరిగి ఉంటే, అది మరణ కారణం అయ్యే అవకాశానికి ఒక ముఖ్యమైన సూచిక. అటువంటి సందర్భంలో, సమాధానాన్ని “లేదు” అని నమోదు చేసి, తర్వాతి ప్రశ్నకు వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question helps confirm an affirmative answer to the previous question. Carefully probe for details to elicit the right answer to identify this important distinction, and enter “Yes” if the baby breathed immediately after birth took place. On the other hand, if there was some delay in starting to breathe, that is an important indicator of a possible cause of death. In such a case, enter the answer as “No” and go to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.

### M275. `question / Id10114 / guidance_hint`
- **Item:** `question / Id10114 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question serves to finally determine if the baby was born alive or dead. This question is to be asked only if the responses to Id10104; Id10109; and Id10110 are any combination of "NO/DK/Ref". A "YES" response to this question would indicate that the baby was born dead. In which case, the "YES" response would need to be followed up with questions Id10115 and Id10116; and subsequent instructions after Id10116.On the other hand, there may be a possibility that despite the nature of answers to previous questions, the respondent may say "NO", (i.e. the baby was not born dead), in this case, proceed to the next question i.e. Id10115.</span>`
- **Previous Text:** `<span style="color:blue">బిడ్డ సజీవంగా పుట్టిందా లేదా చనిపోయి పుట్టిందా అని తుది నిర్ధారణ చేయడానికి ఈ ప్రశ్న ఉపయోగపడుతుంది. Id10104, Id10109 మరియు Id10110 ప్రశ్నలకు సమాధానాలు "లేదు/తెలియదు/చెప్పడానికి నిరాకరించారు" లలో ఏదైనా కలయికగా ఉంటే మాత్రమే ఈ ప్రశ్నను అడగాలి. ఈ ప్రశ్నకు "అవును" అనే సమాధానం బిడ్డ చనిపోయి పుట్టిందని సూచిస్తుంది. అలాంటప్పుడు, "అవును" అనే సమాధానం తర్వాత Id10115 మరియు Id10116 ప్రశ్నలను, అలాగే Id10116 తర్వాత వచ్చే సూచనలను అనుసరించాలి. మరోవైపు, మునుపటి ప్రశ్నల సమాధానాల స్వభావం ఎలా ఉన్నప్పటికీ, సమాధానమిచ్చే వ్యక్తి "లేదు" అని చెప్పే అవకాశం ఉండవచ్చు (అంటే బిడ్డ చనిపోయి పుట్టలేదు), అటువంటి సందర్భంలో తర్వాతి ప్రశ్న అంటే Id10115 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is useful for making a final determination of whether the baby was born alive or stillborn. Ask this question only if the answers to questions Id10104, Id10109, and Id10110 are any combination of "No/Don't know/Refused to say". An answer of "Yes" to this question indicates the baby was stillborn. In that case, after the "Yes" answer, questions Id10115 and Id10116, as well as the instructions following Id10116, must be followed. On the other hand, regardless of the nature of answers to the previous questions, the respondent might possibly say "No" (meaning the baby was not stillborn), in which case proceed to the next question, i.e. Id10115.</span>`
- **Corrected Text:** `<span style="color:blue">బిడ్డ సజీవంగా పుట్టిందా లేదా చనిపోయి పుట్టిందా అని తుది నిర్ధారణ చేయడానికి ఈ ప్రశ్న ఉపయోగపడుతుంది. Id10104, Id10109 మరియు Id10110 ప్రశ్నలకు సమాధానాలు "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" లలో ఏదైనా కలయికగా ఉంటే మాత్రమే ఈ ప్రశ్నను అడగాలి. ఈ ప్రశ్నకు "అవును" అనే సమాధానం బిడ్డ చనిపోయి పుట్టిందని సూచిస్తుంది. అలాంటప్పుడు, "అవును" అనే సమాధానం తర్వాత Id10115 మరియు Id10116 ప్రశ్నలను, అలాగే Id10116 తర్వాత వచ్చే సూచనలను అనుసరించాలి. మరోవైపు, మునుపటి ప్రశ్నల సమాధానాల స్వభావం ఎలా ఉన్నప్పటికీ, సమాధానమిచ్చే వ్యక్తి "లేదు" అని చెప్పే అవకాశం ఉండవచ్చు (అంటే బిడ్డ చనిపోయి పుట్టలేదు), అటువంటి సందర్భంలో తర్వాతి ప్రశ్న అంటే Id10115 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is useful to make a final confirmation of whether the baby was born alive or born dead. This question must be asked only if the answers to questions Id10104, Id10109, and Id10110 are any combination of "No/Don't know/Refused to answer". An answer of "Yes" to this question indicates that the baby was born dead. In that case, after a "Yes" answer, questions Id10115 and Id10116, as well as the instructions following Id10116, must be followed. On the other hand, regardless of the nature of answers to the previous questions, there may be a possibility that the respondent says "No" (meaning the baby was not born dead), in which case go to the next question, i.e., Id10115.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M276. `question / Id10115 / guidance_hint`
- **Item:** `question / Id10115 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Birth injury means an injury that occurred during birth, such as a large bruise, swelling on the head, or broken bone which may lead to death of the child. After asking and recording the response to Id10115, apply the following instructions,  which are based on the response to Id10114. If the response to Id10114 was "YES" (i.e. stillborn child); then proceed to Id10116. If the response to Id10114 was "NO/DK/Ref" (i.e. live born); then proceed to Id10077</span>`
- **Previous Text:** `<span style="color:blue">పుట్టుక సమయపు గాయం అంటే పుట్టుక సమయంలో తగిలిన గాయం, అంటే పెద్ద కమిలిన గాయం, తలపై వాపు, లేదా ఎముక విరగడం వంటివి, ఇవి బిడ్డ మరణానికి దారితీయవచ్చు. Id10115 అడిగి సమాధానాన్ని నమోదు చేసిన తర్వాత, Id10114 కు వచ్చిన సమాధానం ఆధారంగా కింది సూచనలను పాటించండి. Id10114 కు సమాధానం "అవును" (అంటే చనిపోయి పుట్టిన బిడ్డ) అయితే, Id10116 కు వెళ్లండి. Id10114 కు సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" (అంటే సజీవంగా పుట్టిన బిడ్డ) అయితే, Id10077 కు వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Birth injury means an injury sustained at the time of birth, such as a large bruise, swelling on the head, or a broken bone, which can lead to the baby's death. After asking Id10115 and recording the answer, follow the instructions below based on the answer received for Id10114. If the answer to Id10114 is "Yes" (meaning stillborn baby), go to Id10116. If the answer to Id10114 is "No/Don't know/Refused to say" (meaning live-born baby), go to Id10077.</span>`
- **Corrected Text:** `<span style="color:blue">పుట్టుక సమయపు గాయం అంటే పుట్టుక సమయంలో తగిలిన గాయం, అంటే పెద్ద కమిలిన గాయం, తలపై వాపు, లేదా ఎముక విరగడం వంటివి, ఇవి బిడ్డ మరణానికి దారితీయవచ్చు. Id10115 అడిగి సమాధానాన్ని నమోదు చేసిన తర్వాత, Id10114 కు వచ్చిన సమాధానం ఆధారంగా కింది సూచనలను పాటించండి. Id10114 కు సమాధానం "అవును" (అంటే చనిపోయి పుట్టిన బిడ్డ) అయితే, Id10116 కు వెళ్లండి. Id10114 కు సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" (అంటే సజీవంగా పుట్టిన బిడ్డ) అయితే, Id10077 కు వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Birth injury means an injury sustained at the time of birth, such as a large bruise, swelling on the head, or a bone fracture, which could lead to the baby's death. After asking Id10115 and recording the answer, follow the instructions below based on the answer received for Id10114. If the answer to Id10114 is "Yes" (meaning stillborn baby), go to Id10116. If the answer to Id10114 is "No/Don't know/Refused to answer" (meaning live-born baby), go to Id10077.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M277. `question / Id10125 / guidance_hint`
- **Item:** `question / Id10125 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వ్యాధి గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Remind the respondent that we are asking about disease diagnosed by a doctor, health worker, or other health professionals during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M278. `question / Id10126 / guidance_hint`
- **Item:** `question / Id10126 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask if the deceased had ever been tested for HIV, and if so, whether the test was ever positive.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఎప్పుడైనా హెచ్ఐవి (HIV) పరీక్ష చేయించారా, ఒకవేళ చేయిస్తే, ఆ పరీక్ష ఎప్పుడైనా పాజిటివ్ అని వచ్చిందా అని అడగండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person ever had an HIV (HIV) test done, and if so, whether that test ever came back positive.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఎప్పుడైనా హెచ్‌ఐవి పరీక్ష చేయించారా, ఒకవేళ చేయిస్తే, ఆ పరీక్ష ఎప్పుడైనా పాజిటివ్ అని వచ్చిందా అని అడగండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether an HIV test was ever done for the deceased person, and if done, whether that test ever came back positive.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIV` inside Telugu-script string; localize/transliterate into Telugu script.

### M279. `question / Id10127 / guidance_hint`
- **Item:** `question / Id10127 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have AIDS, the final illness in HIV that leads to death. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి మరణానికి దారితీసే హెచ్ఐవి (HIV) చివరి దశ అయిన ఎయిడ్స్ (AIDS) ఉన్నట్లు ఎప్పుడైనా నిర్ధారణ అయిందా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with AIDS (AIDS), the final stage of HIV (HIV) that leads to death. Remind the respondent that we are only asking about details diagnosed by a doctor, health worker, or other health professionals during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి మరణానికి దారితీసే హెచ్‌ఐవి చివరి దశ అయిన ఎయిడ్స్ ఉన్నట్లు ఎప్పుడైనా నిర్ధారణ అయిందా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed as having AIDS, which is the final stage of HIV leading to death. Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier'). Also retains raw `'HIV'` / `'AIDS'`. Retains raw English/Latin token(s) `HIV, AIDS` inside Telugu-script string; localize/transliterate into Telugu script.

### M280. `question / Id10128 / guidance_hint`
- **Item:** `question / Id10128 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was done during the illness that led to death, and if “yes” whether the test was positive. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. If the response to this question is "YES", skip to Id10482.</span>`
- **Previous Text:** `<span style="color:blue">మరణానికి దారితీసిన అనారోగ్యం సమయంలో మలేరియా పరీక్ష (డిప్‌స్టిక్ లేదా రక్తం స్లైడ్ పరీక్ష) చేశారా, ఒకవేళ “అవును” అయితే ఆ పరీక్ష పాజిటివ్‌గా వచ్చిందా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. ఈ ప్రశ్నకు సమాధానం "అవును" అయితే, Id10482 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide test) was done during the illness leading to death, and if “Yes” whether that test came back positive. Remind the respondent that we are only asking about details diagnosed by a doctor, health worker, or other health professionals during the final illness. If the answer to this question is "Yes", go to Id10482.</span>`
- **Corrected Text:** `<span style="color:blue">మరణానికి దారితీసిన అనారోగ్యం సమయంలో మలేరియా పరీక్ష (డిప్‌స్టిక్ లేదా రక్తం స్లైడ్ పరీక్ష) చేశారా, ఒకవేళ “అవును” అయితే ఆ పరీక్ష పాజిటివ్‌గా వచ్చిందా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. ఈ ప్రశ్నకు సమాధానం "అవును" అయితే, Id10482 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide test) was done during the illness that led to death, and if “Yes”, whether that test came back positive. Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person. If the answer to this question is "Yes", go to Id10482.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M281. `question / Id10129 / guidance_hint`
- **Item:** `question / Id10129 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide) was done during the illness that led to death and if “yes” was it negative. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">మరణానికి దారితీసిన అనారోగ్యం సమయంలో మలేరియా పరీక్ష (డిప్‌స్టిక్ లేదా రక్తం స్లైడ్ పరీక్ష) చేశారా మరియు ఒకవేళ “అవును” అయితే అది నెగెటివ్‌గా వచ్చిందా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide test) was done during the illness leading to death and if “Yes” whether it came back negative. Remind the respondent that we are only asking about details diagnosed by a doctor, health worker, or other health professionals during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">మరణానికి దారితీసిన అనారోగ్యం సమయంలో మలేరియా పరీక్ష (డిప్‌స్టిక్ లేదా రక్తం స్లైడ్ పరీక్ష) చేశారా మరియు ఒకవేళ “అవును” అయితే అది నెగెటివ్‌గా వచ్చిందా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a malaria test (dipstick or blood slide test) was done during the illness that led to death and if “Yes”, whether it came back negative. Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M282. `question / Id10482 / guidance_hint`
- **Item:** `question / Id10482 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have COVID-19. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఎప్పుడైనా కోవిడ్-19 ఉన్నట్లు నిర్ధారణ అయిందో లేదో అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed with COVID-19. Remind the respondent that we are only asking about details diagnosed by a doctor, health worker, or other health professionals during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఎప్పుడైనా కోవిడ్-19 ఉన్నట్లు నిర్ధారణ అయిందో లేదో అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed as having COVID-19. Remind the respondent that we are asking about a diagnosis made for the deceased person by a doctor, health worker, or other health professional during the final illness or at any time earlier.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M283. `question / Id10483 / guidance_hint`
- **Item:** `question / Id10483 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a COVID-19 test (nasal/throat swab or dipstick; viral rapid tests or laboratory tests) was done during the illness that led to death. Note that rapid tests are performed or interpreted by a health professional at a health facility. Laboratory tests include RT-PCR and other types of nucleic acid amplification tests (NAATS). If the response to this question is "NO", skip to Id10130.</span>`
- **Previous Text:** `<span style="color:blue">మరణానికి దారితీసిన అనారోగ్యం సమయంలో కోవిడ్-19 (COVID-19) పరీక్ష (ముక్కు/గొంతు స్వాబ్ లేదా డిప్‌స్టిక్; వైరల్ రాపిడ్ పరీక్షలు లేదా ల్యాబొరేటరీ పరీక్షలు) చేయించారా అని అడగండి. ఆరోగ్య కేంద్రంలో ఆరోగ్య నిపుణుల ద్వారా రాపిడ్ పరీక్షలు నిర్వహించడం లేదా ఫలితాలు నిర్ధారించడం జరుగుతుందని గమనించండి. ల్యాబొరేటరీ పరీక్షలలో RT-PCR మరియు ఇతర రకాల న్యూక్లియిక్ యాసిడ్ యాంప్లిఫికేషన్ పరీక్షలు (NAATS) ఉంటాయి. ఈ ప్రశ్నకు సమాధానం "లేదు" అయితే, Id10130కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a COVID-19 (COVID-19) test (nose/throat swab or dipstick; viral rapid tests or laboratory tests) was performed during the illness leading to death. Note that rapid tests are conducted or results confirmed by health professionals at a health facility. Laboratory tests include RT-PCR and other types of nucleic acid amplification tests (NAATS). If the answer to this question is "No", go to Id10130.</span>`
- **Corrected Text:** `<span style="color:blue">మరణానికి దారితీసిన అనారోగ్యం సమయంలో కోవిడ్-19 పరీక్ష (ముక్కు/గొంతు స్వాబ్ లేదా డిప్‌స్టిక్; వైరల్ రాపిడ్ పరీక్షలు లేదా ల్యాబొరేటరీ పరీక్షలు) చేయించారా అని అడగండి. ఆరోగ్య కేంద్రంలో ఆరోగ్య నిపుణుల ద్వారా రాపిడ్ పరీక్షలు నిర్వహించడం లేదా ఫలితాలు నిర్ధారించడం జరుగుతుందని గమనించండి. ల్యాబొరేటరీ పరీక్షలలో ఆర్టీ-పీసీఆర్ మరియు ఇతర రకాల న్యూక్లియిక్ యాసిడ్ యాంప్లిఫికేషన్ పరీక్షలు (ఎన్ఏఏటీఎస్) ఉంటాయి. ఈ ప్రశ్నకు సమాధానం "లేదు" అయితే, Id10130 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a COVID-19 test (nasal/throat swab or dipstick; viral rapid tests or laboratory tests) was done during the illness that led to death. Note that rapid tests are conducted or their results confirmed by health professionals at a health facility. Laboratory tests include RT-PCR and other types of nucleic acid amplification tests (NAATs). If the answer to this question is "No", go to Id10130.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `COVID-19, RT-PCR, NAATS, Id10130` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical '(COVID-19)' retained.)

### M284. `question / Id10484 / guidance_hint`
- **Item:** `question / Id10484 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">If the deceased had been tested for COVID-19, probe gently about what was the result. In case someone had been tested more than once during the period of final illness, find out whether the LAST test was “positive”, “negative” or “unclear”.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి కోవిడ్-19 (COVID-19) పరీక్ష చేసినట్లయితే, ఫలితం ఏమి వచ్చిందో మర్యాదగా అడిగి తెలుసుకోండి. చివరి అనారోగ్యం సమయంలో ఒకరి కంటే ఎక్కువ సార్లు పరీక్ష చేసి ఉంటే, చివరి పరీక్ష “పాజిటివ్”, “నెగెటివ్” లేదా “స్పష్టంగా రాలేదా” అనేది తెలుసుకోండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If a COVID-19 (COVID-19) test was done on the deceased person, politely ask and find out what the result was. If tested more than once during the final illness, find out whether the last test was “Positive”, “Negative”, or “Not clear / inconclusive”.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి కోవిడ్-19 పరీక్ష చేసినట్లయితే, ఫలితం ఏమి వచ్చిందో మర్యాదగా అడిగి తెలుసుకోండి. చివరి అనారోగ్యం సమయంలో ఒకటి కంటే ఎక్కువ సార్లు పరీక్ష చేసి ఉంటే, చివరి పరీక్ష “పాజిటివ్”, “నెగెటివ్” లేదా “స్పష్టంగా రాలేదా” అనేది తెలుసుకోండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If a COVID-19 test was done for the deceased person, politely ask and find out what the result was. If tested more than once during the final illness, find out whether the last test was “Positive”, “Negative”, or “Unclear/Inconclusive”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Word typo inverting `'more than once'` + raw Latin: `'ఒకరి కంటే ఎక్కువ సార్లు'` literally says 'more than one PERSON times' instead of `'ఒకటి కంటే ఎక్కువ సార్లు'` ('more than once'); also retains `'(COVID-19)'`. Retains raw English/Latin token(s) `COVID-19` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical '(COVID-19)' retained; typo 'ఒకరి కంటే ఎక్కువ సార్లు' ('more than one person times' instead of 'ఒకటి కంటే ఎక్కువ సార్లు' = 'more than once').) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M285. `question / Id10130 / guidance_hint`
- **Item:** `question / Id10130 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a diagnosis of dengue was done during the illness that led to death. There may be a local term for dengue fever. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to ask about dengue fever. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">మరణానికి దారితీసిన అనారోగ్యం సమయంలో డెంగ్యూ వ్యాధి నిర్ధారణ జరిగిందా అని అడగండి. డెంగ్యూ జ్వరం కోసం స్థానిక పదం ఉండవచ్చు. ఏదైనా ఉంటే, అనువదించిన ప్రశ్నావళిలో అది పేర్కొనబడిందని నిర్ధారించుకోండి మరియు డెంగ్యూ జ్వరం గురించి అడగడానికి ఆ పదాన్ని ఉపయోగించండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a diagnosis of dengue disease occurred during the illness leading to death. There may be a local term for dengue fever. If there is any, make sure it is mentioned in the translated questionnaire and use that term to ask about dengue fever. Remind the respondent that we are only asking about details diagnosed by a doctor, health worker, or other health professionals during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">మరణానికి దారితీసిన అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డెంగ్యూ వ్యాధి నిర్ధారణ జరిగిందా అని అడగండి. డెంగ్యూ జ్వరం కోసం స్థానిక పదం ఉండవచ్చు. ఏదైనా ఉంటే, అనువదించిన ప్రశ్నావళిలో అది పేర్కొనబడిందని నిర్ధారించుకోండి మరియు డెంగ్యూ జ్వరం గురించి అడగడానికి ఆ పదాన్ని ఉపయోగించండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a diagnosis of dengue disease occurred during the illness that led to death or at any time before that. There may be a local term for dengue fever. If there is any, ensure that it is mentioned in the translated questionnaire and use that term to ask about dengue fever. Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier'). Sentence 1 also restricts check to `'మరణానికి దారితీసిన అనారోగ్యం సమయంలో'` instead of lifetime `'ఎప్పుడైనా'` ('ever').

### M286. `question / Id10131 / guidance_hint`
- **Item:** `question / Id10131 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether a diagnosis of measles was done during the illness that led to death. There may be a local term for measles. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to ask about measles. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">మరణానికి దారితీసిన అనారోగ్యం సమయంలో తట్టు ఉన్నట్లు నిర్ధారణ జరిగిందో లేదో అడగండి. తట్టుకి స్థానిక పదం ఉండవచ్చు. ఒకవేళ ఉంటే, అనువదించిన ప్రశ్నావళిలో అది పేర్కొనబడిందని నిర్ధారించుకోండి మరియు తట్టు గురించి అడగడానికి ఆ పదాన్ని ఉపయోగించండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether measles was diagnosed during the illness leading to death. There may be a local term for measles. If there is, make sure it is mentioned in the translated questionnaire and use that term to ask about measles. Remind the respondent that we are asking only about details diagnosed by a doctor, health worker, or other health professionals during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">మరణానికి దారితీసిన అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా తట్టు ఉన్నట్లు నిర్ధారణ జరిగిందో లేదో అడగండి. తట్టుకి స్థానిక పదం ఉండవచ్చు. ఒకవేళ ఉంటే, అనువదించిన ప్రశ్నావళిలో అది పేర్కొనబడిందని నిర్ధారించుకోండి మరియు తట్టు గురించి అడగడానికి ఆ పదాన్ని ఉపయోగించండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether or not a diagnosis of having measles occurred during the illness that led to death or at any time before that. There may be a local term for measles. If there is, ensure that it is mentioned in the translated questionnaire and use that term to ask about measles. Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier'). Sentence 1 also restricts check to `'మరణానికి దారితీసిన అనారోగ్యం సమయంలో'` instead of lifetime `'ఎప్పుడైనా'` ('ever').

### M287. `question / Id10132 / guidance_hint`
- **Item:** `question / Id10132 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have high blood pressure by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for hypertension. If there is one, ensure that it is mentioned in the translated questionnaire, and use that term to probe.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి అధిక రక్తపోటు (బీపీ) ఉన్నట్లు డాక్టర్ లేదా మరే ఇతర ఆరోగ్య కార్యకర్త ఎప్పుడైనా నిర్ధారించారా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. అధిక రక్తపోటు (బీపీ)కి స్థానిక పదం ఉండవచ్చు. ఒకవేళ ఉంటే, అనువదించిన ప్రశ్నావళిలో అది పేర్కొనబడిందని నిర్ధారించుకోండి మరియు వివరాలు తెలుసుకోవడానికి ఆ పదాన్ని ఉపయోగించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a doctor or any other health worker ever diagnosed the deceased person with high blood pressure (BP). Remind the respondent that we are asking only about details diagnosed by a doctor, health worker, or other health professionals during the final illness. There may be a local term for high blood pressure (BP). If there is, make sure it is mentioned in the translated questionnaire and use that term to find out details.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి అధిక రక్తపోటు (బీపీ) ఉన్నట్లు డాక్టర్ లేదా మరే ఇతర ఆరోగ్య కార్యకర్త ఎప్పుడైనా నిర్ధారించారా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. అధిక రక్తపోటు (బీపీ)కి స్థానిక పదం ఉండవచ్చు. ఒకవేళ ఉంటే, అనువదించిన ప్రశ్నావళిలో అది పేర్కొనబడిందని నిర్ధారించుకోండి మరియు వివరాలు తెలుసుకోవడానికి ఆ పదాన్ని ఉపయోగించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a doctor or any other health worker ever diagnosed the deceased person as having high blood pressure (BP). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person. There may be a local term for high blood pressure (BP). If there is, ensure that it is mentioned in the translated questionnaire and use that term to find out details.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M288. `question / Id10133 / guidance_hint`
- **Item:** `question / Id10133 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have heart disease by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి గుండె జబ్బు ఉన్నట్లు డాక్టర్ లేదా మరే ఇతర ఆరోగ్య కార్యకర్త ఎప్పుడైనా నిర్ధారించారా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a doctor or any other health worker ever diagnosed the deceased person with heart disease. Remind the respondent that we are asking only about details diagnosed by a doctor, health worker, or other health professionals during the final illness.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి గుండె జబ్బు ఉన్నట్లు డాక్టర్ లేదా మరే ఇతర ఆరోగ్య కార్యకర్త ఎప్పుడైనా నిర్ధారించారా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a doctor or any other health worker ever diagnosed the deceased person as having heart disease. Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M289. `question / Id10134 / guidance_hint`
- **Item:** `question / Id10134 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have diabetes by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for diabetes. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఒక డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ద్వారా మధుమేహం (షుగర్) ఉన్నట్లు నిర్ధారించబడిందా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వ్యాధి వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. మధుమేహం (షుగర్) కి స్థానిక పదం ఏదైనా ఉండవచ్చు. ఒకవేళ ఉంటే, అది అనువదించబడిన ప్రశ్నావళిలో ఉండేలా చూసుకోండి మరియు ఆ స్థానిక పదాన్ని ఉపయోగించి వివరాలు అడగండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether diabetes (sugar) was diagnosed in the deceased person by a doctor or other health worker. Remind the respondent that we are asking only about disease details diagnosed by a doctor, health worker, or other health professionals during the final illness. There may be some local term for diabetes (sugar). If there is, ensure it is in the translated questionnaire and ask for details using that local term.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఒక డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ద్వారా మధుమేహం (షుగర్) ఉన్నట్లు నిర్ధారించబడిందా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. మధుమేహం (షుగర్) కి స్థానిక పదం ఏదైనా ఉండవచ్చు. ఒకవేళ ఉంటే, అది అనువదించబడిన ప్రశ్నావళిలో ఉండేలా చూసుకోండి మరియు ఆ స్థానిక పదాన్ని ఉపయోగించి వివరాలు అడగండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was diagnosed by a doctor or other health worker as having diabetes (sugar). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person. There may be any local term for diabetes (sugar). If there is, ensure it is in the translated questionnaire and ask for details using that local term.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M290. `question / Id10135 / guidance_hint`
- **Item:** `question / Id10135 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have asthma by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for asthma. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe. You may have to demonstrate how a patient with asthma will struggle to breath.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఒక డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ద్వారా ఉబ్బసం (ఆస్తమా) ఉన్నట్లు నిర్ధారించబడిందా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వ్యాధి వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. ఆస్తమాకి స్థానిక పదం ఏదైనా ఉండవచ్చు. ఒకవేళ ఉంటే, అది అనువదించబడిన ప్రశ్నావళిలో ఉండేలా చూసుకోండి మరియు ఆ స్థానిక పదాన్ని ఉపయోగించి వివరాలు అడగండి. ఆస్తమా ఉన్న రోగి శ్వాస తీసుకోవడానికి ఎలా ఇబ్బంది పడతారో మీరు చేసి చూపించాల్సి రావచ్చు.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether asthma (wheezing/asthma) was diagnosed in the deceased person by a doctor or other health worker. Remind the respondent that we are asking only about disease details diagnosed by a doctor, health worker, or other health professionals during the final illness. There may be some local term for asthma. If there is, ensure it is in the translated questionnaire and ask for details using that local term. You may have to demonstrate how a patient with asthma struggles to breathe.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఒక డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ద్వారా ఉబ్బసం (ఆస్తమా) ఉన్నట్లు నిర్ధారించబడిందా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. ఆస్తమాకి స్థానిక పదం ఏదైనా ఉండవచ్చు. ఒకవేళ ఉంటే, అది అనువదించబడిన ప్రశ్నావళిలో ఉండేలా చూసుకోండి మరియు ఆ స్థానిక పదాన్ని ఉపయోగించి వివరాలు అడగండి. ఆస్తమా ఉన్న రోగి శ్వాస తీసుకోవడానికి ఎలా ఇబ్బంది పడతారో మీరు చేసి చూపించాల్సి రావచ్చు.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was diagnosed by a doctor or other health worker as having asthma (asthma). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person. There may be any local term for asthma. If there is, ensure it is in the translated questionnaire and ask for details using that local term. You may have to demonstrate how a patient with asthma struggles to breathe.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M291. `question / Id10136 / guidance_hint`
- **Item:** `question / Id10136 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have epilepsy by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for epilepsy. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe. You may have to demonstrate an episode of epilepsy.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఒక డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ద్వారా మూర్ఛ వ్యాధి (ఫిట్స్) ఉన్నట్లు నిర్ధారించబడిందా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వ్యాధి వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. మూర్ఛ వ్యాధికి స్థానిక పదం ఏదైనా ఉండవచ్చు. ఒకవేళ ఉంటే, అది అనువదించబడిన ప్రశ్నావళిలో ఉండేలా చూసుకోండి మరియు ఆ స్థానిక పదాన్ని ఉపయోగించి వివరాలు అడగండి. మూర్ఛ ఎలా వస్తుందో మీరు చేసి చూపించాల్సి రావచ్చు.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether epilepsy (fits) was diagnosed in the deceased person by a doctor or other health worker. Remind the respondent that we are asking only about disease details diagnosed by a doctor, health worker, or other health professionals during the final illness. There may be some local term for epilepsy. If there is, ensure it is in the translated questionnaire and ask for details using that local term. You may have to demonstrate how a seizure/epilepsy episode occurs.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఒక డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ద్వారా మూర్ఛ వ్యాధి (ఫిట్స్) ఉన్నట్లు నిర్ధారించబడిందా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. మూర్ఛ వ్యాధికి స్థానిక పదం ఏదైనా ఉండవచ్చు. ఒకవేళ ఉంటే, అది అనువదించబడిన ప్రశ్నావళిలో ఉండేలా చూసుకోండి మరియు ఆ స్థానిక పదాన్ని ఉపయోగించి వివరాలు అడగండి. మూర్ఛ ఎలా వస్తుందో మీరు చేసి చూపించాల్సి రావచ్చు.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was diagnosed by a doctor or other health worker as having epilepsy (fits). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person. There may be any local term for epilepsy. If there is, ensure it is in the translated questionnaire and ask for details using that local term. You may have to demonstrate how a seizure/epilepsy episode occurs.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M292. `question / Id10137 / guidance_hint`
- **Item:** `question / Id10137 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have cancer by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for cancer. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఎప్పుడైనా ఒక డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ద్వారా క్యాన్సర్ ఉన్నట్లు నిర్ధారించబడిందా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వ్యాధి వివరాల గురించి మాత్రమే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. క్యాన్సర్ కి స్థానిక పదం ఏదైనా ఉండవచ్చు. ఒకవేళ ఉంటే, అది అనువదించబడిన ప్రశ్నావళిలో ఉండేలా చూసుకోండి మరియు ఆ స్థానిక పదాన్ని ఉపయోగించి వివరాలు అడగండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether cancer was ever diagnosed in the deceased person by a doctor or other health worker. Remind the respondent that we are asking only about disease details diagnosed by a doctor, health worker, or other health professionals during the final illness. There may be some local term for cancer. If there is, ensure it is in the translated questionnaire and ask for details using that local term.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఎప్పుడైనా ఒక డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ద్వారా క్యాన్సర్ ఉన్నట్లు నిర్ధారించబడిందా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. క్యాన్సర్ కి స్థానిక పదం ఏదైనా ఉండవచ్చు. ఒకవేళ ఉంటే, అది అనువదించబడిన ప్రశ్నావళిలో ఉండేలా చూసుకోండి మరియు ఆ స్థానిక పదాన్ని ఉపయోగించి వివరాలు అడగండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was ever diagnosed by a doctor or other health worker as having cancer. Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person. There may be any local term for cancer. If there is, ensure it is in the translated questionnaire and ask for details using that local term.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M293. `question / Id10138 / guidance_hint`
- **Item:** `question / Id10138 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have COPD by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. Persons with COPD have frequent spells of breathlessness along with bouts of cough and sputum, often requiring medical attention for relief and treatment.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ఎవరైనా COPD (ఊపిరితిత్తుల దీర్ఘకాలిక సమస్య) ఉన్నట్లు నిర్ధారించారా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తు చేయండి. COPD ఉన్న వ్యక్తులకు దగ్గు మరియు కఫంతో పాటు తరచుగా శ్వాస తీసుకోవడంలో ఇబ్బంది ఉంటుంది, ఉపశమనం మరియు చికిత్స కోసం వీరికి తరచుగా వైద్య సహాయం అవసరమవుతుంది.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether any doctor or other health worker diagnosed the deceased person with COPD (chronic lung problem). Remind the respondent that we are only asking about details diagnosed by a doctor, health worker, or other health professionals during the final illness. People with COPD often have difficulty breathing along with cough and phlegm, and often require medical assistance for relief and treatment.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ఎవరైనా దీర్ఘకాలిక అడ్డంకి శ్వాసకోశ జబ్బు (సీఓపీడీ — ఊపిరితిత్తుల దీర్ఘకాలిక సమస్య) ఉన్నట్లు నిర్ధారించారా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. దీర్ఘకాలిక శ్వాసకోశ జబ్బు (సీఓపీడీ) ఉన్న వ్యక్తులకు దగ్గు మరియు కఫంతో పాటు తరచుగా శ్వాస తీసుకోవడంలో ఇబ్బంది ఉంటుంది, ఉపశమనం మరియు చికిత్స కోసం వీరికి తరచుగా వైద్య సహాయం అవసరమవుతుంది.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether any doctor or other health worker diagnosed the deceased person as having chronic obstructive respiratory disease (COPD — chronic problem of the lungs). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person. People with chronic respiratory disease (COPD) frequently have difficulty breathing along with cough and phlegm, and often require medical help for relief and treatment.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier'). Also retains raw `'COPD'`. Retains raw English/Latin token(s) `COPD` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Latin acronym 'COPD' used twice (first time glossed in parentheses as 'ఊపిరితిత్తుల దీర్ఘకాలిక సమస్య').) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M294. `question / Id10139 / guidance_hint`
- **Item:** `question / Id10139 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have dementia by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for dementia. This is a condition where the person becomes more forgetful usually this happens for old people. If there is a local term, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి డిమెన్షియా (మతిమరుపు సమస్య) ఉన్నట్లు డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ఎప్పుడైనా నిర్ధారించారా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తు చేయండి. మీరు డిమెన్షియాకు స్థానిక పదాన్ని తెలుసుకోవాల్సి రావచ్చు. ఇది వ్యక్తి ఎక్కువగా మతిమరుపునకు గురయ్యే పరిస్థితి, సాధారణంగా ఇది వృద్ధులలో జరుగుతుంది. ఏదైనా స్థానిక పదం ఉంటే, అది అనువదించిన ప్రశ్నాపత్రంలో పేర్కొనబడిందని నిర్ధారించుకోండి మరియు వివరాలు అడగడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a doctor or other health worker ever diagnosed the deceased person with dementia (forgetfulness problem). Remind the respondent that we are only asking about details diagnosed by a doctor, health worker, or other health professionals during the final illness. You may need to know the local term for dementia. This is a condition in which a person experiences severe forgetfulness, and it usually occurs in elderly people. If there is any local term, make sure it is mentioned in the translated questionnaire and use that local term to ask for details.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి డిమెన్షియా (మతిమరుపు సమస్య) ఉన్నట్లు డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ఎప్పుడైనా నిర్ధారించారా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. మీరు డిమెన్షియాకు స్థానిక పదాన్ని తెలుసుకోవాల్సి రావచ్చు. ఇది వ్యక్తి ఎక్కువగా మతిమరుపునకు గురయ్యే పరిస్థితి, సాధారణంగా ఇది వృద్ధులలో జరుగుతుంది. ఏదైనా స్థానిక పదం ఉంటే, అది అనువదించిన ప్రశ్నాపత్రంలో పేర్కొనబడిందని నిర్ధారించుకోండి మరియు వివరాలు అడగడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a doctor or other health worker ever diagnosed the deceased person as having dementia (forgetfulness/memory-loss problem). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional during the final illness or at any time before that for the deceased person. You may need to know the local term for dementia. This is a condition where a person experiences excessive forgetfulness, and it usually occurs in elderly people. If there is any local term, ensure that it is mentioned in the translated questionnaire and use that local term to ask for details.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M295. `question / Id10140 / guidance_hint`
- **Item:** `question / Id10140 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have depression by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. You may need to find out the local term for depression. This is a condition where the person becomes more withdrawn from the family and community, isolated, less communicative and unhappy. If there is a local term for depression, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి డిప్రెషన్ (తీవ్ర మానసిక కుంగుబాటు) ఉన్నట్లు డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ఎప్పుడైనా నిర్ధారించారా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తు చేయండి. మీరు డిప్రెషన్‌కు స్థానిక పదాన్ని తెలుసుకోవాల్సి రావచ్చు. ఇది వ్యక్తి కుటుంబం మరియు సమాజం నుండి దూరంగా ఉండటం, ఒంటరిగా ఉండటం, తక్కువగా మాట్లాడటం మరియు అసంతృప్తిగా లేదా దిగులుగా ఉండే పరిస్థితి. డిప్రెషన్‌కు ఏదైనా స్థానిక పదం ఉంటే, అది అనువదించిన ప్రశ్నాపత్రంలో పేర్కొనబడిందని నిర్ధారించుకోండి మరియు వివరాలు అడగడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a doctor or other health worker ever diagnosed the deceased person with depression (severe mental low mood/dejection). Remind the respondent that we are only asking about details diagnosed by a doctor, health worker, or other health professionals during the final illness. You may need to know the local term for depression. This is a condition in which a person withdraws from family and society, stays alone, speaks less, and feels dissatisfied or gloomy. If there is any local term for depression, make sure it is mentioned in the translated questionnaire and use that local term to ask for details.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి డిప్రెషన్ (తీవ్ర మానసిక కుంగుబాటు) ఉన్నట్లు డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ఎప్పుడైనా నిర్ధారించారా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. మీరు డిప్రెషన్‌కు స్థానిక పదాన్ని తెలుసుకోవాల్సి రావచ్చు. ఇది వ్యక్తి కుటుంబం మరియు సమాజం నుండి దూరంగా ఉండటం, ఒంటరిగా ఉండటం, తక్కువగా మాట్లాడటం మరియు అసంతృప్తిగా లేదా దిగులుగా ఉండే పరిస్థితి. డిప్రెషన్‌కు ఏదైనా స్థానిక పదం ఉంటే, అది అనువదించిన ప్రశ్నాపత్రంలో పేర్కొనబడిందని నిర్ధారించుకోండి మరియు వివరాలు అడగడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a doctor or other health worker ever confirmed/diagnosed that the deceased person had depression (severe mental low mood/distress). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional at any time during the deceased person's final illness or earlier. You may need to find out the local term for depression. This is a condition in which a person stays away from family and society, remains alone, speaks little, and is unhappy or gloomy. If there is any local term for depression, make sure it is mentioned in the translated questionnaire and use that local term to probe.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M296. `question / Id10141 / guidance_hint`
- **Item:** `question / Id10141 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have a stroke by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for stroke. This is a condition where the person suddenly becomes unconscious and/or has paralysis of one side of the body. If there is a local term for stroke, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి పక్షవాతం (స్ట్రోక్) వచ్చిందని డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ఎవరైనా నిర్ధారించారా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తు చేయండి. పక్షవాతం (స్ట్రోక్) కోసం స్థానికంగా వాడుక పదం ఉండవచ్చు. ఇది వ్యక్తి అకస్మాత్తుగా స్పృహ కోల్పోవడం మరియు/లేదా శరీరంలో ఒక వైపు పక్షవాతం వచ్చే పరిస్థితి. పక్షవాతం (స్ట్రోక్) కోసం ఏదైనా స్థానిక పదం ఉంటే, అది అనువదించిన ప్రశ్నావళిలో పేర్కొనేలా చూసుకోండి మరియు వివరాలు తెలుసుకోవడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether any doctor or other health worker diagnosed that the deceased person had paralysis (stroke). Remind the respondent that we are only asking about details diagnosed by a doctor, health worker, or other health professionals during the final illness. There may be a common local term for paralysis (stroke). This is a condition in which a person suddenly loses consciousness and/or develops paralysis on one side of the body. If there is any local term for paralysis (stroke), ensure it is mentioned in the translated questionnaire and use that local term to find out details.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి పక్షవాతం (స్ట్రోక్) వచ్చిందని డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ఎవరైనా నిర్ధారించారా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. పక్షవాతం (స్ట్రోక్) కోసం స్థానికంగా వాడుక పదం ఉండవచ్చు. ఇది వ్యక్తి అకస్మాత్తుగా స్పృహ కోల్పోవడం మరియు/లేదా శరీరంలో ఒక వైపు పక్షవాతం వచ్చే పరిస్థితి. పక్షవాతం (స్ట్రోక్) కోసం ఏదైనా స్థానిక పదం ఉంటే, అది అనువదించిన ప్రశ్నావళిలో పేర్కొనేలా చూసుకోండి మరియు వివరాలు తెలుసుకోవడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether any doctor or other health worker confirmed/diagnosed that the deceased person had paralysis (stroke). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional at any time during the deceased person's final illness or earlier. There may be a local colloquial term for paralysis (stroke). This is a condition in which a person suddenly loses consciousness and/or develops paralysis on one side of the body. If there is any local term for paralysis (stroke), make sure it is mentioned in the translated questionnaire and use that local term to find out details / probe.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M297. `question / Id10142 / guidance_hint`
- **Item:** `question / Id10142 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was ever diagnosed to have sickle cell disease by a physician or any other health worker. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for sickle disease. This is a condition where the person has thinning of blood and becomes ill repeatedly and diagnosed by examining the blood. If there is a local term, ensure that it is mentioned in the translated questionnaire and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి సికిల్ సెల్ జబ్బు (sickle cell disease) ఉందని డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ఎవరైనా ఎప్పుడైనా నిర్ధారించారా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తు చేయండి. సికిల్ సెల్ జబ్బు కోసం స్థానికంగా వాడుక పదం ఉండవచ్చు. ఇది వ్యక్తిలో రక్తం తగ్గిపోయి పదే పదే అనారోగ్యం పాలు కావడం మరియు రక్తం పరీక్షించడం ద్వారా నిర్ధారించబడే పరిస్థితి. స్థానిక పదం ఏదైనా ఉంటే, అది అనువదించిన ప్రశ్నావళిలో పేర్కొనేలా చూసుకోండి మరియు వివరాలు తెలుసుకోవడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether any doctor or other health worker ever diagnosed that the deceased person had sickle cell disease (sickle cell disease). Remind the respondent that we are only asking about details diagnosed by a doctor, health worker, or other health professionals during the final illness. There may be a common local term for sickle cell disease. This is a condition in which blood decreases in the person causing repeated illness, and which is diagnosed by testing blood. If there is any local term, ensure it is mentioned in the translated questionnaire and use that local term to find out details.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి సికిల్ సెల్ జబ్బు (కొడవలి ఆకారపు ఎర్ర రక్తకణాల జబ్బు) ఉందని డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ఎవరైనా ఎప్పుడైనా నిర్ధారించారా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. సికిల్ సెల్ జబ్బు కోసం స్థానికంగా వాడుక పదం ఉండవచ్చు. ఇది వ్యక్తిలో రక్తం తగ్గిపోయి పదే పదే అనారోగ్యం పాలు కావడం మరియు రక్తం పరీక్షించడం ద్వారా నిర్ధారించబడే పరిస్థితి. స్థానిక పదం ఏదైనా ఉంటే, అది అనువదించిన ప్రశ్నావళిలో పేర్కొనేలా చూసుకోండి మరియు వివరాలు తెలుసుకోవడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether any doctor or other health worker ever confirmed/diagnosed that the deceased person had sickle cell disease (sickle-shaped red blood cell disease). Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional at any time during the deceased person's final illness or earlier. There may be a local colloquial term for sickle cell disease. This is a condition in which blood decreases in the person, causing repeated illness, and is diagnosed by testing the blood. If there is any local term, make sure it is mentioned in the translated questionnaire and use that local term to probe.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier'). Also retains raw `'(sickle cell disease)'` without Telugu gloss. Retains raw English/Latin token(s) `sickle, cell, disease` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical English '(sickle cell disease)' retained.)

### M298. `question / Id10143 / guidance_hint`
- **Item:** `question / Id10143 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have kidney disease by a physician or any other health worker recently or during the final illness. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for kidney disease. If there is one, ensure that it is mentioned in the translated questionnaire and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి కిడ్నీ జబ్బు ఉందని డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ఇటీవల లేదా చివరి అనారోగ్యం సమయంలో నిర్ధారించారా అని అడగండి. చివరి అనారోగ్యం సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తు చేయండి. కిడ్నీ జబ్బుకు స్థానికంగా వాడుక పదం ఉండవచ్చు. ఏదైనా ఉంటే, అది అనువదించిన ప్రశ్నావళిలో పేర్కొనేలా చూసుకోండి మరియు వివరాలు తెలుసుకోవడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether a doctor or other health worker diagnosed recently or during the final illness that the deceased person had kidney disease. Remind the respondent that we are only asking about details diagnosed by a doctor, health worker, or other health professionals during the final illness. There may be a common local term for kidney disease. If there is any, ensure it is mentioned in the translated questionnaire and use that local term to find out details.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి కిడ్నీ జబ్బు ఉందని డాక్టర్ లేదా ఇతర ఆరోగ్య కార్యకర్త ఇటీవల లేదా చివరి అనారోగ్యం సమయంలో నిర్ధారించారా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. కిడ్నీ జబ్బుకు స్థానికంగా వాడుక పదం ఉండవచ్చు. ఏదైనా ఉంటే, అది అనువదించిన ప్రశ్నావళిలో పేర్కొనేలా చూసుకోండి మరియు వివరాలు తెలుసుకోవడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether a doctor or other health worker diagnosed recently or during the final illness that the deceased person had kidney disease. Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional at any time during the deceased person's final illness or earlier. There may be a local colloquial term for kidney disease. If there is any, make sure it is mentioned in the translated questionnaire and use that local term to probe.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M299. `question / Id10144 / guidance_hint`
- **Item:** `question / Id10144 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask whether the deceased was diagnosed to have liver disease by a physician or any other health worker recently or during the final illness. Remind the respondent that we are asking for the diagnosis assessed by a doctor, health worker, or other health professional during the final illness. There may be a local term for liver disease. If there is one, ensure that it is mentioned in the translated questionnaire, and use the local term to probe.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఇటీవల లేదా చివరి అనారోగ్యం సమయంలో డాక్టర్ లేదా మరే ఇతర ఆరోగ్య కార్యకర్త ద్వారా కాలేయం (లివర్) జబ్బు ఉన్నట్లు నిర్ధారించబడిందా అని అడగండి. చివరి అనారోగ్య సమయంలో డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు నిర్ధారించిన వివరాల గురించే మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. కాలేయం (లివర్) జబ్బుకు స్థానికంగా వాడుక పదం ఉండవచ్చు. ఒకవేళ ఉంటే, అది అనువదించబడిన ప్రశ్నావళిలో పేర్కొనబడిందని నిర్ధారించుకోండి మరియు వివరాలు తెలుసుకోవడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask whether liver (liver) disease was diagnosed in the deceased person recently or during the final illness by a doctor or any other health worker. Remind the respondent that we are only asking about details diagnosed by a doctor, health worker, or other health professionals during the final illness. There may be a common local term for liver (liver) disease. If there is, make sure it is mentioned in the translated questionnaire and use that local term to find out details.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తికి ఇటీవల లేదా చివరి అనారోగ్యం సమయంలో డాక్టర్ లేదా మరే ఇతర ఆరోగ్య కార్యకర్త ద్వారా కాలేయం (లివర్) జబ్బు ఉన్నట్లు నిర్ధారించబడిందా అని అడగండి. మరణించిన వ్యక్తికి చివరి అనారోగ్యం సమయంలో లేదా అంతకుముందు ఎప్పుడైనా డాక్టర్, ఆరోగ్య కార్యకర్త లేదా ఇతర ఆరోగ్య నిపుణులు చేసిన రోగనిర్ధారణ గురించి మనం అడుగుతున్నామని సమాధానమిచ్చే వ్యక్తికి గుర్తుచేయండి. కాలేయం (లివర్) జబ్బుకు స్థానికంగా వాడుక పదం ఉండవచ్చు. ఒకవేళ ఉంటే, అది అనువదించబడిన ప్రశ్నావళిలో పేర్కొనబడిందని నిర్ధారించుకోండి మరియు వివరాలు తెలుసుకోవడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask whether the deceased person was diagnosed with liver disease by a doctor or any other health worker recently or during the final illness. Remind the respondent that we are asking about a diagnosis made by a doctor, health worker, or other health professional at any time during the deceased person's final illness or earlier. There may be a local colloquial term for liver disease. If there is one, make sure it is mentioned in the translated questionnaire and use that local term to probe.</span>`
- **Clinical / Verbal Autopsy Rationale:** Critical temporal-scope restriction in reminder sentence: restricts diagnosis assessment to `'చివరి అనారోగ్యం సమయంలో'` ('during the final illness' ONLY), omitting `'లేదా అంతకుముందు'` ('or earlier').

### M300. `question / Id10077 / guidance_hint`
- **Item:** `question / Id10077 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This is an opening question to check whether the death was associated with any injury or accident. If the response is “YES”, proceed with the following questions. These questions are generally straightforward and readily understood, with little potential for error in the response, except in the case of stigma or apprehension of involvement with police or other administration. Neonate: If the answer is "NO", then skip to Id10351. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. Children: If the answer is "NO", then skip to Id10408. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions. Adult: If the answer is "NO", then skip to Id10120_unit. However, if the answer is "DK/Ref", the interviewer should probe further and continue with the subsequent questions to Id10079.</span>`
- **Previous Text:** `<span style="color:blue">మరణం ఏదైనా గాయం లేదా ప్రమాదం వలన సంభవించిందా అని తెలుసుకోవడానికి ఇది ప్రారంభ ప్రశ్న. సమాధానం “అవును” అయితే, తర్వాతి ప్రశ్నలతో ముందుకు సాగండి. సామాజిక అపవాదు లేదా పోలీసు లేదా ఇతర అధికారుల జోక్యం ఉంటుందనే భయం ఉన్న సందర్భాలలో తప్ప, ఈ ప్రశ్నలు సాధారణంగా సూటిగా ఉండి సులభంగా అర్థమవుతాయి, సమాధానంలో తప్పులు జరిగే అవకాశం చాలా తక్కువ. నవజాత శిశువు: సమాధానం "కాదు" అయితే, Id10351కి వెళ్లండి. అయితే, సమాధానం "తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, ఇంటర్వ్యూయర్ మరింతగా ఆరా తీసి తర్వాతి ప్రశ్నలను కొనసాగించాలి. పిల్లలు: సమాధానం "కాదు" అయితే, Id10408కి వెళ్లండి. అయితే, సమాధానం "తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, ఇంటర్వ్యూయర్ మరింతగా ఆరా తీసి తర్వాతి ప్రశ్నలను కొనసాగించాలి. పెద్దవారు: సమాధానం "కాదు" అయితే, Id10120_unitకి వెళ్లండి. అయితే, సమాధానం "తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, ఇంటర్వ్యూయర్ మరింతగా ఆరా తీసి Id10079 వరకు తర్వాతి ప్రశ్నలను కొనసాగించాలి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This is the initial question to find out whether death occurred due to any injury or accident. If the answer is “Yes”, proceed with the next questions. Except in situations where there is fear of social stigma or intervention by police or other authorities, these questions are generally straightforward and easily understood, with very little chance of errors in the answer. Neonate: If the answer is "No", go to Id10351. However, if the answer is "Don't know/Refused to say", the interviewer must probe further and continue with the next questions. Child: If the answer is "No", go to Id10408. However, if the answer is "Don't know/Refused to say", the interviewer must probe further and continue with the next questions. Adult: If the answer is "No", go to Id10120_unit. However, if the answer is "Don't know/Refused to say", the interviewer must probe further and continue the subsequent questions up to Id10079.</span>`
- **Corrected Text:** `<span style="color:blue">మరణం ఏదైనా గాయం లేదా ప్రమాదం వలన సంభవించిందా అని తెలుసుకోవడానికి ఇది ప్రారంభ ప్రశ్న. సమాధానం “అవును” అయితే, తర్వాతి ప్రశ్నలతో ముందుకు సాగండి. సామాజిక అపవాదు లేదా పోలీసు లేదా ఇతర అధికారుల జోక్యం ఉంటుందనే భయం ఉన్న సందర్భాలలో తప్ప, ఈ ప్రశ్నలు సాధారణంగా సూటిగా ఉండి సులభంగా అర్థమవుతాయి, సమాధానంలో తప్పులు జరిగే అవకాశం చాలా తక్కువ. నవజాత శిశువు: సమాధానం "లేదు" అయితే, Id10351 కి వెళ్లండి. అయితే, సమాధానం "తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, ఇంటర్వ్యూయర్ మరింతగా ఆరా తీసి తర్వాతి ప్రశ్నలను కొనసాగించాలి. పిల్లలు: సమాధానం "లేదు" అయితే, Id10408 కి వెళ్లండి. అయితే, సమాధానం "తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, ఇంటర్వ్యూయర్ మరింతగా ఆరా తీసి తర్వాతి ప్రశ్నలను కొనసాగించాలి. పెద్దవారు: సమాధానం "లేదు" అయితే, Id10120_unit కి వెళ్లండి. అయితే, సమాధానం "తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, ఇంటర్వ్యూయర్ మరింతగా ఆరా తీసి Id10079 నుండి తర్వాతి ప్రశ్నలతో కొనసాగించాలి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This is the opening question to find out whether the death occurred due to any injury or accident. If the answer is “Yes”, proceed ahead with the next questions. Except in cases where there is social stigma or fear of police or other authorities intervening, these questions are usually straightforward and easily understood, and the chance of errors in the answer is very low. Neonate/Newborn: If the answer is "No", go to Id10351. However, if the answer is "Don't know/Refused to answer", the interviewer should probe further and continue with the next questions. Child: If the answer is "No", go to Id10408. However, if the answer is "Don't know/Refused to answer", the interviewer should probe further and continue with the next questions. Adult: If the answer is "No", go to Id10120_unit. However, if the answer is "Don't know/Refused to answer", the interviewer should probe further and continue with the next questions starting from Id10079.</span>`
- **Clinical / Verbal Autopsy Rationale:** Inverted skip target direction on adult `DK/Ref` + option-quote mismatches: `'Id10079 వరకు తర్వాతి ప్రశ్నలను కొనసాగించాలి'` says 'continue questions UP TO Id10079' instead of 'proceed from Id10079 onward' (`'Id10079 నుండి కొనసాగించండి'`), and quotes `'"కాదు"'` / `'"చెప్పడానికి నిరాకరించారు"'` instead of `'"లేదు"'` / `'"సమాధానం చెప్పడానికి నిరాకరించారు"'`. Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `Id10351, Id10408, Id10120, unit` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Check adult last clause: 'Id10079 వరకు తర్వాతి ప్రశ్నలను కొనసాగించాలి' translates to 'continue the subsequent questions up to Id10079' (check if English meant 'from Id10079' / 'starting at Id10079').) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M301. `question / Id10077_b / guidance_hint`
- **Item:** `question / Id10077_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Establish if the deceased died within 7 days or more of the accident or injury that led to death. This is important as it will determine the length of the VA interview. If within 7 days, then the deceased likely died from the accident or injury and only some maternal questions will be asked in addition to the injury section. If more than 7 days, the full VA interview will be conducted.</span>`
- **Previous Text:** `<span style="color:blue">మరణానికి దారితీసిన ప్రమాదం లేదా గాయం జరిగిన 7 రోజులలోపు లేదా అంతకంటే ఎక్కువ రోజులకు మరణించిన వ్యక్తి చనిపోయారో లేదో నిర్ధారించండి. ఇది చాలా ముఖ్యం ఎందుకంటే ఇది VA ఇంటర్వ్యూ సమయాన్ని నిర్ణయిస్తుంది. 7 రోజులలోపు అయితే, మరణించిన వ్యక్తి ప్రమాదం లేదా గాయం వల్ల చనిపోయి ఉండే అవకాశం ఉంది మరియు గాయం విభాగానికి అదనంగా కొన్ని మాతృత్వ సంబంధిత ప్రశ్నలు మాత్రమే అడగబడతాయి. 7 రోజుల కంటే ఎక్కువైతే, పూర్తి VA ఇంటర్వ్యూ నిర్వహించబడుతుంది.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Confirm whether the deceased person died within 7 days or more than 7 days after the accident or injury leading to death occurred. This is very important because it determines the duration of the VA interview. If within 7 days, the deceased is likely to have died from the accident or injury and only a few maternity-related questions in addition to the injury section will be asked. If more than 7 days, the full VA interview will be conducted.</span>`
- **Corrected Text:** `<span style="color:blue">మరణానికి దారితీసిన ప్రమాదం లేదా గాయం జరిగిన 7 రోజులలోపు లేదా అంతకంటే ఎక్కువ రోజులకు మరణించిన వ్యక్తి చనిపోయారో లేదో నిర్ధారించండి. ఇది చాలా ముఖ్యం ఎందుకంటే ఇది వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూ సమయాన్ని నిర్ణయిస్తుంది. 7 రోజులలోపు అయితే, మరణించిన వ్యక్తి ప్రమాదం లేదా గాయం వల్ల చనిపోయి ఉండే అవకాశం ఉంది మరియు గాయం విభాగానికి అదనంగా కొన్ని మాతృత్వ సంబంధిత ప్రశ్నలు మాత్రమే అడగబడతాయి. 7 రోజుల కంటే ఎక్కువైతే, పూర్తి వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూ నిర్వహించబడుతుంది.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Confirm whether or not the deceased person died within 7 days or at more days than that after the accident or injury that led to death. This is very important because it determines the duration/time of the verbal autopsy interview. If within 7 days, the deceased person is likely to have died due to the accident or injury, and in addition to the injury section, only some maternal-related questions will be asked. If more than 7 days, the full verbal autopsy interview will be conducted.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Latin 'VA' retained twice.)

### M302. `question / Id10079 / guidance_hint`
- **Item:** `question / Id10079 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Road transport injuries are the most common causes of deaths from injuries in developing countries. You do not need to have been in a vehicle to have suffered a road transport injury, for example for deaths of pedestrians. If the response to Id10079 is "YES", questions Id10082–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10082.</span>`
- **Previous Text:** `<span style="color:blue">అభివృద్ధి చెందుతున్న దేశాలలో గాయాల వల్ల సంభవించే మరణాలకు రోడ్డు రవాణా గాయాలు అత్యంత సాధారణ కారణాలు. రోడ్డు రవాణా గాయం కావడానికి వాహనంలోనే ఉండాల్సిన అవసరం లేదు, ఉదాహరణకు పాదచారుల మరణాలు. Id10079 కి సమాధానం "అవును" అయితే, Id10082–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10082 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Road traffic injuries are the most common causes of deaths due to injuries in developing countries. One does not need to be inside a vehicle for it to be a road traffic injury, for example pedestrian deaths. If the answer to Id10079 is "Yes", questions Id10082–Id10097 must be skipped. If the answer is "No/Don't know/Refused to say", go to Id10082.</span>`
- **Corrected Text:** `<span style="color:blue">అభివృద్ధి చెందుతున్న దేశాలలో గాయాల వల్ల సంభవించే మరణాలకు రోడ్డు రవాణా గాయాలు అత్యంత సాధారణ కారణాలు. రోడ్డు రవాణా గాయం కావడానికి వాహనంలోనే ఉండాల్సిన అవసరం లేదు, ఉదాహరణకు పాదచారుల మరణాలు. Id10079 కి సమాధానం "అవును" అయితే, Id10082–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10082 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In developing countries, road traffic/transport injuries are the most common causes of deaths caused by injuries. To be a road traffic injury, one does not have to be inside a vehicle, for example pedestrian deaths. If the answer to Id10079 is "Yes", questions Id10082–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10082.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M303. `question / Id10082 / guidance_hint`
- **Item:** `question / Id10082 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Enquire and record if the death was due to an injury in transport other than on the road. These include fatal injuries involving air (e.g. plane), rail (e.g. train), sea or river (e.g. boat, canoe) transportation. If "YES", record the nature of the accident and the injuries sustained in the free text section of the questionnaire. If the response to Id10082 is "YES", questions Id10083–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10083.</span>`
- **Previous Text:** `<span style="color:blue">మరణం రోడ్డు కాకుండా ఇతర రవాణాలో జరిగిన గాయం వల్ల సంభవించిందో లేదో అడిగి నమోదు చేయండి. వీటిలో గగనతల (ఉదా. విమానం), రైలు (ఉదా. రైలుబండి), సముద్రం లేదా నది (ఉదా. పడవ, చిన్న పడవ) రవాణాకు సంబంధించిన ప్రాణాంతక గాయాలు ఉంటాయి. "అవును" అయితే, ప్రమాదం రకం మరియు తగిలిన గాయాలను ప్రశ్నావళిలోని వివరణ విభాగంలో నమోదు చేయండి. Id10082 కి సమాధానం "అవును" అయితే, Id10083–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10083 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask and record whether death occurred due to an injury in non-road transport. These include fatal injuries related to air (e.g. airplane), rail (e.g. train), sea or river (e.g. boat, small boat) transport. If "Yes", record the type of accident and injuries sustained in the narrative/description section of the questionnaire. If the answer to Id10082 is "Yes", questions Id10083–Id10097 must be skipped. If the answer is "No/Don't know/Refused to say", go to Id10083.</span>`
- **Corrected Text:** `<span style="color:blue">మరణం రోడ్డు కాకుండా ఇతర రవాణాలో జరిగిన గాయం వల్ల సంభవించిందో లేదో అడిగి నమోదు చేయండి. వీటిలో గగనతల (ఉదా. విమానం), రైలు (ఉదా. రైలుబండి), సముద్రం లేదా నది (ఉదా. పడవ, చిన్న పడవ) రవాణాకు సంబంధించిన ప్రాణాంతక గాయాలు ఉంటాయి. "అవును" అయితే, ప్రమాదం రకం మరియు తగిలిన గాయాలను ప్రశ్నావళిలోని వివరణ విభాగంలో నమోదు చేయండి. Id10082 కి సమాధానం "అవును" అయితే, Id10083–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10083 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask and record whether or not the death occurred due to an injury in transport other than road. These include fatal injuries related to air (e.g. aeroplane), rail (e.g. train), sea or river (e.g. boat, small boat/canoe) transport. If "Yes", record the type of accident and injuries sustained in the description/narrative section of the questionnaire. If the answer to Id10082 is "Yes", questions Id10083–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10083.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M304. `question / Id10083 / guidance_hint`
- **Item:** `question / Id10083 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If the response is "YES", then record the body parts that were injured in the narrative section of the questionnaire. This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.If the response to Id10083 is "YES", questions Id10084–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10084.</span>`
- **Previous Text:** `<span style="color:blue">సమాధానం "అవును" అయితే, ప్రశ్నావళిలోని కథనం విభాగంలో గాయపడిన శరీర భాగాలను నమోదు చేయండి. ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక కావాలని చేసిన హింస వల్ల జరిగిందా అని తెలియని సందర్భాలు ఉంటాయి. Id10083 కి సమాధానం "అవును" అయితే, Id10084–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10084 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If the answer is "Yes", record the injured body parts in the narrative section of the questionnaire. This includes accidents and situations where it is unknown whether it happened by accident or deliberate violence. If the answer to Id10083 is "Yes", questions Id10084–Id10097 must be skipped. If the answer is "No/Don't know/Refused to say", go to Id10084.</span>`
- **Corrected Text:** `<span style="color:blue">సమాధానం "అవును" అయితే, ప్రశ్నావళిలోని కథనం విభాగంలో గాయపడిన శరీర భాగాలను నమోదు చేయండి. ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక కావాలని చేసిన హింస వల్ల జరిగిందా అని తెలియని సందర్భాలు ఉంటాయి. Id10083 కి సమాధానం "అవును" అయితే, Id10084–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10084 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If the answer is "Yes", record the injured body parts in the narrative section of the questionnaire. This includes accidents and cases where it is unknown whether it happened by accident or due to intentional violence. If the answer to Id10083 is "Yes", questions Id10084–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10084.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M305. `question / Id10084 / guidance_hint`
- **Item:** `question / Id10084 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If the death was due to poisoning from pesticides, kerosene, or any other chemicals, record "YES" here, and note the nature of the poison in the narrative section. This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence. Poisoning from snakebite or animal sting etc. is not to be included here. If the response to Id10084 is "YES", questions Id10085–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10085.</span>`
- **Previous Text:** `<span style="color:blue">పురుగుమందులు, కిరోసిన్ లేదా ఇతర రసాయనాల వల్ల కలిగే విషబాధ వలన మరణం సంభవిస్తే, ఇక్కడ "అవును" అని నమోదు చేయండి మరియు విషం యొక్క రకాన్ని కథనం విభాగంలో రాయండి. ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక ఉద్దేశపూర్వక హింస జరిగిందా అనేది తెలియనటువంటి కేసులు కూడా కలిసి ఉంటాయి. పాముకాటు లేదా జంతువు కుట్టడం మొదలైన వాటి వల్ల కలిగే విషబాధ ఇందులో చేర్చకూడదు. Id10084 కు సమాధానం "అవును" అయితే, Id10085–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "కాదు/తెలియదు/నిరాకరించారు" అయితే, Id10085 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If death occurred due to poisoning caused by pesticides, kerosene, or other chemicals, record "Yes" here and write the type of poison in the narrative section. This also includes accidents and cases where it is unknown whether it was an accident or intentional violence occurred. Poisoning caused by snakebite or animal sting etc. should not be included here. If the answer to Id10084 is "Yes", questions Id10085–Id10097 must be skipped. If the answer is "No/Don't know/Refused", go to Id10085.</span>`
- **Corrected Text:** `<span style="color:blue">పురుగుమందులు, కిరోసిన్ లేదా ఇతర రసాయనాల వల్ల కలిగే విషబాధ వలన మరణం సంభవిస్తే, ఇక్కడ "అవును" అని నమోదు చేయండి మరియు విషం యొక్క రకాన్ని కథనం విభాగంలో రాయండి. ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక ఉద్దేశపూర్వక హింస జరిగిందా అనేది తెలియనటువంటి కేసులు కూడా కలిసి ఉంటాయి. పాముకాటు లేదా జంతువు కుట్టడం మొదలైన వాటి వల్ల కలిగే విషబాధ ఇందులో చేర్చకూడదు. Id10084 కు సమాధానం "అవును" అయితే, Id10085–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10085 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If death occurred due to poisoning caused by pesticides, kerosene, or other chemicals, enter "Yes" here and write the type of poison in the narrative section. This also includes accidents and cases where it is not known whether it was an accident or intentional violence occurred. Poisoning caused by snakebite or animal sting/bite etc. should not be included in this. If the answer to Id10084 is "Yes", questions Id10085–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10085.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.

### M306. `question / Id10085 / guidance_hint`
- **Item:** `question / Id10085 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If the response is "YES", record the location where the drowning occurred –river/lake/sea/swimming pool – in the narrative section of the questionnaire. This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence.If the response to Id10085 is "YES", questions Id10086–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10086.</span>`
- **Previous Text:** `<span style="color:blue">సమాధానం "అవును" అయితే, నీటిలో మునిగిపోవడం ఎక్కడ జరిగింది – నది/చెరువు/సముద్రం/స్విమ్మింగ్ పూల్ – అనే స్థలాన్ని ప్రశ్నాపత్రంలోని కథనం విభాగంలో నమోదు చేయండి. ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక ఉద్దేశపూర్వక హింస జరిగిందా అనేది తెలియనటువంటి కేసులు కూడా కలిసి ఉంటాయి. Id10085 కు సమాధానం "అవును" అయితే, Id10086–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "కాదు/తెలియదు/నిరాకరించారు" అయితే, Id10086 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If the answer is "Yes", record the place where drowning occurred – river/pond/sea/swimming pool – in the narrative section of the questionnaire. This also includes accidents and cases where it is unknown whether it was an accident or intentional violence occurred. If the answer to Id10085 is "Yes", questions Id10086–Id10097 must be skipped. If the answer is "No/Don't know/Refused", go to Id10086.</span>`
- **Corrected Text:** `<span style="color:blue">సమాధానం "అవును" అయితే, నీటిలో మునిగిపోవడం ఎక్కడ జరిగింది – నది/చెరువు/సముద్రం/స్విమ్మింగ్ పూల్ – అనే స్థలాన్ని ప్రశ్నాపత్రంలోని కథనం విభాగంలో నమోదు చేయండి. ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక ఉద్దేశపూర్వక హింస జరిగిందా అనేది తెలియనటువంటి కేసులు కూడా కలిసి ఉంటాయి. Id10085 కు సమాధానం "అవును" అయితే, Id10086–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10086 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If the answer is "Yes", record the place where drowning in water occurred – river/pond(or tank)/sea/swimming pool – in the narrative section of the questionnaire. This also includes accidents and cases where it is not known whether it was an accident or intentional violence occurred. If the answer to Id10085 is "Yes", questions Id10086–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10086.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.

### M307. `question / Id10087 / guidance_hint`
- **Item:** `question / Id10087 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record "YES" in the case of dog bite, or injuries from an attack by another animal, and record the detail in the response to the next question. If "NO/DK/Ref", skip to Id10089.</span>`
- **Previous Text:** `<span style="color:blue">కుక్క కాటు లేదా వేరే జంతువు దాడి వల్ల గాయాలు అయినట్లయితే "అవును" అని నమోదు చేయండి, మరియు ఆ వివరాలను తర్వాతి ప్రశ్నకు సమాధానంగా నమోదు చేయండి. "కాదు/తెలియదు/నిరాకరించారు" అయితే, Id10089 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record "Yes" if injuries occurred due to a dog bite or attack by another animal, and record those details as the answer to the next question. If "No/Don't know/Refused", go to Id10089.</span>`
- **Corrected Text:** `<span style="color:blue">కుక్క కాటు లేదా వేరే జంతువు దాడి వల్ల గాయాలు అయినట్లయితే "అవును" అని నమోదు చేయండి, మరియు ఆ వివరాలను తర్వాతి ప్రశ్నకు సమాధానంగా నమోదు చేయండి. "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10089 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If injuries occurred due to a dog bite or attack by another animal, enter "Yes", and enter those details as the answer to the next question. If "No/Don't know/Refused to answer", go to Id10089.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.

### M308. `question / Id10089 / guidance_hint`
- **Item:** `question / Id10089 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Burn injuries resulting in death usually cover extensive parts of the body. If the response is "YES", then record the parts of the body affected by burns in the narrative section of the questionnaire.If the response to Id10089 is "YES", questions Id10091–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10091.</span>`
- **Previous Text:** `<span style="color:blue">మరణానికి దారితీసే కాలిన గాయాలు సాధారణంగా శరీరంలో ఎక్కువ భాగానికి వ్యాపించి ఉంటాయి. సమాధానం "అవును" అయితే, కాలిన గాయాల వల్ల ప్రభావితమైన శరీర భాగాలను ప్రశ్నాపత్రంలోని కథనం విభాగంలో నమోదు చేయండి. Id10089 కు సమాధానం "అవును" అయితే, Id10091–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "కాదు/తెలియదు/నిరాకరించారు" అయితే, Id10091 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Burns leading to death usually spread over a large part of the body. If the answer is "Yes", record the body parts affected by burns in the narrative section of the questionnaire. If the answer to Id10089 is "Yes", questions Id10091–Id10097 must be skipped. If the answer is "No/Don't know/Refused", go to Id10091.</span>`
- **Corrected Text:** `<span style="color:blue">మరణానికి దారితీసే కాలిన గాయాలు సాధారణంగా శరీరంలో ఎక్కువ భాగానికి వ్యాపించి ఉంటాయి. సమాధానం "అవును" అయితే, కాలిన గాయాల వల్ల ప్రభావితమైన శరీర భాగాలను ప్రశ్నాపత్రంలోని కథనం విభాగంలో నమోదు చేయండి. Id10089 కు సమాధానం "అవును" అయితే, Id10091–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10091 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Burn injuries leading to death usually have spread over a large part of the body. If the answer is "Yes", record the body parts affected by burn injuries in the narrative section of the questionnaire. If the answer to Id10089 is "Yes", questions Id10091–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10091.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.

### M309. `question / Id10091 / guidance_hint`
- **Item:** `question / Id10091 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Use the local term for firearms, and record the response. If the response to Id10091 is "YES", questions Id10092–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10092.</span>`
- **Previous Text:** `<span style="color:blue">తుపాకీల వంటి ఆయుధాలకు స్థానిక పదాన్ని ఉపయోగించండి, మరియు సమాధానాన్ని నమోదు చేయండి. Id10091 కి సమాధానం "అవును" అయితే, Id10092–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "కాదు/తెలియదు/నిరాకరించారు" అయితే, Id10092 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Use the local term for weapons like firearms/guns, and record the answer. If the answer to Id10091 is "Yes", questions Id10092–Id10097 must be skipped. If the answer is "No/Don't know/Refused", go to Id10092.</span>`
- **Corrected Text:** `<span style="color:blue">తుపాకీల వంటి ఆయుధాలకు స్థానిక పదాన్ని ఉపయోగించండి, మరియు సమాధానాన్ని నమోదు చేయండి. Id10091 కి సమాధానం "అవును" అయితే, Id10092–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10092 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Use the local term for weapons like guns/firearms, and record the answer. If the answer to Id10091 is "Yes", questions Id10092–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10092.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.

### M310. `question / Id10092 / guidance_hint`
- **Item:** `question / Id10092 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The use of sharp instruments such as knife or sword should be recorded here. If the response to Id10092 is "YES", questions Id10093–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10093.</span>`
- **Previous Text:** `<span style="color:blue">కత్తి లేదా బాకు వంటి పదునైన వస్తువుల వాడకాన్ని ఇక్కడ నమోదు చేయాలి. Id10092 కి సమాధానం "అవును" అయితే, Id10093–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "కాదు/తెలియదు/నిరాకరించారు" అయితే, Id10093 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Use of sharp objects such as a knife or dagger should be recorded here. If the answer to Id10092 is "Yes", questions Id10093–Id10097 must be skipped. If the answer is "No/Don't know/Refused", go to Id10093.</span>`
- **Corrected Text:** `<span style="color:blue">కత్తి లేదా బాకు వంటి పదునైన వస్తువుల వాడకాన్ని ఇక్కడ నమోదు చేయాలి. Id10092 కి సమాధానం "అవును" అయితే, Id10093–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10093 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Use of sharp objects such as a knife or dagger should be recorded here. If the answer to Id10092 is "Yes", questions Id10093–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10093.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.

### M311. `question / Id10093 / guidance_hint`
- **Item:** `question / Id10093 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Use the local term for choking of the neck by force, whether by hand, rope or other object. If the response to Id10093 is "YES", questions Id10094–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10096.</span>`
- **Previous Text:** `<span style="color:blue">చేతితో, తాడుతో లేదా ఇతర వస్తువుతో మెడను బలంగా నొక్కడం/ఉరిమివేయడానికి స్థానిక పదాన్ని ఉపయోగించండి. Id10093 కి సమాధానం "అవును" అయితే, Id10094–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "కాదు/తెలియదు/నిరాకరించారు" అయితే, Id10096 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Use the local term for forcefully pressing/strangling the neck with a hand, rope, or other object. If the answer to Id10093 is "Yes", questions Id10094–Id10097 must be skipped. If the answer is "No/Don't know/Refused", go to Id10096.</span>`
- **Corrected Text:** `<span style="color:blue">చేతితో, తాడుతో లేదా ఇతర వస్తువుతో మెడను బలంగా నొక్కడం/నులిమివేయడానికి (లేదా ఉరివేయడానికి) స్థానిక పదాన్ని ఉపయోగించండి. Id10093 కి సమాధానం "అవును" అయితే, Id10094–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10096 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Use the local term for pressing/throttling the neck forcefully (or hanging/strangling) with a hand, a rope, or another object. If the answer to Id10093 is "Yes", questions Id10094–Id10097 should be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10096.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.; Round 2: fix typo 'ఉరిమివేయడానికి' -> 'నులిమివేయడానికి (లేదా ఉరివేయడానికి)'. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M312. `question / Id10096 / guidance_hint`
- **Item:** `question / Id10096 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If the death was due to electric shock, record "YES" here. This includes accidents and cases where it is unknown if it was an accident or whether there was intentional violence. If the response to Id10096 is "YES", questions Id10094–Id10097 should be skipped. If the answer is "NO/DK/Ref", then go to Id10094.</span>`
- **Previous Text:** `<span style="color:blue">విద్యుత్ షాక్ (కరెంట్ షాక్) వల్ల మరణం సంభవించినట్లయితే, ఇక్కడ "అవును" అని నమోదు చేయండి. ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక ఉద్దేశపూర్వకంగా చేసిన హింసా అనేది తెలియనటువంటి సందర్భాలు కూడా ఉంటాయి. Id10096 కి సమాధానం "అవును" అయితే, Id10094–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10094 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If death occurred due to electric shock (current shock), record "Yes" here. This also includes accidents and situations where it is unknown whether it was an accident or intentional violence. If the answer to Id10096 is "Yes", questions Id10094–Id10097 must be skipped. If the answer is "No/Don't know/Refused to say", go to Id10094.</span>`
- **Corrected Text:** `<span style="color:blue">విద్యుత్ షాక్ (కరెంట్ షాక్) వల్ల మరణం సంభవించినట్లయితే, ఇక్కడ "అవును" అని నమోదు చేయండి. ఇందులో ప్రమాదాలు మరియు అది ప్రమాదమా లేక ఉద్దేశపూర్వకంగా చేసిన హింసా అనేది తెలియనటువంటి సందర్భాలు కూడా ఉంటాయి. Id10096 కి సమాధానం "అవును" అయితే, Id10094–Id10097 ప్రశ్నలను దాటవేయాలి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10094 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If death occurred due to electric shock (current shock), enter "Yes" here. This also includes accidents and cases where it is not known whether it was an accident or intentional violence. If the answer to Id10096 is "Yes", questions Id10094–Id10097 must be skipped. If the answer is "No/Don't know/Refused to answer", go to Id10094.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M313. `question / id10120_unit / guidance_hint`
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
<span style="color:blue">సమాధానాన్ని బట్టి సరైన యూనిట్‌ను ఎంచుకోండి – రోజులు, నెలలు లేదా సంవత్సరాలు. 24 గంటల కంటే తక్కువ ఉంటే, రోజులను ఎంచుకుని “0” అని నమోదు చేయండి. సమాధానం 30 రోజుల కంటే ఎక్కువ ఉంటే, నెలలు లేదా సంవత్సరాలలో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి. సమాధానం 11 నెలల కంటే ఎక్కువ ఉంటే, సంవత్సరాలలో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి. సరైన సమాధానం అనేది బిడ్డ మరణించినప్పటి వయసు కంటే తక్కువగా ఉండాలి. సమాధానమిచ్చే వ్యక్తి అనారోగ్యం ఎంతకాలం ఉందో ఖచ్చితంగా గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా వివరాలు సేకరించడానికి తగినట్లుగా ఇలా అడిగి నమోదు చేయండి:</span>
<span style="color:blue">● మరణించిన వ్యక్తి 3 వారాల కంటే తక్కువ సమయం అనారోగ్యంతో ఉంటే - ఇంటర్వ్యూయర్ 14 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● మరణించిన వ్యక్తి 3 వారాల కంటే ఎక్కువ సమయం అనారోగ్యంతో ఉంటే - ఇంటర్వ్యూయర్ 1 నెల అని నమోదు చేయాలి.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Select the appropriate unit depending on the answer – days, months, or years. If less than 24 hours, select days and enter “0”. If the answer is more than 30 days, ask the respondent to state in months or years. If the answer is more than 11 months, ask the respondent to state in years. A valid answer must be less than the child's age at death. If the respondent cannot recall exactly how long the illness lasted, probe and record appropriately for gathering medical details as follows:</span>
<span style="color:blue">● If the deceased was ill for less than 3 weeks - interviewer should enter 14 days;</span>
<span style="color:blue">● If the deceased was ill for more than 3 weeks - interviewer should enter 1 month.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">సమాధానాన్ని బట్టి సరైన యూనిట్‌ను ఎంచుకోండి – రోజులు, నెలలు లేదా సంవత్సరాలు. 24 గంటల కంటే తక్కువ ఉంటే, రోజులను ఎంచుకుని “0” అని నమోదు చేయండి. సమాధానం 30 రోజుల కంటే ఎక్కువ ఉంటే, నెలలు లేదా సంవత్సరాలలో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి. సమాధానం 11 నెలల కంటే ఎక్కువ ఉంటే, సంవత్సరాలలో చెప్పమని సమాధానమిచ్చే వ్యక్తిని అడగండి. సరైన సమాధానం అనేది బిడ్డ మరణించినప్పటి వయసు కంటే తక్కువగా ఉండాలి. సమాధానమిచ్చే వ్యక్తి అనారోగ్యం ఎంతకాలం ఉందో ఖచ్చితంగా గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా వివరాలు సేకరించడానికి తగినట్లుగా ఇలా అడిగి నమోదు చేయండి:</span>
<span style="color:blue">● మరణించిన వ్యక్తి 3 వారాల కంటే తక్కువ సమయం అనారోగ్యంతో ఉంటే - ఇంటర్వ్యూయర్ 14 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● మరణించిన వ్యక్తి కనీసం 3 వారాలు (3 వారాలు లేదా అంతకంటే ఎక్కువ సమయం) అనారోగ్యంతో ఉంటే - ఇంటర్వ్యూయర్ 1 నెల అని నమోదు చేయాలి.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Select the appropriate unit depending on the answer – days, months, or years. If less than 24 hours, select days and enter “0”. If the answer is more than 30 days, ask the respondent to state it in months or years. If the answer is more than 11 months, ask the respondent to state it in years. A valid answer must be less than the child's age at death. If the respondent cannot accurately recall how long the illness lasted, ask and record as appropriate for collecting medical details:</span>
<span style="color:blue">● If the deceased person was ill for less than 3 weeks - the interviewer should enter 14 days;</span>
<span style="color:blue">● If the deceased person was ill for at least 3 weeks (3 weeks or more) - the interviewer should enter 1 month.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'3 వారాల కంటే తక్కువ'` (<3 weeks) vs `'3 వారాల కంటే ఎక్కువ'` (>3 weeks), leaving exact 3 weeks orphaned; align upper branch to `'కనీసం 3 వారాలు'` (>=3 weeks).

### M314. `question / Id10147 / guidance_hint`
- **Item:** `question / Id10147 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Fever is a term used when the body feels abnormally warm or hot to touch, and/or when a thermometer records an abnormally high temperature. Fever is a common symptom of infections, and is often present in combination with other symptoms. Fever is a subtle sign in newborn infants, and may not be noticed by the mother or relatives. Most communities / languages have a local term for fever, which should be included in the local language translated version of the questionnaire.If the response is "NO/DK/Ref", skip to Id10153.</span>`
- **Previous Text:** `<span style="color:blue">శరీరాన్ని తాకినప్పుడు అసాధారణంగా వెచ్చగా లేదా వేడిగా అనిపించినప్పుడు మరియు/లేదా థర్మామీటర్‌లో అసాధారణంగా ఎక్కువ ఉష్ణోగ్రత నమోదైనప్పుడు జ్వరం అనే పదాన్ని ఉపయోగిస్తారు. జ్వరం అనేది ఇన్ఫెక్షన్ల యొక్క సాధారణ లక్షణం, మరియు ఇది తరచుగా ఇతర లక్షణాలతో కలిసి ఉంటుంది. నవజాత శిశువులలో జ్వరం అనేది ఒక స్పష్టంగా తెలియని సూక్ష్మమైన సంకేతం, తల్లి లేదా బంధువులు దీనిని గమనించకపోవచ్చు. చాలా సమాజాలు / భాషలలో జ్వరానికి స్థానిక పదం ఉంటుంది, దానిని ప్రశ్నావళి యొక్క స్థానిక భాషా అనువాదంలో చేర్చాలి. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10153కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The term fever is used when the body feels abnormally warm or hot to the touch and/or an abnormally high temperature is recorded on a thermometer. Fever is a common symptom of infections, and it is often accompanied by other symptoms. In neonates, fever is a subtle sign that is not clearly apparent, and the mother or relatives may not notice it. Most communities / languages have a local term for fever, which should be included in the local language translation of the questionnaire. If the answer is "No/Don't know/Refused to say", go to Id10153.</span>`
- **Corrected Text:** `<span style="color:blue">శరీరాన్ని తాకినప్పుడు అసాధారణంగా వెచ్చగా లేదా వేడిగా అనిపించినప్పుడు మరియు/లేదా థర్మామీటర్‌లో అసాధారణంగా ఎక్కువ ఉష్ణోగ్రత నమోదైనప్పుడు జ్వరం అనే పదాన్ని ఉపయోగిస్తారు. జ్వరం అనేది ఇన్ఫెక్షన్ల యొక్క సాధారణ లక్షణం, మరియు ఇది తరచుగా ఇతర లక్షణాలతో కలిసి ఉంటుంది. నవజాత శిశువులలో జ్వరం అనేది ఒక స్పష్టంగా తెలియని సూక్ష్మమైన సంకేతం, తల్లి లేదా బంధువులు దీనిని గమనించకపోవచ్చు. చాలా సమాజాలు / భాషలలో జ్వరానికి స్థానిక పదం ఉంటుంది, దానిని ప్రశ్నావళి యొక్క స్థానిక భాషా అనువాదంలో చేర్చాలి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10153 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The word fever is used when the body feels abnormally warm or hot to touch and/or when an abnormally high temperature is recorded on a thermometer. Fever is a common symptom of infections, and it often accompanies other symptoms. In newborns, fever is a subtle sign that is not clearly apparent, and the mother or relatives may not notice it. Most communities / languages have a local term for fever, which should be included in the local language translation of the questionnaire. If the answer is "No/Don't know/Refused to answer", go to Id10153.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `Id10153` inside Telugu-script string; localize/transliterate into Telugu script.

### M315. `question / Id10153 / guidance_hint`
- **Item:** `question / Id10153 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Cough is a common symptom and very important sign of infections and other conditions of the respiratory system. Respiratory conditions such as pneumonia are sometimes present during terminal stages of other illnesses especially in the elderly, hence a positive response to this question can be found. Ask this question with care and double check a negative response, as this will lead to a skip of all other questions on cough. If there is a positive response for cough, care should be taken in following up closely with the subsequent questions characterising the cough.for Nenonates:this is asked because cough can be a sign of a lung infection or other health problem related to the throat or chest. Although cough may not be a prominent sign of disease in newborn infants, it can be recalled by the mother, and is a useful diagnostic sign.  If "NO/DK/Ref", skip to Id10159.</span>`
- **Previous Text:** `<span style="color:blue">దగ్గు అనేది శ్వాసకోశ ఇన్ఫెక్షన్లు మరియు ఇతర సమస్యలకు సాధారణ లక్షణం మరియు చాలా ముఖ్యమైన సంకేతం. ఇతర అనారోగ్యాల చివరి దశలలో, ముఖ్యంగా వృద్ధులలో న్యుమోనియా వంటి శ్వాసకోశ సమస్యలు కొన్నిసార్లు ఉంటాయి, కాబట్టి ఈ ప్రశ్నకు అవును అనే సమాధానం రావచ్చు. ఈ ప్రశ్నను జాగ్రత్తగా అడగండి మరియు కాదు అనే సమాధానం వస్తే మళ్ళీ నిర్ధారించుకోండి, ఎందుకంటే కాదు అని చెబితే దగ్గుకు సంబంధించిన మిగతా ప్రశ్నలన్నీ దాటవేయబడతాయి. దగ్గు ఉంది అని సమాధానం వస్తే, దగ్గు స్వభావాన్ని వివరించే తదుపరి ప్రశ్నలను జాగ్రత్తగా అడగాలి. నవజాత శిశువుల కోసం: ఊపిరితిత్తుల ఇన్ఫెక్షన్ లేదా గొంతు లేదా ఛాతీకి సంబంధించిన ఇతర ఆరోగ్య సమస్యలకు దగ్గు ఒక సంకేతం కావచ్చు కాబట్టి ఇది అడగబడుతుంది. నవజాత శిశువులలో దగ్గు అనేది జబ్బు యొక్క ముఖ్యమైన సంకేతంగా కనిపించకపోవచ్చు, కానీ తల్లి దానిని గుర్తుచేసుకోగలదు, మరియు ఇది రోగ నిర్ధారణకు ఉపయోగకరమైన సంకేతం. "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10159 కు వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Cough is a common symptom and a very important sign of respiratory infections and other problems. In the final stages of other illnesses, especially in elderly people, respiratory problems such as pneumonia are sometimes present, so a 'Yes' answer may come for this question. Ask this question carefully and re-confirm if a 'No' answer is given, because if they say 'No', all remaining questions related to cough will be skipped. If the answer is that cough was present, the follow-up questions describing the nature of the cough must be asked carefully. For neonates: Because cough can be a sign of lung infection or other health problems related to the throat or chest, this is asked. In neonates, cough might not appear as a prominent sign of illness, however the mother can recall it, and it is a useful sign for diagnosis. If "No/Don't know/Refused to say", go to Id10159.</span>`
- **Corrected Text:** `<span style="color:blue">దగ్గు అనేది శ్వాసకోశ ఇన్ఫెక్షన్లు మరియు ఇతర సమస్యలకు సాధారణ లక్షణం మరియు చాలా ముఖ్యమైన సంకేతం. ఇతర అనారోగ్యాల చివరి దశలలో, ముఖ్యంగా వృద్ధులలో న్యుమోనియా వంటి శ్వాసకోశ సమస్యలు కొన్నిసార్లు ఉంటాయి, కాబట్టి ఈ ప్రశ్నకు అవును అనే సమాధానం రావచ్చు. ఈ ప్రశ్నను జాగ్రత్తగా అడగండి మరియు లేదు అనే సమాధానం వస్తే మళ్ళీ నిర్ధారించుకోండి, ఎందుకంటే లేదు అని చెబితే దగ్గుకు సంబంధించిన మిగతా ప్రశ్నలన్నీ దాటవేయబడతాయి. దగ్గు ఉంది అని సమాధానం వస్తే, దగ్గు స్వభావాన్ని వివరించే తదుపరి ప్రశ్నలను జాగ్రత్తగా అడగాలి. నవజాత శిశువుల కోసం: ఊపిరితిత్తుల ఇన్ఫెక్షన్ లేదా గొంతు లేదా ఛాతీకి సంబంధించిన ఇతర ఆరోగ్య సమస్యలకు దగ్గు ఒక సంకేతం కావచ్చు కాబట్టి ఇది అడగబడుతుంది. నవజాత శిశువులలో దగ్గు అనేది జబ్బు యొక్క ముఖ్యమైన సంకేతంగా కనిపించకపోవచ్చు, కానీ తల్లి దానిని గుర్తుచేసుకోగలదు, మరియు ఇది రోగ నిర్ధారణకు ఉపయోగకరమైన సంకేతం. "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10159 కు వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Cough is a common symptom and a very important sign of respiratory infections and other problems. In the final stages of other illnesses, especially in older people, respiratory problems like pneumonia are sometimes present, so the answer to this question may be yes. Ask this question carefully and confirm again if the answer is no, because saying no will skip all remaining questions related to cough. If the answer is that cough was present, the follow-up questions describing the nature of the cough must be asked carefully. For newborns: This is asked because cough can be a sign of lung infection or other health problems related to the throat or chest. In newborns, cough may not appear as an important sign of illness, but the mother can recall it, and it is a useful sign for diagnosis. If "No/Don't know/Refused to answer", go to Id10159.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M316. `question / Id10171 / guidance_hint`
- **Item:** `question / Id10171 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">In advanced stages of heart failure, or COPD, breathlessness even occurs when lying flat, and often interferes with sleep. In many instances, the person sleeps in a propped up position with several pillows to support the back and neck. Ask whether the deceased was breathless while lying flat during the final illness, and record the response.</span>`
- **Previous Text:** `<span style="color:blue">గుండె వైఫల్యం లేదా COPD (తీవ్రమైన ఊపిరితిత్తుల జబ్బు) ముదిరిన దశలలో, నిటారుగా పడుకున్నప్పుడు కూడా శ్వాస ఆడకపోవడం జరుగుతుంది, మరియు ఇది తరచుగా నిద్రకు ఆటంకం కలిగిస్తుంది. అనేక సందర్భాల్లో, ఆ వ్యక్తి వెన్ను మరియు మెడకు ఆసరాగా అనేక దిండ్లు పెట్టుకుని పైకి లేచి కూర్చున్న భంగిమలో పడుకుంటారు. చివరి అనారోగ్యం సమయంలో మరణించిన వ్యక్తి నిటారుగా పడుకున్నప్పుడు శ్వాస ఆడక ఇబ్బంది పడ్డారా అని అడిగి, సమాధానాన్ని నమోదు చేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In advanced stages of heart failure or COPD (severe lung disease), breathlessness even when lying flat occurs, and this often disrupts sleep. In many cases, the person sleeps in a propped-up sitting posture placing several pillows supporting the back and neck. Ask whether the deceased person struggled with breathlessness when lying flat during the final illness, and record the answer.</span>`
- **Corrected Text:** `<span style="color:blue">గుండె వైఫల్యం లేదా దీర్ఘకాలిక అడ్డంకి శ్వాసకోశ జబ్బు (సీఓపీడీ — తీవ్రమైన ఊపిరితిత్తుల జబ్బు) ముదిరిన దశలలో, వెల్లకిలా (సమతలంగా) పడుకున్నప్పుడు కూడా శ్వాస ఆడకపోవడం జరుగుతుంది, మరియు ఇది తరచుగా నిద్రకు ఆటంకం కలిగిస్తుంది. అనేక సందర్భాల్లో, ఆ వ్యక్తి వెన్ను మరియు మెడకు ఆసరాగా అనేక దిండ్లు పెట్టుకుని పైకి లేచి కూర్చున్న భంగిమలో పడుకుంటారు. చివరి అనారోగ్యం సమయంలో మరణించిన వ్యక్తి వెల్లకిలా (సమతలంగా) పడుకున్నప్పుడు శ్వాస ఆడక ఇబ్బంది పడ్డారా అని అడిగి, సమాధానాన్ని నమోదు చేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In advanced stages of heart failure or chronic obstructive pulmonary disease (COPD — severe lung disease), shortness of breath occurs even when lying on the back (flat), and this often disturbs sleep. In many cases, the person sleeps in a sitting-up posture propped up with several pillows supporting the back and neck. Ask whether during the final illness the deceased person had difficulty breathing while lying on the back (flat), and record the answer.</span>`
- **Clinical / Verbal Autopsy Rationale:** Inaccurate posture word `'నిటారుగా పడుకున్నప్పుడు'` ('lying upright/erect') instead of `'వెల్లకిలా/సమతలంగా పడుకున్నప్పుడు'` ('lying flat'), plus retains raw `'COPD'`. Retains raw English/Latin token(s) `COPD` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Latin acronym 'COPD' retained (glossed in parentheses as 'తీవ్రమైన ఊపిరితిత్తుల జబ్బు'); note 'నిటారుగా పడుకున్నప్పుడు' uses 'నిటారుగా' (upright/straight) + 'పడుకున్నప్పుడు' (lying down) for lying flat.)

### M317. `question / Id10166 / guidance_hint`
- **Item:** `question / Id10166 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Fast breathing usually accompanies fever, and is one of the signs of pneumonia in neonates and children. This is a subtle sign, and may not be noticed to be independent of breathlessness or noisy breathing. This is usually a subjective observation of the respondent, so record the response as told, without further probing. Neonates and children if the response is "NO/DK/Ref", skip to Id10172. For ADULTS ONLY - if "NO/DK/Ref" skips to Id10173_a</span>`
- **Previous Text:** `<span style="color:blue">వేగంగా శ్వాస తీసుకోవడం సాధారణంగా జ్వరంతో పాటు వస్తుంది, మరియు ఇది నవజాత శిశువులు మరియు పిల్లలలో న్యుమోనియా లక్షణాలలో ఒకటి. ఇది ఒక సూక్ష్మమైన లక్షణం, ఆయాసం లేదా శబ్దంతో కూడిన శ్వాస కాకుండా ప్రత్యేకంగా గమనించబడకపోవచ్చు. ఇది సాధారణంగా సమాధానమిచ్చే వ్యక్తి యొక్క వ్యక్తిగత పరిశీలన, కాబట్టి మరింత లోతుగా అడగకుండా, చెప్పిన విధంగానే సమాధానాన్ని నమోదు చేయండి. నవజాత శిశువులు మరియు పిల్లల విషయంలో సమాధానం "NO/DK/Ref" అయితే, Id10172 కి వెళ్లండి. పెద్దలకు మాత్రమే - ఒకవేళ "NO/DK/Ref" అయితే Id10173_a కి వెళ్లండి</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Fast breathing usually accompanies fever, and it is one of the signs of pneumonia in neonates and children. It is a subtle sign, and might not be specifically noticed apart from breathlessness or noisy breathing. This is usually the personal observation of the respondent, so without probing deeper, record the answer as stated. For neonates and children, if the answer is "NO/DK/Ref", go to Id10172. For adults only - if "NO/DK/Ref" go to Id10173_a</span>`
- **Corrected Text:** `<span style="color:blue">వేగంగా శ్వాస తీసుకోవడం సాధారణంగా జ్వరంతో పాటు వస్తుంది, మరియు ఇది నవజాత శిశువులు మరియు పిల్లలలో న్యుమోనియా లక్షణాలలో ఒకటి. ఇది ఒక సూక్ష్మమైన లక్షణం, ఆయాసం లేదా శబ్దంతో కూడిన శ్వాస కాకుండా ప్రత్యేకంగా గమనించబడకపోవచ్చు. ఇది సాధారణంగా సమాధానమిచ్చే వ్యక్తి యొక్క వ్యక్తిగత పరిశీలన, కాబట్టి మరింత లోతుగా అడగకుండా, చెప్పిన విధంగానే సమాధానాన్ని నమోదు చేయండి. నవజాత శిశువులు మరియు పిల్లల విషయంలో సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10172 కి వెళ్లండి. పెద్దలకు మాత్రమే - ఒకవేళ "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే Id10173_a కి వెళ్లండి</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Fast breathing usually comes along with fever, and it is one of the symptoms of pneumonia in newborns and children. This is a subtle symptom and may not be specifically noticed apart from breathlessness or noisy breathing. This is usually a personal observation of the respondent, so record the answer as stated without probing more deeply. In the case of newborns and children, if the answer is "No/Don't know/Refused to answer", go to Id10172. For adults only - if "No/Don't know/Refused to answer" go to Id10173_a</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `NO/DK/Ref` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English '"NO/DK/Ref"' retained twice in skip instructions.)

### M318. `question / Id10167_units / guidance_hint`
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
<span style="color:blue">సాధారణంగా న్యుమోనియా ఉన్నప్పుడు వేగంగా శ్వాస తీసుకునే సమయం చివరి అనారోగ్యం ఉన్న సమయంతో సమానంగా ఉంటుంది. 4 వారాల లోపు నుండి 11 సంవత్సరాల లోపు పిల్లల మరణం కోసం 2022 WHO VA ప్రశ్నావళిలో, సమాధానమిచ్చే వ్యక్తి చివరి అనారోగ్యం కంటే వేగంగా శ్వాస తీసుకునే సమయం ఎక్కువ కాలం ఉందని చెబితే, మీరు చివరి అనారోగ్యం సమయంలో వేగంగా శ్వాస తీసుకోవడం గురించి అడుగుతున్నారని స్పష్టం చేయండి. సమాధానాన్ని బట్టి సరైన ప్రమాణాన్ని ఎంచుకోండి - రోజులు లేదా నెలలు. సరైన సమాధానం 0–30 రోజులు లేదా 1–60 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువైతే, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులుగా పరిగణించండి. సాధారణంగా సమాధానం 60 నెలల కంటే తక్కువగా ఉంటుంది. ఇచ్చిన సమాధానం 60 నెలల కంటే ఎక్కువ ఉంటే, సమాధానాన్ని నిర్ధారించుకుని, "60" అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి వేగంగా శ్వాస తీసుకున్న సమయాన్ని సరిగ్గా గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా సరిపోయే విధంగా వివరాలు అడిగి నమోదు చేయండి. వేగంగా శ్వాస తీసుకోవడం:</span>
<span style="color:blue">● 2 వారాల కంటే తక్కువ ఉంటే - ఇంటర్వ్యూయర్ 13 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● కనీసం 2 వారాలు ఉంటే – ఇంటర్వ్యూయర్ 15 రోజులు అని నమోదు చేయాలి.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Usually in pneumonia the duration of fast breathing is similar to the duration of the final illness. In the 2022 WHO VA questionnaire for death of children from under 4 weeks to under 11 years, if the respondent states that the duration of fast breathing lasted longer than the final illness, clarify that you are asking about fast breathing during the final illness. Select the appropriate unit depending on the answer - days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Consider 1 week = 7 days. Usually the answer is less than 60 months. If the given answer is more than 60 months, confirm the answer and enter "60". If the respondent cannot properly recall the duration of fast breathing, probe and record in a medically appropriate manner. Fast breathing:</span>
<span style="color:blue">● If less than 2 weeks - interviewer should enter 13 days;</span>
<span style="color:blue">● If at least 2 weeks – interviewer should enter 15 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">సాధారణంగా న్యుమోనియా ఉన్నప్పుడు వేగంగా శ్వాస తీసుకునే సమయం చివరి అనారోగ్యం ఉన్న సమయంతో సమానంగా ఉంటుంది. 4 వారాల నుండి 11 సంవత్సరాల లోపు పిల్లల మరణం కోసం 2022 డబ్ల్యూహెచ్ఓ వెర్బల్ ఆటాప్సీ ప్రశ్నావళిలో, సమాధానమిచ్చే వ్యక్తి చివరి అనారోగ్యం కంటే వేగంగా శ్వాస తీసుకునే సమయం ఎక్కువ కాలం ఉందని చెబితే, మీరు చివరి అనారోగ్యం సమయంలో వేగంగా శ్వాస తీసుకోవడం గురించి అడుగుతున్నారని స్పష్టం చేయండి. సమాధానాన్ని బట్టి సరైన ప్రమాణాన్ని ఎంచుకోండి - రోజులు లేదా నెలలు. సరైన సమాధానం 0–30 రోజులు లేదా 1–60 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువైతే, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులుగా పరిగణించండి. సాధారణంగా సమాధానం 60 నెలల కంటే తక్కువగా ఉంటుంది. ఇచ్చిన సమాధానం 60 నెలల కంటే ఎక్కువ ఉంటే, సమాధానాన్ని నిర్ధారించుకుని, "60" అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి వేగంగా శ్వాస తీసుకున్న సమయాన్ని సరిగ్గా గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా సరిపోయే విధంగా వివరాలు అడిగి నమోదు చేయండి. వేగంగా శ్వాస తీసుకోవడం:</span>
<span style="color:blue">● 2 వారాల కంటే తక్కువ ఉంటే - ఇంటర్వ్యూయర్ 13 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● కనీసం 2 వారాలు ఉంటే – ఇంటర్వ్యూయర్ 15 రోజులు అని నమోదు చేయాలి.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Usually when pneumonia is present, the duration of fast breathing is equal to the duration of the final illness. In the 2022 WHO Verbal Autopsy questionnaire for death of a child aged from 4 weeks to under 11 years, if the respondent states that the duration of fast breathing was longer than the final illness, clarify that you are asking about fast breathing during the final illness. Choose the appropriate unit depending on the answer - days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Consider 1 week = 7 days. Usually the answer is less than 60 months. If the given answer is more than 60 months, confirm the answer and enter "60". If the respondent cannot accurately recall the duration of fast breathing, probe and record in a clinically appropriate manner. Fast breathing:</span>
<span style="color:blue">● If less than 2 weeks - interviewer should enter 13 days;</span>
<span style="color:blue">● If at least 2 weeks – interviewer should enter 15 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Inverted child lower age bound in WHO boilerplate + raw Latin: `'4 వారాల లోపు నుండి 11 సంవత్సరాల లోపు'` literally says 'from UNDER 4 weeks to under 11 years' instead of `'4 వారాల నుండి 11 సంవత్సరాల లోపు'`, and retains raw `'WHO VA'`. Retains raw English/Latin token(s) `WHO, VA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Check age range: '4 వారాల లోపు నుండి 11 సంవత్సరాల లోపు' literally says 'from UNDER 4 weeks to under 11 years' (child VA module is normally 4 weeks to 11 years, i.e., 4 వారాల నుండి, NOT 4 వారాల లోపు!). Also Latin 'WHO VA' retained.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M319. `question / Id10173_nc / guidance_hint`
- **Item:** `question / Id10173_nc / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">VA interviewers should be aware of and be able to describe and/or demonstrate these examples of difficulty in breathing which produce abnormal sounds, and record the response accordingly. These include a whistling sound (commonly called wheezing). Other abnormal sounds produced during difficult breathing in neonates with respiratory illness are stridor (noisy while breathing in) and grunting (noisy while breathing out). Use audio files if available. Demonstrate the three different types of breathing and ask whether (s)he had any of them. Select the relevant box.</span>`
- **Previous Text:** `<span style="color:blue">శ్వాస తీసుకోవడంలో ఇబ్బంది ఉన్నప్పుడు వచ్చే అసాధారణ శబ్దాల ఉదాహరణల గురించి VA ఇంటర్వ్యూయర్‌లకు తెలిసి ఉండాలి, వాటిని వివరించగలగాలి లేదా చేసి చూపించగలగాలి, సమాధానాన్ని తదనుగుణంగా నమోదు చేయాలి. వీటిలో ఈల వంటి శబ్దం (సాధారణంగా పిల్లికూతలు లేదా వీజింగ్ అని పిలుస్తారు) ఉంటుంది. శ్వాసకోశ అనారోగ్యం ఉన్న నవజాత శిశువులలో శ్వాస తీసుకోవడంలో ఇబ్బంది ఉన్నప్పుడు వచ్చే ఇతర అసాధారణ శబ్దాలు: స్ట్రైడర్ (శ్వాస లోపలికి తీసుకునేటప్పుడు శబ్దం రావడం) మరియు గ్రంటింగ్ (శ్వాస బయటకు వదిలేటప్పుడు మూలుగు శబ్దం రావడం). ఆడియో ఫైళ్లు అందుబాటులో ఉంటే ఉపయోగించండి. ఈ మూడు రకాల శ్వాస శబ్దాలను చేసి చూపించి, వారిలో వీటిలో ఏదైనా ఉందా అని అడగండి. సంబంధిత బాక్స్‌ను ఎంచుకోండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">VA interviewers must know examples of abnormal sounds that occur when there is difficulty breathing, be able to explain or demonstrate them, and record the answer accordingly. These include a whistling sound (commonly called 'పిల్లికూతలు' or wheezing). Other abnormal sounds occurring with difficulty breathing in neonates with respiratory illness are: stridor (sound coming when breathing in) and grunting (groaning/grunting sound coming when breathing out). Use audio files if available. Demonstrate these three types of breathing sounds and ask whether any of these were present in them. Select the relevant box.</span>`
- **Corrected Text:** `<span style="color:blue">శ్వాస తీసుకోవడంలో ఇబ్బంది ఉన్నప్పుడు వచ్చే అసాధారణ శబ్దాల ఉదాహరణల గురించి వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్‌లకు తెలిసి ఉండాలి, వాటిని వివరించగలగాలి లేదా చేసి చూపించగలగాలి, సమాధానాన్ని తదనుగుణంగా నమోదు చేయాలి. వీటిలో ఈల వంటి శబ్దం (సాధారణంగా పిల్లికూతలు లేదా వీజింగ్ అని పిలుస్తారు) ఉంటుంది. శ్వాసకోశ అనారోగ్యం ఉన్న నవజాత శిశువులలో శ్వాస తీసుకోవడంలో ఇబ్బంది ఉన్నప్పుడు వచ్చే ఇతర అసాధారణ శబ్దాలు: స్ట్రైడర్ (శ్వాస లోపలికి తీసుకునేటప్పుడు శబ్దం రావడం) మరియు గ్రంటింగ్ (శ్వాస బయటకు వదిలేటప్పుడు మూలుగు శబ్దం రావడం). ఆడియో ఫైళ్లు అందుబాటులో ఉంటే ఉపయోగించండి. ఈ మూడు రకాల శ్వాస శబ్దాలను చేసి చూపించి, వారిలో వీటిలో ఏదైనా ఉందా అని అడగండి. సంబంధిత బాక్స్‌ను ఎంచుకోండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Verbal autopsy interviewers should know examples of abnormal sounds that occur during difficulty breathing, be able to describe or demonstrate them, and record the answer accordingly. These include a whistling sound (commonly called pillikutalu or wheezing). Other abnormal sounds during difficulty breathing in newborns with respiratory illness are: stridor (a sound occurring when breathing in) and grunting (a groaning sound occurring when breathing out). Use audio files if available. Demonstrate these three types of breathing sounds and ask if they had any of these. Select the relevant box.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Latin 'VA' retained.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M320. `question / Id10173_a / guidance_hint`
- **Item:** `question / Id10173_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Wheezing is a whistling sound that comes from the chest while breathing out. The VA interviewer should be trained to demonstrate wheezing to the respondent. Play audio file if available. </span>`
- **Previous Text:** `<span style="color:blue">శ్వాసను బయటకు వదిలేటప్పుడు ఛాతీ నుండి వచ్చే ఈల వంటి శబ్దాన్ని పిల్లికూతలు (వీజింగ్) అంటారు. VA ఇంటర్వ్యూయర్ సమాధానమిచ్చే వ్యక్తికి వీజింగ్ శబ్దాన్ని చేసి చూపించడంలో శిక్షణ పొంది ఉండాలి. ఆడియో ఫైల్ అందుబాటులో ఉంటే వినిపించండి. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">A whistling sound coming from the chest when breathing out is called wheezing (పిల్లికూతలు / wheezing). The VA interviewer must be trained in demonstrating the wheezing sound to the respondent. Play the audio file if available. </span>`
- **Corrected Text:** `<span style="color:blue">శ్వాసను బయటకు వదిలేటప్పుడు ఛాతీ నుండి వచ్చే ఈల వంటి శబ్దాన్ని పిల్లికూతలు (వీజింగ్) అంటారు. వెర్బల్ ఆటాప్సీ ఇంటర్వ్యూయర్ సమాధానమిచ్చే వ్యక్తికి వీజింగ్ శబ్దాన్ని చేసి చూపించడంలో శిక్షణ పొంది ఉండాలి. ఆడియో ఫైల్ అందుబాటులో ఉంటే వినిపించండి. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A whistling sound coming from the chest while breathing out is called wheezing (pillikutalu / wheezing). The verbal autopsy interviewer should be trained in demonstrating the wheezing sound to the respondent. Play the audio file if available. </span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `VA` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Latin 'VA' retained.)

### M321. `question / Id10174 / guidance_hint`
- **Item:** `question / Id10174 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Chest pain has many possible causes that fall into two major categories: cardiac and non-cardiac causes. This question aims to identify whether chest pain occurred during the illness preceding death, and to identify cardiac chest pain related to heart attack. Cardiac chest pain starts suddenly, is often very severe, lasts for about 30 minutes to an hour, and usually subsides only with medical attention. On the other hand, non-cardiac chest pain is less severe, is usually aggravated by breathing or coughing; and lasts several days. If necessary, clarify what is meant by chest pain according to the types above, and record the response accordingly. If "NO/DK/Ref", skip to Id10181.</span>`
- **Previous Text:** `<span style="color:blue">ఛాతీ నొప్పికి అనేక కారణాలు ఉండవచ్చు, ఇవి రెండు ప్రధాన రకాలుగా ఉంటాయి: గుండె సంబంధిత మరియు గుండె సంబంధితం కాని కారణాలు. మరణానికి ముందు ఉన్న అనారోగ్యం సమయంలో ఛాతీ నొప్పి వచ్చిందా లేదా మరియు గుండెపోటుకు సంబంధించిన గుండె నొప్పిని గుర్తించడం ఈ ప్రశ్న యొక్క ఉద్దేశం. గుండె సంబంధిత ఛాతీ నొప్పి అకస్మాత్తుగా మొదలవుతుంది, తరచుగా చాలా తీవ్రంగా ఉంటుంది, దాదాపు 30 నిమిషాల నుండి ఒక గంట వరకు ఉంటుంది, సాధారణంగా వైద్య చికిత్సతో మాత్రమే తగ్గుతుంది. మరోవైపు, గుండె సంబంధితం కాని ఛాతీ నొప్పి తక్కువ తీవ్రతతో ఉంటుంది, సాధారణంగా శ్వాస తీసుకున్నప్పుడు లేదా దగ్గినప్పుడు ఎక్కువవుతుంది; మరియు కొన్ని రోజుల పాటు ఉంటుంది. అవసరమైతే, పై రకాలను బట్టి ఛాతీ నొప్పి అంటే ఏమిటో స్పష్టం చేసి, తదనుగుణంగా సమాధానాన్ని నమోదు చేయండి. "లేదు/తెలియదు/తిరస్కరించారు" అయితే, Id10181 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Chest pain can have many causes, which fall into two main types: cardiac-related and non-cardiac causes. The purpose of this question is to determine whether chest pain occurred during the illness prior to death and to identify heart pain related to a heart attack. Cardiac-related chest pain starts suddenly, is often very severe, lasts from about 30 minutes to an hour, and usually subsides only with medical treatment. On the other hand, non-cardiac chest pain is of lesser intensity, usually worsens when breathing or coughing; and lasts for a few days. If necessary, clarify what chest pain means according to the above types, and record the answer accordingly. If "No/Don't know/Refused", go to Id10181.</span>`
- **Corrected Text:** `<span style="color:blue">ఛాతీ నొప్పికి అనేక కారణాలు ఉండవచ్చు, ఇవి రెండు ప్రధాన రకాలుగా ఉంటాయి: గుండె సంబంధిత మరియు గుండె సంబంధితం కాని కారణాలు. మరణానికి ముందు ఉన్న అనారోగ్యం సమయంలో ఛాతీ నొప్పి వచ్చిందా లేదా మరియు గుండెపోటుకు సంబంధించిన గుండె నొప్పిని గుర్తించడం ఈ ప్రశ్న యొక్క ఉద్దేశం. గుండె సంబంధిత ఛాతీ నొప్పి అకస్మాత్తుగా మొదలవుతుంది, తరచుగా చాలా తీవ్రంగా ఉంటుంది, దాదాపు 30 నిమిషాల నుండి ఒక గంట వరకు ఉంటుంది, సాధారణంగా వైద్య చికిత్సతో మాత్రమే తగ్గుతుంది. మరోవైపు, గుండె సంబంధితం కాని ఛాతీ నొప్పి తక్కువ తీవ్రతతో ఉంటుంది, సాధారణంగా శ్వాస తీసుకున్నప్పుడు లేదా దగ్గినప్పుడు ఎక్కువవుతుంది; మరియు కొన్ని రోజుల పాటు ఉంటుంది. అవసరమైతే, పై రకాలను బట్టి ఛాతీ నొప్పి అంటే ఏమిటో స్పష్టం చేసి, తదనుగుణంగా సమాధానాన్ని నమోదు చేయండి. "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10181 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">There can be many causes of chest pain, which are of two main types: cardiac (heart-related) and non-cardiac causes. The purpose of this question is to determine whether chest pain occurred during the illness preceding death and to identify heart pain related to a heart attack. Cardiac chest pain starts suddenly, is often very severe, lasts about 30 minutes to an hour, and usually subsides only with medical treatment. On the other hand, non-cardiac chest pain is less severe, usually worsens when breathing or coughing; and lasts for a few days. If necessary, clarify what chest pain means based on the above types, and record the answer accordingly. If "No/Don't know/Refused to answer", go to Id10181.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: uses rejected `'తిరస్కరించు'` instead of glossary `'నిరాకరించు'`.

### M322. `question / Id10176 / guidance_hint`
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
<span style="color:blue">గుండె జబ్బుతో వచ్చే ఛాతీ నొప్పి సాధారణంగా అకస్మాత్తుగా మొదలై తక్కువ సమయం మాత్రమే ఉంటుంది. ఇది తరచుగా మరణానికి ముందు 24 గంటల లోపు వస్తుంది. అయితే, గతంలో కూడా అకస్మాత్తుగా తీవ్రమైన ఛాతీ నొప్పి వచ్చి ఉండవచ్చు, లేదా మందులు వాడుతున్నప్పటికీ ఏదైనా శ్రమ చేసినప్పుడు దీర్ఘకాలిక ఛాతీ నొప్పి రావచ్చు. ఒకవేళ చాలాసార్లు అలా వచ్చి ఉంటే, మరణానికి ముందు చివరిసారి తీవ్రమైన ఛాతీ నొప్పి వచ్చిన సమయం నుండి వ్యవధిని నమోదు చేయండి. మరోవైపు, న్యుమోనియా వంటి ఛాతీ జబ్బు వల్ల వచ్చే నొప్పి చాలా రోజుల పాటు ఉండవచ్చు, ఇది శ్వాస తీసుకోవడంతో ముడిపడి ఉంటుంది మరియు అంత తీవ్రంగా ఉండదు. సమాధానాన్ని రోజుల సంఖ్యలో నమోదు చేయండి; 1 రోజు లేదా 24 గంటల కంటే తక్కువ ఉంటే, 0 రోజులు అని నమోదు చేయండి. రోజుల సంఖ్యను లెక్కించడానికి 1 వారం = 7 రోజులు అని తీసుకోండి. సమాధానమిచ్చే వ్యక్తి ఛాతీ నొప్పి ఎంతకాలం ఉందో ఖచ్చితంగా గుర్తుచేసుకోలేకపోతే, వివరాలు అడిగి తెలుసుకుని వైద్యపరంగా సరిపోయే సమాచారాన్ని నమోదు చేయండి. ఛాతీ నొప్పి ఉన్న సమయం: </span>
<span style="color:blue">● మరణానికి ముందు 3 రోజుల కంటే తక్కువ - ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి; </span>
<span style="color:blue">● మరణానికి ముందు కనీసం 3 రోజుల కంటే ఎక్కువ – ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి. </span>
<span style="color:blue">తెలియకపోతే, "99" అని నమోదు చేయండి. తిరస్కరిస్తే, "88" అని నమోదు చేయండి. సరైన సమాధానం 0 నుండి 99 మధ్య ఉంటుంది. ఒకవేళ సమాధానం 88 రోజులు అయితే, సమాధానం తిరస్కరించినట్లుగా ఆటోమేటిక్‌గా నమోదు కాకుండా ఉండటానికి దానికి బదులుగా “87” అని నమోదు చేయండి.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Chest pain from heart disease usually begins suddenly and lasts only a short time. It often occurs within 24 hours prior to death. However, sudden severe chest pain might also have occurred in the past, or chronic chest pain might occur upon exertion despite taking medication. If it occurred many times like that, record the duration from the last episode of severe chest pain prior to death. On the other hand, pain due to a chest disease like pneumonia may last for many days, is associated with breathing, and is not as severe. Record the answer in number of days; if less than 1 day or 24 hours, enter 0 days. Take 1 week = 7 days to calculate the number of days. If the respondent cannot recall exactly how long the chest pain lasted, probe for details and record medically appropriate information. Duration of chest pain: </span>
<span style="color:blue">● Less than 3 days before death - interviewer should enter 2 days; </span>
<span style="color:blue">● More than at least 3 days before death – interviewer should enter 4 days. </span>
<span style="color:blue">If unknown, enter "99". If refused, enter "88". A valid answer is between 0 and 99. If the answer is 88 days, enter “87” instead so that it is not automatically recorded as a refused answer.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">గుండె జబ్బుతో వచ్చే ఛాతీ నొప్పి సాధారణంగా అకస్మాత్తుగా మొదలై తక్కువ సమయం మాత్రమే ఉంటుంది. ఇది తరచుగా మరణానికి ముందు 24 గంటల లోపు వస్తుంది. అయితే, గతంలో కూడా అకస్మాత్తుగా తీవ్రమైన ఛాతీ నొప్పి వచ్చి ఉండవచ్చు, లేదా మందులు వాడుతున్నప్పటికీ ఏదైనా శ్రమ చేసినప్పుడు దీర్ఘకాలిక ఛాతీ నొప్పి రావచ్చు. ఒకవేళ చాలాసార్లు అలా వచ్చి ఉంటే, మరణానికి ముందు చివరిసారి తీవ్రమైన ఛాతీ నొప్పి వచ్చిన సమయం నుండి వ్యవధిని నమోదు చేయండి. మరోవైపు, న్యుమోనియా వంటి ఛాతీ జబ్బు వల్ల వచ్చే నొప్పి చాలా రోజుల పాటు ఉండవచ్చు, ఇది శ్వాస తీసుకోవడంతో ముడిపడి ఉంటుంది మరియు అంత తీవ్రంగా ఉండదు. సమాధానాన్ని రోజుల సంఖ్యలో నమోదు చేయండి; 1 రోజు లేదా 24 గంటల కంటే తక్కువ ఉంటే, 0 రోజులు అని నమోదు చేయండి. రోజుల సంఖ్యను లెక్కించడానికి 1 వారం = 7 రోజులు అని తీసుకోండి. సమాధానమిచ్చే వ్యక్తి ఛాతీ నొప్పి ఎంతకాలం ఉందో ఖచ్చితంగా గుర్తుచేసుకోలేకపోతే, వివరాలు అడిగి తెలుసుకుని వైద్యపరంగా సరిపోయే సమాచారాన్ని నమోదు చేయండి. ఛాతీ నొప్పి ఉన్న సమయం: </span>
<span style="color:blue">● మరణానికి ముందు 3 రోజుల కంటే తక్కువ - ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి; </span>
<span style="color:blue">● మరణానికి ముందు కనీసం 3 రోజులు (3 రోజులు లేదా అంతకంటే ఎక్కువ) – ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి. </span>
<span style="color:blue">తెలియకపోతే, "99" అని నమోదు చేయండి. నిరాకరిస్తే, "88" అని నమోదు చేయండి. సరైన సమాధానం 0 నుండి 99 మధ్య ఉంటుంది. ఒకవేళ సమాధానం 88 రోజులు అయితే, సమాధానం నిరాకరించినట్లుగా ఆటోమేటిక్‌గా నమోదు కాకుండా ఉండటానికి దానికి బదులుగా “87” అని నమోదు చేయండి.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Chest pain due to heart disease usually starts suddenly and lasts only a short time. It often occurs within 24 hours before death. However, sudden severe chest pain may also have occurred in the past, or chronic chest pain may occur upon exertion despite taking medication. If it occurred many times like that, record the duration from the last episode of severe chest pain before death. On the other hand, pain due to chest disease such as pneumonia may last for many days, is associated with breathing, and is not as severe. Record the answer in number of days; if less than 1 day or 24 hours, enter 0 days. Take 1 week = 7 days to calculate the number of days. If the respondent cannot accurately recall how long the chest pain lasted, probe and record clinically appropriate information. Duration of chest pain: </span>
<span style="color:blue">● Less than 3 days before death - interviewer should enter 2 days; </span>
<span style="color:blue">● At least 3 days (3 days or more) before death – interviewer should enter 4 days. </span>
<span style="color:blue">If unknown, enter "99". If refused, enter "88". A valid answer is between 0 and 99. If the answer is 88 days, enter “87” instead so that it is not automatically recorded as a refused answer.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Conflated comparator `'కనీసం 3 రోజుల కంటే ఎక్కువ'` ('at least more than 3 days') leaving exact 3 days ambiguous/excluded, plus uses glossary-violating `'తిరస్కరిస్తే'` instead of `'నిరాకరిస్తే'`. Option-quote / skip-clause / refuse-term mismatch: uses rejected `'తిరస్కరించు'` instead of glossary `'నిరాకరించు'`. (BT note: Note 'కనీసం 3 రోజుల కంటే ఎక్కువ' mixes 'at least 3 days' and 'more than 3 days' ('more than at least 3 days').) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M323. `question / Id10181 / guidance_hint`
- **Item:** `question / Id10181 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask the respondent about her/his understanding of what is diarrhoea (having more frequent loose or liquid stools than usual); if unclear or wrong, explain to the respondent that diarrhoea is the frequent passage of loose or watery stools, with or without blood. There may be local terms to describe it, if so include them in the local translated version of the questionnaire. If "NO/DK/Ref", skip to Id10186.</span>`
- **Previous Text:** `<span style="color:blue">విరేచనాలు అంటే ఏమిటో (సాధారణం కంటే ఎక్కువగా పల్చగా లేదా నీళ్ల విరేచనాలు కావడం) సమాధానమిచ్చే వ్యక్తికి ఎంతవరకు తెలుసో అడగండి; స్పష్టత లేకపోయినా లేదా తప్పుగా చెప్పినా, రక్తం పడినా లేదా పడకపోయినా పల్చగా లేదా నీళ్ల విరేచనాలు మాటిమాటికీ కావడాన్ని విరేచనాలు అంటారని సమాధానమిచ్చే వ్యక్తికి వివరించండి. దీనిని వివరించడానికి స్థానిక పదాలు ఉండవచ్చు, అలా ఉంటే వాటిని ప్రశ్నావళి స్థానిక అనువాదంలో చేర్చండి. ఒకవేళ "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10186కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask how well the respondent knows what diarrhoea means (passing loose or watery stools more frequently than usual); if unclear or stated wrongly, explain to the respondent that passing loose or watery stools repeatedly, whether with or without blood, is called diarrhoea. There may be local terms to describe this; if so, include them in the local translation of the questionnaire. If "No/Don't know/Refused to say", go to Id10186.</span>`
- **Corrected Text:** `<span style="color:blue">విరేచనాలు అంటే ఏమిటో (సాధారణం కంటే ఎక్కువగా పల్చగా లేదా నీళ్ల విరేచనాలు కావడం) సమాధానమిచ్చే వ్యక్తికి ఎంతవరకు తెలుసో అడగండి; స్పష్టత లేకపోయినా లేదా తప్పుగా చెప్పినా, రక్తం పడినా లేదా పడకపోయినా పల్చగా లేదా నీళ్ల విరేచనాలు మాటిమాటికీ కావడాన్ని విరేచనాలు అంటారని సమాధానమిచ్చే వ్యక్తికి వివరించండి. దీనిని వివరించడానికి స్థానిక పదాలు ఉండవచ్చు, అలా ఉంటే వాటిని ప్రశ్నావళి స్థానిక అనువాదంలో చేర్చండి. ఒకవేళ "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10186 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask how well the respondent knows what diarrhoea means (passing loose or watery stools more than usual); if unclear or stated incorrectly, explain to the respondent that frequent passing of loose or watery stools, with or without blood, is called diarrhoea. There may be local terms to describe this; if so, include them in the local translation of the questionnaire. If "No/Don't know/Refused to answer", go to Id10186.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `Id10186` inside Telugu-script string; localize/transliterate into Telugu script.

### M324. `question / Id10182_units / guidance_hint`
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
<span style="color:blue">మరణించిన వ్యక్తికి విరేచనాలు అయ్యాయని తెలిపినప్పుడు ఈ ప్రశ్న అడగాలి. ఇది వేర్వేరు వ్యవధుల్లో జరిగి ఉండవచ్చు; ఉదాహరణకు HIV/AIDS, దీర్ఘకాలిక పోషకాహార లోపం లేదా సీలియాక్ జబ్బు (coeliac disease - పేగులకు సంబంధించిన సమస్య) వంటి పరిస్థితుల్లో, ఆ వ్యక్తికి వారాలు లేదా నెలల తరబడి ఎక్కువ కాలం విరేచనాలు కావచ్చు. మరోవైపు, ఇది మరణం సంభవించడానికి ముందు వెంటనే వచ్చిన విరేచనాలు కూడా కావచ్చు. సమాధానాన్ని బట్టి సరైన కొలమానాన్ని ఎంచుకోండి – రోజులు లేదా నెలలు. చెల్లుబాటు అయ్యే సమాధానం 0–30 రోజులు లేదా 1–60 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువైతే, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులుగా పరిగణించండి. సాధారణంగా సమాధానం 60 నెలల కంటే తక్కువగా ఉంటుంది. ఇచ్చిన సమాధానం 60 నెలల కంటే ఎక్కువైతే, సమాధానాన్ని నిర్ధారించుకుని “60” అని నమోదు చేయండి. విరేచనాలు ఎంత కాలం అయ్యాయో సమాధానమిచ్చే వ్యక్తి కచ్చితంగా గుర్తుచేసుకోలేకపోతే, గుర్తుచేయడానికి సహాయపడి వైద్యపరంగా అవసరమైన సమాచారం ప్రకారం నమోదు చేయండి. విరేచనాలు: </span>
<span style="color:blue">● 2 వారాల కంటే తక్కువ ఉంటే - ఇంటర్వ్యూయర్ 13 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● 2 నుండి 4 వారాల వరకు ఉంటే – ఇంటర్వ్యూయర్ 15 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● 4 వారాల కంటే ఎక్కువ ఉంటే – ఇంటర్వ్యూయర్ 29 రోజులు అని నమోదు చేయాలి. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask this question when it is reported that the deceased person had diarrhoea. This might have occurred over varying durations; for example in conditions like HIV/AIDS, chronic malnutrition, or coeliac disease (coeliac disease - an intestinal problem), the person may have diarrhoea for a long period over weeks or months. On the other hand, it could also be acute diarrhoea occurring immediately prior to death. Select the appropriate unit based on the answer – days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Consider 1 week = 7 days. Usually the answer is less than 60 months. If the given answer is more than 60 months, confirm the answer and enter “60”. If the respondent cannot recall exactly how long the diarrhoea lasted, help prompt recall and record according to medically required information. Diarrhoea: </span>
<span style="color:blue">● If less than 2 weeks - interviewer should enter 13 days;</span>
<span style="color:blue">● If from 2 up to 4 weeks – interviewer should enter 15 days;</span>
<span style="color:blue">● If more than 4 weeks – interviewer should enter 29 days. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">మరణించిన వ్యక్తికి విరేచనాలు అయ్యాయని తెలిపినప్పుడు ఈ ప్రశ్న అడగాలి. ఇది వేర్వేరు వ్యవధుల్లో జరిగి ఉండవచ్చు; ఉదాహరణకు హెచ్‌ఐవి/ఎయిడ్స్, దీర్ఘకాలిక పోషకాహార లోపం లేదా సీలియాక్ జబ్బు (పేగులకు సంబంధించిన సమస్య) వంటి పరిస్థితుల్లో, ఆ వ్యక్తికి వారాలు లేదా నెలల తరబడి ఎక్కువ కాలం విరేచనాలు కావచ్చు. మరోవైపు, ఇది మరణం సంభవించడానికి ముందు వెంటనే వచ్చిన విరేచనాలు కూడా కావచ్చు. సమాధానాన్ని బట్టి సరైన కొలమానాన్ని ఎంచుకోండి – రోజులు లేదా నెలలు. చెల్లుబాటు అయ్యే సమాధానం 0–30 రోజులు లేదా 1–60 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువైతే, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులుగా పరిగణించండి. సాధారణంగా సమాధానం 60 నెలల కంటే తక్కువగా ఉంటుంది. ఇచ్చిన సమాధానం 60 నెలల కంటే ఎక్కువైతే, సమాధానాన్ని నిర్ధారించుకుని “60” అని నమోదు చేయండి. విరేచనాలు ఎంత కాలం అయ్యాయో సమాధానమిచ్చే వ్యక్తి కచ్చితంగా గుర్తుచేసుకోలేకపోతే, గుర్తుచేయడానికి సహాయపడి వైద్యపరంగా అవసరమైన సమాచారం ప్రకారం నమోదు చేయండి. విరేచనాలు: </span>
<span style="color:blue">● 2 వారాల కంటే తక్కువ ఉంటే - ఇంటర్వ్యూయర్ 13 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● 2 నుండి 4 వారాల వరకు ఉంటే – ఇంటర్వ్యూయర్ 15 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● 4 వారాల కంటే ఎక్కువ ఉంటే – ఇంటర్వ్యూయర్ 29 రోజులు అని నమోదు చేయాలి. </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question should be asked when it is reported that the deceased person had diarrhoea. This may have occurred over different durations; for example, in conditions such as HIV/AIDS, chronic malnutrition, or coeliac disease (a problem related to the intestines), the person may have prolonged diarrhoea for weeks or months. On the other hand, it could also be diarrhoea occurring immediately before death occurred. Select the appropriate unit depending on the answer – days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Consider 1 week = 7 days. Usually the answer is less than 60 months. If the given answer is more than 60 months, confirm the answer and enter “60”. If the respondent cannot accurately recall how long the diarrhoea lasted, help them recall and record according to clinically required information. Diarrhoea: </span>
<span style="color:blue">● If less than 2 weeks - interviewer should enter 13 days;</span>
<span style="color:blue">● If from 2 to 4 weeks – interviewer should enter 15 days;</span>
<span style="color:blue">● If more than 4 weeks – interviewer should enter 29 days. </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIV/AIDS, coeliac, disease` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Latin 'HIV/AIDS' and parenthetical 'coeliac disease' retained.)

### M325. `question / Id10184_units / guidance_hint`
- **Item:** `question / Id10184_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">This question is asked to specifically relate the episode of diarrhoea to the death. If acute diarrhoea (only a few days), record the number of days from onset to death. If chronic diarrhoea (recurrent episodes over several weeks), record the duration of the final episode. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 60 months. If the response given was greater than 60 months, confirm the response, and enter “60”. If the respondent can’t recall exactly the number of days, prompt and record according to what is medically relevant to capture. If the diarrhoea started:</span>
<span style="color:blue">● less than 3 days before death - interviewer to enter 2 days; </span>
<span style="color:blue">● started at least 3 days before death – interviewer to enter 4 days.</span>
~~~
- **Previous Text:** `<span style="color:blue">విరేచనాలు మరియు మరణం మధ్య ఉన్న సంబంధాన్ని ప్రత్యేకంగా తెలుసుకోవడానికి ఈ ప్రశ్న అడగబడుతుంది. తీవ్రమైన విరేచనాలు అయితే (కేవలం కొన్ని రోజులు మాత్రమే), అవి ప్రారంభమైనప్పటి నుండి మరణం వరకు ఉన్న రోజుల సంఖ్యను నమోదు చేయండి. దీర్ఘకాలిక విరేచనాలు అయితే (కొన్ని వారాల పాటు పదేపదే రావడం), చివరిసారి వచ్చిన వ్యవధిని నమోదు చేయండి. సమాధానాన్ని బట్టి సరైన యూనిట్‌ను ఎంచుకోండి – రోజులు లేదా నెలలు. సరైన సమాధానం 0–30 రోజులు లేదా 1–60 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువైతే, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులుగా లెక్కించండి. సాధారణంగా సమాధానం 60 నెలల కంటే తక్కువగా ఉంటుంది. ఒకవేళ ఇచ్చిన సమాధానం 60 నెలల కంటే ఎక్కువ ఉంటే, ఆ సమాధానాన్ని నిర్ధారించుకుని, “60” అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ఖచ్చితంగా ఎన్ని రోజులో గుర్తుతెచ్చుకోలేకపోతే, గుర్తుచేయడానికి సహాయం చేసి, వైద్యపరంగా అవసరమైన దానికి అనుగుణంగా నమోదు చేయండి. ఒకవేళ విరేచనాలు:</span>\n<span style="color:blue">● మరణానికి 3 రోజుల కంటే తక్కువ ముందు ప్రారంభమైతే - ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి; </span>\n<span style="color:blue">● మరణానికి కనీసం 3 రోజుల ముందు ప్రారంభమైతే – ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is asked specifically to find out the relationship between diarrhoea and death. If acute diarrhoea (only a few days), enter the number of days from when it started until death. If chronic diarrhoea (recurring over several weeks), enter the duration of the final episode. Select the appropriate unit depending on the answer – days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Calculate 1 week = 7 days. Usually the answer is less than 60 months. If the given answer is more than 60 months, confirm that answer and enter “60”. If the respondent cannot recall the exact number of days, help them recall and record according to what is medically required. If diarrhoea:</span>\n<span style="color:blue">● Started less than 3 days before death - interviewer should enter 2 days; </span>\n<span style="color:blue">● Started at least 3 days before death – interviewer should enter 4 days.</span>`
- **Corrected Text:**
~~~text
<span style="color:blue">విరేచనాలు మరియు మరణం మధ్య ఉన్న సంబంధాన్ని ప్రత్యేకంగా తెలుసుకోవడానికి ఈ ప్రశ్న అడగబడుతుంది. తీవ్రమైన విరేచనాలు అయితే (కేవలం కొన్ని రోజులు మాత్రమే), అవి ప్రారంభమైనప్పటి నుండి మరణం వరకు ఉన్న రోజుల సంఖ్యను నమోదు చేయండి. దీర్ఘకాలిక విరేచనాలు అయితే (కొన్ని వారాల పాటు పదేపదే రావడం), చివరిసారి వచ్చిన వ్యవధిని నమోదు చేయండి. సమాధానాన్ని బట్టి సరైన యూనిట్‌ను ఎంచుకోండి – రోజులు లేదా నెలలు. సరైన సమాధానం 0–30 రోజులు లేదా 1–60 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువైతే, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులుగా లెక్కించండి. సాధారణంగా సమాధానం 60 నెలల కంటే తక్కువగా ఉంటుంది. ఒకవేళ ఇచ్చిన సమాధానం 60 నెలల కంటే ఎక్కువ ఉంటే, ఆ సమాధానాన్ని నిర్ధారించుకుని, “60” అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ఖచ్చితంగా ఎన్ని రోజులో గుర్తుతెచ్చుకోలేకపోతే, గుర్తుచేయడానికి సహాయం చేసి, వైద్యపరంగా అవసరమైన దానికి అనుగుణంగా నమోదు చేయండి. ఒకవేళ విరేచనాలు:</span>
<span style="color:blue">● మరణానికి 3 రోజుల కంటే తక్కువ ముందు ప్రారంభమైతే - ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి; </span>
<span style="color:blue">● మరణానికి కనీసం 3 రోజుల ముందు ప్రారంభమైతే – ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question is asked specifically to find out the relationship between diarrhoea and death. If it was acute/severe diarrhoea (only a few days), record the number of days from when it started until death. If it was chronic diarrhoea (recurring over some weeks), record the duration of the last episode. Select the appropriate unit depending on the answer – days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Count 1 week = 7 days. Usually the answer is less than 60 months. If the given answer is more than 60 months, confirm that answer and enter “60”. If the respondent cannot accurately recall how many days, help them recall and record according to what is clinically required. If diarrhoea:</span>
<span style="color:blue">● Started less than 3 days before death - interviewer should enter 2 days; </span>
<span style="color:blue">● Started at least 3 days before death – interviewer should enter 4 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Literal two-character `'\\n'` escape sequence in text instead of real newlines between `<span>` blocks. (BT note: WARNING: Target contains literal two-character '\n' escape sequences between <span> tags instead of real newlines!)

### M326. `question / Id10188 / guidance_hint`
- **Item:** `question / Id10188 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Vomiting is a well-recognised symptom common to abdominal disease, but can occur in other conditions such as meningitis, urinary tract infection or other systemic infections. Its association with other symptoms can assist with identification of the cause of death. Neonates: if "NO/DK/Ref", skip to Id10275. For ADULTS and CHILDREN ONLY - if "NO/DK/Ref", skip to Id10194 </span>`
- **Previous Text:** `<span style="color:blue">వాంతులు అనేది కడుపు సంబంధిత జబ్బులలో సాధారణంగా కనిపించే లక్షణం, కానీ మెనింజైటిస్ (మెదడువాపు), మూత్ర సంబంధిత ఇన్ఫెక్షన్ లేదా ఇతర శరీర ఇన్ఫెక్షన్ల వంటి ఇతర పరిస్థితులలో కూడా రావచ్చు. ఇతర లక్షణాలతో దీని కలయిక మరణ కారణాన్ని గుర్తించడంలో సహాయపడుతుంది. నవజాత శిశువులు: "NO/DK/Ref" అయితే, Id10275కి వెళ్లండి. పెద్దలు మరియు పిల్లలకు మాత్రమే - "NO/DK/Ref" అయితే, Id10194కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Vomiting is a symptom commonly seen in stomach/gastrointestinal illnesses, however it can also occur in other conditions such as meningitis (brain inflammation), urinary infection, or other systemic infections. Its combination with other symptoms helps identify the cause of death. Neonates: If "NO/DK/Ref", go to Id10275. For adults and children only - if "NO/DK/Ref", go to Id10194.</span>`
- **Corrected Text:** `<span style="color:blue">వాంతులు అనేది కడుపు సంబంధిత జబ్బులలో సాధారణంగా కనిపించే లక్షణం, కానీ మెనింజైటిస్ (మెదడువాపు), మూత్ర సంబంధిత ఇన్ఫెక్షన్ లేదా ఇతర శరీర ఇన్ఫెక్షన్ల వంటి ఇతర పరిస్థితులలో కూడా రావచ్చు. ఇతర లక్షణాలతో దీని కలయిక మరణ కారణాన్ని గుర్తించడంలో సహాయపడుతుంది. నవజాత శిశువులు: "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10275 కి వెళ్లండి. పెద్దలు మరియు పిల్లలకు మాత్రమే - "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10194 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Vomiting is a symptom commonly seen in stomach-related illnesses, but it can also occur in other conditions such as meningitis (brain inflammation), urinary infection, or other systemic/body infections. Its combination with other symptoms helps identify the cause of death. Newborns: If "No/Don't know/Refused to answer", go to Id10275. For adults and children only - if "No/Don't know/Refused to answer", go to Id10194.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `NO/DK/Ref, Id10275, Id10194` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English '"NO/DK/Ref"' retained twice in skip instructions.)

### M327. `question / Id10190_units / guidance_hint`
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
<span style="color:blue">ఈ లక్షణానికి సంభావ్య కారణంతో ఉన్న సంబంధాన్ని అర్థం చేసుకోవడానికి, ఎన్ని రోజుల పాటు వాంతులు అయ్యాయో తెలుసుకోవడం ఉపయోగకరంగా ఉంటుంది. సమాధానాన్ని బట్టి సరైన యూనిట్ (రోజులు లేదా నెలలు) ఎంచుకోండి. సరైన సమాధానం 0–30 రోజులు లేదా 1–60 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువ ఉంటే, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులు అని తీసుకోండి. సాధారణంగా వచ్చే సమాధానం 60 నెలల లోపు ఉంటుంది. ఇచ్చిన సమాధానం 60 నెలల కంటే ఎక్కువ ఉంటే, సమాధానాన్ని నిర్ధారించుకుని, “60” అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ఖచ్చితమైన రోజుల సంఖ్యను గుర్తుకు తెచ్చుకోలేకపోతే, అడిగి తెలుసుకుని నమోదు చేయండి. వాంతులు ఇలా కొనసాగితే:</span>
<span style="color:blue">● 3 రోజుల కంటే తక్కువ ఉంటే - ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● 3 రోజుల కంటే ఎక్కువ ఉంటే – ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">To understand the relationship of this symptom with a potential cause, it is useful to know for how many days vomiting occurred. Select the appropriate unit (days or months) depending on the answer. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Take 1 week = 7 days. Usually the answer received is under 60 months. If the given answer is more than 60 months, confirm the answer and enter “60”. If the respondent cannot recall the exact number of days, probe and record. If vomiting continued as follows:</span>
<span style="color:blue">● If less than 3 days - interviewer should enter 2 days;</span>
<span style="color:blue">● If more than 3 days – interviewer should enter 4 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ఈ లక్షణానికి సంభావ్య కారణంతో ఉన్న సంబంధాన్ని అర్థం చేసుకోవడానికి, ఎన్ని రోజుల పాటు వాంతులు అయ్యాయో తెలుసుకోవడం ఉపయోగకరంగా ఉంటుంది. సమాధానాన్ని బట్టి సరైన యూనిట్ (రోజులు లేదా నెలలు) ఎంచుకోండి. సరైన సమాధానం 0–30 రోజులు లేదా 1–60 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువ ఉంటే, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులు అని తీసుకోండి. సాధారణంగా వచ్చే సమాధానం 60 నెలల లోపు ఉంటుంది. ఇచ్చిన సమాధానం 60 నెలల కంటే ఎక్కువ ఉంటే, సమాధానాన్ని నిర్ధారించుకుని, “60” అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ఖచ్చితమైన రోజుల సంఖ్యను గుర్తుకు తెచ్చుకోలేకపోతే, అడిగి తెలుసుకుని నమోదు చేయండి. వాంతులు ఇలా కొనసాగితే:</span>
<span style="color:blue">● 3 రోజుల కంటే తక్కువ ఉంటే - ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● కనీసం 3 రోజులు (3 రోజులు లేదా అంతకంటే ఎక్కువ) ఉంటే – ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">To understand the relationship of this symptom with a possible cause, it is useful to know for how many days vomiting occurred. Select the appropriate unit (days or months) depending on the answer. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Take 1 week = 7 days. Usually the answer obtained is under 60 months. If the given answer is more than 60 months, confirm the answer and enter “60”. If the respondent cannot recall the exact number of days, probe and record. If vomiting continued like this:</span>
<span style="color:blue">● If less than 3 days - interviewer should enter 2 days;</span>
<span style="color:blue">● If at least 3 days (3 days or more) – interviewer should enter 4 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'3 రోజుల కంటే తక్కువ'` (<3 days) vs `'3 రోజుల కంటే ఎక్కువ'` (>3 days), leaving exact 3 days orphaned; align upper branch to `'కనీసం 3 రోజులు'` (>=3 days). (BT note: Note boundary: '< 3 days' vs '> 3 days' ('3 రోజుల కంటే ఎక్కువ ఉంటే' omits exact 3 days if original had 'at least 3 days').)

### M328. `question / Id10194 / guidance_hint`
- **Item:** `question / Id10194 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The presence of abdominal pain can give an indication as to the nature of the abdominal condition, and could also have led to an attempt to seek medical care or relief for the pain. In some instances, the pain of a heart attack may be felt or described as an acute pain in the upper abdomen. In general, this question focuses on the presence of a sudden onset  of abdominal pain. There may be a local term to describe it. Ensure that the local term is included in the ttranslated version of the questionnaire, and use the local term to probe. If the response is "NO/DK/Ref", skip to Id10200.</span>`
- **Previous Text:** `<span style="color:blue">పొట్ట నొప్పి ఉండటం అనేది పొట్ట సమస్య యొక్క స్వభావాన్ని తెలియజేస్తుంది, మరియు నొప్పి నుండి ఉపశమనం కోసం లేదా వైద్య సహాయం తీసుకోవడానికి ప్రయత్నించేలా చేసి ఉండవచ్చు. కొన్ని సందర్భాల్లో, గుండెపోటు నొప్పి పై పొట్టలో తీవ్రమైన నొప్పిగా అనిపించవచ్చు లేదా చెప్పబడవచ్చు. సాధారణంగా, ఈ ప్రశ్న అకస్మాత్తుగా మొదలయ్యే పొట్ట నొప్పిపై దృష్టి పెడుతుంది. దీనిని వివరించడానికి స్థానిక పదం ఉండవచ్చు. ప్రశ్నావళి యొక్క అనువాదంలో స్థానిక పదం చేర్చబడిందని నిర్ధారించుకోండి మరియు అడిగి తెలుసుకోవడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి. సమాధానం "లేదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10200 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The presence of abdominal pain indicates the nature of an abdominal problem, and may have prompted attempts to get pain relief or seek medical help. In some cases, heart attack pain may be felt or reported as severe pain in the upper abdomen. Generally, this question focuses on abdominal pain that begins suddenly. There may be a local term to describe this. Ensure the local term is included in the translation of the questionnaire and use that local term to probe. If the answer is "No/Don't know/Refused to say", go to Id10200.</span>`
- **Corrected Text:** `<span style="color:blue">పొట్ట నొప్పి ఉండటం అనేది పొట్ట సమస్య యొక్క స్వభావాన్ని తెలియజేస్తుంది, మరియు నొప్పి నుండి ఉపశమనం కోసం లేదా వైద్య సహాయం తీసుకోవడానికి ప్రయత్నించేలా చేసి ఉండవచ్చు. కొన్ని సందర్భాల్లో, గుండెపోటు నొప్పి పై పొట్టలో తీవ్రమైన నొప్పిగా అనిపించవచ్చు లేదా చెప్పబడవచ్చు. సాధారణంగా, ఈ ప్రశ్న అకస్మాత్తుగా మొదలయ్యే పొట్ట నొప్పిపై దృష్టి పెడుతుంది. దీనిని వివరించడానికి స్థానిక పదం ఉండవచ్చు. ప్రశ్నావళి యొక్క అనువాదంలో స్థానిక పదం చేర్చబడిందని నిర్ధారించుకోండి మరియు అడిగి తెలుసుకోవడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10200 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The presence of abdominal/stomach pain indicates the nature of the abdominal problem, and may have prompted attempts to seek pain relief or medical help. In some cases, heart attack pain may be felt or reported as severe pain in the upper abdomen. Generally, this question focuses on abdominal pain that starts suddenly. There may be a local term to describe this. Make sure the local term is included in the translation of the questionnaire and use that local term to probe. If the answer is "No/Don't know/Refused to answer", go to Id10200.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M329. `question / Id10200 / guidance_hint`
- **Item:** `question / Id10200 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Certain diseases (most commonly liver failure) cause an accumulation of fluid in the abdomen, and this results in an increase in the size of the abdomen making it unusually prominent and protruding. Also, in case of intestinal obstruction, there could be an accumulation of gas and other intestinal contents, but this is very rare, as compared to the accumulation of fluid. This increase in size of the abdomen is often observed and recalled by relatives of deceased. If "NO/DK/Ref", skip to Id10204.</span>`
- **Previous Text:** `<span style="color:blue">కొన్ని వ్యాధుల వల్ల (ముఖ్యంగా కాలేయం (లివర్) పనిచేయకపోవడం వల్ల) పొట్టలో నీరు చేరుతుంది, దీనివల్ల పొట్ట పరిమాణం పెరిగి, అసాధారణంగా ముందుకు ఉబ్బి కనిపిస్తుంది. అలాగే, ప్రేగుల్లో అడ్డంకి ఏర్పడినప్పుడు గ్యాస్ మరియు ఇతర వ్యర్థాలు పేరుకుపోవచ్చు, కానీ నీరు చేరడంతో పోలిస్తే ఇది చాలా అరుదు. పొట్ట పరిమాణంలో ఈ పెరుగుదలను మరణించిన వ్యక్తి యొక్క బంధువులు సాధారణంగా గమనించి గుర్తుచేసుకోగలరు. ఒకవేళ "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10204 కు వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Due to certain diseases (especially due to liver failure), fluid accumulates in the abdomen, causing the abdomen to increase in size and appear abnormally distended forward. Likewise, gas and other wastes may accumulate when an intestinal obstruction occurs, though this is much rarer compared to fluid accumulation. Relatives of the deceased person can usually notice and recall this increase in abdominal size. If "No/Don't know/Refused to say", go to Id10204.</span>`
- **Corrected Text:** `<span style="color:blue">కొన్ని వ్యాధుల వల్ల (ముఖ్యంగా కాలేయం (లివర్) పనిచేయకపోవడం వల్ల) పొట్టలో నీరు చేరుతుంది, దీనివల్ల పొట్ట పరిమాణం పెరిగి, అసాధారణంగా ముందుకు ఉబ్బి కనిపిస్తుంది. అలాగే, ప్రేగుల్లో అడ్డంకి ఏర్పడినప్పుడు గ్యాస్ మరియు ఇతర వ్యర్థాలు పేరుకుపోవచ్చు, కానీ నీరు చేరడంతో పోలిస్తే ఇది చాలా అరుదు. పొట్ట పరిమాణంలో ఈ పెరుగుదలను మరణించిన వ్యక్తి యొక్క బంధువులు సాధారణంగా గమనించి గుర్తుచేసుకోగలరు. ఒకవేళ "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10204 కు వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Due to certain diseases (especially liver failure), fluid/water accumulates in the abdomen, causing the size of the abdomen to increase and protrude abnormally forward. Also, gas and other waste may accumulate when there is an intestinal obstruction, but this is very rare compared to fluid accumulation. Relatives of the deceased person can usually notice and recall this increase in abdominal size. If "No/Don't know/Refused to answer", go to Id10204.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M330. `question / Id10204 / guidance_hint`
- **Item:** `question / Id10204 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Abdominal mass is a localized swelling or enlargement in one area of the abdomen. This may not be seen visibly by respondents, and may only be reported by the deceased to his relatives, as a sense of heaviness or discomfort. Often, there could have been an attempt to seek medical care, which could be recalled by relatives. In which case, there is potential for availability of a diagnosis which may be recalled by the respondent. If there is a positive response, probe carefully, and remember to come back to this issue during enquiry about health records in Section 9, and record all relevant details on health care access and diagnostic information in that section. If the answer is "NO/DK/Ref", skip to Id10207.</span>`
- **Previous Text:** `<span style="color:blue">పొట్టలో గడ్డ అంటే పొట్టలోని ఒక భాగంలో నిర్దిష్టంగా వచ్చే వాపు లేదా పరిమాణం పెరగడం. ఇది సమాధానమిచ్చే వ్యక్తికి పైకి కనిపించకపోవచ్చు, మరియు మరణించిన వ్యక్తి తన బంధువులకు పొట్టలో ఏదో బరువుగా లేదా అసౌకర్యంగా ఉన్నట్లు మాత్రమే చెప్పి ఉండవచ్చు. చాలాసార్లు, వైద్యం కోసం ప్రయత్నించి ఉండవచ్చు, ఆ విషయాన్ని బంధువులు గుర్తుచేసుకోగలరు. అలాంటప్పుడు, డాక్టర్ చెప్పిన వ్యాధి నిర్ధారణ వివరాలను సమాధానమిచ్చే వ్యక్తి గుర్తుచేసుకునే అవకాశం ఉంది. ఒకవేళ అవును అని సమాధానం వస్తే, జాగ్రత్తగా వివరాలు అడగండి, మరియు సెక్షన్ 9లో ఆరోగ్య రికార్డుల గురించి విచారించేటప్పుడు ఈ విషయం వద్దకు మళ్లీ వచ్చి, వైద్య చికిత్స మరియు రోగనిర్ధారణ సమాచారానికి సంబంధించిన అన్ని వివరాలను ఆ విభాగంలో నమోదు చేయాలని గుర్తుంచుకోండి. ఒకవేళ సమాధానం "లేదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10207 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">A lump in the abdomen means a localized swelling or enlargement occurring in one part of the abdomen. This might not be externally visible to the respondent, and the deceased might have only told relatives about feeling heaviness or discomfort inside the abdomen. Often, medical care might have been sought, which relatives can recall. In that case, the respondent is likely to recall the diagnosis details told by the doctor. If a 'Yes' answer is given, probe carefully for details, and remember to return to this point when inquiring about health records in Section 9 and record all details related to medical treatment and diagnostic information in that section. If the answer is "No/Don't know/Refused to say", go to Id10207.</span>`
- **Corrected Text:** `<span style="color:blue">పొట్టలో గడ్డ అంటే పొట్టలోని ఒక భాగంలో నిర్దిష్టంగా వచ్చే వాపు లేదా పరిమాణం పెరగడం. ఇది సమాధానమిచ్చే వ్యక్తికి పైకి కనిపించకపోవచ్చు, మరియు మరణించిన వ్యక్తి తన బంధువులకు పొట్టలో ఏదో బరువుగా లేదా అసౌకర్యంగా ఉన్నట్లు మాత్రమే చెప్పి ఉండవచ్చు. చాలాసార్లు, వైద్యం కోసం ప్రయత్నించి ఉండవచ్చు, ఆ విషయాన్ని బంధువులు గుర్తుచేసుకోగలరు. అలాంటప్పుడు, డాక్టర్ చెప్పిన వ్యాధి నిర్ధారణ వివరాలను సమాధానమిచ్చే వ్యక్తి గుర్తుచేసుకునే అవకాశం ఉంది. ఒకవేళ అవును అని సమాధానం వస్తే, జాగ్రత్తగా వివరాలు అడగండి, మరియు సెక్షన్ 9లో ఆరోగ్య రికార్డుల గురించి విచారించేటప్పుడు ఈ విషయం వద్దకు మళ్లీ వచ్చి, వైద్య చికిత్స మరియు రోగనిర్ధారణ సమాచారానికి సంబంధించిన అన్ని వివరాలను ఆ విభాగంలో నమోదు చేయాలని గుర్తుంచుకోండి. ఒకవేళ సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10207 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A lump/mass in the abdomen means a localized swelling or enlargement in one part of the abdomen. This may not be externally visible to the respondent, and the deceased person might only have told their relatives about feeling some heaviness or discomfort in the abdomen. Often, medical treatment may have been sought, which relatives can recall. In that case, the respondent is likely to remember the diagnosis details told by the doctor. If the answer is yes, probe carefully, and remember to return to this point when inquiring about health records in Section 9 and record all details related to medical treatment and diagnostic information in that section. If the answer is "No/Don't know/Refused to answer", go to Id10207.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M331. `question / Id10208 / guidance_hint`
- **Item:** `question / Id10208 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">A stiff neck is generally identified by the inability to bend the neck forward to touch the chin to the chest, or in difficulty in raising head from the pillow. It is an important feature of meningitis (a brain infection), particularly in children. This sign may not be easily observed or recalled by the respondent. For some, a stiff neck can also be reported as a painful neck. If required, clarify to the respondent the description as provided above, and record the response. If "NO/DK/Ref", skip to Id10212.</span>`
- **Previous Text:** `<span style="color:blue">మెడ పట్టేయడం అనేది సాధారణంగా గడ్డం ఛాతీకి తగిలేలా మెడను ముందుకు వంచలేకపోవడం లేదా దిండుపై నుండి తల ఎత్తడంలో ఇబ్బంది ఉండడం ద్వారా గుర్తించబడుతుంది. ఇది ముఖ్యంగా పిల్లలలో మెనింజైటిస్ (మెదడు ఇన్ఫెక్షన్) యొక్క ముఖ్యమైన లక్షణం. సమాధానమిచ్చే వ్యక్తి ఈ లక్షణాన్ని సులభంగా గమనించి ఉండకపోవచ్చు లేదా గుర్తుచేసుకోలేకపోవచ్చు. కొందరికి, మెడ పట్టేయడం అనేది మెడ నొప్పిగా కూడా చెప్పబడవచ్చు. అవసరమైతే, పైన వివరించిన విధంగా సమాధానమిచ్చే వ్యక్తికి స్పష్టం చేసి, సమాధానాన్ని నమోదు చేయండి. ఒకవేళ "కాదు/తెలియదు/సమాధానం నిరాకరణ" అయితే, Id10212కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Stiff neck is usually recognized by inability to bend the neck forward so the chin touches the chest or difficulty lifting the head off a pillow. This is an important sign of meningitis (brain infection), especially in children. The respondent might not have easily noticed or recalled this symptom. For some, stiff neck may also be reported as neck pain. If necessary, clarify to the respondent as explained above and record the answer. If "No/Don't know/Answer refused", go to Id10212.</span>`
- **Corrected Text:** `<span style="color:blue">మెడ పట్టేయడం అనేది సాధారణంగా గడ్డం ఛాతీకి తగిలేలా మెడను ముందుకు వంచలేకపోవడం లేదా దిండుపై నుండి తల ఎత్తడంలో ఇబ్బంది ఉండడం ద్వారా గుర్తించబడుతుంది. ఇది ముఖ్యంగా పిల్లలలో మెనింజైటిస్ (మెదడు ఇన్ఫెక్షన్) యొక్క ముఖ్యమైన లక్షణం. సమాధానమిచ్చే వ్యక్తి ఈ లక్షణాన్ని సులభంగా గమనించి ఉండకపోవచ్చు లేదా గుర్తుచేసుకోలేకపోవచ్చు. కొందరికి, మెడ పట్టేయడం అనేది మెడ నొప్పిగా కూడా చెప్పబడవచ్చు. అవసరమైతే, పైన వివరించిన విధంగా సమాధానమిచ్చే వ్యక్తికి స్పష్టం చేసి, సమాధానాన్ని నమోదు చేయండి. ఒకవేళ "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10212 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A stiff neck is usually identified by an inability to bend the neck forward so that the chin touches the chest, or difficulty lifting the head off a pillow. This is an important symptom of meningitis (brain infection), especially in children. The respondent may not have easily noticed or recalled this symptom. For some, a stiff neck may also be reported as neck pain. If necessary, clarify to the respondent as described above, and record the answer. If "No/Don't know/Refused to answer", go to Id10212.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `Id10212` inside Telugu-script string; localize/transliterate into Telugu script. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M332. `question / Id10209_units / guidance_hint`
- **Item:** `question / Id10209_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">A stiff neck is generally identified by the inability to bend the neck forward to touch the chin to the chest, or in difficulty in raising head from the pillow. It is an important feature of meningitis (a brain infection), particularly in children. This sign may not be easily observed or recalled by the respondent. For some, a stiff neck can also be reported as a painful neck. If required, clarify to the respondent the description as provided above, and record the response. If "NO/DK/Ref", skip to Id10212.</span>`
- **Previous Text:** `<span style="color:blue">సాధారణంగా గడ్డం ఛాతీకి ఆనేలా మెడను ముందుకు వంచలేకపోవడం లేదా దిండు పైనుంచి తలను పైకి లేపడం కష్టంగా ఉండటం ద్వారా మెడ పట్టేయడాన్ని గుర్తిస్తారు. ఇది ముఖ్యంగా పిల్లలలో మెనింజైటిస్ (మెదడు ఇన్ఫెక్షన్) యొక్క ముఖ్యమైన లక్షణం. ఈ లక్షణాన్ని సమాధానమిచ్చే వ్యక్తి సులభంగా గమనించకపోవచ్చు లేదా గుర్తుచేసుకోలేకపోవచ్చు. కొందరిలో, మెడ పట్టేయడం అనేది మెడ నొప్పిగా కూడా చెప్పబడవచ్చు. అవసరమైతే, పైన వివరించిన విధంగా సమాధానమిచ్చే వ్యక్తికి స్పష్టతనిచ్చి, వారి సమాధానాన్ని నమోదు చేయండి. ఒకవేళ "NO/DK/Ref" అయితే, Id10212 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Stiff neck is usually recognized by inability to bend the neck forward so the chin touches the chest or difficulty lifting the head off a pillow. This is an important sign of meningitis (brain infection), especially in children. The respondent might not easily notice or recall this symptom. In some, stiff neck may also be reported as neck pain. If necessary, clarify to the respondent as explained above and record their answer. If "NO/DK/Ref", go to Id10212.</span>`
- **Corrected Text:** `<span style="color:blue">మరణానికి ముందు మెడ పట్టేయడం లేదా మెడ నొప్పి ఎంత కాలం ఉందో తెలుసుకోవడం ముఖ్యం. సమాధానాన్ని బట్టి సరైన యూనిట్‌ను ఎంచుకోండి – రోజులు లేదా నెలలు. సరైన సమాధానం 0–30 రోజులు లేదా 1–60 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువైతే, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులుగా తీసుకోండి. సాధారణంగా వచ్చే సమాధానం 60 నెలల కంటే తక్కువగా ఉంటుంది. ఇచ్చిన సమాధానం 60 నెలల కంటే ఎక్కువైతే, సమాధానాన్ని నిర్ధారించుకుని “60” అని నమోదు చేయండి. మెడ పట్టేయడం లేదా మెడ నొప్పి ఎంత కాలం ఉందో సమాధానమిచ్చే వ్యక్తి ఖచ్చితంగా గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా అవసరమైన సమాచారం ప్రకారం అడిగి నమోదు చేయండి. మెడ పట్టేయడం లేదా మెడ నొప్పి: ● 1 వారం కంటే తక్కువ ఉంటే - ఇంటర్వ్యూయర్ 6 రోజులు అని నమోదు చేయాలి; ● కనీసం 1 వారం ఉంటే – ఇంటర్వ్యూయర్ 8 రోజులు అని నమోదు చేయాలి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">It is important to know how long the stiff neck or neck pain lasted before death. Select the appropriate unit depending on the answer – days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Take 1 week = 7 days. Usually the answer obtained is less than 60 months. If the given answer is more than 60 months, confirm the answer and enter “60”. If the respondent cannot accurately recall how long the stiff neck or neck pain lasted, probe and record according to clinically required information. Stiff neck or neck pain: ● If less than 1 week - interviewer should enter 6 days; ● If at least 1 week – interviewer should enter 8 days.</span>`
- **Clinical / Verbal Autopsy Rationale:** Cross-pasted wrong question text + Rule #33 drift vs `Id10208|guidance_hint` + raw `'"NO/DK/Ref"'`: repeats `Id10208`'s stiff-neck definition and skip rule (`Id10212`) instead of `Id10209_units` unit/duration entry guidance (`0–30 రోజులు` / `1–60 నెలలు`). Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `NO/DK/Ref` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: WARNING: Content defect! Target text for Id10209_units (duration of stiff neck) is a duplicate translation of Id10208's guidance hint (definition + 'If "NO/DK/Ref", go to Id10212') rather than duration instructions! Also English '"NO/DK/Ref"' retained.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M333. `question / Id10212 / guidance_hint`
- **Item:** `question / Id10212 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">“Confusion” implies disorientation in person, time and space. During the terminal illness, the person may have episodes when they do not recognise people, or are unaware of their location (in hospital or at home); or may not be aware of the time, part of day, month etc. “Confusion” is sometimes associated with periodic agitated or restless behaviour, with no obvious reason. It is not the same as losing consciousness. In fact, there is no associated impairment of consciousness. “Confusion” is an important sign of chronic conditions causing dementia (e.g. Alzheimer’s disease; long term effect following paralysis; etc.). This question only pertains to long standing mental confusion lasting several months or years. Clarify these points with the respondent, and record the response accordingly. If "NO/DK/Ref", skip to Id10214.</span>`
- **Previous Text:** `<span style="color:blue">“గందరగోళం” అంటే మనుషులను, సమయాన్ని మరియు ప్రదేశాన్ని సరిగ్గా గుర్తించలేకపోవడం. చివరి అనారోగ్యం సమయంలో, ఆ వ్యక్తి మనుషులను గుర్తుపట్టలేకపోవడం, లేదా వారు ఎక్కడ ఉన్నారో (ఆసుపత్రిలో ఉన్నారా లేదా ఇంట్లో ఉన్నారా) తెలియకపోవడం; లేదా సమయం, పూట, నెల మొదలైనవి తెలియకపోవడం జరిగి ఉండవచ్చు. “గందరగోళం” అనేది కొన్నిసార్లు ఎటువంటి స్పష్టమైన కారణం లేకుండా అప్పుడప్పుడు ఆందోళనగా లేదా అసహనంగా ప్రవర్తించడంతో కూడి ఉంటుంది. ఇది స్పృహ కోల్పోవడం లాంటిది కాదు. నిజానికి, స్పృహలో ఎటువంటి లోపం ఉండదు. జ్ఞాపకశక్తి మందగించే దీర్ఘకాలిక సమస్యలలో “గందరగోళం” అనేది ఒక ముఖ్యమైన లక్షణం (ఉదాహరణకు అల్జీమర్స్ జబ్బు; పక్షవాతం వచ్చిన తర్వాత దీర్ఘకాలిక ప్రభావం; మొదలైనవి). ఈ ప్రశ్న కేవలం కొన్ని నెలలు లేదా సంవత్సరాల పాటు ఉండే దీర్ఘకాలిక మానసిక గందరగోళానికి మాత్రమే సంబంధించినది. ఈ విషయాలను సమాధానమిచ్చే వ్యక్తికి స్పష్టం చేసి, సమాధానాన్ని తదనుగుణంగా నమోదు చేయండి. "NO/DK/Ref" అయితే, Id10214 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">“Confusion” means inability to properly recognize people, time, and place. During the final illness, the person might have failed to recognize people, or not known where they were (whether in hospital or at home); or not known the time, time of day, month, etc. “Confusion” is sometimes accompanied by occasional anxious or agitated/restless behaviour without any clear reason. This is not like losing consciousness. In fact, there is no impairment of consciousness. “Confusion” is an important symptom in chronic conditions where memory declines (for example Alzheimer's disease; long-term effect after a stroke; etc.). This question pertains solely to chronic mental confusion lasting several months or years. Clarify these points to the respondent and record the answer accordingly. If "NO/DK/Ref", go to Id10214.</span>`
- **Corrected Text:** `<span style="color:blue">“గందరగోళం” అంటే మనుషులను, సమయాన్ని మరియు ప్రదేశాన్ని సరిగ్గా గుర్తించలేకపోవడం. చివరి అనారోగ్యం సమయంలో, ఆ వ్యక్తి మనుషులను గుర్తుపట్టలేకపోవడం, లేదా వారు ఎక్కడ ఉన్నారో (ఆసుపత్రిలో ఉన్నారా లేదా ఇంట్లో ఉన్నారా) తెలియకపోవడం; లేదా సమయం, పూట, నెల మొదలైనవి తెలియకపోవడం జరిగి ఉండవచ్చు. “గందరగోళం” అనేది కొన్నిసార్లు ఎటువంటి స్పష్టమైన కారణం లేకుండా అప్పుడప్పుడు ఆందోళనగా లేదా అసహనంగా ప్రవర్తించడంతో కూడి ఉంటుంది. ఇది స్పృహ కోల్పోవడం లాంటిది కాదు. నిజానికి, స్పృహలో ఎటువంటి లోపం ఉండదు. జ్ఞాపకశక్తి మందగించే దీర్ఘకాలిక సమస్యలలో “గందరగోళం” అనేది ఒక ముఖ్యమైన లక్షణం (ఉదాహరణకు అల్జీమర్స్ జబ్బు; పక్షవాతం వచ్చిన తర్వాత దీర్ఘకాలిక ప్రభావం; మొదలైనవి). ఈ ప్రశ్న కేవలం కొన్ని నెలలు లేదా సంవత్సరాల పాటు ఉండే దీర్ఘకాలిక మానసిక గందరగోళానికి మాత్రమే సంబంధించినది. ఈ విషయాలను సమాధానమిచ్చే వ్యక్తికి స్పష్టం చేసి, సమాధానాన్ని తదనుగుణంగా నమోదు చేయండి. "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10214 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">“Confusion” means not being able to properly recognize/orient to people, time, and place. During the final illness, the person may have been unable to recognize people, or not known where they were (whether in a hospital or at home); or not known the time, time of day, month, etc. “Confusion” is sometimes accompanied by occasional anxious or agitated/impatient behaviour for no apparent reason. This is not the same as losing consciousness. In fact, there is no loss of consciousness. “Confusion” is an important symptom in chronic conditions of declining memory (for example Alzheimer's disease; long-term effect after a stroke; etc.). This question pertains only to chronic mental confusion lasting for some months or years. Clarify these points to the respondent, and record the answer accordingly. If "No/Don't know/Refused to answer", go to Id10214.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `NO/DK/Ref` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English '"NO/DK/Ref"' retained.)

### M334. `question / Id10214 / guidance_hint`
- **Item:** `question / Id10214 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Unconsciousness means the complete inability to arouse the individual with no movement except for breathing. The individual does not respond even to physical stimuli including pain. Death due to any illness is usually preceded by a period of loss of consciousness. This series of questions is oriented toward identifying loss of consciousness as an important specific factor associated with the illness leading to death, usually indicating involvement of the brain. Sometimes there is some hesitation or uncertainty about this question. There may be a local term to describe unconsciousness. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to probe. If "NO/DK/Ref", skip to Id10220.</span>`
- **Previous Text:** `<span style="color:blue">స్పృహ తప్పడం అంటే శ్వాస తీసుకోవడం తప్ప మరే కదలిక లేకుండా ఆ వ్యక్తిని ఏమాత్రం లేపలేని స్థితి. ఆ వ్యక్తి నొప్పి సహా ఎటువంటి శారీరక స్పర్శలకు కూడా స్పందించరు. ఏదైనా అనారోగ్యం వల్ల మరణం సంభవించే ముందు సాధారణంగా స్పృహ కోల్పోయే సమయం ఉంటుంది. ఈ ప్రశ్నల శ్రేణి మరణానికి దారితీసే అనారోగ్యంతో సంబంధం ఉన్న ముఖ్యమైన నిర్దిష్ట అంశంగా స్పృహ తప్పడాన్ని గుర్తించడం కోసం ఉద్దేశించబడింది, ఇది సాధారణంగా మెదడుపై ప్రభావం పడినట్లు సూచిస్తుంది. కొన్నిసార్లు ఈ ప్రశ్న గురించి కొంత సందేహం లేదా అనిశ్చితి ఉండవచ్చు. స్పృహ తప్పడాన్ని వివరించడానికి ఒక స్థానిక పదం ఉండవచ్చు. ప్రశ్నావళి అనువాదంలో స్థానిక పదం చేర్చబడిందని నిర్ధారించుకోండి మరియు వివరాలు అడగడానికి స్థానిక పదాన్ని ఉపయోగించండి. ఒకవేళ "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10220 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Unconsciousness means a state in which the person cannot be roused at all, with no movement other than breathing. The person does not respond to any physical touch, including pain. Before death occurs from any illness, there is usually a period of unconsciousness. This series of questions is intended to identify unconsciousness as an important specific feature associated with the illness leading to death, usually indicating brain involvement. Sometimes there may be some doubt or uncertainty about this question. There may be a local term to describe unconsciousness. Ensure the local term is included in the questionnaire translation and use the local term to ask for details. If "No/Don't know/Refused to say", go to Id10220.</span>`
- **Corrected Text:** `<span style="color:blue">స్పృహ తప్పడం అంటే శ్వాస తీసుకోవడం తప్ప మరే కదలిక లేకుండా ఆ వ్యక్తిని ఏమాత్రం లేపలేని స్థితి. ఆ వ్యక్తి నొప్పి సహా ఎటువంటి శారీరక స్పర్శలకు కూడా స్పందించరు. ఏదైనా అనారోగ్యం వల్ల మరణం సంభవించే ముందు సాధారణంగా స్పృహ కోల్పోయే సమయం ఉంటుంది. ఈ ప్రశ్నల శ్రేణి మరణానికి దారితీసే అనారోగ్యంతో సంబంధం ఉన్న ముఖ్యమైన నిర్దిష్ట అంశంగా స్పృహ తప్పడాన్ని గుర్తించడం కోసం ఉద్దేశించబడింది, ఇది సాధారణంగా మెదడుపై ప్రభావం పడినట్లు సూచిస్తుంది. కొన్నిసార్లు ఈ ప్రశ్న గురించి కొంత సందేహం లేదా అనిశ్చితి ఉండవచ్చు. స్పృహ తప్పడాన్ని వివరించడానికి ఒక స్థానిక పదం ఉండవచ్చు. ప్రశ్నావళి అనువాదంలో స్థానిక పదం చేర్చబడిందని నిర్ధారించుకోండి మరియు వివరాలు అడగడానికి స్థానిక పదాన్ని ఉపయోగించండి. ఒకవేళ "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10220 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Unconsciousness means a state in which the person cannot be roused at all, with no movement other than breathing. The person does not respond to any physical stimuli/touches, including pain. Before death from any illness, there is usually a period of loss of consciousness. This series of questions is intended to identify unconsciousness as an important specific factor associated with the illness leading to death, usually indicating brain involvement. Sometimes there may be some doubt or uncertainty about this question. There may be a local term to describe unconsciousness. Make sure the local term is included in the translation of the questionnaire and use the local term to probe. If "No/Don't know/Refused to answer", go to Id10220.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M335. `question / Id10220 / guidance_hint`
- **Item:** `question / Id10220 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This question refers to convulsions that affect the whole body, i.e. both arms and both legs, with considerable jerking, and usually subsiding in unconsciousness. In other forms, convulsions affect only one or two limbs, or sometimes only affect the eyeballs/face/clenching or chattering of teeth etc. This question refers only to convulsions affecting the whole body, so clarify this aspect, and record the response accordingly. Convulsions are rapid twitching or jerking movements of parts of the limbs or sometimes entire limbs, which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements. Appearance of such fits is indicative of certain illnesses, including epilepsy, and other diseases which cause abnormal levels of chemicals in the blood which causes fits. If necessary, demonstrate the convulsive movements of limbs (and eyeballs), and record the response accordingly. If "NO/DK/Ref", skip to Id10223.</span>`
- **Previous Text:** `<span style="color:blue">ఈ ప్రశ్న మొత్తం శరీరాన్ని (అనగా రెండు చేతులు మరియు రెండు కాళ్లను) ప్రభావితం చేసే, శరీరం తీవ్రంగా కొట్టుకునేలా చేసి, సాధారణంగా స్పృహ తప్పడంతో తగ్గే మూర్ఛ (ఫిట్స్) గురించి అడుగుతుంది. ఇతర రకాల్లో, మూర్ఛ (ఫిట్స్) ఒకటి లేదా రెండు అవయవాలను మాత్రమే ప్రభావితం చేయవచ్చు, లేదా కొన్నిసార్లు కనుగుడ్లు/ముఖం/పళ్ళు కొరకడం లేదా పళ్ళు పటపటలాడటం వంటి వాటిని మాత్రమే ప్రభావితం చేయవచ్చు. ఈ ప్రశ్న మొత్తం శరీరాన్ని ప్రభావితం చేసే మూర్ఛ (ఫిట్స్) గురించి మాత్రమే అడుగుతుంది, కాబట్టి ఈ విషయాన్ని స్పష్టం చేసి, దానికి తగినట్లుగా సమాధానాన్ని నమోదు చేయండి. మూర్ఛ (ఫిట్స్) అంటే చేతులు, కాళ్ల భాగాలు లేదా కొన్నిసార్లు మొత్తం అవయవాలు వేగంగా కొట్టుకోవడం లేదా అదిరిపడటం, ఇవి తరచుగా స్పృహ తప్పడంతో తగ్గుతాయి. మూర్ఛకి సాధారణ వాడుక పదం ఫిట్స్, మరియు అలాంటి కదలికలకు తరచుగా స్థానిక పదం ఉంటుంది. అటువంటి ఫిట్స్ రావడం అనేది ఎపిలెప్సీ మరియు రక్తంలో రసాయనాల స్థాయిలు అసాధారణంగా మారడం వల్ల ఫిట్స్ కలిగించే ఇతర వ్యాధులతో సహా కొన్ని అనారోగ్యాలను సూచిస్తుంది. అవసరమైతే, చేతులు, కాళ్లు (మరియు కనుగుడ్ల) కదలికలను చేసి చూపించి, తదనుగుణంగా సమాధానాన్ని నమోదు చేయండి. "కాదు/తెలియదు/సమాధానం నిరాకరించారు" అయితే, Id10223 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question asks about convulsions (fits) affecting the whole body (i.e. both arms and both legs), causing the body to shake violently and usually subsiding with loss of consciousness. In other types, convulsions (fits) may affect only one or two limbs, or sometimes affect only eyeballs/face/biting teeth or clenching/chattering teeth. This question asks only about convulsions (fits) affecting the entire body, so clarify this and record the answer accordingly. Convulsions (fits) mean rapid jerking or twitching of parts of arms and legs or sometimes entire limbs, often subsiding with unconsciousness. The common colloquial term for convulsions is fits, and there is often a local term for such movements. Occurrence of such fits indicates certain illnesses including epilepsy and other diseases causing fits due to abnormal changes in chemical levels in the blood. If necessary, demonstrate movements of arms, legs (and eyeballs) and record the answer accordingly. If "No/Don't know/Refused to answer", go to Id10223.</span>`
- **Corrected Text:** `<span style="color:blue">ఈ ప్రశ్న మొత్తం శరీరాన్ని (అనగా రెండు చేతులు మరియు రెండు కాళ్లను) ప్రభావితం చేసే, శరీరం తీవ్రంగా కొట్టుకునేలా చేసి, సాధారణంగా దీనితో పాటు స్పృహ తప్పే మూర్ఛ (ఫిట్స్) గురించి అడుగుతుంది. ఇతర రకాల్లో, మూర్ఛ (ఫిట్స్) ఒకటి లేదా రెండు అవయవాలను మాత్రమే ప్రభావితం చేయవచ్చు, లేదా కొన్నిసార్లు కనుగుడ్లు/ముఖం/పళ్ళు కొరకడం లేదా పళ్ళు పటపటలాడటం వంటి వాటిని మాత్రమే ప్రభావితం చేయవచ్చు. ఈ ప్రశ్న మొత్తం శరీరాన్ని ప్రభావితం చేసే మూర్ఛ (ఫిట్స్) గురించి మాత్రమే అడుగుతుంది, కాబట్టి ఈ విషయాన్ని స్పష్టం చేసి, దానికి తగినట్లుగా సమాధానాన్ని నమోదు చేయండి. మూర్ఛ (ఫిట్స్) అంటే చేతులు, కాళ్ల భాగాలు లేదా కొన్నిసార్లు మొత్తం అవయవాలు వేగంగా కొట్టుకోవడం లేదా అదిరిపడటం, వీటితో పాటు తరచుగా స్పృహ తప్పడం జరుగుతుంది. మూర్ఛకి సాధారణ వాడుక పదం ఫిట్స్, మరియు అలాంటి కదలికలకు తరచుగా స్థానిక పదం ఉంటుంది. అటువంటి ఫిట్స్ రావడం అనేది మూర్ఛ వ్యాధి (ఎపిలెప్సీ) మరియు రక్తంలో రసాయనాల స్థాయిలు అసాధారణంగా మారడం వల్ల ఫిట్స్ కలిగించే ఇతర వ్యాధులతో సహా కొన్ని అనారోగ్యాలను సూచిస్తుంది. అవసరమైతే, చేతులు, కాళ్లు (మరియు కనుగుడ్ల) కదలికలను చేసి చూపించి, తదనుగుణంగా సమాధానాన్ని నమోదు చేయండి. "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10223 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question asks about convulsions (fits) that affect the whole body (that is, both arms and both legs), causing the body to jerk severely, and are usually accompanied by loss of consciousness. In other types, convulsions (fits) may affect only one or two limbs/organs, or sometimes may affect only things like eyeballs/face/biting teeth or grinding/chattering teeth. This question asks only about convulsions (fits) affecting the whole body, so clarify this matter and record the answer accordingly. Convulsions (fits) mean parts of the arms and legs or sometimes whole limbs jerking rapidly or twitching/startling, which are often accompanied by loss of consciousness. The common everyday term for convulsions is fits, and there is often a local term for such movements. Having such fits indicates certain illnesses, including convulsive disease (epilepsy) and other diseases that cause fits due to chemical levels in the blood changing abnormally. If necessary, demonstrate the movements of the arms, legs (and eyeballs), and record the answer accordingly. If "No/Don't know/Refused to answer", go to Id10223.</span>`
- **Clinical / Verbal Autopsy Rationale:** Clinically inverted seizure wording (`'స్పృహ తప్పడంతో తగ్గుతాయి'` / `'తగ్గుతుంది'` = 'subside with loss of consciousness') + option-quote mismatch (`'"కాదు"'` / `'"సమాధానం నిరాకరించారు"'`). Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.; Round 2: remove splice duplication 'ఇవి తరచుగా దీనితో పాటు తరచుగా' and gloss 'ఎపిలెప్సీ'. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M336. `question / Id10223 / guidance_hint`
- **Item:** `question / Id10223 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Explain to the respondent that urine problems refer to urinating a lot or not at all, and blood in the urine. This is a general question to identify if the deceased had any problems with urination. The key problems with urination that are related to specific causes of death are difficulty in passing urine, passing less or no urine for some period, increased frequency of urination, and passage of blood in the urine. Ask whether (s)he had any of these problems. If "NO/DK/Ref", skip to Id10230.</span>`
- **Previous Text:** `<span style="color:blue">మూత్ర సమస్యలు అంటే ఎక్కువగా మూత్రం రావడం లేదా అస్సలు రాకపోవడం, మరియు మూత్రంలో రక్తం పడటం అని సమాధానమిచ్చే వ్యక్తికి వివరించండి. మరణించిన వ్యక్తికి మూత్ర విసర్జనలో ఏవైనా సమస్యలు ఉన్నాయా అని గుర్తించడానికి ఇది ఒక సాధారణ ప్రశ్న. నిర్దిష్ట మరణం కారణాలకు సంబంధించిన ముఖ్యమైన మూత్ర సమస్యలు ఏమిటంటే: మూత్రం పోయడంలో ఇబ్బంది, కొంతకాలం పాటు తక్కువగా లేదా అస్సలు మూత్రం రాకపోవడం, మాటిమాటికీ మూత్రం రావడం మరియు మూత్రంలో రక్తం పడటం. వారికి ఈ సమస్యలలో ఏవైనా ఉన్నాయా అని అడగండి. "కాదు/తెలియదు/సమాధానం నిరాకరించారు" అయితే, Id10230 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Explain to the respondent that urinary problems mean passing excessive urine or none at all, and passing blood in the urine. This is a general question to identify whether the deceased person had any problems with urination. Important urinary problems related to specific causes of death are: difficulty passing urine, passing little or no urine for a period of time, passing urine very frequently, and passing blood in the urine. Ask whether they had any of these problems. If "No/Don't know/Refused to answer", go to Id10230.</span>`
- **Corrected Text:** `<span style="color:blue">మూత్ర సమస్యలు అంటే ఎక్కువగా మూత్రం రావడం లేదా అస్సలు రాకపోవడం, మరియు మూత్రంలో రక్తం పడటం అని సమాధానమిచ్చే వ్యక్తికి వివరించండి. మరణించిన వ్యక్తికి మూత్ర విసర్జనలో ఏవైనా సమస్యలు ఉన్నాయా అని గుర్తించడానికి ఇది ఒక సాధారణ ప్రశ్న. నిర్దిష్ట మరణం కారణాలకు సంబంధించిన ముఖ్యమైన మూత్ర సమస్యలు ఏమిటంటే: మూత్రం పోయడంలో ఇబ్బంది, కొంతకాలం పాటు తక్కువగా లేదా అస్సలు మూత్రం రాకపోవడం, మాటిమాటికీ మూత్రం రావడం మరియు మూత్రంలో రక్తం పడటం. వారికి ఈ సమస్యలలో ఏవైనా ఉన్నాయా అని అడగండి. "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10230 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Explain to the respondent that urine problems mean passing too much urine or none at all, and passing blood in the urine. This is a general question to identify whether the deceased person had any problems with urination. Important urinary problems related to specific causes of death are: difficulty passing urine, passing little or no urine for a period of time, frequent urination, and blood in the urine. Ask if they had any of these problems. If "No/Don't know/Refused to answer", go to Id10230.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.

### M337. `question / Id10230 / guidance_hint`
- **Item:** `question / Id10230 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">In certain conditions, particularly among the elderly and in diabetics, chronic, non healing ulcers appear on the foot. These ulcers are prone to becoming septic (see next question), and often keep enlarging in size, with poor chances of healing. Presence of such ulcers is a vital clue in the diagnosis of these conditions. This has considerable significance in the case of individuals with diabetes. If "NO/DK/Ref", skip to Id10227. </span>`
- **Previous Text:** `<span style="color:blue">కొన్ని పరిస్థితులలో, ముఖ్యంగా వృద్ధులలో మరియు మధుమేహం (షుగర్) ఉన్నవారిలో, కాలిపై దీర్ఘకాలికంగా మానని పుండ్లు వస్తాయి. ఈ పుండ్లు సెప్టిక్ అయ్యే ప్రమాదం ఉంది (తర్వాతి ప్రశ్న చూడండి), మరియు ఇవి తరచుగా పరిమాణంలో పెద్దవిగా మారుతూ, నయం అయ్యే అవకాశాలు తక్కువగా ఉంటాయి. అటువంటి పుండ్లు ఉండటం ఈ పరిస్థితులను గుర్తించడంలో ఒక ముఖ్యమైన ఆధారం. మధుమేహం (షుగర్) ఉన్నవారి విషయంలో దీనికి చాలా ప్రాముఖ్యత ఉంది. "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10227కి వెళ్ళండి. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In certain conditions, especially in elderly people and those with diabetes (sugar), chronic non-healing sores/ulcers develop on the foot. These sores carry a risk of becoming septic (see next question), and they often grow larger in size with low chances of healing. The presence of such sores is an important clue in identifying these conditions. This is of great significance in people with diabetes (sugar). If "No/Don't know/Refused to say", go to Id10227. </span>`
- **Corrected Text:** `<span style="color:blue">కొన్ని పరిస్థితులలో, ముఖ్యంగా వృద్ధులలో మరియు మధుమేహం (షుగర్) ఉన్నవారిలో, కాలిపై దీర్ఘకాలికంగా మానని పుండ్లు వస్తాయి. ఈ పుండ్లు సెప్టిక్ అయ్యే ప్రమాదం ఉంది (తర్వాతి ప్రశ్న చూడండి), మరియు ఇవి తరచుగా పరిమాణంలో పెద్దవిగా మారుతూ, నయం అయ్యే అవకాశాలు తక్కువగా ఉంటాయి. అటువంటి పుండ్లు ఉండటం ఈ పరిస్థితులను గుర్తించడంలో ఒక ముఖ్యమైన ఆధారం. మధుమేహం (షుగర్) ఉన్నవారి విషయంలో దీనికి చాలా ప్రాముఖ్యత ఉంది. "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10227 కి వెళ్ళండి. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In certain conditions, especially in elderly people and those with diabetes (sugar), chronic non-healing sores/ulcers occur on the foot/leg. These sores are at risk of becoming septic (see next question), and they often grow larger in size with low chances of healing. The presence of such sores is an important clue in identifying these conditions. This has great significance in people with diabetes (sugar). If "No/Don't know/Refused to answer", go to Id10227. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `Id10227` inside Telugu-script string; localize/transliterate into Telugu script.

### M338. `question / Id10232_units / guidance_hint`
- **Item:** `question / Id10232_units / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">The duration for which the infected ulcer was present on the foot indicates the severity of the condition, and its potential contribution among the factors causing death. Longer duration also indicates the difficulty in treating or controlling the underlying factors such as diabetes, hence also guiding the diagnosis of the underlying cause of death. Select the best unit according to the response – days or months. A valid response is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Use 1 week = 7 days. A likely response is less than 60 months. If the response given was greater than 60 months, confirm the response, and enter “60”. If the respondent can’t recall the duration, prompt and record according to what is medically relevant to capture. If the ulcer on the foot had pus:</span>
<span style="color:blue">● for less than 2 weeks - interviewer to enter 13 days;</span>
<span style="color:blue">● for at least 2 weeks – interviewer to enter 15 days</span>
~~~
- **Previous Text:** `<span style="color:blue">కాలిపై ఇన్ఫెక్షన్ ఉన్న పుండు ఎంత కాలం ఉందో అనే వ్యవధి ఆ పరిస్థితి యొక్క తీవ్రతను మరియు మరణానికి దారితీసిన అంశాలలో దాని పాత్రను సూచిస్తుంది. ఎక్కువ వ్యవధి ఉండటం మధుమేహం (షుగర్) వంటి మూల కారణాలను నియంత్రించడం లేదా చికిత్స చేయడంలో ఉన్న కష్టాన్ని కూడా సూచిస్తుంది, తద్వారా అంతర్లీన మరణ కారణం నిర్ధారణకు మార్గనిర్దేశం చేస్తుంది. సమాధానాన్ని బట్టి సరైన యూనిట్‌ను ఎంచుకోండి – రోజులు లేదా నెలలు. సరైన సమాధానం 0–30 రోజులు లేదా 1–60 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువ సమయానికి, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులుగా తీసుకోండి. రాగల సమాధానం 60 నెలల కంటే తక్కువగా ఉండవచ్చు. ఇచ్చిన సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని, “60” అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి సమయాన్ని గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా నమోదు చేయాల్సిన దానికి అనుగుణంగా అడిగి నమోదు చేయండి. కాలిపై ఉన్న పుండులో చీము:</span>\n<span style="color:blue">● 2 వారాల కంటే తక్కువ సమయం ఉంటే - ఇంటర్వ్యూయర్ 13 రోజులు అని నమోదు చేయాలి;</span>\n<span style="color:blue">● కనీసం 2 వారాలు ఉంటే – ఇంటర్వ్యూయర్ 15 రోజులు అని నమోదు చేయాలి</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The duration for how long an infected sore on the foot was present indicates the severity of that condition and its role among factors leading to death. A longer duration also indicates difficulty in controlling or treating root causes such as diabetes (sugar), thereby guiding determination of the underlying cause of death. Select the appropriate unit based on the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Take 1 week = 7 days. A plausible answer may be less than 60 months. If the given answer is more than 60 months, confirm the answer and enter “60”. If the respondent cannot recall the duration, probe and record according to what is medically required. Pus in the sore on the foot:</span>\n<span style="color:blue">● If less than 2 weeks - interviewer should enter 13 days;</span>\n<span style="color:blue">● If at least 2 weeks – interviewer should enter 15 days</span>`
- **Corrected Text:**
~~~text
<span style="color:blue">కాలిపై ఇన్ఫెక్షన్ ఉన్న పుండు ఎంత కాలం ఉందో అనే వ్యవధి ఆ పరిస్థితి యొక్క తీవ్రతను మరియు మరణానికి దారితీసిన అంశాలలో దాని పాత్రను సూచిస్తుంది. ఎక్కువ వ్యవధి ఉండటం మధుమేహం (షుగర్) వంటి మూల కారణాలను నియంత్రించడం లేదా చికిత్స చేయడంలో ఉన్న కష్టాన్ని కూడా సూచిస్తుంది, తద్వారా అంతర్లీన మరణ కారణం నిర్ధారణకు మార్గనిర్దేశం చేస్తుంది. సమాధానాన్ని బట్టి సరైన యూనిట్‌ను ఎంచుకోండి – రోజులు లేదా నెలలు. సరైన సమాధానం 0–30 రోజులు లేదా 1–60 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువ సమయానికి, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులుగా తీసుకోండి. రాగల సమాధానం 60 నెలల కంటే తక్కువగా ఉండవచ్చు. ఇచ్చిన సమాధానం 60 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని నిర్ధారించుకుని, “60” అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి సమయాన్ని గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా నమోదు చేయాల్సిన దానికి అనుగుణంగా అడిగి నమోదు చేయండి. కాలిపై ఉన్న పుండులో చీము:</span>
<span style="color:blue">● 2 వారాల కంటే తక్కువ సమయం ఉంటే - ఇంటర్వ్యూయర్ 13 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● కనీసం 2 వారాలు ఉంటే – ఇంటర్వ్యూయర్ 15 రోజులు అని నమోదు చేయాలి</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The duration of how long an infected sore on the foot/leg was present indicates the severity of that condition and its role among the factors leading to death. A longer duration also indicates difficulty in controlling or treating underlying causes such as diabetes (sugar), thereby guiding determination of the underlying cause of death. Select the appropriate unit depending on the answer – days or months. A valid answer is between 0–30 days or 1–60 months. For less than 1 day or 24 hours, enter “0” days. Take 1 week = 7 days. A plausible answer may be less than 60 months. If the given answer is more than 60 months, confirm the answer and enter “60”. If the respondent cannot recall the duration, probe and record according to what needs to be clinically recorded. Pus in the sore on the foot/leg:</span>
<span style="color:blue">● If less than 2 weeks - interviewer should enter 13 days;</span>
<span style="color:blue">● If at least 2 weeks – interviewer should enter 15 days</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Literal two-character `'\\n'` escape sequence in text instead of real newlines between `<span>` blocks. (BT note: WARNING: Target contains literal two-character '\n' escape sequences between <span> tags instead of real newlines!)

### M339. `question / Id10227 / guidance_hint`
- **Item:** `question / Id10227 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Disorders of the skin are sometimes observed during the illness preceding death. These could have been in the form of sores or ulcers, or blisters, or infected or “septic” wounds, and could be associated with chronic ill health. In adolescents and adults, they may initially appear as blisters or raised patches of skin with fluid in them. In adults/elderly, there may be pressure sores on the back as a result of a long-standing bed ridden state. Clarify these points with the respondent, and record the response accordingly. There may be local terms to describe it. Ensure that the local terms are included in the translated version of the questionnaire, and use the local terms to probe. If "NO/DK/Ref", skip to Id10233.</span>`
- **Previous Text:** `<span style="color:blue">మరణానికి ముందు అనారోగ్యం సమయంలో కొన్నిసార్లు చర్మ సమస్యలు కనిపిస్తాయి. ఇవి పుండ్లు లేదా అల్సర్లు, బొబ్బలు లేదా ఇన్‌ఫెక్షన్ ఉన్న లేదా “సెప్టిక్” అయిన గాయాల రూపంలో ఉండవచ్చు మరియు దీర్ఘకాలిక అనారోగ్యంతో సంబంధం కలిగి ఉండవచ్చు. యుక్తవయస్కులు మరియు పెద్దలలో, ఇవి మొదట బొబ్బలుగా లేదా నీరు చేరిన చర్మపు దద్దుర్లుగా కనిపించవచ్చు. పెద్దలు/వృద్ధులలో, ఎక్కువ కాలం మంచానికే పరిమితం కావడం వల్ల వీపుపై పడక పుండ్లు (ప్రెజర్ సోర్స్) ఏర్పడవచ్చు. సమాధానమిచ్చే వ్యక్తితో ఈ విషయాలను స్పష్టం చేసుకుని, సమాధానాన్ని తదనుగుణంగా నమోదు చేయండి. దీనిని వివరించడానికి స్థానిక పదాలు ఉండవచ్చు. ప్రశ్నావళి యొక్క అనువదించిన వెర్షన్‌లో స్థానిక పదాలు ఉండేలా చూసుకోండి మరియు ఆరా తీయడానికి స్థానిక పదాలను ఉపయోగించండి. "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10233 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Skin problems sometimes appear during the illness prior to death. These may be in the form of sores or ulcers, blisters, or infected or “septic” wounds, and may be associated with chronic illness. In adolescents and adults, these may first appear as blisters or fluid-filled skin rashes. In adults/elderly people, being confined to bed for a long time may cause bedsores (pressure sores) on the back. Clarify these points with the respondent and record the answer accordingly. There may be local terms to describe this. Ensure local terms are present in the translated version of the questionnaire and use local terms to probe. If "No/Don't know/Refused to say", go to Id10233.</span>`
- **Corrected Text:** `<span style="color:blue">మరణానికి ముందు అనారోగ్యం సమయంలో కొన్నిసార్లు చర్మ సమస్యలు కనిపిస్తాయి. ఇవి పుండ్లు లేదా అల్సర్లు, బొబ్బలు లేదా ఇన్‌ఫెక్షన్ ఉన్న లేదా “సెప్టిక్” అయిన గాయాల రూపంలో ఉండవచ్చు మరియు దీర్ఘకాలిక అనారోగ్యంతో సంబంధం కలిగి ఉండవచ్చు. యుక్తవయస్కులు మరియు పెద్దలలో, ఇవి మొదట బొబ్బలుగా లేదా నీరు చేరిన చర్మపు దద్దుర్లుగా కనిపించవచ్చు. పెద్దలు/వృద్ధులలో, ఎక్కువ కాలం మంచానికే పరిమితం కావడం వల్ల వీపుపై పడక పుండ్లు (ప్రెజర్ సోర్స్) ఏర్పడవచ్చు. సమాధానమిచ్చే వ్యక్తితో ఈ విషయాలను స్పష్టం చేసుకుని, సమాధానాన్ని తదనుగుణంగా నమోదు చేయండి. దీనిని వివరించడానికి స్థానిక పదాలు ఉండవచ్చు. ప్రశ్నావళి యొక్క అనువదించిన వెర్షన్‌లో స్థానిక పదాలు ఉండేలా చూసుకోండి మరియు ఆరా తీయడానికి స్థానిక పదాలను ఉపయోగించండి. "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10233 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Skin problems sometimes appear during the illness before death. These may be in the form of sores or ulcers, blisters, or infected or “septic” wounds, and may be associated with chronic illness. In adolescents and adults, these may first appear as blisters or fluid-filled skin rashes. In adults/elderly people, bedsores (pressure sores) may develop on the back due to being confined to bed for a long time. Clarify these points with the respondent and record the answer accordingly. There may be local terms to describe this. Make sure local terms are present in the translated version of the questionnaire and use local terms to probe. If "No/Don't know/Refused to answer", go to Id10233.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M340. `question / Id10233 / guidance_hint`
- **Item:** `question / Id10233 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">"Rash" is a skin abnormality that is not a cut or bruise. It usually appears as a collection of red spots on the skin, or sometimes as a red blotch or a patch on the skin. It is sometimes associated with irritation, itching or pain. There may be a local term to describe skin rash. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to probe. For Adult if "NO/DK/Ref", skip to Id10237. For Children if "NO/DK/Ref", skip to Id10238.</span>`
- **Previous Text:** `<span style="color:blue">"దద్దుర్లు" (Rash) అనేది చర్మంపై కోత లేదా దెబ్బ వల్ల వచ్చిన కందిపోవడం కాకుండా ఉండే ఒక అసాధారణ మార్పు. ఇది సాధారణంగా చర్మంపై ఎర్రటి మచ్చల గుంపులా లేదా కొన్నిసార్లు ఎర్రటి బొబ్బ లేదా చారలా కనిపిస్తుంది. దీనితో పాటు కొన్నిసార్లు చికాకు/మంట, దురద లేదా నొప్పి ఉండవచ్చు. చర్మంపై దద్దుర్లను వివరించడానికి స్థానిక పదం ఉండవచ్చు. ప్రశ్నావళి యొక్క అనువాదంలో స్థానిక పదం చేర్చబడిందని నిర్ధారించుకోండి మరియు ఆరా తీయడానికి స్థానిక పదాన్ని ఉపయోగించండి. పెద్దల విషయంలో "NO/DK/Ref" అయితే, Id10237 కి వెళ్లండి. పిల్లల విషయంలో "NO/DK/Ref" అయితే, Id10238 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">"Rash" (Rash) is an abnormal change on the skin other than bruising caused by a cut or blow. It usually appears as a cluster of red spots on the skin or sometimes as a red blister or streak. It may sometimes be accompanied by irritation/burning, itching, or pain. There may be a local term to describe skin rash. Ensure the local term is included in the translation of the questionnaire and use the local term to probe. For adults, if "NO/DK/Ref", go to Id10237. For children, if "NO/DK/Ref", go to Id10238.</span>`
- **Corrected Text:** `<span style="color:blue">"దద్దుర్లు" అనేది చర్మంపై కోత లేదా దెబ్బ వల్ల వచ్చిన కందిపోవడం కాకుండా ఉండే ఒక అసాధారణ మార్పు. ఇది సాధారణంగా చర్మంపై ఎర్రటి మచ్చల గుంపులా లేదా కొన్నిసార్లు ఎర్రటి బొబ్బ లేదా చారలా కనిపిస్తుంది. దీనితో పాటు కొన్నిసార్లు చికాకు/మంట, దురద లేదా నొప్పి ఉండవచ్చు. చర్మంపై దద్దుర్లను వివరించడానికి స్థానిక పదం ఉండవచ్చు. ప్రశ్నావళి యొక్క అనువాదంలో స్థానిక పదం చేర్చబడిందని నిర్ధారించుకోండి మరియు ఆరా తీయడానికి స్థానిక పదాన్ని ఉపయోగించండి. పెద్దల విషయంలో "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10237 కి వెళ్లండి. పిల్లల విషయంలో "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10238 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">A "rash" is an abnormal change on the skin other than a cut or a bruise from an injury. It usually appears as a cluster of red spots on the skin or sometimes as a red blister/welt or streak. It may sometimes be accompanied by irritation/burning, itching, or pain. There may be a local term to describe a skin rash. Make sure the local term is included in the translation of the questionnaire and use the local term to probe. In the case of adults, if "No/Don't know/Refused to answer", go to Id10237. In the case of children, if "No/Don't know/Refused to answer", go to Id10238.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `Rash, NO/DK/Ref` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical English '(Rash)' and '"NO/DK/Ref"' (twice) retained.)

### M341. `question / Id10235 / guidance_hint`
- **Item:** `question / Id10235 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:**
~~~text
<span style="color:blue">It is important to know where exactly the rash may be located on the body. This is because the location of the rash is characteristic for certain conditions, and could assist in diagnosing them. Also, this will help us know whether this problem was part of the illness that led to death. Check the appropriate boxes, multiple responses are allowed.</span>
<span style="color:blue">● “Trunk” refers to the chest/back/abdominal area </span>
<span style="color:blue">● “Extremities” refers to the arms and legs.</span>
~~~
- **Previous Text:**
~~~text
<span style="color:blue">శరీరంపై దద్దుర్లు ఖచ్చితంగా ఎక్కడ ఉన్నాయో తెలుసుకోవడం ముఖ్యం. ఎందుకంటే దద్దుర్లు ఉండే ప్రదేశం కొన్ని సమస్యలను గుర్తించడానికి సహాయపడుతుంది. అలాగే, ఈ సమస్య మరణానికి దారితీసిన అనారోగ్యంలో భాగమా కాదా అనేది తెలుసుకోవడానికి కూడా ఇది మాకు సహాయపడుతుంది. తగిన బాక్స్‌లను ఎంచుకోండి, ఒకటి కంటే ఎక్కువ సమాధానాలు ఇవ్వవచ్చు.</span>
<span style="color:blue">● “మొండెం (Trunk)” అంటే ఛాతీ/వీపు/పొట్ట భాగం </span>
<span style="color:blue">● “అవయవాలు (Extremities)” అంటే చేతులు మరియు కాళ్లు.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">It is important to know exactly where the rash was located on the body. This is because the location of the rash helps identify certain conditions. Also, it helps us find out whether this problem was part of the illness leading to death. Select the appropriate boxes; more than one answer may be given.</span>
<span style="color:blue">● “Trunk (Trunk)” means chest/back/abdomen area </span>
<span style="color:blue">● “Extremities (Extremities)” means arms and legs.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">శరీరంపై దద్దుర్లు ఖచ్చితంగా ఎక్కడ ఉన్నాయో తెలుసుకోవడం ముఖ్యం. ఎందుకంటే దద్దుర్లు ఉండే ప్రదేశం కొన్ని సమస్యలను గుర్తించడానికి సహాయపడుతుంది. అలాగే, ఈ సమస్య మరణానికి దారితీసిన అనారోగ్యంలో భాగమా కాదా అనేది తెలుసుకోవడానికి కూడా ఇది మాకు సహాయపడుతుంది. తగిన బాక్స్‌లను ఎంచుకోండి, ఒకటి కంటే ఎక్కువ సమాధానాలు ఇవ్వవచ్చు.</span>
<span style="color:blue">● “మొండెం” అంటే ఛాతీ/వీపు/పొట్ట భాగం </span>
<span style="color:blue">● “అవయవాలు” అంటే చేతులు మరియు కాళ్లు.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">It is important to know exactly where the rash was on the body. Because the location of the rash helps identify certain conditions. Also, this helps us know whether this problem was part of the illness that led to death or not. Select the appropriate boxes; more than one answer may be given.</span>
<span style="color:blue">● “Trunk” means the chest/back/abdomen area </span>
<span style="color:blue">● “Extremities/limbs” means arms and legs.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Trunk, Extremities` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical English '(Trunk)' and '(Extremities)' retained.)

### M342. `question / Id10243 / guidance_hint`
- **Item:** `question / Id10243 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Certain diseases are characteristically associated with rapid weight loss preceding death, which could be described as “becoming very thin and weak”, “developing sunken cheeks”, “clothes / belt becoming loose” etc. Weight loss of over 10% within 3 months or so is an important sign. Clarify these aspects with the respondent to confirm or exclude weight loss, and record the response accordingly. Irrespective of whether the response is "YES/NO/DK/Ref", the next question should be asked.</span>`
- **Previous Text:** `<span style="color:blue">కొన్ని వ్యాధులలో మరణానికి ముందు వేగంగా బరువు తగ్గడం జరుగుతుంది, దీనిని “చాలా సన్నబడి బలహీనపడటం”, “బుగ్గలు లోతుకు పోవడం”, “బట్టలు / బెల్ట్ వదులవడం” మొదలైనవిగా చెప్పవచ్చు. సుమారు 3 నెలల్లో 10% కంటే ఎక్కువ బరువు తగ్గడం ఒక ముఖ్యమైన సంకేతం. బరువు తగ్గడాన్ని నిర్ధారించడానికి లేదా కాదని తెలుసుకోవడానికి సమాధానమిచ్చే వ్యక్తితో ఈ విషయాలను స్పష్టం చేసుకోండి మరియు తదనుగుణంగా సమాధానాన్ని నమోదు చేయండి. సమాధానం "అవును/కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" ఏదైనాప్పటికీ, తర్వాతి ప్రశ్నను అడగాలి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Rapid weight loss prior to death occurs in certain diseases, which may be described as “becoming very thin and weak”, “cheeks sinking in”, “clothes / belt becoming loose”, etc. Losing more than 10% weight in about 3 months is an important sign. Clarify these points with the respondent to confirm or rule out weight loss, and record the answer accordingly. Whether the answer is "Yes/No/Don't know/Refused to say", the next question must be asked.</span>`
- **Corrected Text:** `<span style="color:blue">కొన్ని వ్యాధులలో మరణానికి ముందు వేగంగా బరువు తగ్గడం జరుగుతుంది, దీనిని “చాలా సన్నబడి బలహీనపడటం”, “బుగ్గలు లోతుకు పోవడం”, “బట్టలు / బెల్ట్ వదులవడం” మొదలైనవిగా చెప్పవచ్చు. సుమారు 3 నెలల్లో 10% కంటే ఎక్కువ బరువు తగ్గడం ఒక ముఖ్యమైన సంకేతం. బరువు తగ్గడాన్ని నిర్ధారించడానికి లేదా కాదని తెలుసుకోవడానికి సమాధానమిచ్చే వ్యక్తితో ఈ విషయాలను స్పష్టం చేసుకోండి మరియు తదనుగుణంగా సమాధానాన్ని నమోదు చేయండి. సమాధానం "అవును/లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" ఏదైనాప్పటికీ, తర్వాతి ప్రశ్నను అడగాలి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In certain diseases, rapid weight loss occurs before death, which may be described as “becoming very thin and weak/emaciated”, “cheeks becoming sunken”, “clothes / belt becoming loose”, etc. Losing more than 10% of weight in about 3 months is an important sign. Clarify these points with the respondent to confirm or rule out weight loss and record the answer accordingly. Regardless of whether the answer is "Yes/No/Don't know/Refused to answer", the next question must be asked.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: uses `'కాదు'` instead of `'లేదు'` in skip clause; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M343. `question / Id10247 / guidance_hint`
- **Item:** `question / Id10247 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Puffiness or swelling in the face is observed when there is accumulation of fluid (or water) particularly in the spaces / bags around the eyes, and other parts. Clarify with the respondent that puffiness of the face can include puffiness of the eye. This accumulation of fluid is an important diagnostic sign, particularly of kidney disease, but also in some hormonal disorders. It can be observed and recalled by respondents, if prominent. Such facial puffiness may be present with or without any fluid accumulation on other parts of the body such as the ankles or feet, as asked in a later question. If "NO/DK/Ref", skip to Id10249.</span>`
- **Previous Text:** `<span style="color:blue">ముఖ్యంగా కళ్ల చుట్టూ ఉండే భాగాలలో మరియు ఇతర చోట్ల ద్రవం (లేదా నీరు) చేరినప్పుడు ముఖం ఉబ్బడం లేదా వాపు కనిపిస్తుంది. ముఖం ఉబ్బడంలో కేవలం కళ్ల వాపు కూడా ఉండవచ్చని సమాధానమిచ్చే వ్యక్తికి స్పష్టం చేయండి. ఇలా నీరు చేరడం అనేది ముఖ్యంగా కిడ్నీ జబ్బును, అలాగే కొన్ని హార్మోన్ల సమస్యలను గుర్తించడానికి ముఖ్యమైన లక్షణం. ఇది స్పష్టంగా ఉంటే సమాధానమిచ్చే వ్యక్తులు గమనించి గుర్తుచేసుకోగలరు. తర్వాతి ప్రశ్నలో అడిగినట్లుగా, చీలమండలు లేదా పాదాలు వంటి శరీరంలోని ఇతర భాగాలలో నీరు చేరినా లేదా చేరకపోయినా ముఖంలో ఇటువంటి వాపు ఉండవచ్చు. సమాధానం "కాదు/తెలియదు/నిరాకరించారు" అయితే, Id10249 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Puffiness or swelling of the face appears when fluid (or water) accumulates, especially in areas around the eyes and elsewhere. Clarify to the respondent that facial puffiness may also include swelling of the eyes alone. Such fluid accumulation is an important sign particularly for identifying kidney disease, as well as certain hormonal problems. If prominent, respondents can notice and recall it. As asked in the next question, such swelling in the face may be present with or without fluid accumulation in other parts of the body such as ankles or feet. If the answer is "No/Don't know/Refused", go to Id10249.</span>`
- **Corrected Text:** `<span style="color:blue">ముఖ్యంగా కళ్ల చుట్టూ ఉండే భాగాలలో మరియు ఇతర చోట్ల ద్రవం (లేదా నీరు) చేరినప్పుడు ముఖం ఉబ్బడం లేదా వాపు కనిపిస్తుంది. ముఖం ఉబ్బడంలో కేవలం కళ్ల వాపు కూడా ఉండవచ్చని సమాధానమిచ్చే వ్యక్తికి స్పష్టం చేయండి. ఇలా నీరు చేరడం అనేది ముఖ్యంగా కిడ్నీ జబ్బును, అలాగే కొన్ని హార్మోన్ల సమస్యలను గుర్తించడానికి ముఖ్యమైన లక్షణం. ఇది స్పష్టంగా ఉంటే సమాధానమిచ్చే వ్యక్తులు గమనించి గుర్తుచేసుకోగలరు. తర్వాతి ప్రశ్నలో అడిగినట్లుగా, చీలమండలు లేదా పాదాలు వంటి శరీరంలోని ఇతర భాగాలలో నీరు చేరినా లేదా చేరకపోయినా ముఖంలో ఇటువంటి వాపు ఉండవచ్చు. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10249 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Puffiness or swelling of the face appears when fluid (or water) accumulates, especially in the areas around the eyes and elsewhere. Clarify to the respondent that facial puffiness may also consist of swelling of the eyes alone. Such fluid accumulation is an important sign for identifying kidney disease in particular, as well as certain hormonal problems. If prominent, respondents can notice and recall it. As asked in the next question, such swelling of the face may be present with or without fluid accumulation in other parts of the body such as the ankles or feet. If the answer is "No/Don't know/Refused to answer", go to Id10249.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.

### M344. `question / Id10249 / guidance_hint`
- **Item:** `question / Id10249 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Swollen feet, ankles and even legs may occur due to the accumulation of fluid in diseases of the heart and circulation, or kidney disease. Several diseases produce an imbalance in water regulation, resulting in its accumulation in the dependent parts of the body. Such accumulation most often appears as collection of fluid around the ankles, the presence of which could be recalled by respondents. If "NO/DK/Ref", skip to Id10252.</span>`
- **Previous Text:** `<span style="color:blue">గుండె మరియు రక్తప్రసరణ జబ్బులు లేదా కిడ్నీ జబ్బులలో నీరు చేరడం వల్ల పాదాలు, చీలమండలు మరియు కాళ్ళు కూడా వాపు రావచ్చు. అనేక జబ్బులు శరీరంలో నీటి సమతుల్యత దెబ్బతినేలా చేస్తాయి, దీనివల్ల శరీరంలోని దిగువ భాగాలలో నీరు పేరుకుపోతుంది. ఈ విధంగా నీరు చేరడం అనేది ఎక్కువగా చీలమండల చుట్టూ కనిపిస్తుంది, దీనిని సమాధానమిచ్చే వ్యక్తులు గుర్తుచేసుకోగలరు. ఒకవేళ "NO/DK/Ref" అయితే, Id10252 కి వెళ్ళండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Swelling of feet, ankles, and legs may also occur due to fluid accumulation in heart and circulatory diseases or kidney diseases. Many illnesses disrupt fluid balance in the body, causing fluid to accumulate in the lower parts of the body. Such fluid accumulation is seen mostly around the ankles, which respondents can recall. If "NO/DK/Ref", go to Id10252.</span>`
- **Corrected Text:** `<span style="color:blue">గుండె మరియు రక్తప్రసరణ జబ్బులు లేదా కిడ్నీ జబ్బులలో నీరు చేరడం వల్ల పాదాలు, చీలమండలు మరియు కాళ్ళు కూడా వాపు రావచ్చు. అనేక జబ్బులు శరీరంలో నీటి సమతుల్యత దెబ్బతినేలా చేస్తాయి, దీనివల్ల శరీరంలోని దిగువ భాగాలలో నీరు పేరుకుపోతుంది. ఈ విధంగా నీరు చేరడం అనేది ఎక్కువగా చీలమండల చుట్టూ కనిపిస్తుంది, దీనిని సమాధానమిచ్చే వ్యక్తులు గుర్తుచేసుకోగలరు. ఒకవేళ "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10252 కి వెళ్ళండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In heart and circulatory diseases or kidney diseases, feet, ankles, and legs may also swell due to fluid/water retention. Many illnesses disrupt the fluid balance in the body, causing water to accumulate in the lower parts of the body. Such fluid retention is mostly seen around the ankles, which respondents can recall. If "No/Don't know/Refused to answer", go to Id10252.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `NO/DK/Ref` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English '"NO/DK/Ref"' retained.)

### M345. `question / Id10250_units / guidance_hint`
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
<span style="color:blue">సమస్య యొక్క తీవ్రతను మరియు అది ఎంతకాలం నుండి ఉందో అర్థం చేసుకోవడానికి నీరు చేరిన (ద్రవం చేరిన) సమయం ఎంత అనేది ముఖ్యం. ముఖ్యంగా రోగి ఆ సమస్యకు చికిత్స తీసుకుంటున్నట్లయితే, ఇది అప్పుడప్పుడు వచ్చి తగ్గుతూ ఉండవచ్చు. జాగ్రత్తగా అడిగి తెలుసుకుని, చివరి అనారోగ్యం సమయంలో చీలమండల వాపు ఎన్ని రోజులు ఉందో నమోదు చేయండి. సమాధానాన్ని బట్టి సరైన ప్రమాణాన్ని ఎంచుకోండి – రోజులు లేదా నెలలు. చెల్లుబాటు అయ్యే సమాధానం 0–30 రోజులు లేదా 1–60 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువైతే, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులుగా తీసుకోండి. సాధారణంగా వచ్చే సమాధానం 60 నెలల కంటే తక్కువగా ఉంటుంది. ఒకవేళ ఇచ్చిన సమాధానం 60 నెలల కంటే ఎక్కువ ఉంటే, దాన్ని సరిచూసుకుని, “60” అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ఖచ్చితమైన సమయాన్ని గుర్తుచేసుకోలేకపోతే, గుర్తుచేస్తూ వైద్యపరంగా అవసరమైన సమాచారాన్ని నమోదు చేయండి. ఒకవేళ వాపు ఉన్న సమయం:</span>
<span style="color:blue">● 3 రోజుల కంటే తక్కువ ఉంటే - ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● 3 రోజుల కంటే ఎక్కువ ఉంటే – ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The duration of water accumulation (fluid accumulation) is important for understanding the severity of the condition and how long it had been present. Especially if the patient was taking treatment for that condition, it might appear and subside intermittently. Probe carefully and record how many days ankle swelling was present during the final illness. Select the appropriate unit depending on the answer – days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Take 1 week = 7 days. Usually the answer received is less than 60 months. If the given answer is more than 60 months, verify it and enter “60”. If the respondent cannot recall the exact duration, prompt and record medically required information. If the duration of swelling was:</span>
<span style="color:blue">● Less than 3 days - interviewer should enter 2 days;</span>
<span style="color:blue">● More than 3 days – interviewer should enter 4 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">సమస్య యొక్క తీవ్రతను మరియు అది ఎంతకాలం నుండి ఉందో అర్థం చేసుకోవడానికి నీరు చేరిన (ద్రవం చేరిన) సమయం ఎంత అనేది ముఖ్యం. ముఖ్యంగా రోగి ఆ సమస్యకు చికిత్స తీసుకుంటున్నట్లయితే, ఇది అప్పుడప్పుడు వచ్చి తగ్గుతూ ఉండవచ్చు. జాగ్రత్తగా అడిగి తెలుసుకుని, చివరి అనారోగ్యం సమయంలో చీలమండల వాపు ఎన్ని రోజులు ఉందో నమోదు చేయండి. సమాధానాన్ని బట్టి సరైన ప్రమాణాన్ని ఎంచుకోండి – రోజులు లేదా నెలలు. చెల్లుబాటు అయ్యే సమాధానం 0–30 రోజులు లేదా 1–60 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువైతే, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులుగా తీసుకోండి. సాధారణంగా వచ్చే సమాధానం 60 నెలల కంటే తక్కువగా ఉంటుంది. ఒకవేళ ఇచ్చిన సమాధానం 60 నెలల కంటే ఎక్కువ ఉంటే, దాన్ని సరిచూసుకుని, “60” అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ఖచ్చితమైన సమయాన్ని గుర్తుచేసుకోలేకపోతే, గుర్తుచేస్తూ వైద్యపరంగా అవసరమైన సమాచారాన్ని నమోదు చేయండి. ఒకవేళ వాపు ఉన్న సమయం:</span>
<span style="color:blue">● 3 రోజుల కంటే తక్కువ ఉంటే - ఇంటర్వ్యూయర్ 2 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● కనీసం 3 రోజులు (3 రోజులు లేదా అంతకంటే ఎక్కువ) ఉంటే – ఇంటర్వ్యూయర్ 4 రోజులు అని నమోదు చేయాలి.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The duration of fluid retention (water accumulation) is important to understand the severity of the problem and how long it has been present. Especially if the patient was receiving treatment for that problem, it may come and subside intermittently. Probe carefully and record for how many days ankle swelling was present during the final illness. Select the appropriate unit depending on the answer – days or months. A valid answer is between 0–30 days or 1–60 months. If less than 1 day or 24 hours, enter “0” days. Take 1 week = 7 days. Usually the answer obtained is less than 60 months. If the given answer is more than 60 months, verify it and enter “60”. If the respondent cannot recall the exact duration, help them recall and record clinically required information. If the duration of swelling was:</span>
<span style="color:blue">● Less than 3 days - interviewer should enter 2 days;</span>
<span style="color:blue">● At least 3 days (3 days or more) – interviewer should enter 4 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Duration boundary gap: contrasts `'3 రోజుల కంటే తక్కువ'` (<3 days) vs `'3 రోజుల కంటే ఎక్కువ'` (>3 days), leaving exact 3 days orphaned; align upper branch to `'కనీసం 3 రోజులు'` (>=3 days). (BT note: Check boundary: '< 3 days' vs '> 3 days' ('3 రోజుల కంటే ఎక్కువ ఉంటే' vs 'at least 3 days').)

### M346. `question / Id10253 / guidance_hint`
- **Item:** `question / Id10253 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Lumps are small, solid and painless swellings that are sometimes observed near the armpit, neck or groin. They are seen in association with certain types of infections or rarely, in certain cancers. In some instances, the lumps may be present in multiple locations and on both sides, indicative of a more generalised form of disease. Unless the lumps are rather large, or the patient is in a bed ridden state, they may not be observed by the respondent. There may be a local term to describe lumps. Ensure that the local term is included in the translated version of the questionnaire, and use the local term to probe. If "NO/DK/Ref", skip to Id10258.</span>`
- **Previous Text:** `<span style="color:blue">గడ్డలు అనేవి చంకలు, మెడ లేదా గజ్జల్లో కొన్నిసార్లు కనిపించే చిన్న, గట్టి మరియు నొప్పిలేని వాపులు. ఇవి కొన్ని రకాల ఇన్ఫెక్షన్ల వల్ల లేదా అరుదుగా కొన్ని క్యాన్సర్లలో కనిపిస్తాయి. కొన్ని సందర్భాల్లో, ఈ గడ్డలు ఒకటి కంటే ఎక్కువ చోట్ల మరియు రెండు వైపులా ఉండవచ్చు, ఇది తీవ్రమైన జబ్బును సూచిస్తుంది. గడ్డలు చాలా పెద్దవిగా ఉంటే తప్ప, లేదా రోగి మంచానికే పరిమితమైన స్థితిలో ఉంటే తప్ప, సమాధానమిచ్చే వ్యక్తి వీటిని గమనించి ఉండకపోవచ్చు. గడ్డలను వివరించడానికి స్థానికంగా ఏదైనా పదం ఉండవచ్చు. ప్రశ్నావళిలో ఆ స్థానిక పదాన్ని ఉపయోగించి ఆరా తీయండి. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10258 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Lumps are small, firm, and painless swellings sometimes seen in the armpits, neck, or groin. These appear due to certain types of infections or rarely in certain cancers. In some cases, these lumps may be present in more than one site and on both sides, indicating a serious illness. Unless the lumps were very large, or unless the patient was bedridden, the respondent might not have noticed them. There may be a local term to describe lumps. Probe using that local term in the questionnaire. If the answer is "No/Don't know/Refused to say", go to Id10258.</span>`
- **Corrected Text:** `<span style="color:blue">గడ్డలు అనేవి చంకలు, మెడ లేదా గజ్జల్లో కొన్నిసార్లు కనిపించే చిన్న, గట్టి మరియు నొప్పిలేని వాపులు. ఇవి కొన్ని రకాల ఇన్ఫెక్షన్ల వల్ల లేదా అరుదుగా కొన్ని క్యాన్సర్లలో కనిపిస్తాయి. కొన్ని సందర్భాల్లో, ఈ గడ్డలు ఒకటి కంటే ఎక్కువ చోట్ల మరియు రెండు వైపులా ఉండవచ్చు, ఇది తీవ్రమైన జబ్బును సూచిస్తుంది. గడ్డలు చాలా పెద్దవిగా ఉంటే తప్ప, లేదా రోగి మంచానికే పరిమితమైన స్థితిలో ఉంటే తప్ప, సమాధానమిచ్చే వ్యక్తి వీటిని గమనించి ఉండకపోవచ్చు. గడ్డలను వివరించడానికి స్థానికంగా ఏదైనా పదం ఉండవచ్చు. ప్రశ్నావళిలో ఆ స్థానిక పదాన్ని ఉపయోగించి ఆరా తీయండి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10258 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Lumps are small, firm, and painless swellings sometimes seen in the armpits, neck, or groin. They appear due to certain types of infections or rarely in certain cancers. In some cases, these lumps may be present in more than one site and on both sides, indicating a serious illness. Unless the lumps are very large, or unless the patient is confined to bed, the respondent might not have noticed them. There may be a local term to describe lumps. Probe using that local term in the questionnaire. If the answer is "No/Don't know/Refused to answer", go to Id10258.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M347. `question / Id10255 / guidance_hint`
- **Item:** `question / Id10255 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is to confirm the presence of lumps on the side of the neck. In some instances, the lump may break through the skin and some whitish material or pus may ooze from the lump. In such situations, there is a likelihood of an attempt to seek medical care, and if so, there may be an opinion as to the medical cause for the lump, and the treatment received. Clarify these aspects, and if there is a positive response, note the additional details in the section on access to health care, or in the “Open narrative” section.</span>`
- **Previous Text:** `<span style="color:blue">మెడ పక్క భాగంలో గడ్డలు ఉన్నాయో లేదో నిర్ధారించుకోవడానికి ఈ ప్రశ్న అడగాలి. కొన్ని సందర్భాల్లో, గడ్డ చర్మాన్ని చీల్చుకుని బయటకు రావచ్చు మరియు ఆ గడ్డ నుండి తెల్లటి పదార్థం లేదా చీము కారవచ్చు. అటువంటి పరిస్థితుల్లో, వైద్య సహాయం పొందడానికి ప్రయత్నించి ఉండవచ్చు, అలాగైతే ఆ గడ్డ రావడానికి గల వైద్య కారణం మరియు తీసుకున్న చికిత్స గురించి సమాచారం ఉండవచ్చు. ఈ వివరాలను స్పష్టం చేసుకోండి, ఒకవేళ అవును అని సమాధానం వస్తే, ఆరోగ్య సంరక్షణ పొందే సదుపాయం (access to health care) విభాగంలో లేదా “ఓపెన్ కథనం” (Open narrative) విభాగంలో ఆ అదనపు వివరాలను నమోదు చేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask this question to confirm whether lumps were present on the side of the neck. In some cases, the lump may break through the skin and white material or pus may drain from that lump. In such situations, medical help might have been sought, in which case information about the medical cause of the lump and treatment received may be available. Clarify these details, and if a 'Yes' answer comes, record those additional details in the access to health care (access to health care) section or in the “Open narrative” (Open narrative) section.</span>`
- **Corrected Text:** `<span style="color:blue">మెడ పక్క భాగంలో గడ్డలు ఉన్నాయో లేదో నిర్ధారించుకోవడానికి ఈ ప్రశ్న అడగాలి. కొన్ని సందర్భాల్లో, గడ్డ చర్మాన్ని చీల్చుకుని బయటకు రావచ్చు మరియు ఆ గడ్డ నుండి తెల్లటి పదార్థం లేదా చీము కారవచ్చు. అటువంటి పరిస్థితుల్లో, వైద్య సహాయం పొందడానికి ప్రయత్నించి ఉండవచ్చు, అలాగైతే ఆ గడ్డ రావడానికి గల వైద్య కారణం మరియు తీసుకున్న చికిత్స గురించి సమాచారం ఉండవచ్చు. ఈ వివరాలను స్పష్టం చేసుకోండి, ఒకవేళ అవును అని సమాధానం వస్తే, ఆరోగ్య సంరక్షణ పొందే సదుపాయం విభాగంలో లేదా “ఓపెన్ కథనం” విభాగంలో ఆ అదనపు వివరాలను నమోదు చేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question should be asked to confirm whether there were lumps on the side of the neck. In some cases, the lump may break through the skin and discharge whitish material or pus from that lump. In such situations, medical help might have been sought, and if so, there may be information about the medical cause of the lump and the treatment received. Clarify these details, and if the answer is yes, record those additional details in the health care access section or in the “open narrative” section.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `access, to, health, care, Open, narrative` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical English '(access to health care)' and '(Open narrative)' retained.)

### M348. `question / Id10258 / guidance_hint`
- **Item:** `question / Id10258 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Paralysis implies the weakness or loss of strength or power in certain parts of the body. The weakness may be partial or sometimes total, with complete loss of power. Paralysis is usually an easily recognized and recalled sign, and is an important feature of diseases or injuries to the nervous system. If "NO/DK/Ref", skip to Id10261.</span>`
- **Previous Text:** `<span style="color:blue">పక్షవాతం అంటే శరీరంలోని కొన్ని భాగాలలో బలహీనత రావడం లేదా బలం/శక్తి పూర్తిగా పోవడం. ఈ బలహీనత పాక్షికంగా ఉండవచ్చు లేదా కొన్నిసార్లు పూర్తిగా బలాన్ని కోల్పోవచ్చు. పక్షవాతం అనేది సాధారణంగా సులభంగా గుర్తించగలిగే మరియు గుర్తుంచుకోగలిగే లక్షణం, ఇది నాడీ వ్యవస్థ వ్యాధులు లేదా గాయాల యొక్క ముఖ్యమైన లక్షణం. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10261కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Paralysis means weakness developing or complete loss of strength/power in certain parts of the body. This weakness may be partial or sometimes complete loss of strength. Paralysis is generally an easily recognizable and memorable symptom, and is an important sign of nervous system diseases or injuries. If the answer is "No/Don't know/Refused to say", go to Id10261.</span>`
- **Corrected Text:** `<span style="color:blue">పక్షవాతం అంటే శరీరంలోని కొన్ని భాగాలలో బలహీనత రావడం లేదా బలం/శక్తి పూర్తిగా పోవడం. ఈ బలహీనత పాక్షికంగా ఉండవచ్చు లేదా కొన్నిసార్లు పూర్తిగా బలాన్ని కోల్పోవచ్చు. పక్షవాతం అనేది సాధారణంగా సులభంగా గుర్తించగలిగే మరియు గుర్తుంచుకోగలిగే లక్షణం, ఇది నాడీ వ్యవస్థ వ్యాధులు లేదా గాయాల యొక్క ముఖ్యమైన లక్షణం. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10261 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Paralysis means weakness or complete loss of strength/power in some parts of the body. This weakness may be partial or sometimes complete loss of strength. Paralysis is usually an easily recognizable and memorable symptom, and is an important symptom of nervous system diseases or injuries. If the answer is "No/Don't know/Refused to answer", go to Id10261.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `Id10261` inside Telugu-script string; localize/transliterate into Telugu script.

### M349. `question / Id10261 / guidance_hint`
- **Item:** `question / Id10261 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Difficulty when swallowing is the sensation that food is stuck in the throat or chest. This may be felt high in the neck or lower down, behind the breastbone (sternum), or near the entry into the belly. This is a subjective sensation and is usually reported by patients (and recalled by relatives) especially when interfering with daily food intake, which is when it is readily recognized and recalled by relatives. Also, there could be pain associated with the difficulty in swallowing, as a burning or squeezing pain in the centre of the chest, behind the breastbone, or in the upper stomach. This is an important symptom, so probe carefully and try to ensure there is no false negative response. If "NO/DK/Ref", skip to Id10265.</span>`
- **Previous Text:** `<span style="color:blue">మింగడంలో ఇబ్బంది అంటే గొంతులో లేదా ఛాతీలో ఆహారం ఇరుక్కుపోయినట్లు అనిపించడం. ఇది మెడ పైభాగంలో లేదా క్రింద రొమ్ము ఎముక (స్టెర్నమ్) వెనుక లేదా కడుపులోకి వెళ్లే భాగం దగ్గర అనిపించవచ్చు. ఇది వ్యక్తిగత అనుభూతి మరియు సాధారణంగా రోగులు దీని గురించి చెబుతుంటారు (మరియు బంధువులు గుర్తు చేసుకుంటారు), ముఖ్యంగా రోజువారీ ఆహారం తీసుకోవడంలో ఇబ్బంది ఏర్పడినప్పుడు బంధువులు దీనిని సులభంగా గుర్తిస్తారు మరియు గుర్తుంచుకుంటారు. అలాగే, మింగడంలో ఇబ్బందితో పాటు నొప్పి కూడా ఉండవచ్చు; అది ఛాతీ మధ్యలో, రొమ్ము ఎముక వెనుక లేదా పై కడుపులో మంట లేదా పట్టేసినట్లు ఉండే నొప్పిగా ఉండవచ్చు. ఇది ఒక ముఖ్యమైన లక్షణం, కాబట్టి జాగ్రత్తగా వివరాలు అడిగి తెలుసుకోండి మరియు పొరపాటున 'లేదు' అనే సమాధానం నమోదు కాకుండా చూసుకోండి. ఒకవేళ "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10265 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Difficulty swallowing means feeling as if food is stuck in the throat or chest. This may be felt in the upper part of the neck or lower behind the breastbone (sternum) or near the entrance to the stomach. This is a subjective sensation and patients usually speak about it (and relatives remember it); especially when difficulty arises in taking daily food, relatives easily notice and remember it. Also, difficulty swallowing may be accompanied by pain; it may feel like burning or cramping/tight pain in the centre of the chest, behind the breastbone, or in the upper abdomen. This is an important symptom, so probe carefully for details and make sure a 'No' answer is not recorded by mistake. If "No/Don't know/Refused to say", go to Id10265.</span>`
- **Corrected Text:** `<span style="color:blue">మింగడంలో ఇబ్బంది అంటే గొంతులో లేదా ఛాతీలో ఆహారం ఇరుక్కుపోయినట్లు అనిపించడం. ఇది మెడ పైభాగంలో లేదా క్రింద రొమ్ము ఎముక (స్టెర్నమ్) వెనుక లేదా కడుపులోకి వెళ్లే భాగం దగ్గర అనిపించవచ్చు. ఇది వ్యక్తిగత అనుభూతి మరియు సాధారణంగా రోగులు దీని గురించి చెబుతుంటారు (మరియు బంధువులు గుర్తు చేసుకుంటారు), ముఖ్యంగా రోజువారీ ఆహారం తీసుకోవడంలో ఇబ్బంది ఏర్పడినప్పుడు బంధువులు దీనిని సులభంగా గుర్తిస్తారు మరియు గుర్తుంచుకుంటారు. అలాగే, మింగడంలో ఇబ్బందితో పాటు నొప్పి కూడా ఉండవచ్చు; అది ఛాతీ మధ్యలో, రొమ్ము ఎముక వెనుక లేదా పై కడుపులో మంట లేదా పట్టేసినట్లు ఉండే నొప్పిగా ఉండవచ్చు. ఇది ఒక ముఖ్యమైన లక్షణం, కాబట్టి జాగ్రత్తగా వివరాలు అడిగి తెలుసుకోండి మరియు పొరపాటున 'లేదు' అనే సమాధానం నమోదు కాకుండా చూసుకోండి. ఒకవేళ "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10265 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Difficulty swallowing means feeling as if food is stuck in the throat or chest. This may be felt in the upper part of the neck or lower down behind the breastbone (sternum) or near the entrance to the stomach. This is a subjective sensation and patients usually report it (and relatives recall it); especially when difficulty arises in taking daily food, relatives easily recognize and remember it. Also, difficulty swallowing may be accompanied by pain; it may be a burning or gripping/cramping pain in the middle of the chest, behind the breastbone, or in the upper stomach. This is an important symptom, so probe carefully and make sure an answer of 'No' is not recorded by mistake. If "No/Don't know/Refused to answer", go to Id10265.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M350. `question / Id10265 / guidance_hint`
- **Item:** `question / Id10265 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Yellow discolouration of the eyes, known as jaundice, is often present in neonates, and is usually mild. However, in the newborn, it can occur in relation to problems with the blood group of the mother and baby, particularly observed within 1–2 days after birth. It can also be seen with severe infections. Sometimes in advanced stages there is also yellow discolouration of palms or skin, and if observed, the urine is also of an intense yellow colour.Children and Adults: If "NO/DK/Ref", skip to Id10267.</span>`
- **Previous Text:** `<span style="color:blue">కామెర్లు అని పిలువబడే కళ్ళు పసుపు రంగులోకి మారడం అనేది నవజాత శిశువులలో తరచుగా కనిపిస్తుంది, మరియు ఇది సాధారణంగా తేలికపాటిదిగా ఉంటుంది. అయితే, నవజాత శిశువులో, తల్లి మరియు బిడ్డ యొక్క రక్తం గ్రూప్ సమస్యల వల్ల ఇది రావచ్చు, ముఖ్యంగా పుట్టుక తర్వాత 1–2 రోజుల్లో గమనించవచ్చు. తీవ్రమైన ఇన్ఫెక్షన్ల వల్ల కూడా ఇది కనిపించవచ్చు. కొన్నిసార్లు వ్యాధి తీవ్రమైన దశలలో అరచేతులు లేదా చర్మం కూడా పసుపు రంగులోకి మారుతుంది, గమనించినట్లయితే మూత్రం కూడా ముదురు పసుపు రంగులో వస్తుంది. పిల్లలు మరియు పెద్దలు: ఒకవేళ "కాదు/తెలియదు/నిరాకరించారు" అయితే, Id10267 కి వెళ్ళండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Yellowing of the eyes, called jaundice, is frequently seen in neonates, and is usually mild. However, in a neonate, it can occur due to blood group incompatibility problems between mother and baby, especially noticeable within 1–2 days after birth. It may also appear due to severe infections. Sometimes in severe stages of disease the palms or skin also turn yellow, and if observed, urine also passes dark yellow. Children and adults: If "No/Don't know/Refused", go to Id10267.</span>`
- **Corrected Text:** `<span style="color:blue">కామెర్లు అని పిలువబడే కళ్ళు పసుపు రంగులోకి మారడం అనేది నవజాత శిశువులలో తరచుగా కనిపిస్తుంది, మరియు ఇది సాధారణంగా తేలికపాటిదిగా ఉంటుంది. అయితే, నవజాత శిశువులో, తల్లి మరియు బిడ్డ యొక్క రక్తం గ్రూప్ సమస్యల వల్ల ఇది రావచ్చు, ముఖ్యంగా పుట్టుక తర్వాత 1–2 రోజుల్లో గమనించవచ్చు. తీవ్రమైన ఇన్ఫెక్షన్ల వల్ల కూడా ఇది కనిపించవచ్చు. కొన్నిసార్లు వ్యాధి తీవ్రమైన దశలలో అరచేతులు లేదా చర్మం కూడా పసుపు రంగులోకి మారుతుంది, గమనించినట్లయితే మూత్రం కూడా ముదురు పసుపు రంగులో వస్తుంది. పిల్లలు మరియు పెద్దలు: ఒకవేళ "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10267 కి వెళ్ళండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Yellowing of the eyes, called jaundice, is frequently seen in newborns, and it is usually mild. However, in a newborn, it can occur due to blood group problems between the mother and baby, and may be noticed especially within 1–2 days after birth. It can also appear due to severe infections. Sometimes in severe stages of disease, the palms or skin also turn yellow, and if noticed, urine also passes dark yellow. Children and adults: If "No/Don't know/Refused to answer", go to Id10267.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.

### M351. `question / Id10273 / guidance_hint`
- **Item:** `question / Id10273 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">In certain infections such as tetanus, the baby loses the ability to suckle. The mother can recognise this and is able to report such a stoppage if asked carefully. Ask only for deceased who were <1 year. If "NO/DK/Ref", skip to Id10277.</span>`
- **Previous Text:** `<span style="color:blue">ధనుర్వాతం (టెటనస్) వంటి కొన్ని ఇన్ఫెక్షన్లలో బిడ్డ పాలు తాగే సామర్థ్యాన్ని కోల్పోతుంది. తల్లి దీనిని గుర్తించగలదు మరియు జాగ్రత్తగా అడిగితే పాలు తాగడం ఎప్పుడు ఆగిపోయిందో చెప్పగలదు. మరణించిన వ్యక్తి వయస్సు 1 సంవత్సరం కంటే తక్కువ (<1) ఉన్నప్పుడు మాత్రమే అడగండి. ఒకవేళ "లేదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10277 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In certain infections such as tetanus (tetanus), the baby loses the ability to suckle milk. The mother can recognize this and, if asked carefully, can tell when feeding stopped. Ask only when the deceased person's age is less than 1 year (<1). If "No/Don't know/Refused to say", go to Id10277.</span>`
- **Corrected Text:** `<span style="color:blue">ధనుర్వాతం (టెటనస్) వంటి కొన్ని ఇన్ఫెక్షన్లలో బిడ్డ పాలు తాగే సామర్థ్యాన్ని కోల్పోతుంది. తల్లి దీనిని గుర్తించగలదు మరియు జాగ్రత్తగా అడిగితే పాలు తాగడం ఎప్పుడు ఆగిపోయిందో చెప్పగలదు. మరణించిన వ్యక్తి వయస్సు 1 సంవత్సరం కంటే తక్కువ (<1) ఉన్నప్పుడు మాత్రమే అడగండి. ఒకవేళ "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10277 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In certain infections such as tetanus, the baby loses the ability to suckle/drink milk. The mother can recognize this and, if asked carefully, can tell when suckling/drinking milk stopped. Ask only when the deceased person's age was less than 1 year (<1). If "No/Don't know/Refused to answer", go to Id10277.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M352. `question / Id10274_units / guidance_hint`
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
<span style="color:blue">1 సంవత్సరం కంటే తక్కువ వయస్సు ఉన్న మరణించిన వ్యక్తి కోసం మాత్రమే అడగండి. పుట్టుక తర్వాత బిడ్డ పాలు తాగడం ఎన్ని రోజులకు ఆపివేసిందనేది నవజాత శిశువు ధనుర్వాతం (టెటానస్) నిర్ధారించడానికి ఒక ముఖ్యమైన సూచిక. ఖచ్చితమైన సమాధానం పొందడానికి జాగ్రత్తగా వివరాలు అడగండి. సమాధానాన్ని బట్టి సరైన ప్రమాణాన్ని ఎంచుకోండి – రోజులు లేదా నెలలు. సరైన సమాధానం 0–30 రోజులు లేదా 1–11 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువ ఉంటే, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులుగా తీసుకోండి. సమాధానం సాధారణంగా 12 నెలల కంటే తక్కువగా ఉంటుంది. ఇచ్చిన సమాధానం 11 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని సరిచూసుకుని, “11” అని నమోదు చేయండి. బిడ్డ ఎప్పుడు పాలు తాగడం ఆపివేసిందో సమాధానమిచ్చే వ్యక్తి ఖచ్చితంగా గుర్తుచేసుకోలేకపోతే, గుర్తుచేయండి మరియు వైద్యపరంగా అవసరమైన దాన్ని నమోదు చేయండి. బిడ్డ పాలు తాగడం ఆపివేసిన సమయం:.</span>
<span style="color:blue">● పుట్టిన మొదటి రోజులోనే అయితే - ఇంటర్వ్యూయర్ 0 రోజులు అని నమోదు చేయాలి;.</span>
<span style="color:blue">● కనీసం పుట్టిన రెండవ రోజుకల్లా అయితే – ఇంటర్వ్యూయర్ 3 రోజులు అని నమోదు చేయాలి.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Ask only for a deceased person aged less than 1 year. How many days after birth the baby stopped suckling milk is an important indicator for diagnosing neonatal tetanus (tetanus). Probe carefully for details to obtain an accurate answer. Select the appropriate unit depending on the answer – days or months. A valid answer is between 0–30 days or 1–11 months. If less than 1 day or 24 hours, enter “0” days. Take 1 week = 7 days. The answer is usually less than 12 months. If the given answer is more than 11 months, verify the answer and enter “11”. If the respondent cannot recall exactly when the baby stopped suckling milk, prompt and record what is medically required. Time when baby stopped suckling milk:.</span>
<span style="color:blue">● If on the first day of birth itself - interviewer should enter 0 days;.</span>
<span style="color:blue">● If by at least the second day of birth – interviewer should enter 3 days.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">1 సంవత్సరం కంటే తక్కువ వయస్సు ఉన్న మరణించిన వ్యక్తి కోసం మాత్రమే అడగండి. పుట్టుక తర్వాత బిడ్డ పాలు తాగడం ఎన్ని రోజులకు ఆపివేసిందనేది నవజాత శిశువు ధనుర్వాతం (టెటానస్) నిర్ధారించడానికి ఒక ముఖ్యమైన సూచిక. ఖచ్చితమైన సమాధానం పొందడానికి జాగ్రత్తగా వివరాలు అడగండి. సమాధానాన్ని బట్టి సరైన ప్రమాణాన్ని ఎంచుకోండి – రోజులు లేదా నెలలు. సరైన సమాధానం 0–30 రోజులు లేదా 1–11 నెలల మధ్య ఉంటుంది. 1 రోజు లేదా 24 గంటల కంటే తక్కువ ఉంటే, “0” రోజులు అని నమోదు చేయండి. 1 వారం = 7 రోజులుగా తీసుకోండి. సమాధానం సాధారణంగా 12 నెలల కంటే తక్కువగా ఉంటుంది. ఇచ్చిన సమాధానం 11 నెలల కంటే ఎక్కువగా ఉంటే, సమాధానాన్ని సరిచూసుకుని, “11” అని నమోదు చేయండి. బిడ్డ ఎప్పుడు పాలు తాగడం ఆపివేసిందో సమాధానమిచ్చే వ్యక్తి ఖచ్చితంగా గుర్తుచేసుకోలేకపోతే, గుర్తుచేయండి మరియు వైద్యపరంగా అవసరమైన దాన్ని నమోదు చేయండి. బిడ్డ పాలు తాగడం ఆపివేసిన సమయం:</span>
<span style="color:blue">● పుట్టిన మొదటి రోజులోనే అయితే - ఇంటర్వ్యూయర్ 0 రోజులు అని నమోదు చేయాలి;</span>
<span style="color:blue">● కనీసం పుట్టిన రెండవ రోజుకల్లా అయితే – ఇంటర్వ్యూయర్ 3 రోజులు అని నమోదు చేయాలి.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Ask only for a deceased person aged less than 1 year. How many days after birth the baby stopped suckling/drinking milk is an important indicator for diagnosing neonatal tetanus. Probe carefully to get an accurate answer. Select the appropriate unit depending on the answer – days or months. A valid answer is between 0–30 days or 1–11 months. If less than 1 day or 24 hours, enter “0” days. Take 1 week = 7 days. The answer is usually less than 12 months. If the given answer is more than 11 months, verify the answer and enter “11”. If the respondent cannot accurately recall when the baby stopped suckling/drinking milk, help them recall and record what is clinically required. Time when the baby stopped suckling/drinking milk:</span>
<span style="color:blue">● If on the very first day of birth - interviewer should enter 0 days;</span>
<span style="color:blue">● If by at least the second day of birth – interviewer should enter 3 days.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Stray punctuation artifacts `':.'` and `';.'` copied from EN. (BT note: Minor punctuation artifact: ':.', ';.' present in target.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M353. `question / Id10278 / guidance_hint`
- **Item:** `question / Id10278 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Fontanelle is the soft spot toward the front of an baby/infant's head which can get swollen and raised when there is an infection of the brain. Bulging means that it was swollen and pushed out and tense when the infant was in a sitting position. Mothers can recognise and report this correctly if it was present. Probe carefully in order to get an accurate response.  Ask only for deceased who were < 1 year old. For Children: If "YES", skip to Id10354. For Neonate: If "YES", skip to id10281.</span>`
- **Previous Text:** `<span style="color:blue">Fontanelle (మాడు) అనేది శిశువు తల ముందు భాగంలో ఉండే మెత్తటి ప్రదేశం, మెదడుకు ఇన్ఫెక్షన్ సోకినప్పుడు అది వాచి పైకి లేవవచ్చు. ఉబ్బడం అంటే శిశువు కూర్చున్న స్థితిలో ఉన్నప్పుడు అది వాచి, బయటకు పొడుచుకువచ్చి గట్టిగా ఉండటం. అది ఉన్నట్లయితే తల్లులు గుర్తించి సరిగ్గా చెప్పగలరు. ఖచ్చితమైన సమాధానం పొందడానికి జాగ్రత్తగా వివరాలు అడగండి. 1 సంవత్సరం కంటే తక్కువ వయస్సు ఉండి మరణించిన వ్యక్తి విషయంలో మాత్రమే అడగండి. పిల్లల కోసం: "అవును" అయితే, Id10354 కి వెళ్ళండి. నవజాత శిశువుల కోసం: "అవును" అయితే, id10281 కి వెళ్ళండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Fontanelle (soft spot on top of head) is the soft area on the front part of an infant's head, which may swell and bulge upward when the brain gets infected. Bulging means that when the infant is in a sitting position it is swollen, protruding outward, and tense/firm. If present, mothers can recognize and report it accurately. Probe carefully for details to get an accurate answer. Ask only in the case of a deceased person aged less than 1 year. For children: If "Yes", go to Id10354. For neonates: If "Yes", go to id10281.</span>`
- **Corrected Text:** `<span style="color:blue">మాడు (ఫాంటనెల్) అనేది శిశువు తల ముందు భాగంలో ఉండే మెత్తటి ప్రదేశం, మెదడుకు ఇన్ఫెక్షన్ సోకినప్పుడు అది వాచి పైకి లేవవచ్చు. ఉబ్బడం అంటే శిశువు కూర్చున్న స్థితిలో ఉన్నప్పుడు అది వాచి, బయటకు పొడుచుకువచ్చి గట్టిగా ఉండటం. అది ఉన్నట్లయితే తల్లులు గుర్తించి సరిగ్గా చెప్పగలరు. ఖచ్చితమైన సమాధానం పొందడానికి జాగ్రత్తగా వివరాలు అడగండి. 1 సంవత్సరం కంటే తక్కువ వయస్సు ఉండి మరణించిన వ్యక్తి విషయంలో మాత్రమే అడగండి. పిల్లల కోసం: "అవును" అయితే, Id10354 కి వెళ్ళండి. నవజాత శిశువుల కోసం: "అవును" అయితే, Id10281 కి వెళ్ళండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The soft spot (fontanelle) is the soft area on the front part of an infant's head; when the brain gets an infection it may swell and rise up. Bulging means that when the infant is in a sitting position, it swells, protrudes outward, and is firm. If it was present, mothers can recognize it and tell accurately. Probe carefully for details to obtain an accurate answer. Ask only in the case of a deceased person whose age was less than 1 year. For children: if "Yes", go to Id10354. For neonates: if "Yes", go to Id10281.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Fontanelle` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English 'Fontanelle' retained at start; lowercase 'id10281' in neonate skip target.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M354. `question / Id10281 / guidance_hint`
- **Item:** `question / Id10281 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Unconsciousness means the complete inability to arouse the neonate with no movement except for breathing. The child does not respond even to physical stimuli including pain. Sick neonates could be sleeping for long periods, but need to check if they could not be aroused even for feeding. The identification of unconsciousness is largely in regard to its suggestion of brain or central nervous system disease or disorder. A short period of unconsciousness usually precedes death. In the case of neonates, delineating unconsciousness as a specific symptom of brain or nervous system involvement is difficult. If "NO/DK/Ref" to Id10281, skip to Id10284</span>`
- **Previous Text:** `<span style="color:blue">స్పృహ తప్పడం అంటే శ్వాస తీసుకోవడం తప్ప మరే కదలిక లేకుండా నవజాత శిశువును ఏమాత్రం మేల్కొలపలేకపోవడం. నొప్పి వంటి శారీరక స్పర్శలకు కూడా బిడ్డ స్పందించదు. అనారోగ్యంతో ఉన్న నవజాత శిశువులు ఎక్కువ సమయం నిద్రపోవచ్చు, కానీ పాలు పట్టడానికి కూడా వారిని లేపలేకపోతున్నారా అని సరిచూసుకోవాలి. స్పృహ తప్పడాన్ని గుర్తించడం అనేది ప్రధానంగా మెదడు లేదా కేంద్ర నాడీ వ్యవస్థ జబ్బు లేదా సమస్యను సూచిస్తుంది. మరణానికి ముందు సాధారణంగా కొద్దిసేపు స్పృహ తప్పడం జరుగుతుంది. నవజాత శిశువులలో, స్పృహ తప్పడాన్ని మెదడు లేదా నాడీ వ్యవస్థకు సంబంధించిన నిర్దిష్ట లక్షణంగా గుర్తించడం కష్టం. Id10281కి సమాధానం "NO/DK/Ref" అయితే, Id10284కి వెళ్లండి</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Unconsciousness means being completely unable to wake the neonate, with no movement other than breathing. The baby does not respond even to physical stimuli such as pain. Sick neonates may sleep a lot of the time, however one must check whether they cannot be roused even for feeding. Recognizing unconsciousness primarily indicates a brain or central nervous system disease or problem. A brief period of unconsciousness usually occurs prior to death. In neonates, it is difficult to identify unconsciousness as a specific symptom of the brain or nervous system. If the answer to Id10281 is "NO/DK/Ref", go to Id10284</span>`
- **Corrected Text:** `<span style="color:blue">స్పృహ తప్పడం అంటే శ్వాస తీసుకోవడం తప్ప మరే కదలిక లేకుండా నవజాత శిశువును ఏమాత్రం మేల్కొలపలేకపోవడం. నొప్పి వంటి శారీరక స్పర్శలకు కూడా బిడ్డ స్పందించదు. అనారోగ్యంతో ఉన్న నవజాత శిశువులు ఎక్కువ సమయం నిద్రపోవచ్చు, కానీ పాలు పట్టడానికి కూడా వారిని లేపలేకపోతున్నారా అని సరిచూసుకోవాలి. స్పృహ తప్పడాన్ని గుర్తించడం అనేది ప్రధానంగా మెదడు లేదా కేంద్ర నాడీ వ్యవస్థ జబ్బు లేదా సమస్యను సూచిస్తుంది. మరణానికి ముందు సాధారణంగా కొద్దిసేపు స్పృహ తప్పడం జరుగుతుంది. నవజాత శిశువులలో, స్పృహ తప్పడాన్ని మెదడు లేదా నాడీ వ్యవస్థకు సంబంధించిన నిర్దిష్ట లక్షణంగా గుర్తించడం కష్టం. Id10281 కి సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10284 కి వెళ్లండి</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Unconsciousness means being completely unable to wake up the newborn infant, with no other movement except breathing. The child does not respond even to physical stimuli such as pain. Sick newborns may sleep most of the time, so one should verify whether they could not be woken up even for feeding milk. Identifying unconsciousness primarily indicates an illness or problem of the brain or central nervous system. Unconsciousness usually occurs briefly before death. In newborns, it is difficult to identify unconsciousness as a specific symptom related to the brain or nervous system. If the answer to Id10281 is "No/Don't know/Refused to answer", go to Id10284</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `Id10281, NO/DK/Ref, Id10284` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English '"NO/DK/Ref"' retained.)

### M355. `question / Id10282 / guidance_hint`
- **Item:** `question / Id10282 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Unconsciousness means the complete inability to arouse the neonate with no movement except for breathing. The child does not respond even to physical stimuli including pain. Sick neonates could be sleeping for long periods, but need to check if they could not be aroused even for feeding. The identification of unconsciousness is largely in regard to its suggestion of brain or central nervous system disease or disorder. A short period of unconsciousness usually precedes death. In the case of neonates, delineating unconsciousness as a specific symptom of brain or nervous system involvement is difficult. If "YES" to Id10282, skip to Id10284.</span>`
- **Previous Text:** `<span style="color:blue">స్పృహ తప్పడం అంటే శ్వాస తీసుకోవడం తప్ప మరే కదలిక లేకుండా నవజాత శిశువును ఏమాత్రం మేల్కొలపలేకపోవడం. నొప్పి వంటి శారీరక స్పర్శలకు కూడా బిడ్డ స్పందించదు. అనారోగ్యంతో ఉన్న నవజాత శిశువులు ఎక్కువ సమయం నిద్రపోవచ్చు, కానీ పాలు పట్టడానికి కూడా వారిని లేపలేకపోతున్నారా అని సరిచూసుకోవాలి. స్పృహ తప్పడాన్ని గుర్తించడం అనేది ప్రధానంగా మెదడు లేదా కేంద్ర నాడీ వ్యవస్థ జబ్బు లేదా సమస్యను సూచిస్తుంది. మరణానికి ముందు సాధారణంగా కొద్దిసేపు స్పృహ తప్పడం జరుగుతుంది. నవజాత శిశువులలో, స్పృహ తప్పడాన్ని మెదడు లేదా నాడీ వ్యవస్థకు సంబంధించిన నిర్దిష్ట లక్షణంగా గుర్తించడం కష్టం. Id10282కి సమాధానం "YES" అయితే, Id10284కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Unconsciousness means being completely unable to wake the neonate, with no movement other than breathing. The baby does not respond even to physical stimuli such as pain. Sick neonates may sleep a lot of the time, however one must check whether they cannot be roused even for feeding. Recognizing unconsciousness primarily indicates a brain or central nervous system disease or problem. A brief period of unconsciousness usually occurs prior to death. In neonates, it is difficult to identify unconsciousness as a specific symptom of the brain or nervous system. If the answer to Id10282 is "YES", go to Id10284.</span>`
- **Corrected Text:** `<span style="color:blue">స్పృహ తప్పడం అంటే శ్వాస తీసుకోవడం తప్ప మరే కదలిక లేకుండా నవజాత శిశువును ఏమాత్రం మేల్కొలపలేకపోవడం. నొప్పి వంటి శారీరక స్పర్శలకు కూడా బిడ్డ స్పందించదు. అనారోగ్యంతో ఉన్న నవజాత శిశువులు ఎక్కువ సమయం నిద్రపోవచ్చు, కానీ పాలు పట్టడానికి కూడా వారిని లేపలేకపోతున్నారా అని సరిచూసుకోవాలి. స్పృహ తప్పడాన్ని గుర్తించడం అనేది ప్రధానంగా మెదడు లేదా కేంద్ర నాడీ వ్యవస్థ జబ్బు లేదా సమస్యను సూచిస్తుంది. మరణానికి ముందు సాధారణంగా కొద్దిసేపు స్పృహ తప్పడం జరుగుతుంది. నవజాత శిశువులలో, స్పృహ తప్పడాన్ని మెదడు లేదా నాడీ వ్యవస్థకు సంబంధించిన నిర్దిష్ట లక్షణంగా గుర్తించడం కష్టం. Id10282 కి సమాధానం "అవును" అయితే, Id10284 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Unconsciousness means being completely unable to wake up the newborn infant, with no other movement except breathing. The child does not respond even to physical stimuli such as pain. Sick newborns may sleep most of the time, so one should verify whether they could not be woken up even for feeding milk. Identifying unconsciousness primarily indicates an illness or problem of the brain or central nervous system. Unconsciousness usually occurs briefly before death. In newborns, it is difficult to identify unconsciousness as a specific symptom related to the brain or nervous system. If the answer to Id10282 is "Yes", go to Id10284.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `Id10282, YES, Id10284` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English '"YES"' retained.)

### M356. `question / Id10283 / guidance_hint`
- **Item:** `question / Id10283 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Unconsciousness means the complete inability to arouse the neonate with no movement except for breathing. The child does not respond even to physical stimuli including pain. Sick neonates could be sleeping for long periods, but need to check if they could not be aroused even for feeding. The identification of unconsciousness is largely in regard to its suggestion of brain or central nervous system disease or disorder. A short period of unconsciousness usually precedes death. In the case of neonates, delineating unconsciousness as a specific symptom of brain or nervous system involvement is difficult. If "NO/DK/Ref" to Id10281, skip to Id10284. If "YES" to Id10282, skip to Id10284.</span>`
- **Previous Text:** `<span style="color:blue">స్పృహ తప్పడం అంటే శ్వాస తీసుకోవడం తప్ప మరే కదలిక లేకుండా నవజాత శిశువును ఏమాత్రం మేల్కొలపలేకపోవడం. నొప్పి వంటి శారీరక స్పర్శలకు కూడా బిడ్డ స్పందించదు. అనారోగ్యంతో ఉన్న నవజాత శిశువులు ఎక్కువ సమయం నిద్రపోవచ్చు, కానీ పాలు పట్టడానికి కూడా వారిని లేపలేకపోతున్నారా అని సరిచూసుకోవాలి. స్పృహ తప్పడాన్ని గుర్తించడం అనేది ప్రధానంగా మెదడు లేదా కేంద్ర నాడీ వ్యవస్థ జబ్బు లేదా సమస్యను సూచిస్తుంది. మరణానికి ముందు సాధారణంగా కొద్దిసేపు స్పృహ తప్పడం జరుగుతుంది. నవజాత శిశువులలో, స్పృహ తప్పడాన్ని మెదడు లేదా నాడీ వ్యవస్థకు సంబంధించిన నిర్దిష్ట లక్షణంగా గుర్తించడం కష్టం. Id10281కి సమాధానం "NO/DK/Ref" అయితే, Id10284కి వెళ్లండి. Id10282కి సమాధానం "YES" అయితే, Id10284కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Unconsciousness means being completely unable to wake the neonate, with no movement other than breathing. The baby does not respond even to physical stimuli such as pain. Sick neonates may sleep a lot of the time, however one must check whether they cannot be roused even for feeding. Recognizing unconsciousness primarily indicates a brain or central nervous system disease or problem. A brief period of unconsciousness usually occurs prior to death. In neonates, it is difficult to identify unconsciousness as a specific symptom of the brain or nervous system. If the answer to Id10281 is "NO/DK/Ref", go to Id10284. If the answer to Id10282 is "YES", go to Id10284.</span>`
- **Corrected Text:** `<span style="color:blue">స్పృహ తప్పడం అంటే శ్వాస తీసుకోవడం తప్ప మరే కదలిక లేకుండా నవజాత శిశువును ఏమాత్రం మేల్కొలపలేకపోవడం. నొప్పి వంటి శారీరక స్పర్శలకు కూడా బిడ్డ స్పందించదు. అనారోగ్యంతో ఉన్న నవజాత శిశువులు ఎక్కువ సమయం నిద్రపోవచ్చు, కానీ పాలు పట్టడానికి కూడా వారిని లేపలేకపోతున్నారా అని సరిచూసుకోవాలి. స్పృహ తప్పడాన్ని గుర్తించడం అనేది ప్రధానంగా మెదడు లేదా కేంద్ర నాడీ వ్యవస్థ జబ్బు లేదా సమస్యను సూచిస్తుంది. మరణానికి ముందు సాధారణంగా కొద్దిసేపు స్పృహ తప్పడం జరుగుతుంది. నవజాత శిశువులలో, స్పృహ తప్పడాన్ని మెదడు లేదా నాడీ వ్యవస్థకు సంబంధించిన నిర్దిష్ట లక్షణంగా గుర్తించడం కష్టం. Id10281 కి సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10284 కి వెళ్లండి. Id10282 కి సమాధానం "అవును" అయితే, Id10284 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Unconsciousness means being completely unable to wake up the newborn infant, with no other movement except breathing. The child does not respond even to physical stimuli such as pain. Sick newborns may sleep most of the time, so one should verify whether they could not be woken up even for feeding milk. Identifying unconsciousness primarily indicates an illness or problem of the brain or central nervous system. Unconsciousness usually occurs briefly before death. In newborns, it is difficult to identify unconsciousness as a specific symptom related to the brain or nervous system. If the answer to Id10281 is "No/Don't know/Refused to answer", go to Id10284. If the answer to Id10282 is "Yes", go to Id10284.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `Id10281, NO/DK/Ref, Id10284, Id10282, YES` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English '"NO/DK/Ref"' and '"YES"' retained.)

### M357. `question / Id10286 / guidance_hint`
- **Item:** `question / Id10286 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Lethargy means lack of strength or activity, with dullness in eyes. This sign may not be easily recalled by the respondent. Need to explain carefully what is meant by lethargy or to demonstrate how a lethargic baby will look like. If the baby never had a period of normal activity –this should be "NO". </span>`
- **Previous Text:** `<span style="color:blue">మత్తుగా/నీరసంగా ఉండటం అంటే బలం లేదా చురుకుదనం లోపించడం, కళ్లలో నిస్తేజంగా ఉండటం. ఈ లక్షణాన్ని సమాధానమిచ్చే వ్యక్తి సులభంగా గుర్తుకు తెచ్చుకోలేకపోవచ్చు. మత్తుగా/నీరసంగా ఉండటం అంటే ఏమిటో జాగ్రత్తగా వివరించాలి లేదా మత్తుగా ఉన్న బిడ్డ ఎలా కనిపిస్తుందో చేసి చూపించాలి. బిడ్డ ఎప్పుడూ సాధారణ చురుకుదనంతో లేకపోతే – దీనికి "కాదు" (NO) అని నమోదు చేయాలి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Lethargy/weakness means lack of strength or alertness, and dullness in the eyes. The respondent might not easily recall this symptom. Carefully explain what being lethargic/weak means or demonstrate how a lethargic baby looks. If the baby never had normal activity – "No" (NO) must be recorded for this.</span>`
- **Corrected Text:** `<span style="color:blue">మత్తుగా/నీరసంగా ఉండటం అంటే బలం లేదా చురుకుదనం లోపించడం, కళ్లలో నిస్తేజంగా ఉండటం. ఈ లక్షణాన్ని సమాధానమిచ్చే వ్యక్తి సులభంగా గుర్తుకు తెచ్చుకోలేకపోవచ్చు. మత్తుగా/నీరసంగా ఉండటం అంటే ఏమిటో జాగ్రత్తగా వివరించాలి లేదా మత్తుగా ఉన్న బిడ్డ ఎలా కనిపిస్తుందో చేసి చూపించాలి. బిడ్డ ఎప్పుడూ సాధారణ చురుకుదనంతో లేకపోతే – దీనికి "లేదు" అని నమోదు చేయాలి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Being drowsy/lethargic means lacking strength or alertness, and having dullness in the eyes. The respondent may not easily recall this symptom. You should carefully explain what being drowsy/lethargic means or demonstrate how a drowsy/lethargic child looks. If the child never had normal alertness – record "No" for this.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`. Retains raw English/Latin token(s) `NO` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical English '(NO)' retained.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M358. `question / Id10294 / guidance_hint`
- **Item:** `question / Id10294 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">A swelling or lump in the breast that remains unresolved over a period of weeks during the period leading to death is a significant sign of potential cancer of the breast. This usually occurs in middle aged or elderly women. Although this is an internal sign, and hence may not be directly observed by respondents, this condition may have been brought to the notice of female caregivers in the family, and may trigger an attempt to seek health care. In some instances, the growth in the breast may break through the skin and cause a non healing ulcer. This is an openly observable sign, and is usually brought to the attention of caregivers, to clean and dress the wound. Hence, there is a high likelihood of recall when present. Also, there may have been an attempt to seek health care, with the potential for a medical opinion as to diagnosis. Clarify these aspects, and record all details in relevant sections of the questionnaire.</span>`
- **Previous Text:** `<span style="color:blue">మరణం సంభవించడానికి ముందు కొన్ని వారాల పాటు రొమ్ములో తగ్గని వాపు లేదా గడ్డ ఉండటం అనేది రొమ్ము క్యాన్సర్ వచ్చే అవకాశం ఉన్న ముఖ్యమైన లక్షణం. ఇది సాధారణంగా మధ్యవయస్కులు లేదా వృద్ధ మహిళలలో కనిపిస్తుంది. ఇది అంతర్గత లక్షణం అయినందున ప్రతివాదులు నేరుగా గమనించకపోవచ్చు, కానీ ఈ విషయం కుటుంబంలోని మహిళా సంరక్షకుల దృష్టికి వచ్చి ఉండవచ్చు, మరియు వైద్య సహాయం కోరడానికి దారితీసి ఉండవచ్చు. కొన్ని సందర్భాల్లో, రొమ్ములోని గడ్డ చర్మాన్ని చీల్చుకుని బయటకు వచ్చి మానని పుండుగా మారవచ్చు. ఇది స్పష్టంగా కనిపించే లక్షణం, మరియు గాయాన్ని శుభ్రం చేయడానికి, కట్టు కట్టడానికి సాధారణంగా సంరక్షకుల దృష్టికి వస్తుంది. అందువల్ల, ఇది ఉన్నప్పుడు గుర్తుండే అవకాశం ఎక్కువగా ఉంటుంది. అలాగే, వ్యాధి నిర్ధారణకు సంబంధించి వైద్యుల అభిప్రాయం కోసం చికిత్స తీసుకునే ప్రయత్నం జరిగి ఉండవచ్చు. ఈ విషయాలను స్పష్టం చేసుకుని, అన్ని వివరాలను ప్రశ్నావళిలోని సంబంధిత విభాగాలలో నమోదు చేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The presence of a persistent swelling or lump in the breast for several weeks prior to death is an important symptom indicating likely breast cancer. This is usually seen in middle-aged or older women. Because this is a private/internal sign, respondents might not directly observe it, however it might have come to the attention of female caregivers in the family, and led to seeking medical help. In some cases, a lump in the breast may break through the skin and turn into a non-healing ulcer. This is a clearly visible sign, and usually comes to caregivers' attention for cleaning and dressing the wound. Therefore, when present, it is highly likely to be remembered. Likewise, treatment might have been sought for doctors' opinion regarding diagnosis. Clarify these points and record all details in the relevant sections of the questionnaire.</span>`
- **Corrected Text:** `<span style="color:blue">మరణం సంభవించడానికి ముందు కొన్ని వారాల పాటు రొమ్ములో తగ్గని వాపు లేదా గడ్డ ఉండటం అనేది రొమ్ము క్యాన్సర్ వచ్చే అవకాశం ఉన్న ముఖ్యమైన లక్షణం. ఇది సాధారణంగా మధ్యవయస్కులు లేదా వృద్ధ మహిళలలో కనిపిస్తుంది. ఇది అంతర్గత లక్షణం అయినందున సమాధానమిచ్చే వ్యక్తులు నేరుగా గమనించకపోవచ్చు, కానీ ఈ విషయం కుటుంబంలోని మహిళా సంరక్షకుల దృష్టికి వచ్చి ఉండవచ్చు, మరియు వైద్య సహాయం కోరడానికి దారితీసి ఉండవచ్చు. కొన్ని సందర్భాల్లో, రొమ్ములోని గడ్డ చర్మాన్ని చీల్చుకుని బయటకు వచ్చి మానని పుండుగా మారవచ్చు. ఇది స్పష్టంగా కనిపించే లక్షణం, మరియు గాయాన్ని శుభ్రం చేయడానికి, కట్టు కట్టడానికి సాధారణంగా సంరక్షకుల దృష్టికి వస్తుంది. అందువల్ల, ఇది ఉన్నప్పుడు గుర్తుండే అవకాశం ఎక్కువగా ఉంటుంది. అలాగే, వ్యాధి నిర్ధారణకు సంబంధించి వైద్యుల అభిప్రాయం కోసం చికిత్స తీసుకునే ప్రయత్నం జరిగి ఉండవచ్చు. ఈ విషయాలను స్పష్టం చేసుకుని, అన్ని వివరాలను ప్రశ్నావళిలోని సంబంధిత విభాగాలలో నమోదు చేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Having a persistent swelling or lump in the breast for several weeks before death occurred is an important symptom of possible breast cancer. This is commonly seen in middle-aged or older women. Because this is an internal/intimate symptom, respondents may not have directly noticed it, but the matter might have come to the attention of female caregivers in the family and led to seeking medical help. In some cases, a lump in the breast may break through the skin and turn into a non-healing ulcer/sore. This is a clearly visible symptom and usually comes to caregivers' attention for cleaning and dressing the wound. Therefore, when present, it is more likely to be remembered. Also, an effort to seek treatment for a doctor's opinion regarding diagnosis might have occurred. Clarify these matters and record all details in the relevant sections of the questionnaire.</span>`
- **Clinical / Verbal Autopsy Rationale:** Glossary violation: uses `'ప్రతివాదులు'` (lit. 'defendants') instead of `'సమాధానమిచ్చే వ్యక్తులు'` ('respondents'). (BT note: Note formal term 'ప్రతివాదులు' (lit. defendants/respondents) used once here instead of 'సమాధానమిచ్చే వ్యక్తి'.)

### M359. `question / Id10296 / guidance_hint`
- **Item:** `question / Id10296 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This question is to confirm whether the deceased had attained puberty/menarche, with monthly cycles of bleeding from the womb. If “yes”, the cause of her death could potentially be linked to pregnancy-related conditions. Some probing or clarification may be necessary if the deceased was very young (e.g. 12–15 years); otherwise in most instances, this question would be straightforward with a straightforward response. If the answer is “NO”, please ensure that there was no chance that the deceased had recently been pregnant. If "NO/DK/Ref", then skip to Id10301.</span>`
- **Previous Text:** `<span style="color:blue">గర్భాశయం నుండి ప్రతి నెలా రక్తం కారడం ద్వారా మరణించిన వ్యక్తి రజస్వల అయ్యారో/పెద్దమనిషి అయ్యారో లేదో నిర్ధారించడానికి ఈ ప్రశ్న ఉద్దేశించబడింది. ఒకవేళ సమాధానం “అవును” అయితే, ఆమె మరణం గర్భధారణ సంబంధిత సమస్యలతో ముడిపడి ఉండే అవకాశం ఉంది. మరణించిన వ్యక్తి చాలా చిన్న వయస్సులో (ఉదాహరణకు 12–15 సంవత్సరాలు) ఉన్నట్లయితే కొంత వివరంగా అడగడం లేదా స్పష్టత తీసుకోవడం అవసరం కావచ్చు; ఇతర సందర్భాల్లో, ఈ ప్రశ్న సరళమైన సమాధానంతో నేరుగా ఉంటుంది. సమాధానం “కాదు” అయితే, మరణించిన వ్యక్తి ఇటీవల గర్భిణి అయి ఉండే అవకాశం ఏమీ లేదని దయచేసి నిర్ధారించుకోండి. ఒకవేళ సమాధానం "కాదు/తెలియదు/నిరాకరించారు" అయితే, Id10301కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is intended to confirm whether the deceased person had reached menarche/puberty through monthly bleeding from the uterus. If the answer is “Yes”, there is a possibility her death may be linked to pregnancy-related complications. If the deceased was very young (for example 12–15 years), probing in some detail or seeking clarification may be needed; in other cases, this question is straightforward with a simple answer. If the answer is “No”, please confirm there is no chance at all that the deceased was recently pregnant. If the answer is "No/Don't know/Refused", go to Id10301.</span>`
- **Corrected Text:** `<span style="color:blue">గర్భాశయం నుండి ప్రతి నెలా రక్తం కారడం ద్వారా మరణించిన వ్యక్తి రజస్వల అయ్యారో/పెద్దమనిషి అయ్యారో లేదో నిర్ధారించడానికి ఈ ప్రశ్న ఉద్దేశించబడింది. ఒకవేళ సమాధానం “అవును” అయితే, ఆమె మరణం గర్భధారణ సంబంధిత సమస్యలతో ముడిపడి ఉండే అవకాశం ఉంది. మరణించిన వ్యక్తి చాలా చిన్న వయస్సులో (ఉదాహరణకు 12–15 సంవత్సరాలు) ఉన్నట్లయితే కొంత వివరంగా అడగడం లేదా స్పష్టత తీసుకోవడం అవసరం కావచ్చు; ఇతర సందర్భాల్లో, ఈ ప్రశ్న సరళమైన సమాధానంతో నేరుగా ఉంటుంది. సమాధానం “లేదు” అయితే, మరణించిన వ్యక్తి ఇటీవల గర్భిణి అయి ఉండే అవకాశం ఏమీ లేదని దయచేసి నిర్ధారించుకోండి. ఒకవేళ సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10301 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is intended to determine whether the deceased person had reached menarche/puberty through monthly bleeding from the uterus. If the answer is “Yes”, there is a possibility that her death is linked to pregnancy-related problems. If the deceased person was at a very young age (for example, 12–15 years), some detailed probing or clarification may be required; in other cases, this question will be straightforward with a simple answer. If the answer is “No”, please confirm that there is no possibility that the deceased person was recently pregnant. If the answer is "No/Don't know/Refused to answer", go to Id10301.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`. Retains raw English/Latin token(s) `Id10301` inside Telugu-script string; localize/transliterate into Telugu script. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M360. `question / Id10299 / guidance_hint`
- **Item:** `question / Id10299 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This question is relevant for women who may have experienced the natural menopause, or stoppage of regular monthly cycles of bleeding that happens during late adulthood. There may be a local language term or phrase for menopause, which should be used in the translated version of the questionnaire, and use the local term to probe. If the deceased has attained menopause, one could exclude the possibility of pregnancy related deaths. If the response is "YES", go to Id10300. If "NO/DK/Ref", go to Id10301.</span>`
- **Previous Text:** `<span style="color:blue">ఈ ప్రశ్న సహజంగా మెనోపాజ్ (ముట్లుడిగిపోవడం/నెలసరి ఆగిపోవడం) లేదా వయసు పైబడినప్పుడు సాధారణంగా నెలకు ఒకసారి వచ్చే రుతుక్రమంలో రక్తం కారడం ఆగిపోయిన స్త్రీలకు వర్తిస్తుంది. మెనోపాజ్ కోసం స్థానిక భాషా పదం లేదా వాడుక పదం ఉండవచ్చు, దానిని ప్రశ్నావళి అనువాదంలో ఉపయోగించాలి మరియు వివరాలు తెలుసుకోవడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి. మరణించిన వ్యక్తి మెనోపాజ్ దశకు చేరుకున్నట్లయితే, గర్భధారణ సంబంధిత మరణాల అవకాశాన్ని మినహాయించవచ్చు. సమాధానం "అవును" అయితే, Id10300 కి వెళ్లండి. "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10301 కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question applies to women whose normal monthly menstrual bleeding has stopped naturally due to menopause (stopping of periods) or advancing age. There may be a local language term or colloquial word for menopause, which should be used in the questionnaire translation, and use that local term to find out details. If the deceased person had reached menopause, the possibility of pregnancy-related deaths can be excluded. If the answer is "Yes", go to Id10300. If "No/Don't know/Refused to say", go to Id10301.</span>`
- **Corrected Text:** `<span style="color:blue">ఈ ప్రశ్న సహజంగా మెనోపాజ్ (ముట్లుడిగిపోవడం/నెలసరి ఆగిపోవడం) లేదా వయసు పైబడినప్పుడు సాధారణంగా నెలకు ఒకసారి వచ్చే రుతుక్రమంలో రక్తం కారడం ఆగిపోయిన స్త్రీలకు వర్తిస్తుంది. మెనోపాజ్ కోసం స్థానిక భాషా పదం లేదా వాడుక పదం ఉండవచ్చు, దానిని ప్రశ్నావళి అనువాదంలో ఉపయోగించాలి మరియు వివరాలు తెలుసుకోవడానికి ఆ స్థానిక పదాన్ని ఉపయోగించండి. మరణించిన వ్యక్తి మెనోపాజ్ దశకు చేరుకున్నట్లయితే, గర్భధారణ సంబంధిత మరణాల అవకాశాన్ని మినహాయించవచ్చు. సమాధానం "అవును" అయితే, Id10300 కి వెళ్లండి. "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10301 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question applies to women who have reached natural menopause (cessation of menses/monthly periods stopping) or whose normal once-a-month menstrual bleeding has stopped upon advancing age. There may be a local language term or colloquial word for menopause, which should be used in the questionnaire translation, and use that local term to probe for details. If the deceased person had reached the menopause stage, the possibility of pregnancy-related deaths can be excluded. If the answer is "Yes", go to Id10300. If "No/Don't know/Refused to answer", go to Id10301.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M361. `question / Id10301 / guidance_hint`
- **Item:** `question / Id10301 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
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
<span style="color:blue">మరణానికి ముందు వారంలో యోని నుండి అధికంగా రక్తం కారడం అనేది చివరి అనారోగ్యానికి సంబంధించినది కావచ్చు. ఈ అధికంగా రక్తం కారడం అనేది గర్భధారణ, పురిటి నొప్పులు, ప్రసవానికి సంబంధించినది కావచ్చు లేదా వీటిలో దేనికీ సంబంధం లేనిది కావచ్చు. ఏది ఏమైనప్పటికీ, మరణానికి ముందు వారంలో యోని నుండి రక్తం కారడానికి సంబంధించిన సమాధానాన్ని ఇక్కడ నమోదు చేయండి. ప్రసవం సమయంలో మరియు ప్రసవం అయిన వెంటనే కొంతమేర రక్తం కారడం సహజంగా జరుగుతుంది, దీనిని సాధారణంగా పురుడు పోసేవారు ప్రామాణిక పద్ధతుల ద్వారా నియంత్రిస్తారు. సులభంగా అదుపులోకి రాని మరియు చాలా గంటల పాటు నిరంతరంగా కొనసాగే రక్తం కారడాన్ని అధికంగా రక్తం కారడంగా పరిగణించవచ్చు, మరియు దీనిని పురుడు పోసే బృందం కుటుంబ సభ్యులకు తెలియజేయవచ్చు, ముఖ్యంగా ప్రసవం జరిగిన వెంటనే వచ్చిన వారంలో ఇది జరిగిందా అనేది గుర్తుచేసుకోవచ్చు. మరోవైపు, ఏ వయస్సు వారికైనా గర్భధారణ లేదా ప్రసవంతో సంబంధం లేకుండా కూడా అధికంగా రక్తం కారడం జరగవచ్చు. బహిష్టు సమయంలో రక్తం కారడానికి సంబంధించి, ఒక స్త్రీకి 7 రోజుల (1 వారం) కంటే ఎక్కువ రక్తం కారినా, లేదా రోజుకు పూర్తిగా తడిసిన ఆరు కంటే ఎక్కువ శానిటరీ ప్యాడ్‌లను ఉపయోగించినా దానిని అధికంగా పరిగణించవచ్చు. "అధికం" అనే పదాన్ని అలాగే మరణానికి ముందు కొన్ని రోజుల్లో జరిగిన విషయాన్ని స్పష్టం చేసి, దానికి తగినట్లుగా సమాధానాన్ని నమోదు చేయండి.</span>
<span style="color:blue">గమనిక:</span>
<span style="color:blue">● ఎప్పుడూ బహిష్టు కాలేదని తెలిపిన మహిళల విషయంలో (అంటే, Id10296=NO), Id10305కి వెళ్లండి. ఇది మాతృ మరణం కాదని నిర్ధారించుకోవడానికి మరియు Id10296 కు తప్పుడు ప్రతికూల సమాధానాలను నివారించడానికి Id10305-10308 ప్రశ్నలు అడుగుతారు.</span>
<span style="color:blue">● మెనోపాజ్ (నెలసరి ఆగిపోవడం) వచ్చినట్లు నివేదించబడిన 50 సంవత్సరాలు లేదా అంతకంటే ఎక్కువ వయస్సు ఉన్న మహిళల విషయంలో (అంటే, Id10299=YES), Id10301 తర్వాత Id10340కి వెళ్లండి.</span>
<span style="color:blue">● మెనోపాజ్ వచ్చినట్లు నివేదించబడిన 40 నుండి 50 సంవత్సరాల వయస్సు గల మహిళల విషయంలో (అంటే, Id10299=YES), Id10305కి వెళ్లండి. ఇది మాతృ మరణం కాదని నిర్ధారించుకోవడానికి మరియు Id10299 కు తప్పుడు అనుకూల సమాధానాలను నివారించడానికి Id10305-10308 ప్రశ్నలు అడుగుతారు.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Excessive vaginal bleeding in the week before death may be related to the final illness. This excessive bleeding may be related to pregnancy, labour pains, delivery, or unrelated to any of these. In any case, record here the answer regarding vaginal bleeding in the week before death. Some degree of bleeding occurs naturally during delivery and immediately after delivery, which birth attendants normally control through standard procedures. Bleeding that is not easily controlled and continues non-stop for many hours can be considered excessive bleeding, and the delivery team may inform family members of this; in particular, it can be recalled whether this occurred in the week immediately following delivery. On the other hand, excessive bleeding can also occur at any age unrelated to pregnancy or childbirth. Regarding menstrual bleeding, if a woman bleeds for more than 7 days (1 week), or uses more than six fully soaked sanitary pads per day, it can be considered excessive. Clarify the term "excessive" as well as its occurrence in the few days prior to death, and record the answer accordingly.</span>
<span style="color:blue">Note:</span>
<span style="color:blue">● For women reported to have never menstruated (i.e., Id10296=NO), go to Id10305. Questions Id10305-10308 are asked to confirm this is not a maternal death and to avoid false negative answers to Id10296.</span>
<span style="color:blue">● For women aged 50 years or older reported to have reached menopause (stopping of periods) (i.e., Id10299=YES), go to Id10340 after Id10301.</span>
<span style="color:blue">● For women aged 40 to 50 years reported to have reached menopause (i.e., Id10299=YES), go to Id10305. Questions Id10305-10308 are asked to confirm this is not a maternal death and to avoid false positive answers to Id10299.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">మరణానికి ముందు వారంలో యోని నుండి అధికంగా రక్తం కారడం అనేది చివరి అనారోగ్యానికి సంబంధించినది కావచ్చు. ఈ అధికంగా రక్తం కారడం అనేది గర్భధారణ, పురిటి నొప్పులు, ప్రసవానికి సంబంధించినది కావచ్చు లేదా వీటిలో దేనికీ సంబంధం లేనిది కావచ్చు. ఏది ఏమైనప్పటికీ, మరణానికి ముందు వారంలో యోని నుండి రక్తం కారడానికి సంబంధించిన సమాధానాన్ని ఇక్కడ నమోదు చేయండి. ప్రసవం సమయంలో మరియు ప్రసవం అయిన వెంటనే కొంతమేర రక్తం కారడం సహజంగా జరుగుతుంది, దీనిని సాధారణంగా పురుడు పోసేవారు ప్రామాణిక పద్ధతుల ద్వారా నియంత్రిస్తారు. సులభంగా అదుపులోకి రాని మరియు చాలా గంటల పాటు నిరంతరంగా కొనసాగే రక్తం కారడాన్ని అధికంగా రక్తం కారడంగా పరిగణించవచ్చు, మరియు దీనిని పురుడు పోసే బృందం కుటుంబ సభ్యులకు తెలియజేయవచ్చు, ముఖ్యంగా ప్రసవం జరిగిన వెంటనే వచ్చిన వారంలో ఇది జరిగిందా అనేది గుర్తుచేసుకోవచ్చు. మరోవైపు, ఏ వయస్సు వారికైనా గర్భధారణ లేదా ప్రసవంతో సంబంధం లేకుండా కూడా అధికంగా రక్తం కారడం జరగవచ్చు. బహిష్టు సమయంలో రక్తం కారడానికి సంబంధించి, ఒక స్త్రీకి 7 రోజుల (1 వారం) కంటే ఎక్కువ రక్తం కారినా, లేదా రోజుకు పూర్తిగా తడిసిన ఆరు కంటే ఎక్కువ శానిటరీ ప్యాడ్‌లను ఉపయోగించినా దానిని అధికంగా పరిగణించవచ్చు. "అధికం" అనే పదాన్ని అలాగే మరణానికి ముందు కొన్ని రోజుల్లో జరిగిన విషయాన్ని స్పష్టం చేసి, దానికి తగినట్లుగా సమాధానాన్ని నమోదు చేయండి.</span>
<span style="color:blue">గమనిక:</span>
<span style="color:blue">● ఎప్పుడూ బహిష్టు కాలేదని తెలిపిన మహిళల విషయంలో (అంటే, Id10296=లేదు), Id10305 కి వెళ్లండి. Id10305-10308 ప్రశ్నలను ఇది మాతృ మరణం కాదని నిర్ధారించుకోవడానికి మరియు Id10296 కు తప్పుడు ప్రతికూల సమాధానాలను నివారించడానికి అడుగుతారు.</span>
<span style="color:blue">● మెనోపాజ్ (నెలసరి ఆగిపోవడం) వచ్చినట్లు నివేదించబడిన 50 సంవత్సరాలు లేదా అంతకంటే ఎక్కువ వయస్సు ఉన్న మహిళల విషయంలో (అంటే, Id10299=అవును), Id10301 తర్వాత Id10340 కి వెళ్లండి.</span>
<span style="color:blue">● మెనోపాజ్ వచ్చినట్లు నివేదించబడిన 40 నుండి 50 సంవత్సరాల వయస్సు గల మహిళల విషయంలో (అంటే, Id10299=అవును), Id10305 కి వెళ్లండి. Id10305-10308 ప్రశ్నలను ఇది మాతృ మరణం కాదని నిర్ధారించుకోవడానికి మరియు Id10299 కు తప్పుడు అనుకూల సమాధానాలను నివారించడానికి అడుగుతారు.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">Excessive vaginal bleeding in the week before death may be related to the final illness. This excessive bleeding may be related to pregnancy, labor pains, or delivery, or unrelated to any of these. Whatever the case, record here the answer regarding vaginal bleeding in the week before death. Some bleeding occurs naturally during delivery and immediately after delivery, which birth attendants usually control using standard methods. Bleeding that does not come under control easily and continues uninterrupted for many hours can be considered excessive bleeding, and the delivery team may inform family members of this, especially recalling if it happened in the week immediately following delivery. On the other hand, excessive bleeding can also occur at any age unrelated to pregnancy or delivery. Regarding menstrual bleeding, if a woman bleeds for more than 7 days (1 week), or uses more than six fully soaked sanitary pads per day, it can be considered excessive. Clarify the term "excessive" as well as what happened in the few days before death, and record the answer accordingly.</span>
<span style="color:blue">Note:</span>
<span style="color:blue">● For women reported to have never menstruated (i.e., Id10296=No), go to Id10305. Questions Id10305-10308 are asked to confirm that this is not a maternal death and to avoid false negative answers to Id10296.</span>
<span style="color:blue">● For women aged 50 years or older reported to have reached menopause (cessation of monthly periods) (i.e., Id10299=Yes), go to Id10340 after Id10301.</span>
<span style="color:blue">● For women aged 40 to 50 years reported to have reached menopause (i.e., Id10299=Yes), go to Id10305. Questions Id10305-10308 are asked to confirm that this is not a maternal death and to avoid false positive answers to Id10299.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. ID code count/order divergence vs EN (`['Id10296', 'Id10305', 'Id10296', 'Id10305', 'Id10299', 'Id10301', 'Id10340', 'Id10299', 'Id10305', 'Id10308']` vs EN source repeating `Id10305` differently) + retains raw `'NO'`/`'YES'` in ODK logic. Retains raw English/Latin token(s) `NO, Id10305, YES, Id10340` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English 'NO' and 'YES' retained in logic expressions ('Id10296=NO', 'Id10299=YES').) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M362. `question / Id10302 / guidance_hint`
- **Item:** `question / Id10302 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is to identify if the deceased was known to be pregnant or could have potentially been pregnant at the time of death. In some instances of early pregnancy, the overdue period may not be known even to close female relatives. However, in more advanced pregnancies, beyond 2–3 months, this is generally known by members of the household. Probe carefully and record the response. If the woman was known to be pregnant at death or died during labour or delivery, then the answer to the question should be “YES”. If "NO/DK/Ref", skip to Id10305.</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తి మరణించే సమయానికి గర్భిణి అని తెలిసి ఉన్నారా లేదా గర్భిణి అయి ఉండే అవకాశం ఉందా అని గుర్తించడానికి ఈ ప్రశ్న ఉద్దేశించబడింది. ప్రారంభ గర్భధారణ సమయాల్లో కొన్ని సందర్భాల్లో, నెలసరి ఆలస్యం కావడం అనేది దగ్గరి మహిళా బంధువులకు కూడా తెలియకపోవచ్చు. అయితే, 2–3 నెలలు దాటిన తర్వాత సాధారణంగా కుటుంబ సభ్యులకు ఇది తెలుస్తుంది. జాగ్రత్తగా వివరాలు అడిగి సమాధానాన్ని నమోదు చేయండి. ఆ మహిళ మరణించే సమయానికి గర్భిణి అని తెలిసినా లేదా పురిటి నొప్పులు లేదా ప్రసవం సమయంలో మరణించినా, ఈ ప్రశ్నకు సమాధానం “అవును” (YES) అని ఉండాలి. ఒకవేళ "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" (NO/DK/Ref) అయితే, Id10305కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is intended to identify whether the deceased person was known to be pregnant or might possibly have been pregnant at the time of death. In some cases during early pregnancy, a delayed period might not be known even to close female relatives. However, after 2–3 months have passed, family members usually know this. Probe carefully for details and record the answer. If the woman was known to be pregnant at the time of death or died during labour pains or delivery, the answer to this question must be “Yes” (YES). If "No/Don't know/Refused to say" (NO/DK/Ref), go to Id10305.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తి మరణించే సమయానికి గర్భిణి అని తెలిసి ఉన్నారా లేదా గర్భిణి అయి ఉండే అవకాశం ఉందా అని గుర్తించడానికి ఈ ప్రశ్న ఉద్దేశించబడింది. ప్రారంభ గర్భధారణ సమయాల్లో కొన్ని సందర్భాల్లో, నెలసరి ఆలస్యం కావడం అనేది దగ్గరి మహిళా బంధువులకు కూడా తెలియకపోవచ్చు. అయితే, 2–3 నెలలు దాటిన తర్వాత సాధారణంగా కుటుంబ సభ్యులకు ఇది తెలుస్తుంది. జాగ్రత్తగా వివరాలు అడిగి సమాధానాన్ని నమోదు చేయండి. ఆ మహిళ మరణించే సమయానికి గర్భిణి అని తెలిసినా లేదా పురిటి నొప్పులు లేదా ప్రసవం సమయంలో మరణించినా, ఈ ప్రశ్నకు సమాధానం “అవును” అని ఉండాలి. ఒకవేళ "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10305 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is intended to identify whether the deceased person was known to be pregnant or might possibly have been pregnant at the time of death. In some cases during early pregnancy, a delayed period may not be known even to close female relatives. However, after 2–3 months have passed, family members usually know about it. Probe carefully for details and record the answer. Whether the woman was known to be pregnant at the time of death or died during labor pains or delivery, the answer to this question should be “Yes”. If "No/Don't know/Refused to answer", go to Id10305.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `YES, NO/DK/Ref, Id10305` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical English '(YES)' and '(NO/DK/Ref)' retained.)

### M363. `question / Id10303 / guidance_hint`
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
<span style="color:blue">ఒకవేళ తెలిస్తే, గర్భధారణ యొక్క సంభావ్య వ్యవధిని స్పష్టం చేయడానికి ఈ ప్రశ్న ఉపయోగపడుతుంది. ప్రారంభ దశల్లో, కుటుంబం ఏదైనా నిర్దిష్ట గర్భధారణ పరీక్ష చేసి దాని ఫలితం తెలుసుకుంటే తప్ప, నెలసరి సమయం దాటిపోవడం వల్ల గర్భధారణ ఖచ్చితంగా నిర్ధారణ కాకపోవచ్చు. అయినప్పటికీ, ఈ రకమైన సమాచారం మరణం ప్రారంభ గర్భధారణకు సంబంధించినదా కాదా అని నిర్ధారించడంలో సహాయపడుతుంది. 1 వారం కంటే తక్కువ = 0 వారాలు. వారాల సంఖ్యను లెక్కించడానికి 7 రోజులు = 1 వారం అని పరిగణించండి. చెల్లుబాటు అయ్యే సమాధానం 0 నుండి 99 మధ్య ఉంటుంది. సమాధానం 98 వారాల కంటే ఎక్కువ ఉంటే, దాన్ని ధృవీకరించుకుని “98” అని నమోదు చేయండి. నెలసరి సమయం ఎంత కాలం దాటిపోయిందో సమాధానమిచ్చే వ్యక్తి కచ్చితంగా గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా ముఖ్యమైన సమాచారాన్ని నమోదు చేయడానికి సూచించి రాయండి. ఒకవేళ నెలసరి సమయం దాటిపోతే:</span>
<span style="color:blue">● 4 వారాల కంటే తక్కువ - ఇంటర్వ్యూయర్ 3 వారాలు అని నమోదు చేయాలి;</span>
<span style="color:blue">● కనీసం 4 వారాలు – ఇంటర్వ్యూయర్ 5 వారాలు అని నమోదు చేయాలి. తెలియకపోతే “99” నమోదు చేయండి. తిరస్కరిస్తే “88” నమోదు చేయండి.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">If known, this question is useful for clarifying the likely duration of pregnancy. In early stages, unless the family performed a specific pregnancy test and knew its result, pregnancy might not be definitively confirmed just from an overdue period. Nevertheless, this type of information helps determine whether the death is related to early pregnancy or not. Less than 1 week = 0 weeks. Consider 7 days = 1 week to calculate the number of weeks. A valid answer is between 0 and 99. If the answer is more than 98 weeks, verify it and enter “98”. If the respondent cannot recall exactly how long the period was overdue, prompt to capture medically important information and write. If the period was overdue by:</span>
<span style="color:blue">● Less than 4 weeks - interviewer should enter 3 weeks;</span>
<span style="color:blue">● At least 4 weeks – interviewer should enter 5 weeks. If unknown enter “99”. If refused enter “88”.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">ఒకవేళ తెలిస్తే, గర్భధారణ యొక్క సంభావ్య వ్యవధిని స్పష్టం చేయడానికి ఈ ప్రశ్న ఉపయోగపడుతుంది. ప్రారంభ దశల్లో, కుటుంబం ఏదైనా నిర్దిష్ట గర్భధారణ పరీక్ష చేసి దాని ఫలితం తెలుసుకుంటే తప్ప, నెలసరి సమయం దాటిపోవడం వల్ల గర్భధారణ ఖచ్చితంగా నిర్ధారణ కాకపోవచ్చు. అయినప్పటికీ, ఈ రకమైన సమాచారం మరణం ప్రారంభ గర్భధారణకు సంబంధించినదా కాదా అని నిర్ధారించడంలో సహాయపడుతుంది. 1 వారం కంటే తక్కువ = 0 వారాలు. వారాల సంఖ్యను లెక్కించడానికి 7 రోజులు = 1 వారం అని పరిగణించండి. చెల్లుబాటు అయ్యే సమాధానం 0 నుండి 99 మధ్య ఉంటుంది. సమాధానం 98 వారాల కంటే ఎక్కువ ఉంటే, దాన్ని ధృవీకరించుకుని “98” అని నమోదు చేయండి. నెలసరి సమయం ఎంత కాలం దాటిపోయిందో సమాధానమిచ్చే వ్యక్తి కచ్చితంగా గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా ముఖ్యమైన సమాచారాన్ని నమోదు చేయడానికి సూచించి రాయండి. ఒకవేళ నెలసరి సమయం దాటిపోతే:</span>
<span style="color:blue">● 4 వారాల కంటే తక్కువ - ఇంటర్వ్యూయర్ 3 వారాలు అని నమోదు చేయాలి;</span>
<span style="color:blue">● కనీసం 4 వారాలు – ఇంటర్వ్యూయర్ 5 వారాలు అని నమోదు చేయాలి. తెలియకపోతే “99” నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే “88” నమోదు చేయండి.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">If known, this question helps clarify the probable duration of pregnancy. In early stages, pregnancy might not be definitively confirmed by an overdue period unless the family did a specific pregnancy test and knew its result. Nevertheless, this type of information helps determine whether the death was related to early pregnancy or not. Less than 1 week = 0 weeks. To calculate the number of weeks, consider 7 days = 1 week. A valid answer is between 0 and 99. If the answer is more than 98 weeks, verify it and enter “98”. If the respondent cannot recall accurately how long the period was overdue, probe and record to capture medically important information. If the period was overdue by:</span>
<span style="color:blue">● Less than 4 weeks - the interviewer should enter 3 weeks;</span>
<span style="color:blue">● At least 4 weeks – the interviewer should enter 5 weeks. If unknown, enter “99”. If they refuse to answer, enter “88”.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: uses rejected `'తిరస్కరించు'` instead of glossary `'నిరాకరించు'`.

### M364. `question / Id10305 / guidance_hint`
- **Item:** `question / Id10305 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This question aims to determine if the deceased was pregnant at the time of death. That is, a “YES” response to this question means a foetus or baby remained in the mother’s body after she died. If she was already in labour or actively aborting - please answer “NO” to this question. Knowledge of pregnancy may be obvious after about 3 months. However, earlier than this, when the period is overdue only by a few weeks, it may be known to only immediate relatives such as the husband or sister. Confirmation of pregnancy is an important diagnostic contribution to the cause of death. Note that the question will be asked even following a “NO” response to Id10296 (Did she ever have a period or menstruate). This is to ensure that all pregnant women are captured, such as the case of a young woman getting pregnant before observing her first period, or in the case of a false negative response to Id10296. If the response to Id10305 is "YES", then skip to question Id10304. If the respondent states that she was not pregnant or that the death occurred during or after delivery when she was already not carrying the foetus/baby, record the answer to this question as "NO"; and proceed to the next question. If the response to Id10305 is "DK/Ref", continue to the next question. </span>`
- **Previous Text:** `<span style="color:blue">ఈ ప్రశ్న యొక్క ముఖ్య ఉద్దేశం మరణించిన వ్యక్తి మరణం సంభవించిన సమయంలో గర్భిణిగా ఉన్నారా లేదా అని తెలుసుకోవడం. అంటే, ఈ ప్రశ్నకు “అవును” అని సమాధానం వస్తే, ఆమె మరణించిన తర్వాత కూడా పిండం లేదా బిడ్డ తల్లి శరీరంలోనే ఉండిపోయిందని అర్థం. ఆమెకు అప్పటికే పురిటి నొప్పులు వస్తూ ఉంటే లేదా గర్భం పోతూ/తీయించుకుంటూ ఉంటే - దయచేసి ఈ ప్రశ్నకు “కాదు” అని సమాధానం ఇవ్వండి. గర్భధారణ గురించి దాదాపు 3 నెలల తర్వాత స్పష్టంగా తెలియవచ్చు. కానీ, అంతకంటే ముందు, నెలసరి కొన్ని వారాలు మాత్రమే ఆలస్యమైనప్పుడు, భర్త లేదా సోదరి వంటి సన్నిహిత బంధువులకు మాత్రమే తెలియవచ్చు. గర్భధారణను నిర్ధారించడం అనేది మరణ కారణం తెలుసుకోవడంలో ముఖ్యమైన పాత్ర పోషిస్తుంది. Id10296 (ఆమెకు ఎప్పుడైనా నెలసరి లేదా ఋతుస్రావం అయ్యిందా) ప్రశ్నకు “కాదు” అనే సమాధానం వచ్చినప్పటికీ ఈ ప్రశ్న అడగబడుతుందని గమనించండి. మొదటిసారి నెలసరి రాకముందే ఒక యువతి గర్భం దాల్చిన సందర్భంలో లేదా Id10296 ప్రశ్నకు పొరపాటున తప్పుడు సమాధానం వచ్చిన సందర్భంలో, గర్భిణులందరి వివరాలూ నమోదయ్యేలా చూడటానికి ఇది ఉపయోగపడుతుంది. Id10305 ప్రశ్నకు సమాధానం "అవును" అయితే, Id10304 ప్రశ్నకు వెళ్లండి. ఆమె గర్భిణి కాదని లేదా ఆమె కడుపులో పిండం/బిడ్డ లేనప్పుడు, ప్రసవం సమయంలో లేదా ప్రసవం తర్వాత మరణం సంభవించిందని సమాధానమిచ్చే వ్యక్తి చెబితే, ఈ ప్రశ్నకు సమాధానాన్ని "కాదు" అని నమోదు చేసి, తర్వాతి ప్రశ్నకు వెళ్లండి. Id10305 ప్రశ్నకు సమాధానం "DK/Ref" (తెలియదు/చెప్పడానికి నిరాకరించారు) అయితే, తర్వాతి ప్రశ్నకు కొనసాగండి. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The main purpose of this question is to find out whether the deceased person was pregnant at the time death occurred. That is, if the answer to this question is “Yes”, it means the fetus or baby remained inside the mother's body even after she died. If she was already having labour pains or miscarrying/undergoing abortion - please answer “No” to this question. Pregnancy becomes clearly apparent after about 3 months. However, before that, when a period is delayed by only a few weeks, only close relatives such as a husband or sister may know. Confirming pregnancy plays an important role in determining the cause of death. Note that this question is asked even if the answer to question Id10296 (did she ever have a period or menstruation) was “No”. This is useful to ensure all pregnant women are captured in case a young girl conceived before her first period or in case a wrong answer was mistakenly recorded for question Id10296. If the answer to question Id10305 is "Yes", go to question Id10304. If the respondent states she was not pregnant or that death occurred during delivery or after delivery when there was no fetus/baby in her womb, record the answer to this question as "No" and proceed to the next question. If the answer to question Id10305 is "DK/Ref" (Don't know/Refused to say), continue to the next question. </span>`
- **Corrected Text:** `<span style="color:blue">ఈ ప్రశ్న యొక్క ముఖ్య ఉద్దేశం మరణించిన వ్యక్తి మరణం సంభవించిన సమయంలో గర్భిణిగా ఉన్నారా లేదా అని తెలుసుకోవడం. అంటే, ఈ ప్రశ్నకు “అవును” అని సమాధానం వస్తే, ఆమె మరణించిన తర్వాత కూడా పిండం లేదా బిడ్డ తల్లి శరీరంలోనే ఉండిపోయిందని అర్థం. ఆమెకు అప్పటికే పురిటి నొప్పులు వస్తూ ఉంటే లేదా గర్భం పోతూ/తీయించుకుంటూ ఉంటే - దయచేసి ఈ ప్రశ్నకు “లేదు” అని సమాధానం ఇవ్వండి. గర్భధారణ గురించి దాదాపు 3 నెలల తర్వాత స్పష్టంగా తెలియవచ్చు. కానీ, అంతకంటే ముందు, నెలసరి కొన్ని వారాలు మాత్రమే ఆలస్యమైనప్పుడు, భర్త లేదా సోదరి వంటి సన్నిహిత బంధువులకు మాత్రమే తెలియవచ్చు. గర్భధారణను నిర్ధారించడం అనేది మరణ కారణం తెలుసుకోవడంలో ముఖ్యమైన పాత్ర పోషిస్తుంది. Id10296 (ఆమెకు ఎప్పుడైనా నెలసరి లేదా ఋతుస్రావం అయ్యిందా) ప్రశ్నకు “లేదు” అనే సమాధానం వచ్చినప్పటికీ ఈ ప్రశ్న అడగబడుతుందని గమనించండి. మొదటిసారి నెలసరి రాకముందే ఒక యువతి గర్భం దాల్చిన సందర్భంలో లేదా Id10296 ప్రశ్నకు పొరపాటున తప్పుడు సమాధానం వచ్చిన సందర్భంలో, గర్భిణులందరి వివరాలూ నమోదయ్యేలా చూడటానికి ఇది ఉపయోగపడుతుంది. Id10305 ప్రశ్నకు సమాధానం "అవును" అయితే, Id10304 ప్రశ్నకు వెళ్లండి. ఆమె గర్భిణి కాదని లేదా ఆమె కడుపులో పిండం/బిడ్డ లేనప్పుడు, ప్రసవం సమయంలో లేదా ప్రసవం తర్వాత మరణం సంభవించిందని సమాధానమిచ్చే వ్యక్తి చెబితే, ఈ ప్రశ్నకు సమాధానాన్ని "లేదు" అని నమోదు చేసి, తర్వాతి ప్రశ్నకు వెళ్లండి. Id10305 ప్రశ్నకు సమాధానం "తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, తర్వాతి ప్రశ్నకు కొనసాగండి. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The main purpose of this question is to find out whether or not the deceased person was pregnant at the time death occurred. That is, if the answer to this question comes as “Yes”, it means that even after she died, the fetus or baby remained inside the mother's body. If she was already having labor pains or was having a miscarriage/getting an abortion - please answer “No” to this question. Pregnancy may become clearly known after about 3 months. However, before that, when the monthly period is delayed by only a few weeks, it may be known only to close relatives like a husband or sister. Confirming pregnancy plays an important role in finding out the cause of death. Note that this question is asked even if the answer “No” was received for question Id10296 (Did she ever have a monthly period or menstruation). This is useful to ensure that details of all pregnant women are recorded in the event a young woman became pregnant before having her monthly period for the first time, or in the event a wrong answer was mistakenly received for question Id10296. If the answer to question Id10305 is "Yes", go to question Id10304. If the person answering says that she was not pregnant, or that death occurred during delivery or after delivery when there was no fetus/baby in her womb/abdomen, record the answer to this question as "No", and go to the next question. If the answer to question Id10305 is "Don't know/Refused to answer", continue to the next question. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`; retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `DK/Ref` inside Telugu-script string; localize/transliterate into Telugu script.; Round 2: remove redundant parenthetical '(తెలియదు/చెప్పడానికి నిరాకరించారు)'. (BT note: English '"DK/Ref"' retained.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M365. `question / Id10312 / guidance_hint`
- **Item:** `question / Id10312 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is to confirm whether the death occurred during the process of delivering the baby, i.e. the death occurred after the labour pains had started and some signs of progression of labour had been observed. However, the death occurred before the delivery was completed. Complete delivery is defined as delivery of the baby. Cases in which death occurs from incomplete placental delivery should be considered post partum. This determination may be sometimes difficult for respondents who are not familiar with the process of labour – hence the choice of respondent is important – where available, a female relative with close proximity should be chosen as the respondent, even if not a member of the household. A “YES” response to this question excludes women dying during abortion or miscarriage. If the answer is "YES", then skip to Id10309. If the answer is "NO/DK/Ref", continue to Id10313. </span>`
- **Previous Text:** `<span style="color:blue">ఈ ప్రశ్న, బిడ్డను ప్రసవించే ప్రక్రియలో మరణం సంభవించిందా లేదా అని నిర్ధారించడానికి ఉద్దేశించబడింది, అంటే పురిటి నొప్పులు ప్రారంభమైన తర్వాత, ప్రసవ పురోగతికి సంబంధించిన కొన్ని సంకేతాలు కనిపించిన తర్వాత మరణం సంభవించింది. అయితే, ప్రసవం పూర్తికాకముందే మరణం సంభవించింది. బిడ్డ బయటకు రావడాన్ని పూర్తి ప్రసవంగా పరిగణిస్తారు. మావి పూర్తిగా బయటకు రాకపోవడం వల్ల మరణం సంభవిస్తే, దానిని ప్రసవానంతర మరణంగా పరిగణించాలి. పురిటి నొప్పులు, ప్రసవ ప్రక్రియపై అవగాహన లేని సమాధానమిచ్చే వ్యక్తికి ఈ విషయాన్ని నిర్ధారించడం కొన్నిసార్లు కష్టం కావచ్చు - అందుకే సమాధానమిచ్చే వ్యక్తి ఎంపిక చాలా ముఖ్యం. అందుబాటులో ఉంటే, ఆ కుటుంబం సభ్యురాలు కాకపోయినా, ఆమెకు బాగా దగ్గరగా ఉండే ఒక మహిళా బంధువును సమాధానమిచ్చే వ్యక్తిగా ఎంచుకోవాలి. ఈ ప్రశ్నకు “అవును” అని సమాధానం వస్తే, అది గర్భం తీయించడం (అబార్షన్) లేదా గర్భం పోవడం సమయంలో మరణించిన మహిళలకు వర్తించదు. సమాధానం "అవును" అయితే, Id10309 కి వెళ్ళండి. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10313 కి కొనసాగించండి. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is intended to confirm whether death occurred during the process of delivering a baby, meaning death occurred after labour pains started and some signs of labour progression appeared. However, death occurred before delivery was completed. The baby coming out is considered complete delivery. If death occurs due to the placenta failing to come out completely, it must be considered a postpartum death. Sometimes it may be difficult for a respondent unfamiliar with labour pains and the delivery process to confirm this - that is why selection of the respondent is very important. If available, a female relative who was very close to her should be chosen as the respondent, even if not a member of that household. An answer of “Yes” to this question does not apply to women who died during induced abortion (abortion) or pregnancy loss (miscarriage). If the answer is "Yes", go to Id10309. If the answer is "No/Don't know/Refused to say", continue to Id10313. </span>`
- **Corrected Text:** `<span style="color:blue">ఈ ప్రశ్న, బిడ్డను ప్రసవించే ప్రక్రియలో మరణం సంభవించిందా లేదా అని నిర్ధారించడానికి ఉద్దేశించబడింది, అంటే పురిటి నొప్పులు ప్రారంభమైన తర్వాత, ప్రసవ పురోగతికి సంబంధించిన కొన్ని సంకేతాలు కనిపించిన తర్వాత మరణం సంభవించింది. అయితే, ప్రసవం పూర్తికాకముందే మరణం సంభవించింది. బిడ్డ బయటకు రావడాన్ని పూర్తి ప్రసవంగా పరిగణిస్తారు. మావి పూర్తిగా బయటకు రాకపోవడం వల్ల మరణం సంభవిస్తే, దానిని ప్రసవానంతర మరణంగా పరిగణించాలి. పురిటి నొప్పులు, ప్రసవ ప్రక్రియపై అవగాహన లేని సమాధానమిచ్చే వ్యక్తికి ఈ విషయాన్ని నిర్ధారించడం కొన్నిసార్లు కష్టం కావచ్చు - అందుకే సమాధానమిచ్చే వ్యక్తి ఎంపిక చాలా ముఖ్యం. అందుబాటులో ఉంటే, ఆ కుటుంబం సభ్యురాలు కాకపోయినా, ఆమెకు బాగా దగ్గరగా ఉండే ఒక మహిళా బంధువును సమాధానమిచ్చే వ్యక్తిగా ఎంచుకోవాలి. ఈ ప్రశ్నకు “అవును” అని సమాధానం వస్తే, అది గర్భం తీయించడం (అబార్షన్) లేదా గర్భం పోవడం సమయంలో మరణించిన మహిళలకు వర్తించదు. సమాధానం "అవును" అయితే, Id10309 కి వెళ్ళండి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10313 కి కొనసాగించండి. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is intended to determine whether death occurred during the process of delivering a baby, meaning death occurred after labor pains started and after some signs of labor progress appeared. However, death occurred before delivery was completed. The baby coming out is considered complete delivery. If death occurred due to the placenta not coming out completely, it should be considered a postpartum death. It can sometimes be difficult for a respondent unfamiliar with labor pains and the delivery process to confirm this - which is why respondent selection is very important. If available, a female relative who was very close to her, even if not a member of that household/family, should be selected as the respondent. If the answer to this question is “Yes”, it does not apply to women who died during an induced abortion or miscarriage. If the answer is "Yes", go to Id10309. If the answer is "No/Don't know/Refused to answer", continue to Id10313. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M366. `question / Id10313 / guidance_hint`
- **Item:** `question / Id10313 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Most maternal deaths occur just after the delivery. This question is to confirm that the death occurred after the baby was delivered, and not during pregnancy or labour (period of delivery).Note that a maternal death is relevant up to 1 year after delivering a baby. If "YES", proceed to Id10314. If "NO/DK/Ref", skip to Id10334.</span>`
- **Previous Text:** `<span style="color:blue">తల్లుల మరణాలు చాలా వరకు ప్రసవం జరిగిన వెంటనే సంభవిస్తాయి. ఈ మరణం బిడ్డ పుట్టిన తర్వాత సంభవించిందా, అంతేగానీ గర్భధారణ లేదా పురిటి నొప్పులు (ప్రసవ సమయం) సమయంలో కాదా అని నిర్ధారించుకోవడానికి ఈ ప్రశ్న ఉద్దేశించబడింది. బిడ్డను ప్రసవించిన తర్వాత 1 సంవత్సరం వరకు సంభవించే మరణాన్ని తల్లి మరణంగా పరిగణిస్తారని గమనించండి. సమాధానం "అవును" అయితే, Id10314 కి వెళ్ళండి. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10334 కి వెళ్ళండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Most maternal deaths occur immediately after delivery. This question is intended to confirm whether this death occurred after the baby was born, and not during pregnancy or labour pains (time of delivery). Note that a death occurring up to 1 year after delivering a baby is considered a maternal death. If the answer is "Yes", go to Id10314. If the answer is "No/Don't know/Refused to say", go to Id10334.</span>`
- **Corrected Text:** `<span style="color:blue">తల్లుల మరణాలు చాలా వరకు ప్రసవం జరిగిన వెంటనే సంభవిస్తాయి. ఈ మరణం బిడ్డ పుట్టిన తర్వాత సంభవించిందా, అంతేగానీ గర్భధారణ లేదా పురిటి నొప్పులు (ప్రసవ సమయం) సమయంలో కాదా అని నిర్ధారించుకోవడానికి ఈ ప్రశ్న ఉద్దేశించబడింది. బిడ్డను ప్రసవించిన తర్వాత 1 సంవత్సరం వరకు సంభవించే మరణాన్ని తల్లి మరణంగా పరిగణిస్తారని గమనించండి. సమాధానం "అవును" అయితే, Id10314 కి వెళ్ళండి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10334 కి వెళ్ళండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Most maternal deaths occur immediately after delivery. This question is intended to confirm whether this death occurred after the baby was born, and not during pregnancy or labor pains (time of delivery). Note that a death occurring up to 1 year after delivering a baby is considered a maternal death. If the answer is "Yes", go to Id10314. If the answer is "No/Don't know/Refused to answer", go to Id10334.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M367. `question / Id10314 / guidance_hint`
- **Item:** `question / Id10314 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is used to ascertain the time period between delivery and death. Several maternal causes are known to cause death within the first day after delivery, most importantly bleeding that occurs after delivery of the baby. If "YES", skip to Id10309. If "NO/DK/Ref", continue to the next question. </span>`
- **Previous Text:** `<span style="color:blue">ప్రసవం మరియు మరణం మధ్య ఉన్న సమయాన్ని తెలుసుకోవడానికి ఈ ప్రశ్న ఉపయోగపడుతుంది. ప్రసవం జరిగిన మొదటి రోజులోనే తల్లి మరణించడానికి అనేక కారణాలు ఉండవచ్చు, ముఖ్యంగా బిడ్డ ప్రసవం తర్వాత రక్తం కారడం. సమాధానం "అవును" అయితే, Id10309 కి వెళ్ళండి. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, తర్వాతి ప్రశ్నకు కొనసాగించండి. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is useful for finding out the time interval between delivery and death. There can be many causes for a mother dying on the very first day of delivery, particularly bleeding after delivery of the baby. If the answer is "Yes", go to Id10309. If the answer is "No/Don't know/Refused to say", continue to the next question. </span>`
- **Corrected Text:** `<span style="color:blue">ప్రసవం మరియు మరణం మధ్య ఉన్న సమయాన్ని తెలుసుకోవడానికి ఈ ప్రశ్న ఉపయోగపడుతుంది. ప్రసవం జరిగిన మొదటి రోజులోనే తల్లి మరణించడానికి అనేక కారణాలు ఉండవచ్చు, ముఖ్యంగా బిడ్డ ప్రసవం తర్వాత రక్తం కారడం. సమాధానం "అవును" అయితే, Id10309 కి వెళ్ళండి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, తర్వాతి ప్రశ్నకు కొనసాగించండి. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question helps find out the time interval between delivery and death. There can be many causes for a mother dying on the very first day of delivery, especially bleeding after the delivery of the baby. If the answer is "Yes", go to Id10309. If the answer is "No/Don't know/Refused to answer", continue to the next question. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M368. `question / Id10306 / guidance_hint`
- **Item:** `question / Id10306 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This question is used to ascertain the time period between delivery and death. A “YES” response to this question means that a foetus or baby was delivered (vaginally or by C section) within 6 weeks before she died - whether the termination was due to occurrence of a term or near term live or stillbirth. Clarify the time relationship between the end of pregnancy and death, and record the response accordingly. If the response is "YES", skip to Id10309. If "NO/DK/Ref", proceed to the next question.</span>`
- **Previous Text:** `<span style="color:blue">ప్రసవం మరియు మరణం మధ్య గల సమయాన్ని తెలుసుకోవడానికి ఈ ప్రశ్న ఉపయోగించబడుతుంది. ఈ ప్రశ్నకు “అవును” అనే సమాధానం వస్తే, ఆమె మరణించడానికి 6 వారాల ముందు పిండం లేదా బిడ్డ ప్రసవం జరిగింది (సాధారణ కాన్పు లేదా సి-సెక్షన్ ద్వారా) అని అర్థం - అది నెలలు నిండి లేదా నెలలు నిండకుండా సజీవంగా పుట్టినా లేదా చనిపోయి పుట్టిన బిడ్డ అయినా సరే. గర్భధారణ ముగియడానికి మరియు మరణానికి మధ్య ఉన్న సమయాన్ని స్పష్టం చేసుకుని, దానికి అనుగుణంగా సమాధానాన్ని నమోదు చేయండి. సమాధానం "అవును" అయితే, Id10309 కి వెళ్లండి. "కాదు/తెలియదు/నిరాకరించారు" అయితే, తర్వాతి ప్రశ్నకు వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is used to find out the time interval between delivery and death. An answer of “Yes” to this question means that delivery of the fetus or baby occurred (via normal delivery or C-section) within 6 weeks before she died - whether born alive at full term or preterm, or stillborn. Clarify the time between end of pregnancy and death, and record the answer accordingly. If the answer is "Yes", go to Id10309. If "No/Don't know/Refused", proceed to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">ప్రసవం మరియు మరణం మధ్య గల సమయాన్ని తెలుసుకోవడానికి ఈ ప్రశ్న ఉపయోగించబడుతుంది. ఈ ప్రశ్నకు “అవును” అనే సమాధానం వస్తే, ఆమె మరణించడానికి 6 వారాల లోపు పిండం లేదా బిడ్డ ప్రసవం జరిగింది (సాధారణ కాన్పు లేదా సి-సెక్షన్ ద్వారా) అని అర్థం - అది నెలలు నిండి లేదా నెలలు నిండకుండా సజీవంగా పుట్టినా లేదా చనిపోయి పుట్టిన బిడ్డ అయినా సరే. గర్భధారణ ముగియడానికి మరియు మరణానికి మధ్య ఉన్న సమయాన్ని స్పష్టం చేసుకుని, దానికి అనుగుణంగా సమాధానాన్ని నమోదు చేయండి. సమాధానం "అవును" అయితే, Id10309 కి వెళ్లండి. "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, తర్వాతి ప్రశ్నకు వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is used to find out the time between delivery and death. If the answer “Yes” comes for this question, it means the delivery of a fetus or baby took place (through normal delivery or C-section) within 6 weeks before she died - whether it was born alive full-term or premature, or was a stillborn baby. Clarify the time between the end of pregnancy and death, and record the answer accordingly. If the answer is "Yes", go to Id10309. If "No/Don't know/Refused to answer", go to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.; Round 2: fix boundary '6 వారాల ముందు' -> '6 వారాల లోపు' (within 6 weeks). [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M369. `question / Id10334 / guidance_hint`
- **Item:** `question / Id10334 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">This question is specifically targeted to identify if the death was associated with an abortion. The word “spontaneous” implies that the abortion occurred naturally (by itself); and the word “induced” means that the abortion was specifically caused by some external action. Miscarriage is broadly defined for the purpose of this interview as a natural, spontaneous failure of pregnancy, usually in the first or second trimester. Spontaneous abortion may overlap somewhat with miscarriage but usually captures later second trimester abortions. Most resource-limited countries use a 28 week cut-off for determination of stillbirth. This means that those that died before 28 weeks in utero are intrauterine fetal deaths, and when expelled are abortions. An induced abortion refers to an intervention used to terminate the pregnancy. Where necessary, clarify the terms miscarriage and abortion. A “YES” response to this question means that a foetus or baby was lost or removed or delivered (vaginally or by C-section) within 6 weeks before she died. If "NO/DK/Ref", then skip to question Id10337. </span>`
- **Previous Text:** `<span style="color:blue">ఈ ప్రశ్న ముఖ్యంగా ఆ మరణం గర్భం తీయించడం (అబార్షన్) లేదా గర్భస్రావంతో సంబంధం కలిగి ఉందో లేదో గుర్తించడానికి ఉద్దేశించబడింది. “spontaneous” (సహజసిద్ధమైనది) అంటే గర్భం దానంతట అదే సహజంగా పోయిందని అర్థం; మరియు “induced” (కృత్రిమమైనది) అంటే ఏదైనా బయటి చర్య ద్వారా ఉద్దేశపూర్వకంగా గర్భం తీయించబడిందని అర్థం. ఈ ఇంటర్వ్యూ ప్రయోజనం కోసం, గర్భం పోవడం (మిస్క్యారేజ్) అనేది సాధారణంగా మొదటి లేదా రెండవ త్రైమాసికంలో సహజంగా గర్భధారణ విఫలమవడం అని నిర్వచించబడింది. స్పాంటేనియస్ అబార్షన్ అనేది గర్భం పోవడంతో కొంతవరకు సమానంగా ఉండవచ్చు, కానీ సాధారణంగా రెండవ త్రైమాసికం చివర్లో జరిగే వాటిని సూచిస్తుంది. చాలా తక్కువ వనరులున్న దేశాలు చనిపోయి పుట్టిన బిడ్డ (స్టిల్‌బర్త్)ను నిర్ధారించడానికి 28 వారాల పరిమితిని ఉపయోగిస్తాయి. దీనర్థం గర్భాశయంలో 28 వారాల కంటే ముందు చనిపోయినవి పిండ మరణాలు, మరియు అవి బయటకు వచ్చినప్పుడు అబార్షన్లు అంటారు. ఇండ్యూస్డ్ అబార్షన్ అంటే గర్భధారణను ముగించడానికి చేసే వైద్య ప్రక్రియ. అవసరమైన చోట, గర్భం పోవడం మరియు గర్భం తీయించడం (అబార్షన్) అనే పదాల గురించి వివరించండి. ఈ ప్రశ్నకు “అవును” అని సమాధానం వస్తే, ఆమె మరణించడానికి 6 వారాల లోపు పిండం లేదా బిడ్డ పోయిందని, తొలగించబడిందని లేదా ప్రసవించబడిందని (సాధారణ ప్రసవం లేదా సి-సెక్షన్ ద్వారా) అర్థం. ఒకవేళ సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10337 ప్రశ్నకు వెళ్లండి. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is specifically intended to identify whether that death was associated with induced termination of pregnancy (abortion) or miscarriage. “spontaneous” (natural) means the pregnancy was lost naturally on its own; and “induced” (artificial/induced) means the pregnancy was intentionally terminated through some external action. For the purpose of this interview, pregnancy loss (miscarriage) is defined as natural failure of pregnancy usually in the first or second trimester. Spontaneous abortion may be somewhat similar to miscarriage, however it usually refers to losses occurring late in the second trimester. Most low-resource countries use a 28-week threshold to define a stillborn baby (stillbirth). This means deaths in the uterus before 28 weeks are fetal deaths, and when expelled they are called abortions. Induced abortion means a medical procedure performed to end a pregnancy. Where necessary, explain the terms miscarriage and termination of pregnancy (abortion). An answer of “Yes” to this question means the fetus or baby was lost, removed, or delivered (via normal delivery or C-section) within 6 weeks before she died. If the answer is "No/Don't know/Refused to say", go to question Id10337. </span>`
- **Corrected Text:** `<span style="color:blue">ఈ ప్రశ్న ముఖ్యంగా ఆ మరణం గర్భం తీయించడం (అబార్షన్) లేదా గర్భస్రావంతో సంబంధం కలిగి ఉందో లేదో గుర్తించడానికి ఉద్దేశించబడింది. “సహజసిద్ధమైనది” (స్పాంటేనియస్) అంటే గర్భం దానంతట అదే సహజంగా పోయిందని అర్థం; మరియు “కృత్రిమమైనది” (ఇండ్యూస్డ్) అంటే ఏదైనా బయటి చర్య ద్వారా ఉద్దేశపూర్వకంగా గర్భం తీయించబడిందని అర్థం. ఈ ఇంటర్వ్యూ ప్రయోజనం కోసం, గర్భం పోవడం (మిస్క్యారేజ్) అనేది సాధారణంగా మొదటి లేదా రెండవ త్రైమాసికంలో సహజంగా గర్భధారణ విఫలమవడం అని నిర్వచించబడింది. స్పాంటేనియస్ అబార్షన్ అనేది గర్భం పోవడంతో కొంతవరకు సమానంగా ఉండవచ్చు, కానీ సాధారణంగా రెండవ త్రైమాసికం చివర్లో జరిగే వాటిని సూచిస్తుంది. చాలా తక్కువ వనరులున్న దేశాలు చనిపోయి పుట్టిన బిడ్డ (స్టిల్‌బర్త్)ను నిర్ధారించడానికి 28 వారాల పరిమితిని ఉపయోగిస్తాయి. దీనర్థం గర్భాశయంలో 28 వారాల కంటే ముందు చనిపోయినవి పిండ మరణాలు, మరియు అవి బయటకు వచ్చినప్పుడు అబార్షన్లు అంటారు. ఇండ్యూస్డ్ అబార్షన్ అంటే గర్భధారణను ముగించడానికి చేసే వైద్య ప్రక్రియ. అవసరమైన చోట, గర్భం పోవడం మరియు గర్భం తీయించడం (అబార్షన్) అనే పదాల గురించి వివరించండి. ఈ ప్రశ్నకు “అవును” అని సమాధానం వస్తే, ఆమె మరణించడానికి 6 వారాల లోపు పిండం లేదా బిడ్డ పోయిందని, తొలగించబడిందని లేదా ప్రసవించబడిందని (సాధారణ ప్రసవం లేదా సి-సెక్షన్ ద్వారా) అర్థం. ఒకవేళ సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10337 ప్రశ్నకు వెళ్లండి. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is specifically intended to identify whether the death was associated with an abortion (termination of pregnancy) or miscarriage/abortion. “Spontaneous” (natural) means the pregnancy was lost naturally on its own; and “induced” (artificial) means the pregnancy was intentionally terminated by some external action. For the purpose of this interview, miscarriage (loss of pregnancy) is defined as natural failure of pregnancy, usually in the first or second trimester. Spontaneous abortion may overlap somewhat with miscarriage, but usually refers to those occurring late in the second trimester. Most low-resource countries use a 28-week threshold to define a stillbirth. This means those dying in the uterus before 28 weeks are fetal deaths, and when expelled they are called abortions. Induced abortion means a medical procedure done to terminate a pregnancy. Where necessary, explain the terms miscarriage and abortion. If the answer to this question is “Yes”, it means the fetus or baby was lost, removed, or delivered (via normal delivery or C-section) within 6 weeks before she died. If the answer is "No/Don't know/Refused to answer", go to question Id10337. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `spontaneous, induced` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English '“spontaneous”' and '“induced”' retained in quotes.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M370. `question / Id10333 / guidance_hint`
- **Item:** `question / Id10333 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is to identify if the deceased had attempted to end the pregnancy due to any reason, and whether through medical attention or using other means. In some instances, such non-professional attempts can have adverse consequences including excessive bleeding or infection. Close family relatives may be aware of such intentions or attempts, but may not be forthcoming in the response, owing to social circumstances and stigma. Hence, ask the question carefully, and explain the meaning of “attempt to terminate”; as required. If there are culturally acceptable terms that could be used to probe for this answer, they should be used. NOTE: Id10334 and Id10336 should NOT be asked if there was a live birth (i.e. Id10316 =” YES”).</span>`
- **Previous Text:** `<span style="color:blue">మరణించిన వ్యక్తి ఏదైనా కారణం వల్ల, వైద్య సహాయంతో లేదా ఇతర పద్ధతుల ద్వారా గర్భధారణను ముగించడానికి ప్రయత్నించారా లేదా అని తెలుసుకోవడానికి ఈ ప్రశ్న ఉద్దేశించబడింది. కొన్ని సందర్భాల్లో, సరైన నిపుణులు కాకుండా చేసే ఇలాంటి ప్రయత్నాల వల్ల తీవ్రమైన రక్తం కారడం లేదా ఇన్ఫెక్షన్ వంటి హానికర పరిణామాలు కలగవచ్చు. సన్నిహిత కుటుంబ సభ్యులకు ఇటువంటి ప్రయత్నాల గురించి తెలిసి ఉండవచ్చు, కానీ సామాజిక పరిస్థితులు మరియు సంకోచం వల్ల వారు సమాధానం చెప్పడానికి ముందుకు రాకపోవచ్చు. కాబట్టి, ఈ ప్రశ్నను జాగ్రత్తగా అడగండి, అవసరమైతే “గర్భాన్ని తీసివేయడానికి ప్రయత్నించడం” అంటే ఏమిటో వివరించండి. ఈ సమాధానం రాబట్టడానికి వాడుకలో ఉండే ఆమోదయోగ్యమైన పదాలు ఏవైనా ఉంటే, వాటిని ఉపయోగించాలి. గమనిక: సజీవ పుట్టుక జరిగినట్లయితే (అనగా Id10316 =” YES” అయితే) Id10334 మరియు Id10336 ప్రశ్నలను అడగకూడదు.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is intended to find out whether the deceased person attempted to end the pregnancy for any reason, with medical help or through other methods. In some cases, such attempts performed by unqualified persons can cause harmful consequences such as severe bleeding or infection. Close family members might know about such attempts, however due to social circumstances and hesitation they may be reluctant to come forward and answer. Therefore, ask this question carefully, and if necessary explain what “attempting to remove the pregnancy” means. If there are acceptable colloquial terms to elicit this answer, they should be used. Note: If a live birth occurred (i.e. if Id10316 =” YES”), questions Id10334 and Id10336 must not be asked.</span>`
- **Corrected Text:** `<span style="color:blue">మరణించిన వ్యక్తి ఏదైనా కారణం వల్ల, వైద్య సహాయంతో లేదా ఇతర పద్ధతుల ద్వారా గర్భధారణను ముగించడానికి ప్రయత్నించారా లేదా అని తెలుసుకోవడానికి ఈ ప్రశ్న ఉద్దేశించబడింది. కొన్ని సందర్భాల్లో, సరైన నిపుణులు కాకుండా చేసే ఇలాంటి ప్రయత్నాల వల్ల తీవ్రమైన రక్తం కారడం లేదా ఇన్ఫెక్షన్ వంటి హానికర పరిణామాలు కలగవచ్చు. సన్నిహిత కుటుంబ సభ్యులకు ఇటువంటి ప్రయత్నాల గురించి తెలిసి ఉండవచ్చు, కానీ సామాజిక పరిస్థితులు మరియు సంకోచం వల్ల వారు సమాధానం చెప్పడానికి ముందుకు రాకపోవచ్చు. కాబట్టి, ఈ ప్రశ్నను జాగ్రత్తగా అడగండి, అవసరమైతే “గర్భాన్ని తీసివేయడానికి ప్రయత్నించడం” అంటే ఏమిటో వివరించండి. ఈ సమాధానం రాబట్టడానికి వాడుకలో ఉండే ఆమోదయోగ్యమైన పదాలు ఏవైనా ఉంటే, వాటిని ఉపయోగించాలి. గమనిక: Id10334 మరియు Id10336 ప్రశ్నలను సజీవ పుట్టుక జరిగినట్లయితే (అనగా Id10316="అవును" అయితే) అడగకూడదు.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is intended to find out whether the deceased person tried to terminate the pregnancy for any reason, with medical assistance or through other methods. In some cases, such attempts made by non-professionals can cause harmful consequences such as severe bleeding or infection. Close family members may know about such attempts, but due to social circumstances and hesitation they might not come forward to answer. Therefore, ask this question carefully, and if necessary explain what “trying to remove a pregnancy” means. If there are acceptable colloquial terms to elicit this answer, they should be used. Note: Questions Id10334 and Id10336 must not be asked if a live birth occurred (i.e., if Id10316="Yes").</span>`
- **Clinical / Verbal Autopsy Rationale:** Reordered question ID references (`Id10316`, `Id10334`, `Id10336` vs EN `['Id10334', 'Id10336', 'Id10316']`) + retains raw `'=” YES”'`. Retains raw English/Latin token(s) `YES` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English '=” YES”' retained.)

### M371. `question / Id10308 / guidance_hint`
- **Item:** `question / Id10308 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is targeted to identify deaths that occurred after 6 weeks but within 1 year of the delivery or termination of the pregnancy. The cut-off of 1 year is considered to be the outer bound for the definition of late maternal deaths. If the response is "YES", skip to Id10309. If "NO/DK/Ref", go to Id10310. </span>`
- **Previous Text:** `<span style="color:blue">ప్రసవం లేదా గర్భధారణ ముగిసిన 6 వారాల తర్వాత కానీ 1 సంవత్సరం లోపు సంభవించిన మరణాలను గుర్తించడానికి ఈ ప్రశ్న ఉద్దేశించబడింది. లేట్ మెటర్నల్ డెత్స్ (ఆలస్యంగా సంభవించే ప్రసవానంతర మరణాలు) నిర్వచనానికి 1 సంవత్సరం గరిష్ట కాల పరిమితిగా పరిగణించబడుతుంది. సమాధానం "అవును" అయితే, Id10309 కి వెళ్లండి. "కాదు/తెలియదు/నిరాకరించారు" అయితే, Id10310 కి వెళ్లండి. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is intended to identify deaths occurring after 6 weeks of delivery or end of pregnancy but within 1 year. 1 year is considered the upper time limit for the definition of late maternal deaths (deaths occurring late postpartum). If the answer is "Yes", go to Id10309. If "No/Don't know/Refused", go to Id10310. </span>`
- **Corrected Text:** `<span style="color:blue">ప్రసవం లేదా గర్భధారణ ముగిసిన 6 వారాల తర్వాత కానీ 1 సంవత్సరం లోపు సంభవించిన మరణాలను గుర్తించడానికి ఈ ప్రశ్న ఉద్దేశించబడింది. లేట్ మెటర్నల్ డెత్స్ (ఆలస్యంగా సంభవించే ప్రసవానంతర మరణాలు) నిర్వచనానికి 1 సంవత్సరం గరిష్ట కాల పరిమితిగా పరిగణించబడుతుంది. సమాధానం "అవును" అయితే, Id10309 కి వెళ్లండి. "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10310 కి వెళ్లండి. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is intended to identify deaths that occurred after 6 weeks of delivery or end of pregnancy, but within 1 year. One year is considered the maximum time limit for the definition of late maternal deaths (postpartum deaths occurring late). If the answer is "Yes", go to Id10309. If "No/Don't know/Refused to answer", go to Id10310. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`.

### M372. `question / Id10310 / guidance_hint`
- **Item:** `question / Id10310 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The above note appears when the answers to Id10305/Id10312/Id10313/Id10334/Id10308 are NO/DK/Ref. Negative responses to all of these questions is suggestive of the situation that the deceased was not pregnant at the time of death, and also, that the death had not occurred any time within I year of any delivery or termination of pregnancy. In which case, there is absolutely no potential for the deceased to have a cause of death which is related to pregnancy. Hence, by checking the checkbox to this note (Id10310) - it is confirmed that the death was not associated in any manner with pregnancy, and hence rules out any maternal causes. Therefore, there is no need for further questions related to maternal causes. If there is some uncertainty as to whether the cause of death could have been a maternal or pregnancy-related cause, go back to Id10305; and repeat the questions, to ascertain whether the women could have been pregnant or recently delivered before death, and follow the same process again.</span>`
- **Previous Text:** `<span style="color:blue">Id10305/Id10312/Id10313/Id10334/Id10308 ప్రశ్నలకు సమాధానాలు కాదు/తెలియదు/నిరాకరించారు అని వచ్చినప్పుడు పై గమనిక కనిపిస్తుంది. ఈ ప్రశ్నలన్నింటికీ ప్రతికూల సమాధానాలు రావడం వల్ల మరణించిన వ్యక్తి మరణం సంభవించిన సమయానికి గర్భిణి కాదని, అలాగే ఏదైనా ప్రసవం లేదా గర్భధారణ ముగిసిన 1 సంవత్సరంలోపు మరణం సంభవించలేదని సూచిస్తుంది. అటువంటి సందర్భంలో, మరణించిన వ్యక్తికి గర్భధారణకు సంబంధించిన మరణ కారణం ఉండే అవకాశం అస్సలు లేదు. కాబట్టి, ఈ గమనిక (Id10310) చెక్‌బాక్స్‌ను ఎంచుకోవడం ద్వారా - ఈ మరణం గర్భధారణతో ఏ విధంగానూ సంబంధం లేదని నిర్ధారించబడుతుంది, మరియు తద్వారా మాతృ సంబంధిత కారణాలను మినహాయిస్తుంది. కాబట్టి, మాతృ కారణాలకు సంబంధించిన తదుపరి ప్రశ్నలు అడగాల్సిన అవసరం లేదు. మరణ కారణం మాతృ లేదా గర్భధారణ సంబంధిత కారణం అయి ఉండవచ్చా అనే విషయంలో ఏదైనా సందేహం ఉంటే, తిరిగి Id10305 కి వెళ్లండి; మరియు మరణానికి ముందు ఆ మహిళ గర్భిణిగా ఉన్నారా లేదా ఇటీవల ప్రసవం జరిగిందా అని నిర్ధారించుకోవడానికి ప్రశ్నలను మళ్లీ అడగండి, ఆపై ఇదే విధానాన్ని మళ్లీ అనుసరించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The note above appears when answers to questions Id10305/Id10312/Id10313/Id10334/Id10308 are No/Don't know/Refused. Negative answers to all these questions indicate that the deceased person was not pregnant at the time death occurred, nor did death occur within 1 year of any delivery or end of pregnancy. In such a case, there is no possibility at all of the deceased having a pregnancy-related cause of death. Therefore, selecting the checkbox of this note (Id10310) confirms that this death is in no way related to pregnancy, and thereby excludes maternal causes. Hence, further questions related to maternal causes need not be asked. If there is any doubt as to whether the cause of death could be a maternal or pregnancy-related cause, go back to Id10305; re-ask the questions to confirm whether the woman was pregnant prior to death or had recently delivered, and then follow this same procedure again.</span>`
- **Corrected Text:** `<span style="color:blue">Id10305/Id10312/Id10313/Id10334/Id10308 ప్రశ్నలకు సమాధానాలు లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు అని వచ్చినప్పుడు పై గమనిక కనిపిస్తుంది. ఈ ప్రశ్నలన్నింటికీ ప్రతికూల సమాధానాలు రావడం వల్ల మరణించిన వ్యక్తి మరణం సంభవించిన సమయానికి గర్భిణి కాదని, అలాగే ఏదైనా ప్రసవం లేదా గర్భధారణ ముగిసిన 1 సంవత్సరంలోపు మరణం సంభవించలేదని సూచిస్తుంది. అటువంటి సందర్భంలో, మరణించిన వ్యక్తికి గర్భధారణకు సంబంధించిన మరణ కారణం ఉండే అవకాశం అస్సలు లేదు. కాబట్టి, ఈ గమనిక (Id10310) చెక్‌బాక్స్‌ను ఎంచుకోవడం ద్వారా - ఈ మరణం గర్భధారణతో ఏ విధంగానూ సంబంధం లేదని నిర్ధారించబడుతుంది, మరియు తద్వారా మాతృ సంబంధిత కారణాలను మినహాయిస్తుంది. కాబట్టి, మాతృ కారణాలకు సంబంధించిన తదుపరి ప్రశ్నలు అడగాల్సిన అవసరం లేదు. మరణ కారణం మాతృ లేదా గర్భధారణ సంబంధిత కారణం అయి ఉండవచ్చా అనే విషయంలో ఏదైనా సందేహం ఉంటే, తిరిగి Id10305 కి వెళ్లండి; మరియు మరణానికి ముందు ఆ మహిళ గర్భిణిగా ఉన్నారా లేదా ఇటీవల ప్రసవం జరిగిందా అని నిర్ధారించుకోవడానికి ప్రశ్నలను మళ్లీ అడగండి, ఆపై ఇదే విధానాన్ని మళ్లీ అనుసరించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The above note appears when the answers to questions Id10305/Id10312/Id10313/Id10334/Id10308 are No/Don't know/Refused to answer. Getting negative answers to all these questions indicates that the deceased person was not pregnant at the time death occurred, and that death did not occur within 1 year of any delivery or end of pregnancy. In such a case, there is no possibility at all that the deceased person had a pregnancy-related cause of death. Therefore, by selecting the checkbox of this note (Id10310) - it is confirmed that this death is in no way related to pregnancy, and thereby excludes maternal-related causes. Hence, further questions related to maternal causes need not be asked. If there is any doubt whether the cause of death could be a maternal or pregnancy-related cause, go back to Id10305; and ask the questions again to confirm whether the woman was pregnant or had recently delivered before death, and then follow the same procedure again.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: uses `'కాదు'` instead of `'లేదు'` in skip clause.

### M373. `question / Id10304 / guidance_hint`
- **Item:** `question / Id10304 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">The abdomen is part of the body below the rib cage and above the pelvic bones. It is important to know whether the deceased complained of abdominal pain during the first 3 months of the pregnancy, and the severity of pain. Certain maternal causes, including ectopic pregnancy, are associated with acute, intense pain in the abdomen, and if really intense, such pain is usually brought to the notice of near relatives. Such acute pain could be experienced in the first 3 months of pregnancy, even when the deceased or relatives may not be aware of the pregnancy. If the response is “NO/DK/Ref” skip to Id10309. </span>`
- **Previous Text:** `<span style="color:blue">పొట్ట అనేది పక్కటెముకల క్రింద మరియు కటి ఎముకల పైభాగంలో ఉండే శరీర భాగం. గర్భధారణ యొక్క మొదటి 3 నెలల్లో మరణించిన వ్యక్తి పొట్ట నొప్పితో బాధపడ్డారా లేదా, మరియు ఆ నొప్పి తీవ్రత ఎంత అనేది తెలుసుకోవడం ముఖ్యం. గర్భాశయం వెలుపల గర్భం దాల్చడం (ఎక్టోపిక్ ప్రెగ్నెన్సీ) వంటి కొన్ని ప్రసవ సంబంధిత కారణాల వల్ల పొట్టలో తీవ్రమైన నొప్పి వస్తుంది, మరియు నొప్పి చాలా ఎక్కువగా ఉంటే సాధారణంగా ఆ విషయాన్ని దగ్గరి బంధువులకు తెలియజేస్తారు. మరణించిన వ్యక్తికి లేదా బంధువులకు గర్భధారణ గురించి తెలియకపోయినా కూడా గర్భధారణ మొదటి 3 నెలల్లో ఇటువంటి తీవ్రమైన నొప్పి రావచ్చు. సమాధానం “లేదు/తెలియదు/తిరస్కరించారు” అయితే Id10309 కి వెళ్ళండి. </span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">The abdomen is the part of the body below the ribs and above the pelvic bones. It is important to know whether the deceased suffered from abdominal pain in the first 3 months of pregnancy, and how severe that pain was. Certain obstetric causes such as pregnancy outside the uterus (ectopic pregnancy) cause severe abdominal pain, and if the pain is very intense it is usually reported to close relatives. Such severe pain in the first 3 months of pregnancy can occur even if the deceased or relatives were unaware of the pregnancy. If the answer is “No/Don't know/Refused” go to Id10309. </span>`
- **Corrected Text:** `<span style="color:blue">పొట్ట అనేది పక్కటెముకల క్రింద మరియు కటి ఎముకల పైభాగంలో ఉండే శరీర భాగం. గర్భధారణ యొక్క మొదటి 3 నెలల్లో మరణించిన వ్యక్తి పొట్ట నొప్పితో బాధపడ్డారా లేదా, మరియు ఆ నొప్పి తీవ్రత ఎంత అనేది తెలుసుకోవడం ముఖ్యం. గర్భాశయం వెలుపల గర్భం దాల్చడం (ఎక్టోపిక్ ప్రెగ్నెన్సీ) వంటి కొన్ని ప్రసవ సంబంధిత కారణాల వల్ల పొట్టలో తీవ్రమైన నొప్పి వస్తుంది, మరియు నొప్పి చాలా ఎక్కువగా ఉంటే సాధారణంగా ఆ విషయాన్ని దగ్గరి బంధువులకు తెలియజేస్తారు. మరణించిన వ్యక్తికి లేదా బంధువులకు గర్భధారణ గురించి తెలియకపోయినా కూడా గర్భధారణ మొదటి 3 నెలల్లో ఇటువంటి తీవ్రమైన నొప్పి రావచ్చు. సమాధానం “లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు” అయితే Id10309 కి వెళ్ళండి. </span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The abdomen is the part of the body below the ribs and above the pelvic bones. It is important to know whether the deceased person suffered from abdominal pain during the first 3 months of pregnancy, and how severe that pain was. Certain pregnancy/obstetric causes such as pregnancy outside the uterus (ectopic pregnancy) cause severe pain in the abdomen, and if the pain is very severe, close relatives are usually informed about it. Even if the deceased person or relatives did not know about the pregnancy, such severe pain can occur in the first 3 months of pregnancy. If the answer is “No/Don't know/Refused to answer”, go to Id10309. </span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: uses rejected `'తిరస్కరించు'` instead of glossary `'నిరాకరించు'`. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M374. `question / Id10309 / guidance_hint`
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
<span style="color:blue">మరణం సంభవించిన సమయానికి గర్భధారణ ఎన్ని నెలలు కొనసాగిందో ఖచ్చితంగా నమోదు చేయడానికి ఈ ప్రశ్న ఉద్దేశించబడింది. గర్భధారణ పూర్తయిన నెలల సంఖ్యను నమోదు చేయండి, ఉదాహరణకు 7.5 నెలలు అయితే 7 నెలలు అని నమోదు చేయాలి. సరైన సమాధానం 0 మరియు 11 మధ్య ఉండాలి. సమాధానం 11 నెలల కంటే ఎక్కువ ఉంటే, సమాధానాన్ని సరిచూసుకుని “11” అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ఖచ్చితమైన వ్యవధిని గుర్తుచేసుకోలేకపోతే, సమాచారాన్ని రాబట్టడానికి తగినట్లుగా అడిగి నమోదు చేయండి. గర్భధారణ సమయం:</span>
<span style="color:blue">● 6 నెలల కంటే తక్కువ ఉంటే - ఇంటర్వ్యూయర్ 5 నెలలు అని నమోదు చేయాలి;</span>
<span style="color:blue">● లేదా 6 నెలల కంటే ఎక్కువ ఉంటే – ఇంటర్వ్యూయర్ 7 నెలలు అని నమోదు చేయాలి.</span>
<span style="color:blue">తెలియకపోతే, “99” అని నమోదు చేయండి. నిరాకరిస్తే, “88” అని నమోదు చేయండి.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">This question is intended to accurately record how many months the pregnancy had lasted by the time death occurred. Enter the number of completed months of pregnancy; for example if 7.5 months, 7 months should be entered. A valid answer must be between 0 and 11. If the answer is more than 11 months, verify the answer and enter “11”. If the respondent cannot recall the exact duration, probe appropriately to elicit the information and record. Duration of pregnancy:</span>
<span style="color:blue">● If less than 6 months - interviewer should enter 5 months;</span>
<span style="color:blue">● Or if more than 6 months – interviewer should enter 7 months.</span>
<span style="color:blue">If unknown, enter “99”. If refused, enter “88”.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">మరణం సంభవించిన సమయానికి గర్భధారణ ఎన్ని నెలలు కొనసాగిందో ఖచ్చితంగా నమోదు చేయడానికి ఈ ప్రశ్న ఉద్దేశించబడింది. గర్భధారణ పూర్తయిన నెలల సంఖ్యను నమోదు చేయండి, ఉదాహరణకు 7.5 నెలలు అయితే 7 నెలలు అని నమోదు చేయాలి. సరైన సమాధానం 0 మరియు 11 మధ్య ఉండాలి. సమాధానం 11 నెలల కంటే ఎక్కువ ఉంటే, సమాధానాన్ని సరిచూసుకుని “11” అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ఖచ్చితమైన వ్యవధిని గుర్తుచేసుకోలేకపోతే, సమాచారాన్ని రాబట్టడానికి తగినట్లుగా అడిగి నమోదు చేయండి. గర్భధారణ సమయం:</span>
<span style="color:blue">● 6 నెలల కంటే తక్కువ ఉంటే - ఇంటర్వ్యూయర్ 5 నెలలు అని నమోదు చేయాలి;</span>
<span style="color:blue">● లేదా కనీసం 6 నెలలు (6 నెలలు లేదా అంతకంటే ఎక్కువ) ఉంటే – ఇంటర్వ్యూయర్ 7 నెలలు అని నమోదు చేయాలి.</span>
<span style="color:blue">తెలియకపోతే, “99” అని నమోదు చేయండి. నిరాకరిస్తే, “88” అని నమోదు చేయండి.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">This question is intended to accurately record how many months the pregnancy had continued by the time death occurred. Record the number of completed months of pregnancy; for example, if 7.5 months, enter 7 months. A valid answer should be between 0 and 11. If the answer is more than 11 months, verify the answer and enter “11”. If the respondent cannot recall the exact duration, probe appropriately to elicit the information and record it. If the pregnancy duration was:</span>
<span style="color:blue">● Less than 6 months - the interviewer should enter 5 months;</span>
<span style="color:blue">● Or at least 6 months (6 months or more) – the interviewer should enter 7 months.</span>
<span style="color:blue">If unknown, enter “99”. If refused, enter “88”.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Pregnancy duration boundary gap: contrasts `'6 నెలల కంటే తక్కువ'` (<6 months) vs `'6 నెలల కంటే ఎక్కువ'` (>6 months), leaving exact 6 months orphaned; align upper branch to `'కనీసం 6 నెలలు'` (>=6 months). (BT note: Check boundary: '< 6 months' vs '> 6 months' ('6 నెలల కంటే ఎక్కువ ఉంటే' vs 'at least 6 months').)

### M375. `question / Id10325 / guidance_hint`
- **Item:** `question / Id10325 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question enquires about bleeding from the birth canal during the duration of pregnancy BEFORE the onset of birth pains or delivery. During pregnancy, the presence and timing of the bleeding is indicative of specific conditions. Note that the bleeding occurs while the deceased was still carrying the pregnancy. If bleeding was present, there will be following questions attempting to clarify more specific details of the timing of the bleeding during pregnancy. If "NO/DK/Ref", then skip to Id10323. NOTE: Questions Id10327, Id10323 and Id10324 are only relevant in the third trimester of pregnancy (and/or after delivery for Id10323-10324). It is important to cross check responses to these questions against the length of the pregnancy (Id10309). In the electronic version of the instrument, the questions will be skipped if pregnancy duration is below 6 months. In case of a “DK/Ref” answer to Id10309, questions Id10327, Id10323 and Id10324 should be asked as lack of exact awareness of pregnancy duration occurs not infrequently and these questions may have useful pertinent positive responses.</span>`
- **Previous Text:** `<span style="color:blue">ఈ ప్రశ్న పురిటి నొప్పులు లేదా ప్రసవం ప్రారంభం కావడానికి ముందు, గర్భధారణ సమయంలో యోని మార్గం నుండి రక్తం కారడం గురించి అడుగుతుంది. గర్భధారణ సమయంలో రక్తం కారడం మరియు ఆ సమయం నిర్దిష్ట ఆరోగ్య సమస్యలను సూచిస్తాయి. మరణించిన వ్యక్తి గర్భిణిగా ఉన్న సమయంలోనే రక్తం కారడం జరిగిందని గమనించండి. రక్తం కారడం జరిగినట్లయితే, గర్భధారణ సమయంలో రక్తం కారిన సమయానికి సంబంధించిన మరిన్ని వివరాలను స్పష్టం చేయడానికి తదుపరి ప్రశ్నలు ఉంటాయి. సమాధానం "లేదు/తెలియదు/నిరాకరించారు" అయితే, Id10323కి వెళ్లండి. గమనిక: Id10327, Id10323 మరియు Id10324 ప్రశ్నలు గర్భధారణ చివరి మూడు నెలల్లో మాత్రమే (మరియు/లేదా Id10323-10324 కోసం ప్రసవం తర్వాత) వర్తిస్తాయి. ఈ ప్రశ్నల సమాధానాలను గర్భధారణ కాలంతో (Id10309) సరిచూసుకోవడం ముఖ్యం. ఎలక్ట్రానిక్ పరికరంలో, గర్భధారణ కాలం 6 నెలల కంటే తక్కువగా ఉంటే ఈ ప్రశ్నలు దాటవేయబడతాయి. Id10309కి “తెలియదు/నిరాకరించారు” అని సమాధానం వచ్చిన సందర్భంలో, గర్భధారణ కాలంపై ఖచ్చితమైన అవగాహన లేకపోవడం తరచుగా జరుగుతుంది కాబట్టి Id10327, Id10323 మరియు Id10324 ప్రశ్నలను తప్పక అడగాలి, ఎందుకంటే వీటి ద్వారా ఉపయోగకరమైన సమాచారం లభించవచ్చు.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question asks about bleeding from the vaginal passage during pregnancy, before labour pains or delivery started. Bleeding during pregnancy and its timing indicate specific health problems. Note that the bleeding occurred while the deceased was pregnant. If bleeding occurred, follow-up questions clarify further details regarding the timing of bleeding during pregnancy. If the answer is "No/Don't know/Refused", go to Id10323. Note: Questions Id10327, Id10323, and Id10324 apply only in the last three months of pregnancy (and/or after delivery for Id10323-10324). It is important to cross-check the answers to these questions against pregnancy duration (Id10309). On an electronic device, these questions are skipped if pregnancy duration is less than 6 months. In case an answer of “Don't know/Refused” is received for Id10309, since lack of exact knowledge of pregnancy duration happens frequently, questions Id10327, Id10323, and Id10324 must be asked, as useful information may be obtained through them.</span>`
- **Corrected Text:** `<span style="color:blue">ఈ ప్రశ్న పురిటి నొప్పులు లేదా ప్రసవం ప్రారంభం కావడానికి ముందు, గర్భధారణ సమయంలో యోని మార్గం నుండి రక్తం కారడం గురించి అడుగుతుంది. గర్భధారణ సమయంలో రక్తం కారడం మరియు ఆ సమయం నిర్దిష్ట ఆరోగ్య సమస్యలను సూచిస్తాయి. మరణించిన వ్యక్తి గర్భిణిగా ఉన్న సమయంలోనే రక్తం కారడం జరిగిందని గమనించండి. రక్తం కారడం జరిగినట్లయితే, గర్భధారణ సమయంలో రక్తం కారిన సమయానికి సంబంధించిన మరిన్ని వివరాలను స్పష్టం చేయడానికి తదుపరి ప్రశ్నలు ఉంటాయి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10323 కి వెళ్లండి. గమనిక: Id10327, Id10323 మరియు Id10324 ప్రశ్నలు గర్భధారణ చివరి మూడు నెలల్లో మాత్రమే (మరియు/లేదా Id10323-10324 కోసం ప్రసవం తర్వాత) వర్తిస్తాయి. ఈ ప్రశ్నల సమాధానాలను గర్భధారణ కాలంతో (Id10309) సరిచూసుకోవడం ముఖ్యం. ఎలక్ట్రానిక్ పరికరంలో, గర్భధారణ కాలం 6 నెలల కంటే తక్కువగా ఉంటే ఈ ప్రశ్నలు దాటవేయబడతాయి. Id10309 కి “తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు” అని సమాధానం వచ్చిన సందర్భంలో, గర్భధారణ కాలంపై ఖచ్చితమైన అవగాహన లేకపోవడం తరచుగా జరుగుతుంది కాబట్టి Id10327, Id10323 మరియు Id10324 ప్రశ్నలను తప్పక అడగాలి, ఎందుకంటే వీటి ద్వారా ఉపయోగకరమైన సమాచారం లభించవచ్చు.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question asks about bleeding from the vaginal tract during pregnancy, before labor pains or delivery began. Bleeding during pregnancy and its timing indicate specific health problems. Note that the bleeding occurred while the deceased person was pregnant. If bleeding occurred, there are follow-up questions to clarify further details regarding the timing of bleeding during pregnancy. If the answer is "No/Don't know/Refused to answer", go to Id10323. Note: Questions Id10327, Id10323, and Id10324 apply only in the last three months of pregnancy (and/or after delivery for Id10323-10324). It is important to cross-check the answers to these questions with the duration of pregnancy (Id10309). On an electronic device, if the pregnancy duration is less than 6 months, these questions are skipped. In cases where the answer to Id10309 is “Don't know/Refused to answer”, since lack of exact awareness of pregnancy duration happens frequently, questions Id10327, Id10323, and Id10324 must be asked, because useful information may be obtained through them.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Id10323, Id10309` inside Telugu-script string; localize/transliterate into Telugu script.

### M376. `question / Id10323 / guidance_hint`
- **Item:** `question / Id10323 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Convulsions are rapid twitching or jerking movements of parts of the limbs or sometimes the entire limbs which frequently subside with the loss of consciousness. The common term for convulsions is fits, and there is often a local term for such movements. Convulsions are a serious sign, and are usually remembered by observers, and hence reported by respondents. Confirm the definition of convulsions carefully, if necessary with a demonstration, and record the response accordingly. Convulsions can indicate eclampsia (toxaemia of pregnancy), epilepsy, or several other serious medical conditions. The timing of the onset of these convulsions is important to distinguish the condition. Note that the last 3 months of pregnancy refers to the 7th-9th months of a full-term pregnancy.</span>`
- **Previous Text:** `<span style="color:blue">మూర్ఛ (ఫిట్స్) అనేది చేతులు, కాళ్ళ భాగాలు లేదా కొన్నిసార్లు మొత్తం చేతులు, కాళ్ళు వేగంగా కొట్టుకోవడం లేదా వణకడం లాంటి కదలికలు, ఇవి తరచుగా స్పృహ కోల్పోయిన తర్వాత తగ్గుతాయి. మూర్ఛ (ఫిట్స్) కు సాధారణ పదం ఫిట్స్, మరియు ఇటువంటి కదలికలకు స్థానికంగా కూడా ఒక పదం ఉంటుంది. మూర్ఛ (ఫిట్స్) అనేది తీవ్రమైన సంకేతం, మరియు సాధారణంగా చూసినవారు దీనిని గుర్తుపెట్టుకుంటారు, కాబట్టి ఉత్తరదాతలు దీని గురించి చెబుతారు. మూర్ఛ (ఫిట్స్) యొక్క అర్థాన్ని జాగ్రత్తగా నిర్ధారించుకోండి, అవసరమైతే చేసి చూపించండి, మరియు దానికి అనుగుణంగా సమాధానాన్ని నమోదు చేయండి. మూర్ఛ (ఫిట్స్) అనేది ఎక్లాంప్సియా (గర్భధారణ సమయంలో వచ్చే తీవ్రమైన రక్తపోటు సమస్య), ఎపిలెప్సీ, లేదా ఇతర తీవ్రమైన అనారోగ్య సమస్యలను సూచించవచ్చు. ఈ సమస్యను గుర్తించడానికి ఈ మూర్ఛ (ఫిట్స్) ఎప్పుడు మొదలైందో తెలుసుకోవడం ముఖ్యం. గర్భధారణ చివరి 3 నెలలు అంటే పూర్తి కాల గర్భధారణ యొక్క 7వ నుండి 9వ నెలలను సూచిస్తుందని గమనించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Convulsions (fits) are rapid jerking or shaking movements of parts of arms and legs or sometimes whole arms and legs, often subsiding after loss of consciousness. The common word for convulsions (fits) is fits, and locally there is also a term for such movements. Convulsions (fits) are a serious sign, and onlookers usually remember this, so respondents will report it. Carefully confirm the meaning of convulsions (fits), demonstrate if necessary, and record the answer accordingly. Convulsions (fits) may indicate eclampsia (severe blood pressure complication occurring during pregnancy), epilepsy, or other serious medical conditions. Knowing when these convulsions (fits) started is important to identify this condition. Note that the last 3 months of pregnancy refer to the 7th to 9th months of a full-term pregnancy.</span>`
- **Corrected Text:** `<span style="color:blue">మూర్ఛ (ఫిట్స్) అనేది చేతులు, కాళ్ళ భాగాలు లేదా కొన్నిసార్లు మొత్తం చేతులు, కాళ్ళు వేగంగా కొట్టుకోవడం లేదా వణకడం లాంటి కదలికలు, వీటితో పాటు తరచుగా స్పృహ తప్పడం జరుగుతుంది. మూర్ఛ (ఫిట్స్) కు సాధారణ పదం ఫిట్స్, మరియు ఇటువంటి కదలికలకు స్థానికంగా కూడా ఒక పదం ఉంటుంది. మూర్ఛ (ఫిట్స్) అనేది తీవ్రమైన సంకేతం, మరియు సాధారణంగా చూసినవారు దీనిని గుర్తుపెట్టుకుంటారు, కాబట్టి సమాధానమిచ్చే వ్యక్తులు దీని గురించి చెబుతారు. మూర్ఛ (ఫిట్స్) యొక్క అర్థాన్ని జాగ్రత్తగా నిర్ధారించుకోండి, అవసరమైతే చేసి చూపించండి, మరియు దానికి అనుగుణంగా సమాధానాన్ని నమోదు చేయండి. మూర్ఛ (ఫిట్స్) అనేది ఎక్లాంప్సియా (గర్భధారణ సమయంలో వచ్చే తీవ్రమైన రక్తపోటు సమస్య), మూర్ఛ వ్యాధి (ఎపిలెప్సీ), లేదా ఇతర తీవ్రమైన అనారోగ్య సమస్యలను సూచించవచ్చు. ఈ సమస్యను గుర్తించడానికి ఈ మూర్ఛ (ఫిట్స్) ఎప్పుడు మొదలైందో తెలుసుకోవడం ముఖ్యం. గర్భధారణ చివరి 3 నెలలు అంటే పూర్తి కాల గర్భధారణ యొక్క 7వ నుండి 9వ నెలలను సూచిస్తుందని గమనించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Convulsions (fits) are movements like parts of the arms and legs, or sometimes the whole arms and legs, jerking rapidly or shaking/trembling, which are often accompanied by loss of consciousness. The common word for convulsions (fits) is fits, and locally also there is a word for such movements. Convulsions (fits) are a serious sign, and usually those who saw it remember it, so the people answering will tell about this. Carefully confirm the meaning of convulsions (fits), demonstrate if necessary, and record the answer accordingly. Convulsions (fits) may indicate eclampsia (a severe blood pressure problem occurring during pregnancy), convulsive disease (epilepsy), or other serious health problems. To identify this problem, it is important to know when these convulsions (fits) started. Note that the last 3 months of pregnancy refers to the 7th to 9th months of a full-term pregnancy.</span>`
- **Clinical / Verbal Autopsy Rationale:** Literal `'స్పృహ కోల్పోయిన తర్వాత తగ్గుతాయి'` ('subside after loss of consciousness') + literary rejected term `'ఉత్తరదాతలు'` ('respondents', glossary requires `'సమాధానమిచ్చే వ్యక్తులు'`).; Round 2: remove splice duplication 'ఇవి తరచుగా దీనితో పాటు తరచుగా' and gloss 'ఎపిలెప్సీ'. (BT note: Note formal literary word 'ఉత్తరదాతలు' used once for respondents.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M377. `question / Id10324 / guidance_hint`
- **Item:** `question / Id10324 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Blurred vision means dimness of sight in normal light. This may or may not be accompanied by convulsions. Blurred vision is a subjective symptom, and may not be reported by the patient to her relatives. Explain the meaning of blurred vision, and record the response accordingly. The last 3 months of pregnancy refers to the 7th-9th months of a full-term pregnancy. For women that died during pregnancy (i.e., Id10305=YES), skip to Id10319. For women that had an abortion or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) skip to Id10329_b. For women that died during or post-delivery (i.e.,  Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES), continue to Id10328.</span>`
- **Previous Text:** `<span style="color:blue">మసకబారిన చూపు అంటే సాధారణ వెలుతురులో కూడా చూపు మందగించడం. దీనితో పాటు మూర్ఛ (ఫిట్స్) ఉండవచ్చు లేదా ఉండకపోవచ్చు. మసకబారిన చూపు అనేది ఒక వ్యక్తిగత లక్షణం, మరియు దీని గురించి రోగి తన బంధువులకు చెప్పి ఉండకపోవచ్చు. మసకబారిన చూపు యొక్క అర్థాన్ని వివరించి, దానికి అనుగుణంగా సమాధానాన్ని నమోదు చేయండి. గర్భధారణ చివరి 3 నెలలు అంటే పూర్తి కాల గర్భధారణ యొక్క 7వ నుండి 9వ నెలలను సూచిస్తుంది. గర్భధారణ సమయంలో మరణించిన స్త్రీల కోసం (అనగా, Id10305=YES), Id10319 కి వెళ్ళండి. గర్భం తీయించడం (అబార్షన్) లేదా గర్భం పోవడం జరిగిన స్త్రీల కోసం (అనగా, Id10334=YES; (Id10313=NO మరియు Id10308=YES)) Id10329_b కి వెళ్ళండి. ప్రసవం సమయంలో లేదా ప్రసవం తర్వాత మరణించిన స్త్రీల కోసం (అనగా, Id10312=YES; Id10313=YES; Id10313=YES మరియు Id10308=YES), Id10328 కి కొనసాగించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Blurred vision means reduced clarity of sight even in normal lighting. This may or may not be accompanied by convulsions (fits). Blurred vision is a subjective symptom, and the patient might not have told her relatives about it. Explain the meaning of blurred vision and record the answer accordingly. The last 3 months of pregnancy refer to the 7th to 9th months of a full-term pregnancy. For women who died during pregnancy (i.e., Id10305=YES), go to Id10319. For women who had an induced abortion (abortion) or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) go to Id10329_b. For women who died during delivery or after delivery (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES), continue to Id10328.</span>`
- **Corrected Text:** `<span style="color:blue">మసకబారిన చూపు అంటే సాధారణ వెలుతురులో కూడా చూపు మందగించడం. దీనితో పాటు మూర్ఛ (ఫిట్స్) ఉండవచ్చు లేదా ఉండకపోవచ్చు. మసకబారిన చూపు అనేది ఒక వ్యక్తిగత లక్షణం, మరియు దీని గురించి రోగి తన బంధువులకు చెప్పి ఉండకపోవచ్చు. మసకబారిన చూపు యొక్క అర్థాన్ని వివరించి, దానికి అనుగుణంగా సమాధానాన్ని నమోదు చేయండి. గర్భధారణ చివరి 3 నెలలు అంటే పూర్తి కాల గర్భధారణ యొక్క 7వ నుండి 9వ నెలలను సూచిస్తుంది. గర్భధారణ సమయంలో మరణించిన స్త్రీల కోసం (అనగా, Id10305=అవును), Id10319 కి వెళ్ళండి. గర్భం తీయించడం (అబార్షన్) లేదా గర్భం పోవడం జరిగిన స్త్రీల కోసం (అనగా, Id10334=అవును; (Id10313=లేదు మరియు Id10308=అవును)) Id10329_b కి వెళ్ళండి. ప్రసవం సమయంలో లేదా ప్రసవం తర్వాత మరణించిన స్త్రీల కోసం (అనగా, Id10312=అవును; Id10313=అవును; Id10313=అవును మరియు Id10308=అవును), Id10328 కి కొనసాగించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Blurred vision means dimness/weakening of vision even in normal light. Convulsions (fits) may or may not accompany this. Blurred vision is a subjective/personal symptom, and the patient might not have told her relatives about it. Explain the meaning of blurred vision and record the answer accordingly. The last 3 months of pregnancy refers to the 7th to 9th months of a full-term pregnancy. For women who died during pregnancy (i.e., Id10305=Yes), go to Id10319. For women who had an abortion or miscarriage (i.e., Id10334=Yes; (Id10313=No and Id10308=Yes)) go to Id10329_b. For women who died during delivery or after delivery (i.e., Id10312=Yes; Id10313=Yes; Id10313=Yes and Id10308=Yes), continue to Id10328.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `YES, NO` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English 'YES' and 'NO' retained in logic expressions.)

### M378. `question / Id10328 / guidance_hint`
- **Item:** `question / Id10328 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question refers to bleeding during the birth process AFTER the onset of labour pains but before the complete delivery of the birth. Excessive bleeding during labour and delivery could be due to injury to the uterus (use local term) or birth canal. Confirm the timing of the bleeding as having started AFTER the onset of birth pains, and during labour before delivering the baby, and record the response accordingly. For women that died during labour or delivery (i.e., Id10312=YES), skip to Id10331. For women that died post-delivery (i.e., Id10313=YES and Id10308=YES), continue to Id10329_a. </span>`
- **Previous Text:** `<span style="color:blue">ఈ ప్రశ్న పురిటి నొప్పులు మొదలైన తర్వాత, కానీ బిడ్డ పుట్టుక/ప్రసవం పూర్తిగా జరగకముందు ప్రసవ ప్రక్రియ సమయంలో రక్తం కారడం గురించి సూచిస్తుంది. పురిటి నొప్పులు మరియు ప్రసవం సమయంలో అధికంగా రక్తం కారడం అనేది గర్భాశయానికి లేదా జనన మార్గానికి గాయం కావడం వల్ల జరగవచ్చు. పురిటి నొప్పులు ప్రారంభమైన తర్వాత, బిడ్డ పుట్టడానికి ముందు పురిటి నొప్పుల సమయంలోనే రక్తం కారడం ప్రారంభమైందని నిర్ధారించుకుని, సమాధానాన్ని తదనుగుణంగా నమోదు చేయండి. పురిటి నొప్పులు లేదా ప్రసవం సమయంలో మరణించిన మహిళల కోసం (అనగా, Id10312=అవును), Id10331కి వెళ్లండి. ప్రసవం తర్వాత మరణించిన మహిళల కోసం (అనగా, Id10313=అవును మరియు Id10308=అవును), Id10329_aకి కొనసాగించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question refers to bleeding during the delivery process after labour pains started, but before birth/delivery of the baby was completely finished. Excessive bleeding during labour pains and delivery may occur due to injury to the uterus or birth canal. Confirm that bleeding started during labour pains after labour pains began and before the baby was born, and record the answer accordingly. For women who died during labour pains or delivery (i.e., Id10312=Yes), go to Id10331. For women who died after delivery (i.e., Id10313=Yes and Id10308=Yes), continue to Id10329_a.</span>`
- **Corrected Text:** `<span style="color:blue">ఈ ప్రశ్న పురిటి నొప్పులు మొదలైన తర్వాత, కానీ బిడ్డ పుట్టుక/ప్రసవం పూర్తిగా జరగకముందు ప్రసవ ప్రక్రియ సమయంలో రక్తం కారడం గురించి సూచిస్తుంది. పురిటి నొప్పులు మరియు ప్రసవం సమయంలో అధికంగా రక్తం కారడం అనేది గర్భాశయానికి లేదా జనన మార్గానికి గాయం కావడం వల్ల జరగవచ్చు. పురిటి నొప్పులు ప్రారంభమైన తర్వాత, బిడ్డ పుట్టడానికి ముందు పురిటి నొప్పుల సమయంలోనే రక్తం కారడం ప్రారంభమైందని నిర్ధారించుకుని, సమాధానాన్ని తదనుగుణంగా నమోదు చేయండి. పురిటి నొప్పులు లేదా ప్రసవం సమయంలో మరణించిన మహిళల కోసం (అనగా, Id10312=అవును), Id10331 కి వెళ్లండి. ప్రసవం తర్వాత మరణించిన మహిళల కోసం (అనగా, Id10313=అవును; Id10313=అవును మరియు Id10308=అవును), Id10329_a కి కొనసాగించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question refers to bleeding during the delivery process after labor pains started, but before the birth/delivery of the baby was completely finished. Excessive bleeding during labor pains and delivery can occur due to injury to the uterus or the birth canal. Confirm that bleeding started during labor pains after labor pains had begun and before the baby was born, and record the answer accordingly. For women who died during labor pains or delivery (i.e., Id10312=Yes), go to Id10331. For women who died after delivery (i.e., Id10313=Yes; Id10313=Yes and Id10308=Yes), continue to Id10329_a.</span>`
- **Clinical / Verbal Autopsy Rationale:** Omitted standalone postpartum condition in skip rule: `'Id10313=అవును మరియు Id10308=అవును'` omits standalone `'Id10313=YES;'` (compare `Id10324` & `Id10329_a`). Retains raw English/Latin token(s) `Id10331, Id10329, a` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Check postpartum skip condition: 'Id10313=అవును మరియు Id10308=అవును' omits standalone 'Id10313=YES;' (compare Id10324/Id10329_a where 'Id10313=YES; Id10313=YES and Id10308=YES').)

### M379. `question / Id10329_a / guidance_hint`
- **Item:** `question / Id10329_a / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Some bleeding is normal immediately (up to 1–2 hours) after the delivery. However, excessive bleeding (more than the normal expectation of up to 500 ml in addition to the placenta (afterbirth) leading to death within 1–2 days of delivery is usually distinctly remembered and reported as such by family respondents. In such cases, even if the delivery were at home, the excessive bleeding would be reported by the attending midwife, and would have led to an attempt to seek health care, which would also be recalled. Use these probes to confirm excessive bleeding. For women that died post-delivery (i.e., Id10313=YES; Id10313=YES and Id10308=YES), skip to Id10322_b.</span>`
- **Previous Text:** `<span style="color:blue">ప్రసవం అయిన వెంటనే (1–2 గంటల వరకు) కొద్దిగా రక్తం కారడం సాధారణం. అయితే, ప్రసవం తర్వాత మావితో పాటు సాధారణ అంచనా (సుమారు 500 మి.లీ.) కంటే ఎక్కువగా రక్తం కారడం వల్ల 1–2 రోజుల్లో మరణం సంభవిస్తే, దానిని కుటుంబంలోని సమాధానమిచ్చే వ్యక్తి స్పష్టంగా గుర్తుంచుకుని చెబుతారు. అలాంటి సందర్భాలలో, ప్రసవం ఇంట్లోనే జరిగినా కూడా, కాన్పు చేసిన దాయి అధికంగా రక్తం కారడం గురించి చెప్పి ఉంటారు, అలాగే వైద్యం కోసం ప్రయత్నించి ఉంటారు, అది కూడా వారికి గుర్తుంటుంది. అధికంగా రక్తం కారడాన్ని నిర్ధారించుకోవడానికి ఈ వివరాలను అడగండి. ప్రసవం తర్వాత చనిపోయిన మహిళల కోసం (అనగా, Id10313=YES; Id10313=YES మరియు Id10308=YES), Id10322_b కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Slight bleeding immediately after delivery (for up to 1–2 hours) is normal. However, if bleeding greater than the normal expected amount (about 500 ml) along with the placenta after delivery leads to death within 1–2 days, a family respondent will clearly remember and report it. In such cases, even if delivery happened at home, the birth attendant/midwife (dai) would have mentioned the excessive bleeding, and medical treatment would have been sought, which they will also remember. Probe for these details to confirm excessive bleeding. For women who died after delivery (i.e., Id10313=YES; Id10313=YES and Id10308=YES), go to Id10322_b.</span>`
- **Corrected Text:** `<span style="color:blue">ప్రసవం అయిన వెంటనే (1–2 గంటల వరకు) కొద్దిగా రక్తం కారడం సాధారణం. అయితే, ప్రసవం తర్వాత మావితో పాటు సాధారణ అంచనా (సుమారు 500 మి.లీ.) కంటే ఎక్కువగా రక్తం కారడం వల్ల 1–2 రోజుల్లో మరణం సంభవిస్తే, దానిని కుటుంబంలోని సమాధానమిచ్చే వ్యక్తి స్పష్టంగా గుర్తుంచుకుని చెబుతారు. అలాంటి సందర్భాలలో, ప్రసవం ఇంట్లోనే జరిగినా కూడా, కాన్పు చేసిన దాయి అధికంగా రక్తం కారడం గురించి చెప్పి ఉంటారు, అలాగే వైద్యం కోసం ప్రయత్నించి ఉంటారు, అది కూడా వారికి గుర్తుంటుంది. అధికంగా రక్తం కారడాన్ని నిర్ధారించుకోవడానికి ఈ వివరాలను అడగండి. ప్రసవం తర్వాత చనిపోయిన మహిళల కోసం (అనగా, Id10313=అవును; Id10313=అవును మరియు Id10308=అవును), Id10322_b కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Slight bleeding immediately after delivery (for up to 1–2 hours) is normal. However, if death occurs within 1–2 days due to bleeding more than the normal estimate (about 500 ml) along with the placenta after delivery, the respondent in the family will clearly remember and report it. In such cases, even if the delivery took place at home, the birth attendant (dai) who conducted the delivery would have mentioned the excessive bleeding, and they would also have tried to seek medical treatment, which they will also remember. Probe for these details to confirm excessive bleeding. For women who died after delivery (i.e., Id10313=Yes; Id10313=Yes and Id10308=Yes), go to Id10322_b.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `YES` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English 'YES' retained in logic expressions.)

### M380. `question / Id10322_b / guidance_hint`
- **Item:** `question / Id10322_b / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Foul smelling vaginal discharge is indicative of infection of the birth canal, and can be noticed after delivery or abortion. There may be accompanying signs of pain in the lower abdomen and fever. Probe carefully and record the responses. For women that had an abortion or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) skip to Id10319. Otherwise, continue to Id10331. NOTE: The following questions Id10331-Id10337 are only relevant for women that died during or post-delivery (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES).</span>`
- **Previous Text:** `<span style="color:blue">యోని నుండి దుర్వాసనతో కూడిన ద్రవం రావడం అనేది ప్రసవ మార్గంలో ఇన్ఫెక్షన్ ఉందని సూచిస్తుంది, మరియు ఇది ప్రసవం లేదా గర్భం తీయించడం (అబార్షన్) తర్వాత కనిపించవచ్చు. దీనితో పాటు పొట్ట కింది భాగంలో నొప్పి మరియు జ్వరం వంటి లక్షణాలు కూడా ఉండవచ్చు. జాగ్రత్తగా అడిగి తెలుసుకుని, సమాధానాలను నమోదు చేయండి. గర్భం తీయించడం (అబార్షన్) లేదా గర్భం పోవడం జరిగిన స్త్రీల కోసం (అనగా, Id10334=YES; (Id10313=NO మరియు Id10308=YES)) Id10319 కి వెళ్ళండి. లేకపోతే, Id10331 కి కొనసాగించండి. గమనిక: క్రింది ప్రశ్నలు Id10331-Id10337 కేవలం ప్రసవం సమయంలో లేదా ప్రసవం తర్వాత మరణించిన స్త్రీలకు మాత్రమే వర్తిస్తాయి (అనగా, Id10312=YES; Id10313=YES; Id10313=YES మరియు Id10308=YES).</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Foul-smelling fluid coming from the vagina indicates an infection in the birth canal, and this may appear after delivery or abortion. It may also be accompanied by symptoms such as lower abdominal pain and fever. Probe carefully and record the answers. For women who had an induced abortion (abortion) or miscarriage (i.e., Id10334=YES; (Id10313=NO and Id10308=YES)) go to Id10319. Otherwise, continue to Id10331. Note: The following questions Id10331-Id10337 apply solely to women who died during delivery or after delivery (i.e., Id10312=YES; Id10313=YES; Id10313=YES and Id10308=YES).</span>`
- **Corrected Text:** `<span style="color:blue">యోని నుండి దుర్వాసనతో కూడిన ద్రవం రావడం అనేది ప్రసవ మార్గంలో ఇన్ఫెక్షన్ ఉందని సూచిస్తుంది, మరియు ఇది ప్రసవం లేదా గర్భం తీయించడం (అబార్షన్) తర్వాత కనిపించవచ్చు. దీనితో పాటు పొట్ట కింది భాగంలో నొప్పి మరియు జ్వరం వంటి లక్షణాలు కూడా ఉండవచ్చు. జాగ్రత్తగా అడిగి తెలుసుకుని, సమాధానాలను నమోదు చేయండి. గర్భం తీయించడం (అబార్షన్) లేదా గర్భం పోవడం జరిగిన స్త్రీల కోసం (అనగా, Id10334=అవును; (Id10313=లేదు మరియు Id10308=అవును)) Id10319 కి వెళ్ళండి. లేకపోతే, Id10331 కి కొనసాగించండి. గమనిక: క్రింది ప్రశ్నలు Id10331-Id10337 కేవలం ప్రసవం సమయంలో లేదా ప్రసవం తర్వాత మరణించిన స్త్రీలకు మాత్రమే వర్తిస్తాయి (అనగా, Id10312=అవును; Id10313=అవును; Id10313=అవును మరియు Id10308=అవును).</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Foul-smelling fluid coming from the vagina indicates an infection in the birth canal, and this may appear after delivery or abortion. Along with this, symptoms such as lower abdominal pain and fever may also be present. Probe carefully and record the answers. For women who had an abortion or miscarriage (i.e., Id10334=Yes; (Id10313=No and Id10308=Yes)) go to Id10319. Otherwise, continue to Id10331. Note: The following questions Id10331-Id10337 apply only to women who died during delivery or after delivery (i.e., Id10312=Yes; Id10313=Yes; Id10313=Yes and Id10308=Yes).</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: retains untranslated English option code(s) (`YES`/`NO`/`DK`/`Ref`) in interviewer skip/logic instructions. Retains raw English/Latin token(s) `YES, NO` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: English 'YES' and 'NO' retained in logic expressions.)

### M381. `question / Id10332 / guidance_hint`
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
<span style="color:blue">పురిటి నొప్పులు ప్రారంభమైనప్పటి నుండి బిడ్డ ప్రసవం అయ్యే వరకు పట్టిన సమయం మరణ కారణం తెలుసుకోవడానికి ఒక ముఖ్యమైన సూచిక. మొదటి గర్భధారణలలో, ఇది సాధారణంగా 6–12 గంటల లోపు (సగటున 8 గంటలు) ఉంటుంది; తర్వాతి గర్భధారణలలో ఇంకా తక్కువ సమయం పడుతుంది. 12 గంటల కంటే ఎక్కువ సమయం పాటు పురిటి నొప్పులు ఉంటే బంధువులు సాధారణంగా గుర్తుంచుకుంటారు. సమాధానం వేరే యూనిట్లలో చెప్పినా, నమోదు చేయడానికి గంటలను ఉపయోగించండి. 60 నిమిషాల కంటే తక్కువ = 0 గంటలు. 1 రోజు = 24 గంటలు. తెలియకపోతే "99" నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే "88" నమోదు చేయండి. సరైన సమాధానం 0 నుండి 99 మధ్య ఉండాలి. సమాధానం 98 గంటల కంటే ఎక్కువైతే, నిర్ధారించుకుని “98” నమోదు చేయండి. ఒకవేళ సమయం 88 గంటలు అయితే, అది నిరాకరించిన సమాధానంగా నమోదు కాకుండా ఉండటానికి “87” అని నమోదు చేయండి. ఒకవేళ సమాధానమిచ్చే వ్యక్తి కచ్చితమైన సమయాన్ని గుర్తుచేసుకోలేకపోతే, వివరంగా అడిగి నమోదు చేయండి. ఒకవేళ పురిటి నొప్పులు:</span>
<span style="color:blue">● 24 గంటల కంటే తక్కువ సమయం ఉంటే - ఇంటర్వ్యూయర్ 23 గంటలు నమోదు చేయాలి; </span>
<span style="color:blue">● 24 గంటల కంటే ఎక్కువ సమయం ఉంటే – ఇంటర్వ్యూయర్ 25 గంటలు నమోదు చేయాలి.</span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">The time elapsed from when labour pains started until the baby was delivered is an important indicator for determining the cause of death. In first pregnancies, this is usually within 6–12 hours (average 8 hours); in subsequent pregnancies it takes even less time. Relatives usually remember if labour pains lasted more than 12 hours. Even if the answer is stated in other units, use hours to record it. Less than 60 minutes = 0 hours. 1 day = 24 hours. If unknown enter "99". If refused to answer enter "88". A valid answer must be between 0 and 99. If the answer is more than 98 hours, confirm and enter “98”. If the duration is 88 hours, enter “87” so it is not recorded as a refused answer. If the respondent cannot recall the exact duration, probe in detail and record. If labour pains lasted:</span>
<span style="color:blue">● Less than 24 hours - interviewer should enter 23 hours; </span>
<span style="color:blue">● More than 24 hours – interviewer should enter 25 hours.</span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">పురిటి నొప్పులు ప్రారంభమైనప్పటి నుండి బిడ్డ ప్రసవం అయ్యే వరకు పట్టిన సమయం మరణ కారణం తెలుసుకోవడానికి ఒక ముఖ్యమైన సూచిక. మొదటి గర్భధారణలలో, ఇది సాధారణంగా 6–12 గంటల లోపు (సగటున 8 గంటలు) ఉంటుంది; తర్వాతి గర్భధారణలలో ఇంకా తక్కువ సమయం పడుతుంది. 12 గంటల కంటే ఎక్కువ సమయం పాటు పురిటి నొప్పులు ఉంటే బంధువులు సాధారణంగా గుర్తుంచుకుంటారు. సమాధానం వేరే యూనిట్లలో చెప్పినా, నమోదు చేయడానికి గంటలను ఉపయోగించండి. 60 నిమిషాల కంటే తక్కువ = 0 గంటలు. 1 రోజు = 24 గంటలు. తెలియకపోతే "99" నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే "88" నమోదు చేయండి. సరైన సమాధానం 0 నుండి 99 మధ్య ఉండాలి. సమాధానం 98 గంటల కంటే ఎక్కువైతే, నిర్ధారించుకుని “98” నమోదు చేయండి. ఒకవేళ సమయం 88 గంటలు అయితే, అది నిరాకరించిన సమాధానంగా నమోదు కాకుండా ఉండటానికి “87” అని నమోదు చేయండి. ఒకవేళ సమాధానమిచ్చే వ్యక్తి కచ్చితమైన సమయాన్ని గుర్తుచేసుకోలేకపోతే, వివరంగా అడిగి నమోదు చేయండి. ఒకవేళ పురిటి నొప్పులు:</span>
<span style="color:blue">● 24 గంటల కంటే తక్కువ సమయం ఉంటే - ఇంటర్వ్యూయర్ 23 గంటలు నమోదు చేయాలి; </span>
<span style="color:blue">● కనీసం 24 గంటలు (24 గంటలు లేదా అంతకంటే ఎక్కువ సమయం) ఉంటే – ఇంటర్వ్యూయర్ 25 గంటలు నమోదు చేయాలి.</span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The time taken from the onset of labor pains until the baby is delivered is an important indicator for determining the cause of death. In first pregnancies, this is usually under 6–12 hours (average 8 hours); in subsequent pregnancies it takes even less time. Relatives usually remember if labor pains lasted for more than 12 hours. Even if the answer is stated in other units, use hours to record it. Less than 60 minutes = 0 hours. 1 day = 24 hours. If unknown, enter "99". If they refuse to answer, enter "88". A valid answer should be between 0 and 99. If the answer is more than 98 hours, confirm and enter “98”. If the duration is 88 hours, enter “87” so that it is not recorded as a refused answer. If the respondent cannot recall the exact duration, probe in detail and record. If labor pains lasted:</span>
<span style="color:blue">● Less than 24 hours - the interviewer should enter 23 hours; </span>
<span style="color:blue">● At least 24 hours (24 hours or more) – the interviewer should enter 25 hours.</span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Labour duration boundary gap: contrasts `'24 గంటల కంటే తక్కువ'` (<24h) vs `'24 గంటల కంటే ఎక్కువ'` (>24h), leaving exact 24 hours orphaned; align upper branch to `'కనీసం 24 గంటలు'` (>=24h).

### M382. `question / Id10342 / guidance_hint`
- **Item:** `question / Id10342 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">A normal vaginal delivery is one in which the head of the baby is delivered first; and there is no support or assistance to the process through use of instruments. Instrumental deliveries, using forceps or a vacuum, are only conducted in health facilities, and the family members are usually informed if this was conducted. Confirm the mode of delivery, and record the response accordingly. If the response is "YES", skip to Id10330. If the response is "NO/DK/Ref", proceed to the next question.</span>`
- **Previous Text:** `<span style="color:blue">సాధారణ యోని ప్రసవం అంటే శిశువు తల ముందుగా బయటకు రావడం; మరియు ఈ ప్రక్రియలో ఎటువంటి పరికరాల సహాయం తీసుకోకపోవడం. ఫోర్సెప్స్ లేదా వాక్యూమ్ వంటి పరికరాలను ఉపయోగించి చేసే ప్రసవాలు ఆరోగ్య కేంద్రాలలో మాత్రమే జరుగుతాయి మరియు ఇలా చేసినట్లయితే సాధారణంగా కుటుంబ సభ్యులకు తెలియజేస్తారు. ప్రసవం జరిగిన పద్ధతిని నిర్ధారించుకుని, తదనుగుణంగా సమాధానాన్ని నమోదు చేయండి. సమాధానం "అవును" అయితే, Id10330కి వెళ్లండి. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, తర్వాతి ప్రశ్నకు వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Normal vaginal delivery means the infant's head comes out first; and no assistance of instruments is used in this process. Deliveries performed using instruments such as forceps or vacuum take place only at health facilities, and if performed family members are usually informed. Confirm the mode of delivery and record the answer accordingly. If the answer is "Yes", go to Id10330. If the answer is "No/Don't know/Refused to say", go to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">సాధారణ యోని ప్రసవం అంటే శిశువు తల ముందుగా బయటకు రావడం; మరియు ఈ ప్రక్రియలో ఎటువంటి పరికరాల సహాయం తీసుకోకపోవడం. ఫోర్సెప్స్ లేదా వాక్యూమ్ వంటి పరికరాలను ఉపయోగించి చేసే ప్రసవాలు ఆరోగ్య కేంద్రాలలో మాత్రమే జరుగుతాయి మరియు ఇలా చేసినట్లయితే సాధారణంగా కుటుంబ సభ్యులకు తెలియజేస్తారు. ప్రసవం జరిగిన పద్ధతిని నిర్ధారించుకుని, తదనుగుణంగా సమాధానాన్ని నమోదు చేయండి. సమాధానం "అవును" అయితే, Id10330 కి వెళ్లండి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, తర్వాతి ప్రశ్నకు వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Normal vaginal delivery means the infant's head comes out first, and no instrumental assistance is used in this process. Deliveries performed using instruments such as forceps or vacuum take place only in health facilities, and if done, family members are usually informed. Confirm the mode of delivery and record the answer accordingly. If the answer is "Yes", go to Id10330. If the answer is "No/Don't know/Refused to answer", go to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `Id10330` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: 'ఫోర్సెప్స్' and 'వాక్యూమ్' are Telugu-script transliterations without gloss.)

### M383. `question / Id10343 / guidance_hint`
- **Item:** `question / Id10343 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">If instrumentation was used to assist the delivery, record “YES” here, and skip to Id10330. These instruments (forceps or vacuum) may be placed on the baby’s head or in some cases used to assist with a breech delivery (forceps). If the response is "NO/DK/Ref", proceed with the next question.</span>`
- **Previous Text:** `<span style="color:blue">ప్రసవానికి సహాయపడటానికి పరికరాలను ఉపయోగించినట్లయితే, ఇక్కడ “అవును” అని నమోదు చేసి, Id10330కి వెళ్లండి. ఈ పరికరాలను (ఫోర్సెప్స్ లేదా వాక్యూమ్) శిశువు తలపై ఉంచవచ్చు లేదా కొన్ని సందర్భాల్లో కాళ్లు/పిరుదులు ముందుగా వచ్చే ప్రసవానికి (ఫోర్సెప్స్) సహాయపడటానికి ఉపయోగిస్తారు. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, తర్వాతి ప్రశ్నకు వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If instruments were used to assist delivery, record “Yes” here and go to Id10330. These instruments (forceps or vacuum) may be placed on the infant's head or in some cases used to assist a breech delivery where legs/buttocks come first (forceps). If the answer is "No/Don't know/Refused to say", go to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">ప్రసవానికి సహాయపడటానికి పరికరాలను ఉపయోగించినట్లయితే, ఇక్కడ “అవును” అని నమోదు చేసి, Id10330 కి వెళ్లండి. ఈ పరికరాలను (ఫోర్సెప్స్ లేదా వాక్యూమ్) శిశువు తలపై ఉంచవచ్చు లేదా కొన్ని సందర్భాల్లో కాళ్లు/పిరుదులు ముందుగా వచ్చే ప్రసవానికి (ఫోర్సెప్స్) సహాయపడటానికి ఉపయోగిస్తారు. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, తర్వాతి ప్రశ్నకు వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If instruments were used to assist delivery, enter “Yes” here and go to Id10330. These instruments (forceps or vacuum) may be placed on the infant's head, or in some cases (forceps) are used to assist a breech delivery where legs/buttocks come first. If the answer is "No/Don't know/Refused to answer", go to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `Id10330` inside Telugu-script string; localize/transliterate into Telugu script. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M384. `question / Id10320 / guidance_hint`
- **Item:** `question / Id10320 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Ask and record whether any of the child births had taken place through operations. The history of previous Caesarean sections increases the risk of certain maternal causes of death. Some respondents may not be aware of the term Caesarean section so you can also ask about a surgical or operative abdominal delivery.</span>`
- **Previous Text:** `<span style="color:blue">పిల్లల పుట్టుకలలో ఏదైనా ఆపరేషన్ల ద్వారా జరిగిందా అని అడిగి నమోదు చేయండి. గతంలో సిజేరియన్ సెక్షన్లు జరిగిన చరిత్ర ఉండటం వల్ల తల్లి మరణం సంభవించే కొన్ని ప్రమాదాలు పెరుగుతాయి. కొంతమంది ప్రతిస్పందకులకు సిజేరియన్ సెక్షన్ అనే పదం తెలియకపోవచ్చు, కాబట్టి మీరు పొట్టపై సర్జరీ లేదా ఆపరేషన్ ద్వారా చేసిన ప్రసవం గురించి కూడా అడగవచ్చు.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask and record whether any of the childbirths took place through operations. Having a history of previous caesarean sections increases certain risks of maternal death. Some respondents may not know the term caesarean section, so you may also ask about delivery performed via surgery or operation on the abdomen.</span>`
- **Corrected Text:** `<span style="color:blue">పిల్లల పుట్టుకలలో ఏదైనా ఆపరేషన్ల ద్వారా జరిగిందా అని అడిగి నమోదు చేయండి. గతంలో సిజేరియన్ సెక్షన్లు జరిగిన చరిత్ర ఉండటం వల్ల తల్లి మరణం సంభవించే కొన్ని ప్రమాదాలు పెరుగుతాయి. కొంతమంది సమాధానమిచ్చే వ్యక్తులకు సిజేరియన్ సెక్షన్ అనే పదం తెలియకపోవచ్చు, కాబట్టి మీరు పొట్టపై సర్జరీ లేదా ఆపరేషన్ ద్వారా చేసిన ప్రసవం గురించి కూడా అడగవచ్చు.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Ask and record whether any of the childbirths occurred through operations. Having a history of previous Caesarean sections increases certain risks of maternal death occurring. Some respondents may not know the term Caesarean section, so you may also ask about a delivery done via surgery or operation on the abdomen.</span>`
- **Clinical / Verbal Autopsy Rationale:** Glossary violation: uses `'ప్రతిస్పందకులకు'` instead of `'సమాధానమిచ్చే వ్యక్తులకు'` ('respondents'). (BT note: Note formal word 'ప్రతిస్పందకులకు' used for respondents.)

### M385. `question / Id10354 / guidance_hint`
- **Item:** `question / Id10354 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This is important to know because babies from multiple births carry additional risks from some causes. If two or more children are born at the same time, it is counted as multiple births even if one or more of the babies are born dead. Ask only for deceased who were < 1 year old. For Neonates: If "NO/DK/Ref", skip to Id10356.</span>`
- **Previous Text:** `<span style="color:blue">బహుళ జననాలలో (కవలలు మొదలైనవారు) పుట్టిన శిశువులకు కొన్ని కారణాల వల్ల అదనపు ప్రమాదాలు ఉంటాయి కాబట్టి ఇది తెలుసుకోవడం ముఖ్యం. ఇద్దరు లేదా అంతకంటే ఎక్కువ మంది పిల్లలు ఒకేసారి జన్మిస్తే, వారిలో ఒకరు లేదా అంతకంటే ఎక్కువ మంది శిశువులు చనిపోయి పుట్టినా కూడా అది బహుళ పుట్టుకగా పరిగణించబడుతుంది. < 1 సంవత్సరం కంటే తక్కువ వయస్సు గల మరణించిన వ్యక్తి కొరకు మాత్రమే అడగండి. నవజాత శిశువుల కోసం: "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10356కి వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Because infants born in multiple births (twins etc.) carry additional risks from certain causes, knowing this is important. If two or more babies are born at once, even if one or more of those infants is stillborn, it is still considered a multiple birth. Ask only for a deceased person aged < 1 year. For neonates: If "No/Don't know/Refused to say", go to Id10356.</span>`
- **Corrected Text:** `<span style="color:blue">బహుళ జననాలలో (కవలలు మొదలైనవారు) పుట్టిన శిశువులకు కొన్ని కారణాల వల్ల అదనపు ప్రమాదాలు ఉంటాయి కాబట్టి ఇది తెలుసుకోవడం ముఖ్యం. ఇద్దరు లేదా అంతకంటే ఎక్కువ మంది పిల్లలు ఒకేసారి జన్మిస్తే, వారిలో ఒకరు లేదా అంతకంటే ఎక్కువ మంది శిశువులు చనిపోయి పుట్టినా కూడా అది బహుళ పుట్టుకగా పరిగణించబడుతుంది. < 1 సంవత్సరం కంటే తక్కువ వయస్సు గల మరణించిన వ్యక్తి కొరకు మాత్రమే అడగండి. నవజాత శిశువుల కోసం: "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10356 కి వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">It is important to know this because infants born in multiple births (twins, etc.) have additional risks due to certain causes. If two or more children are born at the same time, even if one or more of those infants were stillborn, it is still considered a multiple birth. Ask only for a deceased person aged < 1 year (less than 1 year). For neonates: if "No/Don't know/Refused to answer", go to Id10356.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `Id10356` inside Telugu-script string; localize/transliterate into Telugu script.

### M386. `question / Id10365 / guidance_hint`
- **Item:** `question / Id10365 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question is to be asked only if the response to Id10363 was "NO/DK/Ref". Babies born larger than usual are associated with problems caused to the mother during delivery, but sometimes the newborn also carries increased risks from birth injuries, and from congenital malformations, and diabetes.</span>`
- **Previous Text:** `<span style="color:blue">Id10363 కి సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితేనే ఈ ప్రశ్న అడగాలి. సాధారణం కంటే పెద్దగా పుట్టే శిశువుల వల్ల ప్రసవం సమయంలో తల్లికి సమస్యలు వచ్చే అవకాశం ఉంటుంది, అంతేకాకుండా కొన్నిసార్లు నవజాత శిశువుకు కూడా పుట్టుక సమయంలో గాయాలు, పుట్టుకతో వచ్చే లోపాలు మరియు మధుమేహం (షుగర్) నుండి ఎక్కువ ప్రమాదం ఉంటుంది.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Ask this question only if the answer to Id10363 is "No/Don't know/Refused to say". Babies born larger than normal can cause complications for the mother during delivery, and sometimes the neonate also faces higher risk from birth injuries, congenital defects, and diabetes (sugar).</span>`
- **Corrected Text:** `<span style="color:blue">Id10363 కి సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితేనే ఈ ప్రశ్న అడగాలి. సాధారణం కంటే పెద్దగా పుట్టే శిశువుల వల్ల ప్రసవం సమయంలో తల్లికి సమస్యలు వచ్చే అవకాశం ఉంటుంది, అంతేకాకుండా కొన్నిసార్లు నవజాత శిశువుకు కూడా పుట్టుక సమయంలో గాయాలు, పుట్టుకతో వచ్చే లోపాలు మరియు మధుమేహం (షుగర్) నుండి ఎక్కువ ప్రమాదం ఉంటుంది.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question should be asked only if the answer to Id10363 is "No/Don't know/Refused to answer". Infants born larger than normal can cause complications for the mother during delivery, and sometimes the newborn infant is also at greater risk from birth injuries, congenital defects, and diabetes (sugar).</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M387. `question / Id10367 / guidance_hint`
- **Item:** `question / Id10367 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The duration of the pregnancy at the time of delivery is an important factor that could help in determining the cause of death of the neonate. Delivery at less than 8 months pregnancy is associated with smaller size babies, which carry the risks from breathing problems, birth injuries, and hypothermia (cold to touch). Record the duration carefully, asking the respondent to count the completed months from the date of last menstrual period till the date of delivery. If the respondent gives an answer in half-months (e.g. 6.5 months) or months and weeks (e.g. 6 months and 2 weeks), round down (e.g. enter “6”) to enter the completed months. A valid response is between 0–11. If the response is more than 11 months, confirm the response and enter “11”. If the respondent can’t recall exactly the duration, prompt and record according to what is medically relevant to capture: if the pregnancy lasted for less than 8 months - interviewer to enter 7 months; if the pregnancy lasted for 8 or 9 months – interviewer to enter 9 months; or if the pregnancy lasted for more than 9 months – interviewer to enter 10 months. For don’t know, enter “99”. For refused, enter “88”.</span>`
- **Previous Text:** `<span style="color:blue">ప్రసవం సమయంలో గర్భధారణ కాలం ఎంత అనేది నవజాత శిశువు మరణ కారణం తెలుసుకోవడంలో సహాయపడే ఒక ముఖ్యమైన అంశం. 8 నెలల కంటే తక్కువ గర్భధారణతో ప్రసవం జరగడం వల్ల తక్కువ పరిమాణంలో ఉండే పిల్లలు పుడతారు, దీనివల్ల శ్వాస సమస్యలు, పుట్టుక నాటి గాయాలు మరియు హైపోథర్మియా (శరీరం చల్లబడటం) వంటి ప్రమాదాలు ఉంటాయి. చివరి ఋతుస్రావం జరిగిన తేదీ నుండి ప్రసవం జరిగిన తేదీ వరకు పూర్తయిన నెలలను లెక్కించమని సమాధానమిచ్చే వ్యక్తిని అడుగుతూ, వ్యవధిని జాగ్రత్తగా నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి సగం నెలల్లో (ఉదా. 6.5 నెలలు) లేదా నెలలు మరియు వారాల్లో (ఉదా. 6 నెలల 2 వారాలు) సమాధానం చెబితే, పూర్తయిన నెలలను నమోదు చేయడానికి తక్కువ సంఖ్యకు మార్చి (ఉదా. “6” అని నమోదు చేయండి). సరైన సమాధానం 0–11 మధ్య ఉంటుంది. సమాధానం 11 నెలల కంటే ఎక్కువ ఉంటే, దాన్ని నిర్ధారించుకుని “11” అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ఖచ్చితమైన వ్యవధిని గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా అనువైన దానికి అనుగుణంగా అడిగి నమోదు చేయండి: గర్భధారణ 8 నెలల కంటే తక్కువగా ఉంటే - ఇంటర్వ్యూయర్ 7 నెలలు అని నమోదు చేయాలి; గర్భధారణ 8 లేదా 9 నెలలు ఉంటే - ఇంటర్వ్యూయర్ 9 నెలలు అని నమోదు చేయాలి; లేదా గర్భధారణ 9 నెలల కంటే ఎక్కువగా ఉంటే - ఇంటర్వ్యూయర్ 10 నెలలు అని నమోదు చేయాలి. తెలియకపోతే “99” అని నమోదు చేయండి. తిరస్కరిస్తే “88” అని నమోదు చేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Duration of pregnancy at delivery is an important factor helping determine the cause of neonatal death. Delivery at less than 8 months of pregnancy results in smaller babies being born, carrying risks such as breathing problems, birth injuries, and hypothermia (cooling of the body). Carefully record the duration by asking the respondent to count completed months from the date of the last menstrual period to the date delivery occurred. If the respondent answers in half months (e.g. 6.5 months) or months and weeks (e.g. 6 months 2 weeks), round down to record completed months (e.g. enter “6”). A valid answer is between 0–11. If the answer is more than 11 months, confirm it and enter “11”. If the respondent cannot recall the exact duration, probe and record in a medically appropriate manner: if pregnancy was less than 8 months - interviewer should enter 7 months; if pregnancy was 8 or 9 months - interviewer should enter 9 months; or if pregnancy was more than 9 months - interviewer should enter 10 months. If unknown enter “99”. If refused enter “88”.</span>`
- **Corrected Text:** `<span style="color:blue">ప్రసవం సమయంలో గర్భధారణ కాలం ఎంత అనేది నవజాత శిశువు మరణ కారణం తెలుసుకోవడంలో సహాయపడే ఒక ముఖ్యమైన అంశం. 8 నెలల కంటే తక్కువ గర్భధారణతో ప్రసవం జరగడం వల్ల తక్కువ పరిమాణంలో ఉండే పిల్లలు పుడతారు, దీనివల్ల శ్వాస సమస్యలు, పుట్టుక నాటి గాయాలు మరియు హైపోథర్మియా (శరీరం చల్లబడటం) వంటి ప్రమాదాలు ఉంటాయి. చివరి ఋతుస్రావం జరిగిన తేదీ నుండి ప్రసవం జరిగిన తేదీ వరకు పూర్తయిన నెలలను లెక్కించమని సమాధానమిచ్చే వ్యక్తిని అడుగుతూ, వ్యవధిని జాగ్రత్తగా నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి సగం నెలల్లో (ఉదా. 6.5 నెలలు) లేదా నెలలు మరియు వారాల్లో (ఉదా. 6 నెలల 2 వారాలు) సమాధానం చెబితే, పూర్తయిన నెలలను నమోదు చేయడానికి తక్కువ సంఖ్యకు మార్చి (ఉదా. “6” అని నమోదు చేయండి). సరైన సమాధానం 0–11 మధ్య ఉంటుంది. సమాధానం 11 నెలల కంటే ఎక్కువ ఉంటే, దాన్ని నిర్ధారించుకుని “11” అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ఖచ్చితమైన వ్యవధిని గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా అనువైన దానికి అనుగుణంగా అడిగి నమోదు చేయండి: గర్భధారణ 8 నెలల కంటే తక్కువగా ఉంటే - ఇంటర్వ్యూయర్ 7 నెలలు అని నమోదు చేయాలి; గర్భధారణ 8 లేదా 9 నెలలు ఉంటే - ఇంటర్వ్యూయర్ 9 నెలలు అని నమోదు చేయాలి; లేదా గర్భధారణ 9 నెలల కంటే ఎక్కువగా ఉంటే - ఇంటర్వ్యూయర్ 10 నెలలు అని నమోదు చేయాలి. తెలియకపోతే “99” అని నమోదు చేయండి. సమాధానం చెప్పడానికి నిరాకరిస్తే “88” అని నమోదు చేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">The duration of pregnancy at the time of delivery is an important factor that helps determine a newborn infant's cause of death. Delivery occurring at less than 8 months of pregnancy results in smaller-sized babies being born, which carries risks such as breathing problems, birth injuries, and hypothermia (body becoming cold). Carefully record the duration by asking the respondent to count completed months from the date of the last menstrual period to the date of delivery. If the respondent answers in half-months (e.g., 6.5 months) or months and weeks (e.g., 6 months 2 weeks), round down to record completed months (e.g., enter “6”). A valid answer is between 0–11. If the answer is more than 11 months, confirm it and enter “11”. If the respondent cannot recall the exact duration, probe and record according to what is medically appropriate: if pregnancy was less than 8 months - the interviewer should enter 7 months; if pregnancy was 8 or 9 months - the interviewer should enter 9 months; or if pregnancy was more than 9 months - the interviewer should enter 10 months. If unknown, enter “99”. If they refuse to answer, enter “88”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: uses rejected `'తిరస్కరించు'` instead of glossary `'నిరాకరించు'`.

### M388. `question / Id10370 / guidance_hint`
- **Item:** `question / Id10370 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">An abnormal shape of limb due to physical deformity, or any external physical abnormality can cause difficult labour, and can also be associated with other congenital malformations of internal organs which could be the cause of death. If the answer is "NO", skip to Id10382. If "YES/DK/Ref" proceed with the next questions.</span>`
- **Previous Text:** `<span style="color:blue">శారీరక లోపం వల్ల కాళ్లు లేదా చేతులు అసాధారణ ఆకారంలో ఉండటం, లేదా ఏదైనా బాహ్య శారీరక అసాధారణత వల్ల పురిటి నొప్పులు కష్టతరం కావచ్చు, అలాగే అంతర్గత అవయవాలలో ఇతర పుట్టుకతో వచ్చే లోపాలతో కూడా సంబంధం కలిగి ఉండవచ్చు, ఇది మరణ కారణం కావచ్చు. సమాధానం "కాదు" అయితే, Id10382 కి వెళ్లండి. సమాధానం "అవును/తెలియదు/తిరస్కరించారు" అయితే తర్వాతి ప్రశ్నలతో కొనసాగించండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Abnormal shape of legs or arms due to physical defect, or any external physical abnormality can make labour difficult, and may also be associated with other congenital defects in internal organs, which could be a cause of death. If the answer is "No", go to Id10382. If the answer is "Yes/Don't know/Refused", continue with the next questions.</span>`
- **Corrected Text:** `<span style="color:blue">శారీరక లోపం వల్ల కాళ్లు లేదా చేతులు అసాధారణ ఆకారంలో ఉండటం, లేదా ఏదైనా బాహ్య శారీరక అసాధారణత వల్ల పురిటి నొప్పులు కష్టతరం కావచ్చు, అలాగే అంతర్గత అవయవాలలో ఇతర పుట్టుకతో వచ్చే లోపాలతో కూడా సంబంధం కలిగి ఉండవచ్చు, ఇది మరణ కారణం కావచ్చు. సమాధానం "లేదు" అయితే, Id10382 కి వెళ్లండి. సమాధానం "అవును/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే తర్వాతి ప్రశ్నలతో కొనసాగించండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Legs or arms having an abnormal shape due to a physical defect, or any external physical abnormality, can make labor difficult and may also be associated with other congenital defects in internal organs, which could be a cause of death. If the answer is "No", go to Id10382. If the answer is "Yes/Don't know/Refused to answer", continue with the next questions.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses rejected `'తిరస్కరించు'` instead of glossary `'నిరాకరించు'`.

### M389. `question / Id10382 / guidance_hint`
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
<span style="color:blue">పురిటి నొప్పుల సమయం నవజాత శిశువు మరియు తల్లి ఆరోగ్యంపై ముఖ్యమైన ప్రభావాన్ని చూపుతుంది. నొప్పులు ప్రారంభమైనప్పటి నుండి మావి బయటకు వచ్చే వరకు పట్టిన మొత్తం సమయాన్ని గంటల్లో అడిగి నమోదు చేయండి. ఈ సమాధానం ఖచ్చితమైన కొలత కంటే ఎక్కువగా సుమారుగా ఉంటుందని ఆశించబడుతుంది. 1 గంట కంటే తక్కువైతే "0" గంటలు అని నమోదు చేయండి. సరైన సమాధానం 0 నుండి 99 మధ్య ఉంటుంది. సమాధానం 98 గంటల కంటే ఎక్కువ ఉంటే, సమాధానాన్ని నిర్ధారించుకుని "98" అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ఖచ్చితమైన సమయాన్ని గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా నమోదు చేయడానికి తగినట్లుగా ఇలా అడిగి నమోదు చేయండి: పురిటి నొప్పులు మరియు ప్రసవం ఇన్ని గంటల పాటు కొనసాగితే:</span>
<span style="color:blue">● 24 గంటల కంటే తక్కువ - ఇంటర్వ్యూయర్ 23 గంటలు అని నమోదు చేయాలి;</span>
<span style="color:blue">● 24 గంటల కంటే ఎక్కువ – ఇంటర్వ్యూయర్ 25 గంటలు అని నమోదు చేయాలి.</span>
<span style="color:blue">తెలియకపోతే, “99” అని నమోదు చేయండి. నిరాకరిస్తే, “88” అని నమోదు చేయండి. చెప్పిన సమయం 88 గంటలు అయితే, సమాధానం తిరస్కరించినట్లుగా స్వయంచాలకంగా కోడ్ కాకుండా ఉండటానికి "87" అని నమోదు చేయండి. </span>
~~~
- **Blind Back-Translation (Before):**
~~~text
<span style="color:blue">Duration of labour pains has an important impact on the health of the neonate and mother. Ask and record in hours the total time taken from when pains started until the placenta came out. This answer is expected to be an approximation rather than an exact measurement. If less than 1 hour enter "0" hours. A valid answer is between 0 and 99. If the answer is more than 98 hours, confirm the answer and enter "98". If the respondent cannot recall the exact duration, probe and record appropriately for medical recording as follows: if labour pains and delivery lasted this many hours:</span>
<span style="color:blue">● Less than 24 hours - interviewer should enter 23 hours;</span>
<span style="color:blue">● More than 24 hours – interviewer should enter 25 hours.</span>
<span style="color:blue">If unknown, enter “99”. If refused, enter “88”. If the stated duration is 88 hours, enter "87" so that the answer is not automatically coded as refused. </span>
~~~
- **Corrected Text:**
~~~text
<span style="color:blue">పురిటి నొప్పుల సమయం నవజాత శిశువు మరియు తల్లి ఆరోగ్యంపై ముఖ్యమైన ప్రభావాన్ని చూపుతుంది. నొప్పులు ప్రారంభమైనప్పటి నుండి మావి బయటకు వచ్చే వరకు పట్టిన మొత్తం సమయాన్ని గంటల్లో అడిగి నమోదు చేయండి. ఈ సమాధానం ఖచ్చితమైన కొలత కంటే ఎక్కువగా సుమారుగా ఉంటుందని ఆశించబడుతుంది. 1 గంట కంటే తక్కువైతే "0" గంటలు అని నమోదు చేయండి. సరైన సమాధానం 0 నుండి 99 మధ్య ఉంటుంది. సమాధానం 98 గంటల కంటే ఎక్కువ ఉంటే, సమాధానాన్ని నిర్ధారించుకుని "98" అని నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి ఖచ్చితమైన సమయాన్ని గుర్తుచేసుకోలేకపోతే, వైద్యపరంగా నమోదు చేయడానికి తగినట్లుగా ఇలా అడిగి నమోదు చేయండి: పురిటి నొప్పులు మరియు ప్రసవం ఇన్ని గంటల పాటు కొనసాగితే:</span>
<span style="color:blue">● 24 గంటల కంటే తక్కువ - ఇంటర్వ్యూయర్ 23 గంటలు అని నమోదు చేయాలి;</span>
<span style="color:blue">● కనీసం 24 గంటలు (24 గంటలు లేదా అంతకంటే ఎక్కువ) – ఇంటర్వ్యూయర్ 25 గంటలు అని నమోదు చేయాలి.</span>
<span style="color:blue">తెలియకపోతే, “99” అని నమోదు చేయండి. నిరాకరిస్తే, “88” అని నమోదు చేయండి. చెప్పిన సమయం 88 గంటలు అయితే, సమాధానం నిరాకరించినట్లుగా స్వయంచాలకంగా కోడ్ కాకుండా ఉండటానికి "87" అని నమోదు చేయండి. </span>
~~~
- **Verified Back-Translation (After):**
~~~text
<span style="color:blue">The duration of labor pains has an important impact on the health of the newborn infant and the mother. Ask and record in hours the total time taken from the start of pains until the placenta came out. This answer is expected to be more of an approximation than an exact measurement. If less than 1 hour, enter "0" hours. A valid answer is between 0 and 99. If the answer is more than 98 hours, confirm the answer and enter "98". If the respondent cannot recall the exact duration, ask and record as appropriate for medical recording: if labor pains and delivery lasted for:</span>
<span style="color:blue">● Less than 24 hours - the interviewer should enter 23 hours;</span>
<span style="color:blue">● At least 24 hours (24 hours or more) – the interviewer should enter 25 hours.</span>
<span style="color:blue">If unknown, enter “99”. If refused, enter “88”. If the stated duration is 88 hours, enter "87" so that the answer is not automatically coded as refused. </span>
~~~
- **Clinical / Verbal Autopsy Rationale:** Labour duration boundary gap: contrasts `'24 గంటల కంటే తక్కువ'` (<24h) vs `'24 గంటల కంటే ఎక్కువ'` (>24h), leaving exact 24 hours orphaned; align upper branch to `'కనీసం 24 గంటలు'` (>=24h). Option-quote / skip-clause / refuse-term mismatch: uses rejected `'తిరస్కరించు'` instead of glossary `'నిరాకరించు'`.

### M390. `question / Id10387 / guidance_hint`
- **Item:** `question / Id10387 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Most deliveries occur with the head of the baby being delivered first, from the birth canal. Such a delivery, if it occurs without the assistance of any instruments, is termed a normal delivery. Any use of instruments, presentation other than head first, or delivery from an abdominal operation, is not a normal delivery, and is associated with a different pattern of risks for the death of the neonate. Clarify the meaning of normal vaginal delivery (taking care to specify head first”) to the respondent, before recording the response. If the response is "YES", skip to Id10391. If the response is "NO/DK/Ref", proceed with the next question.</span>`
- **Previous Text:** `<span style="color:blue">చాలా ప్రసవాలలో బిడ్డ తల ముందుగా పురిటి కాలువ నుండి బయటకు వస్తుంది. ఎటువంటి పరికరాల సహాయం లేకుండా జరిగే అటువంటి ప్రసవాన్ని సాధారణ ప్రసవం అంటారు. పరికరాలు ఉపయోగించడం, తల కాకుండా వేరే భాగం ముందుగా రావడం లేదా పొట్టపై ఆపరేషన్ ద్వారా జరిగే ప్రసవం సాధారణ ప్రసవం కాదు, మరియు ఇది నవజాత శిశువు మరణం ముప్పుతో సంబంధం కలిగి ఉంటుంది. సమాధానాన్ని నమోదు చేసే ముందు, సాధారణ యోని ప్రసవం అంటే ఏమిటో ("తల ముందుగా రావడం" అని స్పష్టంగా చెబుతూ) సమాధానమిచ్చే వ్యక్తికి వివరించండి. సమాధానం "అవును" అయితే, Id10391కి వెళ్ళండి. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, తర్వాతి ప్రశ్నకు వెళ్ళండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In most deliveries the baby's head comes out first from the birth canal. Such a delivery occurring without the help of any instruments is called a normal delivery. Delivery performed using instruments, with a part other than the head coming first, or via an operation on the abdomen is not a normal delivery, and is associated with a risk of neonatal death. Before recording the answer, explain to the respondent what a normal vaginal delivery means (stating clearly "head coming first"). If the answer is "Yes", go to Id10391. If the answer is "No/Don't know/Refused to say", go to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">చాలా ప్రసవాలలో బిడ్డ తల ముందుగా పురిటి కాలువ నుండి బయటకు వస్తుంది. ఎటువంటి పరికరాల సహాయం లేకుండా జరిగే అటువంటి ప్రసవాన్ని సాధారణ ప్రసవం అంటారు. పరికరాలు ఉపయోగించడం, తల కాకుండా వేరే భాగం ముందుగా రావడం లేదా పొట్టపై ఆపరేషన్ ద్వారా జరిగే ప్రసవం సాధారణ ప్రసవం కాదు, మరియు ఇది నవజాత శిశువు మరణం ముప్పుతో సంబంధం కలిగి ఉంటుంది. సమాధానాన్ని నమోదు చేసే ముందు, సాధారణ యోని ప్రసవం అంటే ఏమిటో ("తల ముందుగా రావడం" అని స్పష్టంగా చెబుతూ) సమాధానమిచ్చే వ్యక్తికి వివరించండి. సమాధానం "అవును" అయితే, Id10391 కి వెళ్ళండి. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, తర్వాతి ప్రశ్నకు వెళ్ళండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In most deliveries, the baby's head comes out of the birth canal first. Such a delivery occurring without the assistance of any instruments is called a normal delivery. Using instruments, a part other than the head coming out first, or a delivery occurring via an operation on the abdomen is not a normal delivery, and it is associated with a risk of newborn death. Before recording the answer, explain to the respondent what a normal vaginal delivery means (explicitly stating "head coming out first"). If the answer is "Yes", go to Id10391. If the answer is "No/Don't know/Refused to answer", go to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `Id10391` inside Telugu-script string; localize/transliterate into Telugu script.

### M391. `question / Id10388 / guidance_hint`
- **Item:** `question / Id10388 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Often, a local term is applied for the use of instruments to assist the delivery. Enquire using this term, and mark the response accordingly. Mark the response accordingly, and if "YES", then skip to Id10391. If "NO/DK/Ref", proceed with the next question.</span>`
- **Previous Text:** `<span style="color:blue">తరచుగా, ప్రసవానికి సహాయపడే పరికరాల వాడకానికి స్థానిక పదాన్ని ఉపయోగిస్తారు. ఆ పదాన్ని ఉపయోగించి అడగండి మరియు సమాధానాన్ని తదనుగుణంగా నమోదు చేయండి. సమాధానాన్ని నమోదు చేయండి, ఒకవేళ "అవును" అయితే, Id10391కి వెళ్ళండి. "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, తర్వాతి ప్రశ్నకు వెళ్ళండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Often, a local term is used for the use of instruments assisting delivery. Ask using that term and record the answer accordingly. Record the answer; if "Yes", go to Id10391. If "No/Don't know/Refused to say", go to the next question.</span>`
- **Corrected Text:** `<span style="color:blue">తరచుగా, ప్రసవానికి సహాయపడే పరికరాల వాడకానికి స్థానిక పదాన్ని ఉపయోగిస్తారు. ఆ పదాన్ని ఉపయోగించి అడగండి మరియు సమాధానాన్ని తదనుగుణంగా నమోదు చేయండి. సమాధానాన్ని నమోదు చేయండి, ఒకవేళ "అవును" అయితే, Id10391 కి వెళ్ళండి. "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, తర్వాతి ప్రశ్నకు వెళ్ళండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Often, a local term is used for the use of instruments that assist delivery. Ask using that term and record the answer accordingly. Record the answer; if "Yes", go to Id10391. If "No/Don't know/Refused to answer", go to the next question.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. Retains raw English/Latin token(s) `Id10391` inside Telugu-script string; localize/transliterate into Telugu script.

### M392. `question / Id10391 / guidance_hint`
- **Item:** `question / Id10391 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Pregnant women are given vaccine injections to prevent the occurrence of a serious infection to newborn infants. Vaccination during previous pregnancies can also provide some degree of protection, hence this question asks for any such vaccinations after reaching adulthood. If the response is "NO/DK/Ref", then skip to Id10395.</span>`
- **Previous Text:** `<span style="color:blue">నవజాత శిశువులకు తీవ్రమైన ఇన్ఫెక్షన్ రాకుండా నిరోధించడానికి గర్భిణులకు టీకా ఇంజెక్షన్లు ఇస్తారు. మునుపటి గర్భధారణల సమయంలో వేసుకున్న టీకాలు కూడా కొంతవరకు రక్షణను ఇస్తాయి, అందుకే ఈ ప్రశ్న యుక్తవయస్సు వచ్చిన తర్వాత వేసుకున్న అటువంటి టీకాల గురించి అడుగుతుంది. సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10395 కు వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Vaccine injections are given to pregnant women to prevent severe infection in neonates. Vaccines taken during previous pregnancies also confer some protection, which is why this question asks about such vaccines taken since reaching adulthood. If the answer is "No/Don't know/Refused to say", go to Id10395.</span>`
- **Corrected Text:** `<span style="color:blue">నవజాత శిశువులకు తీవ్రమైన ఇన్ఫెక్షన్ రాకుండా నిరోధించడానికి గర్భిణులకు టీకా ఇంజెక్షన్లు ఇస్తారు. మునుపటి గర్భధారణల సమయంలో వేసుకున్న టీకాలు కూడా కొంతవరకు రక్షణను ఇస్తాయి, అందుకే ఈ ప్రశ్న యుక్తవయస్సు వచ్చిన తర్వాత వేసుకున్న అటువంటి టీకాల గురించి అడుగుతుంది. సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10395 కు వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Vaccine injections are given to pregnant women to prevent newborn infants from getting severe infection. Vaccines taken during previous pregnancies also provide some protection, which is why this question asks about such vaccines taken after reaching adulthood. If the answer is "No/Don't know/Refused to answer", go to Id10395.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M393. `question / Id10413 / guidance_hint`
- **Item:** `question / Id10413 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">The term “smoke” is used in this question to specifically capture kinds of tobacco that are smoked. Smoking tobacco is related to lung cancer, oral cancer, and chronic asthma, among others. This question does not aim to capture use or consumption of chewing tobacco. The series inquires about smoking tobacco about any period during life (i.e. not only the current status before death). If the response is "NO/DK/Ref", skip to Id10414.</span>`
- **Previous Text:** `<span style="color:blue">ఈ ప్రశ్నలో "పొగతాగడం" అనే పదం ప్రత్యేకంగా పొగతాగే రకాల పొగాకును గుర్తించడానికి ఉపయోగించబడింది. పొగాకు తాగడం ఊపిరితిత్తుల క్యాన్సర్, నోటి క్యాన్సర్ మరియు దీర్ఘకాలిక ఆస్తమా వంటి అనేక వ్యాధులతో సంబంధం కలిగి ఉంటుంది. ఈ ప్రశ్న నమిలే పొగాకు వాడకాన్ని లేదా తీసుకోవడాన్ని తెలుసుకోవడానికి ఉద్దేశించినది కాదు. ఈ ప్రశ్నల శ్రేణి జీవితంలో ఎప్పుడైనా పొగాకు తాగడం గురించి అడుగుతుంది (అంటే మరణానికి ముందు ప్రస్తుత స్థితి మాత్రమే కాదు). ఒకవేళ సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10414 కు వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">In this question the word "smoking" is used specifically to identify smoked forms of tobacco. Smoking tobacco is associated with many diseases such as lung cancer, oral cancer, and chronic asthma. This question is not intended to capture the use or intake of chewing tobacco. This series of questions asks about smoking tobacco at any time in life (meaning not solely current status prior to death). If the answer is "No/Don't know/Refused to say", go to Id10414.</span>`
- **Corrected Text:** `<span style="color:blue">ఈ ప్రశ్నలో "పొగతాగడం" అనే పదం ప్రత్యేకంగా పొగతాగే రకాల పొగాకును గుర్తించడానికి ఉపయోగించబడింది. పొగాకు తాగడం ఊపిరితిత్తుల క్యాన్సర్, నోటి క్యాన్సర్ మరియు దీర్ఘకాలిక ఆస్తమా వంటి అనేక వ్యాధులతో సంబంధం కలిగి ఉంటుంది. ఈ ప్రశ్న నమిలే పొగాకు వాడకాన్ని లేదా తీసుకోవడాన్ని తెలుసుకోవడానికి ఉద్దేశించినది కాదు. ఈ ప్రశ్నల శ్రేణి జీవితంలో ఎప్పుడైనా పొగాకు తాగడం గురించి అడుగుతుంది (అంటే మరణానికి ముందు ప్రస్తుత స్థితి మాత్రమే కాదు). ఒకవేళ సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10414 కు వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">In this question, the term "smoking" is used specifically to identify smoked forms of tobacco. Smoking tobacco is associated with many diseases such as lung cancer, oral cancer, and chronic asthma. This question is not intended to find out about the use or consumption of chewing tobacco. This series of questions asks about smoking tobacco at any time in life (i.e., not just current status before death). If the answer is "No/Don't know/Refused to answer", go to Id10414.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M394. `question / Id10414 / guidance_hint`
- **Item:** `question / Id10414 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">The question aims to capture consumption of smokeless tobacco products in the form of chewing and/or sniffing. If the response is "NO/DK/Ref", skip to Id10418.</span>`
- **Previous Text:** `<span style="color:blue">ఈ ప్రశ్న నమలడం మరియు/లేదా పీల్చడం (ముక్కుపొడి) రూపంలో పొగలేని పొగాకు ఉత్పత్తుల వాడకాన్ని తెలుసుకోవడానికి ఉద్దేశించినది. ఒకవేళ సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10418 కు వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question is intended to find out the use of smokeless tobacco products in the form of chewing and/or sniffing/inhaling (snuff). If the answer is "No/Don't know/Refused to say", go to Id10418.</span>`
- **Corrected Text:** `<span style="color:blue">ఈ ప్రశ్న నమలడం మరియు/లేదా పీల్చడం (ముక్కుపొడి) రూపంలో పొగలేని పొగాకు ఉత్పత్తుల వాడకాన్ని తెలుసుకోవడానికి ఉద్దేశించినది. ఒకవేళ సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10418 కు వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question is intended to find out about the use of smokeless tobacco products in the form of chewing and/or sniffing (snuff/nasal powder). If the answer is "No/Don't know/Refused to answer", go to Id10418.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M395. `question / Id10418 / guidance_hint`
- **Item:** `question / Id10418 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">This question refers to formal health treatment, and not traditional medicines, home remedies or non-professional treatment. If the response to this question is “NO”, then you will skip to Id10435. NOTE: These questions should be answered according to whether the patient received the treatment OR needed the treatment, as recommended by a health professional. </span>`
- **Previous Text:** `<span style="color:blue">ఈ ప్రశ్న ఆసుపత్రి/డాక్టరు అందించే అధికారిక ఆరోగ్య చికిత్సను సూచిస్తుంది, నాటు మందులు, ఇంటి వైద్యం లేదా వైద్యులు కాని వారు ఇచ్చే చికిత్సను కాదు. ఈ ప్రశ్నకు సమాధానం “లేదు” అయితే, మీరు Id10435కి వెళ్తారు. గమనిక: ఆరోగ్య నిపుణుల సలహా ప్రకారం రోగి ఆ చికిత్స పొందారా లేదా ఆ చికిత్స అవసరం పడిందా అనే దాన్ని బట్టి ఈ ప్రశ్నలకు సమాధానం ఇవ్వాలి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">This question refers to formal health treatment provided by a hospital/doctor, not traditional/folk medicines, home remedies, or treatment given by non-doctors. If the answer to this question is “No”, you go to Id10435. Note: These questions must be answered based on whether the patient received that treatment or required that treatment as advised by health professionals.</span>`
- **Corrected Text:** `<span style="color:blue">ఈ ప్రశ్న ఆసుపత్రి/డాక్టరు అందించే అధికారిక ఆరోగ్య చికిత్సను సూచిస్తుంది, నాటు మందులు, ఇంటి వైద్యం లేదా వైద్యులు కాని వారు ఇచ్చే చికిత్సను కాదు. ఈ ప్రశ్నకు సమాధానం “లేదు” అయితే, మీరు Id10435 కి వెళ్తారు. గమనిక: ఆరోగ్య నిపుణుల సలహా ప్రకారం రోగి ఆ చికిత్స పొందారా లేదా ఆ చికిత్స అవసరం పడిందా అనే దాన్ని బట్టి ఈ ప్రశ్నలకు సమాధానం ఇవ్వాలి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">This question refers to formal medical treatment provided by a hospital/doctor, not folk/traditional medicines, home remedies, or treatment given by non-doctors. If the answer to this question is “No”, you will go to Id10435. Note: These questions should be answered based on whether the patient received that treatment or needed that treatment according to the advice of health professionals.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `Id10435` inside Telugu-script string; localize/transliterate into Telugu script.

### M396. `question / Id10419 / guidance_hint`
- **Item:** `question / Id10419 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Oral rehydration salts are supplied as a packet of powder which is to be dissolved in water and given to individuals suffering from diarrhoea, particularly children. This is an effective remedy which is known to prevent death. This question only refers to packets supplied by health professionals, and not home-made solutions. This question is directed to assess the availability and access to health services.</span>`
- **Previous Text:** `<span style="color:blue">ఓరల్ రీహైడ్రేషన్ సాల్ట్స్ (ORS) అనేది నీటిలో కలిపి విరేచనాలతో బాధపడేవారికి, ముఖ్యంగా పిల్లలకు ఇచ్చే పొడి ప్యాకెట్. ఇది మరణాన్ని నివారించడంలో ప్రభావవంతమైన ఔషధం. ఈ ప్రశ్న ఆరోగ్య కార్యకర్తలు లేదా వైద్య నిపుణులు అందించిన ప్యాకెట్లను మాత్రమే సూచిస్తుంది, ఇంట్లో తయారుచేసిన ద్రావణాలను కాదు. ఆరోగ్య సేవల లభ్యత మరియు వాటిని పొందే అవకాశాన్ని అంచనా వేయడానికి ఈ ప్రశ్న ఉద్దేశించబడింది.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Oral Rehydration Salts (ORS) is a powder packet mixed in water and given to people suffering from diarrhoea, especially children. It is an effective medicine in preventing death. This question refers solely to packets provided by health workers or medical professionals, not solutions prepared at home. This question is intended to assess the availability of and access to health services.</span>`
- **Corrected Text:** `<span style="color:blue">ఓఆర్ఎస్ (ఉప్పు-చక్కెర ద్రావణం - ఓరల్ రీహైడ్రేషన్ సాల్ట్స్) అనేది నీటిలో కలిపి విరేచనాలతో బాధపడేవారికి, ముఖ్యంగా పిల్లలకు ఇచ్చే పొడి ప్యాకెట్. ఇది మరణాన్ని నివారించడంలో ప్రభావవంతమైన ఔషధం. ఈ ప్రశ్న ఆరోగ్య కార్యకర్తలు లేదా వైద్య నిపుణులు అందించిన ప్యాకెట్లను మాత్రమే సూచిస్తుంది, ఇంట్లో తయారుచేసిన ద్రావణాలను కాదు. ఆరోగ్య సేవల లభ్యత మరియు వాటిని పొందే అవకాశాన్ని అంచనా వేయడానికి ఈ ప్రశ్న ఉద్దేశించబడింది.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">ORS (salt-sugar solution - Oral Rehydration Salts) is a powder packet mixed in water and given to those suffering from diarrhea, especially children. It is an effective medicine in preventing death. This question refers only to packets provided by health workers or medical professionals, not solutions prepared at home. This question is intended to assess the availability of health services and access to them.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `ORS` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Parenthetical Latin '(ORS)' retained without native-script 'ఓఆర్ఎస్' or salt-sugar gloss in guidance_hint.) [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M397. `question / Id10424 / guidance_hint`
- **Item:** `question / Id10424 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">ART drug therapy is given to patients with HIV. This therapy consists of pills for adults and often liquid suspensions (syrups) for children that are taken usually on a daily and a long term basis. This question may or may not be relevant, given the epidemiological profile of the country or region of the country where this questionnaire is being administered. Also, the patient’s relatives may not know these details. Explain the question carefully, and record the response accordingly.</span>`
- **Previous Text:** `<span style="color:blue">హెచ్ఐవి (HIV) ఉన్న రోగులకు ART మందుల చికిత్స ఇస్తారు. ఈ చికిత్సలో పెద్దలకు మాత్రలు మరియు పిల్లలకు సాధారణంగా సిరప్‌లు (ద్రవ రూప మందులు) ఉంటాయి, వీటిని సాధారణంగా రోజూ మరియు దీర్ఘకాలికంగా తీసుకుంటారు. ఈ ప్రశ్నావళిని నిర్వహిస్తున్న దేశం లేదా ప్రాంతం యొక్క వ్యాధి స్థితిని బట్టి ఈ ప్రశ్న సంబంధితమైనది కావచ్చు లేదా కాకపోవచ్చు. అలాగే, రోగి బంధువులకు ఈ వివరాలు తెలియకపోవచ్చు. ప్రశ్నను జాగ్రత్తగా వివరించి, దానికి తగినట్లుగా సమాధానాన్ని నమోదు చేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">ART medicine treatment is given to patients with HIV (HIV). This treatment consists of tablets for adults and usually syrups (liquid medicines) for children, usually taken daily and long-term. Depending on the disease profile of the country or region conducting this questionnaire, this question may or may not be relevant. Likewise, the patient's relatives might not know these details. Explain the question carefully and record the answer accordingly.</span>`
- **Corrected Text:** `<span style="color:blue">హెచ్‌ఐవి ఉన్న రోగులకు హెచ్‌ఐవి చికిత్స మందులు (ఏఆర్టీ) ఇస్తారు. ఈ చికిత్సలో పెద్దలకు మాత్రలు మరియు పిల్లలకు సాధారణంగా సిరప్‌లు (ద్రవ రూప మందులు) ఉంటాయి, వీటిని సాధారణంగా రోజూ మరియు దీర్ఘకాలికంగా తీసుకుంటారు. ఈ ప్రశ్నావళిని నిర్వహిస్తున్న దేశం లేదా ప్రాంతం యొక్క వ్యాధి స్థితిని బట్టి ఈ ప్రశ్న సంబంధితమైనది కావచ్చు లేదా కాకపోవచ్చు. అలాగే, రోగి బంధువులకు ఈ వివరాలు తెలియకపోవచ్చు. ప్రశ్నను జాగ్రత్తగా వివరించి, దానికి తగినట్లుగా సమాధానాన్ని నమోదు చేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">HIV treatment medicines (ART) are given to patients with HIV. This treatment consists of tablets for adults and usually syrups (liquid medicines) for children, which are usually taken daily and long-term. Depending on the disease profile/status of the country or region where this questionnaire is being administered, this question may or may not be relevant. Also, the patient's relatives may not know these details. Explain the question carefully and record the answer accordingly.</span>`
- **Clinical / Verbal Autopsy Rationale:** Retains raw English/Latin token(s) `HIV, ART` inside Telugu-script string; localize/transliterate into Telugu script. (BT note: Unexpanded Latin acronym 'ART' used in target ('ART మందుల చికిత్స').)

### M398. `question / Id10435 / guidance_hint`
- **Item:** `question / Id10435 / guidance_hint`
- **Source:** `machine`
- **Severity:** `CLINICAL_VA_CONTEXT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">If the response is "NO/DK/Ref", then skip to Id10446.</span>`
- **Previous Text:** `<span style="color:blue">సమాధానం "కాదు/తెలియదు/చెప్పడానికి నిరాకరించారు" అయితే, Id10446 కు వెళ్లండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If the answer is "No/Don't know/Refused to say", go to Id10446.</span>`
- **Corrected Text:** `<span style="color:blue">సమాధానం "లేదు/తెలియదు/సమాధానం చెప్పడానికి నిరాకరించారు" అయితే, Id10446 కు వెళ్లండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If the answer is "No/Don't know/Refused to answer", go to Id10446.</span>`
- **Clinical / Verbal Autopsy Rationale:** Option-quote / skip-clause / refuse-term mismatch: quotes `'"కాదు"'` instead of `YES_NO*/no` label `'"లేదు"'`; uses non-matching `'Refused'` variant (`నిరాకరణ`/`చెప్పడానికి నిరాకరించారు`/`నిరాకరించబడింది`) instead of exact `'సమాధానం చెప్పడానికి నిరాకరించారు'`.

### M399. `question / noteend / guidance_hint`
- **Item:** `question / noteend / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `Record any additional details about the interviewer here.`
- **Previous Text:** `ఇంటర్వ్యూయర్ గురించిన ఏవైనా అదనపు వివరాలను ఇక్కడ నమోదు చేయండి.`
- **Blind Back-Translation (Before):** `Enter any additional details about the interviewer here.`
- **Corrected Text:** `ఇంటర్వ్యూ గురించిన ఏవైనా అదనపు వివరాలను ఇక్కడ నమోదు చేయండి.`
- **Verified Back-Translation (After):** `Record here any additional details about the interview.`
- **Clinical / Verbal Autopsy Rationale:** Interviewer role inversion + missing `<span>` wrapper + Rule #33 drift vs `comment|guidance_hint`: `'ఇంటర్వ్యూయర్ గురించిన ... వివరాలు'` instructs recording details ABOUT the interviewer instead of BY the interviewer about the interview (`'ఇంటర్వ్యూ గురించిన అదనపు వివరాలు'`). (BT note: WARNING: Semantic error! 'ఇంటర్వ్యూయర్ గురించిన' means 'about the interviewer' (instead of 'about the interview' = 'ఇంటర్వ్యూ గురించిన'). Also no <span style="color:blue"> wrapper on noteend.)

### M400. `question / comment / guidance_hint`
- **Item:** `question / comment / guidance_hint`
- **Source:** `machine`
- **Severity:** `CRITICAL_SEMANTIC` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record any additional details about the interviewer here.</span>`
- **Previous Text:** `<span style="color:blue">ఇంటర్వ్యూయర్ గురించి ఏవైనా అదనపు వివరాలను ఇక్కడ నమోదు చేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter any additional details about the interviewer here.</span>`
- **Corrected Text:** `<span style="color:blue">ఇంటర్వ్యూ గురించిన ఏవైనా అదనపు వివరాలను ఇక్కడ నమోదు చేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record here any additional details about the interview.</span>`
- **Clinical / Verbal Autopsy Rationale:** Interviewer role inversion (copied WHO EN `'about the interviewer'`) + Rule #33 drift vs `noteend|guidance_hint`: `'ఇంటర్వ్యూయర్ గురించి ... వివరాలు'` instructs recording details ABOUT the interviewer instead of about the interview. (BT note: WARNING: Semantic error! 'ఇంటర్వ్యూయర్ గురించి' means 'about the interviewer' (instead of 'about the interview' = 'ఇంటర్వ్యూ గురించి').)

### M401. `question / Id10053 / guidance_hint`
- **Item:** `question / Id10053 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the reported ethnicity. Do not probe too much if the respondent is uncomfortable. Enter “-“, if this information is not available or if the respondent is not happy to report the ethnicity. </span>`
- **Previous Text:** `<span style="color:blue">తెలిపిన జాతి/తెగ వివరాలను నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి అసౌకర్యంగా భావిస్తే ఎక్కువగా ఆరా తీయవద్దు. ఈ సమాచారం అందుబాటులో లేకపోతే లేదా జాతి/తెగ వివరాలు చెప్పడానికి సమాధానమిచ్చే వ్యక్తి ఇష్టపడకపోతే “-“ అని నమోదు చేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record the stated caste/tribe/ethnicity details. Do not probe excessively if the respondent feels uncomfortable. If this information is unavailable or if the respondent prefers not to state caste/tribe/ethnicity details, enter “-“.</span>`
- **Corrected Text:** `<span style="color:blue">తెలిపిన జాతి/తెగ వివరాలను నమోదు చేయండి. సమాధానమిచ్చే వ్యక్తి అసౌకర్యంగా భావిస్తే ఎక్కువగా ఆరా తీయవద్దు. ఈ సమాచారం అందుబాటులో లేకపోతే లేదా జాతి/తెగ వివరాలు చెప్పడానికి సమాధానమిచ్చే వ్యక్తి ఇష్టపడకపోతే “-” అని నమోదు చేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the reported ethnicity/tribe details. Do not probe excessively if the respondent feels uncomfortable. If this information is not available or if the respondent does not wish to state ethnicity/tribe details, enter “-”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed opening curly quote pair '“-“' -> '“-”'.

### M402. `question / Id10054 / guidance_hint`
- **Item:** `question / Id10054 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the reported place of birth. Specify here village and district. A question on the facility and circumstances will be asked later. Enter a “-“ if this information is not available or unknown. </span>`
- **Previous Text:** `<span style="color:blue">తెలిపిన పుట్టిన స్థలాన్ని నమోదు చేయండి. ఇక్కడ గ్రామం మరియు జిల్లాను పేర్కొనండి. ఆరోగ్య కేంద్రం మరియు పరిస్థితుల గురించిన ప్రశ్న తర్వాత అడగబడుతుంది. ఈ సమాచారం అందుబాటులో లేకపోయినా లేదా తెలియకపోయినా “-“ అని నమోదు చేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record the stated place of birth. Specify the village and district here. The question about health facility and circumstances will be asked later. If this information is unavailable or unknown, enter “-“.</span>`
- **Corrected Text:** `<span style="color:blue">తెలిపిన పుట్టిన స్థలాన్ని నమోదు చేయండి. ఇక్కడ గ్రామం మరియు జిల్లాను పేర్కొనండి. ఆరోగ్య కేంద్రం మరియు పరిస్థితుల గురించిన ప్రశ్న తర్వాత అడగబడుతుంది. ఈ సమాచారం అందుబాటులో లేకపోయినా లేదా తెలియకపోయినా “-” అని నమోదు చేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the reported place of birth. Specify the village and district here. The question about health facility and circumstances/conditions will be asked later. Even if this information is unavailable or unknown, enter “-”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed opening curly quote pair '“-“' -> '“-”'.

### M403. `question / Id10070 / guidance_hint`
- **Item:** `question / Id10070 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the registration or certificate number. Note that respondents may have a “death notification” with a “notification” number or a “death certificate” with a “certificate”,  “registration”, “serial,” or other number type. The project office should ensure all interviewers are clear on what number is to be recorded. The project office may adapt this item to the local numbering customs. Enter “-“, if this information is not available. </span>`
- **Previous Text:** `<span style="color:blue">నమోదు లేదా సర్టిఫికేట్ నంబర్‌ను నమోదు చేయండి. సమాధానం ఇచ్చేవారి వద్ద “నోటిఫికేషన్” నంబర్‌తో కూడిన “మరణ నోటిఫికేషన్” లేదా “సర్టిఫికేట్”, “రిజిస్ట్రేషన్”, “సీరియల్” లేదా ఇతర రకాల నంబర్‌తో కూడిన “మరణ ధృవీకరణ పత్రం” ఉండవచ్చని గమనించండి. ఏ నంబర్‌ను నమోదు చేయాలో ఇంటర్వ్యూ చేసే వారందరికీ స్పష్టత ఉండేలా ప్రాజెక్ట్ కార్యాలయం చూసుకోవాలి. ప్రాజెక్ట్ కార్యాలయం స్థానిక సంఖ్యల పద్ధతులకు అనుగుణంగా దీనిని మార్చవచ్చు. ఈ సమాచారం అందుబాటులో లేకపోతే, “-“ అని నమోదు చేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the registration or certificate number. Note that respondents may have a “Death Notification” with a “notification” number, or a “Death Certificate” with a “certificate”, “registration”, “serial”, or other type of number. The project office must ensure all interviewers have clarity on which number to enter. The project office may adapt this to suit local numbering systems. If this information is not available, enter “-“.</span>`
- **Corrected Text:** `<span style="color:blue">నమోదు లేదా సర్టిఫికేట్ నంబర్‌ను నమోదు చేయండి. సమాధానం ఇచ్చేవారి వద్ద “నోటిఫికేషన్” నంబర్‌తో కూడిన “మరణ నోటిఫికేషన్” లేదా “సర్టిఫికేట్”, “రిజిస్ట్రేషన్”, “సీరియల్” లేదా ఇతర రకాల నంబర్‌తో కూడిన “మరణ ధృవీకరణ పత్రం” ఉండవచ్చని గమనించండి. ఏ నంబర్‌ను నమోదు చేయాలో ఇంటర్వ్యూ చేసే వారందరికీ స్పష్టత ఉండేలా ప్రాజెక్ట్ కార్యాలయం చూసుకోవాలి. ప్రాజెక్ట్ కార్యాలయం స్థానిక సంఖ్యల పద్ధతులకు అనుగుణంగా దీనిని మార్చవచ్చు. ఈ సమాచారం అందుబాటులో లేకపోతే, “-” అని నమోదు చేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the registration or certificate number. Note that respondents might have a “death notification” with a “notification” number, or a “death certificate” with a “certificate”, “registration”, “serial”, or other type of number. The project office must ensure that all interviewers have clarity on which number to enter. The project office may modify this to suit local numbering practices. If this information is not available, enter “-”.</span>`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed opening curly quote pair '“-“' -> '“-”'.

### M404. `question / Id10072 / guidance_hint`
- **Item:** `question / Id10072 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the full details of place of registration. This may include the name of the village/town/municipality where the death was registered. Enter “-“, if this information is not available. The project site may add a drop-down list of location options.</span>`
- **Previous Text:** `<span style="color:blue">నమోదు చేసుకున్న స్థలం యొక్క పూర్తి వివరాలను నమోదు చేయండి. ఇందులో మరణం నమోదు చేయబడిన గ్రామం/పట్టణం/మునిసిపాలిటీ పేరు ఉండవచ్చు. ఈ సమాచారం అందుబాటులో లేకపోతే “-“ అని నమోదు చేయండి. ప్రాజెక్ట్ సైట్ స్థలాల ఎంపికల కోసం డ్రాప్-డౌన్ జాబితాను జోడించవచ్చు.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter full details of the place of registration. This may include the name of the village/town/municipality where the death was registered. If this information is not available enter “-“. The project site may add a drop-down list for place options.</span>`
- **Corrected Text:** `<span style="color:blue">నమోదు చేసుకున్న స్థలం యొక్క పూర్తి వివరాలను నమోదు చేయండి. ఇందులో మరణం నమోదు చేయబడిన గ్రామం/పట్టణం/మునిసిపాలిటీ పేరు ఉండవచ్చు. ఈ సమాచారం అందుబాటులో లేకపోతే “-” అని నమోదు చేయండి. ప్రాజెక్ట్ సైట్ స్థలాల ఎంపికల కోసం డ్రాప్-డౌన్ జాబితాను జోడించవచ్చు.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the full details of the place of registration. This may include the name of the village/town/municipality where the death was registered. If this information is not available, enter “-”. The project site may add a drop-down list for location choices.</span>`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed opening curly quote pair '“-“' -> '“-”'.

### M405. `question / Id10073 / guidance_hint`
- **Item:** `question / Id10073 / guidance_hint`
- **Source:** `machine`
- **Severity:** `MECHANICAL_DEFECT` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Record the National Identification Number. For new-borns that have no ID number, use the mother’s ID. If the mother’s ID is not available, use the father’s ID. If this information is unknown or not available, enter “-“. Note whose ID was entered in the blank after the ID has been recorded.</span>`
- **Previous Text:** `<span style="color:blue">జాతీయ గుర్తింపు సంఖ్యను నమోదు చేయండి. ఐడీ నంబర్ లేని నవజాత శిశువుల కోసం, తల్లి ఐడీని ఉపయోగించండి. తల్లి ఐడీ అందుబాటులో లేకపోతే, తండ్రి ఐడీని ఉపయోగించండి. ఈ సమాచారం తెలియకపోయినా లేదా అందుబాటులో లేకపోయినా “-“ అని నమోదు చేయండి. ఐడీని నమోదు చేసిన తర్వాత, ఖాళీ స్థలంలో ఎవరి ఐడీ నమోదు చేయబడిందో రాసుకోండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Enter the national identification number. For neonates without an ID number, use the mother's ID. If the mother's ID is not available, use the father's ID. If this information is unknown or unavailable enter “-“. After entering the ID, write down in the free space whose ID was entered.</span>`
- **Corrected Text:** `<span style="color:blue">జాతీయ గుర్తింపు సంఖ్యను నమోదు చేయండి. ఐడీ నంబర్ లేని నవజాత శిశువుల కోసం, తల్లి ఐడీని ఉపయోగించండి. తల్లి ఐడీ అందుబాటులో లేకపోతే, తండ్రి ఐడీని ఉపయోగించండి. ఈ సమాచారం తెలియకపోయినా లేదా అందుబాటులో లేకపోయినా “-” అని నమోదు చేయండి. ఐడీని నమోదు చేసిన తర్వాత, ఖాళీ స్థలంలో ఎవరి ఐడీ నమోదు చేయబడిందో రాసుకోండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Enter the national identification number. For newborns without an ID number, use the mother's ID. If the mother's ID is not available, use the father's ID. If this information is unknown or unavailable, enter “-”. After entering the ID, write down in the blank space whose ID was entered.</span>`
- **Clinical / Verbal Autopsy Rationale:** Fix malformed opening curly quote pair '“-“' -> '“-”'.

### M406. `question / Id10468 / guidance_hint`
- **Item:** `question / Id10468 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Copy the cause from the third line of the death certificate if there is one listed as well as its duration.</span>`
- **Previous Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలో మూడవ లైనులో ఏదైనా కారణం మరియు అది ఎంతకాలం ఉందో రాసి ఉంటే, దాన్ని ఇక్కడ రాయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If any cause and how long it lasted are written on the third line of the death certificate, write it here.</span>`
- **Corrected Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలోని మూడవ లైన్‌లో ఏదైనా కారణం మరియు అది ఎంతకాలం ఉందో రాసి ఉంటే, దాన్ని చూసి ఇక్కడ రాయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If any cause and how long it was present are written on the third line of the death certificate, copy/write it here.</span>`
- **Clinical / Verbal Autopsy Rationale:** Align MCCOD guidance phrasing ('లైనులో' -> 'లైన్‌లో' / 'చూసి రాయండి') across lines 2-4.

### M407. `question / Id10469 / guidance_hint`
- **Item:** `question / Id10469 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Copy the cause from the third line of the death certificate if there is one listed as well as its duration.</span>`
- **Previous Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలో మూడవ లైనులో ఏదైనా కారణం మరియు అది ఎంతకాలం ఉందో రాసి ఉంటే, దాన్ని ఇక్కడ రాయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If any cause and how long it lasted are written on the third line of the death certificate, write it here.</span>`
- **Corrected Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలోని మూడవ లైన్‌లో ఏదైనా కారణం మరియు అది ఎంతకాలం ఉందో రాసి ఉంటే, దాన్ని చూసి ఇక్కడ రాయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If any cause and how long it was present are written on the third line of the death certificate, copy/write it here.</span>`
- **Clinical / Verbal Autopsy Rationale:** Align MCCOD guidance phrasing ('లైనులో' -> 'లైన్‌లో' / 'చూసి రాయండి') across lines 2-4.

### M408. `question / Id10470 / guidance_hint`
- **Item:** `question / Id10470 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Copy the cause from the fourth line of the death certificate if there is one listed as well as its duration.</span>`
- **Previous Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలో నాల్గవ లైనులో ఏదైనా కారణం మరియు అది ఎంతకాలం ఉందో రాసి ఉంటే, దాన్ని ఇక్కడ రాయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If any cause and how long it lasted are written on the fourth line of the death certificate, write it here.</span>`
- **Corrected Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలోని నాల్గవ లైన్‌లో ఏదైనా కారణం మరియు అది ఎంతకాలం ఉందో రాసి ఉంటే, దాన్ని చూసి ఇక్కడ రాయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If any cause and how long it was present are written on the fourth line of the death certificate, copy/write it here.</span>`
- **Clinical / Verbal Autopsy Rationale:** Align MCCOD guidance phrasing ('లైనులో' -> 'లైన్‌లో' / 'చూసి రాయండి') across lines 2-4.

### M409. `question / Id10471 / guidance_hint`
- **Item:** `question / Id10471 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=false`)
- **Original English:** `<span style="color:blue">Copy the cause from the fourth line of the death certificate if there is one listed as well as its duration.</span>`
- **Previous Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలో నాల్గవ లైనులో ఏదైనా కారణం మరియు అది ఎంతకాలం ఉందో రాసి ఉంటే, దాన్ని ఇక్కడ రాయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">If any cause and how long it lasted are written on the fourth line of the death certificate, write it here.</span>`
- **Corrected Text:** `<span style="color:blue">మరణ ధృవీకరణ పత్రంలోని నాల్గవ లైన్‌లో ఏదైనా కారణం మరియు అది ఎంతకాలం ఉందో రాసి ఉంటే, దాన్ని చూసి ఇక్కడ రాయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">If any cause and how long it was present are written on the fourth line of the death certificate, copy/write it here.</span>`
- **Clinical / Verbal Autopsy Rationale:** Align MCCOD guidance phrasing ('లైనులో' -> 'లైన్‌లో' / 'చూసి రాయండి') across lines 2-4.

### M410. `question / Id10007a / guidance_hint`
- **Item:** `question / Id10007a / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Record the sex of the respondent as female, male or ambiguous/intersex.</span>`
- **Previous Text:** `<span style="color:blue">సమాధానమిచ్చే వ్యక్తి యొక్క లింగం స్త్రీ, పురుషుడు లేదా సందిగ్ధ లింగం/ఇంటర్‌సెక్స్ అని నమోదు చేయండి.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Record the respondent's sex as female, male, or ambiguous sex/intersex.</span>`
- **Corrected Text:** `<span style="color:blue">సమాధానమిచ్చే వ్యక్తి యొక్క లింగం స్త్రీ, పురుషుడు లేదా అస్పష్టమైన లింగం (పుట్టుకతో లింగ భేదాలు స్పష్టంగా లేనిది) అని నమోదు చేయండి.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Record the sex/gender of the person answering as female, male, or ambiguous sex/gender (where sex differences are not clear from birth).</span>`
- **Clinical / Verbal Autopsy Rationale:** Round 2: align biological sex label to 'అస్పష్టమైన లింగం (పుట్టుకతో లింగ భేదాలు స్పష్టంగా లేనిది)' without raw 'ఇంటర్‌సెక్స్'. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

### M411. `question / Id10019 / guidance_hint`
- **Item:** `question / Id10019 / guidance_hint`
- **Source:** `machine`
- **Severity:** `GLOSSARY_REGISTER` (Post-fix verification: `PASS`, `needs_native_clinician_check=true`)
- **Original English:** `<span style="color:blue">Verify the biological sex of the deceased in the paperwork/electronic list on the assigned verbal autopsy case with what is reported by the respondent. If it is inconsistent, report this to the supervisor. Make sure you select the correct response box. If you select the wrong box, the cause of death could be incorrect. If the biological sex is not typically male or female, select “ambiguous genitalia/intersex”. This selection may be the appropriate choice if the baby had a rare condition in which an infant's external genitals do not appear to be clearly either male or female. In such cases, the genitals may not be well-formed, or the baby may have characteristics of both sexes.</span>`
- **Previous Text:** `<span style="color:blue">కేటాయించిన వెర్బల్ ఆటాప్సీ కేసు కాగితాలు/ఎలక్ట్రానిక్ జాబితాలోని మరణించిన వ్యక్తి లింగాన్ని, సమాధానమిచ్చే వ్యక్తి చెప్పిన వివరాలతో సరిచూసుకోండి. తేడా ఉంటే, దీన్ని సూపర్‌వైజర్‌కు తెలియజేయండి. సరైన సమాధాన పెట్టెను ఎంచుకున్నారని నిర్ధారించుకోండి. మీరు తప్పుడు పెట్టెను ఎంచుకుంటే, మరణ కారణం తప్పుగా నమోదు కావచ్చు. శారీరక లింగం సాధారణంగా పురుషుడు లేదా స్త్రీ కాకపోతే, “అస్పష్ట జననేంద్రియాలు/ఇంటర్‌సెక్స్”ను ఎంచుకోండి. శిశువు బాహ్య జననేంద్రియాలు స్పష్టంగా మగ లేదా ఆడగా కనిపించని అరుదైన పరిస్థితి ఉన్నట్లయితే ఈ ఎంపిక సరైనది కావచ్చు. అలాంటి సందర్భాలలో, జననేంద్రియాలు సరిగ్గా ఏర్పడకపోవచ్చు లేదా శిశువుకు రెండు లింగాల లక్షణాలు ఉండవచ్చు.</span>`
- **Blind Back-Translation (Before):** `<span style="color:blue">Check the deceased person's sex in the assigned Verbal Autopsy case papers/electronic list against the details stated by the respondent. If there is a discrepancy, inform the supervisor about this. Make sure you have selected the correct answer box. If you select the wrong box, the cause of death may be recorded wrongly. If physical sex is not normally male or female, select “Ambiguous genitalia/intersex”. This option may be appropriate if there is a rare condition where the infant's external genitalia do not clearly appear male or female. In such cases, the genitalia may not be properly formed or the infant may have characteristics of both sexes.</span>`
- **Corrected Text:** `<span style="color:blue">కేటాయించిన వెర్బల్ ఆటాప్సీ కేసు కాగితాలు/ఎలక్ట్రానిక్ జాబితాలోని మరణించిన వ్యక్తి లింగాన్ని, సమాధానమిచ్చే వ్యక్తి చెప్పిన వివరాలతో సరిచూసుకోండి. తేడా ఉంటే, దీన్ని సూపర్‌వైజర్‌కు తెలియజేయండి. సరైన సమాధాన పెట్టెను ఎంచుకున్నారని నిర్ధారించుకోండి. మీరు తప్పుడు పెట్టెను ఎంచుకుంటే, మరణ కారణం తప్పుగా నమోదు కావచ్చు. శారీరక లింగం సాధారణంగా పురుషుడు లేదా స్త్రీ కాకపోతే, “అస్పష్టమైన లింగం (పుట్టుకతో లింగ భేదాలు స్పష్టంగా లేనిది)”ను ఎంచుకోండి. శిశువు బాహ్య జననేంద్రియాలు స్పష్టంగా మగ లేదా ఆడగా కనిపించని అరుదైన పరిస్థితి ఉన్నట్లయితే ఈ ఎంపిక సరైనది కావచ్చు. అలాంటి సందర్భాలలో, జననేంద్రియాలు సరిగ్గా ఏర్పడకపోవచ్చు లేదా శిశువుకు రెండు లింగాల లక్షణాలు ఉండవచ్చు.</span>`
- **Verified Back-Translation (After):** `<span style="color:blue">Cross-check the sex/gender of the deceased person in the assigned verbal autopsy case papers/electronic list with the details told by the person answering. If there is a difference, inform the supervisor of this. Ensure that you have selected the correct answer box. If you select the wrong box, the cause of death may be recorded incorrectly. If the biological/physical sex is not normally male or female, select “Ambiguous sex (where sex differences are not clear from birth)”. This option may be appropriate if there is a rare condition where the infant's external genitalia do not clearly appear male or female. In such cases, the genitalia may not be properly formed or the infant may have characteristics of both sexes.</span>`
- **Clinical / Verbal Autopsy Rationale:** Round 2: align biological sex label to 'అస్పష్టమైన లింగం (పుట్టుకతో లింగ భేదాలు స్పష్టంగా లేనిది)' without raw 'ఇంటర్‌సెక్స్'. [Flagged `needs_native_clinician_check=true` for native Telugu clinician sign-off.]

## Part 2: Queued Human/Site Corrections (`source = imported / edited`, 0 items)

No `imported` or `edited` human rows exist for Telugu (`te`) in `MapInstrumentTranslations` (`0 / 1,633`). All `1,633` rows are `machine`-sourced (`MasInstrumentLocales` remains `draft`, `is_active=False`, `version=0`), and [`te_human_corrections.json`](./te_human_corrections.json) is intentionally `[]` (`apply-corrections` dry-run: `would apply 0, already 0, skipped (changed since) 0, failed 0`).
