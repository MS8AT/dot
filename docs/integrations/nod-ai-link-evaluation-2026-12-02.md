# Nod × AI_LINK evaluation — 2026-12-02

## Decision

Use **Test** as the first isolated Nod host. Do not install Nod on Jarvice20 (manager) or the dashboard until the test proves its MCP boundary, approvals, memory isolation, and resource use.

Nod is an open-source research preview. It runs its own computer, browser/workspace, trust check, Vault, memory and schedules on the host machine. It supports MCP servers, APIs and CLIs. It can use a local model through Ollama, LM Studio, vLLM or llama.cpp, but the local model needs tool calling and a 64k-token context.

## Mapping to our contour

- Nod = user-facing task/agent layer.
- AI_LINK/Hermes = our orchestration and node routing layer.
- hub_heart = route/receipt boundary, not a reasoning judge.
- dot = documentation, memory cards, evidence and reconciliation.
- Test = isolated evaluation node.
- Jarvice20/8/21 = untouched until Test evidence is complete.

## Bounded test order

1. Read-only install/source and version check on Test.
2. Start Nod with no production credentials and no live AI_LINK dispatch.
3. Verify local database/workspace/Vault boundaries.
4. Connect one non-sensitive MCP test endpoint or fixture.
5. Run a no-op task and capture action/approval/receipt trace.
6. Test a denied action and confirm fail-closed behavior.
7. Test Human/Semantic memory separation with synthetic cards only.
8. Test resource use and recovery after restart.
9. Compare Nod trace fields with AI_LINK receipt/lease/heartbeat fields.
10. Decide: integrate through a narrow MCP adapter, keep Nod as a separate user-facing layer, or stop.

## Gates

Required before any real node or account:
fresh identity, explicit lease, receipt, approval, route readiness, rollback.

Never pass raw credentials, personal memory, or production routes into the first test.

## Current status

- External documentation reviewed: CONFIRMED.
- Test host available: observed online before this document; attachment must be rechecked before execution.
- Nod installation: NOT_RUN.
- AI_LINK live dispatch: NOT_RUN.
- Production change: NOT_RUN.

## Sources

- Nod overview: https://nod.n8n.io/
- Nod docs: https://nod.n8n.io/docs/
- Self-hosting: https://nod.n8n.io/docs/deploy/self-host/
- Source repository: https://github.com/n8n-io/nod
