# Telugu (te) review notes for a native reader

Machine draft by Claude; no te questionnaire gloss existed, so terms were built from everyday spoken Telugu. Items below are context-sensitive choices or doubts (English term -> Telugu, why).

- respondent -> "సమాధానమిచ్చే వ్యక్తి" (person answering); informant -> "సమాచారం ఇచ్చినవారు". Check these two stay distinct and natural.
- deceased -> "మరణించినవారు" / "మరణించిన వారి పేరు"; "Died {date}" -> "{date}న మరణించారు" (respectful, no "చనిపోయాడు").
- household head / family: not in app UI; no key uses it.
- interviewer -> "ఇంటర్వ్యూయర్" (loanword used by field staff); coder -> "కోడర్"; reviewer -> "సమీక్షకుడు"; supervisor -> "సూపర్‌వైజర్"; data manager -> "డేటా మేనేజర్". Confirm field staff do not prefer "సర్వేయర్/పర్యవేక్షకుడు".
- death reporter (role) -> "మరణ నివేదకుడు"; unsure, may want "మరణ వివరాలు నమోదు చేసేవారు".
- consent -> "సమ్మతి"; withdrawal of consent -> "సమ్మతి ఉపసంహరణ" (formal; alternative "ఒప్పుకోలు వెనక్కి తీసుకోవడం").
- verbal autopsy -> "వెర్బల్ ఆటాప్సీ" (transliterated, as WHO name); Social Autopsy -> "సామాజిక శవపరీక్ష" (literal, check); Narrative QA -> "కథన నాణ్యత మదింపు".
- cause of death -> "మరణ కారణం"; COD form -> "మరణ కారణ ఫారం"; not codeable -> "కోడ్ చేయలేనిది"; recode -> "మళ్లీ కోడ్ చేయండి".
- narrative -> "కథనం" (UI), form chrome mentions "కథనంలో రాయండి".
- sign in/out -> "సైన్ ఇన్ / సైన్ అవుట్" (Telugu Android wording); login in standalone strings -> "లాగిన్/లాగ్ అవుట్".
- sync -> "సింక్"; draft -> "డ్రాఫ్ట్"; enrol -> "నమోదు"; device -> "డివైస్" (phone mostly "ఫోన్").
- PIN -> "పిన్" (Telugu script); passphrase -> "పాస్‌ఫ్రేజ్"; passkey -> "పాస్‌కీ"; fingerprint -> "వేలిముద్ర".
- Typed confirm words: pinEraseWord "తుడిచేయి", profileDeleteWord "తొలగించు". The user must type these in Telugu script (comparison is case-insensitive on the translated word). Consider keeping Latin ERASE/DELETE if typing Telugu is hard on field phones.
- "Ref" (support reference line) -> "రెఫ్" in unsentRef and the help text; confirm it matches how support names it.
- Sex options: Male "పురుషుడు", Female "స్త్రీ", Undetermined "నిర్ణయించలేనిది", Unknown "తెలియదు". Plural column forms "పురుషులు / స్త్రీలు" used in tables.
- Age units in queue chips: queueAgeDays/Months/Years -> "{n} రో. / {n} నె. / {n} సం." (abbreviations; check readability).
- "Median" -> "మధ్యస్థం" (statistical term, formal but standard).
- "Fold/Unfold units" (org tree) -> "మడవండి/విప్పండి"; "Cadre" -> "కేడర్"; "Mentoring Institution" -> "మెంటరింగ్ సంస్థ".
- faq_language_a and help_settings_do1 list the app languages as "English లేదా తెలుగు" (English source lists English and Hindi). Verify against the languages the Telugu build ships.
- standaloneConsentNoticeIntro/English/Hindi keys keep "ఇంగ్లీష్, హిందీ" because the source names those two notices; the Hindi key name implies the second notice language. Confirm intended.
- Kept in English: DigitVA, ICD-11, ICD-10, DORIS, SmartVA, WHO, ODK, PDF, CSV, JSON, QR, PII, ABHA, NQA, DM, Face ID, Touch ID, Google Play, App Store, Collect Plus, Android, iOS, Chrome.
- Strings equal to English by design: appName, codingModeIcd11Doris, codingModeIcd10, icd11Citation, digitvaAddition, dataFilterSmartva, dataColSmartva, webAttachmentKindPdf, emailPlaceholder (and form key "pdf"). Add these keys to the te SAME_AS_ENGLISH list in the test.
- Respectful register used throughout: imperative "-ండి" forms for instructions; third person "-రు" for people.

## Normalisation pass: questions for the owner
- No approved te questionnaire terms exist; glossary-te.md lists the words chosen. Please approve or correct them.
- errBirthOrAge (English) quotes "Date of birth unknown", but the checkbox label is dobUnknown "Not known". The Telugu quotes the real label "తెలియదు". Suggest fixing the English.
- Language mentions now follow English: help_settings_do1 (English or Hindi), faq_language_a (English or हिन्दी), narrativeTip (Hindi or English).
- Typed confirm words kept as "తుడిచేయి" / "తొలగించు" (Telugu script).

## Source comparison and remaining review

No Telugu questionnaire source was identified in this comparison. Confirm respondent versus informant, interview wording, consent/refusal and grief-sensitive death wording with Telugu-speaking field staff.

The cited XLSForm is a repository source, not proof of the current admin version. User acceptance of interview forms does not validate these app, theme or form-chrome drafts. Review the any-language filter, coding versus sign-in/PIN, draft wording, grief and local register with a native speaker before release.
