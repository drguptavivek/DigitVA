# Odia (or) review notes

Terms reused from the WHO 2022 VA Odia gloss: ସାକ୍ଷାତକାରୀ (interviewer), ଉତ୍ତରଦାତା (respondent), ମୃତ / ମୃତ ବ୍ୟକ୍ତି (deceased), ସମ୍ମତି (consent), ଜାଣେ ନାହିଁ, ବର୍ଣ୍ଣନା (narrative), ମୃତ୍ୟୁ କାରଣ (cause of death).

| English | Choice | Why / doubt |
| --- | --- | --- |
| informant (stationConsent*, fieldInformant*) | ସୂଚନାଦାତା | The gloss only has ଉତ୍ତରଦାତା; kept the two distinct because the UI separates respondent and informant. Check. |
| Sign in / sign out | ଲଗ୍ ଇନ୍ / ଲଗ୍ ଆଉଟ୍ | Loanword as on Odia phones; ସାଇନ୍ ଇନ୍ not used. |
| draft | ଖସଡ଼ା | Plain Odia; ମସଡ଼ା is the other spelling in use. |
| sync | ସିଙ୍କ୍ | Loanword; ସମକାଳୀକରଣ rejected as stiff. |
| enrol(ment) | ନାମଲେଖା | Everyday term for registering; alt ପଞ୍ଜୀକରଣ is used for "register a death". |
| register a death | ମୃତ୍ୟୁ ପଞ୍ଜୀକରଣ | Matches civil-registration usage. |
| cadre | ଶ୍ରେଣୀ | Staff grade; designation is ପଦବୀ. Check ଶ୍ରେଣୀ reads as staff class. |
| supervision / supervisor | ତତ୍ତ୍ୱାବଧାନ / ସୁପରଭାଇଜର୍ | Role name kept as loanword, activity in Odia. |
| verbal autopsy | ମୌଖିକ ଶବ ପରୀକ୍ଷା | Literal and widely used; ଶବ ପରୀକ୍ଷା may sound heavy to families. Not shown to families. |
| Social Autopsy | ସାମାଜିକ ଶବ ପରୀକ୍ଷା | Follows the line above. |
| Narrative QA / NQA | ବର୍ଣ୍ଣନା QA / ବର୍ଣ୍ଣନା ଗୁଣବତ୍ତା ମୂଲ୍ୟାଙ୍କନ | Narrative = ବର୍ଣ୍ଣନା (gloss uses ଆଖ୍ୟାନ in some questions). |
| Upstream changed | ମୂଳ ଉତ୍ସରେ ବଦଳିଛି | Changed in ODK; the English is jargon. |
| Mark not codeable | କୋଡ୍ ହେବାର ନୁହେଁ | Check wording with coders. |
| Withdrawal of consent | ସମ୍ମତି ପ୍ରତ୍ୟାହାର | Formal term; no everyday equivalent found. |
| pinEraseWord / profileDeleteWord (typed to confirm) | ଲିଭାନ୍ତୁ / ଡିଲିଟ୍ | The user must type this in Odia script; Hindi does the same. If typing Odia is hard on field phones, return to English ERASE/DELETE. |
| Digits | Latin 0-9 throughout | Matches placeholders ({count}) and phone keypads; no Odia numerals. |
| PIN | ପିନ୍ | Loanword; "passphrase" is ପାସଫ୍ରେଜ୍. |
| Ref code | ରେଫ୍ | Short support code, loanword. |
| Machine-translated badge | ମେସିନ୍ ଅନୁବାଦ | Shown on the language row. |
| ICD citation (icd11Citation) | left in English | Legal licence text; allow-list like Hindi. |
| appName, ICD-11, DORIS, SmartVA, ODK, PDF, CSV, QR, WHO, ABHA | kept in Latin | Product or format names. |
| Face ID / Touch ID | kept in Latin | Apple product names. |

Tone: formal-polite ଆପଣ imperatives (...ନ୍ତୁ). Unsure overall: long error/refusal strings (codingRefused_*, stationReceipt*) are compressed in plain Odia; read once for sense.


Language lists now follow the English exactly: help_settings_do1 and faq_language_a name English/Hindi, narrativeTip names Hindi/English; the standalone consent notice names English and Hindi.

Questions for the owner (approved questionnaire terms):
- Narrative: the approved Odia text uses both ଆଖ୍ୟାନ and ବର୍ଣ୍ଣନା (and ଖୋଲା ବିବରଣୀ for the question title). The app uses ବର୍ଣ୍ଣନା. Which one should both use?
- ମୃତ୍ୟୁର କାରଣ is used everywhere now (matches the approved text).
- Verbal/social autopsy: ମୌଖିକ/ସାମାଜିକ ଶବ ପରୀକ୍ଷା is not in the approved text; confirm or give the approved form name.
See glossary-or.md for all fixed terms.

## Source comparison and remaining review

OD01_ICMRVA survey Id10007 uses ଉତ୍ତରଦାତା, Id10008 uses ମୃତକ, and Id10009 uses ମୃତ ବ୍ୟକ୍ତି. Confirm which deceased term is appropriate in family-facing speech and review consent/refusal locally.

The cited XLSForm is a repository source, not proof of the current admin version. User acceptance of interview forms does not validate these app, theme or form-chrome drafts. Review the any-language filter, coding versus sign-in/PIN, draft wording, grief and local register with a native speaker before release.

Proposed app terms: ଉତ୍ତରଦାତା (respondent), ଉତ୍ତର (answer), ସାକ୍ଷାତକାର (interview), ମୃତ ବ୍ୟକ୍ତି (deceased), ସମ୍ମତି (consent), ମନା (refusal), କୋଡିଂ (coding), ପିନ୍ (PIN), ଖସଡ଼ା (draft). Ask field staff to confirm family-facing grief language and whether ମୌଖିକ ଶବ ପରୀକ୍ଷା could be mistaken for physical autopsy.
