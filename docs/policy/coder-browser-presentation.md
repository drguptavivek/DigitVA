---
title: Coder Browser Presentation
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-16
---

# Coder browser presentation

The Expo browser coding workspace reproduces the existing HTMX coding
workspace's visual hierarchy: Hints, VA Form Details, category navigation,
Query/Response sections, assessment controls, and a persistent Notes panel.
The HTMX templates are the visual reference, including Roboto typography,
blue headings, white panels, category count badges and response emphasis.
A persistent icon rail at every screen width selects categories directly; an
optional slide-out shows category names and counts without hiding case content.
Disease/Co-morbidity uses the HTMX history columns: diagnoses answered Yes
under "Diagnosed by Health Professional", and explicit No answers under
"Absent". Unknown or other answers remain visible separately; missing
answers never imply absent disease. Narrow screens stack the columns.

Presentation continues to consume the shared allocation-scoped API. It does
not change coding steps, masking, authorization, COD validation, workflow
transitions, or the meaning of category counts. Notes remain private to their
author and case, keep unsaved content while changing categories, and retain
the existing visibility and allocation-loss protections. Read-only case
views do not expose editing controls.

Display metadata is additive: project/site codes, age, gender, demo status,
configured category icons and category counts. Clients tolerate absent
presentation fields; no database migration or payload backfill is required.
The native application retains its existing layout.

## Complete experience and mobile-first layout

The browser workspace carries over the complete existing HTMX coding
experience: category navigation, response emphasis and configured colour
reversals, grouped disease history, narrated and documentary evidence,
image browsing/rotation, audio playback, consolidated assessment context,
private notes, narrative quality and social-autopsy actions. The source
templates and configured render modes define the presentation semantics;
an ordinary table is not a substitute for a specialized source view.

Design starts with a phone viewport. A compact left icon rail offers direct
category selection; an optional slide-out exposes names and counts. Each
icon has an accessible category name and selected state. Case context stays
compact, full metadata and hints remain available, and controls support
touch and keyboard input. Desktop space expands the same content and
navigation rather than changing its workflow meaning.

Media stays behind the existing authenticated attachment boundary. Images
fit the viewport, can be browsed and rotated without changing stored files,
and audio uses explicit user playback. Category/case changes release active
media. Existing authorization, masking and workflow gates remain authoritative.


The category API includes additive `source_category` provenance so consolidated
COD evidence can retain its configured narration and disease grouping. Workspace
metadata includes status-only `smartva_status` and `smartva_can_run`; masked
Step 1 still withholds result content. SmartVA buttons use the existing coding
submission action and its authorization and CSRF protections. Read-only views
never offer execution. No schema or stored clinical data changes are needed.

## Component presentation

Reusable visual elements in the HTMX coding workspace guide the surrounding
Expo browser layout, badges, alerts and evidence panels. Editable questions
reuse the Expo native controls already used in the VA collection interview.
DORIS reuses the existing WHO-standard certificate component and structure.
Response badges must retain readable text and real inner padding; informational
responses must not collapse into tiny circles. Questionnaires group each
question with its choices, distinguish selected answers, and use compact
responsive layouts with touch targets at least 44 pixels high.

The compact case header shows form ID, age, sex and the DEMO marker in that
order when demo metadata is true, at every viewport width. The category rail
remains independently scrollable with no scrollbar obscuring its icons.
Presentation changes preserve scoring, save payloads and workflow gates.

## ICD-10 cause of death entry

Owner, 2026-10-31: the Expo ICD-10 entry (`SimpleCodPanel`, used by the browser
and by Collect and Collect Plus online) matches the Flask Step 1 and Step 2
assessment screens:

- Step headings and the Important instruction box carry the Flask wording;
  required fields show a red `*`, and each field keeps its Flask hint.
- Each cause field offers ICD-10 Browser (WHO's 2019 browser), Selected ICD
  Codes (`/static/WHO_2022_VA_CODES.pdf`) and VA Definitions.
- Search asks for two or more characters, groups results under Focused
  matches and Term matches by tier, shows each code once, and says when codes
  are hidden for the deceased's age or sex (`explain=1`).
- Choosing a code shows its VA definition when one exists.
- Other conditions is one searchable multi-select.
- Step 2 shows the coder's Step 1 causes, and any previous final assessment,
  above the Step 2 fields.
- Final COD fields offer quick-pick buttons for Step 1 causes and SmartVA
  (docs/policy/final-cod-quick-picks.md).
- Not Codeable is its own screen: explanation, reason, Report Issue, and a way
  back to the assessment.
- A save forwards the field's `search_id` and the chosen code and rank, as
  Flask does, so search telemetry joins the choice to its search.

Beyond those telemetry fields, save payloads, allowability checks and workflow
gates do not change.

## Phone section pull tab (owner 2026-11-17, revised 2026-11-18)

The phone coding workspace (online and offline) navigates case sections with a
section list
behind a small pull tab on the left edge (owner 2026-11-18), not a row of
text tabs and not a standing icon column: the page keeps its full width. The
page title is centred with the section's icon beside it, so the page says
which section it is. Tapping the tab or swiping it rightwards pulls out the
panel with section icons, names, counts and attachment badge over a scrim; a
leftward swipe, the scrim, choosing a section, the close button or Android
back closes it. The bottom tab bar is hidden on the case workspace (online and
offline coding); the header back arrow leaves the case. Disease / Co-morbidity
shows Diagnosed as a light red panel and Absent as a light green panel with
dark text, like a lab report. Question rows keep a fixed answer column; the
WHO field id (`Id10123`, `narr_language`) leaves the question text and sits
faint in the row's top-right corner, adding no height. The narration and any
free-text answer over 40 characters sit under the question at full width,
indented. Text fields on cards (ICD search, remarks, notes) carry the tinted
card fill so they show; the ICD field wraps so a pick shows its code and full
title. Buttons do everything the swipe does. Icons come
from the server's `icon_name` (folder when unknown). Previous / Next / Notes are
unchanged. The phone has no SmartVA status view, so the web's SmartVA rail
button has no phone counterpart.

