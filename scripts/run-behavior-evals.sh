#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

bash "$ROOT/eval/engineering/clarify-work/run-eval.sh"
bash "$ROOT/eval/engineering/subagent-pipeline/run-eval.sh" --dry-run
bash "$ROOT/eval/engineering/to-prd/run-eval.sh"
