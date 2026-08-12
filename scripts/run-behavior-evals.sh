#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

python3 "$ROOT/eval/ai-visibility/ai-visibility-audit/run_eval.py"
bash "$ROOT/eval/engineering/clarify-work/run-eval.sh"
bash "$ROOT/eval/engineering/subagent-pipeline/run-eval.sh" --dry-run
bash "$ROOT/eval/engineering/to-prd/run-eval.sh"
python3 "$ROOT/eval/agentic-commerce/commerce-protocol-readiness/run.py"
bash "$ROOT/eval/agentic-commerce/agent-readiness/run-eval.sh"
python3 "$ROOT/eval/agentic-commerce/ecommerce-policy-readiness/run.py"
python3 "$ROOT/eval/agentic-commerce/product-knowledge-gap-analysis/run.py"
bash "$ROOT/eval/agentic-commerce/llms-txt-and-crawler-access/run-eval.sh"
python3 "$ROOT/eval/agentic-commerce/fde-opportunity-map/run.py"
python3 "$ROOT/eval/agentic-commerce/seo-aeo-geo-audit/check-contract.py"
python3 "$ROOT/eval/agentic-commerce/custom-agent-remediation-plan/run.py"
python3 "$ROOT/eval/agentic-commerce/skills-marketplace-readiness/run.py"
python3 "$ROOT/eval/agentic-commerce/readiness-audit/run.py"
bash "$ROOT/skills/email-marketing/eval/run-eval.sh"
bash "$ROOT/eval/email-marketing/00-email-marketing-guardrails/run-eval.sh"
