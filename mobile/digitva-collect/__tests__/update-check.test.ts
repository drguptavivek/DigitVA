/** Update check (digitva-2vrs): server first, GitHub fallback, offered after unlock at most 4 times a day, silent when nothing is reachable. */
const mockPrefs: Record<string, string> = {};
jest.mock("../src/preferences", () => ({
  getUiPreference: async (key: string) => mockPrefs[key] ?? null,
  setUiPreference: async (key: string, value: string) => { mockPrefs[key] = value; },
}));
jest.mock("../src/appVersion", () => ({ APP_VERSION: "0.3.2" }));
let mockPlusVariant = false;
jest.mock("../src/appVariant", () => ({ isPlusVariant: () => mockPlusVariant }));
let mockSupports64Bit: boolean | undefined;
jest.mock("expo", () => ({
  ...jest.requireActual("expo"),
  requireOptionalNativeModule: (name: string) =>
    name === "DigitvaDeviceInfo" && mockSupports64Bit !== undefined ? { supports64Bit: () => mockSupports64Bit } : null,
}));

import { Platform } from "react-native";
import { checkForUpdate, checkServerCompatibility, GITHUB_RELEASES_URL, updateToPromptAfterUnlock, versionCode } from "../src/updateCheck";

const SERVER = "https://va.example.org/";
const SERVER_URL = "https://va.example.org/api/v1/app/android/latest";
const SERVER_PLUS_URL = `${SERVER_URL}?variant=plus`;
const COMPAT_URL = "https://va.example.org/api/v1/app/version";
const ok = (body: unknown) => ({ ok: true, status: 200, json: async () => body });
const fail = { ok: false, status: 404, json: async () => ({}) };
const serverReply = (version: string) => ok({ version, version_code: versionCode(version), url: "https://va.example.org/download/android" });
const release = (tag: string, extra: Record<string, unknown> = {}) => ({
  tag_name: tag, ...extra,
  assets: [
    { name: "digitva-collect-1-armeabi-v7a.apk", browser_download_url: `https://gh/${tag}/v7a.apk` },
    { name: "digitva-collect-1-arm64-v8a.apk", browser_download_url: `https://gh/${tag}/arm64.apk` },
  ],
});
let routes: Record<string, unknown>;
const fetchMock = jest.fn(async (url: string) => {
  const reply = routes[url];
  if (reply instanceof Error) throw reply;
  return reply ?? fail;
});

beforeEach(() => {
  Platform.OS = "android";
  mockPlusVariant = false;
  mockSupports64Bit = undefined;
  for (const key of Object.keys(mockPrefs)) delete mockPrefs[key];
  routes = {};
  fetchMock.mockClear();
  (globalThis as { fetch: unknown }).fetch = fetchMock;
});

test("version code is the server's base code", () => {
  expect([versionCode("0.3.2"), versionCode("1.12.30"), versionCode("0.3.2-plus"), versionCode("0.3"), versionCode("x")]).toEqual([302, 11230, 302, null, null]);
});

test("a newer server release is reported with the server's download url", async () => {
  routes[SERVER_URL] = serverReply("0.3.10");
  expect(await checkForUpdate(SERVER)).toEqual({ status: "available", version: "0.3.10", url: "https://va.example.org/download/android" });
  expect(fetchMock).toHaveBeenCalledTimes(1);
});

test("the same or an older release is not an update", async () => {
  routes[SERVER_URL] = serverReply("0.3.2");
  expect(await checkForUpdate(SERVER)).toEqual({ status: "current" });
  routes[SERVER_URL] = serverReply("0.2.9");
  expect(await checkForUpdate(SERVER)).toEqual({ status: "current" });
});

test("an unreachable server falls back to the newest android-v* GitHub release (arm64, no drafts)", async () => {
  routes[SERVER_URL] = new Error("network");
  routes[GITHUB_RELEASES_URL] = ok([
    release("v9.9.9"),
    release("android-v0.4.0", { draft: true }),
    release("android-v0.3.5"),
    release("android-v0.3.9"),
    release("android-v0.3.7"),
  ]);
  expect(await checkForUpdate(SERVER)).toEqual({ status: "available", version: "0.3.9", url: "https://gh/android-v0.3.9/arm64.apk" });
});

test("a server with no release (404) also falls back to GitHub", async () => {
  routes[GITHUB_RELEASES_URL] = ok([release("android-v0.3.2")]);
  expect(await checkForUpdate(SERVER)).toEqual({ status: "current" });
  expect(fetchMock).toHaveBeenCalledTimes(2);
});

test("both unreachable is unknown, not an error", async () => {
  routes[SERVER_URL] = new Error("offline");
  routes[GITHUB_RELEASES_URL] = new Error("offline");
  await expect(checkForUpdate(SERVER)).resolves.toEqual({ status: "unknown" });
  routes[GITHUB_RELEASES_URL] = { ok: false, status: 403, json: async () => ({}) };
  await expect(checkForUpdate(SERVER)).resolves.toEqual({ status: "unknown" });
});

describe("unlock prompt (owner 2026-12-15): at most 4 offers a local day", () => {
  const at = (day: number, hour: number) => new Date(2026, 11, day, hour, 0, 0);

  test("offers a newer release on each unlock until 4 were shown, then stops checking", async () => {
    routes[SERVER_URL] = serverReply("0.3.4");
    for (let i = 0; i < 4; i += 1) {
      expect(await updateToPromptAfterUnlock(SERVER, at(15, 9 + i))).toEqual({ version: "0.3.4", url: "https://va.example.org/download/android" });
    }
    // The known pending update is offered again without a new network check inside 6 hours.
    expect(fetchMock).toHaveBeenCalledTimes(1);
    fetchMock.mockClear();
    expect(await updateToPromptAfterUnlock(SERVER, at(15, 20))).toBeUndefined();
    expect(fetchMock).not.toHaveBeenCalled();
  });

  test("the count starts again at local midnight", async () => {
    routes[SERVER_URL] = serverReply("0.3.4");
    for (let i = 0; i < 4; i += 1) await updateToPromptAfterUnlock(SERVER, at(15, 10));
    expect(await updateToPromptAfterUnlock(SERVER, at(15, 23))).toBeUndefined();
    expect(await updateToPromptAfterUnlock(SERVER, new Date(2026, 11, 16, 0, 0, 1))).toEqual(expect.objectContaining({ version: "0.3.4" }));
  });

  test("at most one network check in 6 hours; nothing to offer counts no prompt", async () => {
    routes[SERVER_URL] = serverReply("0.3.2");
    for (let i = 0; i < 6; i += 1) expect(await updateToPromptAfterUnlock(SERVER, at(15, 10))).toBeUndefined();
    expect(fetchMock).toHaveBeenCalledTimes(1);
    routes[SERVER_URL] = serverReply("0.3.4");
    // Still inside the window: the last answer ("current") stands, no fetch.
    expect(await updateToPromptAfterUnlock(SERVER, new Date(2026, 11, 15, 15, 59, 0))).toBeUndefined();
    expect(fetchMock).toHaveBeenCalledTimes(1);
    expect(await updateToPromptAfterUnlock(SERVER, at(15, 16))).toEqual(expect.objectContaining({ version: "0.3.4" }));
    expect(fetchMock).toHaveBeenCalledTimes(2);
  });

  test("the 6-hour window spans local midnight; the count still resets", async () => {
    routes[SERVER_URL] = serverReply("0.3.4");
    for (let i = 0; i < 4; i += 1) await updateToPromptAfterUnlock(SERVER, at(15, 23));
    expect(fetchMock).toHaveBeenCalledTimes(1);
    expect(await updateToPromptAfterUnlock(SERVER, new Date(2026, 11, 16, 0, 30, 0))).toEqual(expect.objectContaining({ version: "0.3.4" }));
    expect(fetchMock).toHaveBeenCalledTimes(1);
  });

  test("an unanswered check does not start the 6-hour window", async () => {
    routes[SERVER_URL] = new Error("offline");
    routes[GITHUB_RELEASES_URL] = new Error("offline");
    expect(await updateToPromptAfterUnlock(SERVER, at(15, 10))).toBeUndefined();
    routes[SERVER_URL] = serverReply("0.3.4");
    expect(await updateToPromptAfterUnlock(SERVER, at(15, 11))).toEqual(expect.objectContaining({ version: "0.3.4" }));
  });

  test("an offline unlock uses the day's last answer, and nothing without one", async () => {
    routes[SERVER_URL] = new Error("offline");
    routes[GITHUB_RELEASES_URL] = new Error("offline");
    expect(await updateToPromptAfterUnlock(SERVER, at(15, 8))).toBeUndefined();
    routes[SERVER_URL] = serverReply("0.3.4");
    expect(await updateToPromptAfterUnlock(SERVER, at(15, 9))).toEqual(expect.objectContaining({ version: "0.3.4" }));
    routes[SERVER_URL] = new Error("offline");
    expect(await updateToPromptAfterUnlock(SERVER, at(15, 10))).toEqual({ version: "0.3.4", url: "https://va.example.org/download/android" });
    // Yesterday's answer is not used the next day.
    expect(await updateToPromptAfterUnlock(SERVER, at(16, 9))).toBeUndefined();
  });

  test("a cached release no newer than the installed app is not offered", async () => {
    mockPrefs.update_prompt = JSON.stringify({ day: "2026-12-15", shown: 1, result: { status: "available", version: "0.3.2", url: "https://va.example.org/x" } });
    routes[SERVER_URL] = new Error("offline");
    routes[GITHUB_RELEASES_URL] = new Error("offline");
    expect(await updateToPromptAfterUnlock(SERVER, at(15, 12))).toBeUndefined();
  });
});

test("a non-https download link is never offered", async () => {
  routes[SERVER_URL] = ok({ version: "0.4.0", version_code: 400, url: "intent://evil#Intent;end" });
  expect(await checkForUpdate(SERVER)).toEqual({ status: "unknown" });
});

test("Plus asks only for Plus metadata and reports a newer Plus build", async () => {
  mockPlusVariant = true;
  routes[SERVER_PLUS_URL] = ok({ version: "0.3.3", version_code: 303, variant: "plus", url: "https://va.example.org/download/android/plus" });
  expect(await checkForUpdate(SERVER)).toEqual({ status: "available", version: "0.3.3", url: "https://va.example.org/download/android/plus" });
  expect(fetchMock).toHaveBeenCalledWith(SERVER_PLUS_URL, expect.anything());
  expect(fetchMock).toHaveBeenCalledTimes(1);
});

test("GitHub fallback filters releases and assets by installed variant", async () => {
  routes[GITHUB_RELEASES_URL] = ok([
    { ...release("android-v0.3.2"), assets: [
      { name: "digitva-collect-0.3.2-arm64-v8a.apk", browser_download_url: "https://gh/normal.apk" },
      { name: "digitva-collect-plus-0.3.2-arm64-v8a.apk", browser_download_url: "https://gh/wrong.apk" },
    ] },
    { ...release("collect-plus-v0.3.2-plus.3", { prerelease: true }), assets: [{ name: "digitva-collect-plus-arm64.apk", browser_download_url: "https://gh/plus.apk" }] },
  ]);
  routes[SERVER_URL] = new Error("offline");
  expect(await checkForUpdate(SERVER)).toEqual({ status: "current" });
  mockPlusVariant = true;
  expect(await checkForUpdate(SERVER)).toEqual({ status: "current" });
});

test("Plus rejects legacy normal metadata when the server ignores its variant query and falls back to Plus GitHub", async () => {
  mockPlusVariant = true;
  routes[SERVER_PLUS_URL] = serverReply("0.9.0");
  routes[GITHUB_RELEASES_URL] = ok([
    { ...release("android-v0.9.0"), assets: [{ name: "digitva-collect-0.9.0-arm64-v8a.apk", browser_download_url: "https://gh/normal.apk" }] },
    { ...release("collect-plus-v0.3.3-plus.1", { prerelease: true }), assets: [{ name: "digitva-collect-plus-0.3.3-arm64-v8a.apk", browser_download_url: "https://gh/plus.apk" }] },
  ]);
  expect(await checkForUpdate(SERVER)).toEqual({ status: "available", version: "0.3.3-plus.1", url: "https://gh/plus.apk" });
  expect(fetchMock.mock.calls.map(([url]) => url)).toEqual([SERVER_PLUS_URL, GITHUB_RELEASES_URL]);
});

test("server compatibility validates contract and SHA but does not compare the SHA", async () => {
  routes[COMPAT_URL] = ok({ api_compatibility: 1, build_revision: "b".repeat(40) });
  expect(await checkServerCompatibility(SERVER)).toEqual({ status: "compatible", buildRevision: "b".repeat(40) });
  routes[COMPAT_URL] = ok({ api_compatibility: 2, build_revision: null });
  expect(await checkServerCompatibility(SERVER)).toEqual({ status: "mismatch", buildRevision: null });
  routes[COMPAT_URL] = ok({ api_compatibility: 1, build_revision: "short" });
  expect(await checkServerCompatibility(SERVER)).toEqual({ status: "unknown" });
  routes[COMPAT_URL] = fail;
  expect(await checkServerCompatibility(SERVER)).toEqual({ status: "unknown" });
  routes[COMPAT_URL] = new Error("offline");
  expect(await checkServerCompatibility(SERVER)).toEqual({ status: "unknown" });
});

test("iOS never fetches an APK update and reports nothing", async () => {
  routes[SERVER_URL] = serverReply("0.3.10");
  expect((await checkForUpdate(SERVER)).status).toBe("available"); // the subject: Android does offer it
  fetchMock.mockClear();
  Platform.OS = "ios";
  expect(await checkForUpdate(SERVER)).toEqual({ status: "unknown" });
  expect(await updateToPromptAfterUnlock(SERVER)).toBeUndefined();
  expect(fetchMock).not.toHaveBeenCalled();
  expect(mockPrefs.update_prompt).toBeUndefined();
});

test("a 32-bit-only phone skips the server's arm64 APK and is offered the GitHub armeabi-v7a asset", async () => {
  mockSupports64Bit = false;
  routes[SERVER_URL] = serverReply("0.3.10");
  routes[GITHUB_RELEASES_URL] = ok([release("android-v0.3.9")]);
  expect(await checkForUpdate(SERVER)).toEqual({ status: "available", version: "0.3.9", url: "https://gh/android-v0.3.9/v7a.apk" });
  expect(fetchMock).not.toHaveBeenCalledWith(SERVER_URL, expect.anything());
});

test("a 64-bit phone still takes the server's APK", async () => {
  mockSupports64Bit = true;
  routes[SERVER_URL] = serverReply("0.3.10");
  expect(await checkForUpdate(SERVER)).toEqual({ status: "available", version: "0.3.10", url: "https://va.example.org/download/android" });
});

test("Collect Plus on a 32-bit-only phone has no APK to offer", async () => {
  mockSupports64Bit = false;
  mockPlusVariant = true;
  routes[GITHUB_RELEASES_URL] = ok([{ ...release("collect-plus-v0.3.3-plus.1"), assets: [{ name: "digitva-collect-plus-0.3.3-arm64-v8a.apk", browser_download_url: "https://gh/plus.apk" }] }]);
  expect(await checkForUpdate(SERVER)).toEqual({ status: "unknown" });
});
