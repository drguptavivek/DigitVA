/**
 * Runtime instrument assembled from the generated WHO contract plus the custom
 * medical-certificate attachment question required by this implementation.
 */
import generatedInstrument from "./generated/who-va-2022.instrument.json";

import {
  ALL_DIGITVA_EXTENSIONS,
  DORIS_SUPPORT_EXTENSION,
  EQUITY_EXTENSION,
  createConsentModeQuestion,
  createDigitVaExtension,
  createDorisSupportExtension,
  createEquityExtension,
  createInterviewOutcome,
  createVisitNote
} from "./digitva-extension.js";

import type { EquityChoiceSet } from "./digitva-extension.js";
import type { InstrumentDefinition, InstrumentQuestion, InstrumentSection } from "./types.js";

const generated = generatedInstrument as InstrumentDefinition;

const NOT_FUTURE = ". <= today()";
// Id10024 holds the death year as YYYY-01-01, so a plain date compare accepts
// every registration from that January on and never rejects the same year.
const NOT_BEFORE_DEATH =
  "if(selected(${Id10022}, 'yes'), string-length(${Id10023}) = 0 or . >= ${Id10023}, string-length(${Id10024}) = 0 or . >= ${Id10024})";

/**
 * Owner decision 2026-10-24 (digitva-xrqv): WHO's free-text place questions
 * keep their wording; DigitVA prepends a hint saying an address or place name
 * is wanted, not a category. WHO's own English hint stays after it (WHO has no
 * Hindi hint). Constraints and relevance are untouched.
 */
export const PLACE_ADDRESS_HINTS: Record<string, { en: string; hi: string }> = {
  Id10054: {
    en: "Write the name of the place of birth: village or town, and district. Do not write 'home' or 'hospital' here.",
    hi: "जन्म स्थान का नाम लिखें: गाँव या कस्बा और ज़िला। यहाँ 'घर' या 'अस्पताल' न लिखें।"
  },
  Id10055: {
    en: "Write the address of the usual residence: village/ward or town, district, state. It is filled in from the registration; correct it if it is wrong.",
    hi: "सामान्य निवास का पता लिखें: गाँव/वार्ड या कस्बा, ज़िला, राज्य। यह पंजीकरण से भरा गया है; गलत हो तो सुधार दें।"
  },
  Id10057: {
    en: "Write the address where the death happened: village/ward or town, district, state. Do not write 'home' or 'hospital' here — that is the next question.",
    hi: "मृत्यु जिस स्थान पर हुई उसका पता लिखें: गाँव/वार्ड या कस्बा, ज़िला, राज्य। यहाँ 'घर' या 'अस्पताल' न लिखें — वह अगला प्रश्न है।"
  },
  Id10072: {
    en: "Write the name of the place or office where the death was registered (town and district), not a category.",
    hi: "जिस स्थान या कार्यालय में मृत्यु पंजीकृत हुई उसका नाम लिखें (कस्बा और ज़िला), कोई श्रेणी नहीं।"
  }
};

/**
 * Owner decision 2026-10-23 (digitva-kkdb step 1): a tip under the typed
 * narrative that the keyboard's microphone can dictate it. The input itself
 * stays a plain multiline text field so the microphone is never disabled.
 */
export const NARRATIVE_VOICE_HINT = {
  en: "Tip: tap the microphone on your keyboard to dictate (Hindi or English).",
  hi: "सुझाव: बोलकर लिखने के लिए अपने कीबोर्ड पर माइक्रोफ़ोन दबाएँ (हिंदी या अंग्रेज़ी)।"
};

function withPlaceAddressHint(question: InstrumentQuestion): InstrumentQuestion {
  const added = PLACE_ADDRESS_HINTS[question.name]!;
  const en = question.hint.en ? `${added.en} ${question.hint.en}` : added.en;
  return { ...question, hint: { ...question.hint, en, hi: added.hi } };
}

// Birth, whichever way it was recorded. Each source is read only while its own
// gate holds, so an answer left over from an earlier branch is ignored.
const BIRTH_SOURCES = [
  { field: "Id10021", gate: "selected(${Id10020}, 'yes')" },
  {
    field: "dob_month_year",
    gate: "(selected(${Id10020}, 'no') or selected(${Id10020}, 'ref')) and selected(${dob_precision}, 'month_year')"
  },
  {
    field: "dob_year",
    gate: "(selected(${Id10020}, 'no') or selected(${Id10020}, 'ref')) and selected(${dob_precision}, 'year')"
  }
];
const birthTerms = (test: (field: string) => string) =>
  BIRTH_SOURCES.map(({ field, gate }) => `(not(${gate}) or string-length(\${${field}}) = 0 or ${test(field)})`).join(
    " and "
  );
// Id10024 is the death year as YYYY-01-01. The expression language has no year
// extraction, so "born in or before the death year" is "birth is before the
// next 1 January": 1 January plus 365 days, 366 in a leap year (the pattern
// covers 1904-2099, the range Id10024 allows).
const NEXT_NEW_YEAR =
  ". + if(regex(., '^(19|20)(0[48]|[2468][048]|[13579][26])-|^2000-'), 366, 365)";
const YEAR_NOT_BEFORE_BIRTH = birthTerms((field) => `\${${field}} < ${NEXT_NEW_YEAR}`);
const DATE_NOT_BEFORE_BIRTH = birthTerms((field) => `. >= \${${field}}`);

/**
 * Owner rule 2026-10-24 (digitva-08bj): the year of death (Id10024) is not
 * before the year of birth; the same year is valid (infant and neonatal deaths
 * fall in the birth year). Id10023_b, the exact death date asked when the full
 * birth date is not known, is not before the partial birth date. Id10023_a
 * already has WHO's "on or after Id10021". Always on, so the server's
 * re-derivation enforces it too.
 */
function withDeathBirthChecks(question: InstrumentQuestion): InstrumentQuestion {
  const isYear = question.name === "Id10024";
  const base = question.constraint?.source ?? NOT_FUTURE;
  const constraint = { source: `${base} and ${isYear ? YEAR_NOT_BEFORE_BIRTH : DATE_NOT_BEFORE_BIRTH}` };
  const message = isYear
    ? {
        en: "The year of death cannot be before the year of birth.",
        hi: "मृत्यु का वर्ष जन्म के वर्ष से पहले का नहीं हो सकता।"
      }
    : {
        en: "The date of death cannot be before the date of birth.",
        hi: "मृत्यु की तारीख जन्म की तारीख से पहले की नहीं हो सकती।"
      };
  // The new check names itself; any other failure keeps the field's own message.
  const constraintReasons = [
    { constraint: { source: isYear ? YEAR_NOT_BEFORE_BIRTH : DATE_NOT_BEFORE_BIRTH }, message }
  ];
  return {
    ...question,
    constraint,
    constraintReasons,
    ...(question.validation ? { validation: { ...question.validation, constraint } } : {})
  };
}

/**
 * digitva-x2qo (owner 2026-12-10, 2026-12-12): the longest the deceased can
 * have lived, in days. Exact dates give WHO's own ageInDays plus one day (a
 * respondent may count the day of birth; owner 2026-12-12); otherwise the
 * typed age, read only on the branch still selected, as the end of its unit
 * (2 months typed is under 3 months), so a borderline duration is never
 * refused. Empty when neither is known: the check is then skipped.
 */
export const AGE_DAYS_MAX = "digitva_age_days_max";
const AGE_DAYS_MAX_CALCULATION =
  "if(${ageInDays} >= 0, ${ageInDays} + 1, " +
  "if(selected(${age_group}, 'neonate'), ${age_neonate_days}, " +
  "if(selected(${age_group}, 'adult'), (${age_adult} + 1) * 365.25 - 1, " +
  "if(selected(${age_group}, 'child') and selected(${age_child_unit}, 'days'), ${age_child_days}, " +
  "if(selected(${age_group}, 'child') and selected(${age_child_unit}, 'months'), (${age_child_months} + 1) * 30.4375 - 1, " +
  "if(selected(${age_group}, 'child') and selected(${age_child_unit}, 'years'), (${age_child_years} + 1) * 365.25 - 1, " +
  "''))))))";

/**
 * Duration in days at the shortest a unit can be: 28 days a month (February),
 * 365 a year, so a duration that could be true is never refused.
 */
const MONTHS = "28";
const YEARS = "365";
const unitDays = (unitField: string) =>
  `if(selected(\${${unitField}}, 'years'), ${YEARS}, ${MONTHS})`;
/** `days` is the expression giving the duration in days; true when the age is unknown. */
const notOverAge = (days: string) =>
  `not(\${${AGE_DAYS_MAX}} >= 0) or ${days} <= \${${AGE_DAYS_MAX}}`;

// Linguist-supplied hi, kn, mr, ta; bn, ml, or and kha fall back to English
// until a native check.
const DURATION_OVER_AGE = {
  en: "The duration is longer than the deceased lived (it exceeds the age at death).",
  hi: "अवधि मृतक के जीवित रहने की अवधि से ज़्यादा है (यह मृत्यु के समय की आयु से अधिक है)।",
  kn: "ನಮೂದಿಸಿದ ಅವಧಿ ಮೃತರು ಬದುಕಿದ್ದ ಅವಧಿಗಿಂತ ಹೆಚ್ಚಾಗಿದೆ (ಸಾವಿನ ಸಮಯದ ವಯಸ್ಸನ್ನು ಮೀರಿದೆ).",
  mr: "कालावधी मृत व्यक्ती जगल्याच्या कालावधीपेक्षा जास्त आहे (तो मृत्यूच्या वेळच्या वयापेक्षा जास्त आहे).",
  ta: "காலஅளவு இறந்தவர் வாழ்ந்த காலத்தை விட அதிகமாக உள்ளது (இறக்கும் போது இருந்த வயதை விட அதிகம்)."
};
const YEARS_UNDER_ONE = {
  en: "This is longer than the deceased has lived. For a child under 1 year, give the duration in days or months.",
  hi: "यह अवधि मृतक की उम्र से ज़्यादा है। 1 साल से कम उम्र के बच्चे के लिए अवधि दिनों या महीनों में दर्ज करें।",
  kn: "ಇದು ಮೃತರು ಬದುಕಿದ್ದ ಅವಧಿಗಿಂತ ಹೆಚ್ಚು. 1 ವರ್ಷಕ್ಕಿಂತ ಕಡಿಮೆ ವಯಸ್ಸಿನ ಮಗುವಿಗೆ, ಅವಧಿಯನ್ನು ದಿನಗಳಲ್ಲಿ ಅಥವಾ ತಿಂಗಳುಗಳಲ್ಲಿ ನಮೂದಿಸಿ.",
  mr: "हा कालावधी मृत व्यक्तीच्या वयापेक्षा जास्त आहे. 1 वर्षापेक्षा लहान बाळासाठी कालावधी दिवसांत किंवा महिन्यांत नोंदवा.",
  ta: "இது இறந்தவர் வாழ்ந்த காலத்தை விட அதிகம். 1 வயதுக்குக் குறைவான குழந்தைக்கு, காலத்தை நாட்களில் அல்லது மாதங்களில் உள்ளிடவும்."
};

/** WHO's "99 = don't know, 88 = refused" day counts keep their codes. */
const withCodes = (check: string) => `. = 88 or . = 99 or (${check})`;
const IN_DAYS = notOverAge(".");
const IN_MONTHS = notOverAge(`. * ${MONTHS}`);
const IN_YEARS = notOverAge(`. * ${YEARS}`);

/** Every duration the check covers, field -> check (the policy row gives the reasons). */
const DURATION_CHECKS: Record<string, string> = {
  ...Object.fromEntries(
    [
      "Id10120_1", "Id10148_b", "Id10154_a", "Id10161_1", "Id10167_b", "Id10182_a", "Id10184_b", "Id10197_a",
      "Id10201_a", "Id10205_a", "Id10209_a", "Id10216_b", "Id10232_a", "Id10248_a", "Id10250_a", "Id10262_a",
      "Id10266_a", "Id10274_b"
    ].map((name) => [name, IN_DAYS])
  ),
  Id10176: withCodes(IN_DAYS),
  Id10234: withCodes(IN_DAYS),
  ...Object.fromEntries(
    [
      "Id10121", "Id10148_c", "Id10154_b", "Id10162", "Id10167_c", "Id10182_b", "Id10184_c", "Id10198", "Id10202",
      "Id10206", "Id10209_b", "Id10232_b", "Id10248_b", "Id10250_b", "Id10262_b", "Id10266_b", "Id10274_c"
    ].map((name) => [name, IN_MONTHS])
  ),
  Id10122: IN_YEARS,
  Id10163: IN_YEARS,
  Id10413_d: notOverAge(`. * ${unitDays("Id10413_a")}`),
  Id10414_d: notOverAge(`. * ${unitDays("Id10414_a")}`),
  // The number is asked before its unit, so the unit carries the check.
  doris_surgery_when_unit: `string-length(\${doris_surgery_when}) = 0 or ${notOverAge(
    `\${doris_surgery_when} * if(selected(., 'years'), ${YEARS}, if(selected(., 'months'), ${MONTHS}, if(selected(., 'weeks'), 7, 1)))`
  )}`,
  // Social-autopsy steps: days only; their hours and minutes are an open gap (policy row).
  ...Object.fromEntries(
    [13, 14, 15, 16, 17, 18, 19].map((n) => [`sa${n}`, `not(selected(\${sa_tu${n}}, 'days')) or ${IN_DAYS}`])
  ),
  id10120_unit: `not(selected(., 'years')) or ${notOverAge(YEARS)}`,
  id10161_unit: `not(selected(., 'years')) or ${notOverAge(YEARS)}`
};
const UNIT_CHECKS = new Set(["id10120_unit", "id10161_unit"]);

/** Adds the duration-not-over-age check to the field's own constraint (as withDeathBirthChecks). */
function withDurationAgeCheck(question: InstrumentQuestion): InstrumentQuestion {
  const check = DURATION_CHECKS[question.name]!;
  const message = UNIT_CHECKS.has(question.name) ? YEARS_UNDER_ONE : DURATION_OVER_AGE;
  const base = question.constraint?.source;
  const constraint = { source: base ? `(${base}) and (${check})` : check };
  return {
    ...question,
    constraint,
    constraintReasons: [...(question.constraintReasons ?? []), { constraint: { source: check }, message }],
    ...(question.validation ? { validation: { ...question.validation, constraint } } : {})
  };
}

function ageDaysMaxCalculation(anchor: InstrumentQuestion, order: number): InstrumentQuestion {
  return {
    name: AGE_DAYS_MAX,
    order,
    sourceRow: 0,
    sourceType: "calculate",
    dataType: "calculated",
    control: "calculated",
    // Never shown; an empty label keeps it out of the translation reference.
    label: {},
    hint: {},
    guidance: {},
    required: false,
    readOnly: false,
    constraintMessage: {},
    sectionPath: [...anchor.sectionPath],
    ageGroup: "ALL",
    calculation: { source: AGE_DAYS_MAX_CALCULATION }
  };
}

/**
 * Owner rule 2026-10-24: the registration date is neither in the future nor
 * before the death (the day when known, else only the year). Always on, so the
 * server's re-derivation enforces it too.
 */
function withRegistrationDateChecks(question: InstrumentQuestion): InstrumentQuestion {
  const constraint = { source: `${NOT_FUTURE} and ${NOT_BEFORE_DEATH}` };
  const constraintMessage = { en: "Date of registration cannot be before the date of death." };
  return {
    ...question,
    constraint,
    constraintMessage,
    constraintReasons: [
      {
        constraint: { source: NOT_FUTURE },
        message: {
          en: "Date of registration cannot be in the future.",
          hi: "पंजीकरण की तारीख भविष्य में नहीं हो सकती।"
        }
      },
      {
        constraint: { source: NOT_BEFORE_DEATH },
        message: {
          en: constraintMessage.en,
          hi: "पंजीकरण की तारीख मृत्यु की तारीख से पहले की नहीं हो सकती।"
        }
      }
    ],
    ...(question.validation ? { validation: { ...question.validation, constraint, constraintMessage } } : {})
  };
}

/**
 * Compose the WHO VA 2022 instrument plus DigitVA's own additions, gating
 * each layer's questions on the extension names a project has enabled (see
 * docs/policy/va-form-project-configuration.md). `digitva_core` content —
 * the medical-certificate upload, the consent-mode question and the closing
 * `interview_outcome` — is always
 * included: it does not depend on `enabledExtensions`.
 *
 * `options.whoOverrides: false` disables only the WHO-question tightening
 * contributed by `doris_support_whova_2022` while still adding the extension
 * questions. The mandatory DigitVA core override for Id10476 remains applied
 * in either mode. Only the server artifact
 * (tooling/who-va-2022/build-server-instrument.mjs) uses this option: its
 * re-derivation keeps WHO's own, looser rules for the DORIS-tightened
 * questions (see `withDorisSupport`).
 *
 * `options.equityChoiceSet` picks the `equity` layer's country choice set
 * (default `india`; see `EquityChoiceSet`).
 */
export function createWhoVa2022Instrument(
  enabledExtensions: ReadonlySet<string> | ReadonlyArray<string>,
  options: { whoOverrides?: boolean; equityChoiceSet?: EquityChoiceSet } = {}
): InstrumentDefinition {
  const enabled = enabledExtensions instanceof Set ? enabledExtensions : new Set(enabledExtensions);

  const medicalCertificateAnchorIndex = generated.questions.findIndex(
    (question) => question.name === "Id10473"
  );
  if (medicalCertificateAnchorIndex < 0) {
    throw new Error("Cannot add the medical-certificate upload because Id10473 is missing");
  }
  const medicalCertificateAnchor = generated.questions[medicalCertificateAnchorIndex]!;
  const medicalCertificateUpload: InstrumentQuestion = {
    name: "custom_medical_certificate_upload",
    order: medicalCertificateAnchor.order + 1,
    sourceRow: 0,
    sourceType: "custom-attachment",
    dataType: "attachment",
    control: "file",
    label: { en: "Upload medical certificate (image or PDF)" },
    hint: { en: "Choose a JPEG or PNG image, or a PDF document." },
    guidance: {},
    required: false,
    readOnly: false,
    appearance: "image-or-pdf",
    constraintMessage: {},
    sectionPath: [...medicalCertificateAnchor.sectionPath],
    ...(medicalCertificateAnchor.ageGroup ? { ageGroup: medicalCertificateAnchor.ageGroup } : {}),
    ...(medicalCertificateAnchor.relevant ? { relevant: medicalCertificateAnchor.relevant } : {})
  };

  const withCertificate: InstrumentQuestion[] = [
    ...generated.questions.slice(0, medicalCertificateAnchorIndex + 1),
    medicalCertificateUpload,
    ...generated.questions.slice(medicalCertificateAnchorIndex + 1)
  ];

  // Every DigitVA-added question from here on is numbered out of this same
  // high range, past every WHO question's and section's own order, so it can
  // never collide with one of them. `anchor.order + 1` (as used just above
  // for the medical-certificate upload) only works where the generated
  // instrument happens to leave a gap after the anchor; Id10013 has none
  // (Id10011 already sits at Id10013.order + 1), so the consent-mode question
  // and everything createDigitVaExtension adds is numbered from here instead.
  // Array position, not `.order`, is what the UI and this file's own splicing
  // use to place a question, so this renumbering does not move anything.
  const maxOrder = Math.max(
    ...withCertificate.map((question) => question.order),
    ...generated.sections.map((s) => s.order)
  );

  // digitva_core: the consent-mode question follows the consent question
  // itself (Id10013) and is relevant only once consent was given.
  const consentAnchorIndex = withCertificate.findIndex((question) => question.name === "Id10013");
  if (consentAnchorIndex < 0) {
    throw new Error("Cannot add the DigitVA consent-mode question because Id10013 is missing");
  }
  const consentModeOrder = maxOrder + 1;
  const consentAnchor = withCertificate[consentAnchorIndex]!;
  const consentModeQuestion = createConsentModeQuestion(consentModeOrder, [...consentAnchor.sectionPath]);
  const withConsentMode: InstrumentQuestion[] = [
    ...withCertificate.slice(0, consentAnchorIndex + 1),
    consentModeQuestion,
    ...withCertificate.slice(consentAnchorIndex + 1)
  ];

  // DigitVA collects both the optional audio and the required multiline
  // narrative: the text must remain visible even when audio was saved.
  const withDigitvaCore: InstrumentQuestion[] = withConsentMode.map((question) => {
    if (question.name === "Id10476") {
      const alwaysVisibleQuestion = { ...question };
      delete alwaysVisibleQuestion.relevant;
      const en = question.hint.en ? `${NARRATIVE_VOICE_HINT.en} ${question.hint.en}` : NARRATIVE_VOICE_HINT.en;
      const hi = question.hint.hi ? `${NARRATIVE_VOICE_HINT.hi} ${question.hint.hi}` : NARRATIVE_VOICE_HINT.hi;
      return { ...alwaysVisibleQuestion, hint: { ...question.hint, en, hi } };
    }
    if (question.name === "Id10476_audio") return { ...question, hint: {} };
    // Owner decision 2026-10-23: new interviews start with Id10051 "yes" (so
    // the questions it gates stay asked) and ethnicity "-". The session
    // applies a literal defaultValue only when the key is absent.
    if (question.name === "Id10051") return { ...question, defaultValue: "yes" };
    if (question.name === "Id10053") return { ...question, defaultValue: "-" };
    if (question.name === "Id10071") return withRegistrationDateChecks(question);
    if (question.name === "Id10024" || question.name === "Id10023_b") return withDeathBirthChecks(question);
    if (question.name in PLACE_ADDRESS_HINTS) return withPlaceAddressHint(question);
    // Owner decision 2026-11-05: the interviewer answers the season question
    // (Id10004), so WHO's red "completed by the central office" hint is
    // removed (en and hi). WHO's label and guidance stay verbatim.
    if (question.name === "Id10004") return { ...question, hint: {} };
    return question;
  });

  // DigitVA extension (vendored copy, see src/digitva-extension.ts): the
  // narration language and narrative image follow the narrative text (Id10476);
  // the document images form a new section after the medical certificate.
  const narrativeAnchorIndex = withDigitvaCore.findIndex((question) => question.name === "Id10476");
  if (narrativeAnchorIndex < 0) {
    throw new Error("Cannot add the DigitVA narration fields because Id10476 is missing");
  }
  const narrativeAnchor = withDigitvaCore[narrativeAnchorIndex]!;
  const lastSection = generated.sections[generated.sections.length - 1]!;
  // ABHA identifiers follow the deceased's surname (Id10018).
  const deceasedAnchorIndex = withDigitvaCore.findIndex((question) => question.name === "Id10018");
  if (deceasedAnchorIndex < 0) {
    throw new Error("Cannot add the DigitVA ABHA fields because Id10018 is missing");
  }
  const deceasedAnchor = withDigitvaCore[deceasedAnchorIndex]!;
  // Numbered starting after consent_mode's own order (consentModeOrder), not
  // maxOrder itself, so createDigitVaExtension's first question does not
  // reuse consent_mode's number.
  const digitva = createDigitVaExtension(
    consentModeOrder,
    narrativeAnchor.sectionPath,
    lastSection.parent ?? lastSection.name,
    deceasedAnchor.sectionPath,
    enabled
  );

  const withDeceased: InstrumentQuestion[] = [
    ...withDigitvaCore.slice(0, deceasedAnchorIndex + 1),
    ...digitva.deceasedQuestions,
    ...withDigitvaCore.slice(deceasedAnchorIndex + 1)
  ];
  const narrativeIndex = withDeceased.findIndex((question) => question.name === "Id10476");

  const sections = [...generated.sections, ...digitva.sections];
  const questions = [
    ...withDeceased.slice(0, narrativeIndex + 1),
    ...digitva.narrativeQuestions,
    ...withDeceased.slice(narrativeIndex + 1),
    ...digitva.documentQuestions,
    ...digitva.socialAutopsyQuestions
  ];

  const withEquity = enabled.has(EQUITY_EXTENSION)
    ? withEquityLayer(questions, sections, options.equityChoiceSet ?? "india")
    : questions;
  const composed = enabled.has(DORIS_SUPPORT_EXTENSION)
    ? withDorisSupport(withEquity, sections, options.whoOverrides ?? true)
    : withEquity;

  // digitva_core (digitva-x2qo): durations not over the age. After every
  // layer, so the DORIS and social-autopsy fields exist; the calc sits after
  // WHO's own age calcs, which calculations read in array order.
  const ageDaysMaxOrder = Math.max(...composed.map((q) => q.order), ...sections.map((s) => s.order)) + 1;
  const withAgeChecks = composed.flatMap((question) => {
    if (question.name === "ageInDaysNeonate") return [question, ageDaysMaxCalculation(question, ageDaysMaxOrder)];
    return question.name in DURATION_CHECKS ? [withDurationAgeCheck(question)] : [question];
  });

  // digitva_core: interview_outcome closes the form, after WHO's closing note
  // and every layer, numbered past everything so its section sorts last.
  // The visit note (identity-less refusals only) sits just before it.
  const visitNote = createVisitNote(
    Math.max(...withAgeChecks.map((q) => q.order), ...sections.map((s) => s.order))
  );
  const outcome = createInterviewOutcome(
    Math.max(...visitNote.questions.map((q) => q.order))
  );
  return {
    ...generated,
    sections: [...sections, visitNote.section, outcome.section],
    questions: [...withAgeChecks, ...visitNote.questions, outcome.question]
  };
}

/**
 * Splice the `equity` questions in after their anchors (see
 * `createEquityExtension`), numbered past every order already used, as the
 * other layers are.
 */
function withEquityLayer(
  questions: InstrumentQuestion[],
  sections: InstrumentSection[],
  choiceSet: EquityChoiceSet
): InstrumentQuestion[] {
  const byName = new Map(questions.map((question) => [question.name, question]));
  const maxOrder = Math.max(...questions.map((q) => q.order), ...sections.map((s) => s.order));
  const equity = createEquityExtension(
    maxOrder,
    (anchor) => {
      const question = byName.get(anchor);
      if (!question) throw new Error(`Cannot add the equity questions because ${anchor} is missing`);
      return [...question.sectionPath];
    },
    choiceSet
  );
  return questions.flatMap((question) => [question, ...(equity.after[question.name] ?? [])]);
}

/**
 * Splice the `doris_support_whova_2022` questions in after their anchors and,
 * with `whoOverrides`, apply its changes to WHO questions (Id10366's grams
 * check, Id10308 required, Id10340's relevance). Numbered past every order
 * already used, as the other layers are.
 *
 * Without `whoOverrides` the DORIS-touched WHO questions stay as WHO wrote
 * them; the mandatory DigitVA Id10476 override is independent of this flag.
 * The server's re-derivation uses that shape and still accepts everything the
 * web form collects: A10's Id10340 relevance is a subset of WHO's
 * (tests/digitva-extension-layers), so no Id10340 answer is stripped;
 * WHO's Id10366 constraint admits every weight A2's does; and the server
 * checks relevance and constraints, not `required` (A9).
 */
function withDorisSupport(
  questions: InstrumentQuestion[],
  sections: InstrumentSection[],
  whoOverrides: boolean
): InstrumentQuestion[] {
  const byName = new Map(questions.map((question) => [question.name, question]));
  const maxOrder = Math.max(...questions.map((q) => q.order), ...sections.map((s) => s.order));
  const support = createDorisSupportExtension(maxOrder, (anchor) => {
    const question = byName.get(anchor);
    if (!question) throw new Error(`Cannot add the DORIS support questions because ${anchor} is missing`);
    return [...question.sectionPath];
  });
  return questions.flatMap((question) => {
    const override = whoOverrides ? support.overrides[question.name] : undefined;
    return [override ? override(question) : question, ...(support.after[question.name] ?? [])];
  });
}

/**
 * Backward-compatible default: every DigitVA layer on. Existing importers
 * (the web component, the instrument loader, the whole vendor test suite)
 * depend on this all-on shape and keep working unchanged.
 */
export const whoVa2022Instrument: InstrumentDefinition = createWhoVa2022Instrument(ALL_DIGITVA_EXTENSIONS);
