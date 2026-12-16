/**
 * Provider of the phone shell (header, tabs and the Account, Help and Sync sheets): resolves which interviewer
 * the screen belongs to, keeps the sync status, runs Send now and Refresh from anywhere, and files the current
 * screen for the error log. Native only; the browser has its own header (src/web/AppHeader.web.tsx).
 */
import { useGlobalSearchParams, usePathname } from "expo-router";
import { useCallback, useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { Keyboard, Linking } from "react-native";

import { subscribeUnlocks, useAppState } from "../AppState";
import { ConfirmDialog } from "../ConfirmDialog";
import { UNKNOWN_SERVER } from "../accountServer";
import { isPlayDistribution } from "../appVariant";
import { installErrorLog } from "../errorLogDb";
import { flushErrors, setErrorRoute } from "../errorLog";
import { t } from "../i18n";
import { isUnlocked, openInterviewerDb, unsentWork } from "../interviewerDb";
import { isOffline, OfflineError } from "../network";
import { readNotificationState } from "../notificationState";
import { refreshAuthorizedProjectDefinitions, refreshCases, refreshReferenceData } from "../sync";
import { useToast } from "../toast";
import { updateToPromptAfterUnlock } from "../updateCheck";
import { errorText } from "../ui";
import type { WorkSummary } from "../unsentWork";
import { isPreLoginRoute, showNativeBackTitle, showNativeHeader, showNativeTabs } from "./navAdapter";
import { resolveModeBanner } from "./ModeBanner";
import { AccountSheet, HelpSheet, SyncSheet } from "./sheets";
import { ShellContext, type Shell, type ShellSheet, type SyncStatus } from "./shellContext";

const first = (value: string | string[] | undefined) => (Array.isArray(value) ? value[0] : value);
/** Tab screens that only list work: arriving from one to another changes no count. */
const LIST_TABS = new Set(["/worklist", "/coding", "/reviewing"]);
/** The result line of a send: the message without its support line. */
const oneLine = (text: string) => text.split("\n")[0];

/** True while the soft keyboard is up (the tabs step aside). */
export function useKeyboardOpen(): boolean {
  const [open, setOpen] = useState(false);
  useEffect(() => {
    const subscriptions = [Keyboard.addListener("keyboardDidShow", () => setOpen(true)), Keyboard.addListener("keyboardDidHide", () => setOpen(false))];
    return () => subscriptions.forEach((subscription) => subscription.remove());
  }, []);
  return open;
}

export function ShellProvider({ children }: { children: ReactNode }) {
  const pathname = usePathname().replace(/\/$/, "") || "/";
  const params = useGlobalSearchParams<{ userId?: string | string[] }>();
  const { accounts, lockVersion, offline, dataChanged, syncAccount, reload, device, ready, slot, standaloneAvailable = false } = useAppState();
  const toast = useToast();
  const keyboardOpen = useKeyboardOpen();
  const [sheet, setSheet] = useState<ShellSheet>(null);
  const [work, setWork] = useState<WorkSummary>();
  const [lastAt, setLastAt] = useState<number>();
  const [busy, setBusy] = useState(false);
  const [result, setResult] = useState<string>();
  const busyRef = useRef(false);
  // Insertion order is mount order; a Map keeps a key's place when its title changes.
  const [titles, setTitles] = useState<Map<object, string>>(() => new Map());

  const requested = first(params.userId);
  const userId = requested && accounts.some((account) => account.user_id === requested) ? requested : undefined;
  const account = accounts.find((account) => account.user_id === userId);
  const standalone = account?.standalone === true;
  const server = account && !standalone && !account.signed_out && account.server !== UNKNOWN_SERVER && account.server === device?.server ? account.server : undefined;
  const unlocked = userId ? isUnlocked(userId) : false;

  // After each successful unlock (at most 4 offers a day, src/updateCheck.ts): tell, never install. Silent when
  // nothing is known. An unlock seen before the screen knows its account waits for it; one for an account that may
  // not check (standalone, signed out, unknown server) is dropped. The Google Play build never checks: Play updates
  // it and forbids offering the hosted APK.
  const [unlockSeq, setUnlockSeq] = useState(0);
  const handledUnlock = useRef(0);
  const [updateOffer, setUpdateOffer] = useState<{ version: string; url: string }>();
  useEffect(() => subscribeUnlocks(() => setUnlockSeq((seq) => seq + 1)), []);
  useEffect(() => {
    if (unlockSeq === handledUnlock.current || !userId || !unlocked) return;
    handledUnlock.current = unlockSeq;
    if (!server || isPlayDistribution()) return;
    void updateToPromptAfterUnlock(server).then((offer) => { if (offer) setUpdateOffer(offer); }).catch(() => undefined);
  }, [unlockSeq, userId, unlocked, server]);

  useEffect(() => installErrorLog(), []);
  useEffect(() => setErrorRoute(pathname), [pathname]);
  useEffect(() => void flushErrors(), [lockVersion]);

  const recount = useCallback(async () => {
    if (!userId || !isUnlocked(userId)) {
      setWork(undefined);
      return;
    }
    try {
      setWork(await unsentWork(userId, device?.device_code));
      const state = await readNotificationState(userId);
      if (state?.lastSuccessfulFullSyncAt) setLastAt((current) => Math.max(current ?? 0, state.lastSuccessfulFullSyncAt!));
    } catch {
      setWork(undefined);
    }
  }, [userId, device?.device_code]);
  // Work is saved on forms, registrations and cases and sent from lists, so count again on a screen change, a lock/unlock
  // and after a send. Moving between the list tabs (Home, Code, Review) saves and sends nothing: no recount.
  const lastPathname = useRef(pathname);
  useEffect(() => {
    const previous = lastPathname.current;
    lastPathname.current = pathname;
    if (previous !== pathname && LIST_TABS.has(previous) && LIST_TABS.has(pathname)) return;
    void recount();
  }, [recount, pathname, lockVersion, busy]);
  useEffect(() => setLastAt(undefined), [userId]);

  const run = useCallback(async (action: (id: string, db: Awaited<ReturnType<typeof openInterviewerDb>>) => Promise<{ text: string; failed?: boolean }>) => {
    if (!userId || busyRef.current) return;
    busyRef.current = true;
    setBusy(true);
    try {
      const outcome = await action(userId, await openInterviewerDb(userId));
      setResult(outcome.text);
      setLastAt(Date.now());
      toast.show({ kind: outcome.failed ? "error" : "success", text: outcome.text });
      dataChanged?.();
    } catch (error) {
      if (error instanceof OfflineError) {
        toast.show({ kind: "info", text: t("offlineSendNow") });
        return;
      }
      const text = errorText(error);
      setResult(oneLine(text));
      toast.show({ kind: "error", text });
      await reload();
    } finally {
      busyRef.current = false;
      setBusy(false);
    }
  }, [userId, toast, dataChanged, reload]);

  const sendNow = useCallback(async () => {
    if (standalone) return void toast.show({ kind: "info", text: t("standaloneWarning") });
    // Offline: no request, no error; the work is already saved on the phone.
    if (isOffline()) return void toast.show({ kind: "info", text: t("offlineSendNow") });
    await run(async (id, db) => {
    const { sync } = await syncAccount(id, db);
    return { text: t("syncResult", { sent: sync.sent, failed: sync.failed, remaining: sync.remaining }), failed: sync.failed > 0 };
    });
  }, [run, standalone, syncAccount, toast]);

  const refreshNow = useCallback(() => {
    if (standalone) {
      toast.show({ kind: "info", text: t("standaloneWarning") });
      return Promise.resolve();
    }
    return run(async (id, db) => {
      const fresh = await refreshReferenceData(id, db, { force: true });
      await refreshAuthorizedProjectDefinitions(id, db, fresh);
      await refreshCases(id, db);
      return { text: t("refreshed") };
    });
  }, [run, standalone, toast]);

  const publishTitle = useCallback((key: object, title: string | undefined) => setTitles((current) => {
    if (current.get(key) === title) return current;
    const next = new Map(current);
    if (title === undefined) next.delete(key);
    else next.set(key, title);
    return next;
  }), []);
  const screenTitle = Array.from(titles.values()).at(-1);

  const header = showNativeHeader(pathname) || isPreLoginRoute(pathname);
  // Without the phone header the mode bar is topmost and owns the status-bar inset (ModeBanner pads it).
  const modeBar = !header && resolveModeBanner({ pathname, userId, accounts, slot, standaloneAvailable, enrolled: Boolean(device) }) !== undefined;
  // NativeHeader draws nothing until the app state is ready, so the title stays on the page until then.
  const titleInBar = Boolean(ready) && showNativeBackTitle(pathname, account);
  const tabs = showNativeTabs({ pathname, userId, unlocked, keyboardOpen });
  const sync: SyncStatus = useMemo(() => ({ work, lastAt, busy, result, offline: Boolean(offline) }), [work, lastAt, busy, result, offline]);
  const value: Shell = useMemo(() => ({
    sheet,
    openSheet: setSheet,
    closeSheet: () => setSheet(null),
    userId,
    server,
    sync,
    sendNow,
    recount,
    refreshNow,
    header,
    tabs,
    modeBar,
    titleInBar,
    screenTitle,
    publishTitle,
  }), [sheet, userId, server, sync, sendNow, recount, refreshNow, header, tabs, modeBar, titleInBar, screenTitle, publishTitle]);
  return (
    <ShellContext.Provider value={value}>
      {children}
      <AccountSheet />
      <HelpSheet />
      <SyncSheet />
      {updateOffer ? (
        <ConfirmDialog
          title={t("updatePromptTitle")}
          message={t("updatePromptMessage", { version: updateOffer.version })}
          confirmLabel={t("updateDownload")}
          cancelLabel={t("updatePromptLater")}
          onConfirm={() => {
            void Linking.openURL(updateOffer.url).catch(() => undefined);
            setUpdateOffer(undefined);
          }}
          onCancel={() => setUpdateOffer(undefined)}
        />
      ) : null}
    </ShellContext.Provider>
  );
}
