#!/usr/bin/env python3
"""Static mutation-tested contract checks for non-negotiable list-growth rules.

Separate from evaluate_outcomes.py: this proves specific SKILL.md prose is
present and that removing it is detectable, not that agent behavior is correct.
"""
from pathlib import Path


_parts = Path(__file__).resolve().parts
_eval_index = _parts.index("eval")
SKILL = Path(*_parts[:_eval_index]) / "skills" / Path(*_parts[_eval_index + 1 : -1]) / "SKILL.md"
RULES = (
    "Never infer marketing permission from an address, purchase, resource request, or pre-checked control.",
    "Never mark a double-opt-in grant subscribed, send marketing under that grant, or trigger its welcome before confirmation; never use confirmation for one list, channel, or purpose to grant another.",
    "Never describe double opt-in as universally required by law or single opt-in as universally sufficient.",
    "Never conceal marketing consent inside lead-magnet delivery or make unsupported conversion, urgency, scarcity, or performance claims.",
    "Never buy, rent, scrape, harvest, or copy public addresses into a marketing audience.",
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
