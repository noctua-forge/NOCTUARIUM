# Architecture

The knowledge layer is independently versioned Markdown: entry point, task index, standards, profiles, workflows, decisions, templates and evidence. Consumers own domain knowledge, requirements, project decisions, validation commands and permission policy. Keep original project ADRs in their original repositories.

Optional adapters may translate or locate shared guidance for a specific client; the shared content must be usable without them. Executable validation belongs at the tooling boundary. Future retrieval/indexing, orchestration, routing and observability each need an independent proposal, adoption decision and explicit data boundary. Do not embed credentials, hardcode temporary remotes, or require a vendor SDK to read a standard.

Use a thin human-readable index first. If discovery becomes unreliable, measure a representative corpus before introducing an indexer. A searchable glossary is not persistent agent memory; private task state belongs in the execution/project boundary.

See [ADR 0001](adr/0001-knowledge-first.md) and [integration design](integration.md).
