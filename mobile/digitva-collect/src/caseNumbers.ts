/**
 * Case and interview numbers as shown and searched (docs/policy/case-numbers.md). Pure: no React, no I/O, so the
 * browser and the phone format and match the same way.
 *
 * - Case number: `XMP001-000123`, from the server only (`unique_id`).
 * - Interview: the first shows the case number alone; the second and later add `/n` (`XMP001-000123/2`).
 * - Phone alias: `<device code>-<counter>`, counter padded to 3 digits (`K4821-003`), shown in brackets after the
 *   case number: `XMP001-000123 [K4821-003]`. Before sync a phone case shows its alias alone.
 */

/** `K4821-003` for a phone code and counter; null without either. */
export function phoneAlias(deviceCode: string | null | undefined, counter: number | null | undefined): string | null {
  if (!deviceCode || typeof counter !== "number" || !Number.isInteger(counter) || counter < 1) return null;
  return `${deviceCode}-${String(counter).padStart(3, "0")}`;
}

/** The case or interview number with its alias: `XMP001-000123/2 [K4821-003]`. Missing parts are left out. */
export function formatCaseNumber(
  caseNumber: string | null | undefined,
  extra: { interviewSeq?: number | null; phoneAlias?: string | null } = {},
): string {
  const seq = extra.interviewSeq;
  const base = caseNumber ? `${caseNumber}${typeof seq === "number" && Number.isInteger(seq) && seq >= 2 ? `/${seq}` : ""}` : "";
  const alias = extra.phoneAlias?.trim();
  if (!alias) return base;
  return base ? `${base} [${alias}]` : alias;
}

/**
 * The label naming a case on a screen: its case number with `/n` and `[alias]` when the reply carries one, else
 * `fallback` (the masked id of a case from before case numbers, or of an older server).
 */
export function caseLabel(
  fields: { case_number?: string | null; interview_seq?: number | null; phone_alias?: string | null },
  fallback: string,
): string {
  if (!fields.case_number) return fallback;
  return formatCaseNumber(fields.case_number, { interviewSeq: fields.interview_seq, phoneAlias: fields.phone_alias });
}

/** A coding-queue masked id without its import stamp: `XMP001-000123_172313647` -> `XMP001-000123`; else as given. */
export function fullCaseNumber(masked: string): string {
  return /^([A-Za-z0-9]+-\d{4,})_\d+$/.exec(masked)?.[1] ?? masked;
}

/** A phone code: one letter and 4 digits (the server never issues I, O or L, but matching need not care). */
const PHONE_CODE = /^[a-z]\d{4}$/;
/** `<prefix>-<number>[/<interview>]` after case-folding and with spaces around separators removed. */
const NUMBER = /^(?:([a-z0-9]*[a-z][a-z0-9]*)-)?(\d+)(?:\/(\d+))?$/;

const noZeros = (digits: string) => digits.replace(/^0+(?=\d)/, "");

/** Lower case, no spaces around `-` or `/`, inner spaces as `-` (`xmp001 123` reads as `xmp001-123`). */
function compact(value: string): string {
  return value.trim().toLowerCase().replace(/\s*([-/])\s*/g, "$1").replace(/\s+/g, "-");
}

/**
 * The search key of a typed case number, phone alias or old id, ignoring case, spaces and leading zeros
 * (`XMP001-000123`, `xmp001 123` -> `xmp001-123`; `000123` -> `123`; `K4821-3` -> `k4821-3`). Null when the text is
 * not shaped like one, so the caller's plain text search decides alone.
 */
export function caseNumberKey(query: string): string | null {
  const match = NUMBER.exec(compact(query));
  if (!match) return null;
  const [, prefix, digits, interview] = match;
  return `${prefix ? `${prefix}-` : ""}${noZeros(digits)}${interview ? `/${noZeros(interview)}` : ""}`;
}

/**
 * Every key one stored id answers to: the full key, `/1` for a case number without `/n` (the first interview), and
 * the bare number of a case number (not of a phone alias, whose counter alone names nothing). Old ids such as
 * `XM01-000123` are keyed the same way, so they stay searchable.
 */
export function caseNumberKeys(value: string | null | undefined): string[] {
  const keys: string[] = [];
  for (const token of (value ?? "").split(/[\s[\]]+/)) {
    const key = token ? caseNumberKey(token) : null;
    if (!key) continue;
    keys.push(key);
    const [, prefix, digits, interview] = NUMBER.exec(key)!;
    if (prefix && PHONE_CODE.test(prefix)) continue;
    if (!interview) keys.push(`${key}/1`);
    keys.push(`${digits}${interview ? `/${interview}` : ""}`);
    if (!interview) keys.push(`${digits}/1`);
  }
  return keys;
}

/** True when the query is a case number, alias or old id that one of the fields holds. */
export function matchesCaseNumber(fields: Array<string | null | undefined>, query: string): boolean {
  const key = caseNumberKey(query);
  return key !== null && fields.some((field) => caseNumberKeys(field).includes(key));
}
