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
