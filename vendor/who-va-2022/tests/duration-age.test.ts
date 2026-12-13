import { readFileSync, readdirSync } from "node:fs";
import path from "node:path";

import { describe, expect, it } from "vitest";

import { AGE_DAYS_MAX, createWhoVa2022Instrument } from "../src/instrument.js";
import { ALL_DIGITVA_EXTENSIONS } from "../src/digitva-extension.js";
import { applyCalculations, validateAnswer } from "../src/engine/validation.js";

// digitva-x2qo (owner 2026-12-10, 2026-12-12): a duration cannot exceed the
// deceased's age, DigitVA capture only. Driven from raw answers through the
// real calculation path, as a form fills them.
const instrument = createWhoVa2022Instrument(ALL_DIGITVA_EXTENSIONS);
const find = (name: string, source = instrument) => source.questions.find((q) => q.name === name)!;
const check = (name: string, value: unknown, answers: Record<string, unknown>, locale = "en") => {
  const data = applyCalculations(instrument, { ...answers, [name]: value } as never);
  return validateAnswer(find(name), value as never, data, locale).map((issue) => issue.message);
};

const OVER = "The duration is longer than the deceased lived (it exceeds the age at death).";
const YEARS_UNDER_ONE =
  "This is longer than the deceased has lived. For a child under 1 year, give the duration in days or months.";
// The site report: born 1 Oct 2026, died 11 Dec 2026, 71 days old.
const SITE_CHILD = { Id10020: "yes", Id10021: "2026-10-01", Id10022: "yes", Id10023_a: "2026-12-11" };
const typed = (extra: Record<string, unknown>) => ({ Id10020: "no", Id10022: "no", Id10024: "2026-01-01", ...extra });

describe("the age in days", () => {
  const age = (answers: Record<string, unknown>) => applyCalculations(instrument, answers as never)[AGE_DAYS_MAX];

  it("comes from exact dates when known, plus one day for the day of birth", () => {
    expect(age(SITE_CHILD)).toBe(72);
  });

  it("otherwise is the end of the typed age's unit, on the selected branch only", () => {
    expect(age(typed({ age_group: "neonate", age_neonate_days: 20 }))).toBe(20);
    expect(age(typed({ age_group: "child", age_child_unit: "days", age_child_days: 45 }))).toBe(45);
    expect(age(typed({ age_group: "child", age_child_unit: "months", age_child_months: 2 }))).toBeCloseTo(90.3125);
    expect(age(typed({ age_group: "child", age_child_unit: "years", age_child_years: 3 }))).toBe(1460);
    expect(age(typed({ age_group: "adult", age_adult: 40 }))).toBe(41 * 365.25 - 1);
    // A stale answer from another unit or group is ignored.
    expect(age(typed({ age_group: "child", age_child_unit: "days", age_child_days: 45, age_child_months: 30 }))).toBe(45);
    expect(age(typed({ age_group: "adult", age_adult: 40, age_neonate_days: 3 }))).toBe(41 * 365.25 - 1);
  });

  it("is unknown with neither, and the check is skipped", () => {
    expect(age({})).toBe("");
    expect(age(typed({ age_group: "child", age_child_unit: "months" }))).toBeNaN();
    expect(check("Id10148_c", 59, {})).toEqual([]);
    expect(check("Id10176", 89, typed({ age_group: "adult" }))).toEqual([]);
  });
});

describe("the site report's 71-day-old", () => {
  it.each([
    ["Id10148_c", 59, "fever months"],
    ["Id10154_b", 22, "cough months"],
    ["Id10167_c", 22, "fast breathing months"],
    ["Id10176", 89, "chest pain days"],
    ["Id10184_c", 22, "diarrhoea months"],
    ["Id10202", 55, "protruding abdomen months"],
    ["Id10209_b", 22, "stiff neck months"],
    ["Id10216_b", 98, "unconsciousness days"]
  ])("refuses %s = %s (%s)", (name, value) => {
    expect(check(name, value, SITE_CHILD)).toEqual([OVER]);
  });

  it("accepts 60 days, 2 months and 0 days; refuses 3 months and 73 days", () => {
    expect(check("Id10120_1", 30, SITE_CHILD)).toEqual([]);
    expect(check("Id10176", 60, SITE_CHILD)).toEqual([]);
    expect(check("Id10176", 72, SITE_CHILD)).toEqual([]);
    expect(check("Id10176", 73, SITE_CHILD)).toEqual([OVER]);
    expect(check("Id10148_c", 2, SITE_CHILD)).toEqual([]);
    expect(check("Id10148_c", 3, SITE_CHILD)).toEqual([OVER]);
    expect(check("Id10148_b", 0, SITE_CHILD)).toEqual([]);
  });

  it("allows one day of slack with exact dates: a 40-day-old ill for 41 days passes", () => {
    const fortyDays = { Id10020: "yes", Id10021: "2026-11-01", Id10022: "yes", Id10023_a: "2026-12-11" };
    expect(applyCalculations(instrument, fortyDays as never).ageInDays).toBe(40);
    expect(check("Id10176", 41, fortyDays)).toEqual([]);
    expect(check("Id10176", 42, fortyDays)).toEqual([OVER]);
  });

  it("counts a month as 28 days, so February never refuses a true duration", () => {
    const february = { Id10020: "yes", Id10021: "2026-02-01", Id10022: "yes", Id10023_a: "2026-03-01" };
    expect(check("Id10148_c", 1, february)).toEqual([]);
    expect(check("Id10148_c", 2, february)).toEqual([OVER]);
  });

  it("a typed age is a floor: up to one unit more passes (documented slack)", () => {
    const twoMonths = typed({ age_group: "child", age_child_unit: "months", age_child_months: 2 });
    expect(check("Id10148_c", 3, twoMonths)).toEqual([]);
    expect(check("Id10148_c", 4, twoMonths)).toEqual([OVER]);
    const thirty = typed({ age_group: "adult", age_adult: 30, Id10413_a: "years" });
    expect(check("Id10413_d", 31, thirty)).toEqual([]);
    expect(check("Id10413_d", 32, thirty)).toEqual([OVER]);
  });

  it("keeps WHO's 99/88 codes on the day counts that have them", () => {
    expect(check("Id10176", 99, SITE_CHILD)).toEqual([]);
    expect(check("Id10234", 88, SITE_CHILD)).toEqual([]);
    expect(check("Id10234", 87, SITE_CHILD)).toEqual([OVER]);
  });

  it("keeps WHO's own message for WHO's own limit", () => {
    expect(check("Id10148_c", 61, { ...SITE_CHILD, Id10023_a: "2000-01-01", Id10021: "1950-01-01" })).toEqual([
      find("Id10148_c").constraintMessage.en
    ]);
  });

  it("refuses the years unit on the illness and breathing durations", () => {
    expect(check("id10120_unit", "years", SITE_CHILD)).toEqual([YEARS_UNDER_ONE]);
    expect(check("id10161_unit", "years", SITE_CHILD)).toEqual([YEARS_UNDER_ONE]);
    expect(check("id10120_unit", "months", SITE_CHILD)).toEqual([]);
    expect(check("id10120_unit", "years", typed({ age_group: "child", age_child_unit: "years", age_child_years: 1 }))).toEqual([]);
    // 11 months typed is still under a year.
    expect(check("id10120_unit", "years", typed({ age_group: "child", age_child_unit: "months", age_child_months: 11 }))).toEqual([
      YEARS_UNDER_ONE
    ]);
  });

  it("speaks hi, kn, mr and ta; other languages fall back to English", () => {
    expect(check("Id10148_c", 59, SITE_CHILD, "hi")[0]).toContain("मृत्यु के समय की आयु से अधिक");
    expect(check("id10120_unit", "years", SITE_CHILD, "hi")[0]).toContain("दिनों या महीनों");
    for (const locale of ["kn", "mr", "ta"]) {
      const [message] = check("Id10148_c", 59, SITE_CHILD, locale);
      expect(message).toBeTruthy();
      expect(message).not.toBe(OVER);
    }
    expect(check("Id10148_c", 59, SITE_CHILD, "bn")).toEqual([OVER]);
  });
});

describe("durations whose unit is another answer", () => {
  const adult = typed({ age_group: "adult", age_adult: 30 });

  it("tobacco: months or years", () => {
    expect(check("Id10413_d", 30, { ...adult, Id10413_a: "years" })).toEqual([]);
    expect(check("Id10413_d", 32, { ...adult, Id10413_a: "years" })).toEqual([OVER]);
    expect(check("Id10414_d", 32, { ...adult, Id10414_a: "months" })).toEqual([]);
  });

  it("DORIS surgery: the unit carries the check", () => {
    const surgery = { ...SITE_CHILD, doris_surgery_performed: "yes", doris_surgery_when: 3 };
    expect(check("doris_surgery_when_unit", "months", surgery)).toEqual([OVER]);
    expect(check("doris_surgery_when_unit", "weeks", surgery)).toEqual([]);
    expect(check("doris_surgery_when_unit", "days", surgery)).toEqual([]);
  });

  it("social autopsy: only days are checked", () => {
    expect(check("sa19", "80", { ...SITE_CHILD, sa_tu19: "days" })).toEqual([OVER]);
    expect(check("sa19", "70", { ...SITE_CHILD, sa_tu19: "days" })).toEqual([]);
    expect(check("sa19", "80", { ...SITE_CHILD, sa_tu19: "hours" })).toEqual([]);
  });
});

describe("scope", () => {
  it("is in the server composition too", () => {
    const server = createWhoVa2022Instrument(ALL_DIGITVA_EXTENSIONS, { whoOverrides: false });
    expect(find(AGE_DAYS_MAX, server).calculation?.source).toBe(find(AGE_DAYS_MAX).calculation?.source);
    expect(find("Id10148_c", server).constraint?.source).toBe(find("Id10148_c").constraint?.source);
  });

  it("the calc follows WHO's age calcs", () => {
    const names = instrument.questions.map((q) => q.name);
    expect(names.indexOf(AGE_DAYS_MAX)).toBe(names.indexOf("ageInDaysNeonate") + 1);
  });

  it("never reaches the ODK form: no extension row or deviation names it", () => {
    const repo = path.resolve(__dirname, "..", "..", "..");
    const extensions = path.join(repo, "resource", "xlsform_extensions");
    const files = readdirSync(extensions).filter((file) => file.endsWith(".json"));
    expect(files).toContain("digitva_core.json");
    for (const file of [...files.map((file) => path.join(extensions, file)), path.join(repo, "resource", "who_va_2022_deviations.json")]) {
      expect(readFileSync(file, "utf8")).not.toContain(AGE_DAYS_MAX);
    }
    // Nor does the WHO base the ODK form is built from.
    const base = readFileSync(path.join(repo, "vendor", "who-va-2022", "src", "generated", "who-va-2022.instrument.json"), "utf8");
    expect(base).toContain("ageInDaysNeonate");
    expect(base).not.toContain(AGE_DAYS_MAX);
  });
});
