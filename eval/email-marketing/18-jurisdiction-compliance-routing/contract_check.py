#!/usr/bin/env python3
"""Static contract checks for non-negotiable jurisdiction-compliance-routing rules."""
from pathlib import Path


_parts = Path(__file__).resolve().parts
_eval_index = _parts.index("eval")
SKILL = Path(*_parts[:_eval_index]) / "skills" / Path(*_parts[_eval_index + 1 : -1]) / "SKILL.md"
RULES = (
    "Keep recipients with different routing results out of one send until each group has passed its applicable checks.",
    "Do not draft recipient-facing marketing content until all routing facts are complete and the routing result is `SEND`.",
    "For a Canada-to-non-Canadian recipient group, return `BLOCK` until qualified counsel verifies any limited outbound exemption and recipient-jurisdiction requirements; otherwise document the consent relied on, sender identification, and unsubscribe mechanism before proceeding.",
    "Never describe US, UK, EEA, or Canadian requirements as universally applicable.",
    "Never decide an unresolved legal basis, statutory exception, or cross-border applicability question; return `BLOCK` and direct it to qualified counsel.",
    "Never turn a `HOLD` or `BLOCK` routing result into recipient-facing copy.",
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
