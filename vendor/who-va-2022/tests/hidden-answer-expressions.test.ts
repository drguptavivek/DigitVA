import { describe, expect, it } from "vitest";

import { createWhoVaSession, whoVa2022Instrument } from "../src/index.js";
import { expressionData } from "../src/engine/validation.js";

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
