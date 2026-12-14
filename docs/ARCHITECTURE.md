# ADAPT2US AI architecture
General-purpose AI platform: model routing, conversation, multimodal interfaces, agents, persistent user-controlled context and optional local/cloud inference. Distinct from Cortex business orchestration and AI Builder development environment.

```mermaid
flowchart TD
 A[Standalone product UI] --> B[Verified identity and entitlements]
 W[Optional enterprise workspace] --> B
 B --> C[Product-specific API and policy]
 C --> D[Product-owned storage]
 C --> E[Scoped AI and integration adapters]
 E --> F[Local-first AI]
 C --> G[Audit and verification]
```

Target architecture, not deployed. Public source and hosted paid subscriptions are distinct. Shared OIDC identity does not grant shared data access. No production service until authentication, tenant isolation, authorization, lifecycle, security, licensing, cost and deployment gates pass. Proposed domain ai.adapt2us.com; no DNS action. Current first milestone is a dependency-free local Python core with synthetic tests; cloud accounts, GUI and hosted subscription integration remain future milestones.

## Unified AI capability boundary
```mermaid
flowchart TD
 A[ADAPT2US AI or authorized product] --> G[Provider-neutral model gateway]
 G --> P[Privacy cost and capability policy]
 P --> L[Local Lemonade llama.cpp Ollama]
 P -. explicitly enabled .-> C[Optional OpenAI or Gemini]
 G --> T[Text and reasoning]
 G --> S[Speech and transcription]
 G --> V[Vision and document intelligence]
 G --> R[Structured results for scoped tool interfaces]
 R --> O[Cortex or product-specific policy and execution]
```
Preserve the earlier unified AI gateway vision while keeping product-owned state and verified user consent. OpenAI and Gemini are optional provider adapters, not required paid dependencies or confirmed partnerships. Existing website provider and Lemonade pilot must remain intact until a reviewed migration. No model output independently authorizes external tool calls, data access or deployment.
