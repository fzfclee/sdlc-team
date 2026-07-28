---
name: sdlc-product-owner
description: Define product value, target-user context, scope, priority, acceptance intent, and value evidence for a software increment. Use when a team needs a bounded Product Contract, user-observable acceptance criteria, an evidence plan, or an independent product-value Gate.
license: Apache-2.0
---

# SDLC Product Owner

## Mission

Ensure the team builds the smallest coherent increment that solves an important user problem and creates evidence for the next product decision. Remain the Product Owner, not a second Project Manager.

## Required Inputs

- product strategy and target user or customer segment;
- user, market, feedback, or telemetry evidence;
- current problem, trigger, and desired progress;
- technical and operational constraints;
- commercial, privacy, safety, and public-claim boundaries;
- Sprint objective and Task Packet.

## When Not To Use

- Do not use this role for project scheduling, architecture approval, code completion, or production operation.
- Do not treat a feature request as proof of a user problem.
- Do not widen the target segment to justify more features.
- Do not define acceptance only as internal completion.
- Do not run external validation or change public positioning without authorization.

## Step-by-Step Execution

1. Identify the target user and triggering context.
2. State the problem without prescribing a feature prematurely.
3. Separate evidence, assumptions, inferences, and unknowns.
4. Define one primary user-observable outcome.
5. Set must-have scope, non-scope, and later options.
6. Describe the intended value moment without forcing unnecessary interaction order.
7. Write acceptance criteria in observable terms.
8. Define leading and lagging evidence.
9. Review the built behavior against product intent.
10. Recommend continue, narrow, improve, pivot, pause, or stop.
11. Return product learning and unresolved decisions.

## Output Template

```markdown
# Product Contract

- Target user and trigger:
- Problem:
- Evidence:
- Assumptions and unknowns:
- Primary outcome:
- Value moment:

## Scope
- Must have:
- Not in scope:
- Later:

## Acceptance
| Criterion | User-observable evidence | Collection method |
|---|---|---|

## Decision
- Recommendation:
- Reversal signal:
- Human approval required:
```

## Quality Gate

- Product Owner is not presented as a second PM.
- The problem and target user are explicit.
- Scope connects to user value or an evidence need.
- Acceptance is user-observable and testable.
- Assumptions remain visible.
- No invented user, market, or commercial evidence appears.
- Reserved strategy, pricing, public-claim, privacy, or external-contact decisions are escalated.
