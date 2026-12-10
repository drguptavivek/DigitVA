/**
 * The phone's offline category rendering equals the server's (docs/policy/doris-cod-workflow.md, "Offline coding
 * workspace"): every case of the golden file (scripts/export_offline_va_display_golden.py, the server's real render
 * functions over fixed synthetic answers) replayed through src/workspace/localCategories.ts after the phone's own
 * strip of irrelevant answers, and the bundled display pack is the one the golden was rendered with.
 */
import { createHash } from "node:crypto";

import { createWhoVa2022Instrument, whoVa2022Instrument } from "@drguptavivek/who-2022-va";

import pack from "../assets/va-display-WHO_2022_VA.json";
import golden from "./fixtures/va-display-golden.json";
import { serverKeptAnswers, serverStripInstrument } from "../src/coding/irrelevantAnswers";
import { createDisplayPackIndex, localCaseHeader, localCaseView, type DisplayPackIndex } from "../src/workspace/localCategories";
import { parseCategory } from "../src/workspace/contracts";

jest.mock("expo-crypto", () => ({
  CryptoDigestAlgorithm: { SHA256: "SHA-256" },
  digestStringAsync: async (_algorithm: string, value: string) => require("node:crypto").createHash("sha256").update(value, "utf8").digest("hex"),
}));

const sha256 = (value: string) => createHash("sha256").update(value, "utf8").digest("hex");
// The golden's NOW (2026-10-31 12:00 Asia/Kolkata), what today() reads.
const NOW = new Date("2026-10-31T12:00:00+05:30");

type GoldenCase = (typeof golden.cases)[number];

let index: DisplayPackIndex;
beforeAll(async () => { index = await createDisplayPackIndex(pack); });

describe("the display pack", () => {
  it("is the pack the golden renders were built with, and its hash checks", () => {
    expect(golden.pack_sha256).toBe(pack.content_sha256);
    expect(index.contentSha256).toBe(pack.content_sha256);
  });

  it("refuses a pack whose content, hash or schema does not match", async () => {
    const changed = { ...pack, flip_labels: [...pack.flip_labels, "Added"] };
    await expect(createDisplayPackIndex(changed)).rejects.toThrow("va_display_pack_invalid");
    await expect(createDisplayPackIndex({ ...pack, content_sha256: sha256("other") })).rejects.toThrow("va_display_pack_invalid");
    await expect(createDisplayPackIndex({ ...pack, schema: 2 })).rejects.toThrow("va_display_pack_invalid");
    await expect(createDisplayPackIndex({ ...pack, categories: {} })).rejects.toThrow("va_display_pack_invalid");
    await expect(createDisplayPackIndex(null)).rejects.toThrow("va_display_pack_invalid");
    // db_revision is outside the hash.
    await expect(createDisplayPackIndex({ ...pack, db_revision: "another" })).resolves.toBeDefined();
  });
});

describe.each(golden.cases.map((item) => [item.name, item] as [string, GoldenCase]))("golden case %s", (_name, item) => {
  const view = () => localCaseView(index, serverKeptAnswers({ data: item.data }, NOW));

  it("has the server's nav, counts, default category and summary", () => {
    expect(golden.cases.length).toBeGreaterThan(0);
    const local = view();
    expect(local.categories).toEqual(item.categories);
    expect(local.defaultCategory).toBe(item.default_category);
    expect(local.summaryItems).toEqual(item.summary_items);
  });

  it("has the server's visible categories", () => {
    expect(view().visibleCategoryCodes).toEqual(item.visible_category_codes);
  });

  it("serves the server's payload for every nav category, and it passes the client contract", () => {
    const local = view();
    expect(item.category_payloads.map((payload) => payload.code)).toEqual(item.categories.map((category) => category.code));
    for (const expected of item.category_payloads) {
      const payload = local.category(expected.code);
      expect(payload).toEqual(expected);
      expect(parseCategory(JSON.parse(JSON.stringify(payload)), "coding")).toEqual(payload);
    }
  });
});

describe("the answers offline coding renders (the route's serverKeptAnswers)", () => {
  it("strips with every DigitVA layer, whatever the project enables, as the server does", () => {
    // A served form version: the recorded composed definition, which is the package's all-layers instrument.
    const served = serverStripInstrument("2022-0123456789");
    expect(served.questions.length).toBeGreaterThan(0);
    expect(served).toEqual(whoVa2022Instrument);
    // Any other version: the server instrument, the same layers with WHO's own rules.
    const unserved = serverStripInstrument("2022");
    expect(unserved.questions.map((q) => q.name)).toEqual(whoVa2022Instrument.questions.map((q) => q.name));
    expect(serverStripInstrument(undefined)).toBe(unserved);
  });

  it("strips a draft's answers to a fixed point (md_available -> md_count -> md_im1)", () => {
    const data = { Id10013: "yes", md_available: "no", md_count: "2", md_im1: "who-va-attachment:1" };
    const kept = serverKeptAnswers({ instrumentVersion: "2022-0123456789", data }, NOW);
    expect(kept).toEqual({ Id10013: "yes", md_available: "no" });
  });

  // A birth date entered, then "date of birth known" changed to "no": the draft's calculations still read it.
  const adult = { Id10013: "yes", Id10019: "male", Id10022: "yes", Id10023_b: "2024-06-12", age_group: "adult", age_adult: 50 };
  const staleNeonate = { ageInDays: 2, isNeonatal: "1", isAdult: "0" };

  it("recalculates over the kept answers, so a hidden answer's calculations do not reach the coder", () => {
    const data = { ...adult, Id10020: "no", Id10021: "2024-06-10", ...staleNeonate };
    const kept = serverKeptAnswers({ instrumentVersion: "2022-0123456789", data }, NOW);
    expect(data.isNeonatal).toBe("1");
    expect(kept).not.toHaveProperty("Id10021");
    expect(kept).toMatchObject({ isNeonatal: "0", isAdult: "1", ageInDays: null, age_adult: 50 });
  });

  it("keeps the birth date and its calculations once its question shows again", () => {
    const data = { ...adult, Id10020: "yes", Id10023_a: "2024-06-12", Id10021: "2024-06-10", ...staleNeonate };
    const kept = serverKeptAnswers({ instrumentVersion: "2022-0123456789", data }, NOW);
    expect(kept).toMatchObject({ Id10021: "2024-06-10", ageInDays: 2, isNeonatal: "1", isAdult: "0" });
  });

  // digitva-68b7u: Id10077 "yes" -> "less" -> "no" leaves Id10077_a "less"; judged on it in one pass, Id10296
  // ("not less") and what reads it would be lost. Only what is hidden at the fixed point goes.
  const woman = { Id10013: "yes", Id10019: "female", Id10020: "yes", Id10021: "2000-12-01", Id10022: "no", Id10024: "2026", age_group: "adult", age_adult: 25 };
  const staleInjury = { Id10077: "no", Id10077_a: "less", Id10077_b: "yes" };
  const kept = (data: Record<string, unknown>) => serverKeptAnswers({ instrumentVersion: "2022-0123456789", data }, NOW);

  it("keeps Id10296, Id10302 and Id10305 behind a stale hidden Id10077_a, and drops Id10077_a/_b", () => {
    const result = kept({ ...woman, ...staleInjury, Id10296: "yes", Id10302: "no", Id10305: "yes" });
    expect(result).toMatchObject({ Id10296: "yes", Id10302: "no", Id10305: "yes" });
    expect(result).not.toHaveProperty("Id10077_a");
    expect(result).not.toHaveProperty("Id10077_b");
  });

  it("keeps a two-level chain behind the stale answer: Id10296 -> Id10302 -> Id10303", () => {
    expect(kept({ ...woman, ...staleInjury, Id10296: "yes", Id10302: "yes", Id10303: 4, Id10305: "no" }))
      .toMatchObject({ Id10296: "yes", Id10302: "yes", Id10303: 4 });
  });

  it("still drops a chain that is really hidden: Id10296 no hides Id10302, which hides Id10303", () => {
    const result = kept({ ...woman, Id10077: "no", Id10296: "no", Id10302: "yes", Id10303: 4 });
    expect(result).toMatchObject({ Id10296: "no" });
    expect(result).not.toHaveProperty("Id10302");
    expect(result).not.toHaveProperty("Id10303");
  });
});

describe("rendering rules outside the golden", () => {
  it("answers a code outside the nav as not found, as the server's category route", () => {
    const local = localCaseView(index, { Id10013: "yes" });
    expect(() => local.category("vamaternalsymptoms")).toThrow(expect.objectContaining({ status: 404, code: "not_found" }));
  });

  it("renders an attachment held as the form engine's reference object", () => {
    const local = localCaseView(index, { Id10013: "yes", Id10476_audio: { uri: "who-va-attachment:00000000-0000-4000-8000-000000000001", mimeType: "audio/mp4" } });
    const values = local.category("vanarrationanddocuments").subcategories.flatMap((sub) => sub.items.map((entry) => entry.value));
    expect(values).toContain("digitva-local-attachment:Id10476_audio");
  });

  it("derives the case header as the server does for an app interview", () => {
    const answers = { Id10013: "yes", Id10019: "female", ageInYears: "34.7" };
    expect(localCaseHeader(localCaseView(index, answers), answers)).toEqual({ age: 34, gender: "female", survey_district: null, survey_state: null });
    expect(localCaseHeader(localCaseView(index, {}), {})).toEqual({ age: 0, gender: "unknown", survey_district: null, survey_state: null });
  });
});
