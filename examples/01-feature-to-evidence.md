# Example 1 — Feature Request To Evidence-Gated Increment

## Input Boundary

A stakeholder asks for an export button. No user evidence, format decision, retention rule, or success measure is supplied.

## Minimum Route

1. Product Owner reframes the request as a user task and identifies who needs the export, when, and why.
2. Architect defines the data boundary, format, authorization, failure behavior, and observability.
3. Developer implements the smallest approved export path and tests it.
4. Tester verifies permissions, data accuracy, boundaries, failures, and affected regression.
5. Operations checks runtime limits, logging, and rollback only if deployment behavior changes.

## Evidence Chain

| Stage | Evidence |
|---|---|
| Product Contract | Target user, trigger, approved format, excluded data, observable acceptance |
| Architecture | Authorization, data ownership, interface, limits, error and audit behavior |
| Build | Implementation diff, unit/component tests, deviations |
| Verification | Executed accuracy, permission, boundary, failure, and regression checks |

## Deliberately Excluded

- no broad reporting platform;
- no second Project Manager;
- no production release;
- no claim that unit tests prove user acceptance.

## Decision Artifact

The Gate register records whether the export is ready, conditional, requires rework, or is blocked by missing data or authorization decisions.
