# Staging age repair (follow-up to digitva-5pcu5, wo5e, rdo6)

Status: owner chose force-rerun for Set A (2026-12-12). Writer building the
command on dev; coder re-check scope still open.

## Targets (staging, counted 2026-12-10; recount pending `aws login`)

- Set A, 13 submissions: the active SmartVA result has the wrong age group
  (12 neonates with days > 0 read as 0, 1 child in days), all ODK, at MP01,
  ND01, RJ01, each with an active final COD.
- Set B, 12 children: `va_submissions.va_deceased_age_normalized_days` is 0
  (rdo6 pattern), at MP01, ND01, RJ01, ML01, O003. Stored age decides the age
  group in the ICD coding policy (`icd_coding_policy.py:52`), COD buckets,
  dashboards and the analytics MV, so these read as neonates there.
- The recount writes `private/age_repair_targets_<date>.csv` (ids only): sid,
  site, workflow state, final COD status, SmartVA group now vs expected,
  stored vs recomputed age, set.

## Facts from the code (2026-12-12)

- SmartVA reads the raw payload, not the stored age
  (`va_smartva_02_prepdata.py:146-151`). Set A needs a regenerate; Set B
  needs only the four stored age columns.
- Regenerate refuses protected states (`coder_finalized`,
  `reviewer_eligible`, `reviewer_coding_in_progress`, `reviewer_finalized`,
  `finalized_upstream_changed`, plus `consent_refused`) unless `force=True`.
  Policy allows force for admins only
  (`docs/policy/smartva-generation-policy.md` 249-251). Regenerate
  deactivates the old result (kept, audited `va_smartva_replaced_by_regeneration`)
  and never touches the final COD, assignments or workflow state; a failed
  run keeps the old result active.
- No existing command recomputes stored age or regenerates a list.
  `apply_payload_to_submission_summary` must not be used: it also rewrites
  consent, language and categories and clears the sync issue.

## Proposed command

`flask repair age-and-smartva --sids-file <csv> [--apply --actor <admin email>]`

- Dry run by default; explicit sid list only (never "everything that
  differs": dev shows 16 diffs incl. 5 adults with NaN).
- Age: `normalize_who_2022_age(joined active payload)`; write only the four
  age columns; refuse to write null or NaN over a stored value; audit
  `va_age_normalization_repaired` (ids only).
- SmartVA (Set A): `generate_for_submission(sid, regenerate=True,
  force=<owner choice>, requested_by=(admin))`; report failed runs.
- Before-values saved to `private/`; one analytics MV refresh at the end.
- Output: per sid, old vs new age group, old vs new SmartVA top cause, and
  whether the final COD's code is still allowed for the new age group.
- Rehearse on dev first (7 stale SmartVA results, 16 age diffs) and prove a
  regenerate changes the group. Reviewer LAND, full suite, verified staging
  backup, apply through the Committer on the owner's go.

## Owner choices

1. DECIDED 2026-12-12: force-regenerate Set A in place (admin, audited).
2. Coder re-check: for which sids (A, B or both, or only where the SmartVA
   top cause or the age group changes the final COD's validity), and who is
   told.
