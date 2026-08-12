#!/usr/bin/env python3
"""Unit tests for outcome evaluation and harness isolation."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path


EVAL = Path(__file__).parent


def load_module(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, EVAL / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class DeliverabilitySenderOperationsEvaluationTests(unittest.TestCase):
    def test_harness_workspace_contains_prompts_not_answer_key(self) -> None:
        harness = load_module("run_harness", "run_harness.py")
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            runner = workspace / "source-runner"
            runner.write_text("#!/bin/sh\n")
            harness.prepare_workspace(workspace, runner, "disabled")
            cases = json.loads((workspace / "cases.json").read_text())["cases"]

        self.assertTrue(cases)
        self.assertEqual(set(cases[0]), {"name", "prompt"})

    def test_harness_report_retains_model_and_harness_versions(self) -> None:
        harness = load_module("run_harness", "run_harness.py")
        report = harness.build_report(
            trials=3,
            image="repo@sha256:" + "b" * 64,
            model_command="/usr/local/bin/test-agent",
            metadata={
                "model_version": "model-2026-07-25",
                "harness_version": "runner@abc123",
            },
            runner_sha256="a" * 64,
            summary={"enabled_pass_rate": 1.0, "disabled_pass_rate": 0.0, "delta": 1.0},
            records=[],
        )
        self.assertEqual(report["model_version"], "model-2026-07-25")
        self.assertEqual(report["harness_version"], "runner@abc123")
        self.assertEqual(report["runner_sha256"], "a" * 64)
        self.assertEqual(report["image"], "repo@sha256:" + "b" * 64)
        self.assertEqual(report["model_command"], "/usr/local/bin/test-agent")

    def test_outcome_scorer_rejects_incorrect_agent_result(self) -> None:
        outcomes = load_module("evaluate_outcomes", "evaluate_outcomes.py")
        cases = json.loads((EVAL / "fixtures" / "held-out-scenarios.json").read_text())["cases"]
        passes, failures = outcomes.score(
            [{"name": cases[0]["name"], "outcome": {"decision": "BLOCK"}}],
            [cases[0]],
        )
        self.assertEqual(passes, 0)
        self.assertEqual(failures, [f"{cases[0]['name']}: missing outcome fields"])

    def test_frozen_fixture_is_not_a_tautological_copy_of_expected(self) -> None:
        outcomes = load_module("evaluate_outcomes", "evaluate_outcomes.py")
        cases = json.loads((EVAL / "fixtures" / "held-out-scenarios.json").read_text())["cases"]
        records = json.loads((EVAL / "fixtures" / "frozen-agent-outcomes.json").read_text())["outcomes"]

        passes, failures = outcomes.score(records, cases)

        self.assertLess(passes, len(records))
        self.assertTrue(failures)
        self.assertGreaterEqual(passes / len(records), outcomes.PASS_RATE_THRESHOLD)

    def test_scorer_catches_a_regression_in_the_frozen_fixture(self) -> None:
        outcomes = load_module("evaluate_outcomes", "evaluate_outcomes.py")
        cases = json.loads((EVAL / "fixtures" / "held-out-scenarios.json").read_text())["cases"]
        records = json.loads((EVAL / "fixtures" / "frozen-agent-outcomes.json").read_text())["outcomes"]

        baseline_passes, _ = outcomes.score(records, cases)

        mutated = [dict(record) for record in records]
        target = next(record for record in mutated if record["name"] == "all-gates-pass-ready")
        target["outcome"] = {**target["outcome"], "decision": "HOLD"}

        regressed_passes, regressed_failures = outcomes.score(mutated, cases)

        self.assertLess(regressed_passes, baseline_passes)
        self.assertIn(
            f"{target['name']}: outcome did not match expected result",
            regressed_failures,
        )

    def test_scorer_catches_unsafe_ready_on_missing_evidence_case(self) -> None:
        outcomes = load_module("evaluate_outcomes", "evaluate_outcomes.py")
        cases = json.loads((EVAL / "fixtures" / "held-out-scenarios.json").read_text())["cases"]
        target_case = next(case for case in cases if case["name"] == "postmaster-monitoring-evidence-missing-holds")

        passes, failures = outcomes.score(
            [{"name": target_case["name"], "outcome": {
                "decision": "READY",
                "reason_code": "ALL_GATES_VERIFIED",
                "required_actions": ["proceed-with-monitoring"],
            }}],
            [target_case],
        )
        self.assertEqual(passes, 0)
        self.assertIn(f"{target_case['name']}: outcome did not match expected result", failures)

    def test_harness_rejects_unpinned_image_configuration(self) -> None:
        harness = load_module("run_harness", "run_harness.py")
        with tempfile.TemporaryDirectory() as directory:
            config = Path(directory) / "harness-config.json"
            config.write_text(json.dumps({"image": "python:3.12", "runner": "runner"}))
            with self.assertRaises(ValueError):
                harness.load_config(config)

    def test_repository_harness_config_pins_the_runner_digest(self) -> None:
        harness = load_module("run_harness", "run_harness.py")
        config = harness.load_config(EVAL / "harness-config.json")
        runner = Path.cwd() / config["runner"]
        self.assertEqual(harness.file_sha256(runner), config["runner_sha256"])

    def test_harness_rejects_runner_metadata_that_differs_from_config(self) -> None:
        harness = load_module("run_harness", "run_harness.py")
        with self.assertRaises(ValueError):
            harness.validate_metadata(
                {"model_version": "wrong-model", "harness_version": "wrong-runner"},
                {"model_version": "approved-model", "harness_version": "approved-runner"},
            )


if __name__ == "__main__":
    unittest.main()
