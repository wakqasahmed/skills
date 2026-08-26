# Wakqasahmed Skills [![skills.sh](https://skills.sh/b/wakqasahmed/skills)](https://skills.sh/wakqasahmed/skills)

The canonical home for Wakqasahmed's public engineering workflow, PHP, Laravel, and Filament skills.

## Install

```bash
npx skills@latest add wakqasahmed/skills
```

The installer discovers the complete catalogue. Automated agent installs select all listed skills.

## Quickstart

1. Install with the command above.
2. Run `workflow-router setup` once in the target repository. It detects the tracker, branch, labels, instructions, docs, and test/runtime conventions, then shows any proposed changes for approval.
3. Ask `workflow-router` for the current situation.

Example: `workflow-router Checkout now returns 500 after coupon changes.` routes to diagnose → regression test → smallest fix → review gate, because the failure must be reproduced before changing code and retained as a regression check.

## Browse Skills

skills.sh does not support repository-defined marketplace groups. Use this category-first catalogue to choose a relevant skill, then keep the canonical installer above for the complete set.

### Engineering Workflow

- [AI Agent PR Metadata](skills/engineering/ai-agent-pr-metadata/)
- [Changesets Release](skills/engineering/changesets-release/)
- [Clarify Work](skills/engineering/clarify-work/)
- [Decompose to Issues](skills/engineering/decompose-to-issues/)
- [Define Done](skills/engineering/define-done/)
- [Diagnose](skills/engineering/diagnose/)
- [External PR Style](skills/engineering/external-pr-style/)
- [Git Guardrails (Claude Code)](skills/engineering/git-guardrails-claude-code/)
- [HITL Blocker](skills/engineering/hitl-blocker/)
- [Open Code Review Setup](skills/engineering/open-code-review-setup/)
- [Release Gate](skills/engineering/release-gate/)
- [Resolving Merge Conflicts](skills/engineering/resolving-merge-conflicts/)
- [Review Gate](skills/engineering/review-gate/)
- [Subagent Pipeline](skills/engineering/subagent-pipeline/)
- [To PRD](skills/engineering/to-prd/)
- [Wizard](skills/engineering/wizard/)
- [Workflow Router](skills/engineering/workflow-router/)

### PHP/Laravel/Filament

- [PHP Principles](skills/php/php-principles/)

- [Laravel Conventions](skills/laravel/laravel-conventions/)
- [Laravel Security](skills/laravel/laravel-security/)
- [Laravel Testing](skills/laravel/laravel-testing/)

- [Filament Conventions](skills/filament/filament-conventions/)
- [Filament Plugin First](skills/filament/filament-plugin-first/)
- [Livewire Conventions](skills/filament/livewire-conventions/)

### Productivity/Product

- [Roast](skills/product/roast/)

- [Handover](skills/productivity/handover/)

## Repo Layout

```text
skills/
  engineering/
  product/
  productivity/
  filament/
  laravel/
  php/
support/
  ai-engineering-workflow/
```

## Validate

```bash
python3 scripts/validate-plugin.py
bash support/ai-engineering-workflow/scripts/test-ai-agent-pr-metadata.sh
python3 -m unittest tests/test_pr_governance.py
bash support/ai-engineering-workflow/scripts/test-install-user.sh
```

## Security

Skills are Markdown instruction files, not executable code. See [SECURITY.md](SECURITY.md) for what that means, which skills instruct running shell commands or fetching URLs, and how to report a concern.

## Fund the real harness runs

Every skill in this repo has (or is getting) two layers of evaluation:

1. **Deterministic layer** — runs on every PR, free, no model calls. Checks the skill's non-negotiable rules are intact and scores a frozen held-out fixture against a pass-rate threshold.
2. **Harness layer** — a manually-dispatched run of a real agent twice (skill enabled vs. disabled), measuring the outcome delta. This is the layer that costs real, metered inference money and the only part this appeal is for. Building each eval (fixtures, contract checks, wiring) is engineering time, already covered by the tooling used to do it — not part of this ask.

A real harness run costs roughly **$1–2 per skill** (10 fixtures × 4 trials × 2 conditions = 80 model calls, typical). Here's the honest picture as of 2026-08-12:

| Repo | Skills | Harness layer | Real run done | Illustrative target |
|---|---|---|---|---|
| [`ai-engineering-workflow-skills`](https://github.com/wakqasahmed/ai-engineering-workflow-skills) | 14 | 5 merged, 7 more open in review, 2 not started | 0 of 14 | $65 |
| [`php-laravel-filament-skills`](https://github.com/wakqasahmed/php-laravel-filament-skills) | 7 | Not started | 0 of 7 | $35 |
| **Total** | **21** | | | **$100** |

Each figure covers several full passes per repo with room to iterate, re-run after skill updates, and compare more than one model — not a bare single run. This table is an estimate, not a locked budget; revise any single repo's number down once its harness is built and its real fixture/trial counts are known.

If this evaluation approach is useful to you — or you just want to see real numbers behind these skills' claims — you can help fund it. Ko-fi, Open Collective, and GitHub Sponsors were evaluated and ruled out: none currently support payouts to Pakistan, where this work is done. Crypto is the primary option instead:

- **Bitcoin (BTC):** `bc1p5xqamscrz7nu0d8jdmj748rj75sk8khtyxypn3qvsdjms4t4uw2qsjn0he`
- **Ethereum (ETH) / any ERC-20 including stablecoins:** `0x59bc573e414D62d44461234dEf438247dfc3Cf6A`

Both are dedicated addresses used only for this sponsorship appeal, kept separate from personal funds, so incoming donations stay easy to account for. Double-check every character against this page before sending — addresses are not recoverable if mistyped, and this repo does not accept responsibility for funds sent to a wrong or spoofed address copied from elsewhere.
