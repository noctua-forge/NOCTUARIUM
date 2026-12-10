"""Check the repository's Markdown conventions without network or dependencies."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md", "AGENTS.md", "CONTRIBUTING.md", "LICENSE",
    "docs/index.md", "docs/architecture.md", "docs/status.md",
    "docs/engineering.md", "docs/workflows.md", "docs/research.md",
    "docs/integration.md", "docs/context.md",
)
LINK = re.compile(r"\[[^\]\n]+\]\(([^()\s]+)\)")
FENCE = re.compile(r"(?m)^[ \t]*\x60{3,}.*\n[\s\S]*?^[ \t]*\x60{3,}[ \t]*$")
ADR_STATUS = re.compile(r"(?m)^Status: (Proposed|Accepted|Rejected|Superseded)\b")


def check(root):
    errors = [f"Missing: {name}" for name in REQUIRED if not (root / name).is_file()]
    docs = sorted(root.glob("*.md"))
    for dirname in ("docs", "templates", "skills"):
        docs.extend(sorted((root / dirname).rglob("*.md")))
    links = 0
    for doc in docs:
        source = doc.read_text(encoding="utf-8")
        name = doc.relative_to(root).as_posix()
        if name == "AGENTS.md" and len(source.splitlines()) > 25:
            errors.append(f"{name}: router exceeds 25 lines")
        if name.startswith("docs/adr/") and not ADR_STATUS.search(source):
            errors.append(f"{name}: ADR status missing or invalid")
        if doc.name == "SKILL.md":
            expected = f"---\nname: {doc.parent.name}\ndescription: "
            if not source.startswith(expected) or "\n---\n" not in source[4:]:
                errors.append(f"{name}: expected name and description in front matter")
        for destination in LINK.findall(FENCE.sub("", source)):
            parsed = urlsplit(destination)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            links += 1
            if parsed.path.startswith("/"):
                errors.append(f"{name}: use a relative target: {destination}")
                continue
            target = (doc.parent / unquote(parsed.path)).resolve()
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f"{name}: invalid relative target: {destination}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Checked {len(docs)} Markdown files and {links} relative links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(check(ROOT))
