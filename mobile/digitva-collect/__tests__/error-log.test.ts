/**
 * The local error log: Ref-only content, no personal fields, a 50,000-row / 30-day cap (debug lines pruned first),
 * the encrypted store as its only home, and the exported .tar.gz. Storage runs on a real SQLite engine (node:sqlite), as drafts.test.ts does.
 */
import { DatabaseSync } from "node:sqlite";
import { gunzipSync, strFromU8 } from "fflate";
import { Platform, Share } from "react-native";

import { ApiError } from "../src/api";
import en from "../src/strings/en.json";
import { countUnsentWork, migrate, type Db } from "../src/drafts";
import { recordDebug, setDebugLoggingSince } from "../src/debugLog";
import {
  buildErrorExport,
  MAX_ERRORS,
  flushErrors,
  pendingErrors,
  recordError,
  recordToastError,
  resetErrorLog,
  setErrorRoute,
  setErrorWriter,
  type ErrorEntry,
} from "../src/errorLog";
import { EXPORT_MAX_ENTRIES, exportErrors } from "../src/errorExport";
import { allErrors, readErrors, writeErrors } from "../src/errorLogDb";
import { errorText } from "../src/ui";

const mockShare = jest.spyOn(Share, "share");
const mockWritten = new Map<string, Uint8Array>();
const mockShareAndDelete = jest.fn(async (_file: unknown, _mime: string) => undefined);
const mockRemoveFile = jest.fn();
jest.mock("../src/standalone/shareFile", () => ({
  cacheFile: (name: string) => ({ name, uri: `file:///cache/${name}`, create: () => undefined, write: (bytes: Uint8Array) => void mockWritten.set(name, bytes) }),
  shareAndDelete: (file: unknown, mime: string) => mockShareAndDelete(file, mime),
  sweepExportLeftovers: () => undefined,
}));
jest.mock("../src/mediaFiles", () => ({ removeFile: (uri: string) => mockRemoveFile(uri) }));
let mockOpenDb: Db | undefined;
jest.mock("../src/interviewerDb", () => ({ firstUnlockedDb: () => mockOpenDb }));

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

const entry = (n: number, at = new Date(Date.UTC(2026, 9, 1, 0, n)).toISOString()): ErrorEntry => ({
  at, appVersion: "0.3.2", route: "/worklist", what: `HTTP 500 e${n}`, device: "Acme X", android: "14",
});

beforeEach(() => {
  resetErrorLog();
  setErrorWriter(undefined);
  mockOpenDb = undefined;
  mockShare.mockReset().mockResolvedValue({ action: "sharedAction" });
  mockShareAndDelete.mockClear();
  mockRemoveFile.mockClear();
  mockWritten.clear();
});

describe("what is recorded", () => {
  it("files the Ref content of an error, with the route, version and device", () => {
    setErrorRoute("/worklist");
    const error = new ApiError(502, "bad_gateway", undefined, undefined, undefined, "/api/v1/cases/:id", "GET");
    errorText(error);
    const [only] = pendingErrors();
    expect(only).toMatchObject({ route: "/worklist", what: "HTTP 502 bad_gateway GET /api/v1/cases/:id" });
    expect(Object.keys(only).sort()).toEqual(["android", "appVersion", "at", "device", "route", "what"]);
    expect(only.at).toMatch(/Z$/);
  });

  it("keeps no names, long numbers, paths or server text from a device error", () => {
    errorText(new Error('no such row "Asha Devi" phone 9876543210 at file:///data/user/0/x/iv.db'));
    const [only] = pendingErrors();
    expect(only.what).not.toMatch(/Asha|9876543210|iv\.db/);
    expect(only.what).toContain("no such row");
  });

  it("records messages that carry no Ref line too (offline, rate limited)", () => {
    errorText(new TypeError("Network request failed"));
    errorText(new ApiError(429, "rate_limited"));
    expect(pendingErrors().map((e) => e.what)).toEqual(["network", "HTTP 429 rate_limited"]);
  });

  it("files a repeat of the same error on the same screen once", () => {
    for (let i = 0; i < 5; i += 1) errorText(new ApiError(500, "boom"));
    expect(pendingErrors()).toHaveLength(1);
  });

  it("files an error toast only when its text is a fixed app string and errorText did not just record it", () => {
    recordToastError("Sent 3. Not accepted 0. Still on this phone 1."); // carries numbers: not a dictionary string
    expect(pendingErrors()).toHaveLength(0);
    errorText(new ApiError(500, "boom"));
    recordToastError(en.errGeneric); // the same failure, echoed by the toast
    expect(pendingErrors()).toHaveLength(1);
    resetErrorLog();
    recordToastError(en.noCollectionAccess);
    expect(pendingErrors().map((e) => e.what)).toEqual([`toast: ${en.noCollectionAccess}`]);
  });
});

describe("storage", () => {
  it("waits in memory while locked, then moves into the open store", async () => {
    const db = memoryDb();
    await migrate(db);
    setErrorWriter(async (entries) => {
      if (!mockOpenDb) return false;
      await writeErrors(mockOpenDb, entries);
      return true;
    });
    recordError("HTTP 500 first");
    await flushErrors();
    expect(pendingErrors()).toHaveLength(1);
    mockOpenDb = db;
    await flushErrors();
    expect(pendingErrors()).toHaveLength(0);
    expect((await readErrors(db)).map((e) => e.what)).toEqual(["HTTP 500 first"]);
  });

  // MAX_ERRORS rows already stored, `debugEvery`-th of them a detailed-logging line, all inside the age window.
  async function fullStore(db: Db, now: number, debugEvery: number) {
    await db.runAsync(
      `WITH RECURSIVE n(i) AS (SELECT 0 UNION ALL SELECT i + 1 FROM n WHERE i < ? - 1)
       INSERT INTO error_log (at, app_version, route, what, device, android)
       SELECT ?, '0.3.2', '/worklist', CASE WHEN i % ? = 0 THEN 'debug: old ' || i ELSE 'HTTP 500 old ' || i END, 'Acme X', '14' FROM n`,
      [MAX_ERRORS, new Date(now - 60_000).toISOString(), debugEvery],
    );
  }
  const count = async (db: Db, like = "%") =>
    (await db.getFirstAsync<{ n: number }>("SELECT COUNT(*) AS n FROM error_log WHERE what LIKE ?", [like]))!.n;

  it("keeps 50,000 rows: over the cap the oldest debug lines go first, real errors stay", async () => {
    expect(MAX_ERRORS).toBe(50_000);
    const db = memoryDb();
    await migrate(db);
    const now = Date.UTC(2026, 9, 2);
    await fullStore(db, now, 2);
    const errorsBefore = await count(db, "HTTP 500 old %");
    expect(errorsBefore).toBe(MAX_ERRORS / 2);
    await writeErrors(db, Array.from({ length: 10 }, (_, i) => entry(i, new Date(now).toISOString())), now);
    expect(await count(db)).toBe(MAX_ERRORS);
    expect(await count(db, "HTTP 500 old %")).toBe(errorsBefore);
    expect(await count(db, "HTTP 500 e%")).toBe(10);
    // The ten oldest debug lines (0, 2 ... 18) went; the next one stays.
    expect(await count(db, "debug: old 18")).toBe(0);
    expect(await count(db, "debug: old 20")).toBe(1);
  });

  it("with no debug lines left, drops the oldest errors to hold the cap", async () => {
    const db = memoryDb();
    await migrate(db);
    const now = Date.UTC(2026, 9, 2);
    await fullStore(db, now, MAX_ERRORS + 1); // only row 0 is a debug line
    await writeErrors(db, Array.from({ length: 3 }, (_, i) => entry(i, new Date(now).toISOString())), now);
    expect(await count(db)).toBe(MAX_ERRORS);
    expect(await count(db, "debug: %")).toBe(0);
    expect(await count(db, "HTTP 500 old 1")).toBe(0);
    expect(await count(db, "HTTP 500 old 2")).toBe(0);
    expect(await count(db, "HTTP 500 old 3")).toBe(1);
    expect(await count(db, "HTTP 500 e%")).toBe(3);
  });

  it("prunes by the at index and the rowid, never a sort of the whole table", async () => {
    const db = memoryDb();
    await migrate(db);
    const plan = async (sql: string) => (await db.getAllAsync<{ detail: string }>(`EXPLAIN QUERY PLAN ${sql}`, [])).map((r) => r.detail).join(" | ");
    expect(await plan("DELETE FROM error_log WHERE at < '2026'")).toMatch(/ix_error_log_at/);
    // The below-cap check reads the id span with two rowid searches, never a scan.
    expect(await plan("SELECT (SELECT MAX(id) FROM error_log) - (SELECT MIN(id) FROM error_log) + 1 AS n")).not.toMatch(/SCAN error_log/);
    expect(await plan("SELECT id FROM error_log WHERE what LIKE 'debug: %' ORDER BY id LIMIT 10")).not.toMatch(/TEMP B-TREE/);
  });

  it("in memory, a full buffer drops the oldest debug line before any real error", () => {
    setDebugLoggingSince(Date.now());
    try {
      recordError("HTTP 500 kept");
      for (let i = 0; i < 49; i += 1) recordDebug(`line ${i}`);
      for (let i = 49; i < 120; i += 1) recordDebug(`line ${i}`);
      expect(pendingErrors()).toHaveLength(50);
      expect(pendingErrors()[0].what).toBe("HTTP 500 kept");
      for (let i = 0; i < 60; i += 1) recordError(`HTTP 500 e${i}`);
      const whats = pendingErrors().map((e) => e.what);
      expect(whats).toHaveLength(50);
      expect(whats.some((what) => what.startsWith("debug: "))).toBe(false);
      // Only once no debug line is left do the oldest errors go.
      expect(whats).not.toContain("HTTP 500 kept");
      expect(whats.at(-1)).toBe("HTTP 500 e59");
      recordDebug("late");
      expect(pendingErrors().map((e) => e.what)).not.toContain("debug: late");
    } finally {
      setDebugLoggingSince(undefined);
    }
  });

  it("drops entries older than 30 days", async () => {
    const db = memoryDb();
    await migrate(db);
    const now = Date.UTC(2026, 9, 31);
    await writeErrors(db, [entry(1, "2026-09-20T00:00:00.000Z"), entry(2, "2026-10-20T00:00:00.000Z")], now);
    expect((await readErrors(db)).map((e) => e.what)).toEqual(["HTTP 500 e2"]);
  });

  it("is a table of the interviewer's own store, so sign-out and wipe (which delete that file) remove it", async () => {
    const db = memoryDb();
    await migrate(db);
    const tables = await db.getAllAsync<{ name: string }>("SELECT name FROM sqlite_master WHERE type = 'table' AND name = 'error_log'", []);
    expect(tables).toHaveLength(1);
    const columns = await db.getAllAsync<{ name: string }>("PRAGMA table_info(error_log)", []);
    expect(columns.map((c) => c.name)).toEqual(["id", "at", "app_version", "route", "what", "device", "android"]);
  });

  it("does not count as unsent work", async () => {
    const db = memoryDb();
    await migrate(db);
    await writeErrors(db, [entry(1)]);
    expect(await countUnsentWork(db)).toBe(0);
  });
});

describe("export", () => {
  it("writes a header with build, device and time, then entries newest first", () => {
    const { name, text, shown } = buildErrorExport([entry(2), entry(1)], new Date("2026-10-23T10:00:00Z"));
    expect(name).toBe("digitva-errors-2026-10-23.txt");
    expect(text).toContain("File: digitva-errors-2026-10-23.txt");
    expect(text).toContain("Exported: 2026-10-23T10:00:00.000Z");
    expect(text).toContain("App: DigitVA v");
    expect(text.indexOf("e2")).toBeLessThan(text.indexOf("e1"));
    expect(shown).toBe(2);
  });

  describe("device line by platform", () => {
    const original = { OS: Platform.OS, constants: Platform.constants, isPad: (Platform as { isPad?: boolean }).isPad };
    const setPlatform = (os: string, constants: object, isPad = false) => {
      Object.defineProperty(Platform, "OS", { value: os, configurable: true });
      Object.defineProperty(Platform, "constants", { value: constants, configurable: true });
      Object.defineProperty(Platform, "isPad", { value: isPad, configurable: true });
    };
    afterEach(() => setPlatform(original.OS, original.constants, original.isPad === true));

    it("names Android with the brand, model and release on Android", () => {
      setPlatform("android", { Brand: "Acme", Model: "X1", Release: "14" });
      const { text } = buildErrorExport([entry(1)], new Date("2026-10-23T10:00:00Z"));
      expect(text).toContain("Device: Acme X1, Android 14");
      expect(text).toContain("| Acme X, Android 14");
    });

    it("names the iPhone and the iOS version on iOS, keeping the stored field names", () => {
      setPlatform("ios", { systemName: "iOS", osVersion: "18.1" });
      errorText(new ApiError(502, "bad_gateway", undefined, undefined, undefined, "/api/v1/cases/:id", "GET"));
      const [only] = pendingErrors();
      expect(only).toMatchObject({ device: "iPhone", android: "18.1" });
      expect(Object.keys(only).sort()).toEqual(["android", "appVersion", "at", "device", "route", "what"]);
      const { text } = buildErrorExport([entry(1)], new Date("2026-10-23T10:00:00Z"));
      expect(text).toContain("Device: iPhone, iOS 18.1");
      expect(text).toContain("| Acme X, iOS 14");
      expect(text).not.toContain("Android");
    });

    it("names an iPad and its system name", () => {
      setPlatform("ios", { systemName: "iPadOS", osVersion: "18.1" }, true);
      const { text } = buildErrorExport([], new Date("2026-10-23T10:00:00Z"));
      expect(text).toContain("Device: iPad, iPadOS 18.1");
    });
  });

  it("cuts the oldest entries to fit and says so", () => {
    const many = Array.from({ length: 400 }, (_, i) => entry(399 - i));
    const { text, shown } = buildErrorExport(many, new Date("2026-10-23T10:00:00Z"), 5_000);
    expect(shown).toBeLessThan(400);
    expect(text).toMatch(/older entries left out/);
    expect(text.length).toBeLessThan(5_200);
  });

  it("shares one .tar.gz holding the text file through the share sheet, then deletes it", async () => {
    const db = memoryDb();
    await migrate(db);
    // A recent entry: writes prune by the real clock (MAX_ERROR_AGE_DAYS).
    await writeErrors(db, [entry(1, new Date().toISOString()), { ...entry(2, new Date().toISOString()), what: "toast: त्रुटि" }]);
    mockOpenDb = db;
    expect(await exportErrors(new Date("2026-10-23T10:00:00Z"))).toBe(2);
    expect(mockShareAndDelete).toHaveBeenCalledTimes(1);
    const [file, mime] = mockShareAndDelete.mock.calls[0] as [{ name: string; uri: string }, string];
    expect(file.name).toBe("digitva-errors-2026-10-23.tar.gz");
    expect(mime).toBe("application/gzip");
    expect(mockRemoveFile).toHaveBeenCalledWith(file.uri);
    const tar = gunzipSync(mockWritten.get(file.name)!);
    const header = tar.subarray(0, 512);
    expect(strFromU8(header.subarray(0, 30)).replace(/\0.*$/, "")).toBe("digitva-errors-2026-10-23.txt");
    const size = parseInt(strFromU8(header.subarray(124, 135)), 8);
    const text = strFromU8(tar.subarray(512, 512 + size));
    expect(text).toContain("HTTP 500 e1");
    expect(text).toContain("toast: त्रुटि");
    expect(mockShare).not.toHaveBeenCalled();
    expect((await allErrors()).length).toBe(2);
  });

  it("exports only the newest EXPORT_MAX_ENTRIES and says how many the phone holds", async () => {
    const db = memoryDb();
    await migrate(db);
    const now = Date.now();
    const over = EXPORT_MAX_ENTRIES + 5;
    // Written oldest first, so the highest ids (and later times) are the newest.
    await writeErrors(db, Array.from({ length: over }, (_, i) => ({ ...entry(i, new Date(now - (over - i) * 1000).toISOString()), what: `HTTP 500 n${i}` })));
    mockOpenDb = db;
    expect(await exportErrors(new Date(now))).toBe(EXPORT_MAX_ENTRIES);
    const [file] = mockShareAndDelete.mock.calls.at(-1) as unknown as [{ name: string }];
    const tar = gunzipSync(mockWritten.get(file.name)!);
    const size = parseInt(strFromU8(tar.subarray(124, 135)), 8);
    const text = strFromU8(tar.subarray(512, 512 + size));
    expect(text).toContain(`Entries: ${EXPORT_MAX_ENTRIES} (the newest; ${over} on the phone)`);
    expect(text).toContain(`HTTP 500 n${over - 1} `);
    expect(text).toContain(`HTTP 500 n5 `);
    expect(text).not.toContain("HTTP 500 n4 ");
    expect(text).not.toContain("HTTP 500 n0 ");
  });

  it("shares nothing when the log is empty", async () => {
    expect(await exportErrors()).toBe(0);
    expect(mockShareAndDelete).not.toHaveBeenCalled();
  });
});
