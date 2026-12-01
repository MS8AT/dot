# AI_LINK Orchestra Structure

Status: DRAFT / sanitized operational map
Date: 2026-11-30

## 1. Purpose

AI_LINK is a coordinated system of local AI nodes. Code Mode plans and analyzes; the deterministic runtime controls state, permissions, leases, execution and acceptance.

## 2. Node roles

- Node 20: manager/master and state authority.
- Node 8: worker and reserve.
- Node 21: worker and reserve.
- External peers are outside a local node boundary and are never treated as internal workers.

## 3. Shared view

- Web dashboard: human view of the shared state.
- MCP/Code Mode: machine view of the same state.
- Both must read one State Backend. Neither view creates an independent truth.
- c_AI_TASK_MANAGER owns business task state, queue, dispatch and lease.

## 4. Main flow

User goal
→ bounded memory/context
→ Code Mode planner
→ God/Teacher/Master decision board
→ policy and risk check
→ target/readiness check
→ Task Manager lease
→ allowlisted executor/provider
→ receipt
→ technical verifier
→ semantic verifier
→ supervisor acceptance
→ audit and memory event.

## 5. Team roles and flags

- God / c_God_Architect: objective, meaning, limits and acceptance criteria.
- Teacher / c_Teacher_IN + c_Teacher_OUT: evidence, provenance, context and unknowns.
- Master / c_AI_TASK_MANAGER + c_AI_SUPERVISOR: executable plan, lease, verification and final gate.

Required flags are:
god_scope_ok, teacher_evidence_ok, master_plan_ok, risk_review_ok, team_quorum_ok, owner_approval_ok, target_ready, lease_valid, receipt_valid, verification_passed.

Execution is allowed only when policy permits, quorum is true, the target is ready and the lease is valid. ACCEPTED is impossible without a valid receipt, verification_passed and all required acceptance criteria.

## 6. Reliability

- Heartbeat and readiness describe current node evidence.
- Queue and lease are owned by Task Manager.
- Receipts prove what actually happened.
- Idempotency prevents duplicate side effects.
- A stale heartbeat, missing receipt or ambiguous side effect becomes UNKNOWN/RECONCILING, never blind retry.
- The supervisor must not mark PASS merely because the last visual step was reached.

## 7. Editor, runtime and portal

- Architecture editor: DESIGN, VALIDATE and SIMULATE only.
- Runtime Control Plane: durable state machine, policy, lease, evidence and provenance.
- Execution Plane: sandboxed, allowlisted provider/tool operations.
- Portal/c_mirror: discovery, transport and capability metadata; not an inference worker.

## 8. Memory and provenance

Memory is bounded context, not automatic truth. Every accepted claim or result keeps source, time, evidence references, input/model/tool digests and receipt references. Indexes contain sanitized summaries, not raw credentials or private conversation dumps.

## 9. Status vocabulary

- CHECKED_NOW: verified by a live read-only check.
- FROM_LOG: taken from saved evidence.
- SIMULATION: no real node or model execution.
- UNVERIFIED: no adequate evidence.

## 10. Secret boundary

Never store passwords, tokens, cookies, private keys, .env/auth.json files, credential stores, raw chat exports or personal data in this repository. Public documents may contain roles, schemas, safe status labels and non-sensitive hashes only.
