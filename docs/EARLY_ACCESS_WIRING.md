# Early Access Wiring — Adapt2us-ai

This repo supplies the local-first model router and Sentinel staging candidates.

Platform contract (in adapt2us-platform):
- StagingAgent.context() is the preferred input to the router.
- Unified AI API records spend and receipts.
- MCP adapter can expose router selection as a tool.

Wiring step after merge:
- Accept context string from the Durable Object.
- Call model_router.select().
- Return tier, provider, and estimated cost for the receipt.

Status: staging-candidate. Fail-closed. No production claims.
