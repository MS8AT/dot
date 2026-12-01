# C_* startup index

Статус: INVENTORY SNAPSHOT / PARTIAL / READ-ONLY.  
Дата: 2026-11-30.  
Назначение: компактно выбрать нужный модуль и не притворяться, что непроверенный C_* уже активен.

## Startup order

`INDEX → module-index → Semantic Memory context → Human Memory cards → Guardian/policy → Code Mode/Organon → action proposal → evidence/journal`.

Каждый модуль имеет source/path/status. Если путь или live readiness не подтверждены, ставится UNVERIFIED. Секреты, raw chat и credential stores не индексируются.

## Control and task

| Module | Role | Input → output | Permission/status |
|---|---|---|---|
| c_AI_TASK_MANAGER / Targets | business task owner | objective, criteria → task state/lease | state owner; live readiness NOT_CHECKED |
| c_AI_LINK | orchestration facade | TaskEnvelope → workflow/query | no autonomous acceptance; live NOT_RUN |
| hub_heart | resource/route state | snapshots → state_digest/routes | telemetry/routing only |
| c_God_Architect | advisory decomposition | goal → scope/plan options | no PASS/side effects |
| c_Organon | reasoning-contract compiler | question/context → structured contract | no side effects |
| c_PRISM | claim/data classification | input → source class/confidence/unknown | does not prove truth |
| c_NEXT_PROMPT | next-step proposal | state → prompt/next action | advisory |
| c_AI_HEARTBEAT | freshness/progress | node events → health | stale ≠ safe retry |

## Memory and archive

| Module | Role | Input → output | Permission/status |
|---|---|---|---|
| c_AI_SEMANTIC_MEMORY / Semantic Memory | temporal/semantic graph | phrase, intent, time window, manifestations → bounded relations | read/query; evidence required |
| c_HUMAN_MEMORY / Human Memory | exact cards | card/key → compact card | read/query; cards do not replace graph |
| knowledge_reactor | event-to-memory policy | accepted events → index candidates | writes events, not model memory |
| c_AI_ARCHIVIST | version/diff/rollback | artifact/revision → provenance | read/audit/archive |
| c_AI_SUPABASE | storage adapter | ledger/query → records | backend choice; live not implied |

## Planning, models and execution

| Module | Role | Input → output | Permission/status |
|---|---|---|---|
| c_Teacher_IN | execution request builder | task/context/capabilities → ExecutionRequest | bounded context |
| c_Teacher_OUT | error classifier | result → RetryProposal/classification | cannot repeat side effects |
| AI_MODEL_ORCHESTRA | model registry | requirements → candidates/health | registry only |
| model_assembler | route candidate ranking | task + resources → ranked candidates | no acceptance |
| c_AI_Hermes | provider adapter/dashboard | provider request → model response | credentials excluded |
| c_Bionic_SLI | provider adapter | request → response/health | route must be admitted |
| c_LMLink_Bionic | provider adapter | request → response/health | route must be admitted |
| c_Auto_Dewiar | provider/automation adapter | request → response | route must be admitted |
| executor sandbox | isolated execution | bounded step + lease → receipt | deny-by-default FS/network |
| c_AI_POLICE | action authorization | proposed action → allow/deny | policy boundary |
| c_AI_CUSTOMS | trust/data classification | payload → class/handling | boundary, not inference |
| c_Doctrine_Guardian / Guardian | correctness/policy check | claim/plan → PASS/FAIL/UNKNOWN | cannot self-approve truth |
| c_AI_VERIFIER | semantic/evidence verification | result + evidence → verdict | can return UNKNOWN |
| c_AI_SUPERVISOR | acceptance gate | verdict + criteria → accept/reject | only acceptance authority |
| internal verifier | technical integrity | receipt/schema/hash → technical verdict | no semantic acceptance |

## Presentation, maps and portal

| Module | Role | Input → output | Permission/status |
|---|---|---|---|
| c_AI_DASHBOARD_API / c_DASHBOARD_API | dashboard data | state → API view | same backend as MCP |
| c_DASHBOARD_WEB | human view | API → dashboard | presentation only |
| c_3D_GRAPH_EDITOR | canonical graph editor | graph JSON → maps/spec | DESIGN/VALIDATE/SIMULATE |
| c_InfoGraf | infographic renderer | manifest → visual | derived view |
| c_LogicSchematic | schematic renderer | manifest → schematic/provenance | derived view |
| c_Obsidian | offline diagram view | bounded text → SVG/diagram | no runtime |
| c_mirror | portal discovery mirror | identity/capabilities → metadata | transport only |
| Portal Hub | peer boundary | metadata → authenticated channel | discovery ≠ authorization |
| c_AI_ALL_CHAT | communication adapter | message → channel event | no secrets |
| c_AI_VOICE_COMMAND | voice adapter | speech → intent candidate | verifier required |
| c_DXEmoji | presentation adapter | accepted result → symbols | symbols never replace evidence |

## Tool-selection checklist

1. Is the request read, plan, execute, verify, archive or present?
2. Load Semantic Memory by phrase/intent/time before/after; then Human Memory cards.
3. Check Guardian/Police/Customs policy and required flags.
4. For execution, require exact target, fresh resources, lease, idempotency key and bounded sandbox.
5. For completion, require receipt, verifier evidence and supervisor acceptance.
6. For history, Archivist records revision/diff/rollback; Journal records status and next action.
7. For diagrams, use one canonical manifest and derive all views.
8. For unknown/missing evidence, return UNKNOWN and stop blind retry.
9. Never expose secrets or raw chat.
10. Mark every result CHECKED_NOW, FROM_LOG, SIMULATION or UNVERIFIED.

## Coverage boundary

The aiWorkBook read-only overview reported 77 registered modules, 130 working directories, 88 AGENTS.md and 127 README locations. This file lists the known C_* roles needed for startup; it is not proof that every registered module is live. A complete inventory requires reading the workspace registry and each module's own README/AGENTS with source hashes.


## Operations rules

Read [task batching and golden rules](../operations/task-batching-and-golden-rules.md) before selecting tools. Use the 10 queued / 5 execute / 5 reconcile ceiling and the three-role review; record every cycle in the repository journal.
