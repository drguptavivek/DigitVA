/**
 * The stored "Detailed logging" switch (src/debugLog.ts): a device-level SecureStore value holding the time it was
 * turned on. Not per interviewer, never sent anywhere.
 */
import * as SecureStore from "expo-secure-store";

import { debugLoggingSince, setDebugLoggingSince } from "./debugLog";

const SINCE_KEY = "debug_logging_since";
const OPTIONS: SecureStore.SecureStoreOptions = { keychainAccessible: SecureStore.WHEN_UNLOCKED_THIS_DEVICE_ONLY };

/** Read the stored switch at start-up; a missing, corrupt, unreadable or expired value is off (and is removed). */
export async function loadDebugLogging(now = Date.now()): Promise<number | undefined> {
  let raw: string | null = null;
  try {
    raw = await SecureStore.getItemAsync(SINCE_KEY, OPTIONS);
  } catch {
    // Unreadable: off.
  }
  const value = raw ? Number(raw) : NaN;
  setDebugLoggingSince(Number.isFinite(value) ? value : undefined);
  const since = debugLoggingSince(now);
  if (since === undefined) {
    setDebugLoggingSince(undefined);
    if (raw) await SecureStore.deleteItemAsync(SINCE_KEY, OPTIONS).catch(() => undefined);
  }
  return since;
}

/** Turn detailed logging on (from `now`) or off. Rejects when the phone could not store the choice. */
export async function setDebugLogging(on: boolean, now = Date.now()): Promise<number | undefined> {
  if (!on) {
    setDebugLoggingSince(undefined);
    await SecureStore.deleteItemAsync(SINCE_KEY, OPTIONS);
    return undefined;
  }
  await SecureStore.setItemAsync(SINCE_KEY, String(now), OPTIONS);
  setDebugLoggingSince(now);
  return now;
}
