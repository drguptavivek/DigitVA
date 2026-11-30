/**
 * Detailed logging (docs/policy/expo-client.md, "Detailed logging"): off by default, on for 24 hours, and while on
 * one "debug:" line per request, draft save and uncaught error, with no bodies, query strings, tokens or answers.
 */
import { DatabaseSync } from "node:sqlite";

import type { WhoVaDraft } from "@drguptavivek/who-2022-va";

const mockSecure = new Map<string, string>();
jest.mock("expo-secure-store", () => ({
  WHEN_UNLOCKED_THIS_DEVICE_ONLY: 0,
  getItemAsync: jest.fn(async (key: string) => mockSecure.get(key) ?? null),
  setItemAsync: jest.fn(async (key: string, value: string) => void mockSecure.set(key, value)),
  deleteItemAsync: jest.fn(async (key: string) => void mockSecure.delete(key)),
}));

import { ApiError, requestJson } from "../src/api";
import { DEBUG_LOGGING_MS, debugLoggingSince, recordDebug, setDebugLoggingSince } from "../src/debugLog";
import { loadDebugLogging, setDebugLogging } from "../src/debugLogSetting";
import { createDraftStore, migrate, type Db } from "../src/drafts";
import { OfflineError } from "../src/network";
import { buildErrorExport, installJsErrorHandler, pendingErrors, recordError, resetErrorLog, setPerformanceErrorCounter, stackFrames } from "../src/errorLog";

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

function response(body: unknown, status = 200): Response {
  return {
    status, ok: status >= 200 && status < 300, redirected: false,
    headers: { get: (name: string) => (name.toLowerCase() === "content-type" ? "application/json" : null) },
    json: async () => body,
  } as unknown as Response;
}

const whats = () => pendingErrors().map((entry) => entry.what);

beforeEach(() => {
  mockSecure.clear();
  resetErrorLog();
  setDebugLoggingSince(undefined);
});
afterEach(() => jest.restoreAllMocks());

describe("the switch", () => {
  it("records nothing while off, and marked lines that are not counted as errors while on", async () => {
    const counter = jest.fn();
    setPerformanceErrorCounter(counter);
    recordDebug("before");
    expect(pendingErrors()).toHaveLength(0);

    await setDebugLogging(true);
    expect(mockSecure.get("debug_logging_since")).toBeDefined();
    recordDebug("one");
    recordDebug("one");
    recordDebug(() => "lazy");
    expect(whats()).toEqual(["debug: one", "debug: one", "debug: lazy"]);
    expect(counter).not.toHaveBeenCalled();

    await setDebugLogging(false);
    expect(mockSecure.has("debug_logging_since")).toBe(false);
    recordDebug("after");
    expect(whats()).not.toContain("debug: after");
  });

  it("turns itself off 24 hours after it was turned on", async () => {
    const on = Date.now() - DEBUG_LOGGING_MS + 1000;
    await setDebugLogging(true, on);
    expect(debugLoggingSince()).toBe(on);
    expect(debugLoggingSince(on + DEBUG_LOGGING_MS)).toBeUndefined();
    // In memory too: a switch turned on 24 hours ago records nothing more.
    setDebugLoggingSince(Date.now() - DEBUG_LOGGING_MS);
    recordDebug("expired");
    expect(pendingErrors()).toHaveLength(0);
    // Past the 24 hours: the next start-up reads it as off and removes the stored value.
    mockSecure.set("debug_logging_since", String(Date.now() - DEBUG_LOGGING_MS - 1));
    expect(await loadDebugLogging()).toBeUndefined();
    expect(mockSecure.has("debug_logging_since")).toBe(false);
    recordDebug("late");
    expect(pendingErrors()).toHaveLength(0);
  });

  it("reads the stored switch at start-up; a corrupt value is off", async () => {
    mockSecure.set("debug_logging_since", String(Date.now() - 1000));
    expect(await loadDebugLogging()).toBeDefined();
    mockSecure.set("debug_logging_since", "junk");
    expect(await loadDebugLogging()).toBeUndefined();
  });
});

describe("HTTP lines", () => {
  it("log method, masked route, status and time; never the body, query or token", async () => {
    await setDebugLogging(true);
    jest.spyOn(globalThis, "fetch").mockResolvedValueOnce(response({ ok: true }));
    await requestJson("https://server.example", "/api/v1/intake/cases/12345678-aaaa/visit?name=Secret", {
      method: "POST", token: "TOKEN-123", body: { answer: "Private answer" },
    });
    jest.spyOn(globalThis, "fetch").mockResolvedValueOnce(response({ code: "case_closed", error: "Server free text" }, 409));
    await expect(requestJson("https://server.example", "/api/v1/intake/cases/42", { token: "TOKEN-123" })).rejects.toBeInstanceOf(ApiError);
    jest.spyOn(globalThis, "fetch").mockRejectedValueOnce(new TypeError("Network request failed"));
    await expect(requestJson("https://server.example", "/api/v1/me", { token: "TOKEN-123" })).rejects.toBeInstanceOf(TypeError);

    const lines = whats().filter((what) => what.startsWith("debug: http"));
    expect(lines).toHaveLength(3);
    expect(lines[0]).toMatch(/^debug: http POST \/api\/v1\/intake\/cases\/:id\/visit 200 \d+ms$/);
    expect(lines[1]).toMatch(/^debug: http GET \/api\/v1\/intake\/cases\/:id 409 case_closed \d+ms$/);
    expect(lines[2]).toMatch(/^debug: http GET \/api\/v1\/me network \d+ms$/);
    const all = whats().join("\n");
    for (const secret of ["Secret", "TOKEN", "Private", "Server free text", "server.example", "?"]) expect(all).not.toContain(secret);
  });

  it("log a server code that is not a short machine code as code?", async () => {
    await setDebugLogging(true);
    jest.spyOn(globalThis, "fetch").mockResolvedValueOnce(response({ code: "Ramesh Kumar refused" }, 400));
    await expect(requestJson("https://server.example", "/api/v1/me", { token: "TOKEN-123" })).rejects.toBeInstanceOf(ApiError);
    const line = whats().find((what) => what.startsWith("debug: http"));
    expect(line).toMatch(/^debug: http GET \/api\/v1\/me 400 code\? \d+ms$/);
  });
});

describe("draft saves", () => {
  it("log the short id, section and answer count, never answer values", async () => {
    const db = memoryDb();
    await migrate(db);
    await setDebugLogging(true);
    const store = createDraftStore(db, { projectId: "PROJECT1", siteId: "SITE1" });
    const draft: WhoVaDraft = {
      schemaVersion: 1, formVersion: "f1", id: "abcdef0123456789", instrumentId: "who-va-2022", instrumentVersion: "1",
      currentSection: "s2", createdAt: "2026-09-30T00:00:00Z", updatedAt: "2026-09-30T01:00:00Z",
      data: { Id10007: "Ramesh Kumar", Id10476: "Narrative text" } as unknown as WhoVaDraft["data"],
    };
    await store.save(draft);
    const line = whats().find((what) => what.startsWith("debug: draft save"));
    expect(line).toMatch(/^debug: draft save abcdef01 s2 answers=2 ok \d+ms$/);
    const all = whats().join("\n");
    for (const value of ["Ramesh", "Narrative", "Id10007", "abcdef0123456789"]) expect(all).not.toContain(value);
  });
});

describe("uncaught JS errors", () => {
  type Handler = (error: unknown, isFatal?: boolean) => void;
  let installed: Handler;
  const previous = jest.fn();
  beforeEach(() => {
    previous.mockReset();
    installed = previous;
    (globalThis as { ErrorUtils?: unknown }).ErrorUtils = {
      getGlobalHandler: () => installed,
      setGlobalHandler: (next: Handler) => { installed = next; },
    };
  });
  afterEach(() => {
    delete (globalThis as { ErrorUtils?: unknown }).ErrorUtils;
  });

  function boom(): Error {
    const error = new Error("Bad value 'Ramesh Kumar' at 123456");
    error.stack = [
      "Error: Bad value 'Ramesh Kumar' at 123456",
      "    at render (address at index.android.bundle:1:23456)",
      "    at http://10.0.2.2:8081/index.bundle?platform=android&token=x:120:7",
      "    at native",
    ].join("\n");
    return error;
  }

  it("files the error always, chains the previous handler, and adds frames only while detailed logging is on", async () => {
    const uninstall = installJsErrorHandler();
    const error = boom();
    installed(error, true);
    expect(previous).toHaveBeenCalledWith(error, true);
    // The class name only: the message never reaches the log, scrubbed or not.
    expect(whats()).toEqual(["js error fatal Error"]);

    await setDebugLogging(true);
    installed(new TypeError("other"), false);
    const withStack = boom();
    installed(withStack, false);
    expect(whats()).toContain("debug: js stack index.android.bundle:1:23456 < index.bundle:120:7");
    expect(whats().join("\n")).not.toContain("Ramesh");
    expect(whats().join("\n")).not.toContain("token");

    uninstall();
    expect(installed).toBe(previous);
  });

  it("installs once: a second install returns the same uninstall and does not stack handlers", () => {
    const uninstall = installJsErrorHandler();
    const ours = installed;
    expect(ours).not.toBe(previous);
    expect(installJsErrorHandler()).toBe(uninstall);
    expect(installed).toBe(ours);
    installed(new Error("x"), false);
    expect(previous).toHaveBeenCalledTimes(1);
    expect(whats()).toEqual(["js error Error"]);
    uninstall();
    expect(installed).toBe(previous);
    // After the uninstall a fresh install works again.
    const again = installJsErrorHandler();
    expect(again).not.toBe(uninstall);
    again();
    expect(installed).toBe(previous);
  });

  it("files release-build unhandled rejections, keeping the offline and network rules", () => {
    const globals = globalThis as { __DEV__?: boolean; HermesInternal?: unknown };
    const dev = globals.__DEV__;
    let onUnhandled: ((id: number, rejection: unknown) => void) | undefined;
    globals.__DEV__ = false;
    globals.HermesInternal = { enablePromiseRejectionTracker: (options: { onUnhandled: typeof onUnhandled }) => { onUnhandled = options.onUnhandled; } };
    const counter = jest.fn();
    setPerformanceErrorCounter(counter);
    try {
      const uninstall = installJsErrorHandler();
      onUnhandled!(1, new OfflineError());
      expect(pendingErrors()).toHaveLength(0);
      onUnhandled!(2, new Error("Boom with 'Ramesh'"));
      expect(whats()).toEqual(["js unhandled rejection Error"]);
      expect(counter).toHaveBeenCalledTimes(1);
      // The uninstall silences the tracker (Hermes cannot remove it).
      uninstall();
      onUnhandled!(3, new Error("later"));
      expect(whats()).toHaveLength(1);
    } finally {
      globals.__DEV__ = dev;
      delete globals.HermesInternal;
    }
  });

  it("reads frames only, never the message line", () => {
    const error = new Error("value:42");
    error.stack = "Error: value:42\n    at f (app.js:3:9)";
    expect(stackFrames(error)).toBe("app.js:3:9");
    expect(stackFrames("not an error")).toBe("");
  });
});

describe("the export", () => {
  it("marks debug lines and says whether detailed logging is on", async () => {
    const now = new Date();
    expect(buildErrorExport([], now).text).toContain("Detailed logging: off");
    await setDebugLogging(true, now.getTime() - 1000);
    recordError("HTTP 500");
    recordDebug("http GET /api/v1/me 200 5ms");
    const { text } = buildErrorExport([...pendingErrors()].reverse(), now);
    expect(text).toContain(`Detailed logging: on since ${new Date(now.getTime() - 1000).toISOString()}`);
    expect(text).toMatch(/\| debug: http GET \/api\/v1\/me 200 5ms \|/);
    expect(text).toMatch(/\| HTTP 500 \|/);
  });
});
