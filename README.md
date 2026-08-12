# Wakqasahmed Skills [![skills.sh](https://skills.sh/b/wakqasahmed/skills)](https://skills.sh/wakqasahmed/skills)

The canonical home for Wakqasahmed's public AI visibility, agentic commerce, engineering workflow, PHP, Laravel, Filament, and email marketing skills.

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

### Agentic Commerce

- [Agent Readiness](skills/agentic-commerce/agent-readiness/)
- [Commerce Protocol Readiness](skills/agentic-commerce/commerce-protocol-readiness/)
- [Custom Agent Remediation Plan](skills/agentic-commerce/custom-agent-remediation-plan/)
- [Ecommerce Policy Readiness](skills/agentic-commerce/ecommerce-policy-readiness/)
- [FDE Opportunity Map](skills/agentic-commerce/fde-opportunity-map/)
- [LLMs.txt and Crawler Access](skills/agentic-commerce/llms-txt-and-crawler-access/)
- [Product Knowledge Gap Analysis](skills/agentic-commerce/product-knowledge-gap-analysis/)
- [Readiness Audit](skills/agentic-commerce/readiness-audit/)
- [SEO, AEO, and GEO Audit](skills/agentic-commerce/seo-aeo-geo-audit/)
- [Skills Marketplace Readiness](skills/agentic-commerce/skills-marketplace-readiness/)

### AI Visibility

- [AI Search Remediation Plan](skills/ai-visibility/ai-search-remediation-plan/)
- [AI Visibility Audit](skills/ai-visibility/ai-visibility-audit/)
- [Answer Engine Content Audit](skills/ai-visibility/answer-engine-content-audit/)
- [Citation Readiness Audit](skills/ai-visibility/citation-readiness-audit/)
- [LLMs.txt Generator](skills/ai-visibility/llms-txt-generator/)
- [Robots AI Crawler Audit](skills/ai-visibility/robots-ai-crawler-audit/)
- [Schema Markup Audit](skills/ai-visibility/schema-markup-audit/)
- [Sitemap Discovery Audit](skills/ai-visibility/sitemap-discovery-audit/)

### Email Marketing

- [Email Marketing Guardrails](skills/email-marketing/00-email-marketing-guardrails/)
- [Newsletter Editorial](skills/email-marketing/01-newsletter-editorial/)
- [Welcome Onboarding](skills/email-marketing/02-welcome-onboarding/)
- [Lead Nurture Education](skills/email-marketing/03-lead-nurture-education/)
- [Promotional Offer](skills/email-marketing/04-promotional-offer/)
- [Product Launch](skills/email-marketing/05-product-launch/)
- [Event Webinar](skills/email-marketing/06-event-webinar/)
- [Abandoned Cart](skills/email-marketing/07-abandoned-cart/)
- [Browse Abandonment](skills/email-marketing/08-browse-abandonment/)
- [Post Purchase Customer Success](skills/email-marketing/09-post-purchase-customer-success/)
- [Review Feedback Survey](skills/email-marketing/10-review-feedback-survey/)
- [Cross Sell Upsell](skills/email-marketing/11-cross-sell-upsell/)
- [Replenishment Renewal](skills/email-marketing/12-replenishment-renewal/)
- [Winback Reengagement Sunset](skills/email-marketing/13-winback-reengagement-sunset/)
- [Transactional Service](skills/email-marketing/14-transactional-service/)
- [B2B Outbound Prospecting](skills/email-marketing/15-b2b-outbound-prospecting/)
- [Inventory Price Alert](skills/email-marketing/16-inventory-price-alert/)
- [Loyalty VIP Referral](skills/email-marketing/17-loyalty-vip-referral/)
- [Jurisdiction Compliance Routing](skills/email-marketing/18-jurisdiction-compliance-routing/)
- [Lifecycle Orchestration](skills/email-marketing/19-lifecycle-orchestration/)
- [List Growth Signup Preferences](skills/email-marketing/20-list-growth-signup-preferences/)
- [Deliverability Sender Operations](skills/email-marketing/21-deliverability-sender-operations/)

### Engineering Workflow

- [AI Agent PR Metadata](skills/engineering/ai-agent-pr-metadata/)
- [Changesets Release](skills/engineering/changesets-release/)
- [Clarify Work](skills/engineering/clarify-work/)
- [Decompose to Issues](skills/engineering/decompose-to-issues/)
- [Define Done](skills/engineering/define-done/)
- [HITL Blocker](skills/engineering/hitl-blocker/)
- [Open Code Review Setup](skills/engineering/open-code-review-setup/)
- [Release Gate](skills/engineering/release-gate/)
- [Review Gate](skills/engineering/review-gate/)
- [Subagent Pipeline](skills/engineering/subagent-pipeline/)
- [To PRD](skills/engineering/to-prd/)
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
  ai-visibility/
  agentic-commerce/
  engineering/
  product/
  productivity/
  filament/
  laravel/
  php/
  email-marketing/
support/
  ai-engineering-workflow/
  email-marketing/
```

## Validate

```bash
python3 scripts/validate-plugin.py
python3 support/email-marketing/scripts/validate-citations.py
python3 support/email-marketing/scripts/validate-orchestration.py
python3 support/email-marketing/scripts/validate-list-growth.py
python3 support/email-marketing/scripts/validate-deliverability.py
bash support/ai-engineering-workflow/scripts/test-ai-agent-pr-metadata.sh
python3 -m unittest tests/test_pr_governance.py
bash support/ai-engineering-workflow/scripts/test-install-user.sh
```

## Security

Skills are Markdown instruction files, not executable code. See [SECURITY.md](SECURITY.md) for what that means, which skills instruct running shell commands or fetching URLs, and how to report a concern.

## Fund the real harness runs

Every skill across this portfolio has (or is getting) two layers of evaluation:

1. **Deterministic layer** — runs on every PR, free, no model calls. Checks the skill's non-negotiable rules are intact and scores a frozen held-out fixture against a pass-rate threshold.
2. **Harness layer** — a manually-dispatched run of a real agent twice (skill enabled vs. disabled), measuring the outcome delta. This is the layer that costs real, metered inference money and the only part this appeal is for. Building each eval (fixtures, contract checks, wiring) is engineering time, already covered by the tooling used to do it — not part of this ask.

A real harness run costs roughly **$1–2 per skill** (calibrated against [`ai-visibility-skills#22`](https://github.com/wakqasahmed/ai-visibility-skills/pull/35), a harness that's actually been built and costed: 10 fixtures × 4 trials × 2 conditions = 80 model calls). Here's the honest portfolio-wide picture as of 2026-08-12:

| Repo | Skills | Harness layer | Real run done | Illustrative target |
|---|---|---|---|---|
| [`email-marketing-skills`](https://github.com/wakqasahmed/email-marketing-skills) | 22 | Built for all 22, gated-dormant | 0 of 22 | $100 |
| [`ai-visibility-skills`](https://github.com/wakqasahmed/ai-visibility-skills) | 8 | Built for all 8, gated-dormant | 1 of 8 | $35 |
| [`agentic-commerce-skills`](https://github.com/wakqasahmed/agentic-commerce-skills) | 10 | Built for all 10, gated-dormant | 0 of 10 | $50 |
| [`ai-engineering-workflow-skills`](https://github.com/wakqasahmed/ai-engineering-workflow-skills) | 14 | 5 merged, 7 more open in review, 2 not started | 0 of 14 | $65 |
| [`lead-generation-skills`](https://github.com/wakqasahmed/lead-generation-skills) | 11 | Not started (deterministic contract checks only) | 0 of 11 | $55 |
| [`blog-writing-skills`](https://github.com/wakqasahmed/blog-writing-skills) | 17 | Not started (deterministic contract checks only) | 0 of 17 | $85 |
| [`video-production-skills`](https://github.com/wakqasahmed/video-production-skills) | 6 | Not started (deterministic contract checks only) | 0 of 6 | $30 |
| [`php-laravel-filament-skills`](https://github.com/wakqasahmed/php-laravel-filament-skills) | 7 | Not started | 0 of 7 | $35 |
| **Total** | **95** | | | **$455** |

Each figure covers several full passes per repo with room to iterate, re-run after skill updates, and compare more than one model — not a bare single run. This table is an estimate, not a locked budget; revise any single repo's number down once its harness is built and its real fixture/trial counts are known.

If this evaluation approach is useful to you — or you just want to see real numbers behind these skills' claims — you can help fund it. Ko-fi, Open Collective, and GitHub Sponsors were evaluated and ruled out: none currently support payouts to Pakistan, where this work is done. Crypto is the primary option instead:

- **Bitcoin (BTC):** `bc1p5xqamscrz7nu0d8jdmj748rj75sk8khtyxypn3qvsdjms4t4uw2qsjn0he`
- **Ethereum (ETH) / any ERC-20 including stablecoins:** `0x59bc573e414D62d44461234dEf438247dfc3Cf6A`

Both are dedicated addresses used only for this sponsorship appeal, kept separate from personal funds, so incoming donations stay easy to account for. Double-check every character against this page before sending — addresses are not recoverable if mistyped, and this repo does not accept responsibility for funds sent to a wrong or spoofed address copied from elsewhere.

This is the single funding page for the whole portfolio — every other repo's README links back here rather than duplicating this table.
