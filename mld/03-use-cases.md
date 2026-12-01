# Use cases

GX is useful when data consumers have assumptions that can be evaluated against a batch. The following scenarios explain where those checks help and where they stop. Only the local order-file example is implemented here.

## File delivery contracts

A partner delivers daily orders. Missing IDs, duplicate rows, or negative sale amounts can corrupt downstream reporting even if the file loads. A suite makes the delivery requirements executable and gives a repeatable acceptance check. This Lab implements that core behavior on one small CSV.

A failed batch still needs a decision: reject it, quarantine affected records, or accept it with an explicit exception. GX results inform that policy; validation alone does not implement a recovery workflow. Checking a pandas DataFrame also presupposes that parsing succeeded. Broken CSV syntax may fail before GX can run.

## Warehouse transformation checks

After a transformation builds a reporting table, assertions can check required columns, valid categories, completeness, and expected volume. These identify regressions such as a join multiplying rows or a filter removing a delivery. A database-backed source can let the engine calculate metrics closer to stored data.

The rule's scope matters: a daily partition's IDs can be unique while the complete table contains duplicates across days. Query cost and supported Expectations must be assessed for the chosen engine. This Lab's whole-DataFrame batch illustrates the scope issue without demonstrating SQL connectivity.

## Reference data and domain rules

A status column should contain an agreed vocabulary. A set-membership Expectation makes unexpected new statuses visible when an upstream system changes. This is the pattern used by the Lab's `paid` and `pending` rule.

A vocabulary changes over time. Treat additions as reviewed contract changes rather than silently replacing the allowed set with whatever values appear in the latest delivery. A static set is convenient for a small domain; a large changing reference table may require a different design.

## Machine learning input checks

A model may require complete features, valid numeric ranges, and consistent categories. Applying a suite before training or scoring can reveal missing features or impossible values early. Separate training and inference assumptions when their distributions or requirements differ.

These checks do not establish fairness, model quality, or absence of distribution drift. Even a feature distribution check needs appropriate baselines and thresholds. The Lab's amount range teaches a basic feature constraint; no model or statistical drift detector is included.

## Data migration and operational review

During a migration, explicit checks on counts, nulls, and key properties can expose accidental truncation or type conversion. A result history can help teams explain why a batch was accepted. Data Docs and persistent results are useful options for shared review.

A matching row count does not prove row-by-row equality, and a successful suite only establishes its selected assertions. Migration reconciliation may require direct comparisons in addition to GX. This Lab exports one result per output path; it does not maintain an audit history or verify migrations.

See the [official component and workflow overview](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/) for the GX building blocks behind these broader examples.
