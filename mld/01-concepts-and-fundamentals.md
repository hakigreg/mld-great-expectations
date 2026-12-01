# Concepts and fundamentals

## Why validate data?

A successful CSV read says little about whether its contents make sense. A negative order amount can be valid numeric data yet violate the business definition of an order. Great Expectations (GX) lets you describe such assumptions as executable assertions and evaluate them against data. GX Core is a Python library; using it locally does not require a server.

An **Expectation** is one assertion, such as “order identifiers must be unique.” Some Expectations examine each value, others examine a whole table or an aggregate. A range rule and a completeness rule answer different questions: a range may be evaluated only on non-missing values, so it cannot replace an explicit non-null assertion. A valid technical rule also needs a business definition: this Lab assumes sales with positive amounts, while a refunds dataset might legitimately contain negatives.

An **Expectation Suite** groups related assertions into a named contract. It makes multiple checks reusable across batches. A suite expresses chosen properties, not a complete specification of truth. This Lab's six rules cannot detect a plausible but incorrectly billed price, nor do they check every possible schema change.

## How the components fit

A **Data Context** provides access to GX configuration and workflow objects. Context choice determines where GX metadata lives. An ephemeral context is suitable for a short, code-defined experiment; a file context can retain project metadata across sessions. This Lab explicitly creates an ephemeral context to make every run independent. The JSON export is ordinary application output, separate from persistence of GX configuration.

A **Data Source** describes how GX accesses data through an execution engine. Here pandas holds an in-memory DataFrame. A **Data Asset** names a logical collection within that source, here orders. A **Batch Definition** specifies which records form one validation unit. A **Batch** is the actual data selected at runtime. The entire DataFrame is one batch in this Lab. In a daily ingestion workflow, each day's data might instead form a separate batch; the choice determines what uniqueness and row-count assertions mean.

A **Validation Definition** connects a Batch Definition with an Expectation Suite. Running it with this invocation's DataFrame evaluates the contract. Its **Validation Result** contains overall success, per-Expectation outcomes, statistics, and diagnostic metrics. This Lab writes that native result to JSON and returns exit code 1 when the suite fails. The exit code is an explicit decision in our script, enabling a caller to act on the result.

## Typical workflow and larger deployments

Start with a specific data consumer and its assumptions. Connect to representative data, define a few meaningful Expectations, run them, inspect failures, and refine rules with domain knowledge. Reapply the suite to subsequent batches. The Lab follows this cycle by validating an order batch, changing an amount, and validating again.

Beyond this Lab, a **Checkpoint** can run Validation Definitions and invoke **Actions** that process results. **Data Docs** provide readable representations of suites and validation results. These help teams review contracts and outcomes, but neither adds missing business rules automatically. An external scheduler or pipeline determines when validation happens and what failure means operationally.

## Boundaries and trade-offs

Validation detects violations; it does not repair records or decide whether to quarantine an entire delivery. Pandas needs data that fits available memory. Other engines and storage connections have their own configuration, performance characteristics, and supported behavior. A tiny local demonstration is not evidence of warehouse-scale performance.

A batch can pass despite errors outside the validated sample or outside the selected rules. Thresholds such as `mostly` can allow a fraction of nonconforming values for supported Expectations, but should reflect an explicit tolerance. Averages and percentages also hide small groups; checks should match the consumer's actual risks. This Lab uses strict default success criteria rather than a tolerance.

Sources: [GX component overview](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/), [Expectations and suites](https://docs.greatexpectations.io/docs/core/define_expectations/), and [validation workflow](https://docs.greatexpectations.io/docs/core/run_validations/).
