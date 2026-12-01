# Next iterations

These are suggestions, not implemented or verified Lab features. Make one change at a time.

1. **Add a required status rule.** Add an explicit status non-null Expectation and introduce a blank status. Learn why completeness deserves its own assertion; observe the new check fail.
2. **Try a tolerance.** On a copy of the suite, set `mostly=0.75` on the amount range. With one negative among four non-null amounts, observe that this assertion can pass. Learn what a row-level tolerance means before deciding whether it is appropriate.
3. **Change the batch boundary.** Validate two deliveries separately with the same ID in each. Observe both uniqueness checks pass; learn the difference between within-batch and cross-delivery guarantees.
4. **Persist GX metadata.** Replace the ephemeral context with a file context and adjust object creation to retrieve existing definitions. Observe suites surviving a new Python process; learn configuration lifecycle and avoid duplicate registrations.
5. **Add a Checkpoint and local Data Docs.** Run the existing Validation Definition through a Checkpoint configured to update a local Data Docs site. Observe readable outcomes; learn how Actions process results. Consult current GX documentation before implementing.
