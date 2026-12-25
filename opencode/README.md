# ADAPT2US Code — OpenCode integration (2026-12-24)

Additive only. Nothing existing was modified: a new Worker
`adapt2us-opencode` serves only `ai.adapt2us.com/opencode*`; all existing
AI Studio / app / computer routes are untouched (verified before/after).

## Fork status
- Upstream `anomalyco/opencode`, MIT license — fork/embed/commercial use allowed with notice.
- GitHub fork attempt via Muse GitHub App: **403 Resource not accessible by integration**
  (`POST /repos/anomalyco/opencode/forks`). Create-repository also 403.
  Chris (Bowc92) can fork in one click at github.com/anomalyco/opencode → Fork,
  or grant the App repo-creation permission; then this integration moves into that fork.
- Until then integration lives here + can be pushed to existing `Bowc92/Adapt2us-ai`.

## Sandbox chosen
Cloudflare Containers + Sandbox SDK: one Durable Object + one container per
user, default-deny egress, keys injected at Worker layer, idle sleep, quotas.
Blocker today: Containers API unauthorized on current account — needs
Workers Paid ($5/mo) + provisioning. Staff demo fallback: Modal/Daytona credits.
Home server: never for public untrusted code.

## Rollback
Delete route `ai.adapt2us.com/opencode*` (and optionally Worker
`adapt2us-opencode`). No other route/worker/data is touched by this change.
Feature flag: `/opencode/api/launch` returns 503 `not_executed` until
`SANDBOX_PROVISIONED` is enabled after container provisioning + auth proxy tests.
