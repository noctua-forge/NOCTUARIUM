# Workflows and traceability

Before writing or reviewing changes, use the [change and review workflow](changes.md).

| Task | Minimal workflow |
| --- | --- |
| Requirements, feature | Record outcome and acceptance criteria; inspect affected boundaries; implement and validate against criteria. |
| Bug | Capture observed and expected behavior; use a safe focused check; verify the fix and regressions. |
| Refactor | State behavior to preserve; compare before/after checks; keep changes scoped. |
| Architecture | Record context, options, decision, consequences and status in an ADR. |
| Review and testing | Inspect the diff and applicable policies; report evidence and unrun checks. |
| Documentation | Check commands, links, ownership and current vs future claims. |
| Release | Verify approval, pinned version and required checks; document rollback. |
| Security review | Review defensive controls, permissions and sensitive data handling; do not expand scope. |
| Dependency update | Check release notes, licensing and compatibility; pin and test. |
| Research | Record sources, confidence, disposition and a trigger for revisiting. |
| Onboarding | Inventory instructions read-only; select profiles, verify hierarchy and document exceptions. |

Connect requirement or issue → specification/ADR when needed → branch and commits → PR → validation result. For trivial edits, a clear diff and verification note suffice. Use the private [run record template](../templates/run-record.md) for nontrivial handoffs: include the baseline, next step and measurement gaps. Raw traces and private project references must stay in the governed private workspace.

## Story handling

When work is defined as Goal, Tasks, and Acceptance Criteria, treat the approved story as the specification. Use **Acceptance Criteria → Tasks → Goal** to interpret it: criteria define what must be verified, tasks bound the work, and the goal explains why. If these point to incompatible outcomes or satisfying a criterion requires going outside the authorized scope, flag the conflict and resolve it before expanding the work.

Do not infer extra requirements or roll unrelated work into the story. Record what verified each criterion. If a criterion cannot be met or verified, say which and why; do not mark the story complete. Use the consumer's own Definition of Ready, Definition of Done, and board transitions where defined.
