# ADAPT2US AI Staging Adapter

Local-first only. Uses existing Lemonade core. No remote providers, no branding changes, no production claim.

## Run (staging)

```sh
export ADAPT2US_AI_ADAPTER_TOKEN=your-staging-token
export LEMONADE_PORT=13305   # if different
python -m adapt2us_ai.adapter_server
```

Listens on 127.0.0.1:13306 by default.

## Endpoints

- GET /api/v1/models — requires Bearer token
- POST /api/v1/chat — requires Bearer token, body { "model": "...", "messages": [...] }

All calls fail closed. See commercial/ai-adapter-contract.mjs in the platform repository for the Workspace/Cortex side.
