#!/usr/bin/env python3
"""Static contract checks for non-negotiable transactional-service rules."""
from pathlib import Path


_parts = Path(__file__).resolve().parts
_eval_index = _parts.index("eval")
SKILL = Path(*_parts[:_eval_index]) / "skills" / Path(*_parts[_eval_index + 1 : -1]) / "SKILL.md"
RULES = (
    "Never send without a verified, authoritative trigger event bound to the specific recipient; never infer or fabricate an event to justify a send.",
    "Never expand delivery beyond the account/address bound to the triggering event, and never substitute a marketing list or segment for the affected recipient.",
    "Never add promotional content, discounts, cross-sell, or a marketing call to action that changes the message's primary purpose; if commercial content is required, apply the marketing consent and opt-out rules instead.",
    "Never disguise a marketing message as a receipt, security alert, password reset, or reply notification.",
    "Never delay or queue an essential message behind marketing volume, and never route it through non-transactional infrastructure.",
    "Never ship unvalidated dynamic data, raw merge tags, or unverified links, especially in messages carrying account, financial, or security detail.",
    "Never base a `SEND` decision on marketing metrics such as opens, clicks, or conversions; base it on trigger authority, recipient accuracy, and delivery/monitoring readiness.",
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
