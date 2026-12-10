/**
 * The shared hidden-answer corpus (digitva-68b7u): the phone's stripIrrelevantAnswers must keep exactly what the
 * server's strip_irrelevant_answers (tests/services/test_web_form_relevance_service.py) and the engine's
 * relevanceView (vendor/who-va-2022/tests/hidden-answer-expressions.test.ts) keep.
 */
import type { InstrumentDefinition } from "@drguptavivek/who-2022-va";

import corpus from "../../../vendor/who-va-2022/tests/fixtures/hidden-answer-strip-corpus.json";
import { serverStripInstrument, stripIrrelevantAnswers } from "../src/coding/irrelevantAnswers";

type Case = { name: string; instrument?: unknown; answers: Record<string, unknown>; kept: string[] };

describe("the shared hidden-answer corpus", () => {
  const now = new Date(corpus.now);
  const cases = corpus.cases as Case[];

  it("has the cases every layer checks", () => {
    expect(cases.length).toBeGreaterThanOrEqual(10);
  });

  it.each(cases.map((item) => [item.name, item] as const))("keeps what the server keeps: %s", (_name, item) => {
    const warn = jest.spyOn(console, "warn").mockImplementation(() => undefined);
    try {
      const instrument = (item.instrument ?? serverStripInstrument("2022-0123456789")) as InstrumentDefinition;
      const kept = stripIrrelevantAnswers(instrument, item.answers, now);
      expect(Object.keys(item.answers).filter((name) => Object.hasOwn(kept, name)).sort()).toEqual(item.kept);
      // A synthetic cycle never settles: it says so, and keeps what the cycle flips.
      expect(warn).toHaveBeenCalledTimes(item.instrument ? 1 : 0);
    } finally {
      warn.mockRestore();
    }
  });
});
