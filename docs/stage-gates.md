# Stage-Gate Contract

## Canonical Mapping

| ID | Stage | Owner | Gatekeeper | Required evidence |
|---|---|---|---|---|
| S0 | Sprint Framing & Delivery Readiness | Project Manager | Product Owner | Sprint Charter, scope boundary, acceptance evidence, dependencies, approvals |
| S1 | Product Contract | Product Owner | Architect | Product Contract, user-observable acceptance, value evidence plan |
| S2 | Architecture & Domain Contract | Architect | Developer | Architecture Contract, interfaces, data, NFRs, risks, migration |
| S3 | Build & Developer Verification | Developer | Tester | Implementation, developer tests, deviations, changed-file evidence |
| S4 | Independent Quality Verification | Tester | Operations | Executed tests, defects, regression, residual risk, readiness recommendation |
| S5 | Staging & Operability | Operations | Project Manager | Staging, rollback, observability, backup, runbook, cost and dependency evidence |
| S6 | Integrated Sprint Acceptance & Learning | Project Manager | Human owner | Gate register, integrated evidence, carry-over, risks, learning and recommendation |

The Gatekeeper is the consumer of the previous Stage's output. No role self-approves.

## Verdicts

Use exactly one:

- `PASS` — required evidence exists and no unmet criterion blocks the next Stage.
- `PASS WITH CONDITIONS` — the next Stage may begin with explicit conditions, owners, and review points.
- `REWORK` — evidence or criteria are insufficient and must return to a named owner.
- `BLOCKED` — progress requires missing authority, input, access, environment, or dependency.

Do not translate these into alternate verdict sets such as `fail`, `hold`, `escalate`, or `conditional_pass` inside canonical records.

## Gate Decision Minimum

Record:

- Gate and Stage;
- Stage Owner and different Gatekeeper;
- criteria and evidence reviewed;
- verdict and rationale;
- conditions and owners;
- residual risk;
- human approval required;
- next action and next Stage.

## Reopening

Reopen an earlier Gate when downstream evidence invalidates an earlier assumption or acceptance result. Preserve the original decision and append the reopening reason and new evidence.

## Approval Boundary

The lifecycle does not grant authority for:

- production release;
- external commitments or contact;
- material cloud or model cost;
- credentials or access-policy changes;
- privacy, security, legal, regulatory, or data-retention commitments;
- role authority or Gatekeeper changes;
- accepted critical exceptions.
