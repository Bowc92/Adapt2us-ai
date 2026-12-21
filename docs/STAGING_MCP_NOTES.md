# Staging notes — MCP and agent persistence

Local model router and Sentinel remain here.

The MCP adapter, StagingAgent (Durable Object pattern), and durable persistence docs live in `adapt2us-platform`:
- `runtime/mcp_adapter.mjs`
- `runtime/cloudflare_agent_adapter.mjs`
- `docs/MCP_AND_DURABLE_PERSISTENCE.md`

This repo continues to supply the model selection and local inference path. Context assembled by the agent can be passed into the router.

Status: staging-candidate. Fail-closed.
