/**
 * Pure helpers for the phone case cards' copy icon: the "Case 000274" label and the support text a user
 * sends to the central team. No React, no I/O.
 */
import { APP_VERSION } from "../appVersion";
import { t } from "../i18n";
import { formatCaseNumber, fullCaseNumber } from "../caseNumbers";

/**
 * The full case number a card shows (docs/policy/case-numbers.md): a masked id loses only its import stamp
 * (`PHC01-000274_172313647` -> `PHC01-000274`), with `/n` from the second interview and the phone alias in brackets
 * when the row carries them; any other id is shown as given.
 */
export function caseNumberLabel(uniqueId: string, row: { interview_seq?: number | null; phone_alias?: string | null } = {}): string {
  return formatCaseNumber(fullCaseNumber(uniqueId), { interviewSeq: row.interview_seq, phoneAlias: row.phone_alias });
}

export interface CaseSupportFields {
  caseId?: string | null;
  projectId?: string | null;
  unit?: string | null;
  ageYears?: number | null;
  sex?: string | null;
  status?: string | null;
}

/**
 * A card's details as plain text for its copy icon. Never the deceased's name, phone number, address or GPS:
 * the text leaves the app (WhatsApp, email), so it carries only what support needs to find the case.
 */
export function caseSupportText(f: CaseSupportFields): string {
  const lines = [
    f.caseId ? (/^Case /.test(f.caseId) ? f.caseId : `Case ${f.caseId}`) : null,
    [f.projectId, f.unit].filter(Boolean).join(" · "),
    [f.ageYears != null ? `Age: ${f.ageYears}` : null, f.sex ? `Sex: ${f.sex}` : null].filter(Boolean).join(" · "),
    f.status ? `Status: ${f.status}` : null,
    `App ${APP_VERSION}`,
  ];
  return lines.filter(Boolean).join("\n");
}
