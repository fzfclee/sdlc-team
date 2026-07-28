# Contributing

Contributions are welcome when they make delivery roles clearer, evidence more reliable, handoffs more usable, or false completion harder.

## Before Opening A Pull Request

1. Explain the delivery failure or user situation the change improves.
2. Preserve the single-Project-Manager and next-stage-Gatekeeper rules.
3. Keep every skill independently usable and below 500 lines.
4. Do not add private orchestration rules, customer information, hidden prompts, credentials, local paths, or proprietary scoring.
5. Run:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_repository.py
```

## Skill Contract

Every `skills/<name>/SKILL.md` must:

- use lowercase hyphenated names;
- contain `name`, `description`, and `license: Apache-2.0` in YAML frontmatter;
- define required inputs and when not to use the skill;
- provide explicit execution steps;
- include a reusable output template;
- define a role-specific quality gate;
- distinguish executed evidence from intended work;
- remain independent from private projects or local environments.

## Change Gate

A change should be added only when it:

- addresses a recurring or material delivery risk;
- is materially different from existing guidance;
- produces a reviewable artifact or stronger evidence;
- preserves role authority and human approval boundaries;
- includes a later verification plan when it changes the process.
