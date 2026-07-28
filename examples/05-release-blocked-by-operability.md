# Example 5 — Release Blocked By Missing Operability

## Input Boundary

Product and test acceptance pass, but the release has no verified rollback, no alert for its critical dependency, and no restore evidence.

## Minimum Route

1. Operations records missing evidence instead of treating it as a documentation task.
2. Operations issues `BLOCKED` with the exact missing capabilities and owners.
3. Developer or Architect supplies required hooks or design changes.
4. Tester reruns affected failure scenarios.
5. Operations demonstrates rollback, alert, and restore evidence.
6. Project Manager integrates the result; human owner retains production authority.

## Evidence Chain

- failed or absent rollback rehearsal;
- missing dependency health signal;
- required change and owner;
- new executed evidence;
- remaining risk and production decision.

## Deliberately Excluded

- no `PASS WITH CONDITIONS` for an unrecoverable critical path;
- no production release based on schedule pressure;
- no silent acceptance of missing restore evidence.

## Decision Artifact

The reopened Gate preserves the original block, the corrective evidence, and the later verdict so the decision history remains auditable.
