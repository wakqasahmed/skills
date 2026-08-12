#!/usr/bin/env python3
"""Static contract checks for non-negotiable b2b-outbound-prospecting rules."""
from pathlib import Path


_parts = Path(__file__).resolve().parts
_eval_index = _parts.index("eval")
SKILL = Path(*_parts[:_eval_index]) / "skills" / Path(*_parts[_eval_index + 1 : -1]) / "SKILL.md"
RULES = (
    "Never invent product facts, customer proof, discounts, deadlines, scarcity, legal permission, or performance claims.",
    "Never infer consent merely because an address exists; verify the permitted purpose, channel, source, jurisdiction, and suppression status.",
    "Never optimize for opens alone; use clicks, conversions, revenue, retention, qualified replies, or pipeline as the primary outcome.",
    "Never claim a universal best send time; use recipient-level optimization or a controlled timing test.",
    "Never send until authentication, suppression, tracking, rendering, links, personalization fallbacks, and accessibility checks pass.",
    "Don't continue follow-ups after a reply, objection, or opt-out.",
    "Don't use bought, scraped, or unverifiable lists.",
)


def main() -> int:
    skill = SKILL.read_text()
    failures = []
    for rule in RULES:
        if rule not in skill:
            failures.append(f"missing rule: {rule}")
            continue
        mutated_skill = skill.replace(rule, "removed", 1)
        if rule in mutated_skill:
            failures.append(f"mutation not rejected: {rule}")

    if failures:
        print("FAIL: static contract")
        print("\n".join(failures))
        return 1
    print(f"PASS: static contract ({len(RULES)} mutation checks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
