import { useEffect, useRef, useState } from "react";
import { Text, View } from "react-native";

import { Button, errorText, useUiStyles } from "../ui";
import type { WorkspaceApi } from "./api";
import type { SmartvaStatus, WorkspaceIdentity } from "./contracts";
import type { SmartvaLifecycleState } from "./useSmartvaLifecycle";

const STATUS_LABELS: Record<SmartvaStatus, string> = {
  not_requested: "Not requested",
  queued: "Queued",
  running: "Running",
  done: "Done",
  failed: "Failed",
};

export type SmartvaStatusPanelProps = {
  api: WorkspaceApi;
  identity: WorkspaceIdentity;
  status?: SmartvaStatus;
  canRun?: boolean;
  resultVisible?: boolean;
  visible?: boolean;
  onChanged?: () => void | Promise<void>;
  /** Screen-owned lifecycle state; standalone callers retain the legacy manual behavior. */
  lifecycle?: SmartvaLifecycleState;
  /** Stands in for the SmartVA Analysis card while there is no result (digitva-k0fty). */
  placeholder?: boolean;
};

/** Status-only SmartVA controls; result details remain in the assessment steps. */
export function SmartvaStatusPanel({
  api,
  identity,
  status,
  canRun,
  resultVisible = false,
  visible = true,
  onChanged,
  lifecycle,
  placeholder = false,
}: SmartvaStatusPanelProps) {
  const styles = useUiStyles();
  const contextKey = `${identity.vaSid}:${identity.mode}`;
  const contextRef = useRef({ api, contextKey });
  const generationRef = useRef(0);
  const mountedRef = useRef(false);
  const foregroundRef = useRef(typeof document === "undefined" || document.visibilityState === "visible");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [message, setMessage] = useState("");
  const [localStatus, setLocalStatus] = useState<SmartvaStatus>();

  contextRef.current = { api, contextKey };

  useEffect(() => {
    mountedRef.current = true;
    const visibilityChanged = () => {
      foregroundRef.current = typeof document === "undefined" || document.visibilityState === "visible";
      if (foregroundRef.current) {
        setBusy(false);
        setError("");
      }
    };
    if (typeof document !== "undefined") document.addEventListener("visibilitychange", visibilityChanged);
    return () => {
      mountedRef.current = false;
      foregroundRef.current = false;
      if (typeof document !== "undefined") document.removeEventListener("visibilitychange", visibilityChanged);
    };
  }, []);

  useEffect(() => {
    generationRef.current += 1;
    setBusy(false);
    setError("");
    setMessage("");
    setLocalStatus(undefined);
  }, [api, contextKey, status, canRun, visible]);

  const currentStatus = lifecycle?.status ?? localStatus ?? status;
  const currentCanRun = lifecycle?.canRun ?? canRun;
  const currentBusy = lifecycle?.busy ?? busy;
  const currentError = lifecycle?.error || error;
  const currentMessage = lifecycle?.message || message;
  if (!visible || currentStatus === undefined || currentCanRun === undefined) return null;
  const action = identity.mode !== "view" && currentCanRun && currentStatus === "done"
    ? { label: "Regenerate", regenerate: true }
    : identity.mode !== "view" && currentCanRun && currentStatus === "failed"
      ? { label: "Run again", regenerate: false }
      : identity.mode !== "view" && currentCanRun && currentStatus === "not_requested"
        ? { label: "Run SmartVA", regenerate: false }
        : null;

  const run = () => {
    if (!action || currentBusy || !mountedRef.current || !foregroundRef.current) return;
    if (lifecycle) {
      void lifecycle.run(action.regenerate);
      return;
    }
    const generation = generationRef.current;
    const requestContext = contextRef.current;
    const isCurrent = () => mountedRef.current
      && foregroundRef.current
      && visible
      && generationRef.current === generation
      && contextRef.current.api === requestContext.api
      && contextRef.current.contextKey === requestContext.contextKey;
    setBusy(true);
    setError("");
    setMessage("");
    void requestContext.api.runSmartva(identity.vaSid, action.regenerate).then((reply) => {
      if (!isCurrent()) return;
      if (reply.va_sid !== identity.vaSid) {
        setError("SmartVA could not be queued.");
        return;
      }
      setLocalStatus(reply.status);
      setMessage("SmartVA has been queued. Reload this page in a minute to see the result.");
      void onChanged?.();
    }).catch((caught) => {
      if (isCurrent()) setError(errorText(caught));
    }).finally(() => {
      if (isCurrent()) setBusy(false);
    });
  };

  return (
    <View nativeID={placeholder ? "smartva-result-placeholder" : "smartva-status-panel"} style={styles.card}>
      <Text accessibilityRole="header" style={styles.headline}>{placeholder ? "SmartVA Analysis" : "SmartVA"}</Text>
      {placeholder ? <Text style={styles.muted}>No SmartVA result yet. It appears here when it is ready.</Text> : null}
      <Text nativeID="smartva-status-text" style={styles.text}>
        Status: <Text style={styles.headline}>{STATUS_LABELS[currentStatus]}</Text>
        {currentStatus === "done" ? <Text style={styles.muted}>{resultVisible ? " (result shown in the assessment steps)" : " (result not displayed in this assessment step)"}</Text> : null}
      </Text>
      {action ? <Button label={action.label} kind={currentStatus === "done" ? "secondary" : "primary"} onPress={run} disabled={currentBusy} loading={currentBusy} /> : null}
      {currentMessage ? <Text style={styles.muted}>{currentMessage}</Text> : null}
      {currentError ? <Text accessibilityRole="alert" style={styles.error}>{currentError}</Text> : null}
    </View>
  );
}
