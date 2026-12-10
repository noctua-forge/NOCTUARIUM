# Reuse decisions and evidence

Desk review of upstream repositories, release lists, license files and visible test paths; no external suites run, no measured coverage or adoption sign-off. Version examples below identify reviewed release evidence, not dependency pins or current-version guarantees.

| Candidate | Verified evidence and license | Phase-one disposition |
| --- | --- | --- |
| [AGENTS.md](https://agents.md/) and [Agent Skills](https://agentskills.io/specification) | File-based instruction and portable skill conventions; no runtime required | Adopt conventions for original documents and skills; manual fallback where not recognized. |
| [Athena (local project intelligence)](https://github.com/Sabari-Vasan-SM/athena) | MIT, v0.5.0, graph and scoped retrieval, optional AI, Vitest tests | Defer read-only indexing pilot until scoped Git search demonstrably fails. |
| [Athena (agent-host plugins)](https://github.com/HomericIntelligence/Athena) | BSD-3-Clause, v0.7.1, host adapters and unit tests | Inspiration for thin adapters only; no imported plugins. |
| [Axiom](https://github.com/rgomids/axiom) | Apache-2.0, v0.24.2, spec/context/delivery control plane; Actions visible, coverage unverified | Inspiration only; a full workflow runtime would impose ongoing tool and policy coupling. |
| [Context engineering skills](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering) | MIT, v2.3.0, activation fixtures and router benchmark present | Link as a reference; do not import skills or extrapolate reported savings. |
| [OpenHands SDK](https://github.com/OpenHands/software-agent-sdk) | MIT, v1.68.0, modular runtime with test directory | Defer orchestration. Adoption requires a scoped execution and permission evaluation. |
| [LiteLLM](https://github.com/BerriAI/litellm/blob/main/LICENSE) | v1.113.1, routing/gateway, test tree; MIT excludes separate enterprise paths | Shortlist only. Verify exact deployed paths, provider settings, logging and operating cost. |
| [Langfuse](https://github.com/langfuse/langfuse/blob/main/LICENSE) | v4.97.0, observability and tracing, workflows visible; MIT Expat with separate enterprise paths and third-party terms | Shortlist only. Requires privacy, retention and operational review. |
| [GitHub Spec Kit](https://github.com/github/spec-kit) | MIT, v1.5.0, spec-to-plan workflow and tests tree | Inspiration for substantial work; no CLI or templates copied. |
| [Git scoped search](https://git-scm.com/docs/git-grep) and [Git submodules](https://git-scm.com/docs/gitsubmodules) | Existing tooling for retrieval and pinned integration | Adopt scoped search; propose gitlink pilot before consumer rollout. |
| [MADR](https://github.com/adr/madr) and [OpenTelemetry GenAI](https://github.com/open-telemetry/semantic-conventions-genai) | MADR MIT or CC0-1.0; GenAI token fields and evolving agent conventions | ADR format inspiration and future metric compatibility, no templates or telemetry service adopted. |

Revisit each deferred category only with a measured gap, a maintenance owner, a security/data boundary and exact license evidence. For persistent memory, start with private issue/run records; test an indexer or service only when reproducible retrieval metrics justify it. Upstream activity is evidence of releases, not proof of fit or coverage. No dependency, submodule, fork or third-party code is added here.
