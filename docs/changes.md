# Change and review workflow

## Before writing

Read the active repository's entry point, local overrides and applicable decisions. Check the target repository and base SHA. Never write directly to the default branch. For agent-authored work, the default branch-name format is `<agent-or-model-name>/<short-description>`. Use a truthful, stable lowercase agent or model slug and a short kebab-case reason, for example `noctua-agent/clarify-branch-workflow`. An explicit local naming rule takes precedence. Human branch naming remains a local choice.

Use one branch and PR per independently reviewable outcome. If work starts from an issue, keep it attached to that issue; nearby changes in the same file are not the same scope. Do not reuse a parked draft, even for a related task, without explicit instruction to continue that draft. Keep unrelated changes, generated artifacts and lockfile updates out unless the approved scope requires them.

## Commit and review

### Commit messages

Use Conventional Commits: `<type>[(<scope>)]: <summary>`. Useful defaults are `feat`, `fix`, `refactor`, `docs`, `test`, `chore`, and `ci`; follow a consumer's explicit policy when it differs.

Write the intended outcome in project terms, not the file or tool you touched. Use an established scope only when it narrows the change meaningfully; otherwise omit it. General documentation usually needs no scope, and `repo` is appropriate for repository-wide infrastructure if that scope is used locally. Do not invent scopes just to name a folder or a one-off task. For example, prefer `docs: clarify the release approval step` over `docs: update release.md`.

Keep each commit reviewable. Separate unrelated changes, but do not split one coherent change into mechanical file-by-file commits.

### AI attribution

For agent-authored changes, identify the agent in the PR and use one `Generated-By` trailer. Start with the agent name. If the run exposes a verified model ID or version, append it in parentheses, without a label: `Generated-By: <agent> (<model-id-or-version>)`. When both are available and the version is not already part of the ID, use `Generated-By: <agent> (<model-id>, <version>)`. If neither is known, use `Generated-By: <agent>` with no parentheses. Do not guess model metadata. Do not attribute work or review to anyone who did not do it. A shared technical Git identity does not replace the trailer; reserve human `Co-Authored-By` attribution for real human contributions.

### Pull requests

The PR should explain the outcome, affected areas, scope and acceptance criteria, architectural or documentation impact, relevant verification performed and checks not run. Link an issue only if sharing it with the PR audience is permitted. Note unresolved decisions or checks before requesting review; do not mark the change ready if required checks fail, acceptance criteria are incomplete, or a required architecture decision or behavior check is missing without explanation. A PR is not approval to merge or enable auto-merge.

When reviewing an existing PR, first read its scope, relevant discussion and current diff. Check whether a requested change is already present before editing. If it belongs to a different outcome or issue, use a separate branch and PR rather than widening the existing one.

For related guidance, see [engineering defaults](engineering.md) and [traceability](workflows.md).
