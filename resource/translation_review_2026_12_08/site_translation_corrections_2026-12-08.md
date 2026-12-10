---
title: Site translation corrections 2026-12-08, proposal against the database
doc_type: review
status: draft
owner: engineering
last_updated: 2026-12-10
---

# Site translation corrections: proposal for approval

Source: site translation review, 8 Dec 2026 (four defect workbooks: hi, kn, mr, ta). Each proposed text is the site's "confirmed / corrected text". "Now" is what `map_instrument_translations` (WHO_2022_VA, `label`) holds today. Nothing has been applied.

**33 rows**: 22 to apply, 1 to add, 2 need your decision, 8 need no change.

## A. Apply (the database still holds the reported defect)

| Locale | Item | English | Now | Proposed |
| --- | --- | --- | --- | --- |
| hi | Id10304 | (Id10304) Did she have a sharp abdominal pain in the first 3 months of pregnancy? | (Id10304)क्या मृत्यु से कुछ समय पहले उसके पेट में तेज़ दर्द हुआ था? | (Id10304) क्या उसे गर्भावस्था के पहले 3 महीनों में पेट में तेज़ दर्द हुआ था? |
| hi | Id10305 | (Id10305) Was she pregnant and not yet in labour at the time of death? | (Id10305)मृत्यु के समय क्या वह गर्भवती थी या प्रसव पीड़ा में थी? | (Id10305) क्या मृत्यु के समय वह गर्भवती थी और उसे अभी प्रसव-पीड़ा (लेबर) शुरू नहीं हुई थी? |
| hi | Id10317 | (Id10317) How many babies was she pregnant with? | (Id10317)क्या उसकी मृत्यु एकाधिक गर्भधारण के दौरान या उसके बाद हुई? | (Id10317) मृत्यु से पहले उसके गर्भ में कितने बच्चे थे? |
| hi | Id10190_units | (Id10190_units) For how long did (s)he vomit? | (Id10190_units)मृत्यु से कितनी देर पहले उसने उल्टी की थी? | (Id10190_units) मृत्यु से पहले उसने कितने समय तक उल्टी की? |
| hi | Id10306 | (Id10306) Did she die within 6 weeks after delivery? | (Id10306)क्या उसकी मृत्यु प्रसव, गर्भपात या गर्भपात के 6 सप्ताह के भीतर हो गई? | (Id10306) क्या डिलीवरी के 6 हफ़्ते के अंदर उसकी मृत्यु हो गई? |
| hi | Id10322_a | (Id10322_a) Did she have foul smelling vaginal discharge during pregnancy? | (Id10322)क्या उसे गर्भावस्था के दौरान या प्रसव के बाद दुर्गंधयुक्त योनि स्राव हुआ था? | (Id10322_a) क्या गर्भावस्था के दौरान उसे योनि से बदबूदार स्राव (डिस्चार्ज) हुआ था? |
| hi | Id10322_b | (Id10322_b) Did she have foul smelling vaginal discharge after delivery/abortion? | (Id10322_b)क्या उसे गर्भावस्था के दौरान या प्रसव के बाद दुर्गंधयुक्त योनि स्राव हुआ था? | (Id10322_b) क्या डिलीवरी/गर्भपात के बाद उसे योनि से बदबूदार स्राव (डिस्चार्ज) हुआ था? |
| hi | Id10334 | (Id10334) Did she have a pregnancy that ended in an abortion or miscarriage within 6 weeks before her death? | (Id10334)क्या उसे हाल ही में गर्भावस्था हुई थी जो गर्भपात (सहज या प्रेरित) में समाप्त हो गई? | (Id10334) क्या उनकी मृत्यु से 6 हफ़्ते पहले उन्हें कोई ऐसी प्रेगनेंसी थी जो गर्भपात या मिसकैरेज पर खत्म हुई? |
| kn | Id10024 | (Id10024) Please indicate the year of death. | (Id10024) ಸತ್ತವರು ಯಾವ ವರ್ಷ ಜನಿಸಿದರು? | (Id10024) ದಯವಿಟ್ಟು ಮರಣದ ವರ್ಷವನ್ನು ತಿಳಿಸಿ. |
| kn | Id10422 | (Id10422) Did (s)he receive (or need) treatment/food through a tube passed through the nose? | (Id10423) ಅವರು ಚುಚ್ಚುಮದ್ದಿನ ಪ್ರತಿಜೀವಕಗಳನ್ನು ಸ್ವೀಕರಿಸಿದ್ದಾರೆಯೇ (ಅಥವಾ ಅಗತ್ಯವಿದೆಯೇ)? | (Id10422) ಅವರು ಮೂಗಿನ ಮೂಲಕ ಹಾದುಹೋಗುವ ಕೊಳವೆಯ (tube) ಮೂಲಕ ಚಿಕಿತ್ಸೆ/ಆಹಾರವನ್ನು ಪಡೆದರೇ (ಅಥವಾ ಅದರ ಅಗತ್ಯವಿತ್ತೇ)? |
| kn | Id10471 | (Id10471) [Duration of third antecedent cause of death (Id):] | (Id10470) [ಪ್ರಮಾಣಪತ್ರದಿಂದ ಸಾವಿನ ಮೂರನೇ ಪೂರ್ವಭಾವಿ ಕಾರಣವನ್ನು ದಾಖಲಿಸಿ (ಸಾಲು 1d)] | (Id10471) [ಮರಣಕ್ಕೆ ಕಾರಣವಾದ ಮೂರನೇ ಪೂರ್ವಗಾಮಿ ಕಾರಣದ ಅವಧಿ (Id):] |
| kn | select_510/Suicide | Suicide | ಮೂತ್ರಪಿಂಡ ದುರವಸ್ಥೆ | ಆತ್ಮಹತ್ಯೆ |
| kn | Id10174 | (Id10174) Did (s)he have chest pain? | (Id10174)ಅವರಿಗೆ ಹೃದಯ ನೋವು ಇತ್ತಾ? | (Id10174) ಅವರಿಗೆ ಎದೆ ನೋವು ಇತ್ತೇ? |
| kn | Id10175 | (Id10175) Was the chest pain severe? | (Id10175) ಹೃದಯ ನೋವು ಗಂಭೀರವಾಗಿತಾ? | (Id10175) ಎದೆ ನೋವು ತೀವ್ರವಾಗಿತ್ತೇ? |
| mr | Id10023_b | (Id10023_b) When did (s)he die? | वय वर्षांमध्ये | (Id10023_b) त्यांचा/तिचा मृत्यू कधी झाला? |
| mr | select_510/Heart_attack | Heart attack | हृदयविकार | हृदयाचा झटका |
| mr | select_510/Heart_problem | Heart problem | हृदयाचा झटका | हृदयविकार |
| mr | Id10254 | (Id10254) Did (s)he have any lumps or sores in the mouth? | (Id10254) त्यांना तोंडात किंवा गळ्यात गाठी होत्या का? | (Id10254) त्यांच्या तोंडात काही गाठी किंवा जखमा होत्या का? |
| ta | Id10414_b | (Id10414_b) Did s/he ever chew and/or sniff tobacco daily? | (Id10414_a)அவர் எப்போதாவது புகையிலையை மென்று சாப்பிட்டோ மூக்கு பொடியாகவோ பயன்படுத்தி இருக்கிறாரா? | (Id10414_b) அவர் எப்போதாவது தினமும் புகையிலையை மென்றது அல்லது நுகர்ந்தது உண்டா? |
| ta | select_510/Heart_problem | Heart problem | மாரடைப்பு | இதயப் பிரச்சனை |
| hi | Id10308 | (Id10308) Did she die less than 1 year after delivery, abortion or miscarriage? | (Id10308)क्या यह वह महिला थी जिसकी गर्भवती होने या बच्चे को जन्म देने के 1 वर्ष से भी कम समय में मृत्यु हो गई थी? | (Id10308) क्या डिलीवरी, अबॉर्शन या मिसकैरेज के 1 साल के अंदर उनकी मृत्यु हो गई? |
| hi | Id10487 | (Id10487) In the two weeks before death, did (s)he live with, visit, or care for someone who had any COVID-19 symptom… | (Id10487)मृत्यु से पहले के दो सप्ताहों में, क्या वे किसी ऐसे व्यक्ति के साथ रहे थे, उससे मिलने गए थे या उसकी देखभाल की थी जिसमें कोई COVID-19 लक्षण था या जिसका | (Id10487) मृत्यु से पहले के दो हफ़्तों में, क्या वे किसी ऐसे व्यक्ति के साथ रहे, उनसे मिलने गए या उनकी देखभाल की, जिसमें COVID-19 का कोई लक्षण था… |

## B. Add (no row in the database, so the form falls back to English)

| Locale | Item | English | Now | Proposed |
| --- | --- | --- | --- | --- |
| kn | select_531/dk | Don’t know | (none) | ಗೊತ್ತಿಲ್ಲ |

## C. Your decision (the database already differs from the defective text in the workbook)

| Locale | Item | English | Now | Proposed |
| --- | --- | --- | --- | --- |
| hi | Id10182_units | (Id10182_units) How long did (s)he have diarrhoea? | (Id10182_units)उसे कब तक बार-बार पतला टट्टी आता रहा? | (Id10182_units)मृत्यु से पहले उन्हें कितने समय तक दस्त रहे? |
| mr | Id10024 | (Id10024) Please indicate the year of death. | (Id10024) मृत व्यक्तीचा मृत्यू  कोणत्या वर्षी झाला? | (Id10024) कृपया मृत्यूचे वर्ष नमूद करा. |

## D. No change (the database already holds the confirmed text)

| Locale | Item | English | Now | Proposed |
| --- | --- | --- | --- | --- |
| mr | units_5/days | Days | दिवस | दिवस |
| mr | units_5/weeks | Weeks | आठवडे | आठवडे |
| mr | units_5/months | Months | महिने | महिने |
| mr | units_4/months | Months | महिने | महिने |
| mr | units_4/years | Years | वर्ष | वर्ष |
| mr | M_H_M_DK/minutes | Minutes | मिनिटे | मिनिटे |
| mr | M_H_M_DK/hours | Hours | तास | तास |
| ta | select_510/Heart_attack | Heart attack | மாரடைப்பு | மாரடைப்பு |

## Notes

- **kn `Id10024`**: the workbook text lacks its opening "(" ("Id10024) ..."); the proposal restores "(Id10024)" so it matches every other label.
- **hi `Id10182_units`**: the database text already asks a duration question, so the workbook defect (which quotes Id10181) is not in the database. The confirmed text is clearer ("दस्त") but changes working text.
- **mr `Id10024`**: the database already asks for the year of death. The confirmed text follows the English more closely ("कृपया ... नमूद करा").
- **mr units and M_H_M_DK rows (7) and ta Heart_attack**: the database is already correct; the defect was in the workbook the sites used.
- **Not checked**: the `hint` fields of these questions (for example ta `Id10414_b` has a hint that may need to match the corrected label).
- **kn is `in_review` (not active)**, so its edits do not reach users yet. hi, mr and ta are approved and active. Single edits through the translations editor do not demote an approved locale; only a bulk import does, so apply them one at a time through `update_string`.
- Several confirmed texts only repeat the suggested text (mr Heart_attack and Heart_problem, kn Suicide and `select_531/dk`); a native reader should still check them.
## Reviewer notes (site-signed-off; reviewer note)

Owner rule 2026-12-10: a translation received from a site counts as signed off. All 25 rows above stay as applied. The independent linguistic check made suggestions on six Hindi rows (Id10487, Id10334, Id10308, Id10182_units, Id10190_units, Id10317) and optional polish on others in kn, mr and ta. They are notes only. The six Hindi rows, with the full ODK XLSForm and DigitVA question text, are in `hindi_contested_rows_full_text.md`. Only Id10487 differs from the site text: the site text was cut off at "…" (its English reference was truncated), so it was completed from the full English without changing the site's wording.

## Owner decision, 2026-12-10 (Hindi contested rows)

Decided in the Linguist session: **Id10334, Id10308 and Id10182_units use the reviewer wording** (applied on dev; the site text is kept in the JSON as `site_text`). **Id10190_units and Id10317 keep the site text** (including "मृत्यु से पहले"). Id10487 stays as completed. This replaces the earlier note above that all six stay as the sites wrote them. The JSON `proposed` field now holds the final text, so the staging step applies it.
