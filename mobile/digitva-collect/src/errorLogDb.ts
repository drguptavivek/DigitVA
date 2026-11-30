/**
 * Storage of the local error log in the open, encrypted interviewer store (table `error_log`, created by
 * migrate in src/drafts.ts). It is deleted with the store on sign-out, revoke or wipe. Capped at MAX_ERRORS
 * entries and MAX_ERROR_AGE_DAYS days, both enforced once per written batch; over the cap, detailed-logging
 * ("debug: ") rows go before real errors.
 */
import type { Db } from "./drafts";
import { DEBUG_PREFIX, MAX_ERROR_AGE_DAYS, MAX_ERRORS, pendingErrors, setErrorWriter, type ErrorEntry } from "./errorLog";
import { firstUnlockedDb } from "./interviewerDb";

export async function writeErrors(db: Db, entries: ErrorEntry[], now = Date.now()): Promise<void> {
  for (const e of entries) {
    await db.runAsync(
      "INSERT INTO error_log (at, app_version, route, what, device, android) VALUES (?, ?, ?, ?, ?, ?)",
      [e.at, e.appVersion, e.route, e.what, e.device, e.android],
    );
  }
  // ix_error_log_at serves the age rule.
  await db.runAsync("DELETE FROM error_log WHERE at < ?", [new Date(now - MAX_ERROR_AGE_DAYS * 86_400_000).toISOString()]);
  // Two rowid lookups: rows can be no more than the id span, so below the cap (the usual case) nothing is counted.
  const span = await db.getFirstAsync<{ n: number | null }>(
    "SELECT (SELECT MAX(id) FROM error_log) - (SELECT MIN(id) FROM error_log) + 1 AS n", []);
  if (Number(span?.n ?? 0) <= MAX_ERRORS) return;
  const row = await db.getFirstAsync<{ n: number }>("SELECT COUNT(*) AS n FROM error_log", []);
  const excess = Number(row?.n ?? 0) - MAX_ERRORS;
  if (excess <= 0) return;
  // Oldest debug lines first (a rowid walk that stops at `excess` matches), then the oldest rows of any kind.
  // ponytail: at the cap each batch counts the table (covering index) and the debug walk passes every older real
  // error; with few debug rows left it walks the whole table. Fine for 50,000 short rows; a partial index on debug
  // rows and a kept row count are the upgrade if a phone shows it.
  const debug = await db.runAsync(
    "DELETE FROM error_log WHERE id IN (SELECT id FROM error_log WHERE what LIKE ? ORDER BY id LIMIT ?)",
    [`${DEBUG_PREFIX}%`, excess],
  );
  const removed = debug && typeof debug === "object" && "changes" in debug ? Number(debug.changes) : 0;
  if (removed >= excess) return;
  // Recounted rather than trusting `changes`, so a driver that reports none never over-deletes.
  await db.runAsync(
    "DELETE FROM error_log WHERE id IN (SELECT id FROM error_log ORDER BY id LIMIT max(0, (SELECT COUNT(*) FROM error_log) - ?))",
    [MAX_ERRORS],
  );
}

/** Stored entries, newest first. */
export async function readErrors(db: Db, limit = MAX_ERRORS): Promise<ErrorEntry[]> {
  const rows = await db.getAllAsync<{ at: string; app_version: string; route: string; what: string; device: string; android: string }>(
    "SELECT at, app_version, route, what, device, android FROM error_log ORDER BY id DESC LIMIT ?",
    [limit],
  );
  return rows.map((r) => ({ at: r.at, appVersion: r.app_version, route: r.route, what: r.what, device: r.device, android: r.android }));
}

/** Every stored entry plus those still waiting for the store, newest first; `limit` keeps only the newest. */
export async function allErrors(limit = MAX_ERRORS): Promise<ErrorEntry[]> {
  const db = firstUnlockedDb();
  const pending = pendingErrors().reverse().slice(0, limit);
  const stored = db && pending.length < limit ? await readErrors(db, limit - pending.length) : [];
  return [...pending, ...stored];
}

/** How many entries the log holds (stored plus waiting), for the export header. */
export async function errorCount(): Promise<number> {
  const db = firstUnlockedDb();
  const row = db ? await db.getFirstAsync<{ n: number }>("SELECT COUNT(*) AS n FROM error_log", []) : null;
  return (row?.n ?? 0) + pendingErrors().length;
}

/** Route new entries into whichever store is open; false while locked keeps them buffered. */
export function installErrorLog(): () => void {
  setErrorWriter(async (entries) => {
    const db = firstUnlockedDb();
    if (!db) return false;
    await writeErrors(db, entries);
    return true;
  });
  return () => setErrorWriter(undefined);
}
