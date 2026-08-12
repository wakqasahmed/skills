#!/usr/bin/env python3
"""Static contract checks for non-negotiable review-feedback-survey rules."""
from pathlib import Path


_parts = Path(__file__).resolve().parts
_eval_index = _parts.index("eval")
SKILL = Path(*_parts[:_eval_index]) / "skills" / Path(*_parts[_eval_index + 1 : -1]) / "SKILL.md"
RULES = (
    "Trigger after delivery, service completion, event attendance, support resolution, or enough product-usage time to form a real opinion.",
    "Use a service survey for operational feedback and a marketing review request only when the recipient is eligible for that communication.",
    "Ask for an honest review or specific feedback; never condition a reward on a positive rating or suppress legitimate negative feedback.",
    "Route poor experiences or urgent comments to support with consent-aware follow-up, and request separate permission before republishing identifiable testimonials.",
    "Measure response rate, completion rate, review publication, issue-resolution rate, sentiment/category trends, and downstream retention; do not optimize to positive ratings alone.",
    "Never invent product facts, customer proof, discounts, deadlines, scarcity, legal permission, or performance claims.",
    "Never infer consent merely because an address exists; verify the permitted purpose, channel, source, jurisdiction, and suppression status.",
    "Never optimize for opens alone; use clicks, conversions, revenue, retention, qualified replies, or pipeline as the primary outcome.",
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
