# Shared engineering defaults

- Make the smallest complete change and reuse existing boundaries before adding abstractions. For scope isolation, branch naming and attribution, follow the [change and review workflow](changes.md).
- Treat accepted project ADRs as the architecture record. Proposals are not current behavior. Document consequential changes and trade-offs, and preserve historical decisions. Record competing conventions with scope, options, evidence and decision owner; do not promote a local rule to a global one.
- Test behavior changes with focused tests first, then applicable project-level checks. Never claim a test, CI gate, or release passed without execution evidence. A workflow trigger alone is not validation.
- Validate at system boundaries. Preserve useful failure context without logging secrets, sensitive identifiers or raw payloads. Apply least privilege, explicit write boundaries and human review where scope expands.
- Use project-declared tooling, dependency policy and versioning. Verify upstream source, license and compatibility. For release work, confirm actual checks and rollback rather than inferring them from configuration.
- Use concise English for shared technical documentation. Keep implementation facts separate from hypotheses and future designs. Preserve shareable provenance without disclosing internal records.
