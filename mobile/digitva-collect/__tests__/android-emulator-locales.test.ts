import { ENGLISH_UI_MESSAGE_TEMPLATES, WHO_VA_BUILT_IN_UI_TRANSLATIONS } from "@drguptavivek/who-2022-va";

const reviewCodes = ["kn", "ta", "ml", "or", "bn"];

function loadLocales(platform: string, isDevice: boolean, dev: boolean) {
  const global = globalThis as typeof globalThis & { __DEV__: boolean };
  const devFlag = jest.replaceProperty(global, "__DEV__", dev);
  jest.doMock("react-native", () => ({ Platform: { OS: platform } }));
  jest.doMock("expo-device", () => ({ isDevice }));
  jest.doMock("../src/api", () => ({ requestRaw: jest.fn() }));
  jest.doMock("../src/uiPackStore", () => ({ readStoredPack: jest.fn(), writeStoredPack: jest.fn() }));
  let i18n!: typeof import("../src/i18n");
  let uiPacks!: typeof import("../src/uiPacks");
  try {
    jest.isolateModules(() => {
      i18n = require("../src/i18n");
      uiPacks = require("../src/uiPacks");
    });
  } finally {
    devFlag.restore();
    jest.dontMock("react-native");
    jest.dontMock("expo-device");
    jest.dontMock("../src/api");
    jest.dontMock("../src/uiPackStore");
  }
  return { i18n, uiPacks };
}

it("uses the local draft app and form labels without a published list on a debug Android emulator", () => {
  const { i18n, uiPacks } = loadLocales("android", false, true);
  uiPacks.offerBundledUiLanguagesOnly();
  expect(i18n.uiLanguages().map(({ code }) => code)).toEqual(["en", "hi", ...reviewCodes]);

  const forms = uiPacks.formUiTranslations(WHO_VA_BUILT_IN_UI_TRANSLATIONS, ENGLISH_UI_MESSAGE_TEMPLATES);
  for (const code of reviewCodes) {
    expect(i18n.setUiLocale(`${code}-IN`)).toBe(code);
    expect(i18n.uiLanguage()).toMatchObject({ reviewed: 0, bundled: true });
    expect(i18n.t("signIn")).not.toBe("Sign in");
    expect(forms[code]?.saveDraft).toBeTruthy();
  }
  expect(i18n.questionnaireLocales([{ code: "en" }])).toEqual([{ code: "en" }]);
});

it.each([
  ["android", true, true],
  ["android", false, false],
  ["ios", false, true],
  ["web", false, true],
])("keeps the draft labels out on %s (physical=%s, debug=%s)", (platform, device, dev) => {
  const { i18n, uiPacks } = loadLocales(platform, device, dev);
  expect(i18n.uiLanguages().map(({ code }) => code)).toEqual(["en", "hi"]);
  expect(i18n.setUiLocale("kn")).toBe("en");
  expect(uiPacks.formUiTranslations(WHO_VA_BUILT_IN_UI_TRANSLATIONS, ENGLISH_UI_MESSAGE_TEMPLATES).kn).toBeUndefined();
});
