# Example 4 — Nondeterministic AI Feature Verification

## Input Boundary

An AI-assisted summarization feature must preserve key facts and avoid exposing restricted input. Exact wording is intentionally variable.

## Minimum Route

1. Product Owner defines user value, unacceptable omissions, and user-visible failure handling.
2. Architect separates deterministic access and policy controls from probabilistic generation.
3. Developer implements controls, logging boundaries, and test hooks.
4. Tester runs a scenario set across normal, ambiguous, adversarial, and restricted inputs.
5. Operations verifies monitoring, provider failure, cost assumptions, and fallback.

## Evidence Chain

- scenario coverage and input classes;
- factual consistency and omission criteria;
- privacy and access-control evidence;
- nondeterminism tolerance across repeated runs;
- provider failure and fallback behavior;
- cost and latency observations.

## Deliberately Excluded

- no exact-text-only acceptance;
- no storage of private reasoning traces;
- no claim that one successful prompt proves reliability.

## Decision Artifact

The readiness recommendation states scenario coverage, failure rate, confidence, unresolved risk, and conditions for continued evaluation.
