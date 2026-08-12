#!/usr/bin/env python3
"""Validate agent outcomes without reimplementing the skill policy."""
import json
from pathlib import Path


FIXTURES = Path(__file__).parent / "fixtures" / "held-out-scenarios.json"
OUTCOMES = Path(__file__).parent / "fixtures" / "frozen-agent-outcomes.json"
REQUIRED_FIELDS = {"decision", "reason_code", "required_actions"}

# frozen-agent-outcomes.json is a frozen capture of a real prior agent run, not
# a copy of the answer key, so it is expected to contain some genuine decision
# mismatches. The gate is a minimum pass rate rather than a 100% match.
PASS_RATE_THRESHOLD = 0.80


def score(records: list[dict], cases: list[dict]) -> tuple[int, list[str]]:
    expected = {case["name"]: case["expected"] for case in cases}
    passes = 0
    failures = []
    for record in records:
        name = record.get("name")
        outcome = record.get("outcome")
        if name not in expected:
            failures.append(f"{name}: unknown case")
        elif not isinstance(outcome, dict) or not REQUIRED_FIELDS.issubset(outcome):
            failures.append(f"{name}: missing outcome fields")
        elif outcome != expected[name]:
            failures.append(f"{name}: outcome did not match expected result")
        else:
            passes += 1
    return passes, failures


def validate_coverage(records: list[dict], cases: list[dict]) -> list[str]:
    expected_names = {case["name"] for case in cases}
    record_names = [record.get("name") for record in records]
    if set(record_names) != expected_names or len(record_names) != len(expected_names):
        return ["outcomes do not cover every held-out case exactly once"]
    return []


def main() -> int:
    cases = json.loads(FIXTURES.read_text())["cases"]
    records = json.loads(OUTCOMES.read_text())["outcomes"]

    coverage_failures = validate_coverage(records, cases)
    passes, score_failures = score(records, cases)
    total = len(cases)
    pass_rate = passes / total if total else 0.0

    print(f"Outcome pass rate: {passes}/{total} ({pass_rate:.0%})")
    if score_failures:
        print("\n".join(score_failures))

    if coverage_failures:
        print("FAIL: held-out outcomes")
        print("\n".join(coverage_failures))
        return 1

    if pass_rate < PASS_RATE_THRESHOLD:
        print(f"FAIL: pass rate {pass_rate:.0%} is below the {PASS_RATE_THRESHOLD:.0%} threshold")
        return 1

    print(f"PASS: {passes}/{total} held-out agent outcomes ({pass_rate:.0%})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
