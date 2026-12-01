# Tutorial

## 1. Understand the contract

An order in this exercise has an identifier, an amount, and a status. We assume there is at least one order per delivery, IDs are present and distinct, amounts are present and at least 0.01, and statuses belong to `paid` or `pending`. These are illustrative business decisions rather than universal rules for commerce.

Read `data/orders.csv` before running. There are four records. Predict whether each rule passes. In particular, uniqueness applies within this batch, not across earlier deliveries.

## 2. Check the environment

Run commands from the project root. The learner has already installed dependencies in `.venv`:

```bash
.venv/bin/python -c "import great_expectations as gx, pandas as pd; print(gx.__version__, pd.__version__)"
```

The verified versions are 1.25.0 and 3.1.2. If creating a fresh environment, use the README's setup commands yourself. A missing-module exception indicates an environment problem rather than a failed Expectation.

## 3. Run and inspect

```bash
.venv/bin/python validate.py
```

Expect six `PASS` lines and `PASS: 6/6 expectations; 4 rows`. Read `artifacts/validation.json`; `success` is true, `statistics` summarizes checks, and `results` contains each assertion and its measured outcome. These statistics count Expectations, not the proportion of business records that are correct.

Read `validate.py` in the same conceptual order: read CSV → create context → define source, asset, and batch → register suite → bind validation → run with the DataFrame → export result. Registering these objects in memory allows GX to resolve the associations used by the Validation Definition. The DataFrame is supplied at runtime, so the same rules can validate another input file.

## 4. Change one value

After the baseline creates `artifacts/`, create a separate input:

```bash
.venv/bin/python - <<'PYCODE'
from pathlib import Path
text = Path('data/orders.csv').read_text()
Path('artifacts/orders-invalid.csv').write_text(text.replace('1001,12.50,paid', '1001,-12.50,paid'))
PYCODE
.venv/bin/python validate.py --data artifacts/orders-invalid.csv --output artifacts/invalid.json
echo $?
```

The only change is 12.50 becoming -12.50. Predict five passing Expectations and one failed range assertion. The observed summary should be `FAIL: 5/6 expectations; 4 rows`; the shell prints `1`. In the failed result entry, `unexpected_count` is 1 and `partial_unexpected_list` includes -12.5. A partial list is a diagnostic sample, not a guarantee of an exhaustive error export.

## 5. Observe recovery

```bash
.venv/bin/python validate.py
```

This reloads the unchanged baseline and passes again. No process remains running. The invalid input and its report remain available for comparison. The experiment demonstrates that changing the data changes the result while the suite stays fixed.

## 6. Relate the exercise to a pipeline

In a larger workflow, the incoming file could be a new daily delivery. A caller could use this script's nonzero exit status to stop a downstream step. Persistent contexts, Checkpoints, Actions, Data Docs, and scheduling are broader possibilities described in the [official workflow overview](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/); they are illustrative extensions and are not deployed or verified here.

## Verification record

Verified locally on December 1, 2026 with Python 3.13.5, GX 1.25.0, and pandas 3.1.2:

- Baseline: four rows; six of six Expectations passed; exit 0.
- Single negative amount: five of six passed; range check reported one unexpected value, -12.5; exit 1.
- Baseline rerun: six of six passed; exit 0.
- Additional contract checks: a missing amount, duplicate ID, unknown status, and empty batch each produced a failed suite and exit 1.

The exact installed Python packages are recorded in `requirements-observed.txt`. This is an environment snapshot, not a portability guarantee or evidence of a fresh installation. No additional packages were installed during building. Fresh-environment installation and other execution engines were not tested.
