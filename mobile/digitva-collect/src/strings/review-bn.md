# Bengali (bn) terms for native review

English | Choice | Why / doubt
- interviewer | সাক্ষাৎকার গ্রহণকারী | matches the instrument gloss; respondent = উত্তরদাতা, informant = তথ্যদাতা
- deceased | মৃত ব্যক্তি | instrument term
- Sign in / Sign out | লগ ইন / লগ আউট | common Bangla phone-UI loanword; "সাইন ইন" is the alternative
- Enrol (device) | নথিভুক্ত করুন | check vs "রেজিস্টার"; Register (a death) uses নিবন্ধন
- Draft / Sync | খসড়া / সিঙ্ক | common loanwords
- PIN | পিন | transliterated; fingerprint = আঙুলের ছাপ
- Coder / Coding / Reviewer | কোডার / কোডিং / পর্যালোচক | role names kept as loanwords
- Supervisor | সুপারভাইজার (UI), তত্ত্বাবধান (the act) | spoken form for people, formal for the act
- Cadre | ক্যাডার | may need a local equivalent
- Data manager | ডেটা ম্যানেজার | kept as loanword
- Code-ineligible ("Not codeable") | কোড-অযোগ্য | awkward; alternatives welcome
- Consent refused | রাজি হননি / সম্মতি দেওয়া হয়নি | respectful, spoken
- Narrative QA / Social Autopsy | বর্ণনার গুণমান যাচাই (Narrative QA) / সামাজিক ময়নাতদন্ত (Social Autopsy) | no settled Bangla term
- Neonate / infant / child | নবজাতক / ছোট শিশু / শিশু | follows instrument (child=শিশু), so infant needed a distinct word
- Stillbirth | not used on these screens | n/a
- "Hindi or English" (narrativeTip, help_settings_do1, faq_language_a) | বাংলা বা ইংরেজি | the English source names Hindi, which does not apply to a Bangla build; confirm the app's language list
- standaloneConsentNoticeHindi / ...English | হিন্দি / ইংরেজি সম্মতির নোটিশ | kept literal because the keys name those two notices
- pinEraseWord / profileDeleteWord / demoHeaderBadge | মুছুন / ডিলিট / ডেমো | the user types the confirm word; Hindi file did the same. Confirm Bangla typing is acceptable or switch back to ERASE/DELETE (needs a test allow-list entry)
- uiLanguageMachineTranslated | যন্ত্রে অনুবাদ করা | label for a machine draft
- Case | কেস | transliterated; "মামলা" would be wrong
- Died / reported deaths | মৃত্যু, জানানো মৃত্যু | "reported" = জানানো
- Site / Unit / Area | সাইট / ইউনিট / এলাকা | organisational terms kept
- Hindi-style numbers | Bengali digits in prose, Latin digits in formats/examples (2026-09-30, 987 654 3210) | confirm digit preference
- stationBundle ".dvb" and "Rust" etc. | left as-is | technical names
- Quoted button names in help text (e.g. 'এখনই পাঠান') | match the translated labels | must stay in sync if a label is corrected

Owner questions on approved questionnaire terms (not changed)
- ক্যাডার has no questionnaire term; confirm it or give a local word.
- Gloss uses "পরিদর্শন" once; the app now uses "ভিজিট" for visits.
- Verbal autopsy stays transliterated (ভারবাল অটোপসি); confirm vs a Bangla term.

## Source comparison and remaining review

TR01_DS survey Id10007 and Id10007a use উত্তরদাতা, and Id10008 uses মৃত ব্যক্তি. The interviewer label uses সাক্ষাৎকার গ্রহণকারী. Confirm colloquial consent/refusal and grief-sensitive speech with Tripura field staff.

The cited XLSForm is a repository source, not proof of the current admin version. User acceptance of interview forms does not validate these app, theme or form-chrome drafts. Review the any-language filter, coding versus sign-in/PIN, draft wording, grief and local register with a native speaker before release.

Proposed app terms: উত্তরদাতা (respondent), উত্তর (answer), সাক্ষাৎকার (interview), মৃত ব্যক্তি (deceased), সম্মতি (consent), রাজি নন (refusal), কোডিং (coding), পিন (PIN), খসড়া (draft). The random queue now uses দৈব নির্বাচন to distinguish selection by chance from এলোমেলো (messy); ask field staff to confirm this register and a grief-sensitive alternative to physical ময়নাতদন্ত for VA.
