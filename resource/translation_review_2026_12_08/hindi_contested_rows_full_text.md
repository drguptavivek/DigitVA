---
title: Contested Hindi corrections, full question text (ODK XLSForm and DigitVA)
doc_type: review
status: active
owner: engineering
last_updated: 2026-12-10
---

# Contested Hindi rows: full question text

Only the six rows where the linguistic check disagreed with the site text. The ODK XLSForm English (docs/kb/WHO_VA_2022_Docs/whova2022_xls_form_for_odk.xlsx) and the DigitVA English are identical for all six. "Hindi live" is what the dev database holds now. Owner rule 2026-12-10, "translation received means signed off": the site text is **site-signed-off** and stays for Id10487, Id10190_units and Id10317. For Id10334, Id10308 and Id10182_units the owner decided (2026-12-10, see the last section) to use the reviewer wording instead; it is applied on dev, and the site text it replaced is shown as "Site text (replaced)". For Id10190_units and Id10317 the reviewer wording is only a **reviewer note**, not applied.

## Id10487

- **Full English (ODK XLSForm and DigitVA):** (Id10487) In the two weeks before death, did (s)he live with, visit, or care for someone who had any COVID-19 symptoms or a positive COVID-19 test?
- **ODK type / answers:** select_one YES_NO_DK_REF: yes = Yes, no = No, dk = Doesn't know, ref = Refused to answer
- **English hint:** COVID-19 symptoms include fever, difficulty breathing, cough, extreme fatigue, and changes in sense of smell or taste. In case of neonates or young children, please omit “care for”.
- **Hindi live:** (Id10487) मृत्यु से पहले के दो हफ़्तों में, क्या वे किसी ऐसे व्यक्ति के साथ रहे, उनसे मिलने गए या उनकी देखभाल की, जिसमें COVID-19 का कोई लक्षण था या जिसकी COVID-19 जाँच पॉज़िटिव आई थी?
- **Note:** completed by us; the site text was cut off, so this is the full English translated in the sites' wording (applied)
- **Why:** Matches the full English now. Reviewer would use उससे/उसकी for the other person, optional.

## Id10334

- **Full English (ODK XLSForm and DigitVA):** (Id10334) Did she have a pregnancy that ended in an abortion or miscarriage within 6 weeks before her death?
- **ODK type / answers:** select_one YES_NO_DK_REF: yes = Yes, no = No, dk = Doesn't know, ref = Refused to answer
- **Hindi live (reviewer wording, owner decision):** (Id10334) क्या मृत्यु से पहले के 6 हफ़्तों के अंदर उसकी कोई गर्भावस्था गर्भपात या मिसकैरेज में खत्म हुई थी?
- **Site text (replaced):** (Id10334) क्या उनकी मृत्यु से 6 हफ़्ते पहले उन्हें कोई ऐसी प्रेगनेंसी थी जो गर्भपात या मिसकैरेज पर खत्म हुई?
- **Why:** Site wording can read as "a pregnancy 6 weeks before death" and uses the plural honorific; reviewer wording keeps "ended within the 6 weeks before death".

## Id10308

- **Full English (ODK XLSForm and DigitVA):** (Id10308) Did she die less than 1 year after delivery, abortion or miscarriage?
- **ODK type / answers:** select_one YES_NO_DK_REF: yes = Yes, no = No, dk = Doesn't know, ref = Refused to answer
- **Hindi live (reviewer wording, owner decision):** (Id10308) क्या डिलीवरी, गर्भपात या मिसकैरेज के बाद 1 साल से कम समय में उसकी मृत्यु हो गई?
- **Site text (replaced):** (Id10308) क्या डिलीवरी, अबॉर्शन या मिसकैरेज के 1 साल के अंदर उनकी मृत्यु हो गई?
- **Why:** Site text drops "after" and "less than"; अबॉर्शन vs गर्भपात used elsewhere.

## Id10182_units

- **Full English (ODK XLSForm and DigitVA):** (Id10182_units) How long did (s)he have diarrhoea?
- **ODK type / answers:** select_one units_2: days = Days, months = Months, DK = Doesn't know, ref = Refused to answer
- **English hint:** If the respondent is unable to answer, prompt: Did the diarrhoea last for less than 2 weeks (interviewer to enter 13 days); between two to four weeks (interviewer to enter 15 days); or for more than 4 weeks (interviewer to enter 29 days)?
- **Companion fields (ODK):** Id10182_a "[Enter how long (s)he have diarrhoea in days]" (0 to 30), Id10182_b "... in months" (1 to 60); Id10182 (calculate) "For how many days did (s)he have diarrhoea?"
- **Hindi live (reviewer wording, owner decision):** (Id10182_units) उसे कितने समय तक दस्त रहे?
- **Site text (replaced):** (Id10182_units)मृत्यु से पहले उन्हें कितने समय तक दस्त रहे?
- **Why:** English has no "before death". Note the companion questions Id10182/_a/_b in Hindi say "बार-बार पतला टट्टी", the site text says "दस्त": pick one term for the group.

## Id10190_units

- **Full English (ODK XLSForm and DigitVA):** (Id10190_units) For how long did (s)he vomit?
- **ODK type / answers:** select_one units_2: days = Days, months = Months, DK = Doesn't know, ref = Refused to answer
- **English hint:** If the respondent is unable to answer, prompt: Did s(h)e vomit for less than 3 days (interviewer to enter 2 days), or for more than 3 days (interviewer to enter 4 days)? Enter 1 unit only: 0-30 days or 1-60 months. Less than 1 day or 24 hours = 0 days; 1 week = 7 days.
- **Companion fields (ODK):** Id10190_a "[Enter how long before death(s)he vomited in days]" (0 to 30), Id10190_b "... in months" (1 to 60)
- **Hindi live:** (Id10190_units) मृत्यु से पहले उसने कितने समय तक उल्टी की?
- **Reviewer note (not applied):** (Id10190_units) उसने कितने समय तक उल्टी की?
- **Why:** English of this unit question has no "before death", BUT its companions Id10190_a/_b in English say "how long before death (s)he vomited". So the site's "मृत्यु से पहले" matches the companions; decide whether to keep it.

## Id10317

- **Full English (ODK XLSForm and DigitVA):** (Id10317) How many babies was she pregnant with?
- **ODK type / answers:** select_one select_533: singleton = singleton, twins = twins, triplets = triplets or more, dk = Don’t know, ref = Refused to answer
- **Hindi live:** (Id10317) मृत्यु से पहले उसके गर्भ में कितने बच्चे थे?
- **Reviewer note (not applied):** (Id10317) उसके गर्भ में कितने बच्चे थे?
- **Why:** English has no "before death"; site text adds it, which blurs the time point.

## Owner decision, 2026-12-10 (Hindi contested rows)

Decided in the Linguist session: **Id10334, Id10308 and Id10182_units use the reviewer wording** (applied on dev; the site text is kept in the JSON as `site_text`). **Id10190_units and Id10317 keep the site text** (including "मृत्यु से पहले"). Id10487 stays as completed. This replaced the earlier rule that all six stay as the sites wrote them. The JSON `proposed` field now holds the final text, so the staging step applies it.
