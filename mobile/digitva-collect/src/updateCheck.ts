/**
 * Checks the selected package's hosted APK first and matching GitHub release second. It only reports; the app never
 * installs anything. Failures are silent: "unknown" is shown as "Couldn't check" in Settings and nowhere else.
 */
import { requireOptionalNativeModule } from "expo";
import { Platform } from "react-native";

import { APP_VERSION } from "./appVersion";
import { assertOnline } from "./network";
import { getUiPreference, setUiPreference } from "./preferences";
import { isPlusVariant } from "./appVariant";

export type UpdateResult = { status: "available"; version: string; url: string } | { status: "current" } | { status: "unknown" };
export type CompatibilityResult = { status: "compatible" | "mismatch"; buildRevision: string | null } | { status: "unknown" };

export const GITHUB_RELEASES_URL = "https://api.github.com/repos/drguptavivek/DigitVA/releases?per_page=10";
const TIMEOUT_MS = 8_000;

/** Base server code; Plus release counters affect ordering only when equal versions are compared. */
export function versionCode(version: string): number | null {
  const match = /^(\d+)\.(\d+)\.(\d+)(?:-plus(?:\.\d+)?)?$/.exec(version);
  return match ? Number(match[1]) * 10_000 + Number(match[2]) * 100 + Number(match[3]) : null;
}

async function getJson(url: string): Promise<unknown> {
  assertOnline();
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), TIMEOUT_MS);
  try {
    const response = await fetch(url, { headers: { Accept: "application/json" }, signal: controller.signal });
    if (!response.ok) throw new Error(String(response.status));
    return await response.json();
  } finally {
    clearTimeout(timer);
  }
}

interface Release { version: string; url: string }

export async function checkServerCompatibility(server: string): Promise<CompatibilityResult> {
  try {
    const body = await getJson(`${server.replace(/\/+$/, "")}/api/v1/app/version`) as { api_compatibility?: unknown; build_revision?: unknown };
    if (!Number.isSafeInteger(body.api_compatibility) || (body.api_compatibility as number) < 1 ||
      !(body.build_revision === null || (typeof body.build_revision === "string" && /^[a-f0-9]{40}$/.test(body.build_revision)))) return { status: "unknown" };
    return { status: body.api_compatibility === 1 ? "compatible" : "mismatch", buildRevision: body.build_revision as string | null };
  } catch {
    return { status: "unknown" };
  }
}

async function fromServer(server: string): Promise<Release> {
  const variant = isPlusVariant() ? "plus" : "normal";
  const body = (await getJson(`${server.replace(/\/+$/, "")}/api/v1/app/android/latest${variant === "plus" ? "?variant=plus" : ""}`)) as { version?: unknown; version_code?: unknown; url?: unknown; variant?: unknown };
  if (typeof body.version !== "string" || typeof body.url !== "string" || typeof body.version_code !== "number") throw new Error("bad_reply");
  if ((variant === "plus" && body.variant !== "plus") || (body.variant !== undefined && body.variant !== variant)) throw new Error("wrong_variant");
  return { version: body.version, url: body.url };
}

/** True only when the phone reports no 64-bit ABI; a build without the check, or web, reads as 64-bit. */
function is32BitOnly(): boolean {
  try {
    return requireOptionalNativeModule<{ supports64Bit?: () => boolean }>("DigitvaDeviceInfo")?.supports64Bit?.() === false;
  } catch {
    return false;
  }
}

/** Newest matching Collect or Collect Plus release with its APK for `abi` (Plus ships arm64 only). */
async function fromGitHub(abi: string): Promise<Release> {
  const releases = (await getJson(GITHUB_RELEASES_URL)) as Array<{ tag_name?: string; draft?: boolean; prerelease?: boolean; assets?: Array<{ name?: string; browser_download_url?: string }> }>;
  const plus = isPlusVariant();
  let best: (Release & { code: number }) | undefined;
  for (const release of releases) {
    const version = plus
      ? /^collect-plus-v(\d+\.\d+\.\d+-plus\.\d+)$/.exec(release.tag_name ?? "")?.[1]
      : /^android-v(\d+\.\d+\.\d+)$/.exec(release.tag_name ?? "")?.[1];
    if (!version || release.draft || (!plus && release.prerelease)) continue;
    const code = versionCode(version)! * 100 + Number(/-plus\.(\d+)$/.exec(version)?.[1] ?? 0);
    const assetName = plus ? new RegExp(`plus.*${abi}.*\\.apk$`, "i") : new RegExp(`^(?!.*plus).*${abi}.*\\.apk$`, "i");
    const asset = release.assets?.find((item) => assetName.test(item.name ?? ""));
    if (asset?.browser_download_url && (!best || code > best.code)) best = { version, url: asset.browser_download_url, code };
  }
  if (!best) throw new Error("no_release");
  return best;
}

/** Whether a newer APK is released. `server` is the enrolled server's origin; undefined skips straight to GitHub. */
export async function checkForUpdate(server?: string): Promise<UpdateResult> {
  // iOS has no APK to offer; updates come from the App Store / TestFlight.
  if (Platform.OS === "ios") return { status: "unknown" };
  // The server hosts only the arm64 APK, so a 32-bit-only phone goes straight to its GitHub armeabi-v7a asset.
  const abi = is32BitOnly() ? "armeabi-v7a" : "arm64";
  let latest: Release | undefined;
  if (server && abi === "arm64") latest = await fromServer(server).catch(() => undefined);
  if (!latest) latest = await fromGitHub(abi).catch(() => undefined);
  // Only an https link is ever handed to Linking (no intent:, javascript: or plain http from a bad reply).
  let downloadUrl: URL;
  try {
    downloadUrl = new URL(latest?.url ?? "");
  } catch {
    return { status: "unknown" };
  }
  if (!latest || downloadUrl.protocol !== "https:" || !downloadUrl.hostname) return { status: "unknown" };
  const hosted = versionCode(latest.version);
  const installed = versionCode(APP_VERSION);
  if (hosted === null || installed === null) return { status: "unknown" };
  return hosted > installed ? { status: "available", version: latest.version, url: latest.url } : { status: "current" };
}

/** The unlock prompt shows at most this many times per calendar day (device local time), across accounts. */
export const UNLOCK_PROMPTS_PER_DAY = 4;

/** A network check runs at most once in this window; unlocks in between reuse its answer. */
export const UNLOCK_CHECK_INTERVAL_MS = 6 * 60 * 60 * 1000;

interface UnlockPromptState {
  day: string;
  shown: number;
  result?: { status: "available"; version: string; url: string } | { status: "current" };
  /** When the last answered check ran (ms since epoch). */
  checkedAt?: number;
}

function localDay(now: Date): string {
  return `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, "0")}-${String(now.getDate()).padStart(2, "0")}`;
}

async function readPromptState(day: string, now: Date): Promise<UnlockPromptState> {
  try {
    const stored = JSON.parse((await getUiPreference("update_prompt")) ?? "null") as UnlockPromptState | null;
    if (stored && Number.isInteger(stored.shown)) {
      if (stored.day === day) return stored;
      // A new day resets the count; an answer still inside the check window carries over.
      const age = stored.checkedAt === undefined ? Infinity : now.getTime() - stored.checkedAt;
      if (age >= 0 && age < UNLOCK_CHECK_INTERVAL_MS) return { day, shown: 0, result: stored.result, checkedAt: stored.checkedAt };
    }
  } catch {
    // An unreadable record is a new day.
  }
  return { day, shown: 0 };
}

/**
 * Called after each successful unlock: the release to offer, or undefined. At most UNLOCK_PROMPTS_PER_DAY offers a
 * day; once they are used no check runs. A network check runs only when none answered in the last
 * UNLOCK_CHECK_INTERVAL_MS (across midnight too); otherwise, or when it gets no answer, the last answer is used.
 * A cached release is compared with the installed version again, so an update installed today is not offered.
 */
export async function updateToPromptAfterUnlock(server: string | undefined, now = new Date()): Promise<{ version: string; url: string } | undefined> {
  if (Platform.OS === "ios") return undefined;
  const state = await readPromptState(localDay(now), now);
  if (state.shown >= UNLOCK_PROMPTS_PER_DAY) return undefined;
  const age = state.checkedAt === undefined ? Infinity : now.getTime() - state.checkedAt;
  if (!(age >= 0 && age < UNLOCK_CHECK_INTERVAL_MS)) {
    const checked = await checkForUpdate(server);
    if (checked.status !== "unknown") {
      state.result = checked;
      state.checkedAt = now.getTime();
    }
  }
  const offer = state.result?.status === "available" ? state.result : undefined;
  const newer = offer && (versionCode(offer.version) ?? 0) > (versionCode(APP_VERSION) ?? Infinity);
  if (newer) state.shown += 1;
  await setUiPreference("update_prompt", JSON.stringify(state));
  return offer && newer ? { version: offer.version, url: offer.url } : undefined;
}
