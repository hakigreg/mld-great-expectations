# Best practices

## Begin with a consumer's assumptions

A useful Expectation protects a meaningful decision. Ask what an order report needs, then define the rule precisely: IDs must be present and unique within a delivery, amounts must represent positive sales, and statuses must be understood by downstream logic. Document exceptions, such as refunds, before selecting thresholds. This avoids treating arbitrary observed properties as business requirements.

Build a small suite first. Each failure should have a plausible owner and response. A rule nobody understands or acts on adds noise. The Lab's six checks make a compact contract whose failures can be explained individually.

## Separate dimensions of quality

Completeness, validity, uniqueness, and volume answer distinct questions. A numeric range is not a substitute for non-null validation. Unique keys can still be missing; an empty delivery can make value-level checks uninformative. Combine checks deliberately rather than assuming one implies the rest. This Lab separately checks ID nulls and uniqueness, amount nulls and range, and minimum batch size.

Use exact assertions where requirements are strict. For supported Expectations, `mostly` can express a tolerated fraction of conforming values, but record why that tolerance exists. A 99% target can permit too many errors in a large batch and may obscure failures in a small important subgroup.

## Make batch boundaries explicit

Define whether a suite applies to a complete table, a day, or a file. This determines the meaning of counts and duplicate detection. If global uniqueness matters, checking only today's batch is insufficient. The Lab validates every record in the supplied DataFrame and makes no claim about earlier inputs.

Check performance using representative data and the intended engine. Moving a small pandas example into a warehouse does not establish equivalent cost or behavior. Start with built-in Expectations and inspect supported engine behavior before introducing custom SQL or custom Expectations.

## Test failures as well as successes

Keep known-good data and make one controlled defect at a time. This establishes that the intended rule detects the intended problem. Inspect the per-Expectation result as well as overall success; otherwise a failure caused by an unrelated rule may falsely appear to verify the rule you intended to test.

The negative-amount exercise follows this method. Additional local checks cover null amounts, duplicate IDs, unknown statuses, and an empty batch. A parsing or configuration exception should remain visible as an operational error, distinct from a completed validation that found bad data.

## Keep contracts and results reviewable

Version suite definitions alongside the code that uses them. Pin compatible dependency versions and use corresponding documentation; GX 0.18 examples often use different APIs. This Lab pins direct dependencies and records the observed environment. A fully locked environment is a useful later step if repeatable installs across machines become a requirement.

Store enough result metadata to identify the input and rule version in operational deployments. Retain reports under access controls when they contain unexpected values from sensitive data. Default diagnostic lists may be partial, so decide whether aggregate metrics or protected detailed exports are appropriate. This Lab uses synthetic data and exports JSON; it does not implement operational retention or access control.

## Decide what happens after failure

Validation should run before the data consumer you want to protect. Agree whether to block, quarantine, or warn, and provide a repair and rerun path. Checkpoints and Actions can process validation outcomes, while a pipeline orchestrator handles scheduling and downstream dependencies. In this Lab, the script's exit code is the minimal integration signal, and rerunning the original CSV demonstrates recovery.

References: [GX overview and workflow components](https://docs.greatexpectations.io/docs/core/introduction/gx_overview/), [defining suites](https://docs.greatexpectations.io/docs/core/define_expectations/), [running validation](https://docs.greatexpectations.io/docs/core/run_validations/).
