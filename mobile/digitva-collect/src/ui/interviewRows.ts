/**
 * The phone's Interviews list as data (pure, no I/O): every local draft, pending registration, downloaded or
 * fetched case, submitted interview and local revision becomes one item with one status badge and at most one
 * primary action. The same items feed the Home dashboard counts, so the two screens never disagree.
 */
import type { CaseDetail, CaseRow, Registration } from "../cases";
import { canStartDeathInterview, deathPhoneUrl } from "../deathWorkflow";
import type { DraftRow } from "../drafts";
import { revisionRefusalKey } from "../errorMessages";
import { t, uiLanguageTag, type StringKey } from "../i18n";
import { revisionName } from "../revisionLabel";
import type { SendRefusal } from "../unsentWork";
import type { RevisionRow, SubmittedRevisionSummary } from "../revisions";
import { otherDraftWarning } from "./CaseCard";
import { matchesSearch } from "./caseSearch";
import { formatCaseNumber, phoneAlias } from "../caseNumbers";
import type { CaseBadge } from "./CaseCard";

export type InterviewKind = "drafts" | "todo" | "sent" | "revisions";
export type InterviewFilter = "all" | InterviewKind;
export const INTERVIEW_FILTERS: InterviewFilter[] = ["all", "drafts", "todo", "sent", "revisions"];

export function parseInterviewFilter(value: string | string[] | undefined): InterviewFilter {
  const one = Array.isArray(value) ? value[0] : value;
  return INTERVIEW_FILTERS.includes(one as InterviewFilter) ? (one as InterviewFilter) : "all";
}

export type InterviewAction =
  | { type: "resume"; draft: DraftRow; label: string }
  | { type: "reopen"; draft: DraftRow; label: string }
  | { type: "case"; deathId: string; projectId: string; label: string }
  | { type: "registration"; clientDeathId: string; label: string }
  | { type: "revise"; source: SubmittedRevisionSummary | RevisionRow; label: string };

export interface InterviewItem {
  key: string;
  kind: InterviewKind;
  title: string;
  caseId?: string;
  ageYears?: number | null;
  sex?: string | null;
  dateOfDeath?: string | null;
  unit?: string;
  /** The case behind the row, for the card's call icon and support text (absent for a local-only draft or registration). */
  deathId?: string;
  projectId?: string;
  uniqueId?: string;
  /** The case number as shown (`XMP001-000123/2 [K4821-003]`, or `K4821-003` before sync), for copy text and labels. */
  caseLabel?: string;
  /** The card shows a call icon: a downloaded case with a dialable number, or a listed row that says it has one. */
  hasPhone?: boolean;
  /** The downloaded case's first dialable number, held in memory only; absent for a listed row (fetched on tap). */
  phone?: string;
  badge: { label: string; tone?: "neutral" | "accent" | "warning" };
  /** Absent when nothing can be done with the row (a ready draft held by an upload issue). */
  action?: InterviewAction;
  /** Extra lines under the facts: server-state notices, upload issues, a revision's status. */
  lines: Array<{ text: string; tone?: "error" }>;
  /** A draft the demo limit refused: the card offers a retry beside its Resume. */
  retryDemo?: DraftRow;
  /** The button label for retryDemo (the demo limit and a held 409 retry differ in wording). */
  retryLabel?: string;
  /** A draft never sent (in progress, no server copy, no refusal): the card offers Delete draft. */
  deletable?: DraftRow;
  /** The card's one key time ("Started 24 Oct 2026, 10:42 am"), in the UI language and the phone's time zone. */
  timeText?: string;
  search: Array<string | null | undefined>;
  updatedAt: string;
}

/** A listed draft with the deceased's name from its own answers (Id10017 + Id10018), when it has one. */
export type ListedDraft = DraftRow & { deceased_name?: string | null };

export interface InterviewSources {
  drafts: ListedDraft[];
  registrations: Registration[];
  cases: CaseDetail[];
  onlineCases: CaseRow[];
  submitted: SubmittedRevisionSummary[];
  revisions: RevisionRow[];
  /** The last server refusal of each local item, by draft id or client death id. */
  refusals?: Map<string, SendRefusal>;
  /** The shell's last sync, so an undated "another interviewer started this" line can say how fresh it is. */
  sync?: { lastAt?: number };
  /** This enrolment's phone code (`K4821`): a case started here shows `K4821-003` before sync. None: nothing shown. */
  deviceCode?: string | null;
}

const TERMINAL_CASE_STATES = new Set(["completed", "submitted", "cancelled", "closed", "duplicate", "not_codeable"]);

/** A downloaded case and a fetched page row, as one flat shape. */
interface FlatCase {
  death_id: string; project_id: string; unique_id: string; state: string; unit_name: string | null;
  name?: string | null; sex?: string | null; age?: number | null; died?: string | null; village?: string | null;
  updated_at: string; other_draft_active?: boolean; other_draft_started_at?: string | null; other_draft_started_by?: string | null;
  other_complete_interview?: boolean; code_now?: boolean; my_draft_id: string | null;
  /** The register stored only the year (1 July placeholder): show just the year. Absent from older servers. */
  diedYearOnly?: boolean; hasPhone?: boolean; phone?: string;
  phone_alias?: string | null; interview_seq?: number | null; old_ids?: string[];
  /** A send-back or reopen is open (the server's case row and detail); absent from older servers. */
  revision_requested?: boolean;
}

/** A case or submitted interview's shown number: `XMP001-000123`, `/n` from the second interview, `[alias]` after. */
const shownNumber = (row: { unique_id?: string | null; phone_alias?: string | null; interview_seq?: number | null }): string =>
  formatCaseNumber(row.unique_id, { interviewSeq: row.interview_seq, phoneAlias: row.phone_alias });

const yearOnlyFlag = (...sources: unknown[]): boolean =>
  sources.some((source) => (source as { date_of_death_year_only?: unknown } | null | undefined)?.date_of_death_year_only === true);

/** "2026" for a year-only date of death, else the formatted date. */
export const diedText = (died: string | null | undefined, yearOnly: boolean | undefined): string | null =>
  yearOnly && died ? died.slice(0, 4) : dateOnly(died);

/**
 * Register statuses of the Reported deaths groups; the server's `REPORTED_INTERVIEWED_STATUSES` and
 * `REPORTED_CLOSED_STATUSES` and `REPORTED_REFUSED_STATUSES` (app/services/web_intake/register_access.py). The card badge below follows these
 * sets, so a chip and its cards agree; every other status is Waiting.
 */
export const REPORTED_INTERVIEWED_STATES: ReadonlySet<string> = new Set(["submitted"]);
export const REPORTED_CLOSED_STATES: ReadonlySet<string> = new Set(["cancelled", "duplicate"]);
export const REPORTED_REFUSED_STATES: ReadonlySet<string> = new Set(["refused"]);

/** A Reported deaths card's badge (design board Deaths): Interviewed, Closed (cancelled or duplicate), Refused, else Waiting for interview. */
export function deathStateBadge(state: string): CaseBadge {
  if (REPORTED_INTERVIEWED_STATES.has(state)) return { label: t("badgeInterviewed"), tone: "neutral" };
  if (REPORTED_CLOSED_STATES.has(state)) return { label: t("badgeClosed"), tone: "neutral" };
  if (REPORTED_REFUSED_STATES.has(state)) return { label: t("state_refused"), tone: "neutral" };
  return { label: t("badgeWaitingInterview"), tone: "accent" };
}

const flatLocal = (row: CaseDetail): FlatCase => {
  const phone = [row.informant?.phone, row.informant?.phone_2].find((p) => deathPhoneUrl(p)) ?? undefined;
  return {
    ...row, name: row.deceased?.name, sex: row.deceased?.sex, age: row.deceased?.age_years,
    died: row.deceased?.date_of_death, village: row.household_address?.village_ward,
    diedYearOnly: yearOnlyFlag(row, row.deceased), hasPhone: Boolean(phone), phone,
  };
};
const flatOnline = (row: CaseRow): FlatCase => ({
  ...row, name: row.deceased_name, sex: row.deceased_sex, age: row.age_years, died: row.date_of_death,
  diedYearOnly: yearOnlyFlag(row), hasPhone: row.has_informant_phone === true || row.has_informant_phone_2 === true,
});

/** "Asha started this on 5 Nov. Check with them before you start." in the phone's time zone; the undated line when the start time is unusable. */
function otherDraftLine(startedAt: string | null | undefined, startedBy: string | null | undefined, sync?: { lastAt?: number }): string {
  const when = startedAt ? new Date(startedAt) : undefined;
  if (!when || Number.isNaN(when.getTime())) return otherDraftWarning(null, null, sync ?? {});
  const date = when.toLocaleDateString(uiLanguageTag(), { day: "numeric", month: "short" });
  return startedBy ? t("otherDraftCheckBy", { name: startedBy, date }) : t("otherDraftCheck", { date });
}

function caseLines(row: FlatCase, sync?: { lastAt?: number }): InterviewItem["lines"] {
  return [
    ...(row.other_draft_active === true ? [{ text: otherDraftLine(row.other_draft_started_at, row.other_draft_started_by, sync) }] : []),
    ...(row.other_complete_interview === true ? [{ text: t("otherCompleteInterviewNotice") }] : []),
    ...(row.code_now === true ? [{ text: t("readyForCodeOnWeb") }] : []),
  ];
}

/** Why a local revision row is where it is (server refusal, saved, retry, or still being edited). */
export function localRevisionStatus(row: RevisionRow): string {
  const key = revisionRefusalKey(row.refusal_code);
  if (key) return t(key);
  if (row.state === "ready") return t("revisionSaved");
  return row.state === "attention" ? t("revisionRetry") : t("draftInProgress");
}

/** "Not accepted: <the server's reason>" for an item the server refused (409 or 422), else nothing. */
const refusalLine = (refusal: SendRefusal | undefined): InterviewItem["lines"] =>
  refusal?.message ? [{ text: t("refusalNotAccepted", { reason: refusal.message }), tone: "error" as const }] : [];

const draftIssueLines = (draft: DraftRow, refusal?: SendRefusal): InterviewItem["lines"] => [
  ...(draft.upload_issue === "answers_hash_invalid" ? [{ text: t("draftHashInvalidAttention"), tone: "error" as const }] : []),
  ...(draft.upload_issue === "invalid_definition_pin" ? [{ text: t("draftPinInvalidAttention"), tone: "error" as const }] : []),
  ...(draft.draft_sync_blocked ? [{ text: t("draftSyncBlockedAttention"), tone: "error" as const }] : []),
  ...(draft.upload_issue === "attachment_missing" ? [{ text: t("draftAttachmentMissing"), tone: "error" as const }] : []),
  ...(draft.upload_issue === "demo_limit" ? [{ text: t("demoDraftLimit"), tone: "error" as const }] : []),
  ...(draft.upload_issue === "case_conflict" ? [...refusalLine(refusal), { text: t("refusalCaseConflict"), tone: "error" as const }] : []),
  ...(draft.upload_issue === "consent_refused" ? [{ text: t("consentRefusedHeld"), tone: "error" as const }] : []),
  ...(draft.upload_issue === "refusal_stale" ? [{ text: t("consentRefusedHeld"), tone: "error" as const }] : []),
  ...(draft.upload_issue == null ? refusalLine(refusal) : []),
];

/** "24 Oct 2026, 10:42 am" for a stored ISO timestamp, in the UI language and the phone's time zone; "" when unusable. */
export function formatWhen(value: string | null | undefined): string {
  const date = value ? new Date(value) : undefined;
  if (!date || Number.isNaN(date.getTime())) return "";
  return date.toLocaleString(uiLanguageTag(), { day: "numeric", month: "short", year: "numeric", hour: "numeric", minute: "2-digit" });
}

/** The labelled time, or undefined when the timestamp is missing or unreadable. */
const whenText = (key: StringKey, value: string | null | undefined): string | undefined => {
  const time = formatWhen(value);
  return time ? t(key, { time }) : undefined;
};

/** "3 Nov 2026", the date part of formatWhen. */
export function dateOnly(value: string | null | undefined): string | null {
  if (!value) return null;
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return value;
  // A bare YYYY-MM-DD, or a timestamp at exactly midnight UTC, is a calendar date: format it in UTC so a
  // west-of-UTC phone does not show the day before. Real timestamps keep local time.
  const utc = /^\d{4}-\d{2}-\d{2}(T00:00:00(\.0+)?Z)?$/.test(value);
  return date.toLocaleDateString(uiLanguageTag(), { day: "numeric", month: "short", year: "numeric", ...(utc ? { timeZone: "UTC" } : {}) });
}

/** All items, newest work first within each kind: drafts, revisions, to do, sent. */
export function buildInterviewItems(src: InterviewSources): InterviewItem[] {
  const cases = new Map<string, FlatCase>();
  for (const row of src.onlineCases) cases.set(row.death_id, flatOnline(row));
  for (const row of src.cases) cases.set(row.death_id, flatLocal(row));
  // A case that has a local draft is shown once, as that draft.
  const draftDeaths = new Set(src.drafts.map((draft) => draft.death_id).filter(Boolean));
  const draftIds = new Set(src.drafts.map((draft) => draft.unique_id).filter(Boolean));
  const byUnique = new Map([...cases.values()].map((row) => [row.unique_id, row]));

  // A draft waiting on a registration made here shows that case's counter.
  const registrationSeq = new Map(src.registrations.map((reg) => [reg.client_death_id, reg.phone_case_seq]));
  const items: InterviewItem[] = [];
  for (const draft of src.drafts) {
    const known = (draft.death_id ? cases.get(draft.death_id) : undefined) ?? (draft.unique_id ? byUnique.get(draft.unique_id) : undefined);
    const ready = draft.completed === 1;
    // A draft is an interview not yet received, so it has no `/n`; a case started here shows its phone alias.
    const pending = phoneAlias(src.deviceCode, draft.phone_case_seq ?? (draft.client_death_id ? registrationSeq.get(draft.client_death_id) : null));
    const label = formatCaseNumber(known?.unique_id ?? draft.unique_id, { phoneAlias: known?.phone_alias ?? pending }) || undefined;
    items.push({
      key: `draft-${draft.id}`, kind: "drafts",
      // The linked case's name wins, then the name typed into the draft. A draft with neither and no case id yet is
      // "Untitled"; its short local id stays as the small muted line.
      title: known?.name || draft.deceased_name || label || t("untitledInterview"),
      caseId: known?.name || draft.deceased_name ? label ?? draft.id.slice(0, 8) : label ? undefined : draft.id.slice(0, 8),
      caseLabel: label,
      ageYears: known?.age, sex: known?.sex, dateOfDeath: diedText(known?.died, known?.diedYearOnly), unit: known?.unit_name ?? undefined,
      deathId: known?.death_id, projectId: known?.project_id ?? draft.project_id ?? undefined, uniqueId: known?.unique_id ?? draft.unique_id ?? undefined,
      hasPhone: known?.hasPhone, phone: known?.phone,
      badge: ready ? { label: t("draftReady"), tone: "accent" } : { label: t("badgeDraft"), tone: "warning" },
      // Ready and unsent offers Reopen (back to draft, to be completed again); a held one has no action.
      action: !ready || draft.upload_issue === "consent_refused" || draft.upload_issue === "refusal_stale"
        ? { type: "resume", draft, label: t("actionResume") }
        : draft.upload_issue == null ? { type: "reopen", draft, label: t("actionReopen") } : undefined,
      timeText: ready
        ? whenText("interviewCompleted", draft.completed_at ?? draft.updated_at)
        : whenText("interviewStarted", draft.started_at) ?? whenText("interviewLastSaved", draft.updated_at),
      lines: [...(known ? caseLines(known, src.sync) : []), ...draftIssueLines(draft, src.refusals?.get(draft.id))],
      retryDemo: draft.upload_issue === "demo_limit" || draft.upload_issue === "case_conflict" ? draft : undefined,
      retryLabel: draft.upload_issue === "case_conflict" ? t("retryHeld") : undefined,
      deletable: !ready && !draft.server_draft_id && !draft.base_updated_at && draft.upload_issue == null && !src.refusals?.get(draft.id) ? draft : undefined,
      search: [known?.name, draft.deceased_name, draft.unique_id, known?.unique_id, known?.phone_alias, pending, known?.unit_name, known?.village, ...(known?.old_ids ?? [])],
      updatedAt: draft.updated_at,
    });
  }
  for (const reg of src.registrations) {
    const attention = reg.state === "needs_edit";
    const refusalOnly = (reg.fields as unknown as Record<string, unknown>).refusal_only === true;
    const pending = phoneAlias(src.deviceCode, reg.phone_case_seq) ?? undefined;
    items.push({
      key: `registration-${reg.client_death_id}`, kind: "drafts", title: refusalOnly ? t("outcome_refused") : reg.fields.deceased_name,
      caseId: pending, caseLabel: pending,
      sex: reg.fields.deceased_sex, dateOfDeath: dateOnly(reg.fields.date_of_death),
      badge: { label: attention ? t("needsEdit") : t("pendingSend"), tone: attention ? "warning" : "neutral" },
      action: refusalOnly ? undefined : { type: "registration", clientDeathId: reg.client_death_id, label: t("viewDetails") },
      timeText: whenText("interviewSaved", reg.created_at),
      lines: attention ? refusalLine(src.refusals?.get(reg.client_death_id)) : [], search: [reg.fields.deceased_name, pending], updatedAt: reg.created_at,
    });
  }
  for (const row of src.revisions) {
    const name = revisionName(row);
    const label = shownNumber(row) || undefined;
    items.push({
      key: `revision-${row.draft_id}`, kind: "revisions", title: name ?? label ?? row.draft_id.slice(0, 8),
      caseId: name ? label : undefined, caseLabel: label,
      badge: { label: t("badgeRevision"), tone: row.state === "attention" ? "warning" : "accent" },
      action: { type: "revise", source: row, label: t("reviseInterview") },
      timeText: whenText("interviewSaved", row.updated_at),
      lines: [{ text: localRevisionStatus(row), tone: row.state === "attention" ? "error" : undefined }],
      search: [name, row.unique_id, label], updatedAt: row.updated_at,
    });
  }
  // The server calls a refused case restartable (a contact-outcome refusal sets it too), so a refused case counts as
  // Sent only once an interview was submitted for it, from this device or by the server's own record.
  const submittedDeaths = new Set(src.submitted.map((row) => row.death_id).filter(Boolean));
  for (const row of cases.values()) {
    if (draftDeaths.has(row.death_id) || draftIds.has(row.unique_id) || row.my_draft_id && src.drafts.some((d) => d.server_draft_id === row.my_draft_id)) continue;
    const terminal = TERMINAL_CASE_STATES.has(row.state) ||
      row.state === "refused" && (submittedDeaths.has(row.death_id) || row.other_complete_interview === true);
    const startable = !terminal && canStartDeathInterview(row.state);
    const label = shownNumber(row);
    items.push({
      key: `case-${row.death_id}`, kind: terminal ? "sent" : "todo", title: row.name || label,
      caseId: row.name ? label : undefined, caseLabel: label, ageYears: row.age, sex: row.sex, dateOfDeath: diedText(row.died, row.diedYearOnly),
      unit: row.unit_name ?? undefined,
      deathId: row.death_id, projectId: row.project_id, uniqueId: row.unique_id, hasPhone: row.hasPhone, phone: row.phone,
      badge: row.revision_requested ? { label: t("dataWf_sent_back_for_revision"), tone: "warning" }
        : terminal ? { label: t("badgeSent"), tone: "neutral" } : { label: t("badgeTodo"), tone: "accent" },
      action: { type: "case", deathId: row.death_id, projectId: row.project_id, label: startable ? t("actionStart") : t("viewDetails") },
      // Only a finished case has a key time: the server's last change is when it was accepted.
      timeText: terminal ? whenText("interviewSubmittedAt", row.updated_at) : undefined,
      lines: caseLines(row, src.sync),
      search: [row.name, row.unique_id, label, row.unit_name, row.village, ...(row.old_ids ?? [])], updatedAt: row.updated_at,
    });
  }
  const casedDeaths = new Set(cases.keys());
  for (const row of src.submitted) {
    // A submitted interview whose case is already listed (and not as a draft) is the same row, not a second one.
    if (row.death_id && casedDeaths.has(row.death_id)) continue;
    const name = revisionName(row);
    const label = shownNumber(row) || undefined;
    items.push({
      key: `sent-${row.draft_id}`, kind: "sent", title: name ?? label ?? row.draft_id.slice(0, 8),
      caseId: name ? label : undefined, caseLabel: label,
      badge: { label: t("badgeSent"), tone: "neutral" },
      action: { type: "revise", source: row, label: t("reviseInterview") }, lines: [],
      timeText: whenText("interviewSubmittedAt", row.updated_at),
      search: [name, row.unique_id, label], updatedAt: row.updated_at ?? "",
    });
  }
  const order: Record<InterviewKind, number> = { drafts: 0, revisions: 1, todo: 2, sent: 3 };
  return items.sort((a, b) => order[a.kind] - order[b.kind] || (b.updatedAt ?? "").localeCompare(a.updatedAt ?? ""));
}

export type InterviewCounts = Record<InterviewFilter, number>;

export function interviewCounts(items: InterviewItem[]): InterviewCounts {
  const counts: InterviewCounts = { all: items.length, drafts: 0, todo: 0, sent: 0, revisions: 0 };
  for (const item of items) counts[item.kind] += 1;
  return counts;
}

export function filterInterviews(items: InterviewItem[], filter: InterviewFilter, query: string): InterviewItem[] {
  return items.filter((item) => (filter === "all" || item.kind === filter) && matchesSearch(item.search, query));
}
