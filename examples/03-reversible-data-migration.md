# Example 3 — Reversible Data Migration

## Input Boundary

A schema change is needed to support a new field. Data volume, compatibility window, and rollback behavior are known; production execution is not authorized.

## Minimum Route

1. Architect defines old/new compatibility, ownership, constraints, backfill, monitoring, and rollback.
2. Developer implements expand-and-contract changes and migration tests.
3. Tester verifies forward, backward, partial, retry, and corrupted-input scenarios.
4. Operations rehearses migration and rollback in an approved non-production environment.

## Evidence Chain

| Concern | Evidence |
|---|---|
| Compatibility | Old and new application versions against transitional schema |
| Integrity | Counts, constraints, sampled records, failure handling |
| Reversibility | Timed rollback or restore rehearsal |
| Operability | Logs, progress metrics, alert thresholds, runbook |

## Deliberately Excluded

- no destructive production command;
- no irreversible cutover without approval;
- no assumption that a successful dry run guarantees production success.

## Decision Artifact

The final Gate records readiness, conditions, rollback thresholds, responsible owners, and the separate production decision.
