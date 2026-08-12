#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
WORKFLOW_SOURCE="${WORKFLOW_SOURCE:-${1:-}}"
LARAVEL_SOURCE="${LARAVEL_SOURCE:-${2:-}}"

if [[ -z "$WORKFLOW_SOURCE" || -z "$LARAVEL_SOURCE" ]]; then
  cat >&2 <<'USAGE'
Usage:
  scripts/sync-from-source.sh <ai-engineering-workflow-skills> <php-laravel-filament-skills>

or set:
  WORKFLOW_SOURCE=<path> LARAVEL_SOURCE=<path> scripts/sync-from-source.sh
USAGE
  exit 2
fi

shopt -s nullglob

rm -rf "$ROOT/skills/engineering" "$ROOT/skills/productivity" "$ROOT/skills/product" "$ROOT/skills/filament" "$ROOT/skills/laravel" "$ROOT/skills/php"
cp -R "$WORKFLOW_SOURCE/skills/engineering" "$ROOT/skills/"
cp -R "$WORKFLOW_SOURCE/skills/productivity" "$ROOT/skills/"
cp -R "$WORKFLOW_SOURCE/skills/product" "$ROOT/skills/"
cp -R "$LARAVEL_SOURCE/skills/filament" "$ROOT/skills/"
cp -R "$LARAVEL_SOURCE/skills/laravel" "$ROOT/skills/"
cp -R "$LARAVEL_SOURCE/skills/php" "$ROOT/skills/"

# Root-level eval/<category>/<skill> trees, synced alongside skills/ (kept out of
# each skill's own folder so Paperclip's importer doesn't reject the skill for
# containing executable scripts). This repo's pre-existing eval/run-trigger-evals.py,
# eval/trigger-cases.json, eval/README.md are untouched — only the <category>/<skill>
# subtrees below are replaced per sync. Each source is copied only if it actually
# ships an eval/<category> tree, so a category with no evals yet (or one that loses
# them) doesn't abort the script under `set -e`.
rm -rf "$ROOT/eval/engineering" "$ROOT/eval/productivity" "$ROOT/eval/product" "$ROOT/eval/filament" "$ROOT/eval/laravel" "$ROOT/eval/php"
for pair in \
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

python3 "$ROOT/scripts/sync-plugin-manifest.py"
python3 "$ROOT/scripts/validate-plugin.py"
