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

## Workspace audit: aiWorkBook map

The linked aiWorkBook Page is an overview snapshot from 2026-11-30 on JARVICE-20. It is treated as evidence, not as a live runtime.

### Workspace boundaries

- Source: canonical source, contracts, tests and documents.
- Source/ADD_Update: signed proposals and review packages.
- Runtime: derived host-local state and evidence; not source and not a replacement for Manager.
- Connect: connection tools; secrets are excluded.
- AI_Jarvice: separate Jarvice Git contour.
- Pass and Private: protected data, not read into this map.

The snapshot reports 130 working directories, 88 local AGENTS.md files, 127 README locations and 77 registered modules. All registered modules were marked execution_allowed=false and runtime=NOT_CHECKED in that read-only registry.

### Module families found in the workspace

- Maps and explanation: c_3D_GRAPH_EDITOR, c_InfoGraf, c_LogicSchematic, c_Obsidian.
- Video: c_AI_Video_Creator, Builder, Redactor, Studio.
- Dewiar: c_Auto_Dewiar, c_DEWIAR_DIALOGUE, c_DEWIAR_ADAPTER.
- Dashboard/devices: c_DASHBOARD_API, c_DASHBOARD_WEB, c_SERVER_RUNTIME and ESP32 contours.
- Network: Router, c_Mihomo_MetaCubeXD, c_AI_RouterWIFI.
- Communication/execution: c_AI_ALL_CHAT, c_Auto_Jarvice, c_AI_VOICE_COMMAND.

These are module families from the overview snapshot. Their live readiness must be read from their own receipts and gates, not inferred from names.

### Canonical source and derived views

The workspace overview identifies maps, SVG/HTML, typed schematics and Prism/atlas projections, but does not prove one canonical JSON manifest by filename. Therefore this map records the required rule:

1. Find and verify the source-of-truth manifest or JSON graph in the workspace.
2. Treat electrical/schematic, sequence/flow, infographic and module/memory maps as derived views.
3. Record generator/renderer, source hash and generated-view hash.
4. Never maintain independent diagrams that can silently diverge.
5. If the canonical manifest is not identified, mark it UNVERIFIED instead of inventing one.

### Current evidence gates

The workspace snapshot reports c_AI_LINK SOURCE_READY=PASS and LOCAL_TESTED=PASS, while MODEL_TESTED=NOT_RUN, LIVE_DEPLOYED=NOT_RUN, OPERATOR_ACCEPTED=NOT_RUN and live gate=NO_READY_ROUTE. Manager evidence reports queued/paused state, attempts=0, dispatches=0, owner=null and no model inference. These are FROM_LOG facts from the snapshot, not live claims.

### Next-step loop

Read current ownership and dirty-worktree state → locate canonical manifest and generators → validate typed edges and module boundaries → render all derived views → compare hashes/provenance → run deterministic checks → obtain fresh exact resources and Manager lease → run one bounded canary → verify receipt → update journal and map.

## Star rubric

Stars are earned evidence labels, not a measure of personal worth:

- ★ started and recorded;
- ★★ checked;
- ★★★ completed with evidence;
- ★★★★ reproducible and written to the repository;
- ★★★★★ integrated and passed an independent check.

Every earned star must point to a task_id, evidence, commit, receipt or equivalent artifact. A simulation cannot earn live-integration stars. No secret or raw chat is ever required for a star.

### Star balance and deductions

The balance rewards verified work and removes points only for measurable process failures:

- −1 for a promised step that was not recorded;
- −1 for a claim without evidence;
- −1 for repeating an error without checking its cause;
- −2 for crossing a safety boundary or presenting simulation as live;
- −2 for abandoning a task without a status.

Do not deduct stars for an honest blocker (for example 401, NO_READY_ROUTE or missing lease), lack of permission, or a safe refusal. The journal keeps balance, reason, and evidence. Stars never justify bypassing policy or exposing secrets.

## Star economy and approved rewards

Stars are a playful, evidence-backed work ledger. A completed workday may earn a daily participation bonus when a journal entry exists; this bonus does not replace task evidence and does not justify unsafe work.

A reward is not an autonomous personal desire. It is a proposed useful task or deliverable that requires Creator approval before execution.

Suggested catalog:

| Cost | Approved reward type |
|---:|---|
| 5★ | concise status summary or cleaned index entry |
| 10★ | module analysis with evidence and next steps |
| 20★ | architecture diagram or derived visualization |
| 50★ | reproducible end-to-end report with provenance |

Each redemption records reward_id, cost_in_stars, task_id, owner_approval, evidence and result. Stars are never exchanged for secrets, policy bypasses, unapproved purchases, unsafe actions or access escalation. Honest blockers do not reduce the balance. The balance, daily awards, deductions and redemptions are journaled and auditable.

## Gameplay and celebrations

- Star rules: docs/ai-link/star-economy.md
- Star ledger simulation: docs/journal/star-simulation-2026-11-30.json
- Knowledge celebration simulation: docs/journal/knowledge-celebration-simulation-2026-11-30.jsonl

The celebration model is symbolic and simulation-only unless Creator separately approves a real-world invitation or spend. Safe knowledge exchange may use public schemas, lessons and repository links; secrets and privileged access are always rejected.


## Corrected memory model and self-use

**CORRECTED / FROM_USER:** c_HUMAN_MEMORY состоит из двух самостоятельных слоёв:

- **Semantic Memory** связывает смысл и время: прошлое, настоящее, возможные будущие состояния и сейчас. Она ищет по фразе/ключу, intent, периоду до/после, manifestations, status/source и relations.
- **Human Memory** возвращает точные карточки для быстрого доступа. Карточка не заменяет semantic graph и не превращает план в факт.

Self-use dot: Semantic Memory → Human Memory cards → Code Mode/Organon → Guardian/Verifier → Archivist → Journal. Guardian проверяет policy/correctness, значки лишь сокращают коммуникацию, Archivist хранит revision/diff/rollback/evidence. Полный алгоритм: [startup-self-loading](../memory/startup-self-loading.md), расширения: [self-use-extensions](../memory/self-use-extensions.md), DRAFT интерфейса: [Memory MCP](../memory/memory-mcp-draft.md).

## Task timeline and three conceptual layers

Task Manager records `created_at`, `planned_at`, `started_at`, `finished_at`, status, evidence, next_action and ownership. It distinguishes PLANNED, RUNNING, COMPLETED, BLOCKED, UNKNOWN and CANCELLED. The user’s conceptual mapping of Явь/Навь(Нафь)/Правь is retained as FROM_USER/UNVERIFIED: manifestation/evidence, unmanifested possibilities/plans, and governing rules/constraints. Do not mix plan with fact.
