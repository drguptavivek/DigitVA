# Tamil (ta) review notes for the native reviewer

Terms follow the reviewed WHO 2022 VA Tamil questionnaire where it has them (respondent, deceased, interviewer, "Don't know", "refused").

- case (a death record being interviewed or coded) -> "கேஸ்" (transliterated). "வழக்கு" means a lawsuit; "பதிவு" is already used for register/enrol. Confirm field staff say "கேஸ்".
- respondent -> பதிலளிப்பவர்; informant -> தகவல் அளிப்பவர்; interviewer -> நேர்காணல் செய்பவர் (as in the instrument).
- verbal autopsy -> வாய்மொழி மரணப் பரிசோதனை; Social Autopsy -> சமூக மரணப் பரிசோதனை; Narrative QA -> விவரிப்பு தர மதிப்பீடு (NQA kept in two strings).
- coding / coder -> குறியீடு செய்தல் / குறியீட்டாளர்; "code this case" -> "குறியீடு இடு". Is "குறியீடு" understood as ICD coding, not "password code"? Sign-in code is "உள்நுழைவுக் குறியீடு".
- sync -> ஒத்திசைவு; "Send and refresh" -> "அனுப்பு & புதுப்பி". Check phones in Tamil use ஒத்திசை.
- enrol / enrolment -> பதிவு செய் / பதிவு (same word as register a death, "இறப்பைப் பதிவு செய்").
- draft -> வரைவு; sign in -> உள்நுழை; sign out -> வெளியேறு; password -> கடவுச்சொல்; passphrase -> கடவுச்சொற்றொடர்; passkey -> பாஸ்கீ.
- Standalone mode -> தனிப் பயன்முறை; Demo -> டெமோ; station / PHC station -> நிலையம்; bundle (.dvb) -> தரவுக் கோப்பு.
- Typed confirmation words: ERASE -> "அழி", DELETE -> "நீக்கு" (user types the Tamil word, as the Hindi file does). Check this is typable on a phone keyboard and acceptable.
- Mentoring Institution -> "வழிகாட்டும் நிறுவனம்"; cadre -> பணிப்பிரிவு; designation -> பதவி; unit (organisation unit) -> அலகு.
- Neonate -> புதிதாகப் பிறந்த குழந்தை (instrument term); infant -> சிசு; child -> குழந்தை (note: both neonate and child use "குழந்தை").
- Language lists: English source says "English or Hindi" and "Hindi or English" dictation. I wrote "English, हिन्दी, தமிழ்" (faq_language_a) and "தமிழ், இந்தி அல்லது ஆங்கிலம்" (narrativeTip), and made help_settings_do1 generic. Adjust to the languages the app actually offers.
- Abbreviated ages: queueAgeDays/Months/Years "{n} நா / மா / வ"; supervisionAge "{years} வ" (short for years). Confirm abbreviations are readable.
- "Undetermined" sex -> தீர்மானிக்கப்படாதது; "Other/unknown" -> பிறர்/தெரியாதவர்; "refused" for a person -> "மறுத்தார்/மறுத்துவிட்டார்கள்" (plural-respectful in status lists).
- Honorific register: instructions to the user use the polite -உங்கள் / -வும் imperative; button labels use the bare verb stem (திற, சேமி) as Tamil phone UIs do.
- "Ref" (reference code shown on unsent items) kept as "Ref" in running text; unsentRef is "குறிப்பு (Ref): {ref}".
- Kept in English: DigitVA, ICD-11, ICD-10, DORIS, SmartVA, ODK, WHO, PDF, CSV, JSON, PIN, QR, ABHA, Face ID, Touch ID, Wi-Fi, Google Play, App Store, PI, DM, NQA, COD.
- "Machine-translated" badge (uiLanguageMachineTranslated) -> "இயந்திர மொழிபெயர்ப்பு"; remove if this file is reviewed.
- Legal and consent texts (terms, withdrawal of consent, data warnings) are plain translations, not lawyer-reviewed.
- Date-format hints stay English (DD-MMM-YYYY, YYYY-MM-DD, 2026-09-30) because the fields expect those formats.

## Questions for the owner (approved questionnaire terms)
- The instrument uses both "பதிலளிப்பவர்" and "பதிலளித்தவர்" for respondent; the app uses the first only. Confirm.
- The instrument has no term for "narrative quality assessment", "social autopsy" or "verbal autopsy"; the app chose விவரிப்பு / சமூக மரணப் பரிசோதனை / வாய்மொழி மரணப் பரிசோதனை.
- The instrument uses "குழந்தை" for child and "புதிதாகப் பிறந்த குழந்தை" for neonate; both are easy to confuse in short labels.
## Language names (normalised)
- help_settings_do1 names English and Hindi; faq_language_a names English and हिन्दी; narrativeTip names Hindi or English, exactly as the English source.

## Source comparison and remaining review

JIPMER_DS survey respondent_backgr and Id10007 use பதிலளிப்பவர்; Id10008 uses இறந்தவர், and Id10013 uses ஒப்புதல். The form uses both பதிலளிப்பவர் and பதிலளித்தவர்; confirm the app’s consistent choice. Check grief-sensitive speech with local interviewers.

The cited XLSForm is a repository source, not proof of the current admin version. User acceptance of interview forms does not validate these app, theme or form-chrome drafts. Review the any-language filter, coding versus sign-in/PIN, draft wording, grief and local register with a native speaker before release.

Proposed app terms: பதிலளிப்பவர் (person responding), பதில் (answer), நேர்காணல் (interview), இறந்தவர் (deceased), ஒப்புதல் (consent), மறுப்பு (refusal), குறியீடு இடுதல் (coding), PIN (PIN), வரைவு (draft). VA is வாய்மொழி மரணப் பரிசோதனை; ask field staff whether this can be mistaken for an examination of the body and how to express condolences naturally.
