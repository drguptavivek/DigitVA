/**
 * The answers the server keeps when it takes an interview: app/services/web_form_relevance_service.py
 * strip_irrelevant_answers, on the form engine's own expression evaluator. Offline coding renders these, so the
 * coder sees on the phone what the server will show (docs/policy/doris-cod-workflow.md, "Offline coding workspace").
 */
import {
  createWhoVa2022Instrument,
  evaluateExpression,
  parseExpression,
  type AnswerValue,
  type ExpressionNode,
  type InstrumentDefinition,
} from "@drguptavivek/who-2022-va";

/**
 * `data` without the answers to questions that are not relevant, resolved to a fixed point as the server does
 * (dropping an answer can make another question irrelevant: md_available -> md_count -> md_im1..30). Calculations
 * and relevance are evaluated at `now` (today()). A calculation or relevance that fails to evaluate keeps the
 * answer, as on the server, which only ever strips.
 */
export function stripIrrelevantAnswers(instrument: InstrumentDefinition, data: Record<string, unknown>, now: Date): Record<string, unknown> {
  const asts = new Map<string, ExpressionNode>();
  const ast = (source: string) => {
    let node = asts.get(source);
    if (!node) asts.set(source, node = parseExpression(source));
    return node;
  };
  const sections = new Map(instrument.sections.map((section) => [section.name, section]));
  const options = { now };
  const recalculate = (answers: Record<string, unknown>) => {
    const calculated = { ...answers } as Record<string, AnswerValue | undefined>;
    for (const question of instrument.questions) {
      if (!question.calculation) continue;
      try {
        calculated[question.name] = evaluateExpression(ast(question.calculation.source), calculated, options) as AnswerValue;
      } catch {
        // The server logs and goes on with the next calculation.
      }
    }
    return calculated;
  };
  // As the server (digitva-68b7u): each pass judges every answer against the previous pass and rebuilds from all
  // the answers minus that pass's hidden set, until the set stops changing. Dropping for good in a pass judged on
  // stale data loses answers (a stale hidden Id10077_a "less" would take Id10296 and what reads it along). The bound
  // only guards a cyclic definition: then only what the last two passes both hid is dropped, keeping what a cycle flips.
  const answered = instrument.questions.filter((question) => question.control !== "system" && Object.hasOwn(data, question.name));
  const without = (hidden: readonly string[]) => {
    const dropped = new Set(hidden);
    return Object.fromEntries(Object.entries(data).filter(([name]) => !dropped.has(name)));
  };
  let current: Record<string, unknown> = { ...data };
  let calculated = recalculate(current);
  let last: string[] = [];
  let previous: string[] = [];
  let settled = false;
  for (let pass = 0; pass <= answered.length; pass++) {
    const view = calculated;
    const holds = (source: string | undefined) => !source || !!evaluateExpression(ast(source), view, options);
    const sectionHolds = new Map<string, boolean>();
    const removed: string[] = [];
    for (const question of answered) {
      try {
        let relevant = true;
        for (const name of question.sectionPath) {
          let verdict = sectionHolds.get(name);
          if (verdict === undefined) sectionHolds.set(name, verdict = holds(sections.get(name)?.relevant?.source));
          if (!verdict) { relevant = false; break; }
        }
        if (relevant && !holds(question.relevant?.source)) relevant = false;
        if (!relevant) removed.push(question.name);
      } catch {
        // Fail safe, as the server: an evaluation error keeps the answer.
      }
    }
    if (removed.join("\u0000") === last.join("\u0000")) {
      settled = true;
      break;
    }
    previous = last;
    last = removed;
    current = without(removed);
    calculated = recalculate(current);
  }
  if (!settled) {
    console.warn(`stripIrrelevantAnswers: relevance did not settle in ${instrument.id}; dropping only answers hidden in both of the last two passes`);
    current = without(last.filter((name) => previous.includes(name)));
    calculated = recalculate(current);
  }
  return withFinalCalculations(instrument, current, calculated);
}

/** NaN is what a calculation over a missing input gives; JSON sends it as null. */
const blank = (value: unknown) =>
  value == null || value === "" || (Array.isArray(value) && value.length === 0) || Number.isNaN(value);

/** "1.0", 1 and "1" are one flag value; ODK and the two engines write it differently. */
const sameNumber = (a: unknown, b: unknown) =>
  (typeof a === "number" || (typeof a === "string" && a.trim() !== "")) &&
  (typeof b === "number" || (typeof b === "string" && b.trim() !== "")) &&
  Number(a) === Number(b);

/**
 * `kept` with each calculated value the draft holds replaced by the recalculation over the kept answers, where the
 * two disagree, as the server's _with_final_calculations: the draft's calculations also read its hidden answers (a
 * birth date left behind when "date of birth known" turned to "no" keeps isNeonatal at "1" for an adult).
 */
function withFinalCalculations(
  instrument: InstrumentDefinition,
  kept: Record<string, unknown>,
  calculated: Record<string, unknown>,
): Record<string, unknown> {
  kept = { ...kept }; // a new object, as the server's copy
  for (const question of instrument.questions) {
    const name = question.name;
    if (!question.calculation || !Object.hasOwn(kept, name)) continue;
    const sent = kept[name];
    const final = calculated[name];
    if ((blank(sent) && blank(final)) || sent === final || sameNumber(sent, final)) continue;
    kept[name] = blank(final) ? null : final;
  }
  return kept;
}

/**
 * The layers the server strips a submitted draft with: every DigitVA extension, whatever the project enables
 * (vendor/who-va-2022/src/digitva-extension.ts ALL_DIGITVA_EXTENSIONS, which the package does not export).
 * A served form version is judged by its recorded definition, the composed one
 * (tooling/who-va-2022/build-composed-instrument.mjs, WHO overrides on); any other version by the server
 * instrument (build-server-instrument.mjs, WHO overrides off). See web_form_relevance_service._rules_for.
 */
const SERVER_LAYERS = [
  "digitva_core", "social_autopsy", "intake_screen", "geography", "narration_language",
  "death_summary", "medical_records", "abha", "doris_support_whova_2022", "equity",
] as const;
/** web_intake_service._COMPOSED_VERSION_RE: a version the server served (and recorded). */
const COMPOSED_VERSION = /^\d+-[0-9a-f]{10}$/;
const serverInstruments = new Map<boolean, InstrumentDefinition>();

/** The instrument the server would strip a draft filled on `instrumentVersion` with. */
export function serverStripInstrument(instrumentVersion: unknown): InstrumentDefinition {
  const served = typeof instrumentVersion === "string" && COMPOSED_VERSION.test(instrumentVersion.trim());
  let instrument = serverInstruments.get(served);
  if (!instrument) serverInstruments.set(served, instrument = createWhoVa2022Instrument(SERVER_LAYERS, { whoOverrides: served }));
  return instrument;
}

/** The answers the server keeps when this draft is submitted (web_intake_service.build_final_payload). */
export function serverKeptAnswers(draft: { instrumentVersion?: unknown; data?: Record<string, unknown> }, now: Date): Record<string, unknown> {
  return stripIrrelevantAnswers(serverStripInstrument(draft.instrumentVersion), draft.data ?? {}, now);
}
