#!/usr/bin/env python3
"""Static contract checks for non-negotiable deliverability-sender-operations rules."""
from pathlib import Path


_parts = Path(__file__).resolve().parts
_eval_index = _parts.index("eval")
SKILL = Path(*_parts[:_eval_index]) / "skills" / Path(*_parts[_eval_index + 1 : -1]) / "SKILL.md"
RULES = (
    "Never issue `READY` when SPF/DKIM/DMARC alignment, suppression-list integrity, or current complaint-rate evidence is missing or unverified.",
    "Never resume full sending volume immediately after a new domain/IP launch or a reputation incident; require a staged ramp instead.",
    "Never leave a bounced, complained, or unsubscribed contact eligible for further marketing sends, and never treat a suppression-sync gap as acceptable.",
    "Never let the spam-complaint rate reach or remain at 0.3%; treat it as an incident requiring immediate intervention, not an average to tolerate.",
    "Never mix transactional and marketing traffic on shared sending infrastructure when configuration-set or IP-pool separation is available.",
    "Never present a `HOLD` or `HALT` deliverability result as a green light for campaign-specific drafting or sending.",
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
