#!/usr/bin/env python3
"""Adapter for a repo-approved offline deliverability-sender-operations agent, invoked inside the harness image.

The agent binary path is supplied by the harness image itself via HARNESS_MODEL_COMMAND
(set by run_harness.py's --model-command, sourced from a repo variable) rather than being
hardcoded here, since no such binary is baked into a generic base image.
"""
import json
import os
import subprocess


MODEL_VERSION = "deliverability-sender-operations-agent-v1"
HARNESS_VERSION = "deliverability-sender-operations-runner-v1"


def main() -> int:
    model_command = os.environ["HARNESS_MODEL_COMMAND"]
    result = subprocess.run(
        [model_command, "/workspace/cases.json"],
        text=True,
        capture_output=True,
        check=True,
    )
    print(json.dumps({
        "metadata": {
            "model_version": MODEL_VERSION,
            "harness_version": HARNESS_VERSION,
        },
        "records": json.loads(result.stdout),
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
