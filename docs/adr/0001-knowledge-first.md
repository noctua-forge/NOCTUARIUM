# ADR 0001: Start with a documentation-only knowledge layer

Status: Proposed for foundation review.

**Context:** Multiple clients need shared defaults without exposing private project details or requiring a platform.

**Decision:** Implement a Markdown index and targeted profiles, with an offline structural check. Use AGENTS.md as a routing convention and the Agent Skills format for portable skills, without importing code or a runtime. Propose a pinned Git submodule for consumers after approval. Keep task records and traces private.

**Alternatives:** Duplicated docs (drift); a package or bespoke platform (up-front coupling); adopting an upstream agent runtime now (maintenance without a validated need). See the [research inventory](../research.md).

**Consequences:** No automated dispatch or routing yet. Client behavior and submodule ergonomics require actual validation. Revisit only when measured retrieval, compatibility or cost results justify a change.
