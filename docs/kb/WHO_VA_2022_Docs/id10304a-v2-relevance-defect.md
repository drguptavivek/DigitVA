---
title: "WHO V2.0 defect — Id10304_a relevance is unsatisfiable"
doc_type: reference
status: active
owner: DigitVA Data Collection
last_updated: 2026-12-09
---

# WHO V2.0 defect — `Id10304_a` relevance is unsatisfiable

> **Resolved upstream (recorded 2026-12-09).** WHO's November 2026 release,
> `WHOVA2022_XLS_form_for_ODK_nov2026.xlsx` (version `2026111301`, sha256
> `9ec1f11c8f60`), restores V1.1's condition `selected(${Id10304},'yes')` for
> `Id10304_a`. `tooling/who-va-2022/check-id10304a-relevance.py` reports it
> `OK` (V1.1 rule). The same release also changes `Id10304`'s own relevance to
> `selected(${Id10334},'yes') or selected(${Id10305},'yes')`, which the owner
> decided to adopt (`digitva-lakv`). See *Status* below.

WHO's multilingual release, `2022whova_xls_form_for_odk_multilingual.xlsx`
(form title *2022 WHO Verbal Autopsy instrument V2.0*, version `2026081401`,
sha256 `05e123884c04`), makes `Id10304_a` unreachable. The change is an
upstream authoring defect, not a revision of clinical intent, and it is the
reason decision E7/E8 (`digitva-13x`) cannot adopt V2.0 verbatim.

**Every deployed DigitVA form is unaffected.** See *Deployed forms* below.

![Routing to Id10304_a under V1.1 and V2.0](id10304a-flow.png)

## The change

`Id10304_a` — "Did she faint when she had the sharp abdominal pain?"
(`survey` row 386 in both workbooks) is the fainting question for suspected
ruptured ectopic pregnancy; its own guidance distinguishes fainting from the
dizziness common in normal pregnancy.

| Release | `relevant` |
| --- | --- |
| V1.1 `2023072701` | `selected(${Id10304},'yes')` |
| V2.0 `2026081401` | `selected(${Id10334},'yes') and selected(${Id10305},'yes')` |

## Why it cannot fire

`Id10334` ("Did she have a pregnancy that ended in an abortion or miscarriage
within 6 weeks before her death?", row 381) carries this relevance, unchanged
between the two releases:

```
not(selected(${Id10312}, 'yes')) and not(selected(${Id10305}, 'yes')) and
not(selected(${Id10299}, 'yes') and ${ageInYears2}>49) and
not(selected(${Id10306}, 'yes')) and not(selected(${Id10313}, 'yes'))
```

`Id10334` is therefore asked **only when `Id10305` is not "yes"**. V2.0's rule
requires `Id10305` to *be* "yes". The two conjuncts are mutually exclusive: in
any state where `Id10305` = "yes", `Id10334` is irrelevant and holds no value,
so `selected(${Id10334},'yes')` is false.

The failure is silent. The form validates, deploys and runs normally; the
omission surfaces only as a uniformly empty field, which a cause-of-death
algorithm or physician reviewer reads as absent rather than negative.

## Reproduction

Enumerated with this repo's own `app/services/xform_expression_evaluator`
over all 5^7 combinations of the seven questions involved, across
`yes` / `no` / `dk` / `ref` / unanswered, discarding states in which `Id10334`
holds a value while its own relevance is false:

```
coherent states examined:            41225
V1.1 rule reaches Id10304_a in:       8245
V2.0 rule reaches Id10304_a in:          0
```

```python
import itertools
from app.services.xform_expression_evaluator import (
    evaluate_expression, parse_expression, as_boolean,
)

REL_334 = ("not(selected(${Id10312}, 'yes')) and not(selected(${Id10305}, 'yes')) and "
           "not(selected(${Id10299}, 'yes') and ${ageInYears2}>49)   and "
           "not(selected(${Id10306}, 'yes')) and not(selected(${Id10313}, 'yes'))")
AST334 = parse_expression(REL_334)
A11 = parse_expression("selected(${Id10304},'yes')")
A20 = parse_expression("selected(${Id10334},'yes') and selected(${Id10305},'yes')")

VALS = ["yes", "no", "dk", "ref", ""]
names = ["Id10312", "Id10305", "Id10299", "Id10306", "Id10313", "Id10334", "Id10304"]

total = v11 = v20 = 0
for combo in itertools.product(VALS, repeat=len(names)):
    data = dict(zip(names, combo)) | {"ageInYears2": 30}
    # The form's own invariant: Id10334 holds a value only when it is relevant.
    if not as_boolean(evaluate_expression(AST334, data)) and data["Id10334"] != "":
        continue
    total += 1
    v11 += as_boolean(evaluate_expression(A11, data))
    v20 += as_boolean(evaluate_expression(A20, data))
print(total, v11, v20)
```

The only states satisfying V2.0's rule (3,125 of the unfiltered 78,125) are
those where a previously entered `Id10334` answer persists after `Id10305` is
changed to "yes". ODK clears answers that become irrelevant, and DigitVA
strips irrelevant answers at final submit, so those states do not reach
storage.

## Deployed forms

All ten project workbooks in this directory were downloaded from their ODK
Central deployments, so this is a check of what is live, not of a reference
copy. Each carries the **V1.1** rule, and the full eight-question relevance
neighbourhood (`Id10304_a`, `Id10304`, `Id10334`, `Id10305`, `Id10299`,
`Id10306`, `Id10312`, `Id10313`) is byte-identical to `whova2022_xls_form_for_odk.xlsx`:

`JIPMER_DS`, `KA01_DS`, `KEM_VAADU`, `KL01_DS`, `ML01_ICMRVA`, `ND01_ICMRVA`,
`OD01_ICMRVA`, `PY01_ICMRVA`, `RJ01_ICMRVA`, `TR01_DS`.

The shipped instrument bundle also carries the V1.1 rule, so no change is
needed to remain correct.

Collected data is consistent with the mutual exclusivity. Across 8,237
submissions with an active payload version:

| | count |
| --- | --- |
| reach `Id10305` | 2,523, of which 9 answered "yes" |
| reach `Id10334` | 2,507, of which 0 answered "yes" |
| both `Id10334` = "yes" and `Id10305` = "yes" | 0 |

Read this as corroboration only. `Id10304` = "yes" never occurred in this
dataset, so `Id10304_a` was rare under V1.1 here too, and the field data
cannot quantify what V2.0 would cost. The structural argument above is the
evidence.

## A second defect in the same release

Auditing V2.0 for changes of this same class -- metadata disagreeing with the
form's own logic -- turned up one more, reported separately as
[SwissTPH/WHO-VA#95](https://github.com/SwissTPH/WHO-VA/issues/95).

`Id10230` ("Did (s)he have an ulcer on the foot?", `survey` row 289) has its
`agegroup` narrowed from `C_A` to `a`: adult-only, and the only lowercase value
among the 508 rows that carry one. The restriction is clinically arguable --
the question's guidance names "the elderly and in diabetics" -- but it reached
one cell and neither of the two places that govern behaviour. Its own relevance
still reads `selected(${isChild}, '1') or selected(${isAdult}, '1')`, its five
follow-up rows (`Id10231`, `Id10232_units`, `Id10232_a`, `Id10232_b`,
`Id10232`) are all still `C_A`, and the sibling `Id10227` is `C_A` with
identical relevance.

Unlike `Id10304_a` this costs no interview a question: nothing in DigitVA
branches on `ageGroup`, and relevance does the real age gating. DigitVA keeps
`C_A` as a recorded `DEVIATION` -- wider beats narrower, because an extra
question costs a question while a missing one loses the observation. See
`docs/policy/va-form-project-configuration.md`.

The same audit found V2.0 **fixing** V1.1's only agegroup/relevance
contradiction: `Id10191` ("Was there blood in the vomit?", row 242) was marked
`N` while its relevance carries `${isNeonatal} != '1'`. V2.0 makes it `C_A`.
After both changes V2.0 has no agegroup/relevance contradictions left -- only
the single non-canonical value above.

### WHO's reply on #95

WHO replied 2026-09-21: they were already aware, and `agegroup` "is not used to
filter any question. Its only used as a internal marker" with no impact on the
flow. That confirms what this audit had already found on DigitVA's side --
nothing branches on `ageGroup`, and relevance does the real age gating -- so the
`a` value is inert in WHO's tooling as well as ours.

The reply addresses #95 only. It says nothing about `Id10304_a` (#94), which is
the defect that actually removes a question from interviews.

## Status

Reported to WHO by the owner on **2026-09-20** and filed upstream as
[SwissTPH/WHO-VA#94](https://github.com/SwissTPH/WHO-VA/issues/94).

**Resolved by WHO in release `2026111301` (November 2026), recorded
2026-12-09.** The fix restores V1.1's condition, `selected(${Id10304},'yes')`,
exactly, so the V1.1 analysis above still holds and nothing had to be
re-derived. Keeping V1.1's `Id10304_a` condition is therefore no longer a
`DEVIATION` from the current WHO release.

The same release also changes the relevance of `Id10304` itself, the question
`Id10304_a` follows. The long V1.1/V2.0 condition (on `Id10314`, `Id10306`,
`Id10308`, `Id10310`, `Id10313`, and not `Id10077_a` = `less`) becomes
`selected(${Id10334},'yes') or selected(${Id10305},'yes')`. In effect this
moves the V2.0 condition up a question and makes it an "or". This is a
change in routing, not a defect fix. The owner decided to adopt it
(`digitva-lakv`). Until that ships, every deployed form and the instrument
bundle keep the V1.1 `Id10304` condition.

The other changes in `2026111301` are: `Id10230` `agegroup` goes back to
`C_A` (WHO's fix for #95), and `Id10077_a`'s type loses a doubled space.

Re-check any newly released workbook with:

```
uv run tooling/who-va-2022/check-id10304a-relevance.py [workbook-dir]
```

It exits 0 when every workbook can ask `Id10304_a`, 1 when one cannot, and 2
when one carries a rule the analysis does not cover -- so a future WHO release
that changes this logic again, or that moves `Id10334`'s relevance, reports
`UNKNOWN` rather than a false all-clear.

It is deliberately free of any dependency on this repository, so the same file
is what goes to WHO as the reproducible test case: it declares `openpyxl` in a
PEP 723 header, needs no checkout, no configuration and no application code,
and runs anywhere `uv` does. It writes `id10304a-states-v1.1.csv` and
`id10304a-states-v2.0.csv`, each holding all 78,125 states with that release's
reachability, so every figure above can be recomputed from the files instead of
taken on trust.

An earlier version cross-checked its hand-written predicates against
`app/services/xform_expression_evaluator`, the evaluator this application
judges submissions with. That agreed on all twelve workbooks (8,245 states
under V1.1, 0 under V2.0), which is recorded here because the check was worth
running once; it was then dropped rather than kept, because a script whose
value is that it runs anywhere should not carry an import of this application.
A self-check on the expected counts guards the logic instead.
