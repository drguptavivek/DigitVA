/**
 * Canonical answer and submission validation, relevance evaluation, and
 * calculated-field normalization for the canonical instrument contract.
 */
import { evaluateExpression } from "./expression.js";
import { getCompiledExpressionAst } from "./instrument-model.js";
import { getInstrumentRuntimeIndex } from "./instrument-index.js";
import type {
  AnswerValue,
  InstrumentDefinition,
  InstrumentQuestion,
  InstrumentSection,
  SubmissionData,
  SubmissionValidationResult,
  ValidationIssue
} from "../types.js";
import { ENGLISH_UI_MESSAGES, localizeText, type WhoVaUiMessages } from "../i18n.js";
import { isValidIsoDate } from "../date.js";
import { WHO_VA_FORM_VERSION } from "../version.js";

const expressionAst = getCompiledExpressionAst;

function isEmpty(value: unknown): boolean {
  return value == null || value === "" || (Array.isArray(value) && value.length === 0);
}

function message(
  question: InstrumentQuestion,
  locale: string,
  fallback: string,
  data: SubmissionData,
  value: AnswerValue
): string {
  const reason = question.constraintReasons?.find(
    (candidate) => !evaluateExpression(expressionAst(candidate.constraint), data, { currentValue: value })
  );
  return localizeText(reason ? reason.message : question.constraintMessage, locale, fallback);
}

function validationLabel(question: InstrumentQuestion, locale: string): string {
  return localizeText(question.label, locale, question.name).replace(/\[([^\]]+)\]/g, "$1");
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value != null && !Array.isArray(value);
}

function isNonEmptyString(value: unknown): value is string {
  return typeof value === "string" && value.trim().length > 0;
}

/** Canonical stored time, matching ODK: `HH:MM` with optional seconds. */
const ISO_TIME_PATTERN = /^([01]\d|2[0-3]):[0-5]\d(:[0-5]\d)?$/;

/**
 * ODK stores a geopoint as "latitude longitude altitude accuracy". Altitude and
 * accuracy are optional in practice, so two to four numbers are accepted, with
 * latitude and longitude checked against their real ranges.
 */
function isValidGeopoint(value: unknown): boolean {
  if (typeof value !== "string") return false;
  const parts = value.trim().split(/\s+/);
  if (parts.length < 2 || parts.length > 4) return false;
  const numbers = parts.map(Number);
  if (numbers.some((part) => !Number.isFinite(part))) return false;
  const latitude = numbers[0];
  const longitude = numbers[1];
  // The length check above guarantees both are present; the compiler cannot
  // see that through an index, so state it rather than assert it away.
  if (latitude === undefined || longitude === undefined) return false;
  return latitude >= -90 && latitude <= 90 && longitude >= -180 && longitude <= 180;
}

function typeIsValid(question: InstrumentQuestion, value: unknown): boolean {
  switch (question.dataType) {
    case "string":
      return typeof value === "string";
    case "number":
      return typeof value === "number" && Number.isFinite(value) && Number.isInteger(value);
    case "decimal":
      return typeof value === "number" && Number.isFinite(value);
    case "boolean":
      return typeof value === "boolean";
    case "date":
      return isValidIsoDate(value);
    case "time":
      return typeof value === "string" && ISO_TIME_PATTERN.test(value);
    case "geopoint":
      return isValidGeopoint(value);
    case "dateTime":
      return typeof value === "string" && !Number.isNaN(Date.parse(value));
    case "string[]":
      return Array.isArray(value) && value.every((item) => typeof item === "string");
    case "attachment":
      return isNonEmptyString(value) || (isRecord(value) && isNonEmptyString(value.uri));
    case "audit":
      return (
        isRecord(value) &&
        isNonEmptyString(value.startedAt) &&
        /^\d{4}-\d{2}-\d{2}T/.test(value.startedAt) &&
        !Number.isNaN(Date.parse(value.startedAt))
      );
    case "calculated":
    case "none":
      return true;
  }
}

export function getQuestion(instrument: InstrumentDefinition, name: string): InstrumentQuestion {
  const question = getInstrumentRuntimeIndex(instrument).questionsByName.get(name);
  if (!question) throw new Error(`Unknown question '${name}'`);
  return question;
}

export function applyCalculations(instrument: InstrumentDefinition, data: SubmissionData): SubmissionData {
  const calculated: SubmissionData = { ...data };
  for (const question of getInstrumentRuntimeIndex(instrument).calculatedQuestions) {
    if (!question.calculation) continue;
    calculated[question.name] = evaluateExpression(
      expressionAst(question.calculation),
      calculated
    ) as AnswerValue;
  }
  return calculated;
}

export function isQuestionRelevant(
  instrument: InstrumentDefinition,
  question: InstrumentQuestion,
  data: SubmissionData
): boolean {
  const calculated = applyCalculations(instrument, data);
  return isQuestionRelevantWithCalculatedData(instrument, question, calculated);
}

/**
 * Sections judged on every recorded answer, hidden ones included. The visit note
 * (digitva-extension.ts DIGITVA_VISIT_NOTE_SECTION) reads the identity a register case prefilled inside
 * WHO's `consented` group, hidden once consent is no. Named here, not flagged in the definition: phones
 * keep definitions served before this rule, and drafts keep the version they started on.
 */
export const SECTIONS_READING_HIDDEN_ANSWERS: ReadonlySet<string> = new Set(["digitva_visit_note"]);

function readsHiddenAnswers(sectionPath: readonly string[]): boolean {
  return sectionPath.some((name) => SECTIONS_READING_HIDDEN_ANSWERS.has(name));
}

function holdsOn(
  instrument: InstrumentDefinition,
  question: InstrumentQuestion,
  calculated: SubmissionData,
  view: SubmissionData,
  viewSectionMemo: Map<string, boolean>
): boolean {
  const { sectionsByName } = getInstrumentRuntimeIndex(instrument);
  const raw = readsHiddenAnswers(question.sectionPath);
  const data = raw ? calculated : view;
  const sectionMemo = raw ? new Map<string, boolean>() : viewSectionMemo;
  for (const sectionName of question.sectionPath) {
    let holds = sectionMemo.get(sectionName);
    if (holds === undefined) {
      const section = sectionsByName.get(sectionName);
      holds = !section?.relevant || !!evaluateExpression(expressionAst(section.relevant), data);
      sectionMemo.set(sectionName, holds);
    }
    if (!holds) return false;
  }
  return !question.relevant || !!evaluateExpression(expressionAst(question.relevant), data);
}

const relevanceViews = new WeakMap<InstrumentDefinition, WeakMap<SubmissionData, SubmissionData>>();

/**
 * The data skip logic reads: `calculated` without the answers to questions that are hidden, resolved to a
 * fixed point and with calculations recomputed, as the server strips a submission
 * (app/services/web_form_relevance_service.py strip_irrelevant_answers). A hidden answer stays in the draft
 * (switching back restores it) but must not decide what else is shown: Id10077 changed from "yes" to "dk"
 * hides Id10077_a, whose stale "less" would otherwise keep hiding the illness history. An evaluation error
 * keeps the answer, as on the server. Cached per data object: callers never mutate data after asking.
 * The sections in SECTIONS_READING_HIDDEN_ANSWERS are judged on `calculated` instead.
 *
 * Each pass judges every answer against the previous pass's view and rebuilds the view from all the answers
 * minus that pass's hidden set, until the set stops changing (JavaRosa's reading: a hidden node is blank, and
 * only what is hidden at the fixed point is dropped). Removing for good in a pass judged on stale data would
 * lose answers: Id10077 "yes" -> "less" -> "no" leaves Id10077_a "less", which in the first pass also hides
 * Id10296 ("not less"); Id10296 shows once Id10077_a reads blank, so it, and what reads it, must stay. The
 * relevance graph has no cycles, so each pass settles one more level. The bound only guards a cyclic
 * definition: if it is reached, only the answers hidden in both of the last two passes are dropped, keeping
 * every answer a cycle flips (an answer is never lost to an undecidable rule), as the server does.
 */
export function relevanceView(instrument: InstrumentDefinition, calculated: SubmissionData): SubmissionData {
  let views = relevanceViews.get(instrument);
  if (!views) relevanceViews.set(instrument, (views = new WeakMap()));
  const cached = views.get(calculated);
  if (cached) return cached;
  const answered = instrument.questions.filter(
    (question) => question.control !== "system" && question.control !== "calculated" && Object.hasOwn(calculated, question.name)
  );
  const without = (hidden: readonly string[]) => {
    if (!hidden.length) return calculated;
    const current: SubmissionData = { ...calculated };
    for (const name of hidden) delete current[name];
    return applyCalculations(instrument, current);
  };
  let view = calculated;
  let last: string[] = [];
  let previous: string[] = [];
  let settled = false;
  for (let pass = 0; pass <= answered.length; pass++) {
    const sectionMemo = new Map<string, boolean>();
    const hidden: string[] = [];
    for (const question of answered) {
      try {
        if (!holdsOn(instrument, question, calculated, view, sectionMemo)) hidden.push(question.name);
      } catch {
        // Keep the answer: this only ever ignores, never invents.
      }
    }
    if (hidden.join("\u0000") === last.join("\u0000")) {
      settled = true;
      break;
    }
    previous = last;
    last = hidden;
    view = without(hidden);
  }
  if (!settled) {
    const both = last.filter((name) => previous.includes(name));
    console.warn(`relevanceView: relevance did not settle in ${instrument.id}; dropping only answers hidden in both of the last two passes`);
    view = without(both);
  }
  views.set(calculated, view);
  views.set(view, view);
  return view;
}

/**
 * The data a question's constraint and calculation read: `relevanceView`, where a hidden answer is blank, as
 * JavaRosa reads a non-relevant node (XPathPathExpr.getRefValue). A birth date hidden after "date of birth
 * known" turned to "no" no longer makes ageInDays 3 and isNeonatal "1", nor fails age_group's constraint on
 * ageInDays2. Sections in SECTIONS_READING_HIDDEN_ANSWERS read `calculated`, as their relevance does.
 */
export function expressionData(
  instrument: InstrumentDefinition,
  question: InstrumentQuestion,
  calculated: SubmissionData
): SubmissionData {
  return readsHiddenAnswers(question.sectionPath) ? calculated : relevanceView(instrument, calculated);
}

/** Internal fast path for callers that already hold freshly calculated data. */
export function isQuestionRelevantWithCalculatedData(
  instrument: InstrumentDefinition,
  question: InstrumentQuestion,
  calculated: SubmissionData
): boolean {
  return holdsOn(instrument, question, calculated, relevanceView(instrument, calculated), new Map());
}

/** Evaluates an XLSForm group independently from the questions it contains. */
export function isSectionRelevantWithCalculatedData(
  instrument: InstrumentDefinition,
  section: InstrumentSection,
  calculated: SubmissionData
): boolean {
  const { sectionsByName } = getInstrumentRuntimeIndex(instrument);
  const ancestry: string[] = [];
  for (let at: InstrumentSection | undefined = section; at && !ancestry.includes(at.name); ) {
    ancestry.push(at.name);
    at = at.parent ? sectionsByName.get(at.parent) : undefined;
  }
  const data = readsHiddenAnswers(ancestry) ? calculated : relevanceView(instrument, calculated);
  let current: InstrumentSection | undefined = section;
  const visited = new Set<string>();
  while (current) {
    if (visited.has(current.name)) throw new Error(`Circular section hierarchy at '${current.name}'`);
    visited.add(current.name);
    if (current.relevant && !evaluateExpression(expressionAst(current.relevant), data)) return false;
    current = current.parent ? sectionsByName.get(current.parent) : undefined;
  }
  return true;
}

export function validateAnswer(
  question: InstrumentQuestion,
  value: AnswerValue | undefined,
  data: SubmissionData,
  locale = "en",
  messages: WhoVaUiMessages = ENGLISH_UI_MESSAGES,
  allowedChoiceValues?: ReadonlySet<string>
): ValidationIssue[] {
  if (["note", "calculated"].includes(question.control)) return [];
  if (isEmpty(value)) {
    return question.required
      ? [
          {
            question: question.name,
            code: "required",
            message: messages.required(validationLabel(question, locale))
          }
        ]
      : [];
  }
  if (!typeIsValid(question, value)) {
    return [
      {
        question: question.name,
        code: "type",
        message: messages.invalidType(question.name, question.dataType)
      }
    ];
  }
  if (question.choices) {
    const allowed = allowedChoiceValues ?? new Set(question.choices.map((choice) => choice.value));
    const values = Array.isArray(value) ? value : [value];
    if (
      values.some((item) => typeof item !== "string" || !allowed.has(item)) ||
      new Set(values).size !== values.length
    ) {
      return [{ question: question.name, code: "choice", message: messages.invalidChoice(question.name) }];
    }
  }
  if (question.constraint) {
    try {
      const valid = evaluateExpression(expressionAst(question.constraint), data, { currentValue: value });
      if (!valid) {
        return [
          {
            question: question.name,
            code: "constraint",
            message: message(question, locale, messages.invalidConstraint(question.name), data, value as AnswerValue)
          }
        ];
      }
    } catch (error) {
      return [
        {
          question: question.name,
          code: "unsupported-expression",
          message: error instanceof Error ? error.message : String(error)
        }
      ];
    }
  }
  return [];
}

export function validateSubmission(
  instrument: InstrumentDefinition,
  data: SubmissionData,
  locale = "en",
  messages: WhoVaUiMessages = ENGLISH_UI_MESSAGES
): SubmissionValidationResult {
  const calculated = applyCalculations(instrument, data);
  const { choiceValuesByQuestionName } = getInstrumentRuntimeIndex(instrument);
  const normalized: SubmissionData = {};
  const issues: ValidationIssue[] = [];
  for (const question of instrument.questions) {
    // A submitted calculation is the one over shown answers, as ODK Collect submits it.
    const reads = expressionData(instrument, question, calculated);
    const source = question.control === "calculated" ? reads : calculated;
    if (Object.hasOwn(source, question.name)) normalized[question.name] = source[question.name];
    if (!isQuestionRelevantWithCalculatedData(instrument, question, calculated)) {
      if (question.control !== "system") delete normalized[question.name];
      continue;
    }
    issues.push(
      ...validateAnswer(
        question,
        calculated[question.name],
        reads,
        locale,
        messages,
        choiceValuesByQuestionName.get(question.name)
      )
    );
  }
  return issues.length
    ? {
        valid: false,
        formVersion: WHO_VA_FORM_VERSION,
        instrumentId: instrument.id,
        instrumentVersion: instrument.version,
        data: normalized,
        issues: [issues[0]!, ...issues.slice(1)]
      }
    : {
        valid: true,
        formVersion: WHO_VA_FORM_VERSION,
        instrumentId: instrument.id,
        instrumentVersion: instrument.version,
        data: normalized,
        issues: []
      };
}
