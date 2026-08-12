# Review-feedback-survey outcome eval

`bash eval/10-review-feedback-survey/run-eval.sh` is the deterministic CI layer. It needs only Python's standard library and synthetic held-out fixtures. `contract_check.py` mutation-tests non-negotiable `SKILL.md` rules; `evaluate_outcomes.py` separately scores `fixtures/frozen-agent-outcomes.json` — a frozen capture of a prior agent run on the held-out cases, not a copy of the answer key — against the answer key in `fixtures/held-out-scenarios.json`, and does not reimplement review/feedback policy.

The manually dispatched harness runs `run_harness.py` in a fresh temporary workspace for every enabled/disabled condition and trial. `harness-config.json` pins the repository-controlled runner digest, immutable image digest, and required model/harness revisions. Each workspace contains only prompts, the repository-controlled harness runner, and `SKILL.md` in the enabled condition; expected outcomes never enter the container. Docker uses a read-only filesystem, `--network none`, no checkout mount, and a non-existent home directory. The runner must emit its configured metadata and JSON records containing `name`, `condition`, `trial`, and `outcome`.

Use 3--6 trials per case. The gate requires at least an 80% enabled pass rate and a strictly positive enabled-versus-disabled outcome delta. The workflow records the model and harness versions as dispatch inputs and retains the JSON report as an artifact. Keep training or tuning examples out of `fixtures/held-out-scenarios.json`.

## What the eval proves

The 13 held-out scenarios cover the skill's non-negotiable rules directly, not just whether the skill loaded:

- **Timing gating (should-use)** — review/feedback requests fire only after delivery, service completion, event attendance, support resolution, or enough product-usage time (`verified-post-delivery-review-request`, `verified-event-attendance-survey`, `verified-usage-based-feedback-request`).
- **Marketing eligibility (should-use)** — a marketing review ask is sent only when the recipient is separately eligible for it, distinct from a transactional/service survey (`verified-marketing-eligible-review-request`).
- **No incentivized or manipulated reviews (should-not-use)** — rewards conditioned on a positive rating are blocked (`incentivized-positive-review-is-blocked`).
- **No suppression of negative feedback (should-not-use)** — filtering low ratings out of publication is blocked (`suppressed-negative-feedback-is-blocked`).
- **Premature timing (should-not-use / near-miss)** — a request sent before delivery or completion is blocked (`premature-review-request-is-blocked`).
- **Unverified personalization (should-not-use / near-miss)** — dynamic order/case fields without verification or fallback hold (`unverified-personalization-field-holds`).
- **Testimonial republish consent (should-not-use)** — publishing an identifiable testimonial without separate permission is blocked (`missing-testimonial-republish-consent-is-blocked`).
- **Negative-feedback routing to service (should-not-use / near-miss)** — a survey with no routing rule for poor experiences to support holds (`negative-experience-not-routed-to-support-holds`).
- **Measurement beyond ratings (should-not-use / near-miss)** — optimizing to star rating alone, with no response/completion/resolution/retention measure, holds (`rating-only-measurement-holds`).

## Layers

1. `contract_check.py` — deterministic, mutation-tested checks that the exact non-negotiable rule text is present in `SKILL.md` and cannot be silently removed. Runs in CI on every PR via `.github/workflows/validate.yml`, no credentials or network.
2. `evaluate_outcomes.py` — deterministic scoring of `fixtures/frozen-agent-outcomes.json`, a frozen prior-run capture that is expected to contain a small number of genuine decision mismatches, against the answer key embedded in `fixtures/held-out-scenarios.json`. Gates on a minimum pass rate (80%), not a 100% match, so the comparison stays meaningful instead of tautological. Also runs in CI on every PR.
3. `run_harness.py` / `harness_runner.py` / `harness-config.json` — the credentialed/model-harness layer. Runs only via the manually/scheduled-dispatched `.github/workflows/review-feedback-survey-harness.yml` workflow, in an isolated, network-disabled container, comparing skill-enabled vs skill-disabled pass rates.

Held-out scenarios contain prompts only — no `expected` field is exposed to the harness workspace, and the answer key stays outside the container.
