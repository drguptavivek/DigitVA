import { describe, expect, it } from "vitest";

import {
  applyCalculations,
  createWhoVa2022Instrument,
  createWhoVaSession,
  isQuestionRelevant,
  validateSubmission,
  whoVa2022Instrument
} from "../src/index.js";
import { DIGITVA_VISIT_NOTE_SECTION } from "../src/digitva-extension.js";
import { isSectionRelevantWithCalculatedData, SECTIONS_READING_HIDDEN_ANSWERS } from "../src/engine/validation.js";

const question = (name: string) => whoVa2022Instrument.questions.find((candidate) => candidate.name === name)!;
const section = (name: string) => whoVa2022Instrument.sections.find((candidate) => candidate.name === name)!;
const injuredWithin7Days = { Id10013: "yes", Id10114: "no", Id10077: "yes", Id10077_a: "less", Id10077_b: true };

describe("a hidden answer does not drive skip logic", () => {
  it("skips the illness history while 'died within 7 days of the injury' is answered and shown", () => {
    const data = applyCalculations(whoVa2022Instrument, injuredWithin7Days);
    expect(isQuestionRelevant(whoVa2022Instrument, question("Id10077_b"), data)).toBe(true);
    expect(isQuestionRelevant(whoVa2022Instrument, question("Id10123"), data)).toBe(false);
    expect(isSectionRelevantWithCalculatedData(whoVa2022Instrument, section("illdur"), data)).toBe(false);
  });

  for (const answer of ["no", "dk", "ref"]) {
    it(`ignores the stale 7-day answer once Id10077 changes to '${answer}'`, () => {
      const data = applyCalculations(whoVa2022Instrument, { ...injuredWithin7Days, Id10077: answer });
      expect(data.Id10077_a).toBe("less"); // kept in the draft: switching back to "yes" restores it
      expect(isQuestionRelevant(whoVa2022Instrument, question("Id10077_a"), data)).toBe(false);
      expect(isQuestionRelevant(whoVa2022Instrument, question("Id10077_b"), data)).toBe(false);
      expect(isQuestionRelevant(whoVa2022Instrument, question("Id10123"), data)).toBe(true);
      expect(isSectionRelevantWithCalculatedData(whoVa2022Instrument, section("illdur"), data)).toBe(true);

      const result = validateSubmission(whoVa2022Instrument, data);
      expect(result.data).not.toHaveProperty("Id10077_a");
      expect(result.data).not.toHaveProperty("Id10077_b");
      expect(result.issues.map((issue) => issue.question)).toContain("Id10123");
    });
  }

  it("follows the interviewer changing Id10077 after filling Section 8, and restores it on switching back", () => {
    const session = createWhoVaSession(whoVa2022Instrument, { initialData: { Id10013: "yes", Id10114: "no" } });
    session.setAnswer("Id10077", "yes");
    session.setAnswer("Id10077_a", "less");
    session.setAnswer("Id10077_b", true);
    const visible = () => session.getSnapshot().visibleSections.map((section) => section.name);
    const section8 = () => {
      session.goToSection("injuries_accidents_yes");
      return session.getSnapshot().questions.map((question) => question.name);
    };
    expect(section8()).toEqual(expect.arrayContaining(["Id10077_a", "Id10077_b"]));
    expect(visible()).not.toContain("illdur");

    session.setAnswer("Id10077", "dk");
    expect(section8()).toContain("Id10079");
    expect(section8()).not.toContain("Id10077_a");
    expect(section8()).not.toContain("Id10077_b");
    expect(visible()).toContain("illdur");

    session.setAnswer("Id10077", "yes");
    expect(session.getSnapshot().data.Id10077_a).toBe("less");
    expect(section8()).toEqual(expect.arrayContaining(["Id10077_a", "Id10077_b"]));
    expect(visible()).not.toContain("illdur");
  });

  it("names the visit note as the one section that reads hidden answers", () => {
    expect([...SECTIONS_READING_HIDDEN_ANSWERS]).toEqual([DIGITVA_VISIT_NOTE_SECTION]);
  });

  it("resolves a chain: md_available no hides md_count, whose stale count no longer shows md_im1", () => {
    const instrument = createWhoVa2022Instrument(["medical_records"]);
    const named = (name: string) => instrument.questions.find((candidate) => candidate.name === name)!;
    const shown = applyCalculations(instrument, { Id10013: "yes", md_available: "yes", md_count: 2, md_im1: "a.jpg" });
    expect(isQuestionRelevant(instrument, named("md_im1"), shown)).toBe(true);

    const changed = applyCalculations(instrument, { ...shown, md_available: "no" });
    expect(isQuestionRelevant(instrument, named("md_count"), changed)).toBe(false);
    expect(isQuestionRelevant(instrument, named("md_im1"), changed)).toBe(false);
    const result = validateSubmission(instrument, changed);
    expect(result.data).toHaveProperty("md_available", "no");
    expect(result.data).not.toHaveProperty("md_count");
    expect(result.data).not.toHaveProperty("md_im1");
  });
});
