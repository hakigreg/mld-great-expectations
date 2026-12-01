# Bad practices

## Calling a successful load “validated”

A parser checks whether data can be read; it cannot decide whether a negative sale amount is allowed. Likewise, a script exiting normally is insufficient if it ignores `result.success`. This Lab explicitly evaluates the suite outcome and exits 1 on a completed but failed validation. A caller must still use that exit status to gate any later operation.

## Assuming a green suite proves correctness

A record can satisfy every selected assertion and still contain the wrong customer or price. GX validates what you specify. Describe the coverage of your suite and add checks based on actual consumer risks. Do not infer full reconciliation, referential integrity, or global uniqueness from this Lab's six checks.

## Letting nulls or empty batches hide problems

Range checks do not establish that values are present, and uniqueness does not establish completeness. A batch with no records may satisfy value assertions without delivering useful data. Add explicit completeness and row-count requirements when the contract demands them. The Lab includes a separate amount non-null assertion and a minimum of one row for this reason.

## Relaxing rules until everything passes

Widening a positive-sale range to include negatives merely to remove a failure changes the contract. Raising a tolerance after every incident can normalize a broken ingestion process. First determine whether the data or the requirement is wrong, then review the change with the relevant owner. The exercise changes the input while keeping the suite fixed so the observed failure has a clear explanation.

Similarly, a set of statuses learned automatically from each incoming batch cannot flag a newly introduced invalid status. Use an agreed vocabulary; review legitimate vocabulary changes explicitly.

## Validating the wrong scope

Daily uniqueness does not imply uniqueness across all history. A sample that passes is not proof that the whole delivery passes. State the batch boundary and align it with the requirement. The Lab checks the full loaded CSV but has no connection to previous CSVs. Do not describe it as an enterprise-wide duplicate detector.

## Mixing incompatible examples and hiding runtime errors

Older tutorials can use `context.sources`, older validator workflows, or CLI setup commands that differ from GX 1.x. Combining snippets without checking versions creates confusing configuration failures. Use the pinned environment and current documentation. Avoid catching every exception and reporting “bad data”: an unreadable file, missing column, or engine error is a different failure category requiring investigation.

The Lab leaves operational exceptions visible. Its concise pass/fail output applies to completed validations; it is not a general-purpose error classification system.

## Treating diagnostic samples as a full error report

A partial unexpected list is intended to help diagnose failures; it need not contain every invalid row. Counting only listed values can understate the problem. Read the aggregate metrics, then choose a suitable detailed retrieval workflow if necessary. Also avoid publishing reports containing sensitive unexpected values without considering access and retention.

## Expecting validation to repair or schedule itself

An assertion does not remove invalid rows or retry a delivery. Even a Checkpoint with Actions requires an operational policy and a trigger. Keep detection, remediation decisions, and scheduling understandable. This Lab stops after reporting and provides a manual recovery run; automatic remediation is outside its scope.

References: [GX components and responsibilities](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/) and [validation documentation](https://docs.greatexpectations.io/docs/core/run_validations/).
