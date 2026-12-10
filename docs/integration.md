# Consumer integration (design only)

Prefer a Git submodule at `.agents/knowledge-base`: a consumer commit pins an exact shared commit; a release tag is a human reference, not the pin. Copying files reduces setup friction but invites drift; a package adds toolchain coupling. Evaluate those alternatives if submodules fail the pilot.

No consumer edits are authorized until the repository is renamed, transferred to its final organization, the final URL is confirmed, the knowledge base is validated, and the owner explicitly approves integration.

After that gate, on an approved consumer branch, use the confirmed URL (never a temporary remote):

```sh
git submodule add "$NOCTUARIUM_REPOSITORY_URL" .agents/knowledge-base
git -C .agents/knowledge-base checkout --detach "$NOCTUARIUM_VALIDATED_COMMIT"
git add .gitmodules .agents/knowledge-base
```

Insert the relevant pointers from the [template](../templates/consumer-agents.md) without replacing existing local rules. Host/platform instructions and explicit approval govern permissions; applicable project instructions, accepted ADRs and narrower local overrides govern implementation; shared defaults fill gaps. For contradictions with material impact, record options and seek the project decision owner. A local override cannot expand tool permissions.

Validate from a fresh clone using `git submodule update --init`; check the gitlink, links, profile loading, task reproducibility in intended clients and existing CI. Compare baseline context and test behavior. Keep the existing documentation until replacement is validated. Update by pin bump PR with changelog, conflict check and focused tests. Roll back by reverting the consumer integration/update commit and syncing the submodule working tree to the restored pin. No consumer integration has been performed.

## Client compatibility

Codex documents [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md). Claude Code documents its [memory and instruction files](https://code.claude.com/docs/en/memory); verify installed-version support, and use a thin CLAUDE.md import where supported if AGENTS.md is not read natively. [Gemini CLI](https://geminicli.com/docs/cli/gemini-md/) defaults to GEMINI.md and can be configured to use another filename. Do not equate products with similarly named clients. ChatGPT, Gemini, JetBrains AI/Junie, Copilot, Cursor and local hosts have not been validated by this repository. Use manual pointers until each intended version passes a synthetic or approved consumer run. Record discovery, selected paths, precedence, checks and fallback separately for each client.
