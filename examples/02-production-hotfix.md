# Example 2 — Production Hotfix Without Process Theatre

## Input Boundary

A confirmed defect breaks login for a subset of users. Product intent and architecture are unchanged. Production action still requires human authorization.

## Minimum Route

1. Project Manager identifies the current Stage and constrains scope to the defect.
2. Developer reproduces the failure, implements the smallest reversible fix, and runs focused regression.
3. Tester independently reproduces the original failure and verifies the fix and adjacent paths.
4. Operations prepares deployment, health, rollback, and monitoring evidence.
5. Human owner authorizes or rejects production release.

## Evidence Chain

- failing reproduction before the change;
- changed files and focused tests;
- independent verification after the change;
- deployment and rollback procedure;
- health signal and decision threshold.

## Deliberately Excluded

- no new product discovery Stage;
- no unrelated refactor;
- no automatic production release;
- no self-approval by Developer or Operations.

## Decision Artifact

A concise decision pack presents defect impact, evidence, rollback, residual risk, and the production authorization request.
