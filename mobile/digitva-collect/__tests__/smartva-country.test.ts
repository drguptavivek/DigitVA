import { SMARTVA_COUNTRIES, smartvaCountryCode } from "../src/smartvaCountries";
import { standaloneSmartVaSnapshot, standaloneSmartVaSnapshotFromAnswers } from "../src/smartva/options";
import type { OfflineProfile } from "../src/offlineProfile";

jest.mock("expo-crypto", () => ({ CryptoDigestAlgorithm: { SHA256: "SHA-256" }, digestStringAsync: async () => "digest" }));

/** An older Standalone profile holds free text; SmartVA wants the ISO3 code (digitva-6sty follow-up). */
const profile = (country: string) => ({ country, hiv_mortality: "low", malaria_mortality: "high" }) as unknown as OfflineProfile;

test("names and codes map to the SmartVA code, any case; unknown values stay as typed", () => {
  expect(smartvaCountryCode("India")).toBe("IND");
  expect(smartvaCountryCode("  india ")).toBe("IND");
  expect(smartvaCountryCode("ind")).toBe("IND");
  expect(smartvaCountryCode("Democratic Republic of the Congo")).toBe("COD");
  expect(smartvaCountryCode("Narnia")).toBe("Narnia");
  expect(smartvaCountryCode("")).toBe("");
  expect(SMARTVA_COUNTRIES).toContain("IND");
});

test("an old profile's free-text country reaches SmartVA as its code", async () => {
  expect((await standaloneSmartVaSnapshot(profile("India"), "WHO_2022_VA", "v1"))?.options.country).toBe("IND");
  expect((await standaloneSmartVaSnapshotFromAnswers(profile("India"), { Id10002: "low", Id10003: "high" }, "WHO_2022_VA", "v1"))?.options.country).toBe("IND");
  expect((await standaloneSmartVaSnapshot(profile("Narnia"), "WHO_2022_VA", "v1"))?.options.country).toBe("Narnia");
});
