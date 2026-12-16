import { useRouter } from "expo-router";
import { useCallback, useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { StyleSheet, Text, View } from "react-native";

import { intakeContextFromAccess } from "../api";
import { getCases, type CaseRow, type ClientBootstrap } from "../client/api";
import { useAppState } from "../AppState";
import { canStartDeathInterview } from "../deathWorkflow";
import { CodeNowButton } from "../workspace/CodeNowButton";
import { createWorkspaceApi } from "../workspace/api";
import { createWebWorkspaceTransport } from "../workspace/transport.web";
import { t, type StringKey } from "../i18n";
import { Button, stateLabel, useUiStyles } from "../ui";
import { spacing } from "../theme";
import { browserErrorText } from "./common";
import {
  appliedAdvancedChips, CaseFilterBar, EMPTY_ADVANCED, isInternalPlaceholderUnit, matchesAdvanced, useAreaFilter, withinLastDays,
  type AdvancedFilters,
  type ProjectOption,
} from "./caseFilters";
import { AddIdentifierAction, IdentifierFacts } from "./CaseIdentifiers";
import { RefreshIconButton } from "./DirectInterviewPanel";
import { ProjectSelect, type ProjectChoice } from "../ui/ProjectSelect";
import { rememberCasePreviews } from "./newCasePreview";
import { dropCached, readCached, screenKey, writeCached } from "./screenCache";
import { matchesCaseNumber } from "../caseNumbers";
import { caseNumberLabel } from "../ui/caseSupport";
import { CaseCard, formatDisplayTimestamp, otherDraftWarning, sexLabel, useCaseCardStyles, type CaseBadge } from "../ui/CaseCard";
import {
  TRAINING_CODING_CASE_ROUTE, TRAINING_INTERVIEW_CASE_ROUTE, TRAINING_INTERVIEW_FORM_ROUTE,
  TRAINING_REPORTING_ROUTE,
} from "../training";
export { CaseCard, formatDisplayTimestamp, sexLabel, useCaseCardStyles };
export type { CaseBadge };

/**
 * The reported-deaths list (docs/policy/case-list-views.md): the one list the
 * VA Interview "Reported deaths" tab and the Deaths screen both show, from
 * GET /intake/cases (the caller's interviewer scope plus the deaths they
 * registered as a death_reporter). Filters are client side over the loaded
 * pages, except Project, which re-fetches on the server.
 */

const TERMINAL_CASE_STATES = new Set(["completed", "submitted", "cancelled", "closed", "duplicate", "not_codeable"]);
const VISIT_CASE_STATES = new Set(["registered", "scheduled", "not_reachable", "paused", "pending"]);
const IN_PROGRESS_CASE_STATES = new Set(["in_progress", "draft_identity", "active"]);
const WARNING_CASE_STATES = new Set(["not_reachable", "paused", "refused"]);

const CODING_STATUS_LABELS: Record<NonNullable<CaseRow["coding_status"]>, StringKey> = {
  awaiting_coding: "caseStatus_submitted_awaiting_coding", in_coding: "caseStatus_in_coding", coded: "caseStatus_coded", not_codeable: "caseStatus_not_codeable",
};

type DeathStatusFilter = "all" | "to_visit" | "in_progress" | "submitted" | "ready_to_code";

function matchesStatusFilter(row: CaseRow, filter: DeathStatusFilter): boolean {
  if (filter === "all") return true;
  const rawState = (row.state ?? row.status ?? "").toLowerCase();
  if (filter === "ready_to_code") return row.code_now === true;
  const done = TERMINAL_CASE_STATES.has(rawState) || rawState === "refused" || row.other_complete_interview === true;
  if (filter === "submitted") return done;
  if (filter === "in_progress") {
    return IN_PROGRESS_CASE_STATES.has(rawState) || Boolean(row.my_draft_id) || row.other_draft_active === true;
  }
  if (done) return false;
  return VISIT_CASE_STATES.has(rawState) || (!row.my_draft_id && !IN_PROGRESS_CASE_STATES.has(rawState));
}

/** A user whose only death role is death_reporter: the list opens on their own registrations. */
export function reporterOnly(bootstrap: Pick<ClientBootstrap, "access"> | undefined): boolean {
  const roles = bootstrap?.access.roles ?? [];
  return roles.includes("death_reporter") && !bootstrap?.access.is_admin &&
    !roles.some((role) => ["admin", "interviewer", "interview_supervisor", "data_manager"].includes(role));
}

type DeathsPage = { cases: CaseRow[]; counts: Record<string, number>; nextCursor: string | null };

/** The first page last seen for this user, scope and project: shown at once on a revisit, replaced when the fetch lands. */
function firstPage(account: ClientBootstrap | undefined, forProject: string | undefined): DeathsPage | undefined {
  return readCached<DeathsPage>(screenKey(account?.user.user_id, "deaths", account?.scope === "training", forProject));
}

export type DeathCases = {
  cases: CaseRow[];
  counts: Record<string, number>;
  nextCursor: string | null;
  busy: boolean;
  message: string;
  project?: string;
  /** Reload the first page for the current project; false (and `message`) on failure. */
  refresh: () => Promise<boolean>;
  loadMore: () => Promise<void>;
  /** Project is the one server-side filter: re-fetch the first page for it (before any load, only set it). */
  changeProject: (next: string | undefined) => Promise<void>;
};

/**
 * The reported-deaths pages of the signed-in user. A reply for an earlier
 * bootstrap, an unmounted list or another project is dropped, so one user's
 * rows never reach the next user's screen.
 */
export function useDeathCases(bootstrap: ClientBootstrap | undefined): DeathCases {
  const training = bootstrap?.scope === "training";
  const [seed] = useState(() => firstPage(bootstrap, undefined));
  const [cases, setCases] = useState<CaseRow[]>(seed?.cases ?? []);
  const [counts, setCounts] = useState<Record<string, number>>(seed?.counts ?? {});
  const [nextCursor, setNextCursor] = useState<string | null>(seed?.nextCursor ?? null);
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");
  const [project, setProject] = useState<string | undefined>(undefined);
  const projectRef = useRef<string | undefined>(undefined);
  // False until the first page was requested for this bootstrap: a project chosen before that rides on the
  // caller's first refresh instead of fetching a page of its own.
  const loadedRef = useRef(false);
  const mounted = useRef(false);
  const bootstrapRef = useRef(bootstrap);
  const generationRef = useRef(0);
  if (bootstrapRef.current !== bootstrap) {
    bootstrapRef.current = bootstrap;
    generationRef.current += 1;
    // During render, not in an effect: a child's effect (the list panel's first refresh) runs before this hook's
    // effects when the screen owns the hook, and the reset must not undo what that refresh set (busy above all).
    projectRef.current = undefined;
    loadedRef.current = false;
    const seen = firstPage(bootstrap, undefined);
    setCases(seen?.cases ?? []);
    setCounts(seen?.counts ?? {});
    setNextCursor(seen?.nextCursor ?? null);
    setBusy(false);
    setMessage("");
    setProject(undefined);
  }

  useEffect(() => {
    mounted.current = true;
    return () => {
      mounted.current = false;
      generationRef.current += 1;
    };
  }, []);

  /** Fetch one page; apply it only while the bootstrap, mount and project still match. */
  const fetchPage = useCallback(async (cursor: string | null, apply: (result: Awaited<ReturnType<typeof getCases>>) => void) => {
    if (!bootstrap) return false;
    const generation = generationRef.current;
    const requested = projectRef.current;
    loadedRef.current = true;
    const isCurrent = () => mounted.current && generationRef.current === generation && bootstrapRef.current === bootstrap;
    setBusy(true);
    setMessage("");
    try {
      const result = await getCases(bootstrap.links.intakeCases, bootstrap.csrf, cursor, requested, training);
      if (!isCurrent()) return false;
      rememberCasePreviews(bootstrap, result.cases ?? []);
      if (projectRef.current === requested) apply(result);
      if (cursor === null) {
        writeCached(screenKey(bootstrap.user.user_id, "deaths", training, requested), {
          cases: result.cases ?? [], counts: result.counts ?? {}, nextCursor: result.next_cursor ?? null,
        } satisfies DeathsPage);
      }
      return true;
    } catch (error) {
      if (cursor === null) dropCached(screenKey(bootstrap.user.user_id, "deaths", training, requested));
      if (isCurrent()) {
        setMessage(browserErrorText(error));
        // Refused or broken (not a network drop): the rows on screen, cached or earlier, come down.
        if (cursor === null && !(error instanceof TypeError)) {
          setCases([]);
          setCounts({});
          setNextCursor(null);
        }
      }
      return false;
    } finally {
      if (isCurrent()) setBusy(false);
    }
  }, [bootstrap, training]);

  const replace = useCallback((result: Awaited<ReturnType<typeof getCases>>) => {
    setCases(result.cases ?? []);
    setCounts(result.counts ?? {});
    setNextCursor(result.next_cursor ?? null);
  }, []);

  const refresh = useCallback(() => fetchPage(null, replace), [fetchPage, replace]);

  const loadMore = useCallback(async () => {
    if (!nextCursor) return;
    await fetchPage(nextCursor, (result) => {
      setCases((previous) => [...previous, ...(result.cases ?? [])]);
      setNextCursor(result.next_cursor ?? null);
    });
  }, [fetchPage, nextCursor]);

  const changeProject = useCallback(async (next: string | undefined) => {
    if (!bootstrap || projectRef.current === next) return;
    projectRef.current = next;
    setProject(next);
    const seen = firstPage(bootstrap, next);
    setCases(seen?.cases ?? []);
    setCounts(seen?.counts ?? {});
    setNextCursor(seen?.nextCursor ?? null);
    if (loadedRef.current) await fetchPage(null, replace);
  }, [bootstrap, fetchPage, replace]);

  return { cases, counts, nextCursor, busy, message, project, refresh, loadMore, changeProject };
}

/** The intake contexts of the reported-deaths list: what the user interviews or registers deaths in. */
export function deathListContext(bootstrap: ClientBootstrap | undefined) {
  return bootstrap ? [
    ...intakeContextFromAccess(bootstrap.access, "interview"),
    ...intakeContextFromAccess(bootstrap.access, "register_death"),
  ] : [];
}

/** One option per project of *context*, in first-seen order: the Project choices of Collection and the Deaths screen. */
export function projectOptionsOf(context: { project_id: string; project_name?: string | null }[]): ProjectOption[] {
  const byId = new Map<string, string>();
  for (const entry of context) if (!byId.has(entry.project_id)) byId.set(entry.project_id, entry.project_name ?? entry.project_id);
  return Array.from(byId, ([value, label]) => ({ value, label }));
}

/**
 * The list with its filter bar and cards. *headerAction* sits above the bar
 * (the Deaths screen's "Register a death"). Edit opens the registration
 * form; a death reached only as its reporter opens it from the reporter's own
 * registrations (`registered=mine`), as the case detail is the interviewer's.
 * *showProject* false leaves Project out of the sheet and Clear all: the screen
 * (Collection) shows the shared Project control and owns the choice.
 */
export function DeathsList({ list, headerAction, showProject = true }: { list: DeathCases; headerAction?: ReactNode; showProject?: boolean }) {
  const router = useRouter();
  const appState = useAppState();
  const { bootstrap } = appState;
  const styles = useUiStyles();
  const c = useCaseCardStyles();
  const workspaceApi = useMemo(
    () => bootstrap ? createWorkspaceApi(createWebWorkspaceTransport(bootstrap.csrf)) : undefined,
    [bootstrap?.csrf, bootstrap?.user.user_id],
  );
  const canCode = bootstrap?.access.roles.some((role) => role === "coder" || role === "coding_tester") === true;
  const training = bootstrap?.scope === "training";
  const mayInterview = bootstrap?.capabilities.intake === true;
  // Projects whose registrations this user may edit: the contexts the registration screen opens
  // (a direct-only interviewer has none, and would land on "no collection access").
  const registerProjects = useMemo(() => new Set(bootstrap ? intakeContextFromAccess(bootstrap.access, "register_death")
    .filter((entry) => entry.web_intake_mode === "death_register" || entry.web_intake_mode === "both")
    .map((entry) => entry.project_id) : []), [bootstrap]);
  const defaultMine = reporterOnly(bootstrap);
  const [search, setSearch] = useState("");
  const [status, setStatus] = useState<DeathStatusFilter>("all");
  const [unit, setUnit] = useState<string | undefined>(undefined);
  const [advanced, setAdvanced] = useState<AdvancedFilters>(EMPTY_ADVANCED);
  const [mine, setMine] = useState(defaultMine);
  const [last30, setLast30] = useState(false);

  useEffect(() => {
    setSearch("");
    setStatus("all");
    setUnit(undefined);
    setAdvanced(EMPTY_ADVANCED);
    setMine(reporterOnly(bootstrap));
    setLast30(false);
  }, [bootstrap]);

  // Projects the user interviews or registers deaths in; the Project filter shows only with more than one.
  const context = useMemo(() => deathListContext(bootstrap), [bootstrap]);
  const projectOptions = useMemo(() => projectOptionsOf(context), [context]);

  const rowUnits = useMemo(() => list.cases.map((row) => ({ id: row.org_unit_id, name: row.unit_name ?? row.org_unit_name })), [list.cases]);
  const { orgLookup, unitOptions, unitMatches } = useAreaFilter(bootstrap?.access.projects, context, rowUnits, list.project);
  const hasReadyToCode = useMemo(() => list.cases.some((row) => row.code_now === true), [list.cases]);

  const filtered = useMemo(() => {
    const query = search.trim().toLowerCase();
    const now = new Date();
    return list.cases.filter((row) => {
      if (!matchesStatusFilter(row, status)) return false;
      if (mine && row.registered_by_me !== true) return false;
      if (last30 && !withinLastDays(row.created_at, 30, now)) return false;
      const rowUnit = (row.unit_name ?? row.org_unit_name ?? "").trim();
      if (!unitMatches(unit, row.org_unit_id, rowUnit)) return false;
      if (!matchesAdvanced(row, advanced)) return false;
      if (!query) return true;
      const info = (row.org_unit_id ? orgLookup.byId.get(row.org_unit_id) : undefined) ?? orgLookup.byName.get(rowUnit);
      const ids = [row.unique_id, row.phone_alias];
      return matchesCaseNumber(ids, search) || [row.deceased_name, ...ids, row.unit_name, row.org_unit_name, info?.breadcrumb, info?.code,
        row.site_name, row.date_of_death]
        .filter(Boolean).join(" ").toLowerCase().includes(query);
    });
  }, [advanced, last30, list.cases, mine, orgLookup, search, status, unit, unitMatches]);

  const filtersActive = search.trim().length > 0 || status !== "all" || unit !== undefined || mine || last30 ||
    appliedAdvancedChips(advanced, "").length > 0;
  const clearAll = () => {
    setSearch("");
    setStatus("all");
    setUnit(undefined);
    setAdvanced(EMPTY_ADVANCED);
    // Clear all returns the toggles to the role's defaults, not to a wider view.
    setMine(defaultMine);
    setLast30(false);
    if (showProject) void list.changeProject(undefined);
  };
  const openEdit = (row: CaseRow) => router.push({
    pathname: training ? TRAINING_REPORTING_ROUTE : "/death-registration",
    params: { deathId: row.death_id, ...(row.can_interview === false ? { registered: "mine" } : {}) },
  });

  return (
    <>
      {headerAction ? <View style={c.listHeader}>{headerAction}</View> : null}
      {list.cases.length > 0 || list.project || mine || last30 ? (
        <CaseFilterBar<DeathStatusFilter>
          search={search}
          onSearch={setSearch}
          statusChips={[
            { key: "all", label: t("filterAll") },
            { key: "to_visit", label: t("filterToVisit") },
            { key: "in_progress", label: t("filterInProgress") },
            { key: "submitted", label: t("filterSubmitted") },
            ...(hasReadyToCode ? [{ key: "ready_to_code" as const, label: t("filterReadyToCode") }] : []),
          ]}
          status={status}
          allStatus="all"
          onStatus={setStatus}
          toggles={[
            { key: "mine", on: mine, onLabel: t("filterMine"), offLabel: t("filterAll"), a11yLabel: (label) => t("filterWhoseLabel", { label }), onChange: setMine },
            { key: "last30", on: last30, onLabel: t("filterLast30Days"), offLabel: t("filterAll"), a11yLabel: (label) => t("filterPeriodLabel", { label }), onChange: setLast30 },
          ]}
          projects={showProject ? projectOptions : undefined}
          project={list.project}
          onProject={(next) => void list.changeProject(next)}
          units={unitOptions}
          unitTrail={(name) => orgLookup.byName.get(name)?.trail}
          unit={unit}
          onUnit={setUnit}
          advanced={advanced}
          onAdvanced={setAdvanced}
          reportedLabel={t("filterDateReported")}
          onClearAll={clearAll}
        />
      ) : null}
      {list.message ? <Text style={styles.error} accessibilityRole="alert">{list.message}</Text> : null}
      {filtersActive && list.nextCursor ? (
        <Text style={styles.muted}>{t("filteringLoadedCases", { shown: filtered.length, loaded: list.cases.length })}</Text>
      ) : null}
      {list.cases.length === 0 && !list.message ? <Text style={styles.muted}>{list.busy ? t("loading") : t("noReportedDeaths")}</Text> : null}
      {list.cases.length > 0 && filtered.length === 0 ? <Text style={styles.muted}>{t("noMatchingCases")}</Text> : null}
      {filtered.map((row) => {
        const rawState = row.state ?? row.status ?? "";
        const state = rawState.toLowerCase();
        const rawUnit = row.unit_name ?? row.org_unit_name ?? row.site_name;
        const unitLabel = rawUnit && !isInternalPlaceholderUnit(rawUnit) ? rawUnit : undefined;
        // Interview actions and the case detail need an interviewer grant that reaches the case.
        const interviewable = mayInterview && row.can_interview !== false;
        const codeNow = canCode && row.code_now === true && typeof row.va_sid === "string" && workspaceApi;
        const resume = interviewable && Boolean(row.my_draft_id) && !TERMINAL_CASE_STATES.has(state);
        const start = interviewable && !row.my_draft_id && canStartDeathInterview(rawState) && row.other_complete_interview !== true &&
          row.other_draft_active !== true && row.details_pending !== true;
        const edit = row.other_complete_interview !== true && row.details_pending !== true &&
          typeof row.project_id === "string" && registerProjects.has(row.project_id);
        // One primary action per card: the first of code, resume, start, edit, view.
        const primary = codeNow ? "code" : resume ? "resume" : start ? "start" : edit ? "edit" : "view";
        const kind = (action: string) => primary === action ? "primary" as const : "secondary" as const;
        const badges: CaseBadge[] = [{
          label: stateLabel(rawState || "registered"),
          tone: WARNING_CASE_STATES.has(state) ? "warning" : IN_PROGRESS_CASE_STATES.has(state) ? "accent" : "neutral",
        }];
        // After submission the card says where coding stands (Awaiting coding, In coding, Coded, Not codeable).
        const coding = row.coding_status ? CODING_STATUS_LABELS[row.coding_status] : undefined;
        // A send-back or reopen (a data manager's Not codeable one included) says so instead.
        if (row.revision_requested) badges.push({ label: t("dataWf_sent_back_for_revision"), tone: "warning" });
        else if (coding) badges.push({ label: t(coding), tone: row.coding_status === "not_codeable" ? "warning" : "neutral" });
        if (row.my_draft_id && !TERMINAL_CASE_STATES.has(state) && !IN_PROGRESS_CASE_STATES.has(state)) {
          badges.push({ label: t("draftInProgress"), tone: "accent" });
        }
        return (
          <CaseCard
            key={row.death_id}
            testID={`death-card-${row.death_id}`}
            title={row.deceased_name || caseNumberLabel(row.unique_id, row)}
            titleTestID="death-card-title"
            caseId={row.deceased_name ? caseNumberLabel(row.unique_id, row) : undefined}
            ageYears={row.age_years}
            sex={row.deceased_sex}
            dateOfDeath={row.date_of_death}
            area={unitLabel}
            lastContactAt={row.last_contact_at}
            nextVisitAt={row.next_visit_at}
            latitude={row.latitude}
            longitude={row.longitude}
            badges={badges}
            actions={<>
              {codeNow && workspaceApi && typeof row.va_sid === "string" ? <CodeNowButton
                api={workspaceApi}
                vaSid={row.va_sid}
                onOpen={(vaSid) => router.push({ pathname: training ? TRAINING_CODING_CASE_ROUTE : "/workspace", params: { vaSid, mode: "coding" } })}
                onAccessLost={() => {
                  void appState.reload();
                  router.replace("/workspace");
                }}
              /> : null}
              {resume ? (
                <Button size="sm" style={c.actionButton} kind={kind("resume")} label={t("resumeInterview")} onPress={() => router.push({ pathname: training ? TRAINING_INTERVIEW_FORM_ROUTE : "/interview", params: {
                  draftId: row.my_draft_id!, ...(row.project_id ? { projectId: row.project_id } : {}), ...(row.site_id ? { siteId: row.site_id } : {}),
                  ...(row.org_unit_id ? { orgUnitId: row.org_unit_id } : {}),
                } })} />
              ) : null}
              {start ? (
                <Button size="sm" style={c.actionButton} kind={kind("start")} label={t("startInterview")} onPress={() => router.push({ pathname: training ? TRAINING_INTERVIEW_FORM_ROUTE : "/interview", params: { deathId: row.death_id } })} />
              ) : null}
              {edit ? <Button size="sm" style={c.actionButton} kind={kind("edit")} label={t("editRegistration")} onPress={() => openEdit(row)} /> : null}
              {interviewable ? (
                <Button size="sm" style={c.actionButton} kind={kind("view")} label={t("viewDetails")} onPress={() => router.push({ pathname: training ? TRAINING_INTERVIEW_CASE_ROUTE : "/case", params: { deathId: row.death_id } })} />
              ) : null}
              <AddIdentifierAction row={row} onChanged={() => void list.refresh()} />
            </>}
          >
            <IdentifierFacts identifiers={row.identifiers} variant="card" />
            {row.other_draft_active === true ? (
              <View style={[c.noticeBanner, c.noticeBannerWarning]}>
                <Text style={c.noticeWarningText}>{otherDraftWarning(row.other_draft_started_at, row.other_draft_started_by)}</Text>
              </View>
            ) : null}
            {row.other_complete_interview === true ? (
              <View style={c.noticeBanner}><Text style={c.noticeText}>{t("otherCompleteInterviewNotice")}</Text></View>
            ) : null}
            {row.code_now === true ? (
              <View style={[c.noticeBanner, c.noticeBannerAccent]}><Text style={c.noticeText}>{t("readyForCode")}</Text></View>
            ) : null}
          </CaseCard>
        );
      })}
      {list.nextCursor ? <Button kind="secondary" loading={list.busy} label={t("loadMore")} onPress={() => void list.loadMore()} /> : null}
    </>
  );
}

const toolbarStyles = StyleSheet.create({
  // flexGrow, not flex: 1 / minWidth 0, so the actions keep their width and the top-right pair wraps under them.
  actions: { flexGrow: 1, flexDirection: "row", flexWrap: "wrap", gap: spacing.xs, alignItems: "center" },
  row: { flexDirection: "row", flexWrap: "wrap", alignItems: "flex-start", gap: spacing.xs },
  topRight: { marginLeft: "auto", flexShrink: 1, flexDirection: "row", alignItems: "center", gap: spacing.xs },
});

/**
 * The top card of the case screens: *actions* on the left, the refresh icon top-right (the Project control sits in
 * the page's title row, see WebShell `headerProject`); *children* sit below the row (Collection's direct-interview form).
 */
export function CaseToolbar({ actions, refreshing, onRefresh, children }: {
  actions?: ReactNode;
  refreshing: boolean;
  onRefresh: () => void;
  children?: ReactNode;
}) {
  const styles = useUiStyles();
  return (
    <View style={[styles.card, { gap: spacing.sm }]}>
      <View style={toolbarStyles.row}>
        <View style={toolbarStyles.actions}>{actions}</View>
        <View style={toolbarStyles.topRight}>
          <RefreshIconButton disabled={refreshing} onPress={onRefresh} />
        </View>
      </View>
      {children}
    </View>
  );
}

/** The projects a user may filter the case lists by, as the Project control's choices. */
export function useProjectChoices(bootstrap: ClientBootstrap | undefined): ProjectChoice[] {
  return useMemo(() => projectOptionsOf(deathListContext(bootstrap)).map((option) => ({ id: option.value, name: option.label })), [bootstrap]);
}

/** The Project control for *list*, for the page's title row (WebShell `headerProject`). */
export function DeathsProjectSelect({ list }: { list: DeathCases }) {
  const { bootstrap } = useAppState();
  const projects = useProjectChoices(bootstrap);
  return <ProjectSelect projects={projects} value={list.project ? [list.project] : []} onChange={(next) => void list.changeProject(next[0])} />;
}

/**
 * The list loading its pages. The screen owns *list* (`useDeathCases`) so its title row can show the Project
 * control (`DeathsProjectSelect`) for the same list.
 */
export function DeathsListPanel({ list, headerAction }: { list: DeathCases; headerAction?: ReactNode }) {
  const { refresh } = list;
  useEffect(() => { void refresh(); }, [refresh]);
  return (
    <>
      <CaseToolbar
        actions={headerAction}
        refreshing={list.busy}
        onRefresh={() => void refresh()}
      />
      <DeathsList list={list} showProject={false} />
    </>
  );
}

