/**
 * "Detailed logging" (docs/policy/expo-client.md, "Local error log" > "Detailed logging"): a device-level switch,
 * off by default, that turns itself off 24 hours after it was turned on. While on, `recordDebug` files one-line
 * activity entries into the local error log, marked "debug:". Same privacy rule as errors: counts, statuses,
 * codes, masked routes and short local ids only; never answers, names, tokens, bodies or query strings.
 *
 * Kept apart from errorLog.ts so api.ts can import it without an import cycle (errorLog.ts installs the sink), and
 * free of native modules so every screen and test that loads api.ts still loads; the stored switch is read and
 * written by src/debugLogSetting.ts.
 */
export const DEBUG_LOGGING_MS = 24 * 60 * 60 * 1000;

let since: number | undefined;
let sink: ((what: string) => void) | undefined;

/** Install the function that files a debug line (errorLog.ts does this when it loads). */
export function setDebugSink(next: ((what: string) => void) | undefined): void {
  sink = next;
}

/** Set when detailed logging was turned on (ms), or undefined for off; src/debugLogSetting.ts stores it. */
export function setDebugLoggingSince(next: number | undefined): void {
  since = next;
}

/** When detailed logging was turned on (ms), or undefined when off or 24 hours have passed since. */
export function debugLoggingSince(now = Date.now()): number | undefined {
  if (since === undefined || now - since < 0 || now - since >= DEBUG_LOGGING_MS) return undefined;
  return since;
}

/**
 * File one activity line while detailed logging is on; a no-op otherwise. Pass a function to build the line only
 * when it will be kept. Never throws.
 */
export function recordDebug(what: string | (() => string)): void {
  if (debugLoggingSince() === undefined || !sink) return;
  try {
    sink(typeof what === "function" ? what() : what);
  } catch {
    // Logging must never throw into the code it describes.
  }
}
