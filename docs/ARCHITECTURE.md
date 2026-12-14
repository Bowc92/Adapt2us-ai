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
