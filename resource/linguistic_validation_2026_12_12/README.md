# WHO 2022 VA Standard Agentic Linguistic Validation (`2026-12-12`)

Cumulative validation registry across the 8 Indian target locales for `WHO_2022_VA` (`ta` -> `or` -> `kn` -> `bn` -> `mr` -> `ml` -> `gu` -> `hi`).

## Methodology & Source Separation

- **100% Blinded Back-Translation:** Every active `WHO_2022_VA` question label, choice label, hint, constraint message, and guidance note is back-translated blind (English stripped) before comparison, and every corrected item is re-verified with a second blinded back-translation.
- **Strict Source Separation:**
  - `source = machine`: Machine-drafted translations corrected directly in dev DB (`MapInstrumentTranslations`) after DB backup and archived in `<loc>_machine_fixes.json`.
  - `source in ('imported', 'edited')`: Human/site-curated translations left untouched in dev DB; fixes are queued in `<loc>_human_corrections.json` and gated by `apply-corrections` dry-run.
- **Defect Taxonomy:** `CRITICAL_SEMANTIC` | `CLINICAL_VA_CONTEXT` | `MECHANICAL_DEFECT` | `GLOSSARY_REGISTER`.

## 8-Locale Master Comparison Table

| Locale | Language | Ref Items | Missing | Human Pass (%) | Machine Pass (%) | Overall Pre-Fix Pass (%) | Defects (Human / Machine / Total) | Post-Fix Verified | Clinician Check Flags | Artifacts |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | --- |
| `ta` | Tamil | 1,633 | 0 | 719/990 (72.63%) | 550/643 (85.54%) | 1,269/1,633 (77.71%) | 299* / 100* / **399*** | 399/399 (100.0%)* | 0 | [Rationale & Rows](./ta_corrections_and_rationale.md) · [Machine JSON](./ta_machine_fixes.json) · [Human JSON](./ta_human_corrections.json) |
| `or` | Odia | 1,633 | 0 | 687/1,056 (65.06%) | 411/577 (71.23%) | 1,098/1,633 (67.24%) | 369 / 166 / **535** *(588 fixes w/ 53 unifications)* | 588/588 (100.0%) | 0 | [Rationale & Rows](./or_corrections_and_rationale.md) · [Machine JSON](./or_machine_fixes.json) · [Human JSON](./or_human_corrections.json) |
| `kn` | Kannada | 1,633 | 0 | 543/992 (54.74%) | 489/641 (76.29%) | 1,032/1,633 (63.20%) | 449 / 152 / **601** *(624 fixes w/ 23 unifications)* | 624/624 (100.0%) | 0 | [Rationale & Rows](./kn_corrections_and_rationale.md) · [Machine JSON](./kn_machine_fixes.json) · [Human JSON](./kn_human_corrections.json) |
| `bn` | Bengali | 1,633 | 0 | 544/990 (54.95%) | 420/643 (65.32%) | 964/1,633 (59.03%) | 446 / 223 / **669** *(723 fixes w/ 54 alignments)* | 723/723 (100.0%) | **14** | [Rationale & Rows](./bn_corrections_and_rationale.md) · [Machine JSON](./bn_machine_fixes.json) · [Human JSON](./bn_human_corrections.json) |
| `mr` | Marathi | 1,633 | 0 | 593/1,065 (55.68%) | 340/568 (59.86%) | 933/1,633 (57.13%) | 472 / 228 / **700** *(727 fixes w/ 29 alignments)* | 727/727 (100.0%) | **18** | [Rationale & Rows](./mr_corrections_and_rationale.md) · [Machine JSON](./mr_machine_fixes.json) · [Human JSON](./mr_human_corrections.json) |
| `ml` | Malayalam | 1,633 | 0 | 477/990 (48.18%) | 484/643 (75.27%) | 961/1,633 (58.85%) | 513 / 159 / **672** *(696 fixes w/ 25 alignments)* | 696/696 (100.0%) | **20** | [Rationale & Rows](./ml_corrections_and_rationale.md) · [Machine JSON](./ml_machine_fixes.json) · [Human JSON](./ml_human_corrections.json) |
| `gu` | Gujarati | 1,633 | 0 | N/A (0 human rows) | 859/1,633 (52.60%) | 859/1,633 (52.60%) | 0 / 774 / **774** *(817 fixes w/ 49 alignments)* | 817/817 (100.0%) | **29** | [Rationale & Rows](./gu_corrections_and_rationale.md) · [Machine JSON](./gu_machine_fixes.json) · [Human JSON](./gu_human_corrections.json) |
| `hi` | Hindi | 1,633 | 0 | 639/1,105 (57.83%) | 401/528 (75.95%) | 1,040/1,633 (63.69%) | 466 / 127 / **593** *(604 fixes w/ 11 alignments)* | 604/604 (100.0%) | **25** | [Rationale & Rows](./hi_corrections_and_rationale.md) · [Machine JSON](./hi_machine_fixes.json) · [Human JSON](./hi_human_corrections.json) |

*\*Tamil (`ta`) includes `364` primary defects (`271` human / `93` machine) plus `+34` canonical option-set unification rows (`+28` human / `+6` machine) plus `+1` ORS native-script simplification (`+1` machine) = `299` human / `100` machine (`399` total).*

## SEAR 11-Locale Validation Wave (`ne` -> `si` -> `id` -> `th` -> `my` -> `te` -> `pa` -> `as` -> `kok` -> `mai` -> `bho`)

| Locale | Language | Ref Items | Missing | Human Pass (%) | Machine Pass (%) | Overall Pre-Fix Pass (%) | Defects (Human / Machine / Total) | Post-Fix Verified | Clinician Check Flags | Artifacts |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: | --- |
| `ne` | Nepali | 1,633 | 0 | N/A (0 human rows) | 1,187/1,633 (72.69%) | 1,187/1,633 (72.69%) | 0 / 446 / **446** *(453 fixes w/ 9 alignments)* | 455/455 (100.0%) | **32** | [Rationale & Rows](./ne_corrections_and_rationale.md) · [Machine JSON](./ne_machine_fixes.json) · [Human JSON](./ne_human_corrections.json) |
| `si` | Sinhala | 1,633 | 0 | N/A (0 human rows) | 1,249/1,633 (76.48%) | 1,249/1,633 (76.48%) | 0 / 384 / **384** *(399 fixes w/ 20 alignments)* | 404/404 (100.0%) | **32** | [Rationale & Rows](./si_corrections_and_rationale.md) · [Machine JSON](./si_machine_fixes.json) · [Human JSON](./si_human_corrections.json) |
| `id` | Indonesian | 1,633 | 0 | N/A (0 human rows) | 1,306/1,633 (79.98%) | 1,306/1,633 (79.98%) | 0 / 327 / **327** *(330 fixes w/ 6 alignments)* | 330/330 (100.0%) | **44** | [Rationale & Rows](./id_corrections_and_rationale.md) · [Machine JSON](./id_machine_fixes.json) · [Human JSON](./id_human_corrections.json) |
| `th` | Thai | 1,633 | 0 | N/A (0 human rows) | 1,298/1,633 (79.49%) | 1,298/1,633 (79.49%) | 0 / 335 / **335** *(340 fixes w/ 10 alignments)* | 340/340 (100.0%) | **45** | [Rationale & Rows](./th_corrections_and_rationale.md) · [Machine JSON](./th_machine_fixes.json) · [Human JSON](./th_human_corrections.json) |
| `my` | Burmese | 1,633 | 0 | N/A (0 human rows) | 1,073/1,633 (65.71%) | 1,073/1,633 (65.71%) | 0 / 560 / **560** *(594 fixes w/ 37 alignments)* | 594/594 (100.0%) | **103** | [Rationale & Rows](./my_corrections_and_rationale.md) · [Machine JSON](./my_machine_fixes.json) · [Human JSON](./my_human_corrections.json) |
| `te` | Telugu | 1,633 | 0 | N/A (0 human rows) | 1,251/1,633 (76.61%) | 1,251/1,633 (76.61%) | 0 / 382 / **382** *(411 fixes w/ 34 alignments)* | 411/411 (100.0%) | **85** | [Rationale & Rows](./te_corrections_and_rationale.md) · [Machine JSON](./te_machine_fixes.json) · [Human JSON](./te_human_corrections.json) |
| `pa` | Punjabi | 1,633 | 0 | N/A (0 human rows) | 1,252/1,633 (76.67%) | 1,252/1,633 (76.67%) | 0 / 381 / **381** *(384 fixes w/ 7 alignments)* | 384/384 (100.0%) | **97** | [Rationale & Rows](./pa_corrections_and_rationale.md) · [Machine JSON](./pa_machine_fixes.json) · [Human JSON](./pa_human_corrections.json) |
| `as` | Assamese | 1,633 | 0 | N/A (0 human rows) | 962/1,633 (58.91%) | 962/1,633 (58.91%) | 0 / 671 / **671** *(703 fixes w/ 33 alignments)* | 703/703 (100.0%) | **139** | [Rationale & Rows](./as_corrections_and_rationale.md) · [Machine JSON](./as_machine_fixes.json) · [Human JSON](./as_human_corrections.json) |
| `kok` | Konkani | 1,633 | 0 | N/A (0 human rows) | 959/1,633 (58.73%) | 959/1,633 (58.73%) | 0 / 674 / **674** *(722 fixes w/ 54 alignments)* | 722/722 (100.0%) | **155** | [Rationale & Rows](./kok_corrections_and_rationale.md) · [Machine JSON](./kok_machine_fixes.json) · [Human JSON](./kok_human_corrections.json) |
| `mai` | Maithili | 1,633 | 0 | N/A (0 human rows) | 936/1,633 (57.32%) | 936/1,633 (57.32%) | 0 / 697 / **697** *(806 fixes w/ 123 alignments)* | 806/806 (100.0%) | **211** | [Rationale & Rows](./mai_corrections_and_rationale.md) · [Machine JSON](./mai_machine_fixes.json) · [Human JSON](./mai_human_corrections.json) |
| `bho` | Bhojpuri | 1,633 | 0 | N/A (0 human rows) | 896/1,633 (54.87%) | 896/1,633 (54.87%) | 0 / 737 / **737** *(777 fixes w/ 41 alignments)* | 777/777 (100.0%) | **264** | [Rationale & Rows](./bho_corrections_and_rationale.md) · [Machine JSON](./bho_machine_fixes.json) · [Human JSON](./bho_human_corrections.json) |
| **SEAR Total** | **11 Locales** | **17,963** | **0** | **N/A (0 human rows)** | **12,369/17,963 (68.86%)** | **12,369/17,963 (68.86%)** | **0 / 5,594 / 5,594** *(5,919 fixes w/ alignments)* | **5,926/5,926 (100.0%)\*** | **1,207** | **11 / 11 Locales Verified** |

*\*Note: `ne` (`453` fixes / `455` verified) and `si` (`399` fixes / `404` verified) include unchanged anchor rows in their post-fix verified counts (`5,926` total across the 11 SEAR locales); `bho` modified `736` of `737` pre-fix discrepancies plus `41` alignment/Round-2 rows (`1` discrepancy `choice|select_18/on_route_to_hospital_or_facility|label` already held the canonical string) and verified all `777` modified rows plus `81` unchanged anchors (`858` blinded post-fix items total) as `1,633 / 1,633 (100.0%)` clean.*
