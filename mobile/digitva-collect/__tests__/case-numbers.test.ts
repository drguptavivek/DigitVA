/** Case numbers on the phone and the browser (docs/policy/case-numbers.md): display, search, the list rows and the local migration. */
import { DatabaseSync } from "node:sqlite";
import type { WhoVaDraft } from "@drguptavivek/who-2022-va";

import { caseLabel, caseNumberKey, caseNumberKeys, formatCaseNumber, fullCaseNumber, phoneAlias } from "../src/caseNumbers";
import { saveRegistration, type CaseDetail, type Registration } from "../src/cases";
import { createDraftStore, getDraftRow, markCompleted, migrate, type Db } from "../src/drafts";
import { caseNumberLabel } from "../src/ui/caseSupport";
import { matchesSearch } from "../src/ui/caseSearch";
import { buildInterviewItems, filterInterviews, type InterviewSources, type ListedDraft } from "../src/ui/interviewRows";
import { summariseWork } from "../src/unsentWork";

function memoryDb(): Db {
  const db = new DatabaseSync(":memory:");
  return {
    execAsync: async (sql) => void db.exec(sql),
    runAsync: async (sql, params) => db.prepare(sql).run(...params),
    getAllAsync: async <T,>(sql: string, params: Array<string | number | null>) => db.prepare(sql).all(...params) as T[],
    getFirstAsync: async <T,>(sql: string, params: Array<string | number | null>) => (db.prepare(sql).get(...params) as T | undefined) ?? null,
    closeAsync: async () => db.close(),
  };
}
const draft = (id: string): WhoVaDraft => ({
  schemaVersion: 1, formVersion: "f1", id, instrumentId: "who-va-2022", instrumentVersion: "1", currentSection: "s1",
  createdAt: "2026-09-30T00:00:00Z", updatedAt: "2026-09-30T00:00:00Z", data: {} as WhoVaDraft["data"],
});

describe("display", () => {
  test("caseLabel prefers the case number with /n and [alias], and falls back without one", () => {
    expect(caseLabel({ case_number: "XMP001-000123", interview_seq: 2, phone_alias: "K4821-003" }, "MASK-1")).toBe("XMP001-000123/2 [K4821-003]");
    expect(caseLabel({ case_number: "XMP001-000123", interview_seq: 1, phone_alias: null }, "MASK-1")).toBe("XMP001-000123");
    expect(caseLabel({ case_number: null, phone_alias: "K4821-003" }, "MASK-1")).toBe("MASK-1");
    expect(caseLabel({}, "MASK-1")).toBe("MASK-1");
  });

  test("phone alias: code and counter padded to 3 digits, growing to 4 after 999; nothing without a code", () => {
    expect(phoneAlias("K4821", 3)).toBe("K4821-003");
    expect(phoneAlias("K4821", 999)).toBe("K4821-999");
    expect(phoneAlias("K4821", 1000)).toBe("K4821-1000");
    expect(phoneAlias(undefined, 3)).toBeNull();
    expect(phoneAlias("K4821", null)).toBeNull();
    expect(phoneAlias("K4821", 0)).toBeNull();
  });

  test("before sync the alias alone; after sync the number with or without the alias; /n from 2, never /1", () => {
    expect(formatCaseNumber(null, { phoneAlias: "K4821-003" })).toBe("K4821-003");
    expect(formatCaseNumber(null)).toBe("");
    expect(formatCaseNumber("XMP001-000123", { phoneAlias: "K4821-003" })).toBe("XMP001-000123 [K4821-003]");
    expect(formatCaseNumber("XMP001-000123")).toBe("XMP001-000123");
    expect(formatCaseNumber("XMP001-000123", { interviewSeq: 1 })).toBe("XMP001-000123");
    expect(formatCaseNumber("XMP001-000123", { interviewSeq: 2 })).toBe("XMP001-000123/2");
    expect(formatCaseNumber("XMP001-000123", { interviewSeq: 3, phoneAlias: "K4821-003" })).toBe("XMP001-000123/3 [K4821-003]");
  });

  test("a masked id loses only its import stamp, new and old shapes alike; anything else as given", () => {
    expect(fullCaseNumber("XMP001-000123_172313647")).toBe("XMP001-000123");
    expect(fullCaseNumber("AAM02-000008_055434341")).toBe("AAM02-000008");
    expect(fullCaseNumber("XMP001-000123")).toBe("XMP001-000123");
    expect(fullCaseNumber("CODER-MASKED-1")).toBe("CODER-MASKED-1");
    expect(caseNumberLabel("PHC01-000274_172313647")).toBe("PHC01-000274");
    expect(caseNumberLabel("XMP001-000123", { interview_seq: 2, phone_alias: "K4821-003" })).toBe("XMP001-000123/2 [K4821-003]");
  });
});

describe("search", () => {
  const fields = ["Asha Devi", "XMP001-000123", "K4821-003"];
  test.each(["XMP001-000123", "xmp001 123", "xmp001 - 000123", "000123", "123", "K4821-003", "k4821-3", "K4821 3", "XMP001-000123/1"])(
    "%s finds the case", (query) => {
      expect(matchesSearch(fields, query)).toBe(true);
    });

  test("an old id stays searchable in any spelling", () => {
    expect(matchesSearch(["XM01-000123"], "xm01 123")).toBe(true);
    expect(matchesSearch(["XM01-000123"], "XM01-000123")).toBe(true);
  });

  test("other numbers do not match", () => {
    expect(matchesSearch(fields, "XMP001-000124")).toBe(false);
    expect(matchesSearch(fields, "XMP001-000123/2")).toBe(false);
    expect(matchesSearch(fields, "K4821-004")).toBe(false);
    expect(matchesSearch(fields, "ICMR01-000123")).toBe(false);
  });

  test("the second interview answers to /2, not /1; an alias counter alone names nothing", () => {
    expect(caseNumberKeys("XMP001-000123/2")).toEqual(expect.arrayContaining(["xmp001-123/2", "123/2"]));
    expect(matchesSearch(["XMP001-000123/2"], "xmp001-123/2")).toBe(true);
    expect(matchesSearch(["XMP001-000123/2"], "XMP001-000123/1")).toBe(false);
    expect(caseNumberKeys("K4821-003")).toEqual(["k4821-3"]);
  });

  test("keys ignore case, spaces and leading zeros; all zeros stays a number; prose is not a number", () => {
    expect(caseNumberKey(" Xmp001 - 000123 ")).toBe("xmp001-123");
    expect(caseNumberKey("000")).toBe("0");
    expect(caseNumberKey("2026-10-03")).toBeNull();
    expect(caseNumberKey("Asha Devi")).toBeNull();
    expect(caseNumberKeys("Asha Devi")).toEqual([]);
  });
});

describe("Interviews list rows", () => {
  const sources = (over: Partial<InterviewSources>): InterviewSources => ({
    drafts: [], registrations: [], cases: [], onlineCases: [], submitted: [], revisions: [], ...over,
  });
  const localDraft = (over: Partial<ListedDraft>): ListedDraft => ({
    id: "aaaaaaaa-0000-4000-8000-000000000001", project_id: "P1", site_id: "S1", org_unit_id: null, completed: 0,
    updated_at: "2026-12-15T00:00:00Z", death_id: null, unique_id: null, client_death_id: null, ...over,
  });
  const registration = (seq: number | null): Registration => ({
    client_death_id: "bbbbbbbb-0000-4000-8000-000000000001", project_id: "P1", site_id: "S1", org_unit_id: null,
    fields: { deceased_name: "Asha", deceased_sex: "female", date_of_death: "2026-12-01" } as Registration["fields"],
    state: "pending", created_at: "2026-12-15T00:00:00Z", phone_case_seq: seq,
  });

  test("a case started here shows its alias before sync when the phone has a code, and nothing without one", () => {
    const withCode = buildInterviewItems(sources({ drafts: [localDraft({ phone_case_seq: 3 })], registrations: [registration(4)], deviceCode: "K4821" }));
    expect(withCode.map((item) => [item.title, item.caseId])).toEqual([
      ["K4821-003", undefined],
      ["Asha", "K4821-004"],
    ]);
    expect(filterInterviews(withCode, "all", "k4821-3").map((item) => item.title)).toEqual(["K4821-003"]);
    const withoutCode = buildInterviewItems(sources({ drafts: [localDraft({ phone_case_seq: 3 })], registrations: [registration(4)] }));
    expect(withoutCode.map((item) => item.caseId)).toEqual(["aaaaaaaa", undefined]);
    expect(withoutCode.map((item) => item.caseLabel)).toEqual([undefined, undefined]);
  });

  test("after sync: the number with the alias, or alone; a later interview adds /n, the first never /1", () => {
    const row = (deathId: string, extra: Partial<CaseDetail>) => ({
      death_id: deathId, project_id: "P1", unique_id: "XMP001-000123", state: "submitted", unit_name: null,
      deceased_name: null, updated_at: "2026-12-15T00:00:00Z", my_draft_id: null, ...extra,
    }) as unknown as InterviewSources["onlineCases"][number];
    const items = buildInterviewItems(sources({ onlineCases: [
      row("d1", { phone_alias: "K4821-003" }),
      row("d2", { unique_id: "XMP001-000124", phone_alias: null, interview_seq: 1 }),
      row("d3", { unique_id: "XMP001-000125", interview_seq: 2 }),
    ] }));
    expect(items.map((item) => item.title).sort()).toEqual(["XMP001-000123 [K4821-003]", "XMP001-000124", "XMP001-000125/2"]);
    expect(filterInterviews(items, "all", "K4821-3").map((item) => item.title)).toEqual(["XMP001-000123 [K4821-003]"]);
    expect(filterInterviews(items, "all", "xmp001 125").map((item) => item.title)).toEqual(["XMP001-000125/2"]);
  });

  test("the search finds a renumbered case by its old id in any spelling, and a draft of it too", () => {
    const case_ = { death_id: "d1", project_id: "P1", unique_id: "XMP001-000123", state: "registered", deceased_name: "Asha", updated_at: "", old_ids: ["SC01-000285"] } as never;
    const items = buildInterviewItems(sources({
      onlineCases: [case_, { ...(case_ as object), death_id: "d2", unique_id: "XMP001-000124", old_ids: undefined } as never],
      drafts: [localDraft({ death_id: "d2", unique_id: "XMP001-000124" })],
    }));
    for (const query of ["SC01-000285", "sc01-000285", "SC01 285", "000285"]) {
      expect(filterInterviews(items, "all", query).map((item) => item.deathId)).toEqual(["d1"]);
    }
    expect(filterInterviews(items, "all", "SC01-000999")).toEqual([]);
    const withDraft = buildInterviewItems(sources({ onlineCases: [case_], drafts: [localDraft({ death_id: "d1", unique_id: "XMP001-000123" })] }));
    expect(filterInterviews(withDraft, "drafts", "sc01 285")).toHaveLength(1);
  });

  test("a draft waiting on a registration made here shows that registration's alias", () => {
    const items = buildInterviewItems(sources({
      drafts: [localDraft({ client_death_id: "bbbbbbbb-0000-4000-8000-000000000001" })], registrations: [registration(4)], deviceCode: "K4821",
    }));
    expect(items.map((item) => item.caseLabel)).toEqual(["K4821-004", "K4821-004"]);
  });

  test("a draft of a synced case shows the case number and the case's alias", () => {
    const items = buildInterviewItems(sources({
      drafts: [localDraft({ death_id: "d1", unique_id: "XMP001-000123", phone_case_seq: 3 })],
      onlineCases: [{ death_id: "d1", project_id: "P1", unique_id: "XMP001-000123", state: "registered", phone_alias: "K4821-003", deceased_name: "Asha", updated_at: "" } as never],
      deviceCode: "K4821",
    }));
    expect(items[0]).toMatchObject({ title: "Asha", caseId: "XMP001-000123 [K4821-003]" });
  });
});

describe("the phone store", () => {
  test("the migration adds the counter column without touching existing drafts or registrations", async () => {
    const db = memoryDb();
    await migrate(db);
    await createDraftStore(db, { projectId: "P1", siteId: "S1" }).save(draft("aaaaaaaa-0000-4000-8000-000000000001"));
    await markCompleted(db, "aaaaaaaa-0000-4000-8000-000000000001", { valid: true, issues: [] });
    await saveRegistration(db, { project_id: "P1", client_death_id: "bbbbbbbb-0000-4000-8000-000000000001", site_id: "S1", fields: { deceased_name: "A", deceased_sex: "male", date_of_death: "2026-09-29" } });
    // The store as an older build left it: no counter columns.
    await db.execAsync("ALTER TABLE drafts DROP COLUMN phone_case_seq; ALTER TABLE registrations DROP COLUMN phone_case_seq;");
    const before = await db.getFirstAsync<{ envelope: string }>("SELECT envelope FROM drafts", []);
    expect(before?.envelope).toBeTruthy();
    await migrate(db);
    const row = await getDraftRow(db, "aaaaaaaa-0000-4000-8000-000000000001");
    expect(row).toMatchObject({ completed: 1, phone_case_seq: null });
    expect((await db.getFirstAsync<{ envelope: string }>("SELECT envelope FROM drafts", []))?.envelope).toBe(before?.envelope);
    expect(await db.getFirstAsync("SELECT client_death_id, phone_case_seq FROM registrations", [])).toEqual({
      client_death_id: "bbbbbbbb-0000-4000-8000-000000000001", phone_case_seq: null,
    });
    // A second run is a no-op.
    await migrate(db);
    expect(await db.getAllAsync("SELECT id FROM drafts", [])).toHaveLength(1);
  });

  test("the unsent-work list names a case started here by its alias once the phone has a code", async () => {
    const db = memoryDb();
    await migrate(db);
    await createDraftStore(db, { projectId: "P1", siteId: "S1", phoneCaseSeq: async () => 5 }).save(draft("aaaaaaaa-0000-4000-8000-000000000001"));
    await markCompleted(db, "aaaaaaaa-0000-4000-8000-000000000001", { valid: true, issues: [] });
    expect((await summariseWork(db, "K4821")).items.map((item) => item.title)).toEqual(["K4821-005"]);
    expect((await summariseWork(db)).items.map((item) => item.title)).toEqual(["aaaaaaaa"]);
  });

  test("an unsent interview on a registration made here is named by the registration's alias", async () => {
    const db = memoryDb();
    await migrate(db);
    const reg = "bbbbbbbb-0000-4000-8000-000000000001";
    await saveRegistration(db, { project_id: "P1", client_death_id: reg, site_id: "S1", fields: { deceased_name: "A", deceased_sex: "male", date_of_death: "2026-09-29" } }, async () => 9);
    await createDraftStore(db, { projectId: "P1", siteId: "S1", binding: { projectId: "P1", clientDeathId: reg } }).save(draft("aaaaaaaa-0000-4000-8000-000000000001"));
    await markCompleted(db, "aaaaaaaa-0000-4000-8000-000000000001", { valid: true, issues: [] });
    expect((await summariseWork(db, "K4821")).items.find((item) => item.kind === "interview")?.title).toBe("K4821-009");
  });
});
