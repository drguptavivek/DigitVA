import { useLocalSearchParams, usePathname, useRouter } from "expo-router";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Pressable, StyleSheet, Text, View } from "react-native";

import { getDrafts, getIntakeContext, runAsBackground, type DraftSummary, type IntakeBootstrap } from "../client/api";
import { getSubmittedRevisions, type SubmittedRevisionSummary } from "../client/revisionList";
import { useAppState } from "../AppState";
import { CodeNowButton } from "../workspace/CodeNowButton";
import { createWorkspaceApi } from "../workspace/api";
import { createWebWorkspaceTransport } from "../workspace/transport.web";
import { t } from "../i18n";
import { controls, spacing, typography, useTheme } from "../theme";
import { TRAINING_CODING_CASE_ROUTE, TRAINING_INTERVIEW_FORM_ROUTE, TRAINING_REPORTING_ROUTE } from "../training";
import { Button, useUiStyles } from "../ui";
import { registrationTargets } from "../registrationTargets";
import { ProjectSelect } from "../ui/ProjectSelect";
import { matchesCaseNumber } from "../caseNumbers";
import { caseNumberLabel } from "../ui/caseSupport";
import { browserErrorText, WebShell } from "./common";
import { ContextualHelpBanner } from "./ContextualHelp";
import { CaseFilterBar, EMPTY_ADVANCED, isInternalPlaceholderUnit, matchesAdvanced, useAreaFilter, type AdvancedFilters } from "./caseFilters";
import {
  CaseCard, CaseToolbar, DeathsList, formatDisplayTimestamp, projectOptionsOf, useCaseCardStyles, useDeathCases, useProjectChoices,
} from "./DeathsList";
import { dropCached, readCached, screenKey, writeCached } from "./screenCache";
import { DirectInterviewPanel } from "./DirectInterviewPanel";

type InterviewStatusFilter = "all" | "in_progress" | "submitted";
type CollectionTab = "interviews" | "deaths";
type CollectionSnapshot = { intake: IntakeBootstrap; drafts: DraftSummary[]; submitted: SubmittedRevisionSummary[] };

function validTab(value: unknown): CollectionTab | undefined {
  return value === "interviews" || value === "deaths" ? value : undefined;
}

/** One "My interviews" row: an open draft (resume) or a submitted interview (revise). */
type InterviewRow = (DraftSummary & { kind: "draft" }) | (SubmittedRevisionSummary & { kind: "submitted" });

function useCollectionStyles() {
  const { colors } = useTheme();
  return useMemo(() => StyleSheet.create({
    tabBar: { flexDirection: "row", borderBottomWidth: 1, borderColor: colors.border },
    tab: {
      flex: 1, minHeight: 44, alignItems: "center", justifyContent: "center", paddingHorizontal: spacing.xs,
      borderBottomWidth: 2, borderColor: "transparent",
    },
    tabOn: { borderColor: colors.accent },
    tabText: { ...typography.subhead, fontWeight: "600", color: colors.textMuted, fontFamily: controls.fontFamily, textAlign: "center" },
    tabTextOn: { color: colors.text },
  }), [colors]);
}

/** Dismissible confirmation after a successful submit; it stays in the page until dismissed. */
function SubmitBanner({ text, hidden, onDismiss }: { text: string; hidden: boolean; onDismiss: () => void }) {
  const { colors } = useTheme();
  if (hidden) return null;
  return (
    <View
      accessibilityRole="alert"
      accessibilityLiveRegion="polite"
      style={{ flexDirection: "row", alignItems: "center", gap: spacing.xs, padding: spacing.sm, borderWidth: 1, borderColor: colors.success, borderRadius: 8, backgroundColor: colors.surface }}
    >
      <Text style={{ flex: 1, minWidth: 0, ...typography.subhead, fontWeight: "600", color: colors.success, fontFamily: controls.fontFamily }}>{text}</Text>
      <Button kind="secondary" label={t("dismiss")} onPress={onDismiss} />
    </View>
  );
}

/** Browser-only refresh signal; native test and state interfaces omit it. */
type BrowserNotificationRefresh = {
  notificationGeneration?: number;
  acknowledgeAuthoritativeRefresh?: (expectedRevision: number) => void;
};

/** Binds a refresh outcome to the notification revision it actually fetched. */
type AuthoritativeRefreshResult = {
  success: boolean;
  revision: number;
};

/** The Project of the Collection tabs, from the URL (absent = All); an id the user has no collection project for is All. */
function useCollectionProject() {
  const router = useRouter();
  const pathname = usePathname();
  const params = useLocalSearchParams<{ project?: string; tab?: string }>();
  const { bootstrap } = useAppState();
  const choices = useProjectChoices(bootstrap);
  const urlProject = typeof params.project === "string" ? params.project : undefined;
  const filter = choices.some((choice) => choice.id === urlProject) ? urlProject : undefined;
  /** A project change is a history entry (Back returns to the previous project) and keeps the tab. */
  const select = (next: string | undefined) => {
    const tab = validTab(params.tab);
    router.push({ pathname: pathname as never, params: { ...(tab ? { tab } : {}), ...(next ? { project: next } : {}) } });
  };
  return { choices, filter, select };
}

/** The Project control for the page's title row (WebShell `headerProject`). */
export function CollectionProjectSelect() {
  const { choices, filter, select } = useCollectionProject();
  return <ProjectSelect projects={choices} value={filter ? [filter] : []} onChange={(next) => select(next[0])} />;
}

export function CollectionPanel({ training: trainingProp = false }: { training?: boolean } = {}) {
  const router = useRouter();
  const params = useLocalSearchParams<{
    superseded?: string;
    submissionHistory?: string;
    submissionLocked?: string;
    canCodeNow?: string;
    readyUniqueId?: string;
    readyVaSid?: string;
    saved?: string;
    submitted?: string;
    submittedId?: string;
    tab?: string;
    project?: string;
  }>();
  const pathname = usePathname();
  const [dismissedSubmit, setDismissedSubmit] = useState("");
  const appState = useAppState() as ReturnType<typeof useAppState> & BrowserNotificationRefresh;
  const { bootstrap, notificationGeneration, acknowledgeAuthoritativeRefresh } = appState;
  const isTraining = trainingProp || bootstrap?.scope === "training" || Boolean(bootstrap?.csrf?.training);
  const hasIntakeAccess = Boolean(bootstrap?.capabilities?.intake || isTraining);
  const reportDeathPath = isTraining ? TRAINING_REPORTING_ROUTE : "/death-registration";
  const reportDeathLabel = isTraining ? t("trainingReportDeath") : t("recordDeath");
  const interviewFormPath = isTraining ? TRAINING_INTERVIEW_FORM_ROUTE : "/interview";
  const workspacePath = isTraining ? TRAINING_CODING_CASE_ROUTE : "/workspace";
  const styles = useUiStyles();
  const c = useCollectionStyles();
  const card = useCaseCardStyles();
  const workspaceApi = useMemo(
    () => bootstrap ? createWorkspaceApi(createWebWorkspaceTransport(bootstrap.csrf)) : undefined,
    [bootstrap?.csrf, bootstrap?.user.user_id],
  );
  const canCode = bootstrap?.access?.roles?.some((role) => role === "coder" || role === "coding_tester") === true;
  const deaths = useDeathCases(bootstrap);
  // One Project for both tabs, from the URL (absent = All). The URL is untrusted: an id the user has no collection
  // project for is All. Interviews filter on the client; the deaths list re-fetches from the server for the project.
  const { filter: projectFilter } = useCollectionProject();
  const changeDeathsProject = deaths.changeProject;
  useEffect(() => { void changeDeathsProject(projectFilter); }, [changeDeathsProject, projectFilter]);
  // The last intake context, drafts and submitted revisions of this user show at once on a revisit (screenCache).
  const collectionKey = screenKey(bootstrap?.user.user_id, "collection", isTraining);
  const seen = useRef(readCached<CollectionSnapshot>(collectionKey)).current;
  const [intake, setIntake] = useState<IntakeBootstrap | undefined>(seen?.intake);
  const [drafts, setDrafts] = useState<DraftSummary[]>(seen?.drafts ?? []);
  const [submitted, setSubmitted] = useState<SubmittedRevisionSummary[]>(seen?.submitted ?? []);
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");
  const [searchQuery, setSearchQuery] = useState("");
  const [unitFilter, setUnitFilter] = useState<string | undefined>(undefined);
  const [interviewStatus, setInterviewStatus] = useState<InterviewStatusFilter>("all");
  const [advanced, setAdvanced] = useState<AdvancedFilters>(EMPTY_ADVANCED);
  const [tabChoice, setTabChoice] = useState<CollectionTab | undefined>(validTab(params.tab));
  const refreshInFlight = useRef<{ generation: number; promise: Promise<AuthoritativeRefreshResult> } | undefined>(undefined);
  const notificationRevisionRef = useRef(notificationGeneration ?? 0);
  const pendingNotificationRevision = useRef<number | undefined>(undefined);
  const notificationRefreshInFlight = useRef<Promise<void> | undefined>(undefined);
  const requestNotificationRefreshRef = useRef<((revision: number) => Promise<void>) | undefined>(undefined);
  const acknowledgedNotificationRevision = useRef(0);
  const mounted = useRef(false);
  notificationRevisionRef.current = notificationGeneration ?? 0;
  const bootstrapRef = useRef(bootstrap);
  const generationRef = useRef(0);
  if (bootstrapRef.current !== bootstrap) {
    bootstrapRef.current = bootstrap;
    generationRef.current += 1;
    refreshInFlight.current = undefined;
  }

  useEffect(() => {
    mounted.current = true;
    return () => {
      mounted.current = false;
      generationRef.current += 1;
      pendingNotificationRevision.current = undefined;
      refreshInFlight.current = undefined;
      notificationRefreshInFlight.current = undefined;
    };
  }, []);

  const loadIntake = useCallback(async () => {
    if (!bootstrap) throw new Error("authentication_required");
    const csrf = isTraining && !bootstrap.csrf?.training ? { ...bootstrap.csrf, training: true as const } : bootstrap.csrf;
    return getIntakeContext(csrf);
  }, [bootstrap, isTraining]);

  const refreshDeaths = deaths.refresh;
  const refresh = useCallback(async () => {
    const revision = notificationRevisionRef.current;
    if (!bootstrap || bootstrapRef.current !== bootstrap) return { success: false, revision };
    const generation = generationRef.current;
    const isCurrent = () => mounted.current && generationRef.current === generation && bootstrapRef.current === bootstrap;
    const existingRefresh = refreshInFlight.current;
    if (existingRefresh?.generation === generation) return existingRefresh.promise;
    let task!: Promise<AuthoritativeRefreshResult>;
    task = (async () => {
      setBusy(true);
      setMessage("");
      try {
        const nextIntake = await loadIntake();
        // The deaths list keeps its own page and error; the refresh is authoritative only when it loaded too.
        const [deathsLoaded, draftResult, submittedResult] = await Promise.all([
          refreshDeaths(),
          getDrafts(bootstrap.links.intakeDrafts, bootstrap.csrf),
          getSubmittedRevisions(bootstrap.csrf)
        ]);
        if (!isCurrent()) return { success: false, revision };
        setIntake(nextIntake);
        setDrafts(draftResult.drafts ?? []);
        setSubmitted(submittedResult);
        writeCached(collectionKey, { intake: nextIntake, drafts: draftResult.drafts ?? [], submitted: submittedResult } satisfies CollectionSnapshot);
        return { success: deathsLoaded, revision };
      } catch (error) {
        dropCached(collectionKey);
        if (isCurrent()) {
          setMessage(browserErrorText(error));
          // Refused or broken (not a network drop): the rows on screen, cached or earlier, come down.
          if (!(error instanceof TypeError)) {
            setIntake(undefined);
            setDrafts([]);
            setSubmitted([]);
          }
        }
        return { success: false, revision };
      } finally {
        if (isCurrent()) setBusy(false);
        if (refreshInFlight.current?.promise === task) refreshInFlight.current = undefined;
      }
    })();
    refreshInFlight.current = { generation, promise: task };
    return task;
  }, [bootstrap, collectionKey, loadIntake, refreshDeaths]);

  const requestNotificationRefresh = useCallback((revision: number) => {
    if (!mounted.current) return Promise.resolve();
    if (revision <= acknowledgedNotificationRevision.current) return Promise.resolve();
    pendingNotificationRevision.current = Math.max(pendingNotificationRevision.current ?? revision, revision);
    if (notificationRefreshInFlight.current) return notificationRefreshInFlight.current;

    const generation = generationRef.current;
    const accountId = bootstrapRef.current?.user.user_id;
    let task!: Promise<void>;
    task = (async () => {
      while (pendingNotificationRevision.current !== undefined) {
        if (!mounted.current) break;
        const expectedRevision = pendingNotificationRevision.current;
        pendingNotificationRevision.current = undefined;
        if (expectedRevision <= acknowledgedNotificationRevision.current) continue;
        const result = await runAsBackground(refresh);
        if (generationRef.current !== generation) {
          if (mounted.current && bootstrapRef.current?.user.user_id === accountId) {
            pendingNotificationRevision.current = Math.max(pendingNotificationRevision.current ?? expectedRevision, expectedRevision);
          }
          break;
        }
        if (!result.success) break;
        acknowledgeAuthoritativeRefresh?.(result.revision);
        acknowledgedNotificationRevision.current = Math.max(acknowledgedNotificationRevision.current, result.revision);
        if (result.revision < expectedRevision) {
          pendingNotificationRevision.current = Math.max(pendingNotificationRevision.current ?? expectedRevision, expectedRevision);
        }
        if (notificationRevisionRef.current > result.revision) {
          pendingNotificationRevision.current = Math.max(pendingNotificationRevision.current ?? notificationRevisionRef.current, notificationRevisionRef.current);
        }
      }
    })();
    notificationRefreshInFlight.current = task;
    void task.finally(() => {
      if (notificationRefreshInFlight.current === task) notificationRefreshInFlight.current = undefined;
      if (mounted.current && pendingNotificationRevision.current !== undefined) {
        void requestNotificationRefreshRef.current?.(pendingNotificationRevision.current);
      }
    });
    return task;
  }, [acknowledgeAuthoritativeRefresh, refresh]);
  requestNotificationRefreshRef.current = requestNotificationRefresh;

  useEffect(() => {
    const fromUrl = validTab(params.tab);
    if (fromUrl) setTabChoice(fromUrl);
  }, [params.tab]);

  const seededUser = useRef(bootstrap?.user.user_id);
  useEffect(() => {
    // Mount keeps what the cache seeded (same user); only a changed account resets.
    if (seededUser.current === bootstrap?.user.user_id) return;
    seededUser.current = bootstrap?.user.user_id;
    setIntake(undefined);
    setDrafts([]);
    setSubmitted([]);
    setMessage("");
    setBusy(false);
    setSearchQuery("");
    setUnitFilter(undefined);
    setInterviewStatus("all");
    setAdvanced(EMPTY_ADVANCED);
    // Keyed on the account, not the bootstrap object: an access re-read keeps the user's filters.
  }, [bootstrap?.user.user_id]);

  useEffect(() => {
    void refresh().then((result) => {
      if (result.success) {
        acknowledgeAuthoritativeRefresh?.(result.revision);
        acknowledgedNotificationRevision.current = Math.max(acknowledgedNotificationRevision.current, result.revision);
        if (pendingNotificationRevision.current !== undefined && pendingNotificationRevision.current <= result.revision) {
          pendingNotificationRevision.current = undefined;
        }
      }
    });
  }, [acknowledgeAuthoritativeRefresh, refresh]);

  useEffect(() => {
    if (notificationGeneration === undefined || notificationGeneration === 0) return;
    void requestNotificationRefresh(notificationGeneration);
  }, [notificationGeneration, requestNotificationRefresh]);

  const interviewRows = useMemo<InterviewRow[]>(() => [
    ...drafts.map((draft) => ({ ...draft, kind: "draft" as const })),
    ...submitted.map((draft) => ({ ...draft, kind: "submitted" as const })),
  ], [drafts, submitted]);

  const interviewUnits = useMemo(
    () => interviewRows.filter((row) => !projectFilter || row.project_id === projectFilter).map((row) => ({ id: row.org_unit_id, name: row.org_unit_name })),
    [interviewRows, projectFilter],
  );
  const { orgLookup, unitOptions, unitMatches } = useAreaFilter(bootstrap?.access.projects, intake?.context, interviewUnits, projectFilter);

  /** Projects the user interviews in (the intake context): a card names its project only when there is more than one. */
  const projectOptions = useMemo(() => projectOptionsOf(intake?.context ?? []), [intake?.context]);
  const projectNames = useMemo(() => new Map(projectOptions.map((option) => [option.value, option.label])), [projectOptions]);

  // Within the page's Project filter (the only project choice), as on the Add a Death form: the panel asks for the place alone.
  // The training project is not in access.projects; its tree (has_tree, units) is on access.training.project.
  const accessProjects = useMemo(() => {
    const access = bootstrap?.access;
    return access ? [...access.projects, ...(access.training?.project ? [access.training.project] : [])] : [];
  }, [bootstrap?.access]);
  const directTargets = useMemo(
    () => registrationTargets(
      (intake?.context ?? []).filter((entry) => (entry.web_intake_mode === "direct" || entry.web_intake_mode === "both") && (!projectFilter || entry.project_id === projectFilter)),
      accessProjects,
    ),
    [intake?.context, projectFilter, accessProjects],
  );
  const [directOpen, setDirectOpen] = useState(false);

  /** Drafts and submitted interviews are whole lists (the caller's own, at most 200 each), so these filters are complete. */
  const filteredInterviews = useMemo(() => {
    const normalizedQuery = searchQuery.trim().toLowerCase();
    return interviewRows.filter((row) => {
      if (interviewStatus === "in_progress" && row.kind !== "draft") return false;
      if (interviewStatus === "submitted" && row.kind !== "submitted") return false;
      if (projectFilter && row.project_id !== projectFilter) return false;
      const unitInfo = row.org_unit_id ? orgLookup.byId.get(row.org_unit_id) : undefined;
      const rowUnit = (unitInfo?.name ?? row.org_unit_name ?? "").trim();
      if (!unitMatches(unitFilter, row.org_unit_id, rowUnit)) return false;
      if (!matchesAdvanced(row, advanced)) return false;
      if (!normalizedQuery) return true;
      if (matchesCaseNumber([row.unique_id, row.phone_alias], searchQuery)) return true;
      const haystack = [row.deceased_name, row.unique_id, row.phone_alias, rowUnit, unitInfo?.breadcrumb, unitInfo?.code, row.site_name, projectNames.get(row.project_id), row.date_of_death]
        .filter(Boolean)
        .join(" ")
        .toLowerCase();
      return haystack.includes(normalizedQuery);
    });
  }, [advanced, interviewRows, interviewStatus, orgLookup, projectFilter, projectNames, searchQuery, unitFilter, unitMatches]);

  const caseTotal = Object.values(deaths.counts).reduce((sum, n) => sum + n, 0) || deaths.cases.length;
  const tab: CollectionTab = tabChoice ?? (drafts.length > 0 ? "interviews" : "deaths");
  const selectTab = (next: CollectionTab) => {
    setTabChoice(next);
    router.setParams({ tab: next });
  };
  const clearInterviewFilters = () => {
    setSearchQuery("");
    setInterviewStatus("all");
    setUnitFilter(undefined);
    setAdvanced(EMPTY_ADVANCED);
  };

  return (
    <>
      {params.saved === "1" ? (
        <Text style={styles.text} accessibilityRole="alert">{t("registrationSaved")}</Text>
      ) : null}
      {params.submitted === "1" || params.submitted === "correction" ? (
        <SubmitBanner
          text={params.submitted === "correction" ? t("correctionSubmitted")
            : typeof params.submittedId === "string" && params.submittedId
              ? t("interviewSubmittedId", { id: params.submittedId.slice(0, 64) }) : t("interviewSubmitted")}
          hidden={dismissedSubmit === `${params.submitted}|${params.submittedId ?? ""}`}
          onDismiss={() => setDismissedSubmit(`${params.submitted}|${params.submittedId ?? ""}`)}
        />
      ) : null}
      {params.superseded === "1" ? (
        <Text style={styles.muted} accessibilityRole="alert">
          {t("supersededInterviewNotice")}
        </Text>
      ) : params.submissionHistory === "1" ? (
        <View accessibilityRole="alert">
          <Text style={styles.muted}>{t("submissionHistoryNotice")}</Text>
          {params.submissionLocked === "1" ? (
            <Text style={styles.muted}>{t("submissionLockedNotice")}</Text>
          ) : null}
        </View>
      ) : null}
      {params.canCodeNow === "1" && !deaths.cases.some((row) => row.unique_id === params.readyUniqueId) ? (
        <View style={styles.card}>
          <Text style={styles.muted}>{t("readyForCodeOnWeb")}</Text>
          {canCode && typeof params.readyVaSid === "string" && params.readyVaSid.trim() && workspaceApi ? (
            <CodeNowButton
              api={workspaceApi}
              vaSid={params.readyVaSid.trim()}
              onOpen={(vaSid) => router.push({ pathname: workspacePath as never, params: { vaSid, mode: "coding", ...(isTraining ? { training: "1" } : {}) } })}
              onAccessLost={() => { void appState.reload(); router.replace(workspacePath as never); }}
            />
          ) : null}
        </View>
      ) : null}
      {!hasIntakeAccess ? (
        <Text style={styles.error}>{t("noCollectionAccess")}</Text>
      ) : (
        <>
          <CaseToolbar
            actions={<>
              {intake?.context.some((entry) => entry.web_intake_mode === "death_register" || entry.web_intake_mode === "both") ? (
                <Button label={reportDeathLabel} onPress={() => router.push(reportDeathPath as never)} />
              ) : null}
              {directTargets.length > 0 ? (
                <Button kind="secondary" label={t("directVaInterview")} expanded={directOpen} onPress={() => setDirectOpen((open) => !open)} />
              ) : null}
            </>}
            refreshing={busy}
            onRefresh={() => {
              void refresh().then((result) => {
                if (result.success) {
                  acknowledgeAuthoritativeRefresh?.(result.revision);
                  acknowledgedNotificationRevision.current = Math.max(acknowledgedNotificationRevision.current, result.revision);
                }
              });
            }}
          >
            {directOpen && directTargets.length > 0 ? (
              <DirectInterviewPanel
                targets={directTargets}
                projects={accessProjects}
                onStart={(target) => router.push({ pathname: interviewFormPath as never, params: { projectId: target.projectId, siteId: target.siteId, ...(target.orgUnitId ? { orgUnitId: target.orgUnitId } : {}) } })}
              />
            ) : null}
          </CaseToolbar>
          {message ? <Text style={styles.error} accessibilityRole="alert">{message}</Text> : null}
          <View style={c.tabBar} accessibilityRole="tablist">
            {([
              { key: "interviews" as const, label: `${t("myInterviews")} (${interviewRows.length})` },
              { key: "deaths" as const, label: `${t("reportedDeaths")} (${caseTotal}${deaths.nextCursor && !Object.keys(deaths.counts).length ? "+" : ""})` },
            ]).map((entry) => {
              const on = tab === entry.key;
              return (
                <Pressable
                  key={entry.key}
                  accessibilityRole="tab"
                  accessibilityState={{ selected: on }}
                  accessibilityLabel={entry.label}
                  onPress={() => selectTab(entry.key)}
                  style={[c.tab, on && c.tabOn]}
                >
                  <Text style={[c.tabText, on && c.tabTextOn]}>{entry.label}</Text>
                </Pressable>
              );
            })}
          </View>
          {tab === "interviews" ? (
            <>
              {interviewRows.length > 0 ? (
                <CaseFilterBar<InterviewStatusFilter>
                  search={searchQuery}
                  onSearch={setSearchQuery}
                  statusChips={[
                    { key: "all", label: t("filterAll") },
                    { key: "in_progress", label: t("filterInProgress") },
                    { key: "submitted", label: t("filterSubmitted") },
                  ]}
                  status={interviewStatus}
                  allStatus="all"
                  onStatus={setInterviewStatus}
                  units={unitOptions}
                  unitTrail={(name) => orgLookup.byName.get(name)?.trail}
                  unit={unitFilter}
                  onUnit={setUnitFilter}
                  advanced={advanced}
                  onAdvanced={setAdvanced}
                  reportedLabel={t("filterDateStarted")}
                  onClearAll={clearInterviewFilters}
                />
              ) : (
                <Text style={styles.muted}>{t("noInterviewsYet")}</Text>
              )}
              {interviewRows.length > 0 && filteredInterviews.length === 0 ? (
                <Text style={styles.muted}>{t("noMatchingCases")}</Text>
              ) : null}
              {filteredInterviews.map((row) => {
                const unitInfo = row.org_unit_id ? orgLookup.byId.get(row.org_unit_id) : undefined;
                const rawPlace = unitInfo?.name ?? row.org_unit_name ?? row.site_name;
                const place = rawPlace && !isInternalPlaceholderUnit(rawPlace) ? rawPlace : undefined;
                const project = projectNames.get(row.project_id);
                const extra = [
                  ...(row.kind === "draft" && typeof row.sections_saved === "number" ? [{ key: "sections", text: t("sectionsSaved", { count: row.sections_saved }) }] : []),
                  ...(row.updated_at ? [{ key: "updated", text: t("metaUpdated", { value: formatDisplayTimestamp(row.updated_at) }) }] : []),
                  ...(project && projectOptions.length > 1 ? [{ key: "project", text: t("metaProject", { value: project }) }] : []),
                ];
                return (
                  <CaseCard
                    key={`${row.kind}:${row.draft_id}`}
                    testID={`interview-card-${row.kind}-${row.draft_id}`}
                    title={row.deceased_name || (row.unique_id ? caseNumberLabel(row.unique_id, row) : row.draft_id)}
                    caseId={row.deceased_name && row.unique_id ? caseNumberLabel(row.unique_id, row) : undefined}
                    ageYears={row.age_years}
                    sex={row.deceased_sex}
                    dateOfDeath={row.date_of_death}
                    area={place}
                    extra={extra}
                    badges={[row.kind === "draft" ? { label: t("draftInProgress"), tone: "accent" } : { label: t("filterSubmitted") }]}
                    actions={row.kind === "draft" ? (
                      <Button size="sm" style={card.actionButton} label={t("resumeInterview")} onPress={() => router.push({ pathname: interviewFormPath as never, params: { draftId: row.draft_id } })} />
                    ) : (
                      <Button
                        size="sm"
                        style={card.actionButton}
                        label={t("reviseInterview")}
                        onPress={() => router.push({ pathname: interviewFormPath as never, params: {
                          revisionDraftId: row.draft_id,
                          revisionProjectId: row.project_id,
                          revisionSiteId: row.site_id,
                          revisionVaSid: row.va_sid,
                        } })}
                      />
                    )}
                  />
                );
              })}
            </>
          ) : null}
          {tab === "deaths" ? <DeathsList list={deaths} showProject={false} /> : null}
        </>
      )}
    </>
  );
}

export default function CollectionScreen() {
  return (
    <WebShell title={t("navVaInterview")} headerProject={<CollectionProjectSelect />}>
      <ContextualHelpBanner screen="collection" />
      <CollectionPanel />
    </WebShell>
  );
}
