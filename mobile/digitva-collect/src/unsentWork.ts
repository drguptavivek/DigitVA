/**
 * The one definition of "unsent" for the Sync tab badge, the Home card and the Sync sheet.
 *
 * Unsent = what Send now (syncInterviewer -> uploadQueuedWork + syncQueuedRevisions) will try to upload from this
 * phone, across every project the account holds: completed interviews not yet uploaded, pending registrations,
 * queued contact attempts and visits, and queued (ready) revisions. Drafts still being filled in are NOT unsent;
 * they are counted apart as `inProgress`. Work Send cannot move on its own (refused, needs an edit) is listed as
 * `attention` with its last error and is not in the unsent count, so a Send that succeeds always brings the
 * count down. Counts are exact; the item list is capped at MAX_ITEMS. `unsent` counts records (an interview with
 * two photos is 1); its files are counted apart as `unsentFiles` and stay separate items with their own Ref line.
 */
import { ApiError } from "./api";
import { formatCaseNumber, phoneAlias } from "./caseNumbers";
import { describeError, recordError } from "./errorLog";
import type { Db } from "./drafts";

export const MAX_ITEMS = 50;
const ERROR_PREFIX = "senderr:";

/** Interview outcomes the server takes without a valid form. */
export const INCOMPLETE_OUTCOMES = ["partially_completed", "respondent_unavailable"] as const;

/** Whether the server will take a completed interview: the form said valid, or the outcome is an incomplete one. */
export function isUploadableVerdict(valid: boolean, outcome: unknown): boolean {
  return valid || (typeof outcome === "string" && (INCOMPLETE_OUTCOMES as readonly string[]).includes(outcome));
}

export type UnsentKind = "interview" | "registration" | "attempt" | "visit" | "revision" | "attachment";

export interface UnsentItem {
  key: string;
  kind: UnsentKind;
  /** The deceased's name when known, else the case ID, else a short local ID. */
  title: string;
  /** ready: Send now will try it. waiting: it follows a registration that is still to be sent. attention: Send cannot move it until someone edits it. */
  state: "ready" | "waiting" | "attention";
  /** The last send error (the Ref line: status, code, route; never answers or names). */
  error?: string;
  /** The server's fixed rule text when it refused the item (409 or 422), for the Sync sheet. */
  reason?: string;
}

export interface WorkSummary {
  /** Interviews, registrations, visits and revisions ready to send (ready + waiting). Files are counted apart in `unsentFiles`. */
  unsent: number;
  /** Attached files of those interviews not yet confirmed by the server (ready + waiting); each is still its own item in `items`. */
  unsentFiles?: number;
  /** Refused or needing an edit; Send now does not clear these. */
  attention: number;
  /** Drafts and revisions still being filled in; never part of unsent. */
  inProgress: number;
  /** Unsent and attention items, at most MAX_ITEMS, attention first. */
  items: UnsentItem[];
}

/** What the server (or the phone's own check) said about an item it would not take, kept with the item. */
export interface SendRefusal {
  /** The Ref line: status, code, route; never answers or names. */
  ref: string;
  status?: number;
  code?: string;
  /** The server's fixed rule text for a 409 or 422 (no answers); other statuses carry none. */
  message?: string;
  /** The question names the refusal points at, for the "Fix:" line. */
  fields?: string[];
  at: string;
}

const MAX_MESSAGE = 500;
const MAX_FIELDS = 20;

/** The refusal an error amounts to. Only a 409 or 422 contributes the server's message and fields. */
export function refusalOf(error: unknown, now = new Date()): SendRefusal {
  const refusal: SendRefusal = { ref: typeof error === "string" ? error : describeError(error), at: now.toISOString() };
  if (error instanceof ApiError) {
    refusal.status = error.status;
    if (error.code) refusal.code = error.code;
    if (error.status === 409 || error.status === 422) {
      const message = error.payload?.error;
      if (typeof message === "string" && message.trim()) refusal.message = message.trim().slice(0, MAX_MESSAGE);
      const fields = error.payload?.fields;
      if (Array.isArray(fields)) refusal.fields = fields.filter((name): name is string => typeof name === "string").slice(0, MAX_FIELDS);
    }
  }
  return refusal;
}

/** Remember the last send error of one item and file it in the error log (Ref line only). Never throws. */
export async function noteSendError(db: Db, id: string, error: unknown): Promise<void> {
  const refusal = refusalOf(error);
  recordError(`send ${refusal.ref}`);
  try {
    await db.runAsync(
      "INSERT INTO meta (key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value",
      [ERROR_PREFIX + id, JSON.stringify(refusal)],
    );
  } catch {
    // The error is already in the log; the item just shows no Ref.
  }
}

/** Forget an item's error once it is sent. */
export async function clearSendError(db: Db, id: string): Promise<void> {
  await db.runAsync("DELETE FROM meta WHERE key = ?", [ERROR_PREFIX + id]);
}

/** Every item's last refusal in one read, by item id (a value kept by an older build is just its Ref line). */
export async function sendRefusals(db: Db): Promise<Map<string, SendRefusal>> {
  const rows = await db.getAllAsync<{ key: string; value: string }>("SELECT key, value FROM meta WHERE key LIKE ?", [`${ERROR_PREFIX}%`]);
  const found = new Map<string, SendRefusal>();
  for (const { key, value } of rows) {
    try {
      const parsed: unknown = JSON.parse(value);
      if (typeof parsed === "string") found.set(key.slice(ERROR_PREFIX.length), { ref: parsed, at: "" });
      else if (parsed && typeof parsed === "object" && typeof (parsed as SendRefusal).ref === "string") found.set(key.slice(ERROR_PREFIX.length), parsed as SendRefusal);
    } catch { /* unreadable: no Ref */ }
  }
  return found;
}

/** One item's last refusal. */
export async function sendRefusal(db: Db, id: string): Promise<SendRefusal | undefined> {
  return (await sendRefusals(db)).get(id);
}

interface DraftRecord { id: string; unique_id: string | null; phone_case_seq: number | null; death_id: string | null; client_death_id: string | null; upload_issue: string | null; valid: number | null; outcome: string | null }
interface RegRecord { client_death_id: string; state: string; name: string | null; phone_case_seq: number | null }
interface ActionRecord { client_id: string; kind: string; death_id: string | null; client_death_id: string | null; state: string }
interface AttachmentRecord { id: string; draft_id: string; kind: string; unique_id: string | null; phone_case_seq: number | null }
interface RevisionRecord { draft_id: string; state: string; refusal: string | null; va_sid: string | null; name: string | null; given: string | null; surname: string | null }

/**
 * `deviceCode` (this enrolment's phone code) names a case started here before sync (`K4821-003`); without it such a
 * row keeps its short local id.
 */
export async function summariseWork(db: Db, deviceCode?: string | null): Promise<WorkSummary> {
  const [drafts, regs, actions, revisions, errors, inProgressDrafts, files] = await Promise.all([
    db.getAllAsync<DraftRecord>(
      `SELECT id, unique_id, death_id, client_death_id, upload_issue,
              COALESCE(phone_case_seq, (SELECT r.phone_case_seq FROM registrations r WHERE r.client_death_id = drafts.client_death_id)) AS phone_case_seq,
              json_extract(completion, '$.valid') AS valid, json_extract(envelope, '$.data.interview_outcome') AS outcome
       FROM drafts WHERE completed = 1 AND project_id IS NOT NULL ORDER BY updated_at`, []),
    db.getAllAsync<RegRecord>("SELECT client_death_id, state, json_extract(fields, '$.deceased_name') AS name, phone_case_seq FROM registrations ORDER BY created_at", []),
    db.getAllAsync<ActionRecord>("SELECT client_id, kind, death_id, client_death_id, state FROM case_actions ORDER BY created_at, client_id", []),
    db.getAllAsync<RevisionRecord>(
      `SELECT draft_id, state, json_extract(row_json, '$.refusal_code') AS refusal, json_extract(row_json, '$.va_sid') AS va_sid,
              json_extract(row_json, '$.deceased_name') AS name, json_extract(row_json, '$.prefill.deceased.givenNames') AS given,
              json_extract(row_json, '$.prefill.deceased.surname') AS surname
       FROM revision_drafts ORDER BY updated_at DESC, draft_id`, []),
    sendRefusals(db),
    db.getFirstAsync<{ n: number }>("SELECT COUNT(*) AS n FROM drafts WHERE completed = 0", []),
    // Each file of a completed interview the server has not confirmed (docs/policy/phone-attachments.md, decision 5).
    db.getAllAsync<AttachmentRecord>(
      `SELECT a.id AS id, a.draft_id AS draft_id, a.kind AS kind, d.unique_id AS unique_id, d.phone_case_seq AS phone_case_seq
         FROM attachments a JOIN drafts d ON d.id = a.draft_id
        WHERE d.completed = 1 AND a.uploaded_at IS NULL ORDER BY a.created_at, a.id`, []),
  ]);
  const shown = (row: { unique_id?: string | null; phone_case_seq: number | null }) =>
    formatCaseNumber(row.unique_id, { phoneAlias: phoneAlias(deviceCode, row.phone_case_seq) }) || null;
  const stuckRegs = new Set(regs.filter((reg) => reg.state !== "pending").map((reg) => reg.client_death_id));
  const items: UnsentItem[] = [];
  const add = (item: Omit<UnsentItem, "error"> & { id: string; issue?: string | null }) => {
    const { id, issue, ...rest } = item;
    const last = errors.get(id);
    items.push({ ...rest, ...((last?.ref ?? issue) ? { error: last?.ref ?? issue! } : {}), ...(last?.message ? { reason: last.message } : {}) });
  };

  const draftState = new Map<string, UnsentItem["state"]>();
  for (const d of drafts) {
    const waitsOnStuck = Boolean(d.client_death_id && !d.death_id && (!regs.some((r) => r.client_death_id === d.client_death_id) || stuckRegs.has(d.client_death_id!)));
    const ok = !d.upload_issue && isUploadableVerdict(d.valid === 1, d.outcome);
    add({
      key: `d:${d.id}`, id: d.id, kind: "interview", title: shown(d) ?? d.id.slice(0, 8),
      state: !ok || waitsOnStuck ? "attention" : d.client_death_id && !d.death_id ? "waiting" : "ready",
      issue: d.upload_issue ?? (!ok ? "not_ready" : waitsOnStuck ? "registration_not_sent" : null),
    });
    draftState.set(d.id, items[items.length - 1]!.state);
  }
  // A file waits, or needs attention, with its interview; it is unsent work of its own, with its own Ref line.
  for (const f of files) {
    const state = draftState.get(f.draft_id) ?? "ready";
    add({ key: `f:${f.id}`, id: f.id, kind: "attachment", title: shown(f) ?? f.draft_id.slice(0, 8), state, issue: state === "attention" ? "not_ready" : null });
  }
  for (const r of regs) {
    add({ key: `r:${r.client_death_id}`, id: r.client_death_id, kind: "registration", title: r.name ?? shown(r) ?? r.client_death_id.slice(0, 8), state: r.state === "pending" ? "ready" : "attention", issue: r.state === "pending" ? null : "needs_edit" });
  }
  for (const a of actions) {
    const waits = !a.death_id;
    const bad = a.state !== "pending" || (waits && (!a.client_death_id || stuckRegs.has(a.client_death_id) || !regs.some((r) => r.client_death_id === a.client_death_id)));
    add({ key: `a:${a.client_id}`, id: a.client_id, kind: a.kind === "visit" ? "visit" : "attempt", title: (a.death_id ?? a.client_death_id ?? a.client_id).slice(0, 8), state: bad ? "attention" : waits ? "waiting" : "ready", issue: bad ? (a.state !== "pending" ? "needs_edit" : "registration_not_sent") : null });
  }
  let revisionsEditing = 0;
  for (const v of revisions) {
    if (v.state === "editing") { revisionsEditing += 1; continue; }
    const name = v.name ?? ([v.given, v.surname].filter(Boolean).join(" ") || null);
    add({ key: `v:${v.draft_id}`, id: v.draft_id, kind: "revision", title: name ?? v.va_sid ?? v.draft_id.slice(0, 8), state: v.state === "ready" ? "ready" : "attention", issue: v.refusal });
  }
  const attention = items.filter((item) => item.state === "attention");
  const sendable = items.filter((item) => item.state !== "attention");
  return {
    unsent: sendable.filter((item) => item.kind !== "attachment").length,
    unsentFiles: sendable.filter((item) => item.kind === "attachment").length,
    attention: attention.length,
    inProgress: Number(inProgressDrafts?.n ?? 0) + revisionsEditing,
    items: [...attention, ...sendable].slice(0, MAX_ITEMS),
  };
}
