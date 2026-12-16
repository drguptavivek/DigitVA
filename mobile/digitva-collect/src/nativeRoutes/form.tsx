/**
 * The questionnaire for one draft, saved into the interviewer's own database.
 * Completing it marks the draft ready to send with the form engine's verdict
 * (`completion`); the upload happens from the worklist (push and purge). A
 * questionnaire the form reports invalid can be finished only when the
 * interviewer recorded the outcome as partially completed or respondent
 * unavailable, which the server accepts (web-intake.md, interview outcome).
 *
 * An interview on a case (`deathId`, a downloaded case) or on a death
 * registered on this phone (`clientDeathId`) is bound to it on its first
 * save and opens with that case's prefill and locked questions, as the web
 * form does; later opens take both from the draft itself, so a case pruned
 * from the list meanwhile changes nothing.
 */
import { deleteCoveredAttachments } from "../attachmentStore";
import {
  ENGLISH_UI_MESSAGE_TEMPLATES,
  WHO_VA_BUILT_IN_UI_TRANSLATIONS,
  WHO_VA_FORM_VERSION,
  type InstrumentDefinition,
  type SubmissionValidationResult,
} from "@drguptavivek/who-2022-va";
import {
  WhoVaForm,
  type WhoVaDraftController,
  type WhoVaSession,
} from "@drguptavivek/who-2022-va/native";
import { randomUUID } from "expo-crypto";
import { formUiTranslations, useFormPackRevision } from "../uiPacks";
import { Redirect, useLocalSearchParams, useRouter } from "expo-router";

import { goHome } from "../goHome";
import { useEffect, useMemo, useRef, useState } from "react";
import { ActivityIndicator, AppState, Text, View } from "react-native";
import { useSafeAreaInsets } from "react-native-safe-area-context";

import { useAppState } from "../AppState";
import { getOfflineProfile, standaloneProfileMissing, standalonePrefill } from "../offlineProfile";
import { standaloneConsentConfigWithSavedNotice } from "../standalone/noticeSettings";
import { standaloneTranslationsForDraft, standaloneTranslationVersion } from "../standalone/translations";
import { saveStandaloneConsent } from "../standaloneConsentStore";
import { useStableAccount } from "../useStableAccount";
import {
  getCase,
  getRegistration,
  prefillFromRegistration,
  type Prefill,
} from "../cases";
import {
  createDraftStore,
  clearRefusedDraft,
  consentPendingKey,
  deleteUnsentDraft,
  getDraftRow,
  getMeta,
  isNeverSentDraft,
  markCompleted,
  restoreResumedPrefill,
  setMeta,
  stripDraftCovered,
  type Db,
} from "../drafts";
import { allocatePhoneCaseSeq } from "../phoneCaseCounter";
import { SessionRevokedError, SignInRequiredError } from "../auth";
import { emulatorLocalePacks } from "../emulatorLocalePacks";
import { questionnaireLocales, t } from "../i18n";
import { isUnlocked, openInterviewerDb, StoreLockedError } from "../interviewerDb";
import { PinnedDefinitionError } from "../formDefinitionRuntime";
import { FormDefinitionError } from "../formDefinitions";
import { platformServices } from "../platform";
import { useAttachmentServices } from "../attachmentServices";
import { initialDataFromPrefill } from "../prefill";
import { RECALL_META_KEY, recallChanged, recallFromData, withInterviewerRecall } from "../interviewerRecall";
import {
  getCachedReferenceData,
  isUploadable,
  translationsForDraft,
} from "../sync";
import { recoverRefusalDraft, recordDraftMilestones, recordDraftTimeline } from "../draftSync";
import { applyTranslations } from "../translations";
import { ConfirmDialog } from "../ConfirmDialog";
import { useLeaveGuard } from "../leaveGuard";
import { FormTopBar, Sheet, type SaveState, type SheetItem } from "../FormTopBar";
import { revisionName } from "../revisionLabel";
import { useShell } from "../nativeShell/shellContext";
import { useToast } from "../toast";
import { RespondentConsentPanel } from "../web/StationConsentPanel";
import {
  consentForDraft,
  inheritedConsentRefused,
  DEFAULT_COVERED_FIELDS,
  getConsentConfig,
  interviewConsentGate,
  saveDraftConsent,
  storedConsent,
  withoutCovered,
} from "../consentStore";
import type { ConsentRecordEnvelope, ProjectConsentConfig } from "../consent";
import { describeError, recordError } from "../errorLog";
import { refusalProblems } from "../refusalText";
import { preSendIssues } from "../submissionChecks";
import { clearSendError, sendRefusal, type SendRefusal } from "../unsentWork";
import { coalesceLatest } from "../coalesceSaves";
import { Button, errorText, Screen, useUiStyles } from "../ui";
import { useWhoFormTheme } from "../whoWebTheme";
import { standaloneSmartVaSnapshotFromAnswers } from "../smartva/options";
import { RefusalPanel } from "../RefusalPanel";
import { agreeConsentOnPage, isRefused, withConsentAgreed } from "../refusalBoundary";
import { useWhoNoConfirm } from "../useWhoNoConfirm";
import { runInTransaction } from "../dbTransaction";
import { ensureLocalSmartVa } from "../smartva/ensureLocal";
import { useRespondentConsent, type ConsentPersistence } from "../interview/useRespondentConsent";
import { readStoredAnswers, resetEnvelopeToWhoYes } from "../interview/formDraftSql";
import {
  draftConfigKey,
  isDraftConfig,
  loadProjectDraft,
  loadStandaloneDraft,
  mergeProjectPrefill,
  type DraftConfig,
  type FormLoadContext,
  type FormRouteParams,
  type Loaded,
} from "../interview/nativeFormLoad";

const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;

type ConsentDecision = "granted" | "refused" | "none";
type ConsentView =
  | { kind: "checking" }
  /** Standalone with no bundled notice in the questionnaire language: the interview cannot be recorded. */
  | { kind: "blocked" }
  | { kind: "ask"; config: ProjectConsentConfig }
  /**
   * `required`: the project asks for consent (the top bar shows the status chip). `config`: a usable notice is
   * cached, so the decision can be changed. `decision`: what applies now (its own, else its registration's).
   */
  | { kind: "ready"; covered: string[]; unavailable?: boolean; decision: ConsentDecision; required: boolean; config?: ProjectConsentConfig };

/**
 * The intake note as the welcome dialog's body: a leading "Before you begin:" (the dialog title already says it, in
 * the app language or the server's English default) is dropped and the rest starts with a capital. A note that does
 * not open with it, or holds nothing else, is shown as it is.
 */
function welcomeMessage(note: string, title: string): string {
  for (const lead of [title, "Before you begin"]) {
    if (note.slice(0, lead.length).toLocaleLowerCase() !== lead.toLocaleLowerCase()) continue;
    const rest = /^\s*:\s*(.+)$/s.exec(note.slice(lead.length))?.[1];
    if (rest) return rest.charAt(0).toLocaleUpperCase() + rest.slice(1);
  }
  return note;
}

function definitionErrorMessage(error: unknown): string | undefined {
  if (error instanceof FormDefinitionError && error.code === "incompatible_engine") {
    return "Update the app to open this form. Your saved answers remain on this device.";
  }
  if (error instanceof PinnedDefinitionError) {
    if (error.code === "current_definition_unavailable") {
      return "The current form is unavailable. Reconnect and retry before starting an interview.";
    }
    return "This interview's original form could not be verified. Your answers remain on this device.";
  }
  if (error instanceof FormDefinitionError) {
    return "The questionnaire form could not be verified. Your answers remain on this device.";
  }
  if (error instanceof Error && error.name === "FormDefinitionHistoryError") {
    return "This interview's original form is unavailable. Your answers remain on this device.";
  }
  return undefined;
}

/**
 * The prefill a new draft on `loaded`'s host starts from, rebuilt from the offline profile, the downloaded case, the
 * offline registration or the project's unit presets as they are now. A refused draft resumed after a grant gets this,
 * never its pre-refusal prefill (docs/policy/respondent-consent-notice-draft.md, "Later agreement and shared cases").
 */
async function rebuiltPrefill(loaded: Loaded): Promise<Prefill | undefined> {
  if (loaded.standalone) {
    const profile = await getOfflineProfile().catch(() => null);
    return standaloneProfileMissing(profile).length ? undefined : standalonePrefill(profile!);
  }
  const { deathId, clientDeathId } = loaded.binding;
  const found = deathId ? await getCase(loaded.db, deathId) : undefined;
  if (found?.prefill) return found.prefill;
  const registration = clientDeathId ? await getRegistration(loaded.db, clientDeathId) : undefined;
  if (registration) {
    const user = (await getCachedReferenceData(loaded.db))?.bootstrap.user;
    return mergeProjectPrefill(loaded.project, registration.org_unit_id,
      prefillFromRegistration(registration.fields, user ? { id: user.user_id, name: user.name } : undefined));
  }
  return mergeProjectPrefill(loaded.project, loaded.orgUnitId, undefined);
}

/**
 * Store a `rebuiltPrefill` on the resumed draft, its answers under the draft's own as a new form gets them (the
 * interviewer's recall added, answers a consent does not cover left out).
 */
async function storeResumedPrefill(db: Db, loaded: Loaded, draftId: string, prefill: Prefill | undefined,
                                   covered: readonly string[] = [], decision?: ConsentDecision): Promise<void> {
  if (!prefill) return;
  const initial = withInterviewerRecall(initialDataFromPrefill(prefill), loaded.recall, loaded.accountName, loaded.profileAnswers) ?? {};
  await restoreResumedPrefill(db, draftId, prefill, withConsentAgreed(withoutCovered(initial, covered), decision) as Record<string, unknown>);
}


export default function Form() {
  const styles = useUiStyles();
  const whoTheme = useWhoFormTheme();
  const router = useRouter();
  const params = useLocalSearchParams<FormRouteParams>();
  const { accounts, activity, onBeforeLock, chooseUiLocale, reload, lockVersion, holdRefresh, uiLocale: appUiLocale } =
    useAppState();
  const appUiLocaleRef = useRef(appUiLocale);
  appUiLocaleRef.current = appUiLocale;
  useEffect(() => holdRefresh?.(), [holdRefresh]);
  const lockVersionRef = useRef(lockVersion);
  lockVersionRef.current = lockVersion;
  const account = useStableAccount(accounts.find((a) => a.user_id === params.userId));
  const draftId = UUID.test(params.draftId ?? "") ? params.draftId : undefined;
  const [loaded, setLoaded] = useState<Loaded | undefined>();
  const [locale, setLocale] = useState("en");
  // Server form-label packs (digitva-s028): the revision re-renders when a pack arrives.
  useFormPackRevision();
  const bundledUiTranslations = formUiTranslations(WHO_VA_BUILT_IN_UI_TRANSLATIONS, ENGLISH_UI_MESSAGE_TEMPLATES);
  const uiTranslations = useMemo(() => {
    // The review locale changes the form's chrome while the project's questionnaire keeps its own language.
    const preview = Object.hasOwn(emulatorLocalePacks, appUiLocale) ? bundledUiTranslations[appUiLocale] : undefined;
    return preview ? { ...bundledUiTranslations, [locale]: preview } : bundledUiTranslations;
  }, [appUiLocale, bundledUiTranslations, locale]);
  const [instrument, setInstrument] = useState<
    InstrumentDefinition | undefined
  >();
  const [translationFallback, setTranslationFallback] = useState(false);
  // Training mode: the draft belongs to the training project (its own project_id, plan N10).
  const [trainingDraft, setTrainingDraft] = useState(false);
  const [message, setMessage] = useState("");
  const [saveState, setSaveState] = useState<SaveState>("saved");
  const [languageOpen, setLanguageOpen] = useState(false);
  const [confirmLeave, setConfirmLeave] = useState(false);
  const [confirmFinish, setConfirmFinish] = useState(false);
  const leaveGuard = useLeaveGuard();
  const toast = useToast();
  const shell = useShell();
  const [blockedReferenceData, setBlockedReferenceData] = useState(false);
  const [loadAttempt, setLoadAttempt] = useState(0);
  const controller = useRef<WhoVaDraftController | undefined>(undefined);
  const saveFailedRef = useRef(false);
  const session = useRef<WhoVaSession | undefined>(undefined);
  const loadGeneration = useRef(0);
  // Respondent consent (docs/policy/respondent-consent-notice-draft.md, "Phone flow"): the questionnaire opens
  // once a decision applies; a refusal (or missing settings) locks the covered questions empty.
  const [consentView, setConsentView] = useState<ConsentView>({ kind: "checking" });
  // Purposes ticked on the consent screen before a lock (digitva-ztsa), kept in meta until a decision is recorded.
  const [pendingSelection, setPendingSelection] = useState<Record<string, boolean> | undefined>();
  const pendingWrite = useRef<Promise<void>>(Promise.resolve());
  const pendingTouched = useRef(false);
  const pendingSelectionGeneration = useRef(0);
  const failedPendingSelection = useRef<{ selection: Record<string, boolean>; generation: number } | undefined>(undefined);
  const retryPendingSelection = useRef<(() => Promise<void>) | undefined>(undefined);
  const consentDecisionInProgress = useRef(false);
  // The WHO No, the refusal profile, the confirm before a WHO No is withdrawn, and `changingConsent`: the consent
  // screen opened from the top bar to change the decision on file (the form is closed meanwhile).
  const {
    whoRefused, setWhoRefused, refusalAge, setRefusalAge, refusalSex, setRefusalSex,
    changingConsent, setChangingConsent, confirmWhoGrant, setConfirmWhoGrant, restoreFrom, refusalHandlers,
  } = useRespondentConsent();
  const [serverRefused, setServerRefused] = useState(false);
  const [refusalRecoveryError, setRefusalRecoveryError] = useState(false);
  const [refusalRecoveryAttempt, setRefusalRecoveryAttempt] = useState(0);
  const [refusalRecovered, setRefusalRecovered] = useState(false);
  // True while the consent No is awaiting confirmation: the draft store drops a save that holds it (it would strip the draft).
  const noHeld = useRef(false);
  const whoNo = useWhoNoConfirm({
    onConfirmed: () => {
      noHeld.current = false;
      setWhoRefused(true);
      void controller.current?.saveDraft().catch((error: unknown) => setMessage(errorText(error)));
    },
    // The hold is not released here: it ends on the first non-No change (the restore itself), so a restore that
    // re-emits the No cannot get it saved.
    onReverted: () => {
      void controller.current?.saveDraft().catch((error: unknown) => setMessage(errorText(error)));
    },
  });
  // "Delete draft": offered only while the draft was never sent; `deleted` stops any later autosave re-creating the row.
  const [canDelete, setCanDelete] = useState(false);
  const [confirmDelete, setConfirmDelete] = useState(false);
  const deleted = useRef(false);
  // Why the server (or the phone's own check) would not take this interview, shown above the questionnaire.
  const [refusal, setRefusal] = useState<SendRefusal | undefined>();
  // The "N problems" chip and the safe-area insets the form's own overlays (Sections drawer, problems list) need.
  const [problemCount, setProblemCount] = useState(0);
  const [welcomeDismissed, setWelcomeDismissed] = useState(false);
  const insets = useSafeAreaInsets();
  const serverProblems = useMemo(() => refusalProblems(refusal, t("refusalNotAcceptedNoReason")), [refusal]);

  useEffect(() => {
    const generation = ++loadGeneration.current;
    let active = true;
    setLoaded(undefined);
    setInstrument(undefined);
    setBlockedReferenceData(false);
    setMessage("");
    setTranslationFallback(false);
    setWelcomeDismissed(false);
    controller.current = undefined;
    session.current = undefined;
    if (!account || !draftId) {
      return () => {
        active = false;
      };
    }
    void (async () => {
      let db: Db | undefined;
      try {
        db = await openInterviewerDb(account.user_id);
      } catch (error) {
        if (active && generation === loadGeneration.current) {
          if (
            error instanceof SessionRevokedError ||
            error instanceof SignInRequiredError
          ) {
            await reload();
            if (active && generation === loadGeneration.current) {
              goHome(router);
            }
          } else {
            setBlockedReferenceData(true);
            setMessage(errorText(error));
          }
        }
        return;
      }
      if (!db || !active || generation !== loadGeneration.current) return;
      const context: FormLoadContext = {
        db, account, draftId, params, lockVersion, router, setLoaded, setLocale, setTrainingDraft,
        isCurrent: () => active && generation === loadGeneration.current,
        block: (text) => {
          setBlockedReferenceData(true);
          setMessage(text);
        },
      };
      if (account.standalone) {
        try {
          await loadStandaloneDraft(context);
        } catch (error) {
          if (!active || generation !== loadGeneration.current) return;
          setBlockedReferenceData(true);
          setMessage(errorText(error));
        }
        return;
      }
      try {
        await loadProjectDraft(context);
      } catch (error) {
        if (!active || generation !== loadGeneration.current) return;
        if (
          error instanceof SessionRevokedError ||
          error instanceof SignInRequiredError
        ) {
          await reload();
          if (active && generation === loadGeneration.current) {
            goHome(router);
          }
          return;
        }
        setBlockedReferenceData(true);
        setMessage(definitionErrorMessage(error) ?? errorText(error));
      }
    })();
    return () => {
      active = false;
    };
    // params is a new object each render; its fields are the dependencies.
  }, [
    account,
    draftId,
    params.siteId,
    params.orgUnitId,
    params.deathId,
    params.clientDeathId,
    lockVersion,
    router,
    loadAttempt,
  ]);

  const baseInstrument = loaded?.definition.instrument;

  // The decision that applies to this interview: its own, its registration's, else the project's settings.
  useEffect(() => {
    setConsentView({ kind: "checking" });
    setRefusal(undefined);
    if (!loaded || !draftId) return undefined;
    let live = true;
    void (async () => {
      let row = await getDraftRow(loaded.db, draftId);
      if (row?.upload_issue === "refusal_stale") {
        try {
          if (!account) throw new Error("refusal_server_draft_unavailable");
          await recoverRefusalDraft(account.user_id, loaded.db, row);
          row = await getDraftRow(loaded.db, draftId);
          setLoaded((current) => current ? { ...current, prefill: undefined, binding: { ...current.binding, prefill: undefined } } : current);
          if (live) { setRefusalRecovered(true); setRefusalRecoveryError(false); }
        } catch {
          if (live) setRefusalRecoveryError(true);
          return;
        }
      }
      const answers = await readStoredAnswers(loaded.db, draftId);
      if (live) {
        setServerRefused(row?.upload_issue === "consent_refused");
        restoreFrom(answers);
      }
      const applied = await consentForDraft(loaded.db, {
        id: draftId,
        death_id: row?.death_id ?? loaded.binding.deathId,
        client_death_id: row?.client_death_id ?? loaded.binding.clientDeathId,
      });
      if (isRefused(answers, applied?.record.envelope.decision)) await clearRefusedDraft(loaded.db, draftId);
      const last = await sendRefusal(loaded.db, draftId);
      // The server refused the decision this draft inherited: ask for a new attempt-level one.
      const inheritedRefused = applied && !applied.own && await inheritedConsentRefused(loaded.db, draftId);
      let gateConfig: ProjectConsentConfig | undefined;
      if (loaded.standalone) {
        const profile = await getOfflineProfile().catch(() => null);
        gateConfig = (await standaloneConsentConfigWithSavedNotice(loaded.projectId, loaded.config.locale, { organisation: profile?.facility_name })) ?? undefined;
        if (!gateConfig && !applied) {
          if (live) setConsentView({ kind: "blocked" });
          return;
        }
      } else {
        gateConfig = await getConsentConfig(loaded.db, loaded.projectId);
      }
      const gate = interviewConsentGate(gateConfig);
      if (!live) return;
      setRefusal(last?.message || last?.status === 422 ? last : undefined);
      const config = gate.state === "ask" ? gate.config : gate.state === "off" ? gateConfig : undefined;
      if (applied && !inheritedRefused) {
        // Ticks left from before a decision was recorded (a crash between the two writes): drop them, or draft sync
        // would treat this draft as still on the consent screen and never send it.
        if (await getMeta(loaded.db, consentPendingKey(draftId))) {
          await loaded.db.runAsync("DELETE FROM meta WHERE key = ?", [consentPendingKey(draftId)]);
        }
        if (!live) return;
        const refused = applied.record.envelope.decision === "refused";
        setConsentView({ kind: "ready", covered: refused ? applied.record.covered_fields : [], decision: refused ? "refused" : "granted", required: gate.state !== "off", config });
        return;
      }
      if (gate.state === "ask") {
        const pending = await getMeta<Record<string, boolean>>(loaded.db, consentPendingKey(draftId));
        if (!live) return;
        pendingTouched.current = Boolean(pending);
        setPendingSelection(pending);
        setConsentView({ kind: "ask", config: gate.config });
      }
      else if (gate.state === "off") setConsentView({ kind: "ready", covered: [], decision: "none", required: false });
      else {
        recordError("consent settings unavailable");
        setConsentView({ kind: "ready", covered: gate.covered, unavailable: true, decision: "none", required: true });
      }
    })().catch(() => {
      if (live) setConsentView({ kind: "ready", covered: [...DEFAULT_COVERED_FIELDS], unavailable: true, decision: "none", required: true });
    });
    return () => { live = false; };
  // eslint-disable-next-line react-hooks/exhaustive-deps -- a language switch re-creates `loaded`; consent is decided once per interview
  }, [loaded?.db, loaded?.projectId, draftId, refusalRecoveryAttempt]);

  // Delete draft is offered while the draft was never sent (the store checks again when it deletes).
  useEffect(() => {
    if (!loaded || !draftId || canDelete || saveState !== "saved") return undefined;
    let live = true;
    void isNeverSentDraft(loaded.db, draftId).then((never) => live && setCanDelete(never)).catch(() => undefined);
    return () => { live = false; };
  }, [loaded, draftId, canDelete, saveState]);

  useEffect(() => {
    if (!loaded || !baseInstrument || !account) return;
    let active = true;
    const code = loaded.config.instrumentCode;
    const version = loaded.config.translationVersion;
    void (async () => {
      try {
        // Standalone uses only its version-pinned APK pack and SQLite cache.
        const standalonePack = loaded.standalone
          ? await standaloneTranslationsForDraft(loaded.db, loaded.project.project_id, code, locale, version)
          : undefined;
        const translations = loaded.standalone
          ? standalonePack!.translations
          : await translationsForDraft(
              account.user_id,
              loaded.db,
              loaded.project.project_id,
              code,
              locale,
              version,
              loaded.project.form_options.translation_versions?.[locale],
            );
        if (!active) return;
        if (!Object.hasOwn(emulatorLocalePacks, appUiLocaleRef.current)) await chooseUiLocale(locale);
        setTranslationFallback(standalonePack?.partial ?? (locale !== "en" && !translations));
        setInstrument(applyTranslations(baseInstrument, translations ?? null, locale));
        setMessage("");
      } catch (error) {
        if (
          error instanceof SessionRevokedError ||
          error instanceof SignInRequiredError
        ) {
          await reload();
          if (active) goHome(router);
          return;
        }
        if (active) {
          if (!Object.hasOwn(emulatorLocalePacks, appUiLocaleRef.current)) await chooseUiLocale(locale);
          setInstrument(undefined);
          setMessage(errorText(error));
        }
      }
    })();
    return () => {
      active = false;
    };
  }, [loaded, baseInstrument, locale, account, chooseUiLocale, reload, router]);

  // Save when the app leaves the foreground: Android may kill it there.
  useEffect(() => {
    const subscription = AppState.addEventListener("change", (state) => {
      if (state !== "active")
        void controller.current
          ?.saveDraft()
          .catch((error: unknown) => {
            if (!(error instanceof StoreLockedError)) return setMessage(errorText(error));
            // No toast (the store is closing); "unsaved" until the next successful save, so the loss is not silent.
            recordError("draft background save failed: store locking");
            saveFailedRef.current = true;
            setSaveState("unsaved");
          });
    });
    return () => subscription.remove();
  }, []);

  // Locking saves the open draft before the database closes.
  useEffect(
    () => {
      const drainPendingWrites = async () => {
        let write: Promise<void>;
        do {
          write = pendingWrite.current;
          await write;
        } while (write !== pendingWrite.current);
      };
      return onBeforeLock(async () => {
        await controller.current?.saveDraft();
        await drainPendingWrites();
        await retryPendingSelection.current?.();
        await drainPendingWrites();
      });
    },
    [onBeforeLock],
  );

  // Autosaves count as activity, so typing a long answer never trips the idle lock.
  const draftStore = useMemo(() => {
    if (!loaded || loaded.accessVersion !== lockVersion || !draftId) return undefined;
    // A normal questionnaire save may replace the early shell, but its first-save prefill column must not
    // reintroduce respondent details when no usable grant is available.
    const binding = consentView.kind === "ready" && (!consentView.required || consentView.decision === "granted")
      ? loaded.binding
      : { ...loaded.binding, prefill: undefined };
    const store = createDraftStore(loaded.db, {
      projectId: loaded.projectId,
      siteId: loaded.siteId,
      orgUnitId: loaded.orgUnitId,
      binding,
      locale: loaded.config.locale,
      translationVersion: loaded.config.translationVersion,
      definitionPin: loaded.definition.pin,
      ...(loaded.standalone ? {} : { phoneCaseSeq: allocatePhoneCaseSeq }),
    });
    let configSaved = false;
    const writeLatest = coalesceLatest(async (draft: Parameters<typeof store.save>[0]) => {
      // Keep the questionnaire choices with the encrypted draft so a later
      // pack refresh cannot silently change its language or modules. Once per
      // mount: they cannot change while the form is open (digitva-wh4w).
      if (!configSaved) {
        await setMeta(loaded.db, draftConfigKey(draftId), loaded.config);
        configSaved = true;
      }
      // Remember the interviewer's own details for the next interview.
      const recall = recallFromData(draft.data);
      if (recall && recallChanged(loaded.recall, recall)) {
        await setMeta(loaded.db, RECALL_META_KEY, recall);
        loaded.recall = recall;
      }
      return store.save(draft);
    });
    return {
      ...store,
      save: (draft: Parameters<typeof store.save>[0]) => {
        if (deleted.current) return Promise.resolve(); // the draft was deleted: nothing may bring its row back
        if (noHeld.current && draft.data.Id10013 === "no") return Promise.resolve(); // asking first
        if (loaded.accessVersion !== lockVersionRef.current) {
          return Promise.reject(new Error("interview_access_changed"));
        }
        activity();
        return writeLatest(draft);
      },
    };
  }, [loaded, draftId, activity, lockVersion, consentView]);

  // A stored draft replaces these on mount (the form's restore), so they only fill a new one.
  const covered = consentView.kind === "ready" ? consentView.covered : [];
  const initialData = useMemo(() => {
    if (!loaded) return undefined;
    const data = withInterviewerRecall(initialDataFromPrefill(loaded.prefill), loaded.recall, loaded.accountName, loaded.profileAnswers);
    const answers = covered.length ? withoutCovered(data, covered) : data;
    // Agreed on the consent screens: the WHO consent question is answered, not asked again (owner 2026-11-13).
    return withConsentAgreed(answers, consentView.kind === "ready" ? consentView.decision : undefined);
  }, [loaded, covered, consentView]);
  const lockedNames = useMemo(
    () => (covered.length ? [...new Set([...(loaded?.prefill?.lockedQuestionNames ?? []), ...covered])] : loaded?.prefill?.lockedQuestionNames),
    [loaded, covered],
  );

  // Once consent is granted, write the draft row at once (digitva-2mww): a lock on the consent screen or the
  // "Before you begin" dialog has no form controller to save, so without a row the interview would be lost.
  // `initialData` (prefill, recall, consent) is the body: a stored draft replaces it on the form's restore.
  // Insert-only and outside the coalescing autosave writer, so it never replaces answers already saved or queued.
  const writeSkeleton = async (pendingSelection?: Record<string, boolean>) => {
    if (deleted.current || !loaded || !draftId || !draftStore || !instrument || !initialData) return;
    if (loaded.accessVersion !== lockVersionRef.current) throw new Error("interview_access_changed");
    const now = new Date().toISOString();
    const skeleton = {
      schemaVersion: 1 as const, formVersion: WHO_VA_FORM_VERSION, id: draftId, instrumentId: instrument.id,
      instrumentVersion: instrument.version, currentSection: instrument.sections[0].name, createdAt: now, updatedAt: now,
      data: initialData,
    };
    if (pendingSelection) {
      await draftStore.savePendingConsent(skeleton, consentPendingKey(draftId), pendingSelection);
    } else {
      await draftStore.createIfAbsent(skeleton);
    }
  };
  const reportSkeletonError = (error: unknown) => {
    if (error instanceof StoreLockedError) recordError("draft row at consent skipped: store locking");
    else {
      recordError(`consent draft save ${describeError(error)}`);
      toast.show({ kind: "error", text: t("draftNotSaved") });
    }
  };
  const skeletonWritten = useRef(false);
  useEffect(() => {
    if (skeletonWritten.current || deleted.current) return;
    if (!loaded || !draftId || !draftStore || !instrument || !initialData) return;
    if (consentView.kind !== "ready" || consentView.decision !== "granted") return;
    skeletonWritten.current = true;
    void writeSkeleton().catch(reportSkeletonError);
  }, [loaded, draftId, draftStore, instrument, initialData, consentView]);

  // The first tick on the consent screen is work worth keeping (digitva-ztsa): the ticks go to meta and the
  // draft row exists, so a lock before "Respondent agrees" resumes on this screen. An untouched screen writes nothing.
  const savePendingSelection = (selection: Record<string, boolean>) => {
    if (!loaded || !draftId || consentDecisionInProgress.current) return;
    if (!pendingTouched.current && !Object.values(selection).some(Boolean)) return;
    pendingTouched.current = true;
    const generation = ++pendingSelectionGeneration.current;
    pendingWrite.current = pendingWrite.current
      .then(async () => {
        if (deleted.current) return;
        await writeSkeleton(selection);
        if (pendingSelectionGeneration.current === generation) failedPendingSelection.current = undefined;
      })
      .catch((error: unknown) => {
        if (pendingSelectionGeneration.current === generation) failedPendingSelection.current = { selection, generation };
        reportSkeletonError(error);
      });
  };
  retryPendingSelection.current = async () => {
    const failed = failedPendingSelection.current;
    if (!failed || deleted.current || !pendingTouched.current || consentDecisionInProgress.current) return;
    const { generation, selection } = failed;
    // Put the one retry on the same serialized queue as checkbox writes. If a newer tick or decision
    // arrives while waiting, the generation and pendingTouched checks make this retry a no-op.
    pendingWrite.current = pendingWrite.current.then(async () => {
      if (deleted.current || consentDecisionInProgress.current || !pendingTouched.current || pendingSelectionGeneration.current !== generation ||
          failedPendingSelection.current?.generation !== generation) return;
      try {
        await writeSkeleton(selection);
        if (pendingSelectionGeneration.current === generation) failedPendingSelection.current = undefined;
      } catch (error) {
        reportSkeletonError(error);
      }
    });
    await pendingWrite.current;
  };

  // Audio, photographs and documents (docs/policy/phone-attachments.md). Files go up ahead of the interview;
  // a direct start (no case) is named to the server by its draft id.
  const attachmentServices = useAttachmentServices({
    db: loaded?.db,
    draftId,
    projectId: loaded?.projectId ?? null,
  });
  const formServices = useMemo(() => ({ ...platformServices, ...attachmentServices }), [attachmentServices]);

  // With the questionnaire open, a message is a toast so the form never shifts; the blocked screens below show it in place.
  const editorShown = Boolean(loaded && instrument && draftStore && !blockedReferenceData);
  useEffect(() => {
    if (!message || !editorShown) return;
    toast.show({ kind: "error", text: message });
    setMessage("");
  }, [message, editorShown, toast]);

  if (loaded && loaded.accessVersion !== lockVersion) {
    return <ActivityIndicator style={{ flex: 1 }} />;
  }
  if (!account || !draftId) return <Redirect href="/" />;
  if (!isUnlocked(account.user_id)) {
    return (
      <Redirect
        href={{ pathname: "/unlock", params: { userId: account.user_id } }}
      />
    );
  }
  if (blockedReferenceData) {
    return (
      <Screen title={t("appName")}>
        <Text style={styles.error}>{message}</Text>
        <Button
          kind="secondary"
          label={t("refresh")}
          onPress={() => setLoadAttempt((attempt) => attempt + 1)}
        />
        <Button
          kind="secondary"
          label={t("cancel")}
          onPress={() => router.back()}
        />
      </Screen>
    );
  }
  if (loaded?.readOnlyData) {
    const labels = new Map(loaded.definition.instrument.questions.map((question) => [question.name, question.label.en]));
    return (
      <Screen title={t("standaloneDraftReadOnlyTitle")}>
        <Text style={styles.error} accessibilityRole="alert" testID="standalone-draft-read-only">{t("standaloneDraftReadOnly")}</Text>
        {Object.entries(loaded.readOnlyData).map(([name, value]) => (
          <Text key={name} style={styles.muted}>{`${labels.get(name) ?? name}: ${Array.isArray(value) ? value.join(", ") : typeof value === "object" && value !== null ? JSON.stringify(value) : String(value ?? "")}`}</Text>
        ))}
        <Button kind="secondary" label={t("cancel")} onPress={() => router.back()} />
      </Screen>
    );
  }
  if (!loaded || !draftStore) return <ActivityIndicator style={{ flex: 1 }} />;
  if (refusalRecoveryError) return <Screen title={t("appName")}><Text style={styles.error} accessibilityRole="alert">{locale.startsWith("hi") ? "सर्वर से इनकार की स्थिति नहीं मिल सकी। इंटरनेट जाँचें और फिर प्रयास करें।" : "Could not refresh the server's refusal. Check the connection and try again."}</Text><Button label={t("retry")} onPress={() => { setRefusalRecoveryError(false); setRefusalRecoveryAttempt((n) => n + 1); }} /><Button kind="secondary" label={t("cancel")} onPress={() => router.back()} /></Screen>;
  if (!instrument) {
    return (
      <Screen title={t("appName")}>
        <Text style={styles.error}>
          {message || t("questionnaireLanguageUnavailable")}
        </Text>
        <Button
          kind="secondary"
          label={t("cancel")}
          onPress={() => router.back()}
        />
      </Screen>
    );
  }

  // The first decision (before the questionnaire opens), or a change of the one on file from the top bar.
  const askConfig = consentView.kind === "ask" ? consentView.config : changingConsent && consentView.kind === "ready" ? consentView.config : undefined;
  if (askConfig) {
    const config = askConfig;
    const changing = consentView.kind === "ready";
    const recordConsent = async (envelope: ConsentRecordEnvelope) => {
      consentDecisionInProgress.current = true;
      try {
        const record = storedConsent(envelope, config, account!.user_id);
        // Replaces the decision on file: only this record travels with the interview (the server keeps the newest).
        await saveDraftConsent(loaded!.db, draftId!, record);
        await pendingWrite.current;
        await loaded!.db.runAsync("DELETE FROM meta WHERE key = ?", [consentPendingKey(draftId!)]);
        pendingTouched.current = false;
        pendingSelectionGeneration.current += 1;
        failedPendingSelection.current = undefined;
        if (envelope.decision === "granted" && (serverRefused || (changing && consentView.kind === "ready" && consentView.decision === "refused"))) {
          await setMeta(loaded!.db, `consent:resume-who:${draftId}`, true);
          const prefill = await rebuiltPrefill(loaded!);
          await storeResumedPrefill(loaded!.db, loaded!, draftId!, prefill, [], "granted");
          setLoaded((current) => current ? { ...current, prefill, binding: { ...current.binding, prefill } } : current);
        }
        if (envelope.decision === "refused") {
          setLoaded((current) => current ? { ...current, prefill: undefined, binding: { ...current.binding, prefill: undefined } } : current);
        }
        if (loaded!.standalone) {
          // The exact text the respondent saw travels with the record on the later push (contract section 17).
          const notice = config.notice_versions.find((version) => version.notice_version_id === envelope.notice_version_id) as
            | (typeof config.notice_versions[number] & { bundle_version?: string; bundle_sha256?: string }) | undefined;
          if (!notice?.bundle_version || !notice.bundle_sha256) throw new Error("standalone_notice_unknown");
          await saveStandaloneConsent(loaded!.db, draftId!, {
            envelope, notice_text: notice.text, bundle_version: notice.bundle_version, bundle_sha256: notice.bundle_sha256,
          });
        }
        // A refusal takes the covered answers off the stored draft and its prefill now, not only in memory.
        if (envelope.decision === "refused") await stripDraftCovered(loaded!.db, draftId!, record.covered_fields);
        const granted = envelope.decision !== "refused";
        setConsentView({
          kind: "ready", covered: granted ? [] : record.covered_fields, decision: granted ? "granted" : "refused", required: true, config,
        });
        setChangingConsent(false);
        if (granted && serverRefused) { setServerRefused(false); setWhoRefused(true); }
        toast.show({
          kind: granted ? "success" : "info",
          text: t(changing ? (granted ? "consentChangedAgreed" : "consentChangedRefused") : granted ? "consentRecordedForInterview" : "consentRefusedInterview"),
        });
      } catch (error) {
        toast.show({ kind: "error", text: errorText(error) });
      } finally {
        consentDecisionInProgress.current = false;
      }
    };
    return (
      <Screen title={t("consentHeading")}>
        <RespondentConsentPanel config={config} language={locale} clientDraftId={draftId!} makeId={randomUUID}
          {...(changing ? {} : { initialSelection: pendingSelection, onSelectionChange: savePendingSelection })} onDecision={(envelope) => void recordConsent(envelope)} />
        <Button kind="secondary" label={t("cancel")} onPress={() => (changing ? setChangingConsent(false) : router.back())} />
      </Screen>
    );
  }
  if (consentView.kind === "blocked") {
    return (
      <Screen title={t("consentHeading")}>
        <Text accessibilityRole="alert" style={styles.error}>{t("standaloneConsentUnavailable")}</Text>
        <Button kind="secondary" label={t("cancel")} onPress={() => router.back()} />
      </Screen>
    );
  }
  if (consentView.kind !== "ready") return <ActivityIndicator style={{ flex: 1 }} />;

  if (whoRefused || serverRefused || consentView.decision === "refused") {
    // On the phone the refusal lives in the encrypted draft store: saved, marked complete, sent with the next upload.
    const persistence: ConsentPersistence = {
      consentRefused: serverRefused || consentView.decision === "refused",
      saveRefusal: async (refusalData) => {
        try {
          const now = new Date().toISOString();
          const existing = await draftStore.load?.(draftId);
          const data = refusalData(existing?.data);
          await draftStore.save(existing ? { ...existing, updatedAt: now, data } : {
            schemaVersion: 1, formVersion: WHO_VA_FORM_VERSION, id: draftId, instrumentId: instrument.id,
            instrumentVersion: instrument.version, currentSection: instrument.sections[0].name, createdAt: now, updatedAt: now, data,
          });
          await markCompleted(loaded.db, draftId, { valid: true, issues: [] });
          leaveGuard.release();
          router.back();
        } catch (error) { setMessage(errorText(error)); }
      },
      reopenConsent: () => {
        if (consentView.config) setChangingConsent(true);
        else setMessage(t("consentUnavailableInterview"));
      },
      grantWhoConsent: () => grantWhoConsent(),
    };
    const grantWhoConsent = async () => {
      try {
        await controller.current?.saveDraft();
        await clearRefusedDraft(loaded.db, draftId);
        const prefill = await rebuiltPrefill(loaded);
        await runInTransaction(loaded.db, async (tx) => {
          if (await resetEnvelopeToWhoYes(tx, draftId)) {
            await setMeta(tx, `consent:resume-who:${draftId}`, true);
            await storeResumedPrefill(tx, loaded, draftId, prefill, covered);
          }
        });
        setLoaded((current) => current ? { ...current, prefill, binding: { ...current.binding, prefill } } : current);
        setWhoRefused(false);
        setConfirmWhoGrant(false);
      } catch (error) { setMessage(errorText(error)); }
    };
    return <Screen title={t("appName")}>{refusalRecovered ? <Text style={styles.text}>{locale.startsWith("hi") ? "सर्वर पर इनकार दर्ज है। पुराने उत्तर हटा दिए गए हैं; आगे बढ़ने के लिए सहमति की फिर पुष्टि करें।" : "The server recorded a refusal. Previous answers were removed; confirm consent again to continue."}</Text> : null}<RefusalPanel locale={locale} age={refusalAge} sex={refusalSex} onAge={setRefusalAge} onSex={setRefusalSex} {...refusalHandlers(persistence)} onNew={() => { leaveGuard.release(); router.back(); }} />{confirmWhoGrant ? <ConfirmDialog title={locale.startsWith("hi") ? "सहमति की पुष्टि करें" : "Confirm consent"} message={locale.startsWith("hi") ? "क्या उत्तरदाता ने अब साक्षात्कार के लिए सहमति दी है? हटाए गए उत्तर वापस नहीं आएंगे।" : "Has the respondent now agreed to the interview? Removed answers will not be restored."} confirmLabel={locale.startsWith("hi") ? "हाँ, सहमति दी" : "Yes, consent granted"} cancelLabel={t("cancel")} onConfirm={() => void persistence.grantWhoConsent()} onCancel={() => setConfirmWhoGrant(false)} /> : null}{message ? <Text style={styles.error}>{message}</Text> : null}</Screen>;
  }

  const intakeNote = (loaded.config.intakeNote ?? loaded.project.form_options?.intake_note ?? "").trim();
  const showWelcome =
    !welcomeDismissed &&
    !loaded.hasStartedSection &&
    loaded.config.enabledExtensions.includes("intake_screen") &&
    Boolean(intakeNote);
  if (showWelcome) {
    return (
      <Screen title={t("beforeYouBegin")} variant="immersive">
        <ConfirmDialog
          title={t("beforeYouBegin")}
          message={welcomeMessage(intakeNote, t("beforeYouBegin"))}
          confirmLabel={t("startQuestionnaire")}
          onConfirm={() => setWelcomeDismissed(true)}
          onCancel={() => router.back()}
        />
      </Screen>
    );
  }

  /** Save what is typed, then close the questionnaire for the consent screen (its answers come back from the stored draft). */
  async function changeConsent() {
    try {
      await flushDraft();
    } catch {
      setSaveState("unsaved");
      setMessage(t("draftNotSaved"));
      return;
    }
    controller.current = undefined;
    session.current = undefined;
    setChangingConsent(true);
  }

  /** Delete this never-sent draft with its consent record and files, then back to the worklist. */
  async function deleteThisDraft() {
    setConfirmDelete(false);
    deleted.current = true;
    try {
      if (!(await deleteUnsentDraft(loaded!.db, draftId!))) throw new Error("draft_not_deletable");
    } catch {
      deleted.current = false;
      setCanDelete(false);
      toast.show({ kind: "error", text: t("deleteDraftFailed") });
      return;
    }
    toast.show({ kind: "success", text: t("deleteDraftDone") });
    router.dismissTo(account!.standalone
      ? { pathname: "/standalone", params: { userId: account!.user_id } }
      : { pathname: "/worklist", params: { userId: account!.user_id, view: "interviews", filter: "drafts" } });
  }

  /**
   * The vendored saveDraft reports a store error through onDraftError and still resolves, so a rejection never
   * comes: check the flag it sets. Cleared by the next successful save.
   */
  async function flushDraft() {
    await controller.current?.saveDraft();
    if (saveFailedRef.current) throw new Error("draft_save_failed");
  }

  /** Flush first; a failed save asks before leaving so typed answers are never dropped silently. */
  async function leave() {
    try {
      await flushDraft();
    } catch (error) {
      setSaveState("unsaved");
      setMessage(errorText(error));
      setConfirmLeave(true);
      return;
    }
    leaveGuard.release();
    router.back();
  }
  leaveGuard.handler.current = () => void leave();

  async function saveNow() {
    setSaveState("saving");
    try {
      await flushDraft();
      setSaveState("saved");
      toast.show({ kind: "success", text: t("draftSaved") });
    } catch (error) {
      setSaveState("unsaved");
      setMessage(errorText(error));
    }
  }

  async function switchLocale(code: string) {
    try {
      await flushDraft();
    } catch (error) {
      setMessage(errorText(error));
      return;
    }
    setLoaded((current) => {
      if (!current) return current;
      return {
        ...current,
        config: {
          ...current.config,
          locale: code,
          translationVersion:
            current.definition.pin &&
            current.definition.pin.instrumentVersion !== current.project.form_options.instrument_version
              ? undefined
              : current.project.form_options?.translation_versions?.[code] ??
                (current.standalone ? standaloneTranslationVersion(code) : undefined),
        },
      };
    });
    setLocale(code);
  }

  async function complete(result: SubmissionValidationResult, autoRunSmartVa = true) {
    if (!loaded || !draftId) return;
    const completion = { valid: result.valid, issues: result.issues };
    if (!isUploadable(result.data, completion)) {
      setMessage(t("finishNeedsOutcome"));
      return;
    }
    // What the server checks on a direct start, with its messages: a failing interview stays a draft.
    const issues = preSendIssues(result.data, {
      valid: result.valid,
      direct: !loaded.binding.deathId && !loaded.binding.clientDeathId,
    });
    if (issues.length) {
      recordError(`precheck ${issues.map((issue) => issue.message).join(",")}`);
      setRefusal({
        ref: "precheck",
        message: issues.map((issue) => t(issue.message)).join("\n"),
        fields: [...new Set(issues.flatMap((issue) => issue.fields))],
        at: new Date().toISOString(),
      });
      controller.current?.showProblems();
      return;
    }
    try {
      await flushDraft();
      try {
        await recordDraftTimeline(loaded.db, draftId, "submit_started");
      } catch {
        // The answer save is already durable; a concurrent milestone write must not strand it.
      }
      await markCompleted(loaded.db, draftId, completion, result.data);
      if (loaded.standalone && loaded.config.smartva === null) await freezeSmartVaFromAnswers(result.data);
      if (autoRunSmartVa && completion.valid && !isRefused(result.data, consentView.kind === "ready" ? consentView.decision : undefined)) {
        void ensureLocalSmartVa({ db: loaded.db, userId: account!.user_id, draftId }).catch(() => undefined);
      }
    } catch (error) {
      // Stay on the form with the answers intact; say what went wrong (digitva-jish).
      setMessage(
        error instanceof Error && error.message === "draft_conflict" ? t("formDraftConflict")
          : error instanceof Error && ["draft_save_failed", "draft_not_found"].includes(error.message) ? t("draftNotSaved")
          : errorText(error),
      );
      return;
    }
    // Completion is durable at this point. A stale send-error marker must not keep a completed
    // interview open or make Finish appear to have failed.
    try {
      await clearSendError(loaded.db, draftId);
    } catch (error) {
      recordError(`completed draft cleanup ${describeError(error)}`);
    }
    leaveGuard.release();
    router.back();
  }

  /**
   * A standalone interview frozen with no SmartVA settings (its profile lacked them at first save) takes HIV and
   * malaria from its own Id10002/Id10003 answers and the country from the profile (digitva-0vz7). Best effort: the
   * interview is already complete, and SmartVA asks for settings when this leaves them empty.
   */
  async function freezeSmartVaFromAnswers(data: SubmissionValidationResult["data"]) {
    if (!loaded || !draftId) return;
    try {
      const profile = await getOfflineProfile().catch(() => null);
      const smartva = await standaloneSmartVaSnapshotFromAnswers(profile, data, loaded.config.instrumentCode, loaded.definition.instrument.version);
      if (!smartva) return;
      const stored = await getMeta<DraftConfig>(loaded.db, draftConfigKey(draftId));
      if (!isDraftConfig(stored) || stored.smartva != null) return;
      loaded.config = { ...stored, smartva };
      await setMeta(loaded.db, draftConfigKey(draftId), loaded.config);
    } catch {
      // Left empty: SmartVA reports config_needed, as before.
    }
  }

  /** Finish without the form's own "complete": allowed for an incomplete outcome only. */
  function finishIncomplete() {
    const result = session.current?.validate();
    if (result) void complete(result, false);
  }

  const locales = questionnaireLocales(
    loaded.project.form_options?.available_locales,
  );
  const menuItems: SheetItem[] = [
    { key: "finish", label: t("finishIncomplete"), onPress: () => setConfirmFinish(true) },
    ...(locales.length > 1 ? [{ key: "language", label: t("questionnaireLanguage"), onPress: () => setLanguageOpen(true) }] : []),
    { key: "help", label: t("formHelp"), onPress: () => shell.openSheet("help") },
    { key: "preview", label: t("formPreviewAnswers"), onPress: () => controller.current?.openPreview() },
    { key: "save", label: t("saveNow"), onPress: () => void saveNow() },
    ...(consentView.required && consentView.config ? [{ key: "consent", label: t("consentChangeDecision"), onPress: () => void changeConsent() }] : []),
    ...(canDelete ? [{ key: "delete", label: t("deleteDraft"), onPress: () => setConfirmDelete(true) }] : []),
  ];
  const consentChip = consentView.required
    ? {
        label: t(consentView.decision === "granted" ? "consentChipAgreed" : "consentChipNotRecorded"),
        decision: consentView.decision,
        ...(consentView.config ? { onPress: () => void changeConsent() } : {}),
      }
    : undefined;
  return (
    <Screen title={t("appName")} variant="immersive">
      <FormTopBar
        title={revisionName({ prefill: loaded.prefill }) ?? t("appName")}
        saveState={saveState}
        onBack={() => void leave()}
        menuItems={menuItems}
        problemCount={problemCount}
        onProblems={() => controller.current?.showProblems()}
        consentChip={consentChip}
      />
      {whoNo.dialog}
      {confirmLeave ? (
        <ConfirmDialog
          title={t("leaveUnsavedTitle")}
          message={t("leaveUnsavedMessage")}
          confirmLabel={t("leaveAnyway")}
          cancelLabel={t("stay")}
          onConfirm={() => { setConfirmLeave(false); leaveGuard.release(); router.back(); }}
          onCancel={() => setConfirmLeave(false)}
        />
      ) : null}
      {confirmFinish ? (
        <ConfirmDialog
          title={t("finishIncompleteTitle")}
          message={t("finishIncompleteMessage")}
          confirmLabel={t("finishIncomplete")}
          cancelLabel={t("stay")}
          onConfirm={() => { setConfirmFinish(false); finishIncomplete(); }}
          onCancel={() => setConfirmFinish(false)}
        />
      ) : null}
      {confirmDelete ? (
        <ConfirmDialog
          destructive
          title={t("deleteDraftTitle")}
          message={t("deleteDraftMessage")}
          confirmLabel={t("deleteDraft")}
          onConfirm={() => void deleteThisDraft()}
          onCancel={() => setConfirmDelete(false)}
        />
      ) : null}
      {trainingDraft ? <Text style={[styles.muted, { paddingHorizontal: 16 }]} numberOfLines={1} testID="form-training-mode">{`${t("trainingMode")} · ${t("trainingPractice")}`}</Text> : null}
      {loaded.adopted ? <Text style={[styles.muted, { paddingHorizontal: 16 }]} testID="form-adopted-notice">{t("formDefinitionAdopted")}</Text> : null}
      {translationFallback ? <Text style={[styles.muted, { paddingHorizontal: 16 }]} numberOfLines={1} testID={loaded.standalone ? "standalone-translation-fallback" : undefined}>{t(loaded.standalone ? "questionnairePartialEnglishFallback" : "questionnaireEnglishFallback")}</Text> : null}
      {consentView.unavailable ? <Text style={[styles.muted, { paddingHorizontal: 16 }]} testID="consent-unavailable">{t("consentUnavailableInterview")}</Text> : null}
      <Sheet
        visible={languageOpen}
        title={t("questionnaireLanguage")}
        onClose={() => setLanguageOpen(false)}
        items={locales.map((entry) => ({ key: entry.code, label: entry.label, selected: entry.code === locale, onPress: () => void switchLocale(entry.code) }))}
      />
      <View style={{ flex: 1 }}>
        <WhoVaForm
          theme={whoTheme}
          key={`${locale}:${covered.length}`}
          instrument={instrument}
          locale={locale}
          uiTranslations={uiTranslations}
          showEnglish={locale !== "en"}
          draftId={draftId}
          draftStore={draftStore}
          {...(initialData ? { initialData } : {})}
          {...(lockedNames ? { lockedQuestionNames: lockedNames } : {})}
          platform={formServices}
          condensePrompts
          compactFooter
          safeInsets={{ top: insets.top, bottom: insets.bottom }}
          {...(serverProblems ? { serverProblems } : {})}
          onProblemsChange={setProblemCount}
          onChange={(data) => {
            noHeld.current = isRefused(data); // set before the autosave that follows this change; cleared by the first non-No one
            whoNo.onChange(data);
            // A section change or a restored draft landing on the consent page: agreed means "yes" (owner 2026-11-13).
            agreeConsentOnPage(session.current, consentView.kind === "ready" ? consentView.decision : undefined);
          }}
          autoSaveDraftOnChange
          onDraftController={(next) => {
            if (loaded.accessVersion === lockVersionRef.current) {
              controller.current = next;
            }
          }}
          onReady={(next) => {
            if (loaded.accessVersion === lockVersionRef.current) {
              session.current = next;
              whoNo.onReady(next);
              agreeConsentOnPage(next, consentView.kind === "ready" ? consentView.decision : undefined);
              // A saved draft may hold covered answers from before the refusal: they are dropped, not sent.
              const held = next.getSnapshot().data;
              if (covered.some((name) => name in held)) {
                next.replaceData(withoutCovered(held, covered));
                if (draftId) void deleteCoveredAttachments(loaded.db, draftId, covered).catch(() => undefined);
                void controller.current?.saveDraft().catch(() => undefined);
              }
            }
          }}
          onDraftError={(error) => {
            // A save that lands while the store is closing: no toast (the lock screen follows), but the change it
            // carried may be newer than the before-lock save, so "unsaved" stays until the next successful save.
            const locking = error instanceof StoreLockedError;
            // The failure code only (e.g. draft_conflict); describeError scrubs the rest, and answers never reach it.
            recordError(locking ? "draft save failed: store locking" : `draft ${describeError(error)}`);
            saveFailedRef.current = true;
            setSaveState("unsaved");
            if (!locking) setMessage(t("draftNotSaved"));
          }}
          onDraftSaved={() => {
            saveFailedRef.current = false;
            setSaveState("saved");
            if (typeof recordDraftMilestones === "function") {
              void recordDraftMilestones(
                loaded.db,
                draftId,
                loaded.definition.instrument.sections.map((section) => section.name),
              ).catch(() => undefined);
            }
          }}
          onComplete={(result) => void complete(result)}
        />
      </View>
    </Screen>
  );
}
