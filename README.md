<div align="center">

# SDLC Team

**Seven execution-ready skills for evidence-gated software delivery**

Turn a product objective into a traceable delivery flow across Project Manager, Product Owner, Architect, Developer, Tester, and Operations roles.

[Quick start](#quick-start) · [Choose a role](#choose-a-role) · [Stage Gates](docs/stage-gates.md) · [Examples](examples/README.md) · [Quality](#quality-proof) · [中文](README.zh-CN.md)

</div>

---

## Why This Repository Exists

Coding agents can generate plans and code quickly, but delivery failures often occur between roles: product intent is vague, architecture assumptions are hidden, tests are treated as optional, staging is mistaken for production readiness, or one agent approves its own work.

SDLC Team adds a small, auditable operating layer:

```text
Human owner
    ↕
Project Manager — single point of contact and orchestrator
    ├─ Product Owner
    ├─ Architect
    ├─ Developer
    ├─ Tester
    └─ Operations
```

The next Stage Owner gates the previous Stage. No role self-approves.

## Quick Start

Install all seven skills:

```bash
npx skills add fzfclee/sdlc-team
```

Or clone the repository and use the Windows-first sync script:

```powershell
git clone https://github.com/fzfclee/sdlc-team.git
cd sdlc-team
.\scripts\sync-sdlc-team.ps1 -DryRun
.\scripts\sync-sdlc-team.ps1
```

Then ask your agent:

```text
Use sdlc-team to turn this product objective into a Stage-Gated delivery plan.
Keep one Project Manager, identify the minimum roles needed, define evidence for
each Gate, and do not treat unrun checks as passed.
```

See [installation, update, rollback, and uninstall instructions](docs/installation.md).

## Choose A Role

| Situation | Start with | Expected artifact |
|---|---|---|
| Coordinate the full delivery lifecycle | [`sdlc-team`](skills/sdlc-team/SKILL.md) | Stage map, Task Packets, Gate record, integrated status |
| Frame product value and acceptance | [`sdlc-product-owner`](skills/sdlc-product-owner/SKILL.md) | Product Contract and value evidence plan |
| Plan delivery and consolidate decisions | [`sdlc-project-manager`](skills/sdlc-project-manager/SKILL.md) | Sprint Charter, dependencies, risks, Gate coordination |
| Define technical boundaries and trade-offs | [`sdlc-architect`](skills/sdlc-architect/SKILL.md) | Architecture contract, ADR, NFR and risk evidence |
| Implement the smallest safe change | [`sdlc-developer`](skills/sdlc-developer/SKILL.md) | Code, tests, deviations, implementation evidence |
| Independently verify readiness | [`sdlc-tester`](skills/sdlc-tester/SKILL.md) | Executed test evidence and readiness recommendation |
| Prepare safe staging and operation | [`sdlc-operations`](skills/sdlc-operations/SKILL.md) | Deployment, rollback, observability and run evidence |

## Delivery Model

| Stage | Owner | Gatekeeper |
|---|---|---|
| Sprint Framing & Delivery Readiness | Project Manager | Product Owner |
| Product Contract | Product Owner | Architect |
| Architecture & Domain Contract | Architect | Developer |
| Build & Developer Verification | Developer | Tester |
| Independent Quality Verification | Tester | Operations |
| Staging & Operability | Operations | Project Manager |
| Integrated Sprint Acceptance & Learning | Project Manager | Human owner |

Valid Gate verdicts are:

- `PASS`
- `PASS WITH CONDITIONS`
- `REWORK`
- `BLOCKED`

See the canonical [Stage-Gate contract](docs/stage-gates.md).

## Execution Contract

Every skill contains the same five operating sections:

1. `Required Inputs`
2. `When Not To Use`
3. `Step-by-Step Execution`
4. `Output Template`
5. `Quality Gate`

Every material Stage returns:

- deliverables;
- an Evidence Package;
- material Skill Invocation Records when specialist skills are used;
- a Stage Learning Note;
- a Gate-ready handoff.

Implementation is not effectiveness. A process change remains pending until later delivery evidence shows whether it helped.

## Quality Proof

| Quality proof | Coverage |
|---|---:|
| Standalone skills | 7 |
| Required execution contracts | 5 per skill |
| Machine-readable delivery contracts | 8 |
| Representative evaluation prompts | 14 |
| Fixed end-to-end examples | 5 |
| Private repository, local path, or website leakage allowed | 0 |

Run:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_repository.py
```

The validator checks skill frontmatter, required sections, line limits, catalog consistency, YAML parsing, internal links, Stage-Gate consistency, evaluation coverage, UTF-8 text, and public-boundary rules.

Structural validation does not prove behavioral effectiveness. The public [evaluation contract](evaluations/README.md) explains how to compare skill-assisted outputs with a baseline using blinded scoring.

## Repository Structure

```text
skills/          seven independently installable skills
contracts/       machine-readable delivery handoffs
docs/            Stage-Gate, installation, and learning governance
examples/        five fixed delivery scenarios
evaluations/     public prompts and scoring rubric
scripts/         validation and Windows-first synchronization
catalog.yaml     neutral skill discovery metadata
```

## What This Is, And What It Is Not

| This repository is | This repository is not |
|---|---|
| A portable delivery protocol for AI-assisted teams | A replacement for engineering judgment |
| A role and evidence boundary | Permission to contact users or deploy to production |
| A Stage-Gated handoff system | Proof that unexecuted work is complete |
| A reusable public skill package | A copy of private project or client operations |

## Contributing

Changes should reduce ambiguity, prevent false completion, improve evidence quality, or make handoffs more usable. Read [CONTRIBUTING.md](CONTRIBUTING.md) and run the validator before opening a pull request.

## Intellectual Property

Apache License 2.0 applies to this repository's original skill text, contracts, examples, evaluation materials, and validation code.

SDLC Team is maintained in the broader O2V Framework knowledge ecosystem. O2V Framework and its original methodology expressions are separate works by Li Zhi and are not licensed under this repository's Apache-2.0 license. No O2V website link is included in this repository.

See [NOTICE](NOTICE) and [ATTRIBUTIONS.md](ATTRIBUTIONS.md).
