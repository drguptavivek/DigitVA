/**
 * The draft store against a real SQLite engine (Node's built-in node:sqlite),
 * wrapped in the same async surface expo-sqlite exposes.
 */
import { DatabaseSync } from "node:sqlite";

import type { WhoVaDraft } from "@drguptavivek/who-2022-va";
import { consentForDraft, saveDraftConsent, type StoredConsent } from "../src/consentStore";
import { recordDraftTimeline } from "../src/draftSync";
import { draftAttachments, saveAttachment } from "../src/attachmentStore";

import {
  clearRefusedDraft,
  completedDrafts,
  countDrafts,
  createDraftStore,
  deleteDraft,
  deleteDraftSnapshot,
  draftIds,
  getDraftPrefill,
  getDraftRow,
  getMeta,
  listDrafts,
  localDateTimeWithOffset,
  markCompleted,
  migrate,
  purgeProjectData,
  reopenCompletedDraft,
  restoreResumedPrefill,
  countUnsentWork,
  countUnsentWorkByKind,
  projectIds,
  setMeta,
  setDraftUploadIssue,
  unfinishedDraftsForSync,
  type Db
} from "../src/drafts";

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

const draft = (id: string, updatedAt: string, data: Record<string, unknown> = {}): WhoVaDraft => ({
  schemaVersion: 1,
  formVersion: "f1",
  id,
  instrumentId: "who-va-2022",
  instrumentVersion: "1",
  currentSection: "s1",
  createdAt: "2026-09-30T00:00:00Z",
  updatedAt,
  data: data as WhoVaDraft["data"]
});

describe("draft store", () => {
  let db: Db;
  beforeEach(async () => {
    db = memoryDb();
    await migrate(db);
    await migrate(db); // idempotent
  });

  it("clears a refused draft and blocks a later stale save from restoring answers", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1", binding: { projectId: "PROJECT1", prefill: { deceased: { name: "Private" } } } });
    await store.save(draft("refused", "2026-09-30T01:00:00Z", { Id10013: "yes", Id10007: "Private", Id10476: "Narrative" }));
    await saveAttachment(db, { id: "11111111-1111-4111-8111-111111111111", draftId: "refused", projectId: "PROJECT1", question: "Id10476", kind: "audio", mimeType: "audio/mp4", ext: "m4a", bytes: new Uint8Array([1]) });
    await setMeta(db, "offlineNote:refused", { content: "Quotes the narrative", updated_at: "2026-09-30T01:00:00+05:30" });
    await setMeta(db, "offlineNote:other", { content: "Another case", updated_at: "2026-09-30T01:00:00+05:30" });
    await setMeta(db, "offlineCodDraft:refused", { answersHash: "a", cod: { step: "initial" } });
    expect(await getMeta(db, "offlineNote:refused")).toBeTruthy();
    expect(await getMeta(db, "offlineCodDraft:refused")).toBeTruthy();
    await saveDraftConsent(db, "refused", { envelope: { decision: "refused" }, project_id: "PROJECT1", covered_fields: [], recorded_by: "u" } as unknown as StoredConsent);
    const row = await db.getFirstAsync<{ envelope: string; prefill: string | null }>("SELECT envelope, prefill FROM drafts WHERE id = ?", ["refused"]);
    expect(JSON.parse(row!.envelope).data).toEqual({ Id10013: "yes" });
    expect(row!.prefill).toBeNull();
    expect(await draftAttachments(db, "refused")).toEqual([]);
    expect(await getMeta(db, "offlineNote:refused")).toBeUndefined();
    expect(await getMeta(db, "offlineCodDraft:refused")).toBeUndefined();
    expect(await getMeta(db, "offlineNote:other")).toBeTruthy();
    await store.save(draft("refused", "2026-09-30T02:00:00Z", { Id10013: "yes", Id10007: "stale" }));
    expect((await store.load!("refused"))!.data).toEqual({ Id10013: "yes" });
  });

  it("gives a refused draft resumed after a grant its rebuilt prefill, never the typed answers", async () => {
    const original = { answers: { Id10002: "high", Id10003: "low" }, lockedQuestionNames: ["Id10002", "Id10003"] };
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1", binding: { projectId: "PROJECT1", prefill: original } });
    await store.save(draft("resumed", "2026-09-30T01:00:00Z", { Id10013: "yes", Id10002: "high", Id10003: "low", Id10017: "Typed" }));
    expect(await getDraftPrefill(db, "resumed")).toEqual(original);
    await clearRefusedDraft(db, "resumed");
    expect(await getDraftPrefill(db, "resumed")).toBeUndefined();
    const rebuilt = { answers: { Id10002: "high", Id10003: "veryl" }, lockedQuestionNames: ["Id10002", "Id10003"] };
    await restoreResumedPrefill(db, "resumed", rebuilt, { Id10002: "high", Id10003: "veryl", Id10013: "unset" });
    expect(await getDraftPrefill(db, "resumed")).toEqual(rebuilt);
    // The draft's own answers win over the prefill's; the typed answer is not restored.
    expect((await store.load!("resumed"))!.data).toEqual({ Id10002: "high", Id10003: "veryl", Id10013: "yes" });
    expect((await getDraftRow(db, "resumed"))!.draft_sync_dirty).toBe(1);
    await restoreResumedPrefill(db, "missing", rebuilt, {});
    expect(await getDraftRow(db, "missing")).toBeNull();
  });

  // A milestone write lands between the save's read of the row and its update (digitva-7amd.3).
  const raceAfterRead = (inject: () => Promise<void>): Db => {
    let armed = false;
    return {
      ...db,
      getFirstAsync: async <T,>(sql: string, params: Array<string | number | null>) => {
        const row = await db.getFirstAsync<T>(sql, params);
        if (armed && sql.startsWith("SELECT project_id, envelope")) {
          armed = false;
          await inject();
        }
        return row;
      },
      arm: () => { armed = true; }
    } as Db & { arm: () => void };
  };

  it("keeps both the answers and a timeline milestone that races a save", async () => {
    const racing = raceAfterRead(async () => void (await recordDraftTimeline(db, "race", "identity_saved", "2026-10-01T10:05:00+05:30"))) as Db & { arm: () => void };
    const store = createDraftStore(racing, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("race", "2026-09-30T01:00:00Z", { Id10007: "first" }));
    racing.arm();
    await store.save(draft("race", "2026-09-30T02:00:00Z", { Id10007: "second" }));
    const saved = (await store.load!("race")) as WhoVaDraft & { workflowTimelineV1?: Array<{ event: string }> };
    expect(saved.data).toEqual({ Id10007: "second" });
    expect(saved.workflowTimelineV1?.map((item) => item.event)).toEqual(["identity_saved"]);
    // Later saves keep the timeline too.
    await store.save(draft("race", "2026-09-30T03:00:00Z", { Id10007: "third" }));
    expect(((await store.load!("race")) as typeof saved).workflowTimelineV1).toHaveLength(1);
  });

  it("createIfAbsent inserts a new row only, never over stored answers (digitva-2mww)", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    expect(await store.createIfAbsent(draft("skel", "2026-09-30T01:00:00Z", { Id10010: "Interviewer" }))).toBe(true);
    await store.save(draft("skel", "2026-09-30T02:00:00Z", { Id10007: "answer" }));
    expect(await store.createIfAbsent(draft("skel", "2026-09-30T03:00:00Z", { Id10010: "Interviewer" }))).toBe(false);
    expect((await store.load!("skel"))!.data).toEqual({ Id10007: "answer" });
  });

  it("keeps the pre-questionnaire shell empty and hidden from form restore until the first real save", async () => {
    const prefill = { answers: { Id10007: "Covered name" }, lockedQuestionNames: ["Id10007"] };
    const store = createDraftStore(db, {
      projectId: "PROJECT1", siteId: "SITE1", binding: { projectId: "PROJECT1", uniqueId: "CASE-1", prefill },
    });
    expect(await store.createBeforeQuestionnaire(draft("early-shell", "2026-09-30T01:00:00Z", {}))).toBe(true);
    const shell = await db.getFirstAsync<{ envelope: string; prefill: string | null }>(
      "SELECT envelope, prefill FROM drafts WHERE id = ?", ["early-shell"]);
    expect(JSON.parse(shell!.envelope)).toMatchObject({ beforeQuestionnaire: true, data: {} });
    expect(shell!.prefill).toBeNull();
    expect(await store.load!("early-shell")).toBeUndefined();
    expect(await draftIds(db, "PROJECT1")).toEqual(["early-shell"]);
    expect(await countDrafts(db, "PROJECT1")).toBe(1);

    await store.save(draft("early-shell", "2026-09-30T02:00:00Z", { Id10013: "yes", Id10007: "Covered name" }));
    const saved = await db.getFirstAsync<{ envelope: string; prefill: string | null }>(
      "SELECT envelope, prefill FROM drafts WHERE id = ?", ["early-shell"]);
    expect(JSON.parse(saved!.envelope)).not.toHaveProperty("beforeQuestionnaire");
    expect(JSON.parse(saved!.envelope).data).toEqual({ Id10013: "yes", Id10007: "Covered name" });
    expect(JSON.parse(saved!.prefill!)).toEqual(prefill);
    expect((await store.load!("early-shell"))!.data).toEqual({ Id10013: "yes", Id10007: "Covered name" });
  });

  it("commits the pending marker with its draft and leaves existing answers intact", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    const selection = { identity: true };
    expect(await store.savePendingConsent(draft("pending", "2026-09-30T01:00:00Z", { Id10010: "Interviewer" }), "consent:pending:pending", selection)).toBe(true);
    expect(await getMeta(db, "consent:pending:pending")).toEqual(selection);
    await store.save(draft("pending", "2026-09-30T02:00:00Z", { Id10007: "saved answer" }));
    expect(await store.savePendingConsent(draft("pending", "2026-09-30T03:00:00Z", { Id10010: "Interviewer" }), "consent:pending:pending", { identity: true, health: true })).toBe(false);
    expect((await store.load!("pending"))!.data).toEqual({ Id10007: "saved answer" });
    expect(await getMeta(db, "consent:pending:pending")).toEqual({ identity: true, health: true });
  });

  it("rolls back the pending marker when creating its draft fails", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await db.execAsync("CREATE TRIGGER fail_pending_draft BEFORE INSERT ON drafts BEGIN SELECT RAISE(ABORT, 'injected draft insert failure'); END");
    await expect(store.savePendingConsent(draft("failed-pending", "2026-09-30T01:00:00Z"), "consent:pending:failed-pending", { identity: true }))
      .rejects.toThrow("injected draft insert failure");
    expect(await getMeta(db, "consent:pending:failed-pending")).toBeUndefined();
    expect(await getDraftRow(db, "failed-pending")).toBeNull();
  });

  it("a skeleton that lands while a first save is between its read and insert loses to the save's answers", async () => {
    const racing = raceAfterRead(async () => {
      expect(await createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" }).createIfAbsent(draft("both", "2026-09-30T01:00:00Z", { Id10010: "Interviewer" }))).toBe(true);
    }) as Db & { arm: () => void };
    const store = createDraftStore(racing, { projectId: "PROJECT1", siteId: "SITE1" });
    racing.arm();
    await store.save(draft("both", "2026-09-30T02:00:00Z", { Id10007: "answer" }));
    expect((await store.load!("both"))!.data).toEqual({ Id10007: "answer" });
  });

  it("a skeleton racing a save that already inserted resolves false and changes nothing", async () => {
    const racing = raceAfterRead(async () => {
      await createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" }).save(draft("late", "2026-09-30T02:00:00Z", { Id10007: "answer" }));
    }) as Db & { arm: () => void };
    const store = createDraftStore(racing, { projectId: "PROJECT1", siteId: "SITE1" });
    racing.arm();
    expect(await store.createIfAbsent(draft("late", "2026-09-30T01:00:00Z", { Id10010: "Interviewer" }))).toBe(false);
    expect((await store.load!("late"))!.data).toEqual({ Id10007: "answer" });
  });

  it("still fails when another writer changed the answers under a save", async () => {
    const racing = raceAfterRead(async () => {
      const row = await db.getFirstAsync<{ envelope: string }>("SELECT envelope FROM drafts WHERE id = ?", ["clash"]);
      const other = { ...JSON.parse(row!.envelope), data: { Id10007: "other" } };
      await db.runAsync("UPDATE drafts SET envelope = ? WHERE id = ?", [JSON.stringify(other), "clash"]);
    }) as Db & { arm: () => void };
    const store = createDraftStore(racing, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("clash", "2026-09-30T01:00:00Z", { Id10007: "first" }));
    racing.arm();
    await expect(store.save(draft("clash", "2026-09-30T02:00:00Z", { Id10007: "second" }))).rejects.toThrow("draft_conflict");
    expect((await store.load!("clash"))!.data).toEqual({ Id10007: "other" });
  });

  it("stores the national ID reduced to its last three digits", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("nid", "2026-09-30T01:00:00Z", { Id10073: "1234 5678 9012", Id10007: "keep" }));
    const row = await db.getFirstAsync<{ envelope: string }>("SELECT envelope FROM drafts WHERE id = ?", ["nid"]);
    expect(row!.envelope).not.toContain("9012 ");
    expect(row!.envelope).not.toContain("123456789012");
    expect((await store.load!("nid"))!.data).toEqual({ Id10073: "XXXXXXXXX012", Id10007: "keep" });
  });

  it("formats local wall time with its explicit offset across midnight", () => {
    const date = new Date("2026-10-01T18:31:00.123Z");
    jest.spyOn(date, "getTimezoneOffset").mockReturnValue(-330);
    expect(localDateTimeWithOffset(date)).toBe("2026-10-02T00:01:00.123+05:30");
  });

  it("keeps start and completion times when autosave and resume drafts omit host fields", async () => {
    jest.useFakeTimers().setSystemTime(new Date("2026-10-01T18:31:00Z"));
    try {
      const openedAt = localDateTimeWithOffset();
      const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
      jest.setSystemTime(new Date("2026-10-01T18:31:02Z"));
      await store.save(draft("timed", "2026-09-30T01:00:00Z", { Id10007: "first" }));
      const startedAt = (await store.load!("timed") as WhoVaDraft & { startedAt?: string }).startedAt;
      expect(startedAt).toBe(openedAt);

      await markCompleted(db, "timed", { valid: true, issues: [] });
      const completedAt = (await store.load!("timed") as WhoVaDraft & { completedAt?: string }).completedAt;
      expect(completedAt).toMatch(/^\d{4}-\d\d-\d\dT.*[+-]\d\d:\d\d$/);

      const resumedStore = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
      await resumedStore.save(draft("timed", "2026-09-30T02:00:00Z", { Id10007: "updated" }));
      const resumed = await resumedStore.load!("timed") as WhoVaDraft & { startedAt?: string; completedAt?: string };
      expect(resumed).toMatchObject({ startedAt, completedAt, data: { Id10007: "updated" } });
    } finally {
      jest.useRealTimers();
    }
  });

  it("redoes a save that raced Complete on the completed row instead of failing with draft_conflict", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("late", "2026-09-30T01:00:00Z", { Id10007: "first" }));
    // The form's autosave reads the draft, then Complete marks it before the autosave writes.
    const originalRun = db.runAsync.bind(db);
    let raced = false;
    db.runAsync = (async (sql: string, params: Array<string | number | null>) => {
      if (!raced && sql.trimStart().startsWith("UPDATE drafts SET envelope = ?, updated_at = ?")) {
        raced = true;
        await markCompleted(db, "late", { valid: true, issues: [] });
      }
      return originalRun(sql, params);
    }) as typeof db.runAsync;
    await expect(store.save(draft("late", "2026-09-30T01:00:01Z", { Id10007: "final" }))).resolves.toBeUndefined();
    db.runAsync = originalRun;
    expect(raced).toBe(true);
    const saved = await store.load!("late") as WhoVaDraft & { completedAt?: string };
    expect(saved.completedAt).toBeDefined();
    expect(saved.data).toEqual({ Id10007: "final" });
    expect((await getDraftRow(db, "late"))?.completed).toBe(1);
  });

  it("keeps a standalone draft's consent, prefill and early answers across a reopen (digitva-qlhq, digitva-m3i5)", async () => {
    const host = { projectId: "STANDALONE1", siteId: "STANDALONE", binding: { projectId: "STANDALONE1", prefill: { answers: { Id10010: "Asha" }, lockedQuestionNames: ["Id10010"] } } };
    const first = createDraftStore(db, host);
    await saveDraftConsent(db, "reopen", { envelope: { decision: "granted" }, project_id: "STANDALONE1", covered_fields: [], recorded_by: "u" } as unknown as StoredConsent);
    await first.save(draft("reopen", "2026-09-30T01:00:00Z", { Id10010: "Asha", Id10002: "high", Id10013: "yes" }));
    await first.save(draft("reopen", "2026-09-30T02:00:00Z", { Id10010: "Asha", Id10002: "high", Id10013: "yes", Id10017: "Later" }));
    // A new store on the same database is what the form builds when it reopens the draft.
    const reopened = createDraftStore(db, host);
    expect((await reopened.load!("reopen"))!.data).toEqual({ Id10010: "Asha", Id10002: "high", Id10013: "yes", Id10017: "Later" });
    expect((await consentForDraft(db, { id: "reopen" }))?.own).toBe(true);
    expect(await getDraftPrefill(db, "reopen")).toEqual(host.binding.prefill);
  });

  it("retains imported language metadata and lets the active form update it", async () => {
    await db.runAsync(`INSERT INTO drafts (id, project_id, site_id, updated_at, envelope) VALUES (?, ?, ?, ?, ?)`, [
      "localized", "PROJECT1", "SITE1", "2026-09-30T01:00:00Z",
      JSON.stringify({ ...draft("localized", "2026-09-30T01:00:00Z"), locale: "hi", translation_version: 3 })
    ]);
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("localized", "2026-09-30T02:00:00Z"));
    expect(await store.load!("localized")).toMatchObject({ locale: "hi", translation_version: 3 });

    const activeLocale = createDraftStore(db, {
      projectId: "PROJECT1", siteId: "SITE1", locale: "en", translationVersion: 4
    });
    await activeLocale.save(draft("localized", "2026-09-30T03:00:00Z"));
    expect(await activeLocale.load!("localized")).toMatchObject({ locale: "en", translation_version: 4 });
  });

  it("persists a served definition pin through autosave and keeps incomplete raw pin metadata intact", async () => {
    const pin = { instrumentVersion: "served-v2", definitionSha256: "a".repeat(64), definitionExtensions: ["geography"] };
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1", definitionPin: pin });
    await store.save({ ...draft("pinned", "2026-09-30T01:00:00Z", { Id10007: "kept" }), instrumentVersion: pin.instrumentVersion });
    expect(await store.load!("pinned")).toMatchObject({
      ...pin, data: { Id10007: "kept" },
    });

    await db.runAsync("UPDATE drafts SET envelope = ? WHERE id = ?", [
      JSON.stringify({ ...draft("pinned", "2026-09-30T01:00:00Z", { Id10007: "raw answer" }), definitionSha256: "partial" }), "pinned",
    ]);
    const resumed = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await expect(resumed.save(draft("pinned", "2026-09-30T02:00:00Z", { Id10007: "updated" })))
      .rejects.toMatchObject({ code: "partial_definition_pin" });
    expect(await resumed.load!("pinned")).toMatchObject({ definitionSha256: "partial", data: { Id10007: "raw answer" } });
  });

  it("pins a pinless draft adopted onto the current form on its next save, and keeps the version guard for pinned drafts", async () => {
    const pin = { instrumentVersion: "served-v2", definitionSha256: "b".repeat(64), definitionExtensions: ["geography"] };
    // A pinless draft saved by an earlier build on another form version (digitva-xokm).
    const old = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await old.save({ ...draft("adopted", "2026-09-30T01:00:00Z", { Id10007: "kept" }), instrumentVersion: "older-v1" });
    expect(await old.load!("adopted")).not.toHaveProperty("definitionSha256");

    const adopted = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1", definitionPin: pin });
    await adopted.save({ ...draft("adopted", "2026-09-30T02:00:00Z", { Id10007: "kept", Id10008: "new" }), instrumentVersion: pin.instrumentVersion });
    expect(await adopted.load!("adopted")).toMatchObject({ ...pin, data: { Id10007: "kept", Id10008: "new" } });

    // Now pinned: a save on a different version still refuses.
    await expect(adopted.save({ ...draft("adopted", "2026-09-30T03:00:00Z", {}), instrumentVersion: "other-v3" }))
      .rejects.toThrow("instrument_incompatible");
  });

  it("updates completion time on each explicit completion", async () => {
    jest.useFakeTimers().setSystemTime(new Date("2026-10-01T18:31:00Z"));
    try {
      const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
      await store.save(draft("repeat", "2026-09-30T01:00:00Z"));
      await markCompleted(db, "repeat", { valid: true, issues: [] });
      const first = (await store.load!("repeat") as WhoVaDraft & { completedAt?: string }).completedAt;

      jest.setSystemTime(new Date("2026-10-01T18:31:01Z"));
      await markCompleted(db, "repeat", { valid: false, issues: [] });
      const second = (await store.load!("repeat") as WhoVaDraft & { completedAt?: string }).completedAt;

      expect(second).not.toBe(first);
      expect(await getDraftRow(db, "repeat")).toMatchObject({ completed: 1 });
    } finally {
      jest.useRealTimers();
    }
  });

  it("adds a start on the next save of a legacy completed draft without inventing its completion time", async () => {
    await db.runAsync("INSERT INTO drafts (id, project_id, site_id, completed, updated_at, envelope) VALUES (?, ?, ?, ?, ?, ?)", [
      "legacy", "PROJECT1", "SITE1", 1, "2026-09-30T01:00:00Z", JSON.stringify(draft("legacy", "2026-09-30T01:00:00Z"))
    ]);
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("legacy", "2026-09-30T02:00:00Z"));
    const saved = await store.load!("legacy") as WhoVaDraft & { startedAt?: string; completedAt?: string };
    expect(saved.startedAt).toMatch(/^\d{4}-\d\d-\d\dT.*[+-]\d\d:\d\d$/);
    expect(saved.completedAt).toBeUndefined();
  });

  it("saves, loads and updates a draft without moving its site", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1", orgUnitId: "unit-1" });
    await store.save(draft("a", "2026-09-30T01:00:00Z", { Id10007: "x" }));
    expect((await store.load!("a"))?.data).toEqual({ Id10007: "x" });

    const otherHost = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE2" });
    await otherHost.save(draft("a", "2026-09-30T02:00:00Z", { Id10007: "y" }));
    const rows = await listDrafts(db);
    expect(rows).toHaveLength(1);
    expect(rows[0]).toMatchObject({ id: "a", site_id: "SITE1", org_unit_id: "unit-1", completed: 0 });
    expect((await store.load!("a"))?.data).toEqual({ Id10007: "y" });
  });

  it("keeps new and autosaved unfinished case drafts dirty for sync", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1", binding: { projectId: "PROJECT1", deathId: "case-1" } });
    await store.save(draft("case-draft", "2026-09-30T01:00:00Z", { Id10007: "first" }));
    expect(await unfinishedDraftsForSync(db, "PROJECT1")).toMatchObject([
      { id: "case-draft", death_id: "case-1", draft_sync_dirty: 1, draft_sync_blocked: 0 }
    ]);

    await store.save(draft("case-draft", "2026-09-30T02:00:00Z", { Id10007: "second" }));
    expect(await unfinishedDraftsForSync(db, "PROJECT1")).toMatchObject([
      { id: "case-draft", updated_at: "2026-09-30T02:00:00Z", draft_sync_dirty: 1,
        draft: { data: { Id10007: "second" } } }
    ]);
  });

  it("pages eligible drafts with a bounded stable id cursor", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1", binding: { projectId: "PROJECT1", deathId: "case" } });
    for (const id of ["draft-a", "draft-b", "draft-c"]) await store.save(draft(id, "2026-09-30T01:00:00Z"));

    const first = await unfinishedDraftsForSync(db, "PROJECT1", undefined, 2);
    expect(first.map((row) => row.id)).toEqual(["draft-a", "draft-b"]);
    expect(await unfinishedDraftsForSync(db, "PROJECT1", first[1].id, 2)).toMatchObject([{ id: "draft-c" }]);
    expect(await unfinishedDraftsForSync(db, "PROJECT1", undefined, 999)).toHaveLength(3);
  });

  it("returns undefined for an unknown draft and removes one", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    expect(await store.load!("missing")).toBeUndefined();
    await store.save(draft("a", "2026-09-30T01:00:00Z"));
    expect(await countDrafts(db)).toBe(1);
    await store.remove!("a");
    expect(await countDrafts(db)).toBe(0);
  });

  it("lists only completed drafts for upload, with their envelopes", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("a", "2026-09-30T01:00:00Z"));
    await store.save(draft("b", "2026-09-30T02:00:00Z", { Id10007: "z" }));
    expect(await completedDrafts(db)).toEqual([]);
    const issues = [{ question: "Id10010", code: "required" as const, message: "Required" }];
    await markCompleted(db, "b", { valid: false, issues });
    const ready = await completedDrafts(db);
    expect(ready).toHaveLength(1);
    expect(ready[0]).toMatchObject({ id: "b", site_id: "SITE1", org_unit_id: null });
    expect(ready[0].draft.data).toEqual({ Id10007: "z" });
    expect(ready[0].completion).toEqual({ valid: false, issues });
    expect(await draftIds(db)).toEqual(["a", "b"]);
  });

  it("keeps completion and answers durable when attachment pruning fails", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("cleanup-fails", "2026-09-30T01:00:00Z", { Id10007: "saved answer" }));
    await saveAttachment(db, {
      id: "11111111-1111-4111-8111-111111111111", draftId: "cleanup-fails", projectId: "PROJECT1",
      question: "Id10476", kind: "audio", mimeType: "audio/mp4", ext: "m4a", bytes: new Uint8Array([1]),
    });
    await db.execAsync("CREATE TRIGGER fail_attachment_cleanup BEFORE DELETE ON attachments BEGIN SELECT RAISE(FAIL, 'injected cleanup failure'); END");

    await expect(markCompleted(db, "cleanup-fails", { valid: true, issues: [] })).resolves.toBeUndefined();

    expect(await getDraftRow(db, "cleanup-fails")).toMatchObject({ completed: 1 });
    expect((await store.load!("cleanup-fails"))!.data).toEqual({ Id10007: "saved answer" });
    expect(await db.getFirstAsync<{ id: string }>("SELECT id FROM attachments WHERE draft_id = ?", ["cleanup-fails"]))
      .toEqual({ id: "11111111-1111-4111-8111-111111111111" });
  });

  it("fails specifically when asked to complete a missing draft", async () => {
    await expect(markCompleted(db, "missing", { valid: true, issues: [] })).rejects.toThrow("draft_not_found");
  });

  it("reduces the national ID of a completed draft saved before the reduction existed", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("legacy", "2026-09-30T01:00:00Z", { Id10007: "z" }));
    // Simulate a pre-update row: the envelope holds the full number.
    const row = await db.getFirstAsync<{ envelope: string }>("SELECT envelope FROM drafts WHERE id = ?", ["legacy"]);
    const legacy = JSON.stringify({ ...JSON.parse(row!.envelope), data: { Id10007: "z", Id10073: "1234 5678 9012" } });
    await db.runAsync("UPDATE drafts SET envelope = ?, completed = 1, completion = ? WHERE id = ?", [
      legacy, JSON.stringify({ valid: true, issues: [] }), "legacy"
    ]);
    const [ready] = await completedDrafts(db);
    expect(ready.draft.data).toEqual({ Id10007: "z", Id10073: "XXXXXXXXX012" });
    expect(JSON.stringify(ready.draft)).not.toContain("9012 ");
    expect(ready.envelope).toBe(legacy); // exact stored text, for the snapshot delete
    await markCompleted(db, "legacy", { valid: true, issues: [] });
    const after = await db.getFirstAsync<{ envelope: string }>("SELECT envelope FROM drafts WHERE id = ?", ["legacy"]);
    expect(after!.envelope).not.toContain("1234 5678 9012");
    expect(JSON.parse(after!.envelope).data.Id10073).toBe("XXXXXXXXX012");
  });

  it("clears legacy hash-mismatch markers without changing completed answers", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("mismatch", "2026-09-30T01:00:00Z", { Id10007: "old" }));
    await store.save(draft("invalid", "2026-09-30T02:00:00Z", { Id10007: "bad" }));
    await markCompleted(db, "mismatch", { valid: true, issues: [] });
    await markCompleted(db, "invalid", { valid: true, issues: [] });
    await setDraftUploadIssue(db, "invalid", "answers_hash_invalid");
    await db.runAsync(
      "UPDATE drafts SET upload_issue = ?, upload_issue_unique_id = ? WHERE id = ?",
      ["hash_mismatch", "U-77", "mismatch"],
    );

    const original = await db.getFirstAsync<{ envelope: string; completion: string }>(
      "SELECT envelope, completion FROM drafts WHERE id = ?", ["mismatch"]
    );
    await migrate(db);
    expect(await getDraftRow(db, "mismatch")).toMatchObject({ completed: 1, upload_issue: null, upload_issue_unique_id: null });
    expect(await db.getFirstAsync<{ envelope: string; completion: string }>(
      "SELECT envelope, completion FROM drafts WHERE id = ?", ["mismatch"]
    )).toEqual(original);
    expect(await getDraftRow(db, "invalid")).toMatchObject({ completed: 0, upload_issue: "answers_hash_invalid" });
    expect((await completedDrafts(db)).map(({ id }) => id)).toEqual(["mismatch"]);
    await markCompleted(db, "mismatch", { valid: true, issues: [] });
    expect(await getDraftRow(db, "mismatch")).toMatchObject({ completed: 1, upload_issue: null });

    await store.save(draft("invalid", "2026-09-30T04:00:00Z", { Id10007: "fixed" }));
    expect(await getDraftRow(db, "invalid")).toMatchObject({ completed: 0, upload_issue: null });
    await setDraftUploadIssue(db, "invalid", "answers_hash_invalid");
    await markCompleted(db, "invalid", { valid: true, issues: [] });
    expect(await getDraftRow(db, "invalid")).toMatchObject({ completed: 1, upload_issue: null });
  });

  it("keeps a completed interview with a malformed definition pin visible for attention", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("partial-pin", "2026-09-30T01:00:00Z", { Id10007: "preserved" }));
    await markCompleted(db, "partial-pin", { valid: true, issues: [] });
    await setDraftUploadIssue(db, "partial-pin", "invalid_definition_pin");

    expect(await getDraftRow(db, "partial-pin")).toMatchObject({ completed: 1, upload_issue: "invalid_definition_pin" });
    expect(await db.getFirstAsync<{ envelope: string }>("SELECT envelope FROM drafts WHERE id = ?", ["partial-pin"]))
      .toMatchObject({ envelope: expect.stringContaining('"Id10007":"preserved"') });
    expect(await completedDrafts(db)).toEqual([]);
  });

  it("invalidates a mounted draft store before an in-flight save can recreate a revoked project row", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    const originalGetFirst = db.getFirstAsync.bind(db);
    let releaseRead!: () => void;
    let startedRead!: () => void;
    const readStarted = new Promise<void>((resolve) => { startedRead = resolve; });
    const readGate = new Promise<void>((resolve) => { releaseRead = resolve; });
    db.getFirstAsync = async <T,>(sql: string, params: Array<string | number | null>) => {
      if (sql === "SELECT project_id, envelope, updated_at, death_id, client_death_id, completed FROM drafts WHERE id = ?") {
        startedRead();
        await readGate;
      }
      return originalGetFirst<T>(sql, params);
    };

    const staleSave = store.save(draft("revoked", "2026-09-30T01:00:00Z"));
    await readStarted;
    const purge = purgeProjectData(db, "PROJECT1");
    await expect(store.save(draft("revoked", "2026-09-30T02:00:00Z"))).rejects.toThrow("project_access_revoked");
    releaseRead();
    await expect(staleSave).rejects.toThrow("project_access_revoked");
    await purge;

    expect(await getDraftRow(db, "revoked")).toBeNull();
    expect(await countDrafts(db, "PROJECT1")).toBe(0);
    const restoredStore = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await expect(restoredStore.save(draft("restored", "2026-09-30T03:00:00Z"))).resolves.toBeUndefined();
    expect(await getDraftRow(db, "restored")).toMatchObject({ project_id: "PROJECT1" });
  });

  it("deleting a draft also removes its saved consent-screen ticks (digitva-ztsa)", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1", binding: { projectId: "PROJECT1" } });
    await store.save(draft("ticked", "2026-11-30T01:00:00Z", {}));
    await setMeta(db, "consent:pending:ticked", { purpose_a: true });
    expect(await getMeta(db, "consent:pending:ticked")).toEqual({ purpose_a: true });
    await deleteDraft(db, "ticked");
    expect(await getDraftRow(db, "ticked")).toBeNull();
    expect(await getMeta(db, "consent:pending:ticked")).toBeUndefined();
  });

  it("deletes only the envelope that was acknowledged", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("a", "2026-09-30T01:00:00Z", { Id10007: "sent" }));
    await markCompleted(db, "a", { valid: true, issues: [] });
    const snapshot = (await completedDrafts(db))[0].envelope;
    await store.save(draft("a", "2026-09-30T02:00:00Z", { Id10007: "edited while uploading" }));
    await expect(deleteDraftSnapshot(db, "a", snapshot)).resolves.toBe(false);
    expect((await store.load!("a"))?.data).toEqual({ Id10007: "edited while uploading" });
    const latest = await db.getFirstAsync<{ envelope: string }>("SELECT envelope FROM drafts WHERE id = ?", ["a"]);
    await expect(deleteDraftSnapshot(db, "a", latest!.envelope)).resolves.toBe(true);
    expect(await getDraftRow(db, "a")).toBeNull();
  });

  it("keeps coding companions when the coding snapshot is absent or changed", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("coding", "2026-09-30T01:00:00Z"));
    await markCompleted(db, "coding", { valid: true, issues: [] });
    const envelope = (await completedDrafts(db))[0].envelope;

    await db.runAsync(
      "INSERT INTO offline_coding (client_draft_id, certificate, process_token, status, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?)",
      ["coding", "{}", "local-token", "draft", "2026-09-30T01:00:00Z", "v1"],
    );
    await expect(deleteDraftSnapshot(db, "coding", envelope, null)).resolves.toBe(false);
    expect(await getDraftRow(db, "coding")).not.toBeNull();
    expect(await db.getFirstAsync("SELECT client_draft_id FROM offline_coding WHERE client_draft_id = ?", ["coding"])).not.toBeNull();

    await expect(deleteDraftSnapshot(db, "coding", envelope, { updated_at: "v0" })).resolves.toBe(false);
    expect(await getDraftRow(db, "coding")).not.toBeNull();
    await expect(deleteDraftSnapshot(db, "coding", envelope, { updated_at: "v1" })).resolves.toBe(true);
    expect(await getDraftRow(db, "coding")).toBeNull();
    expect(await db.getFirstAsync("SELECT client_draft_id FROM offline_coding WHERE client_draft_id = ?", ["coding"])).toBeNull();
  });

  it("adds the completion column to an older database, treating its completed drafts as valid", async () => {
    const old = memoryDb();
    await old.execAsync(`
      CREATE TABLE drafts (id TEXT PRIMARY KEY NOT NULL, site_id TEXT NOT NULL, org_unit_id TEXT,
        completed INTEGER NOT NULL DEFAULT 0, updated_at TEXT NOT NULL, envelope TEXT NOT NULL);
    `);
    await old.runAsync("INSERT INTO drafts (id, site_id, completed, updated_at, envelope) VALUES (?, ?, ?, ?, ?)", [
      "done", "S", 1, "2026-09-30T01:00:00Z", JSON.stringify(draft("done", "2026-09-30T01:00:00Z"))
    ]);
    await old.runAsync("INSERT INTO drafts (id, site_id, completed, updated_at, envelope) VALUES (?, ?, ?, ?, ?)", [
      "open", "S", 0, "2026-09-30T02:00:00Z", JSON.stringify(draft("open", "2026-09-30T02:00:00Z"))
    ]);
    await migrate(old);
    await migrate(old);
    const ready = await completedDrafts(old);
    expect(ready.map((d) => [d.id, d.completion])).toEqual([["done", { valid: true, issues: [] }]]);
    expect(await getDraftRow(old, "open")).toMatchObject({
      server_draft_id: null,
      base_updated_at: null,
      draft_sync_dirty: 1,
      draft_sync_blocked: 0
    });
    expect(await unfinishedDraftsForSync(old)).toEqual([]);
  });

  it("keeps meta values such as the cached bootstrap", async () => {
    expect(await getMeta(db, "bootstrap")).toBeUndefined();
    await setMeta(db, "bootstrap", { context: [] });
    await setMeta(db, "bootstrap", { context: [{ site_id: "S" }] });
    expect(await getMeta(db, "bootstrap")).toEqual({ context: [{ site_id: "S" }] });
  });

  it("keeps revision work out of normal draft counts and keeps it when its project leaves access", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("normal", "2026-09-30T01:00:00Z"));
    await db.runAsync(
      "INSERT INTO revision_drafts (draft_id, project_id, state, updated_at, row_json) VALUES (?, ?, ?, ?, ?)",
      ["revision", "PROJECT2", "ready", "2026-09-30T02:00:00Z", '{"answers":"encrypted"}']
    );

    expect(await countDrafts(db)).toBe(1);
    expect(await completedDrafts(db)).toEqual([]);
    expect(await projectIds(db)).toEqual(["PROJECT1", "PROJECT2"]);
    await purgeProjectData(db, "PROJECT2");
    expect(await db.getFirstAsync("SELECT draft_id FROM revision_drafts WHERE draft_id = ?", ["revision"])).toEqual({ draft_id: "revision" });
    expect(await countDrafts(db)).toBe(1);
    expect(await countUnsentWork(db, "PROJECT2")).toBe(1);
  });

  it("purges only the revoked project's cached definitions", async () => {
    await db.execAsync(`CREATE TABLE form_definitions (
      account_id TEXT NOT NULL, project_id TEXT NOT NULL, instrument_code TEXT NOT NULL,
      composed_version TEXT NOT NULL, sha256 TEXT NOT NULL, raw_json TEXT NOT NULL, etag TEXT,
      PRIMARY KEY (account_id, project_id, instrument_code, composed_version, sha256)
    )`);
    for (const projectId of ["PROJECT1", "PROJECT2"]) {
      await db.runAsync("INSERT INTO form_definitions VALUES (?, ?, ?, ?, ?, ?, ?)", [
        "user-1", projectId, "WHO_2022_VA", "v1", "a".repeat(64), "{}", null,
      ]);
    }
    await purgeProjectData(db, "PROJECT1", "user-1");
    expect(await db.getFirstAsync("SELECT project_id FROM form_definitions WHERE project_id = ?", ["PROJECT1"])).toBeNull();
    expect(await db.getFirstAsync("SELECT project_id FROM form_definitions WHERE project_id = ?", ["PROJECT2"])).toEqual({ project_id: "PROJECT2" });
  });

  it("counts the registration still being typed in the phone total, not in a project's", async () => {
    expect(await countUnsentWork(db)).toBe(0);
    await setMeta(db, "registration-in-progress", { clientDeathId: "c1", fields: { deceased_name: "Asha" } });
    expect(await countUnsentWork(db)).toBe(1);
    expect(await countUnsentWork(db, "PROJECT1")).toBe(0);
  });

  it("keeps every unsent row and draft config of a project that leaves access, dropping only server copies", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("unsent", "2026-09-30T01:00:00Z", { Id10007: "kept" }));
    await markCompleted(db, "unsent", { valid: true, issues: [] });
    await store.save(draft("open", "2026-09-30T02:00:00Z", { Id10007: "in progress" }));
    await db.runAsync("INSERT INTO registrations (client_death_id, project_id, site_id, fields, created_at) VALUES (?, ?, ?, ?, ?)",
      ["reg", "PROJECT1", "SITE1", "{}", "2026-09-30T00:00:00Z"]);
    await db.runAsync("INSERT INTO case_actions (client_id, project_id, kind, body, created_at) VALUES (?, ?, ?, ?, ?)",
      ["act", "PROJECT1", "attempt", "{}", "2026-09-30T00:00:00Z"]);
    await db.runAsync("INSERT INTO cases (death_id, project_id, position, row) VALUES (?, ?, ?, ?)", ["case", "PROJECT1", 0, "{}"]);
    await setMeta(db, "draft-config:unsent", { projectId: "PROJECT1" });
    await setMeta(db, "units", { stale: true }, "PROJECT1");
    expect(await countUnsentWork(db, "PROJECT1")).toBe(4);

    await purgeProjectData(db, "PROJECT1");

    expect(await countUnsentWork(db, "PROJECT1")).toBe(4);
    expect(await completedDrafts(db)).toEqual([expect.objectContaining({ id: "unsent" })]);
    expect(await getDraftRow(db, "open")).toMatchObject({ completed: 0 });
    expect(await getMeta(db, "draft-config:unsent")).toEqual({ projectId: "PROJECT1" });
    expect(await db.getFirstAsync("SELECT death_id FROM cases WHERE project_id = ?", ["PROJECT1"])).toBeNull();
    expect(await getMeta(db, "units", "PROJECT1")).toBeUndefined();
    expect(await countUnsentWork(db)).toBe(4);
    expect(await countUnsentWorkByKind(db)).toEqual({ interviews: 2, registrations: 1, actions: 1, revisions: 0 });
    expect(await countUnsentWork(db, "PROJECT2")).toBe(0);
  });

  it("reopens a completed interview by compare-and-set: logged locally, answers kept, completion time dropped, refused when not completed", async () => {
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    await store.save(draft("ro", "2026-09-30T01:00:00Z", { Id10007: "keep" }));
    expect(await reopenCompletedDraft(db, "u1", "ro")).toBe("gone");
    await markCompleted(db, "ro", { valid: true, issues: [] });
    expect(await reopenCompletedDraft(db, "u1", "ro")).toBe("reopened");
    expect(await getDraftRow(db, "ro")).toMatchObject({ completed: 0 });
    const reopened = await store.load!("ro") as WhoVaDraft & { completedAt?: string; reopenedAtV1?: string[] };
    expect(reopened.data).toEqual({ Id10007: "keep" });
    expect(reopened.completedAt).toBeUndefined();
    expect(reopened.reopenedAtV1).toHaveLength(1);
    // A save from the form keeps the log; a second reopen after completing again appends to it.
    await store.save(draft("ro", "2026-09-30T02:00:00Z", { Id10007: "edited" }));
    await markCompleted(db, "ro", { valid: true, issues: [] });
    expect((await completedDrafts(db)).map((row) => row.id)).toEqual(["ro"]);
    expect(await reopenCompletedDraft(db, "u1", "ro")).toBe("reopened");
    expect(((await store.load!("ro")) as WhoVaDraft & { reopenedAtV1?: string[] }).reopenedAtV1).toHaveLength(2);
    expect(await reopenCompletedDraft(db, "u1", "ro")).toBe("gone");
  });

  it("does not reopen a completed interview held by an upload issue", async () => {
    await createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" }).save(draft("held", "2026-09-30T01:00:00Z"));
    await markCompleted(db, "held", { valid: true, issues: [] });
    await setDraftUploadIssue(db, "held", "case_conflict");
    expect(await reopenCompletedDraft(db, "u1", "held")).toBe("gone");
    expect(await getDraftRow(db, "held")).toMatchObject({ completed: 1 });
  });
});
