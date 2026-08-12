#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VISIBILITY_SOURCE="${VISIBILITY_SOURCE:-${1:-}}"
COMMERCE_SOURCE="${COMMERCE_SOURCE:-${2:-}}"
WORKFLOW_SOURCE="${WORKFLOW_SOURCE:-${3:-}}"
LARAVEL_SOURCE="${LARAVEL_SOURCE:-${4:-}}"
EMAIL_MARKETING_SOURCE="${EMAIL_MARKETING_SOURCE:-${5:-}}"

if [[ -z "$VISIBILITY_SOURCE" || -z "$COMMERCE_SOURCE" || -z "$WORKFLOW_SOURCE" || -z "$LARAVEL_SOURCE" || -z "$EMAIL_MARKETING_SOURCE" ]]; then
  cat >&2 <<'USAGE'
Usage:
  scripts/sync-from-source.sh <ai-visibility-skills> <agentic-commerce-skills> <ai-engineering-workflow-skills> <php-laravel-filament-skills> <email-marketing-skills>

or set:
  VISIBILITY_SOURCE=<path> COMMERCE_SOURCE=<path> WORKFLOW_SOURCE=<path> LARAVEL_SOURCE=<path> EMAIL_MARKETING_SOURCE=<path> scripts/sync-from-source.sh
USAGE
  exit 2
fi

shopt -s nullglob

rm -rf "$ROOT/skills/ai-visibility" "$ROOT/skills/agentic-commerce" "$ROOT/skills/engineering" "$ROOT/skills/productivity" "$ROOT/skills/product" "$ROOT/skills/filament" "$ROOT/skills/laravel" "$ROOT/skills/php" "$ROOT/skills/email-marketing"
cp -R "$VISIBILITY_SOURCE/skills/ai-visibility" "$ROOT/skills/"
cp -R "$COMMERCE_SOURCE/skills/agentic-commerce" "$ROOT/skills/"
cp -R "$WORKFLOW_SOURCE/skills/engineering" "$ROOT/skills/"
cp -R "$WORKFLOW_SOURCE/skills/productivity" "$ROOT/skills/"
cp -R "$WORKFLOW_SOURCE/skills/product" "$ROOT/skills/"
cp -R "$LARAVEL_SOURCE/skills/filament" "$ROOT/skills/"
cp -R "$LARAVEL_SOURCE/skills/laravel" "$ROOT/skills/"
cp -R "$LARAVEL_SOURCE/skills/php" "$ROOT/skills/"
mkdir -p "$ROOT/skills/email-marketing"
cp -R "$EMAIL_MARKETING_SOURCE/skills/." "$ROOT/skills/email-marketing/"

# Rewrite any skill prose that still links a sibling pack via its original
# GitHub URL (correct in that pack's own standalone repo, stale once merged
# here) into an internal relative path, so validate-plugin.py's forbidden-
# former-source-repo-reference check stays satisfied without a hand edit that
# the next sync would otherwise overwrite.
python3 "$ROOT/scripts/rewrite-cross-pack-links.py"

# Root-level eval/<category>/<skill> trees, synced alongside skills/ (kept out of
# each skill's own folder so Paperclip's importer doesn't reject the skill for
# containing executable scripts). This repo's pre-existing eval/run-trigger-evals.py,
# eval/trigger-cases.json, eval/README.md are untouched — only the <category>/<skill>
# subtrees below are replaced per sync. Each source is copied only if it actually
# ships an eval/<category> tree, so a category with no evals yet (or one that loses
# them) doesn't abort the script under `set -e`.
rm -rf "$ROOT/eval/ai-visibility" "$ROOT/eval/agentic-commerce" "$ROOT/eval/engineering" "$ROOT/eval/productivity" "$ROOT/eval/product" "$ROOT/eval/filament" "$ROOT/eval/laravel" "$ROOT/eval/php" "$ROOT/eval/email-marketing"
for pair in \
  "$VISIBILITY_SOURCE/eval/ai-visibility:$ROOT/eval/ai-visibility" \
  "$COMMERCE_SOURCE/eval/agentic-commerce:$ROOT/eval/agentic-commerce" \
  "$WORKFLOW_SOURCE/eval/engineering:$ROOT/eval/engineering" \
  "$WORKFLOW_SOURCE/eval/productivity:$ROOT/eval/productivity" \
  "$WORKFLOW_SOURCE/eval/product:$ROOT/eval/product" \
  "$LARAVEL_SOURCE/eval/filament:$ROOT/eval/filament" \
  "$LARAVEL_SOURCE/eval/laravel:$ROOT/eval/laravel" \
  "$LARAVEL_SOURCE/eval/php:$ROOT/eval/php"; do
  src="${pair%%:*}"
  dest="${pair##*:}"
  [[ -d "$src" ]] && cp -R "$src" "$dest"
done
mkdir -p "$ROOT/eval/email-marketing"
for skill_dir in "$EMAIL_MARKETING_SOURCE"/eval/*/; do
  skill_name="$(basename "$skill_dir")"
  cp -R "$skill_dir" "$ROOT/eval/email-marketing/$skill_name"
done

python3 "$ROOT/scripts/sync-plugin-manifest.py"
python3 "$ROOT/scripts/validate-plugin.py"
