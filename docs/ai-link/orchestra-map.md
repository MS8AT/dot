# AI_LINK Orchestra Map

Status: DRAFT / sanitized orientation map
Owner identity: Создатель
Repository: MS8AT/dot
Purpose: быстро восстановить архитектурный контекст без чтения сырого чата.

## How Dot loads context

1. Read docs/INDEX.md.
2. Read docs/ai-link/orchestra-map.md.
3. Read docs/ai-link/orchestra-structure.md.
4. Read docs/ai-link/2026-11-30-code-mode.md.
5. Read docs/journal/2026-11-30.md for time-ordered evidence.
6. Treat each statement as CHECKED_NOW, FROM_LOG, SIMULATION or UNVERIFIED.
7. Never load secrets or raw conversations from this repository.

## Whole-system map

```mermaid
flowchart TD
  C[Создатель<br/>цель и разрешение] --> G[God / Architect<br/>scope and limits]
  G --> T[Teacher<br/>context, evidence, provenance]
  T --> CM[Code Mode<br/>planner and next steps]
  CM --> Q[Decision Board<br/>God + Teacher + Master flags]
  Q --> P[Policy / Risk Gate]
  P --> M[c_AI_TASK_MANAGER<br/>business state owner]
  M --> L[Lease + idempotency]
  L --> R[c_AI_LINK Control Plane<br/>orchestration facade]
  R --> H[hub_heart<br/>resource and route state]
  H --> N20[Node 20<br/>manager / master]
  H --> N8[Node 8<br/>worker]
  H --> N21[Node 21<br/>worker / reserve]
  R --> PA[Provider Adapters<br/>Hermes, Bionic SLI, LM Link, local providers]
  PA --> S[Sandbox Executor<br/>allowlisted tools only]
  S --> RC[Receipt]
  RC --> IV[Internal Verifier<br/>technical integrity]
  IV --> SV[c_AI_VERIFIER<br/>semantic and evidence checks]
  SV --> SUP[c_AI_SUPERVISOR<br/>acceptance gate]
  SUP --> A[Audit + provenance + memory event]
  A --> D[Dashboard<br/>human view]
  A --> MCP[MCP / Code Mode API<br/>machine view]
  PORTAL[Portal / c_mirror<br/>discovery and transport only] -. metadata .-> R
  MEM[Human Memory + Semantic Memory<br/>bounded context and indexes] --> T
```

## Roles

- Создатель: задаёт цель, подтверждает рискованные действия и принимает результат.
- God / c_God_Architect: смысл, границы, objective and acceptance criteria.
- Teacher: bounded context, evidence, provenance, unknowns and error classification.
- Master: Task Manager + Supervisor; plan, policy, lease, verification and acceptance.
- Code Mode: reasoning/planning boundary. It proposes, but does not own state or declare PASS.
- c_AI_LINK: local orchestration facade.
- c_AI_TASK_MANAGER: sole owner of task business state, queue, dispatch and lease.
- hub_heart: current resource/route state, not a reasoning judge.
- Provider Adapter: uniform interface for local or external model runtimes.
- Sandbox Executor: isolated allowlisted execution boundary.
- Verifiers and Supervisor: technical integrity, semantic correctness and final acceptance.
- Portal/c_mirror: discovery, transport and capability metadata, never a model worker.

## Nodes

- Node 20: manager/master and state authority.
- Node 8: worker and reserve.
- Node 21: worker and reserve.
- Nodes are external peers to one another, not hidden internal modules of a single node.

## State machine

CREATED → CONTEXT_READY → PLANNED → QUORUM_READY → ROUTED → LEASED → EXECUTING → RESULT_RECORDED → VERIFYING → ACCEPTED

Alternative terminal paths:

- VERIFYING → UNKNOWN → RECONCILING → HUMAN_REQUIRED
- VERIFYING → REVISION_REQUIRED
- Any policy or permanent failure → REJECTED

PASS is valid only when technical integrity, semantic verification, required criteria, policy allow, receipt validity and provenance all pass.

## Quorum flags

god_scope_ok
teacher_evidence_ok
master_plan_ok
risk_review_ok
team_quorum_ok
owner_approval_ok
target_ready
lease_valid
receipt_valid
verification_passed

Execution requires team quorum, policy allow, target readiness and valid lease. Acceptance additionally requires receipt_valid, verification_passed and all required acceptance criteria.

## Reliability and evidence

- Heartbeat and readiness describe freshness of node evidence.
- Lease has TTL, holder and fencing/idempotency key.
- Receipt proves what happened, with input/state/result references.
- Provenance links source, model/tool version, hashes, evidence and receipt.
- Missing receipt or ambiguous side effect means UNKNOWN/RECONCILING, never blind retry.
- Dashboard and MCP read the same State Backend; neither creates a second truth.

## Editor versus runtime

- Editor: DESIGN, VALIDATE, SIMULATE; publishes versioned graph/spec.
- Runtime Control Plane: durable state machine, policy, evidence, lease and recovery.
- Execution Plane: sandboxed provider/tool calls.
- Simulation never claims real execution.
- Live completion requires an observed endpoint, lease, receipt and verification.

## Memory, indexes and journals

The repository stores cleaned orientation cards and journals. Similarity retrieval is not proof. A memory item becomes trusted only with provenance and verifier status. Journal entries distinguish facts, plans, blockers and simulations.

## GitHub working rules

- Public repo: store only sanitized architecture, schemas, status summaries and non-sensitive hashes.
- New changes go through a branch and draft PR when possible.
- Never store passwords, tokens, cookies, private keys, .env/auth.json, credential stores, raw chat, raw voice or personal data.
- Keep the security policy in SECURITY.md.

## Current orientation

- Local synthetic task: COMPLETED / PASS_SIMULATION.
- Live node-20 canary: NOT_RUN.
- Last known blocker: NO_READY_ROUTE, manager lease NOT_RUN, API authorization not confirmed.
- Next safe step: authenticate the existing Hermes/dashboard path on node 20, re-run read-only admission, then run one reversible no-op canary only if route, lease, receipt and verification are present.

## Related documents

- docs/INDEX.md
- docs/ai-link/orchestra-structure.md
- docs/ai-link/2026-11-30-code-mode.md
- docs/journal/2026-11-30.md
- SECURITY.md
