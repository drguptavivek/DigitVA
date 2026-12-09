/**
 * A finished interview keeps no answer to a question that is not shown, as ODK Collect drops them on finalise
 * (docs/policy/field-data-collection.md, digitva-asur). The draft keeps them until the finish.
 */
import { DatabaseSync } from "node:sqlite";

import { createWhoVa2022Instrument, validateSubmission, type WhoVaDraft } from "@drguptavivek/who-2022-va";
import { loadConsents } from "../src/consentStore";
import { completedDraft, createDraftStore, markCompleted, migrate, type Db } from "../src/drafts";
import { sentAnswers } from "../src/sync";

function memoryDb(): Db {
  const db = new DatabaseSync(":memory:");
  return {
    execAsync: async (sql) => void db.exec(sql),
    runAsync: async (sql, params) => db.prepare(sql).run(...params),
    getAllAsync: async <T,>(sql: string, params: Array<string | number | null>) =>
      db.prepare(sql).all(...params) as T[],
    getFirstAsync: async <T,>(sql: string, params: Array<string | number | null>) =>
      (db.prepare(sql).get(...params) as T | undefined) ?? null,
    closeAsync: async () => db.close()
  };
}

// The field tester's case: yes, died within 7 days, confirmed; then Id10077 changed to "dk" (digitva-ctj9).
const answered = {
  Id10013: "yes",
  Id10114: "no",
  Id10077: "dk",
  Id10077_a: "less",
  Id10077_b: true,
  interview_outcome: "partially_completed"
};

const draft = (data: Record<string, unknown>): WhoVaDraft => ({
  schemaVersion: 1,
  formVersion: "f1",
  id: "finish",
  instrumentId: "who-va-2022",
  instrumentVersion: "1",
  currentSection: "s1",
  createdAt: "2026-12-10T00:00:00Z",
  updatedAt: "2026-12-10T00:00:00Z",
  data: data as WhoVaDraft["data"]
});

describe("finishing an interview", () => {
  let db: Db;
  beforeEach(async () => {
    db = memoryDb();
    await migrate(db);
    await createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" }).save(draft(answered));
  });

  it("stores and sends the submission check's answers, without those to hidden questions", async () => {
    const result = validateSubmission(createWhoVa2022Instrument(["digitva_core"]), answered);
    expect(answered).toHaveProperty("Id10077_a", "less");
    expect(result.data).toHaveProperty("Id10077", "dk");
    expect(result.data).not.toHaveProperty("Id10077_a");
    expect(result.data).not.toHaveProperty("Id10077_b");

    await markCompleted(db, "finish", { valid: result.valid, issues: result.issues }, result.data);

    const item = await completedDraft(db, "finish");
    expect(item?.draft.data).toHaveProperty("Id10077", "dk");
    expect(item?.draft.data).not.toHaveProperty("Id10077_a");
    const first = await sentAnswers(item!, await loadConsents(db));
    expect(JSON.parse(first.answersJson)).not.toHaveProperty("Id10077_a");
    // A resend is built from the stored answers again: the same text, so the same hash.
    const again = await sentAnswers((await completedDraft(db, "finish"))!, await loadConsents(db));
    expect(again.answersHash).toBe(first.answersHash);
  });

  it("leaves the draft's answers as saved when no finished answers are given", async () => {
    await markCompleted(db, "finish", { valid: true, issues: [] });
    expect((await completedDraft(db, "finish"))?.draft.data).toHaveProperty("Id10077_a", "less");
  });
});
