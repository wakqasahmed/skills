#!/usr/bin/env bash
set -euo pipefail

EVAL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_NAME="$(basename "$EVAL_DIR")"
REPO_ROOT="$(cd "$EVAL_DIR/../../.." && pwd)"
WORKSPACE="$(mktemp -d)"
trap 'rm -rf "$WORKSPACE"' EXIT
mkdir -p "$WORKSPACE/eval/fixtures"
cp "$EVAL_DIR/check-contract.py" "$WORKSPACE/eval/"
cp "$EVAL_DIR/fixtures/held-out.json" "$WORKSPACE/eval/fixtures/"
cp "$REPO_ROOT/skills/agentic-commerce/$SKILL_NAME/SKILL.md" "$WORKSPACE/SKILL.md"
cat > "$WORKSPACE/sitecustomize.py" <<'PY'
import socket
def blocked(*args, **kwargs):
    raise OSError("network disabled for deterministic eval")
socket.socket = blocked
socket.create_connection = blocked
PY
PYTHONPATH="$WORKSPACE" HOME="$WORKSPACE/home" PYTHONNOUSERSITE=1 \
  python3 -s "$WORKSPACE/eval/check-contract.py"
