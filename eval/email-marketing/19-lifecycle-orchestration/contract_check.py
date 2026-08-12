#!/usr/bin/env python3
"""Static contract checks for non-negotiable lifecycle-orchestration rules."""
from pathlib import Path


_parts = Path(__file__).resolve().parts
_eval_index = _parts.index("eval")
SKILL = Path(*_parts[:_eval_index]) / "skills" / Path(*_parts[_eval_index + 1 : -1]) / "SKILL.md"
RULES = (
    "Never invent consent, caps, quiet hours, preferences, event timestamps, ownership, purchase windows, or holdout assignments; unresolved hard-gate data is `BLOCK` and unresolved operational policy is `HOLD`.",
    "Never let campaign-level settings loosen a global or recipient-specific restriction, and never evaluate flows independently when their decision windows overlap.",
    "Never use an essential-service label, transactional stream, or urgent priority to carry promotion or bypass marketing consent, suppression, preferences, caps, quiet periods, deduplication, or holdouts.",
    "Never withhold, delay behind marketing, or include essential service messages in marketing experiments or cap counts; monitor their latency and delivery separately.",
    "Acquire one owning flow with an atomic compare-and-set or transaction keyed by contact, objective, and subject entity, and persist its entry event, entry time, current step, exit conditions, and ownership expiry; exactly one concurrent worker proceeds and each loser records `DROP: OWNERSHIP_CONFLICT`.",
    "Resolve remaining marketing conflicts only with a published, business-owned precedence table based on current intent and message expiry, not whichever automation runs first; return `HOLD: PRECEDENCE_POLICY_MISSING` when no applicable table exists.",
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
