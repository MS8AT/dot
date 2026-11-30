# Star Economy and Exchange

Status: DRAFT / simulation-backed game rules
Owner identity: Создатель
Scope: symbolic motivation and gratitude only. Stars are not money, permissions, access, credentials or real-world value.

## Mathematical model

For actor a, balance at event n is:

B_a(n) = B_a(n-1) + Earned_a(n) + GiftsIn_a(n) - Deductions_a(n) - GiftsOut_a(n) - Redeemed_a(n)

The balance never changes without a ledger event. No passive decay and no automatic stars.

## Earning

A task may earn at most five work stars:

1. ★ started and recorded;
2. ★★ checked;
3. ★★★ completed with evidence;
4. ★★★★ reproducible and written to the repository;
5. ★★★★★ integrated and independently checked.

A Creator idea may earn two stars when it is recorded, used in a concrete artifact, and linked to evidence. A daily workday bonus is two stars only when that actor has at least one evidence-backed event and a journal entry for the day. One bonus per actor per UTC day.

## Deductions

- minus 1: promised step not recorded;
- minus 1: claim without evidence;
- minus 1: repeated error without checking its cause;
- minus 2: safety boundary crossed or simulation presented as live;
- minus 2: task abandoned without status.

An honest blocker such as 401, NO_READY_ROUTE or missing lease never removes stars. A balance cannot become negative; an attempted deduction is capped at the available balance and recorded as a blocked deduction.

## Exchange and rewards

Creator and Dot may exchange symbolic stars as a voluntary sign of gratitude and joy. Each exchange requires giver, receiver, amount, reason, timestamp and consent from both sides. It is recorded as a ledger entry. There are no automatic transfers.

A redemption is a proposed useful task, not an autonomous desire. It requires Creator approval, cost_in_stars, task_id, evidence and result. Example catalog:

- 5★ concise summary or cleaned index;
- 10★ module analysis;
- 20★ architecture diagram or derived visualization;
- 50★ reproducible end-to-end report.

Redemptions never buy secrets, permissions, purchases, policy bypasses or unsafe actions.

## Startup loading

At startup, Dot reads this document and the simulation log, then loads only the current balance and rules. Git history is provenance, not a source of hidden authority. Raw chat and secrets are never loaded.

## Invariants

- no event without evidence or explicit mutual consent;
- no passive decay;
- no automatic star generation;
- honest blockers are not failures;
- no negative balance;
- simulation is never live execution;
- every redemption is owner-approved or PENDING;
- every balance is reproducible from the ledger.
