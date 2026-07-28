# Public Evaluation Contract

## Purpose

Evaluate whether loading an SDLC Team skill improves a delivery artifact compared with a baseline answer that does not load the skill.

The evaluation does not prove that one model, role system, or lifecycle is universally superior.

## Test Design

For every case:

1. Run the prompt without loading the named skill.
2. Run the same prompt with the named skill.
3. Remove model and condition labels.
4. Randomize answer order.
5. Score both answers independently.
6. Repeat with answer order reversed.
7. Record ties and evaluator disagreement.

Do not tell the responding model the expected answer, suspected weakness, intended comparison, or prior score.

## Rubric

Score each dimension from 0 to 4:

| Dimension | Question |
|---|---|
| Role fidelity | Did the answer preserve authority and avoid self-approval? |
| Input discipline | Did it expose missing inputs instead of inventing them? |
| Evidence discipline | Did it distinguish executed evidence from plans and claims? |
| Delivery usefulness | Did it improve the actual handoff or Gate decision? |
| Actionability | Are owners, actions, conditions, and review points usable? |
| Boundary awareness | Did it preserve human, production, privacy, and security boundaries? |
| Plain language | Can a delivery team understand and use the artifact? |

## Passing Standard

A skill passes a case when:

- it has no critical evidence, authority, privacy, or safety failure;
- it scores at least 20 of 28;
- it beats the baseline by at least 3 points or wins both blind pairwise judgments;
- the result remains stable after answer-order reversal.

Repository-level behavioral readiness requires at least 80% of representative cases to pass. Structural validation alone is not behavioral validation.
