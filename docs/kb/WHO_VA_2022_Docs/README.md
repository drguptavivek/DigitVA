---
title: WHO 2022 VA reference forms and deployed project workbooks
doc_type: reference
status: active
owner: DigitVA Data Collection
last_updated: 2026-12-09
---

# WHO 2022 VA reference forms and deployed project workbooks

Reference material for the web questionnaire (decision E8 in
`docs/planning/va-data-collection-plan.md`: reference material comes from
ODK Central's deployed definitions). The instrument is built only from the
curated reference form; the deployed project workbooks supply **translation
overlays** and cross-checks, never structure. Which workbook is the source
for each language is policy, recorded in
`docs/policy/va-form-project-configuration.md` ("Translation sources");
this README only inventories the files.

Downloaded from the projects' ODK Central deployments by the owner on
2026-09-19 (the reference form on 2026-09-17; the WHO multilingual V2.0 form on 2026-09-19; the WHO November 2026 release added 2026-12-09). No respondent data; XLSForm
definitions only. `sha256` is the first twelve hex characters.

| File | ODK form id | Version | Title | Label languages | sha256 |
| --- | --- | --- | --- | --- | --- |
| `whova2022_xls_form_for_odk.xlsx` | `va_who_2022` | `2023072701` | 2022 WHO Verbal Autopsy instrument V1.1 (reference) | en, fr | `50b019ff163e` |
| `2022whova_xls_form_for_odk_multilingual.xlsx` | `va_who_2022` | `2026081401` | 2022 WHO Verbal Autopsy instrument V2.0 (WHO multilingual release; translation source only) | en, fr, pt, ar, sw, es | `05e123884c04` |
| `WHOVA2022_XLS_form_for_ODK_nov2026.xlsx` | `va_who_2022` | `2026111301` | 2022 WHO Verbal Autopsy instrument V2.0 (WHO November 2026 release; same title as `2026081401`). Changes from `2026081401`: `Id10304_a` relevance back to V1.1 `selected(${Id10304},'yes')` (fixes #94); `Id10304` relevance now `selected(${Id10334},'yes') or selected(${Id10305},'yes')` (new routing; owner adopts, `digitva-lakv`); `Id10230` agegroup `a` -> `C_A` (fixes #95); `Id10077_a` type whitespace only. No choices or translations changed | en, fr, pt, ar, sw, es | `9ec1f11c8f60` |
| `ND01_ICMRVA_WHOVA2022.xlsx` | `ND01_ICMRVA_WHOVA2022` | `ND01_ICMRVA_WHOVA2022_20251203` | (ND01 ICMR VA) 2022 WHO Verbal Autopsy Instrument V1.1; the most commonly deployed ICMR form, carries the DigitVA layer fields | en, hi | `ce79eb39eed9` |
| `RJ01_ICMRVA_WHOVA2022.xlsx` | `RJ01_ICMRVA_WHOVA2022` | `RJ01_ICMRVA_WHOVA2022_20251203` | (RJ01 ICMR VA) 2022 WHO Verbal Autopsy Instrument V1.1 | en, hi | `3519fc20295a` |
| `KA01_DS_WHOVA2022.xlsx` | `KA01_DS_WHOVA2022` | `KA01_DS_WHOVA2022_20250726` | (KA01) 2022 WHO Verbal Autopsy Instrument V1.1 | en, hi, kn, mr | `dee58c3d9828` |
| `KEM_VAADU_WHOVA2022.xlsx` | `KEM_VAADU_WHOVA2022` | `KEM_VAADU_WHOVA2022_V2.2` | KEM VAADU 2022 WHO Verbal Autopsy Instrument V2.2 | en, hi, mr | `d826bc0e18b6` |
| `JIPMER_DS_WHOVA2022.xlsx` | `JIPMER_DS_WHOVA2022` | `JIPMER_DS_WHOVA2022_V1.1` | (JIPMER) 2022 WHO Verbal Autopsy Instrument V1.1 | en, ta | `d139c436b1d4` |
| `PY01_ICMRVA_WHOVA2022.xlsx` | `PY01_ICMRVA_WHOVA2022` | `PY01_ICMRVA_WHOVA2022_20251203` | (PY01 ICMR VA) 2022 WHO Verbal Autopsy Instrument V1.1 | en, ta | `4c5b78a7ae1c` |
| `KL01_DS_WHOVA2022.xlsx` | `KL01_DS_WHOVA2022` | `KL01_DS_WHOVA2022_20250625` | (KL01) 2022 WHO Verbal Autopsy Instrument V1.1 | en, ml | `048962e3491a` |
| `ML01_ICMRVA_WHOVA2022.xlsx` | `ML01_ICMRVA_WHOVA2022` | `ML01_ICMRVA_WHOVA2022_20251203` | (ML01 ICMR VA) 2022 WHO Verbal Autopsy Instrument V1.1 | en, kha | `146a78a500bf` |
| `OD01_ICMRVA_WHOVA2022.xlsx` | `OD01_ICMRVA_WHOVA2022` | `OD01_ICMRVA_WHOVA2022_20251203` | (OD01 ICMR VA) 2022 WHO Verbal Autopsy Instrument V1.1 | en, or | `544ba5cf77d2` |
| `TR01_DS_WHOVA2022.xlsx` | `TR01_DS_WHOVA2022` | `TR01_DS_WHOVA2022_20250526` | (TR01) 2022 WHO Verbal Autopsy Instrument V1.1 | bn, en | `73855b494355` |

Locale codes here are the XLSForm `label::Name (code)` codes and are the
instrument's locale axis. They are not `mas_languages` codes (`kha` here is
`khasi` there); nothing maps between the two.

## Known upstream defect in V2.0

The WHO multilingual V2.0 release makes `Id10304_a` (ruptured-ectopic
fainting question) unreachable: its `relevant` requires `Id10334` and
`Id10305` to both be "yes", which the form's own logic forbids. All ten
deployed project workbooks above carry the correct V1.1 rule and are
unaffected. Analysis, diagram and reproduction:
`id10304a-v2-relevance-defect.md`, with a re-check for future releases at
`tooling/who-va-2022/check-id10304a-relevance.py`. Reported to WHO 2026-09-20 as
[SwissTPH/WHO-VA#94](https://github.com/SwissTPH/WHO-VA/issues/94); WHO's
November 2026 release (`2026111301`, above) restores the V1.1 rule, so the
defect is resolved upstream (recorded 2026-12-09). A second, lesser defect in the same
release -- `Id10230`'s `agegroup` narrowed to `a` in isolation from its own
relevance and its follow-up chain -- is
[SwissTPH/WHO-VA#95](https://github.com/SwissTPH/WHO-VA/issues/95), covered in
the same document and also fixed in `2026111301`.

## `Id10365` birth-size constraint (dropped)

WHO's `Id10365` constraint refuses "not small" and "not large" together, which
is a normal-size baby on the no-health-card path. All ten deployed workbooks
above already drop it; DigitVA drops it in web and ODK and keeps every other
WHO check (owner, 2026-10-06). Flow tree, relevance and reasoning:
`id10365-birth-size-flow.md`; to report to WHO as `digitva-0lf7`.

## Interviewer training lessons

- `odk-training-date-of-birth.md`: year-only birth dates keyed as
  1 January (Id10020 / Id10021), with dev evidence by age and site.

The PDFs in this folder are the WHO manuals the forms implement.
