/** Presentation-only helpers and styles for the shared questionnaire form. */
import React from "react";

import { resolveUiMessages } from "../i18n.js";
import { formatDdMmmYyyy } from "./date-value.js";
import { localized } from "./localize.js";
import type { AnswerValue, InstrumentQuestion, SubmissionData } from "../types.js";
import type { WhoVaPrimitiveSet } from "./create-who-va-form.js";
import { defaultFormTheme as T, useFormTheme, webDefaults } from "./theme.js";
import { withWebTheme } from "./web-theme.js";

export function FooterIcon({
  name,
  primitives
}: {
  name: "next" | "preview" | "save";
  primitives: Required<Pick<WhoVaPrimitiveSet, "Svg" | "SvgCircle" | "SvgPath">>;
}): React.ReactElement {
  const { Svg, SvgCircle, SvgPath } = primitives;
  const theme = useFormTheme();
  const iconProps = {
    fill: "none",
    height: 20,
    // react-native-svg cannot read a CSS variable the way the
    // themed text primitives can: brand-deep, or white on the primary button.
    stroke:
      name === "next" ? (theme?.onPrimary ?? webDefaults.surface) : (theme?.primary ?? webDefaults.brandDeep),
    strokeLinecap: "round",
    strokeLinejoin: "round",
    strokeWidth: 2,
    viewBox: "0 0 24 24",
    width: 20
  };
  return (
    <Svg {...iconProps} style={formStyles.icon} aria-hidden="true" focusable="false">
      {name === "next" ? (
        <>
          <SvgPath d="M5 12h14" />
          <SvgPath d="m13 6 6 6-6 6" />
        </>
      ) : name === "save" ? (
        <>
          <SvgPath d="M15.2 3a2 2 0 0 1 1.4.6l3.8 3.8a2 2 0 0 1 .6 1.4V19a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z" />
          <SvgPath d="M17 21v-7a1 1 0 0 0-1-1H8a1 1 0 0 0-1 1v7" />
          <SvgPath d="M7 3v4a1 1 0 0 0 1 1h7" />
        </>
      ) : (
        <>
          <SvgPath d="M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0" />
          <SvgCircle cx="12" cy="12" r="3" />
        </>
      )}
    </Svg>
  );
}

export { localized, localizedRich } from "./localize.js";

export function interpolateSubmissionReferences(value: string, data: SubmissionData): string {
  return value.replace(/\$\{([^}]+)\}/g, (_match, name: string) => {
    const answer = data[name];
    if (answer == null) return "";
    return Array.isArray(answer) ? answer.join(" ") : String(answer);
  });
}

export function interviewerQuestionLabel(value: string): string {
  return value.replace(/^(\([^)]+\))\s*\[([^\]]+)\](.*)$/s, "$1 $2$3");
}

/**
 * Splits the WHO code a label opens with, `(Id10010b) Sex of VA interviewer`,
 * from the question text, so the form can show the code as a small chip
 * instead of leading every label with it. A label without a code comes back
 * unchanged with an empty `code`.
 */
export function splitQuestionCode(label: string): { code: string; text: string } {
  const match = /^\(([^)\s]+)\)\s*(.*)$/s.exec(label);
  if (!match) return { code: "", text: label };
  return { code: match[1] ?? "", text: match[2] ?? "" };
}

/**
 * A label the WHO instrument wraps in square brackets is an interviewer
 * instruction, not a question read to the respondent ("[Enter adult's age in
 * years:]"). Presentation strips the brackets and marks the row; the stored
 * label, translations and validation messages are untouched. A translation
 * without the brackets is shown as an ordinary label.
 */
export function instructionLabel(label: string): { instruction: boolean; text: string } {
  const match = /^\s*\[\s*(.*?)\s*\]\s*$/s.exec(label);
  return match ? { instruction: true, text: match[1] ?? "" } : { instruction: false, text: label };
}

export function hasAnswer(value: AnswerValue | undefined): value is AnswerValue {
  return value != null && value !== "" && (!Array.isArray(value) || value.length > 0);
}

export function previewAnswer(
  question: InstrumentQuestion,
  value: AnswerValue,
  locale: string,
  messages: ReturnType<typeof resolveUiMessages>
): string {
  const choiceLabel = (choiceValue: string) => {
    const choice = question.choices?.find((candidate) => candidate.value === choiceValue);
    return choice ? localized(choice.label, locale, choiceValue) : choiceValue;
  };
  if (Array.isArray(value)) return value.map(choiceLabel).join(", ");
  if (typeof value === "string" && question.control === "date" && /^\d{4}-\d{2}-\d{2}$/.test(value))
    return formatDdMmmYyyy(value, locale);
  if (typeof value === "string") return choiceLabel(value);
  if (typeof value === "boolean") return value ? messages.yes : messages.no;
  if (typeof value === "number") return String(value);
  if (value == null) return messages.recorded;
  const attachment = value as Record<string, unknown>;
  for (const property of ["name", "originalName", "fileName", "uri"] as const) {
    const candidate = attachment[property];
    if (typeof candidate === "string" && candidate) return candidate;
  }
  return messages.recorded;
}

export { prefersReducedMotion } from "./web-theme.js";

// Line heights are explicit throughout: Devanagari, Bengali, Tamil, Kannada
// and Malayalam carry marks above and below the baseline that a tight default
// clips, and the form is filled in those scripts.
export const formStyles = {
  root: withWebTheme({ flex: 1, backgroundColor: T.surfaceAlt }, { backgroundColor: "canvas" }),
  content: withWebTheme(
    { padding: 20, maxWidth: 760, width: "100%", alignSelf: "center" as const },
    { padding: "formPadding", maxWidth: "formMaxWidth" }
  ),
  progress: withWebTheme(
    { color: T.textMuted, marginBottom: 6, fontSize: 13, lineHeight: 18 },
    { color: "muted" }
  ),
  shell: withWebTheme({ flex: 1, position: "relative" as const }, { scrollMarginTop: "scrollMargin" }),
  // Wide layout: the section rail beside the question column.
  layoutRow: { alignItems: "flex-start" as const, columnGap: 20, flexDirection: "row" as const },
  mainColumn: { flex: 1, minWidth: 0 },
  sectionTitle: withWebTheme(
    { color: T.text, fontSize: 22, fontWeight: "700" as const, lineHeight: 30, marginBottom: 12 },
    { color: "brandDeep" }
  ),
  // One surface per section; questions are separated by a rule rather than
  // each carrying its own card, which halves the chrome on a long page.
  sectionCard: withWebTheme(
    {
      backgroundColor: T.surface,
      borderColor: T.border,
      borderRadius: 12,
      borderWidth: 1,
      overflow: "hidden" as const,
      paddingHorizontal: 16
    },
    { backgroundColor: "surface", borderColor: "border", borderRadius: "cardRadius" }
  ),
  // The phone bar (`compactFooter`): the card stands on the canvas by tone and a faint shadow, never a border.
  // Android draws `elevation` in `shadowColor` (API 28+), so a host that sets no `shadow` gets none.
  sectionCardPhone: withWebTheme(
    {
      borderWidth: 0,
      elevation: 1,
      shadowColor: "transparent",
      shadowOffset: { width: 0, height: 1 },
      shadowOpacity: 0.06,
      shadowRadius: 6
    },
    {},
    { shadowColor: "shadow" }
  ),
  question: withWebTheme(
    {
      borderBottomWidth: 1,
      borderBottomColor: T.border,
      paddingVertical: 16
    },
    { borderBottomColor: "border" }
  ),
  questionError: withWebTheme(
    { borderLeftWidth: 3, borderLeftColor: T.danger, marginLeft: -16, paddingLeft: 13 },
    { borderLeftColor: "dangerBorder" }
  ),
  // Wide forms put the label, code and hint in a left column and the control
  // in a right one; narrow forms stack them.
  questionRow: { columnGap: 24, flexDirection: "row" as const },
  questionLead: { flexBasis: "36%" as const, flexGrow: 0, flexShrink: 0, maxWidth: 300 },
  questionBody: { flex: 1, minWidth: 0 },
  questionHeader: {
    alignItems: "flex-start" as const,
    columnGap: 8,
    flexDirection: "row" as const,
    justifyContent: "space-between" as const,
    maxWidth: "100%" as const,
    minWidth: 0
  },
  label: withWebTheme(
    { color: T.text, fontSize: 16, fontWeight: "600" as const, lineHeight: 24, marginBottom: 8 },
    { color: "ink" }
  ),
  // On every question label in the header row (answered or not): a long label wraps
  // inside the space left, and the answered badge keeps its size.
  labelWithStatus: { flex: 1, flexShrink: 1, minWidth: 0 },
  // An interviewer instruction: read by the interviewer, not to the respondent.
  labelInstruction: withWebTheme(
    { color: T.accent, fontStyle: "italic" as const, fontWeight: "500" as const },
    { color: "guidance" }
  ),
  instructionTag: withWebTheme(
    {
      alignSelf: "flex-start" as const,
      backgroundColor: T.primarySoft,
      borderRadius: 4,
      color: T.accent,
      fontSize: 11,
      fontWeight: "700" as const,
      letterSpacing: 0.4,
      lineHeight: 16,
      marginBottom: 4,
      paddingHorizontal: 6,
      paddingVertical: 1,
      textTransform: "uppercase" as const
    },
    { backgroundColor: "brandSoft", color: "guidance" }
  ),
  // The WHO code, kept beside the label for coders but out of its way.
  codeChip: withWebTheme(
    {
      alignSelf: "flex-start" as const,
      backgroundColor: T.surfaceAlt,
      borderRadius: 4,
      color: T.textMuted,
      fontSize: 11,
      lineHeight: 16,
      marginBottom: 4,
      paddingHorizontal: 6,
      paddingVertical: 1
    },
    { backgroundColor: "canvas", color: "muted" }
  ),
  questionStatusBadge: withWebTheme(
    {
      alignItems: "center" as const,
      backgroundColor: T.success,
      borderRadius: 999,
      height: 22,
      justifyContent: "center" as const,
      flexGrow: 0,
      flexShrink: 0,
      marginTop: 1,
      width: 22
    },
    { backgroundColor: "brand" },
    { backgroundColor: "success" }
  ),
  questionStatusBadgeText: withWebTheme(
    { color: T.onPrimary, fontSize: 13, fontWeight: "700" as const, lineHeight: 16 },
    {},
    { color: "onPrimary" }
  ),
  required: withWebTheme({ color: T.danger }, { color: "danger" }),
  hint: withWebTheme(
    { color: T.textMuted, fontSize: 14, lineHeight: 20, marginBottom: 8 },
    { color: "muted" }
  ),
  // The question a problems-list "Go" just opened.
  questionHighlight: withWebTheme({ backgroundColor: T.primarySoft }, { backgroundColor: "brandSoft" }),
  assistHint: withWebTheme(
    { color: T.accent, fontSize: 13, lineHeight: 18, marginTop: 4 },
    { color: "guidance" }
  ),
  assistBox: withWebTheme(
    {
      backgroundColor: T.primarySoft,
      borderRadius: 8,
      marginTop: 8,
      padding: 10,
      rowGap: 8
    },
    { backgroundColor: "brandSoft", borderRadius: "controlRadius" }
  ),
  assistText: withWebTheme({ color: T.text, fontSize: 14, lineHeight: 20 }, { color: "ink" }),
  assistButtons: { columnGap: 8, flexDirection: "row" as const, flexWrap: "wrap" as const, rowGap: 8 },
  assistButton: withWebTheme(
    {
      alignItems: "center" as const,
      alignSelf: "flex-start" as const,
      backgroundColor: T.surface,
      borderColor: T.primary,
      borderRadius: 8,
      borderWidth: 1,
      justifyContent: "center" as const,
      minHeight: 44,
      paddingHorizontal: 14
    },
    { backgroundColor: "surface", borderColor: "brand", borderRadius: "controlRadius" }
  ),
  assistButtonText: withWebTheme(
    { color: T.primary, fontSize: 14, fontWeight: "700" as const, lineHeight: 20 },
    { color: "brand" }
  ),
  guidance: withWebTheme(
    { color: T.accent, fontSize: 14, lineHeight: 20, marginBottom: 8 },
    { color: "guidance" }
  ),
  // The English beside a translation (`show-english`): secondary and muted.
  english: withWebTheme(
    { color: T.textMuted, fontSize: 13, fontStyle: "italic" as const, lineHeight: 19, marginBottom: 8 },
    { color: "muted" }
  ),
  note: withWebTheme(
    {
      backgroundColor: T.primarySoft,
      borderLeftWidth: 3,
      borderLeftColor: T.primary,
      marginLeft: -16,
      marginRight: -16,
      paddingLeft: 13,
      paddingRight: 16
    },
    { backgroundColor: "brandSoft", borderLeftColor: "brand" }
  ),
  error: withWebTheme({ color: T.danger, marginTop: 8, fontSize: 14, lineHeight: 20 }, { color: "danger" }),
  navigation: {
    columnGap: 8,
    flexDirection: "row" as const,
    flexWrap: "wrap" as const,
    alignItems: "center" as const,
    justifyContent: "center" as const,
    marginTop: 16,
    marginBottom: 8,
    rowGap: 8
  },
  // Form footer: one row of four equal-width buttons. flexBasis 0 with
  // minWidth 0 makes the widths equal regardless of label length; labels wrap.
  footer: {
    alignItems: "stretch" as const,
    columnGap: 8,
    flexDirection: "row" as const,
    flexWrap: "nowrap" as const,
    marginTop: 16,
    marginBottom: 8
  },
  // The phone's bar: Back and Next only, fixed under the questions, ~56dp.
  footerBar: withWebTheme(
    {
      alignItems: "center" as const,
      backgroundColor: T.surface,
      borderTopColor: T.border,
      borderTopWidth: 1,
      columnGap: 8,
      flexDirection: "row" as const,
      height: 56,
      paddingHorizontal: 12
    },
    { backgroundColor: "surface", borderTopColor: "border" }
  ),
  navButton: {
    alignItems: "center" as const,
    columnGap: 6,
    flexBasis: 0,
    flexDirection: "row" as const,
    flexGrow: 1,
    flexShrink: 1,
    justifyContent: "center" as const,
    minHeight: 44,
    minWidth: 0,
    paddingHorizontal: 8,
    paddingVertical: 8
  },
  navText: { flexShrink: 1, textAlign: "center" as const },
  navSmallText: { fontSize: 14 },
  icon: { height: 20, width: 20 },
  draftStatus: withWebTheme(
    {
      color: T.textMuted,
      fontSize: 13,
      lineHeight: 18,
      marginTop: 4,
      marginBottom: 24,
      textAlign: "right" as const
    },
    { color: "muted" }
  ),
  previewIntro: withWebTheme(
    { color: T.textMuted, fontSize: 14, lineHeight: 20, marginBottom: 16 },
    { color: "muted" }
  ),
  previewAnswer: withWebTheme({ color: T.text, fontSize: 16, lineHeight: 24 }, { color: "ink" }),
  previewEmpty: withWebTheme(
    { color: T.textMuted, fontSize: 15, lineHeight: 22, paddingVertical: 16 },
    { color: "muted" }
  )
};
