# Progressive context and measurement

1. Start with applicable instructions, the index row and target paths. Use search, diffs, linting and filtered test output before opening full files or making model calls. Request only the failing section of logs as needed.
2. Load an applicable language/framework profile and accepted local decisions only when they affect the task. Reuse prior inventories at a known commit; rescan only changed scope.
3. Use deterministic tooling for mechanical steps, the least expensive suitable model for bounded reasoning, and escalate when quality, ambiguity or impact requires it. Record model choice, call/retry budget and stopping conditions. Stop repeated retries without new evidence.
4. Keep stable prompt prefixes when the client supports caching. Measure actual cache fields; never assume a cache hit. Compact after milestones into decisions, evidence, checks, blockers and next action. Do not carry confidential context into a public record.
5. Compare paired runs of the same task and base revision with identical acceptance criteria, tools and permissions. Log model/version, input/output/cached tokens, model calls, wall time, retries, cost and validation. Record missing metrics as unavailable, not zero; distinguish published estimates from billed cost and avoid double-counting cached tokens.
6. Have a reviewer apply the same quality rubric (correctness, scope, security, reproducibility). Compare efficiency only among runs passing the quality gate. Record sample size and confounders. No savings claim without measurements.

Use the [run record](../templates/run-record.md) in a private location.
