# OpenCode into ADAPT2US AI — report 2026-12-24

## Live now (additive, verified)
- https://ai.adapt2us.com/opencode — ADAPT2US Code Early Access page, one chat box,
  progressive-disclosure menus (Models / Your sandbox), responsive phone+desktop fetch-verified 200.
- /opencode/api/health 200; /api/status + /api/models catalog; /api/launch 503 fail-closed (no fake execution).
- New Worker `adapt2us-opencode`, route `ai.adapt2us.com/opencode*` only.
- Existing routes before/after identical (status+size): ai /, /ai-studio/, /ai-studio/computer/,
  /app/sign-in, /app/sign-up, adapt2us.com/ai/, /wall, bible / — EXISTING_UNCHANGED.
- Rollback: delete that one route (optionally the Worker). Nothing else touched.

## Fork
- anomalyco/opencode is MIT — fork/embed/commercial allowed with notice.
- Fork attempt: 403 Resource not accessible by integration. Create-repo: same 403.
  GitHub App lacks fork/create (known limitation).
- Integration pushed to existing Bowc92/Adapt2us-ai branch
  `opencode-integration-2026-12-24`, draft PR #3, Copilot review requested (none posted yet at report time).
- Chris one-click: github.com/anomalyco/opencode → Fork (as Bowc92), then integration moves into fork.

## Sandbox chosen
Cloudflare Containers + Sandbox SDK (GA): one DO + one container per user,
microVM isolation, default-deny egress, keys injected at Worker layer,
per-user OPENCODE_PASSWORD server-side, idle sleep, quotas, approvals, receipts.
Est. ~$6/mo first user incl. $5 Workers Paid floor, ~$22 @10, ~$185 @100 (40 awake hrs/user).
Blocker today: Containers API returned 401 Unauthorized on current account —
needs Workers Paid ($5/mo) + container app provisioning (Chris approval for spend).
$0 staff-demo fallback: Modal $30/mo credit / Daytona $200 credit, behind SandboxProvider interface.
Never: public untrusted code on home server; DO alone cannot run OpenCode (no Linux/shell).

## Models (Chris picture)
Free via OpenCode: Big Pickle, DeepSeek V4.1 Flash 1214, Muse Ember 1.1, Flint 1.1,
Hy4.1 flash, Iceman, Nemotron 3.5 Super VL, MiMo-V2.6-Flash, Nemotron 3.5 Lightning.
BYOK providers: OpenCode, OpenAI, Anthropic, Gemini API key, GitHub Copilot.
Caveat: free-model terms/limits set by OpenCode; hosted resale/multi-tenant routing
of free tier + Copilot/ChatGPT subscription use needs provider terms check before selling.

## Next steps
1. Chris: approve Workers Paid $5/mo (or $0 Modal staff demo first) + one-click OpenCode fork.
2. Provision container app, auth+entitlement proxy, staff-only launch, rendered/device proof.
3. Persistence Git+R2 backup/restore test, egress allowlist, quotas, abuse limits.
4. Muse-like stack + Muse Ember verification: see child research appended below when delivered.

## Gap map vs Claude Code / Grok / DeepSeek / OpenAI (system around routed models)
Honest limit: raw model intelligence comes from routed models (Ember/Spark/Wonder,
Claude, GPT, Gemini, DeepSeek, Workers AI). ADAPT2US wins on system, not by claiming a better base model.

| Capability | Claude Code | OpenAI/Codex | Grok | DeepSeek | ADAPT2US target (open source) |
|---|---|---|---|---|---|
| Coding agent | Strong, closed, Claude-only | Strong, GPT-only | Chat/search led | Cheap strong models, thin product | OpenCode MIT in per-user sandbox, any model/BYOK |
| Memory | Project files | Chat memory | Limited | Limited | USER_SPACE Markdown+SQLite, provenance, export/forget |
| Browser/computer | Limited | Operator-class | Search | No | Stagehand MIT + CF Browser Rendering, approval gates |
| Tools/MCP/connectors | MCP strong | Connectors strong | X/search | API only | Own MCP gateway + official servers, token vault |
| Voice | Limited | Realtime strong | Voice mode | No | Whisper STT + Kokoro TTS, LiveKit/Pipecat realtime |
| Scheduling/subagents | Subagents | Tasks | Limited | No | DO alarms/Workflows/Queues, bounded subagents+receipts |
| Sandbox | Local machine | Cloud tasks | No | No | CF Containers microVM per user, egress allowlist |
| Business operation | Dev only | General | General | API | Tenant-zero Workspace: CRM/Mail/Wall/Field/Bible as plugins |
| Price/free | Subscription | Subscription | Subscription | Cheap API | Ember $0.07/$0.35 per 1M worker routing + BYOK + capped trial |

Missing pieces to build (all open source): sandbox launch (Containers), LLM gateway
(keys never in sandbox), Stagehand browser, memory consolidation, LiveKit/Pipecat voice,
connector OAuth vault, approval center, receipts. Live today: /opencode surface+catalog,
AI Studio, USER_SPACE, BYOK, MCP packages. Not live: container execution, realtime voice,
computer use — labeled Early Access, no fake claims.

## Muse Ember verification
Real: Meta Muse Ember 1.1, free limited-time/region via OpenCode only
(muse-ember-1.1-free, 30-day retention, no training). Not open weights, not a free
Meta API tier (Ember 1.1 API $0.07 in / $0.35 out per 1M; Spark $1.25/$4.25; Wonder $4/$20).
ADAPT2US must not proxy/pool OpenCode free tier for customers (terms: no resale/service-bureau
without written approval). Lawful route: Meta Model API integrated product + BYOK + capped
ADAPT2US-funded trial labeled as such.

## Muse-like open-source stack (recommended)
USER_SPACE DO (brain) + Workflows/Queues/Cron + CF Containers/OpenCode (coding) +
own Markdown/SQLite memory (Letta patterns) + Stagehand/Browser Use + MCP gateway
(official servers, Composio long-tail optional) + Whisper/Kokoro + LiveKit/Pipecat +
approval policy server-side. OpenClaw = tenant-zero reference only, not SaaS core.
