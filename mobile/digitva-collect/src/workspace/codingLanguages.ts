/**
 * "My languages" (Coding and Review queues) and "Forms pending coding" (Coding), and the training queues' "X of Y"
 * (docs/policy/training-session-types.md). Read from `/coding/stats` (and `languages.mine` from `/reviewing/stats`), whose keys are additive: an older server
 * sends none of them and these helpers then answer nothing, so the screen looks as it did.
 */
import { t } from "../i18n";
import type { JsonRequester } from "./api";
import { WorkspaceContractError, type CodingStats } from "./contracts";

const PROFILE_API = "/api/v1/profile/";
const PROFILE_LANGUAGES_API = "/api/v1/profile/languages";

type Count = { coded: number; total: number };

function record(value: unknown): Record<string, unknown> | undefined {
  return value && typeof value === "object" && !Array.isArray(value) ? value as Record<string, unknown> : undefined;
}

function isCount(value: unknown): value is Count {
  const item = record(value);
  return Boolean(item) && Number.isInteger(item!.coded) && Number.isInteger(item!.total);
}

// The language registry's seeded codes and their legacy narration aliases share labels. The server still receives
// the original codes, and a project-specific code without a known label is displayed as supplied.
const LANGUAGE_CODES = {
  assamese: "assamese", as: "assamese", asm: "assamese",
  bangla: "bangla", bengali: "bangla", bn: "bangla", ben: "bangla",
  english: "english", en: "english", eng: "english",
  gujarati: "gujarati", gu: "gujarati", guj: "gujarati",
  hindi: "hindi", hi: "hindi", hin: "hindi",
  kannada: "kannada", kn: "kannada", kan: "kannada",
  khasi: "khasi", kha: "khasi",
  malayalam: "malayalam", ml: "malayalam", mal: "malayalam",
  marathi: "marathi", mr: "marathi", mar: "marathi",
  odia: "odia", oriya: "odia", or: "odia", ori: "odia",
  punjabi: "punjabi", pa: "punjabi", pan: "punjabi",
  tamil: "tamil", ta: "tamil", tam: "tamil",
  telugu: "telugu", te: "telugu", tel: "telugu",
  urdu: "urdu", ur: "urdu", urd: "urdu",
} as const;

/** The display name of a queue language in the UI locale. */
export function languageLabel(code: string): string {
  const normalized = code.trim().toLowerCase();
  if (normalized === "unrecorded") return t("languageUnrecorded");
  if (!Object.hasOwn(LANGUAGE_CODES, normalized)) return code;
  return t(`queueLanguageName_${LANGUAGE_CODES[normalized as keyof typeof LANGUAGE_CODES]}`);
}

/**
 * The two lines, or undefined without a `languages` key. `mine` is "none set" for an empty list; `pending` is
 * undefined when no language has forms (only non-zero buckets are shown).
 */
export function codingLanguageLines(stats: CodingStats | { languages?: unknown } | undefined): { mine: string; pending?: string } | undefined {
  const languages = record(stats?.languages);
  if (!languages || !Array.isArray(languages.mine)) return undefined;
  const mine = languages.mine.filter((code): code is string => typeof code === "string");
  const pending = (Array.isArray(languages.pending) ? languages.pending : [])
    .map(record)
    .filter((item): item is Record<string, unknown> => Boolean(item) && typeof item!.language === "string" && Number.isInteger(item!.count) && (item!.count as number) > 0)
    .map((item) => `${languageLabel(item.language as string)} ${item.count}`);
  return {
    mine: t("queueYourLanguages", { languages: mine.length ? mine.map(languageLabel).join(", ") : t("queueLanguagesNone") }),
    ...(pending.length ? { pending: t("queuePendingByLanguage", { counts: pending.join(" · ") }) } : {}),
  };
}

/**
 * The training queues from `training_queues`: `standard` always, `own` only in a self-coding session (the server
 * sends null otherwise). Undefined off the training side or from an older server.
 */
export function trainingQueueCounts(stats: CodingStats | undefined): { standard: Count; own?: Count } | undefined {
  const queues = record(stats?.training_queues);
  if (!queues || !isCount(queues.standard)) return undefined;
  return { standard: queues.standard, ...(isCount(queues.own) ? { own: queues.own } : {}) };
}

export type CodingLanguageChoices = { mine: string[]; available: { code: string; name: string }[] };

function codes(value: unknown, field: string): string[] {
  if (!Array.isArray(value) || value.some((code) => typeof code !== "string")) throw new WorkspaceContractError(field);
  return value as string[];
}

/**
 * The coder's languages and the active ones to choose from, from `GET /api/v1/profile/` (`available_languages`,
 * coding-workflow-state-machine.md "Coder coding languages"). Throws a contract error when a server lacks the key.
 */
export async function getCodingLanguageChoices(request: JsonRequester): Promise<CodingLanguageChoices> {
  const body = record(await request(PROFILE_API));
  const available = body?.available_languages;
  if (!body || !Array.isArray(available)) throw new WorkspaceContractError("profile.available_languages");
  return {
    mine: codes(body.languages, "profile.languages"),
    available: available.map(record).map((item) => {
      if (!item || typeof item.code !== "string" || typeof item.name !== "string") throw new WorkspaceContractError("profile.available_languages");
      return { code: item.code, name: item.name };
    }),
  };
}

/** `PATCH /api/v1/profile/languages`: sets the coder's own languages and answers the saved list. */
export async function saveCodingLanguages(request: JsonRequester, languages: string[]): Promise<string[]> {
  const body = record(await request(PROFILE_LANGUAGES_API, { method: "PATCH", json: { languages } }));
  return codes(body?.languages, "profile.languages.save");
}
