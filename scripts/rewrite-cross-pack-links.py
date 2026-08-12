#!/usr/bin/env python3
"""Rewrite links to former source-repo GitHub URLs into internal relative paths.

Source packs are merged wholesale into this aggregator's skills/ tree by
sync-from-source.sh. A skill's prose may still link a sibling pack via its
original GitHub URL, which is correct in that pack's own standalone repo but
stale once merged here, and trips validate-plugin.py's forbidden-former-
source-repo-reference check. Rewriting it mechanically here, on every sync,
means the fix survives the next resync instead of needing a hand edit that
sync-from-source.sh would otherwise overwrite.
"""
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# repo -> the single local category directory it maps to unambiguously.
# Source repos that fan out into multiple categories (ai-engineering-workflow-skills
# covers engineering/productivity/product; php-laravel-filament-skills covers
# filament/laravel/php) are intentionally omitted: there is no single correct
# target directory to rewrite a whole-pack link to. A link to one of those
# repos is left as an external URL; validate-plugin.py will still catch it,
# and the mapping can grow a skill-specific rule if that ever happens.
REPO_TO_CATEGORY = {
    "wakqasahmed/ai-visibility-skills": "ai-visibility",
    "wakqasahmed/agentic-commerce-skills": "agentic-commerce",
    "wakqasahmed/email-marketing-skills": "email-marketing",
}

LINK_PATTERN = re.compile(
    r"\]\(https://github\.com/(" + "|".join(re.escape(repo) for repo in REPO_TO_CATEGORY) + r")/?\)"
)


def rewrite_file(path: Path) -> bool:
    text = path.read_text()

    def replace(match: re.Match) -> str:
        category = REPO_TO_CATEGORY[match.group(1)]
        target = ROOT / "skills" / category
        rel = os.path.relpath(target, path.parent)
        return f"]({rel}/)"

    new_text = LINK_PATTERN.sub(replace, text)
    if new_text == text:
        return False
    path.write_text(new_text)
    return True


def main() -> int:
    touched = [
        md_path.relative_to(ROOT)
        for md_path in sorted((ROOT / "skills").rglob("*.md"))
        if rewrite_file(md_path)
    ]
    if touched:
        print("Rewrote cross-pack links in:", ", ".join(str(p) for p in touched))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
