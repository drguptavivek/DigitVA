---
title: Final COD Quick Picks
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-16
---

# Final COD quick picks

Owner decisions 2026-12-16 (`digitva-2k8rz`). Every final cause-of-death
field offers one-click buttons for the causes the coder has already seen by
that point, so the coder need not search for and type them.

## Scope

- Every final COD field, masked and unmasked, ICD-10 and ICD-11.
- Coders and reviewers see the same buttons. A reviewer's Step 1 sources are
  the reviewer's own Step 1, never the coder's.
- Web, Collect and Collect Plus, online and offline.
- **Masked Step 1 stays blind:** no SmartVA and no quick picks beyond what
  Step 1 already offers (masked ICD-11 Step 1 keeps "Use DORIS result").

## Buttons per field

| Mode | Field | Buttons, in this order |
| --- | --- | --- |
| Masked ICD-10, Step 2 | Final COD | Step 1 underlying cause, Step 1 immediate cause, SmartVA |
| Unmasked ICD-10 | Immediate cause | SmartVA |
| Unmasked ICD-10 | Underlying cause | SmartVA |
| Masked ICD-11, Step 2 | Final underlying cause | DORIS result from Step 1, the coder's Step 1 underlying cause, SmartVA |
| Unmasked ICD-11 (DORIS) | Final underlying cause | DORIS result, SmartVA |

ICD-10 projects never run DORIS, so they have no DORIS button. In masked
ICD-11 the Step 1 certificate's lines (immediate cause and the rest) are
shown as the certificate, not as buttons; only DORIS's suggested cause and
the underlying cause the coder chose in Step 1 are offered. The previous
final COD shown on a recode is information only, not a button.

## What each button fills

- **Step 1 underlying cause** (both masked modes) and **Step 1 immediate
  cause** (masked ICD-10 only): the code of that saved Step 1 field. Shown
  only when the field holds a code.
- **DORIS result:** DORIS's suggested code for the processed certificate
  (masked Step 2: the Step 1 certificate's saved result). Shown only for a
  completed, unrejected result.
- **SmartVA:** SmartVA's primary cause, shown only when the case has an
  active SmartVA result that gives a code in the project's classification:
  - ICD-10 projects: SmartVA's own ICD-10 code, on the web only when it is
    an active ICD-10 catalogue code. Collect may still show the button for
    a code outside the catalogue; pressing it says the code is not
    selectable and fills nothing.
  - ICD-11 projects: its WHO ICD-10 to ICD-11 target
    (`smartva_icd11_alternatives`). One target fills the code; a `/` list
    opens the search prefilled with the first alternative.
- Source of each result: web and online Collect / Collect Plus use the
  server's results; offline Collect Plus uses the on-device DORIS engine and
  the on-device SmartVA result once it is ready and current for the case's
  answers, its ICD-11 target from the same crosswalk exported into the app
  (`mobile/digitva-collect/src/smartva/va-icd11.json`, built by
  `mobile/digitva-collect/scripts/export_smartva_icd11_reference.py`).

## Rules

- A UI convenience only. A button fills the field on click and nothing else:
  the code goes through the same search, age/sex allowability, WHO
  `codeinfo` and selection checks as a searched code, and the coder may
  replace it before saving. Nothing fills a field on its own.
- No button, and no placeholder, when its source is absent.
- Nothing records which button was used: no schema, saved-row or snapshot
  change. Save payloads, validation and workflow gates are unchanged.
- Only the final COD code is recorded, in every mode (owner 2026-12-16:
  the lineage of the COD is not relevant). Masked ICD-11 Step 2 no longer
  writes `final_ucod_source` into `cod_entry_mode_snapshot`; rows saved
  before this change keep the key and are not rewritten.
- The ICD-10 SmartVA button looks its code up through the case's ICD-10
  search, so each press logs a search row with no choice in the coding
  search telemetry (accepted, owner 2026-12-16).
