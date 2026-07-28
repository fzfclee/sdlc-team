# Evidence-Backed Process Evolution

## Principle

Implementation is not effectiveness.

Change the delivery process only when evidence identifies a reusable root cause, the smallest corrective change is clear, authority boundaries remain intact, and a later verification point exists.

## Canonical Lifecycle

```text
Stage Learning Note
→ duplicate and recurrence check
→ Class A / B / C review
→ accepted or rejected change
→ implementation
→ implemented_pending_verification
→ later delivery evidence
→ effective, ineffective, superseded, rolled back, or retired
```

## Change Classes

- **Class A:** wording, navigation, examples, checklist clarification, or non-authority-changing evidence fields.
- **Class B:** mandatory Stage output, cross-role handoff, Gate criterion, or multi-role contract change.
- **Class C:** role authority, Gate ownership, human approval, production, privacy, security, legal, public commitment, or material cost.

Class C requires explicit human approval.

## Duplicate Control

Before creating a process change, compare:

- affected role, Stage, contract, Gate, or checklist;
- root cause;
- intended outcome;
- proposed operating change;
- prior evidence and related changes.

Merge an exact duplicate by adding evidence and recurrence. Create a related entry only when the difference and independent verification condition are explicit.

## Anti-Churn

Do not repeatedly edit the same rule inside one Sprint unless a blocker, critical defect, new contradictory evidence, or human-reserved decision requires it. Allow a real delivery cycle to test the prior change.

## Verification Evidence

Useful evidence includes:

- reduced clarification or rework;
- higher first-pass Gate acceptance;
- a previously missed defect being caught;
- stronger product, architecture, test, or operational evidence;
- fewer duplicate rules or unnecessary skill invocations;
- faster delivery without material quality loss;
- explicit downstream confirmation.

Absence of complaints is not proof.
