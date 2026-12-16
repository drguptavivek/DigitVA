/**
 * The phone case counter (docs/policy/case-numbers.md, "Offline Collect and Collect Plus"): one per enrolment (device
 * record), across every account and project on the phone. A new case started on the phone takes the next value once
 * and keeps it on its row; the server builds the alias `<device code>-<counter>` from it at sync.
 *
 * Kept in SecureStore (the phone's encrypted key store), not an interviewer's SQLCipher store: those are per account,
 * and two accounts on one enrolment must never issue the same counter. Keyed by the enrolment's device id, so a new
 * enrolment (reinstall, cleared data, re-enrolment) starts again at 1 under its new code. The increment is written
 * before the value is handed out: a crash leaves a gap, never a reuse.
 */
import * as SecureStore from "expo-secure-store";

import { loadDevice } from "./auth";

const OPTIONS: SecureStore.SecureStoreOptions = { keychainAccessible: SecureStore.WHEN_UNLOCKED_THIS_DEVICE_ONLY };
const counterKey = (deviceId: string) => `phone_case_seq.${deviceId.replace(/[^A-Za-z0-9._-]/g, "_")}`;

let queue: Promise<unknown> = Promise.resolve();

/**
 * The next counter of the chosen slot's enrolment, or null on a phone with no enrolment (a standalone sandbox) or when
 * the key store fails: a case is never held back for its alias.
 */
export function allocatePhoneCaseSeq(): Promise<number | null> {
  const next = queue.then(async () => {
    const device = await loadDevice();
    if (!device?.device_id) return null;
    const key = counterKey(device.device_id);
    const last = Number(await SecureStore.getItemAsync(key, OPTIONS)) || 0;
    const value = Math.max(0, Math.floor(last)) + 1;
    await SecureStore.setItemAsync(key, String(value), OPTIONS);
    return value;
  });
  queue = next.catch(() => undefined);
  return next.catch(() => null);
}

