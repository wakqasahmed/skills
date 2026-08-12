#!/usr/bin/env python3
"""Static contract checks for non-negotiable abandoned-cart rules."""
from pathlib import Path


_parts = Path(__file__).resolve().parts
_eval_index = _parts.index("eval")
SKILL = Path(*_parts[:_eval_index]) / "skills" / Path(*_parts[_eval_index + 1 : -1]) / "SKILL.md"
RULES = (
    "Trigger from checkout-started or equivalent high-intent behavior, not from a mere page view.",
    "Require appropriate marketing permission for promotional reminders and suppress anyone who completes the order.",
    "Keep the first message helpful and friction-reducing; do not invent a discount, stock threat, or expiry.",
    "Exit immediately on purchase, opt-out, complaint, invalid inventory, or cart expiry.",
    "Never invent product facts, customer proof, discounts, deadlines, scarcity, legal permission, or performance claims.",
    "Never infer consent merely because an address exists; verify the permitted purpose, channel, source, jurisdiction, and suppression status.",
    "Never optimize for opens alone; use clicks, conversions, revenue, retention, qualified replies, or pipeline as the primary outcome.",
    "Never claim a universal best send time; use recipient-level optimization or a controlled timing test.",
    "Never send until authentication, suppression, tracking, rendering, links, personalization fallbacks, and accessibility checks pass.",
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
