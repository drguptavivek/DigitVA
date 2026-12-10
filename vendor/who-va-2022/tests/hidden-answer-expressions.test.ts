import { describe, expect, it, vi } from "vitest";

import { createWhoVaSession, whoVa2022Instrument } from "../src/index.js";
import { applyCalculations, expressionData, isQuestionRelevant, relevanceView, validateSubmission } from "../src/engine/validation.js";
import type { InstrumentDefinition, InstrumentQuestion } from "../src/index.js";
import corpus from "./fixtures/hidden-answer-strip-corpus.json";

// JavaRosa reads a non-relevant node as blank in every expression (XPathPathExpr.getRefValue), so a hidden
// answer must not feed a constraint, a submitted calculation or a label. The draft keeps it for switching back.
const now = () => new Date("2026-08-31T09:00:00Z");
const question = (name: string) => whoVa2022Instrument.questions.find((candidate) => candidate.name === name)!;

function session(answers: ReadonlyArray<readonly [string, string | number]>) {
  const created = createWhoVaSession(whoVa2022Instrument, { now });
  for (const [name, value] of answers) created.setAnswer(name, value);
  return created;
}

const ageGroupIssue = (s: ReturnType<typeof session>) =>
  s.getSnapshot().issues.find((issue) => issue.question === "age_group" && issue.code === "constraint");

describe("a hidden answer does not feed a constraint", () => {
  // age_group's constraint reads ageInDays2 = ${Id10024} - ${Id10021}: a 36-year-old cannot be a "child".
  const known = [["Id10013", "yes"], ["Id10020", "yes"], ["Id10021", "1990-01-01"], ["Id10022", "no"], ["Id10024", "2026-08-30"]] as const;

  it("checks age_group against the birth date while the birth date is shown", () => {
    const s = session([...known, ["age_group", "child"]]);
    expect(ageGroupIssue(s)).toBeDefined();
  });

  it("ignores a birth date hidden after 'date of birth known' turned to no, and uses it again when shown", () => {
    const s = session([...known, ["Id10020", "no"], ["age_group", "child"]]);
    expect(s.getSnapshot().data.Id10021).toBe("1990-01-01"); // kept in the draft
    expect(ageGroupIssue(s)).toBeUndefined();
    expect(s.validate().issues.filter((issue) => issue.question === "age_group")).toEqual([]);

    s.setAnswer("Id10020", "yes");
    s.setAnswer("age_group", "child");
    expect(ageGroupIssue(s)).toBeDefined();
  });
});

describe("a submitted calculation reads shown answers only", () => {
  // A neonate's birth date entered, then "date of birth known" changed to no for a 50-year-old adult.
  const answers = [
    ["Id10013", "yes"], ["Id10019", "male"], ["Id10020", "yes"], ["Id10021", "2026-08-27"], ["Id10022", "yes"],
    ["Id10023_a", "2026-08-30"], ["Id10020", "no"], ["Id10023_b", "2026-08-30"], ["age_group", "adult"], ["age_adult", 50]
  ] as const;

  it("submits the adult's flags, not the hidden birth date's", () => {
    const s = session(answers);
    expect(s.getSnapshot().data).toMatchObject({ isNeonatal: "1", ageInDays: 3 }); // the draft's own calculation
    const submitted = s.validate().data;
    expect(submitted).toMatchObject({ isNeonatal: "0", isAdult: "1", ageInYears2: 50 });
    expect(submitted).not.toHaveProperty("Id10021");
    expect(Number.isNaN(submitted.ageInDays)).toBe(true); // blank birth date, as ODK computes it
  });

  it("uses the birth date again once its question shows", () => {
    const s = session(answers);
    s.setAnswer("Id10020", "yes");
    s.setAnswer("Id10023_a", "2026-08-30");
    expect(s.validate().data).toMatchObject({ Id10021: "2026-08-27", ageInDays: 3, isNeonatal: "1", isAdult: "0" });
  });

  it("gives a label's ${...} the same shown-answer values", () => {
    const data = session(answers).getSnapshot().data;
    expect(data.ageInDays).toBe(3);
    expect(Number.isNaN(expressionData(whoVa2022Instrument, question("displayAgeNeonate"), data).ageInDays)).toBe(true);
  });
});

describe("hidden answers are judged to a fixed point, never dropped on stale data (digitva-68b7u)", () => {
  // A woman of 26 (pregnancy_women reads isAdult and Id10019).
  const woman = { Id10013: "yes", Id10019: "female", Id10020: "yes", Id10021: "2000-12-01", Id10022: "no", Id10024: "2026", age_group: "adult", age_adult: 26 };
  // Id10077 "yes" -> "less" -> "no": Id10077_a/_b are hidden but stay in the draft.
  const staleInjury = { Id10077: "no", Id10077_a: "less", Id10077_b: "yes" };
  const submitted = (answers: Record<string, string | number>) =>
    validateSubmission(whoVa2022Instrument, answers).data as Record<string, unknown>;
  const shown = (answers: Record<string, string | number>, name: string) =>
    isQuestionRelevant(whoVa2022Instrument, question(name), answers);

  it("keeps Id10296, Id10302 and Id10305 once the stale Id10077_a reads blank, and drops Id10077_a/_b", () => {
    const answers = { ...woman, ...staleInjury, Id10296: "yes", Id10302: "no", Id10305: "yes" };
    expect(shown(answers, "Id10302")).toBe(true);
    expect(shown(answers, "Id10305")).toBe(true);
    const data = submitted(answers);
    expect(data).toMatchObject({ Id10296: "yes", Id10302: "no", Id10305: "yes" });
    expect(data).not.toHaveProperty("Id10077_a");
    expect(data).not.toHaveProperty("Id10077_b");
  });

  it("keeps a two-level chain behind the stale answer: Id10296 -> Id10302 -> Id10303", () => {
    const answers = { ...woman, ...staleInjury, Id10296: "yes", Id10302: "yes", Id10303: 4, Id10305: "no" };
    expect(shown(answers, "Id10303")).toBe(true);
    expect(submitted(answers)).toMatchObject({ Id10296: "yes", Id10302: "yes", Id10303: 4 });
  });

  it("still drops a chain that is really hidden: Id10296 no hides Id10302, which hides Id10303", () => {
    const answers = { ...woman, Id10077: "no", Id10296: "no", Id10302: "yes", Id10303: 4 };
    expect(shown(answers, "Id10302")).toBe(false);
    expect(shown(answers, "Id10303")).toBe(false);
    const data = submitted(answers);
    expect(data).toMatchObject({ Id10296: "no" });
    expect(data).not.toHaveProperty("Id10302");
    expect(data).not.toHaveProperty("Id10303");
  });
});

describe("the shared hidden-answer corpus (server strip_irrelevant_answers, Collect stripIrrelevantAnswers)", () => {
  type Synthetic = { sections: Array<{ name: string }>; questions: Array<Partial<InstrumentQuestion> & { name: string }> };
  // A synthetic corpus form carries only what relevance reads; fill in what a full definition has.
  const synthetic = (form: Synthetic, id: string): InstrumentDefinition => ({
    id, title: id, version: "1", defaultLanguage: "English (en)", sourceFile: "corpus.json",
    sections: form.sections.map((section, index) => ({ sourceRow: index + 1, order: index + 1, label: { en: section.name }, ...section })),
    questions: form.questions.map((item, index) => ({
      order: index + 1, sourceRow: index + 1, sourceType: "text", dataType: "string", control: "text", label: { en: item.name },
      hint: {}, guidance: {}, required: false, readOnly: false, constraintMessage: {}, sectionPath: [], ...item
    })) as InstrumentQuestion[]
  });

  it.each(corpus.cases.map((item) => [item.name, item] as const))("keeps what the server keeps: %s", (_name, item) => {
    const answers = item.answers as Record<string, string | number>;
    const instrument = "instrument" in item && item.instrument ? synthetic(item.instrument as Synthetic, item.name) : whoVa2022Instrument;
    const warn = vi.spyOn(console, "warn").mockImplementation(() => undefined);
    try {
      const view = relevanceView(instrument, applyCalculations(instrument, answers));
      expect(Object.keys(answers).filter((name) => Object.hasOwn(view, name)).sort()).toEqual(item.kept);
      expect(warn).toHaveBeenCalledTimes(instrument === whoVa2022Instrument ? 0 : 1);
    } finally {
      warn.mockRestore();
    }
  });
});
