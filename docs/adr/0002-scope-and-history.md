# ADR 0002: Separate decision authority from read order

Status: Proposed for foundation review.

Observed conventions differ in when a reader sees knowledge vs an ADR, whether accepted decisions are revised or superseded, and what validation is appropriate for a preview vs an established product.

**Proposal:** Task routing determines read order only; an applicable accepted local ADR determines decision authority. Correct clerical errors transparently; supersede rather than rewrite the substance of an accepted decision. Profiles list defaults, not exact project checks. Keep workflow triggers distinct from validation gates.

**Alternatives:** Force a single read order and uniform validation everywhere (more context and weaker project fit); permit silent overwrites (loses history). Neither resolves the owner’s local policy. Verify precedence and exception handling in the synthetic pilot and resolve substantive local conflicts with the owning maintainer before any consumer integration.
