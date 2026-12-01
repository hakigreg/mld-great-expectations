# Great Expectations: a Minimum Lab Deployment

Learn how GX Core turns data assumptions into executable checks. This local Python Lab reads four orders from CSV, builds an Expectation Suite, runs a Validation Definition, and writes a JSON Validation Result. Change one amount to a negative number to observe a failed data contract.

## Prerequisites and setup

Verified environment: Python 3.13.5, Great Expectations 1.25.0, pandas 3.1.2. No Docker, credentials, database, or GX Cloud is required. Dependencies were installed by the learner. Run from this project directory.

For a fresh environment, install the prerequisites yourself:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

`requirements.txt` pins direct dependencies; it is not a full transitive lock. Existing installations need no setup command. Validation reads local data and requires no remote data service.

## Run

```bash
.venv/bin/python validate.py
```

Expected summary: `PASS: 6/6 expectations; 4 rows`, exit code 0. Open `artifacts/validation.json` to inspect the native GX report. Each run overwrites that output unless you specify `--output`.

The suite requires at least one row, non-null and unique order IDs, non-null amounts of at least 0.01, and status values in `paid` or `pending`. Passing means these rules passed for this batch; it does not prove every business rule is satisfied.

## Exercise: run → change → observe

1. Run the baseline command above.
2. Change only the first order's amount in a separate CSV:

```bash
.venv/bin/python - <<'PYCODE'
from pathlib import Path
text = Path('data/orders.csv').read_text()
Path('artifacts/orders-invalid.csv').write_text(text.replace('1001,12.50,paid', '1001,-12.50,paid'))
PYCODE
.venv/bin/python validate.py --data artifacts/orders-invalid.csv --output artifacts/invalid.json
echo $?
```

Predict the result before running: the amount range fails while the other five Expectations pass. Observe `FAIL: 5/6 expectations; 4 rows` and exit code `1`. This is an expected validation failure, not an installation failure. In `artifacts/invalid.json`, inspect the failed entry's `result.unexpected_count` (1) and `partial_unexpected_list` (-12.5).

3. Run the original command again to observe recovery: `PASS: 6/6 expectations; 4 rows`. The source CSV remains valid.

## Stop and reset

There is no background service: each invocation stops on completion. Use Ctrl-C to interrupt a run. To reset the exercise, rerun its copy command; all generated outputs are under ignored `artifacts/`. No cleanup command is required.

## Essential files and learning guide

- `validate.py`: GX configuration, six Expectations, validation, JSON output, and exit status.
- `data/orders.csv`: the baseline batch; `requirements.txt`: direct dependency versions.
- [Concepts and fundamentals](mld/01-concepts-and-fundamentals.md)
- [Tutorial](mld/02-tutorial.md)
- [Use cases](mld/03-use-cases.md)
- [Essential links](mld/04-essential-links.md)
- [GitHub repositories](mld/05-github-repositories.md)
- [Best practices](mld/06-best-practices.md)
- [Bad practices](mld/07-bad-practices.md)
- [Next iterations](mld/08-next-iterations.md)

## Verification

See [the tutorial's verification record](mld/02-tutorial.md#verification-record) for actual checks. The context is ephemeral: GX metadata is rebuilt each run, while the explicitly exported JSON remains on disk. Checkpoints, Data Docs, persistent stores, scheduling, and other execution engines are learning topics, not implemented Lab features.
