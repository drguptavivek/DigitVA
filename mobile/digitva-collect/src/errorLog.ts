/**
 * The phone's local error log (docs/policy/expo-client.md, "Local error log"). An entry is the same content as
 * the on-screen Ref line: status, code, method and masked route, or the native function and cause. Never
 * answers, names, tokens, phone numbers or server free text. Entries wait in a small memory buffer until an
 * interviewer's encrypted store is open (src/errorLogDb.ts writes them there); nothing is written in plaintext.
 */
import { Platform } from "react-native";

import { ApiError, loggableCode } from "./api";
import { APP_VERSION } from "./appVersion";
import { DEBUG_LOGGING_MS, debugLoggingSince, recordDebug, setDebugSink } from "./debugLog";
import { uiTextKnown } from "./i18n";
import { isFetchFailure, networkSpell, OfflineError } from "./network";
import { deviceFamilyLabel } from "./platformFamily";

export interface ErrorEntry {
  at: string;
  appVersion: string;
  route: string;
  what: string;
  device: string;
  android: string;
}

export const MAX_ERRORS = 50_000;
/** Detailed-logging lines start with this; they are dropped before real errors, in memory and in the store. */
export const DEBUG_PREFIX = "debug: ";
export const MAX_ERROR_AGE_DAYS = 30;
/** Entries held in memory while the store is locked; the oldest debug line goes first, then the oldest error. */
const BUFFER_MAX = 50;
/** The same error on the same screen within this window is one entry (a render calling errorText twice). */
const DUPLICATE_MS = 60_000;
/** A toast right after an errorText call shows that error again; not a second entry. */
const TOAST_ECHO_MS = 2_000;

type Writer = (entries: ErrorEntry[]) => Promise<boolean>;
type Counter = () => void;

let route = "";
let writer: Writer | undefined;
let flushing = false;
let lastRecordedAt = 0;
/** The network spell a "network" failure was last filed in: one entry per spell, not per attempt. */
let networkLoggedSpell = -1;
let performanceErrorCounter: Counter | undefined;
let performanceCrashCounter: Counter | undefined;
const buffer: ErrorEntry[] = [];
const lastSeen = new Map<string, number>();

/** The screen errors are filed under (a pathname such as "/worklist"; params never included). */
export function setErrorRoute(pathname: string): void {
  route = pathname.slice(0, 60);
}

/** Install (or remove) the function that stores entries; it resolves false while no store is open. */
export function setErrorWriter(next: Writer | undefined): void {
  writer = next;
}

/** Optional aggregate-only hook. The callback receives no error text or other diagnostic data. */
export function setPerformanceErrorCounter(next: Counter | undefined): void {
  performanceErrorCounter = next;
}

/** Optional aggregate-only hook for the app's fatal-error handler. */
export function setPerformanceCrashCounter(next: Counter | undefined): void {
  performanceCrashCounter = next;
}

/** Record one sanitized fatal event without retaining its message, stack, route or payload. */
export function recordPerformanceCrash(): void {
  try {
    performanceCrashCounter?.();
  } catch {
    // Diagnostics must never throw into the fatal-error path.
  }
}

/** Entries not stored yet (the store is locked); the export includes them. */
export const pendingErrors = (): ErrorEntry[] => [...buffer];

/** Test hook: forget every buffered entry and the duplicate guard. */
export function resetErrorLog(): void {
  buffer.length = 0;
  lastSeen.clear();
  lastRecordedAt = 0;
  networkLoggedSpell = -1;
  route = "";
  flushing = false;
  performanceErrorCounter = undefined;
  performanceCrashCounter = undefined;
}

/**
 * The scrubbed description of a failure: the middle of the Ref line. Quoted text is masked unless it is a bare
 * identifier path (a native function name such as 'NativeDatabase.prepareAsync'); unquoted file paths are
 * masked; "code 5" survives (under 4 digits).
 */
export function describeError(error: unknown): string {
  if (error instanceof ApiError) {
    return [`HTTP ${error.status}`, error.code && loggableCode(error.code), error.path && `${error.method ?? "GET"} ${error.path}`].filter(Boolean).join(" ");
  }
  if (error instanceof OfflineError) return "offline";
  if (isFetchFailure(error)) return "network";
  if (error instanceof Error) {
    const msg = error.message
      .replace(/(["'`])(.*?)\1/g, (_, q, body) => (/^[A-Za-z_]\w*(\.[A-Za-z_]\w*)*$/.test(body) && body.length <= 60 ? q + body + q : `${q}…${q}`))
      .replace(/(file:\/\/|content:\/\/|\/data\/|\/storage\/|\/sdcard\/)[^\s"'`]*/g, "file:…")
      .replace(/\d{4,}/g, "#")
      .replace(/\s+/g, " ")
      .slice(0, 160);
    return `${error.name} ${msg}`.trim();
  }
  return "unknown";
}

type PlatformConstants = { Brand?: string; Model?: string; Release?: string; systemName?: string; osVersion?: string };

/**
 * The device and OS version stored with each entry. The field stays `android` (the stored shape and the
 * error-log column do not change); on iOS it holds the iOS version and the device is "iPhone" or "iPad", since
 * iOS reports no model name to the app without a native call.
 */
function deviceInfo(): { device: string; android: string } {
  const constants = (Platform.constants ?? {}) as PlatformConstants;
  if (Platform.OS === "ios") {
    const version = constants.osVersion ?? (Platform.Version === undefined ? undefined : String(Platform.Version));
    return { device: deviceFamilyLabel(), android: version || "unknown" };
  }
  return { device: [constants.Brand, constants.Model].filter(Boolean).join(" ") || "unknown", android: constants.Release ?? "unknown" };
}

/** The OS name printed before the stored version in the export: "Android" on Android, else the system's own name. */
function systemLabel(): string {
  if (Platform.OS !== "ios") return "Android";
  return ((Platform.constants ?? {}) as PlatformConstants).systemName || "iOS";
}

/** File one error. Fire and forget: logging must never throw into the code that reports the error. */
export function recordError(what: string): void {
  const now = Date.now();
  const at = new Date(now).toISOString();
  const key = `${route}|${what}`;
  const duplicate = now - (lastSeen.get(key) ?? 0) < DUPLICATE_MS;
  lastRecordedAt = now;
  // Offline is a known state, not a fault; a real network failure is filed once per offline spell.
  if (what === "offline") return;
  if (what === "network") {
    if (networkLoggedSpell === networkSpell()) return;
    networkLoggedSpell = networkSpell();
  }
  if (duplicate) return;
  try {
    performanceErrorCounter?.();
  } catch {
    // Diagnostics must never throw into the error path.
  }
  if (lastSeen.size > 100) lastSeen.clear();
  lastSeen.set(key, now);
  pushEntry(at, what);
}

function pushEntry(at: string, what: string): void {
  buffer.push({ at, appVersion: APP_VERSION, route, what: what.slice(0, 200), ...deviceInfo() });
  if (buffer.length > BUFFER_MAX) {
    // Debug lines never push out a real error while one of them remains.
    const debug = buffer.findIndex((entry) => entry.what.startsWith(DEBUG_PREFIX));
    buffer.splice(debug === -1 ? 0 : debug, 1);
  }
  void flushErrors();
}

// Detailed logging files its lines here, marked "debug:". Not deduplicated (each line is one event) and never
// counted as an error for telemetry or the toast echo.
setDebugSink((what) => pushEntry(new Date().toISOString(), `${DEBUG_PREFIX}${what}`));

/** An error toast that did not come through errorText: filed only when its text is a fixed app string. */
export function recordToastError(text: string): void {
  if (Date.now() - lastRecordedAt < TOAST_ECHO_MS || !uiTextKnown(text)) return;
  recordError(`toast: ${text.slice(0, 120)}`);
}

/**
 * Drop buffered detailed-logging lines (lockAll): they belong to the interviewer whose store just closed and must
 * not be filed into the next one to unlock. Real errors stay buffered (they are device-level).
 */
export function dropBufferedDebug(): void {
  for (let i = buffer.length - 1; i >= 0; i -= 1) if (buffer[i].what.startsWith(DEBUG_PREFIX)) buffer.splice(i, 1);
}

/** Move buffered entries into the open store. Safe to call often; a failed write keeps them buffered. */
export async function flushErrors(): Promise<void> {
  if (!writer || flushing || buffer.length === 0) return;
  flushing = true;
  const batch = [...buffer];
  try {
    // By identity: entries may have been evicted from anywhere in the buffer while the write ran.
    if (await writer(batch)) {
      const written = new Set(batch);
      for (let i = buffer.length - 1; i >= 0; i -= 1) if (written.has(buffer[i])) buffer.splice(i, 1);
    }
  } catch {
    // Stays buffered; the next flush retries.
  } finally {
    flushing = false;
  }
}

/** The export text: a header (build, device, time), then entries newest first, cut to `maxChars`. */
export function buildErrorExport(entries: ErrorEntry[], now: Date, maxChars = 60_000, total = entries.length): { name: string; text: string; shown: number } {
  const date = now.toISOString().slice(0, 10);
  const name = `digitva-errors-${date}.txt`;
  const { device, android } = deviceInfo();
  const system = systemLabel();
  const since = debugLoggingSince(now.getTime());
  const detailed = since === undefined ? "off" : `on since ${new Date(since).toISOString()}, until ${new Date(since + DEBUG_LOGGING_MS).toISOString()}`;
  let text = [`File: ${name}`, `App: DigitVA v${APP_VERSION}`, `Device: ${device}, ${system} ${android}`, `Exported: ${now.toISOString()}`, `Detailed logging: ${detailed}`, total > entries.length ? `Entries: ${entries.length} (the newest; ${total} on the phone)` : `Entries: ${entries.length}`, ""].join("\n");
  let shown = 0;
  for (const entry of entries) {
    const line = `${entry.at} | v${entry.appVersion} | ${entry.route || "-"} | ${entry.what} | ${entry.device}, ${system} ${entry.android}\n`;
    if (text.length + line.length > maxChars) {
      text += `… ${entries.length - shown} older entries left out to fit the share sheet.\n`;
      break;
    }
    text += line;
    shown += 1;
  }
  return { name, text, shown };
}

type GlobalErrorHandler = (error: unknown, isFatal?: boolean) => void;
type ErrorUtilsLike = { getGlobalHandler(): GlobalErrorHandler; setGlobalHandler(handler: GlobalErrorHandler): void };
type HermesLike = { enablePromiseRejectionTracker?(options: { allRejections: boolean; onUnhandled(id: number, rejection: unknown): void; onHandled(): void }): void };

/** The top `count` stack frames as file:line:column (file name only, no path, query or source text). */
export function stackFrames(error: unknown, count = 5): string {
  if (!(error instanceof Error) || typeof error.stack !== "string") return "";
  // V8 and Hermes start the stack with "Name: message"; drop it so message text is never read as a frame.
  const head = String(error);
  const stack = error.stack.startsWith(head) ? error.stack.slice(head.length) : error.stack;
  const frames: string[] = [];
  // Frame lines only: "at fn (file:1:2)" or "fn@file:1:2".
  for (const line of stack.split("\n")) {
    if (!/^\s*at\s|@/.test(line)) continue;
    const match = /([^\s/()@?#]+?)(?:\?[^\s:()]*)?:(\d+)(?::(\d+))?\)?\s*$/.exec(line);
    if (match) frames.push([match[1], match[2], match[3]].filter(Boolean).join(":"));
    if (frames.length >= count) break;
  }
  return frames.join(" < ");
}

/**
 * An uncaught error's class name only: the message can hold anything (answers, server text), so it is never read.
 * Offline and network keep recordError's own rules (offline is not filed; network once per spell).
 */
function recordJsError(kind: string, error: unknown, fatal?: boolean): void {
  const name = error instanceof Error && /^[A-Za-z_$][\w$.]{0,59}$/.test(error.name) ? error.name : error instanceof Error ? "Error" : typeof error;
  recordError(error instanceof OfflineError ? "offline" : isFetchFailure(error) ? "network" : `js ${kind}${fatal ? " fatal" : ""} ${name}`);
  // Frames are read only while detailed logging is on.
  if (debugLoggingSince() === undefined) return;
  const frames = stackFrames(error);
  if (frames) recordDebug(`js stack ${frames}`);
}

let installed: (() => void) | undefined;
let trackerEnabled = false;

/**
 * File every uncaught JS error (always, as an error) and, while detailed logging is on, its top stack frames.
 * Chains the handler already installed (React Native's red box / crash path), so behaviour is unchanged. A fatal
 * error is in the memory buffer before the previous handler runs and its flush to the store has started, but the
 * flush is asynchronous and the app may die first. Release builds also file unhandled promise rejections through
 * Hermes' tracker (React Native enables it only in dev). The tracker (the `promise` package's rejection-tracking
 * contract) waits for a late handler before onUnhandled (2 s; 100 ms for ReferenceError, TypeError, RangeError), so
 * a rejection handled in the same tick never reaches it; `allRejections` stays true, as false would file only those
 * three types. Idempotent: a second install returns the first uninstall. The uninstall restores the previous handler
 * and silences the tracker (there is no call to remove it).
 */
export function installJsErrorHandler(): () => void {
  if (installed) return installed;
  const utils = (globalThis as { ErrorUtils?: ErrorUtilsLike }).ErrorUtils;
  if (!utils) return () => undefined;
  const previous = utils.getGlobalHandler();
  utils.setGlobalHandler((error, isFatal) => {
    try {
      recordJsError("error", error, isFatal);
    } catch {
      // Never let logging stop the app's own handler.
    }
    previous(error, isFatal);
  });
  const hermes = (globalThis as { HermesInternal?: HermesLike }).HermesInternal;
  if (!__DEV__ && !trackerEnabled && hermes?.enablePromiseRejectionTracker) {
    trackerEnabled = true;
    hermes.enablePromiseRejectionTracker({
      allRejections: true,
      onUnhandled: (_id, rejection) => {
        if (installed) recordJsError("unhandled rejection", rejection);
      },
      onHandled: () => undefined,
    });
  }
  const uninstall = () => {
    if (installed !== uninstall) return;
    installed = undefined;
    utils.setGlobalHandler(previous);
  };
  installed = uninstall;
  return uninstall;
}
