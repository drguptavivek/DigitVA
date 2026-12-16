/**
 * Online coding (both variants) and review (Plus only; src/appVariant.ts): the coding queue, the review queue and the case workspace
 * on the phone, the same QueueScreen and CaseWorkspaceScreen the web app renders, over the signed-in account's
 * bearer session. The plain build uses it for coding only; review stays Plus (src/nativeRouteScreens.native.tsx).
 * DORIS still goes to the server here; the offline engine is wired in by phase B.
 * Training coding (`/training/coding`, docs/policy/training-session-types.md) is the same queue over the training
 * project: every request asks for `training=1`, with the standard/own queue buttons the web shows.
 */
import { Redirect, useFocusEffect, useLocalSearchParams, useRouter } from "expo-router";
import { useEngineScreen } from "../engineIdle";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";

import { goHome, RedirectHome } from "../goHome";
import { Text } from "react-native";

import { useAppState } from "../AppState";
import { isUnlocked, openInterviewerDb } from "../interviewerDb";
import { accessSummaryForDisplay, loadActiveSlot, loadDevice } from "../auth";
import { t } from "../i18n";
import { Button, Card, Screen, useUiStyles } from "../ui";
import { LocalCasesRow } from "../ui/CodingCaseChips";
import { isPlusVariant } from "../appVariant";
import { canUseOfflineCoding } from "../codingCapabilities";
import { getBundledVaDefinition } from "../coding/bundledVaDefinitions";
import { createWorkspaceApi, type TrainingQueue } from "../workspace/api";
import type { AccessProject } from "../api";
import { TRAINING_CODING_CASE_ROUTE, TRAINING_ROUTES } from "../training";
import { TrainingOnboarding } from "./trainingOnboarding";
import { CaseWorkspaceScreen } from "../workspace/CaseWorkspaceScreen";
import type { WorkspaceIdentity, WorkspaceMode } from "../workspace/contracts";
import { DorisPanel } from "../workspace/doris/DorisPanel";
import { AttachmentMedia } from "../workspace/media/AttachmentMedia.native";
import { createNativeWorkspaceTransport } from "../workspace/transport.native";
import { QueueScreen } from "../workspace/QueueScreen";
import { CodingLanguagesModal } from "../workspace/CodingLanguagesModal";
import { createNativeCodingHistoryCache } from "../codingHistoryCache.native";
import type { CodingHistoryCache, CodingHistoryIdentity } from "../codingHistoryCache";
import { isIcd11DorisEnabled, useIcd11DorisPreference } from "../icd11DorisPreference";

type Params = { userId?: string | string[]; vaSid?: string | string[]; mode?: string | string[]; initialHistory?: string | string[] };

function first(value: string | string[] | undefined): string | undefined {
  return Array.isArray(value) ? value[0] : value;
}

function isMode(value: string | undefined): value is WorkspaceMode {
  return value === "coding" || value === "reviewing" || value === "view";
}

/** The account whose session the workspace uses: the route's `userId`, else the only account that may code or review. */
function usePlusUserId(mode: WorkspaceMode, training: boolean): string | undefined {
  const { userId } = useLocalSearchParams<Params>();
  const { accounts } = useAppState();
  const wanted = first(userId);
  if (wanted) return accounts.some((account) => account.user_id === wanted) ? wanted : undefined;
  const eligible = accounts.filter((account) => (training ? account.training_coding_access : mode === "reviewing" ? account.reviewing_access : account.coding_access));
  return eligible.length === 1 ? eligible[0].user_id : accounts.length === 1 ? accounts[0].user_id : undefined;
}

function Workspace({ mode, vaSid, training = false }: { mode: WorkspaceMode; vaSid?: string; training?: boolean }) {
  const router = useRouter();
  useEngineScreen();
  // The workspace exits by popping back to this queue, so a return to focus (not the first) reloads it.
  const [returns, setReturns] = useState(0);
  const focusedOnce = useRef(false);
  useFocusEffect(useCallback(() => {
    if (focusedOnce.current) setReturns((n) => n + 1);
    focusedOnce.current = true;
  }, []));
  const { initialHistory } = useLocalSearchParams<Params>();
  const styles = useUiStyles();
  const icd11Preference = useIcd11DorisPreference();
  const userId = usePlusUserId(mode, training);
  // Training coding: which queue the list, counts and allocations use (standard set unless the trainee picks own).
  const [trainingQueue, setTrainingQueue] = useState<TrainingQueue>("standard");
  // The coding languages editor; a save reloads the queue (its "My languages" line).
  const [languagesOpen, setLanguagesOpen] = useState(false);
  const [languagesSaved, setLanguagesSaved] = useState(0);
  const { accounts } = useAppState();
  const account = accounts.find((item) => item.user_id === userId);
  const [historyContext, setHistoryContext] = useState<{ identity: CodingHistoryIdentity; cache: CodingHistoryCache }>();
  const historyCacheRef = useRef<CodingHistoryCache | undefined>(undefined);
  historyCacheRef.current = historyContext?.cache;
  const request = useMemo(() => (userId ? createNativeWorkspaceTransport(userId, training) : undefined), [training, userId]);
  const api = useMemo(() => {
    if (!request) return undefined;
    const base = createWorkspaceApi(request, training ? { training, queue: trainingQueue } : {});
    const invalidate = (vaSid: string) => {
      const cache = historyCacheRef.current;
      if (cache && historyContext?.identity) void cache.invalidateCase(historyContext.identity, vaSid).catch(() => undefined);
    };
    return {
      ...base,
      // The VA cause bucket comes from the pack bundled in the app, as offline: no network call, same answer in every mode.
      // A "/" cluster needs WHO's causing condition, which only the server (online) or the engine (offline editor) knows;
      // the server applies the same rule, and the pack's first stem is the fallback when it cannot be reached.
      // The pack is ICD-11 only: an ICD-10 code (the simple COD panel) asks the server.
      getVaDefinitionForIcd: (code: string, classification?: "icd10" | "icd11") => classification === "icd10"
        ? base.getVaDefinitionForIcd(code, classification)
        : code.includes("/")
          ? base.getVaDefinitionForIcd(code).catch(() => getBundledVaDefinition(code))
          : getBundledVaDefinition(code),
      async saveInitial(...args: Parameters<typeof base.saveInitial>) {
        const reply = await base.saveInitial(...args);
        invalidate(args[0]);
        return reply;
      },
      async saveFinal(...args: Parameters<typeof base.saveFinal>) {
        const reply = await base.saveFinal(...args);
        invalidate(args[0]);
        return reply;
      },
      async saveNotCodeable(...args: Parameters<typeof base.saveNotCodeable>) {
        const reply = await base.saveNotCodeable(...args);
        invalidate(args[0]);
        return reply;
      },
      async recode(...args: Parameters<typeof base.recode>) {
        const reply = await base.recode(...args);
        invalidate(args[0]);
        return reply;
      },
    };
  }, [historyContext?.identity, request, training, trainingQueue]);

  useEffect(() => {
    let active = true;
    setHistoryContext(undefined);
    // Practice cases stay out of the real coding history cache.
    if (!userId || mode !== "coding" || training || !account || account.standalone || account.coding_access !== true ||
        account.signed_out || account.needs_sign_in || account.access_removed || account.terms_required || account.access_blocked ||
        !account.server || !/^[a-f0-9]{64}$/i.test(account.coding_history_access ?? "")) return () => { active = false; };
    void (async () => {
      const slot = await loadActiveSlot();
      const device = await loadDevice(slot);
      if (!device || new URL(device.server).origin !== new URL(account.server!).origin) return;
      const identity: CodingHistoryIdentity = {
        mode: slot === "demo" ? "demo" : "enrolled",
        serverOrigin: new URL(device.server).origin,
        userId,
      };
      const db = await openInterviewerDb(userId);
      const cache = await createNativeCodingHistoryCache(db, identity, account.coding_history_access);
      if (active) setHistoryContext({ identity, cache });
    })().catch(() => {
      if (active) setHistoryContext(undefined);
    });
    return () => { active = false; };
  }, [account?.access_blocked, account?.access_removed, account?.coding_access, account?.coding_history_access, account?.needs_sign_in, account?.server,
    account?.signed_out, account?.standalone, account?.terms_required, mode, training, userId]);

  // The queue's "Site and unit" filter reads this account's code/review reach from the summary the app already holds
  // (read without publishing when none is held); offline or refused, the queue has no filter.
  const [accessProjects, setAccessProjects] = useState<AccessProject[]>();
  useEffect(() => {
    let active = true;
    setAccessProjects(undefined);
    if (!userId || training || vaSid || mode === "view") return () => { active = false; };
    void accessSummaryForDisplay(userId).then((access) => { if (active) setAccessProjects(access?.projects); });
    return () => { active = false; };
  }, [mode, training, userId, vaSid]);

  if (!userId || !account || !request || !api) return <RedirectHome />;
  if (!isUnlocked(userId)) return <Redirect href={{ pathname: "/unlock", params: { userId } }} />;
  // The collection gate passes /training/* through: a training account that cannot reach the server goes home.
  if (training && (account.needs_sign_in || account.terms_required || account.access_blocked)) return <RedirectHome />;
  const allowed = training
    ? (mode === "coding" || mode === "view") && account.training_coding_access === true
    : mode === "view" || (mode === "reviewing" ? account.reviewing_access : account.coding_access);
  if (!allowed) {
    return <Screen title={t("workspaceTitle")}>
      <Text accessibilityRole="alert" style={styles.text}>{t("serverForbidden")}</Text>
      <Button kind="secondary" label={t("home")} onPress={() => goHome(router)} />
    </Screen>;
  }

  if (training && account.training_pending) {
    return <Screen title={t("trainingTitle")}>
      <TrainingOnboarding userId={userId} />
      <Button kind="secondary" label={t("home")} onPress={() => goHome(router)} />
    </Screen>;
  }

  if (vaSid) {
    const identity: WorkspaceIdentity = { vaSid, mode };
    return <CaseWorkspaceScreen
      identity={identity}
      api={api}
      icd11DorisEnabled={icd11Preference.enabled}
      onIcd11DorisOpenSettings={() => router.dismissTo({ pathname: "/settings", params: { userId } })}
      assertIcd11DorisEnabled={async () => {
        if (!await isIcd11DorisEnabled()) throw new Error("icd11_doris_disabled");
      }}
      onExit={() => router.dismissTo({ pathname: training ? TRAINING_ROUTES.coding : mode === "reviewing" ? "/reviewing" : "/coding", params: { userId } } as never)}
      renderDoris={(workspace, onSaved, onDone, guardedApi) => <DorisPanel
        workspace={workspace}
        api={guardedApi}
        identity={identity}
        request={request}
        onSaved={onSaved}
        onDone={onDone}
      />}
      renderMedia={(attachmentPath, renderImage) => <AttachmentMedia identity={identity} attachmentPath={attachmentPath} userId={userId} training={training} renderImage={renderImage} />}
    />;
  }
  if (mode === "view") return <RedirectHome />;
  return <>
  <QueueScreen
    api={api}
    mode={mode}
    onOpen={(identity) => router.push({ pathname: training ? TRAINING_CODING_CASE_ROUTE : "/workspace", params: { userId, vaSid: identity.vaSid, mode: identity.mode } } as never)}
    onExit={() => goHome(router)}
    reloadKey={returns + languagesSaved}
    initialView={first(initialHistory) === "1" ? { allProjects: false, showHistory: true, offset: 0 } : undefined}
    {...(training ? { trainingQueue, onTrainingQueue: setTrainingQueue } : {})}
    topSlot={isPlusVariant() && !training && mode === "coding" && canUseOfflineCoding(account) ? <Card grouped testID="local-cases-row"><LocalCasesRow userId={userId} /></Card> : undefined}
    historyCache={historyContext?.cache}
    historyIdentity={historyContext?.identity}
    accessProjects={accessProjects}
    // Coders set their own languages; a trainee's are set at graduation (the server refuses them: 403).
    onEditLanguages={training ? undefined : () => setLanguagesOpen(true)}
  />
  {languagesOpen && request ? <CodingLanguagesModal
    request={request}
    onClose={() => setLanguagesOpen(false)}
    onSaved={() => { setLanguagesOpen(false); setLanguagesSaved((n) => n + 1); }}
  /> : null}
  </>;
}

export function PlusCoding() {
  return <Workspace mode="coding" />;
}

export function PlusReviewing() {
  return <Workspace mode="reviewing" />;
}

/** `/workspace?vaSid&mode` opens a case; without a case it is the coding queue. */
export function PlusWorkspace() {
  const params = useLocalSearchParams<Params>();
  const vaSid = first(params.vaSid)?.trim();
  const mode = first(params.mode);
  return <Workspace mode={isMode(mode) ? mode : "coding"} vaSid={vaSid || undefined} />;
}

/** `/training/coding` and `/training/coding/case?vaSid`: the training project's coding queue and cases. */
export function PlusTrainingCoding() {
  const params = useLocalSearchParams<Params>();
  const vaSid = first(params.vaSid)?.trim();
  // View case in My coded cases opens the case read-only (digitva-vif1l); the queue itself is always coding.
  const mode = vaSid && first(params.mode) === "view" ? "view" : "coding";
  return <Workspace mode={mode} vaSid={vaSid || undefined} training />;
}
