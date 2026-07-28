#!/usr/bin/env python3
"""Validate SDLC Team structure, contracts, links, and public boundaries."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
CONTRACTS_DIR = ROOT / "contracts"
EXPECTED_SKILLS = {
    "sdlc-team",
    "sdlc-project-manager",
    "sdlc-product-owner",
    "sdlc-architect",
    "sdlc-developer",
    "sdlc-tester",
    "sdlc-operations",
}
REQUIRED_SECTIONS = {
    "## Required Inputs",
    "## When Not To Use",
    "## Step-by-Step Execution",
    "## Output Template",
    "## Quality Gate",
}
EXPECTED_CONTRACTS = {
    "sprint_charter",
    "task_packet",
    "evidence_package",
    "gate_decision",
    "stage_learning_note",
    "skill_invocation_record",
    "process_change",
    "sprint_acceptance",
}
GATE_VERDICTS = ["PASS", "PASS WITH CONDITIONS", "REWORK", "BLOCKED"]
STAGE_ROWS = [
    ("Sprint Framing & Delivery Readiness", "Project Manager", "Product Owner"),
    ("Product Contract", "Product Owner", "Architect"),
    ("Architecture & Domain Contract", "Architect", "Developer"),
    ("Build & Developer Verification", "Developer", "Tester"),
    ("Independent Quality Verification", "Tester", "Operations"),
    ("Staging & Operability", "Operations", "Project Manager"),
    ("Integrated Sprint Acceptance & Learning", "Project Manager", "Human owner"),
]
FORBIDDEN_PATTERNS = {
    "private consumer repository": re.compile(r"\bCLEAR-Kernel\b", re.IGNORECASE),
    "private project name": re.compile(r"\bKongming\b", re.IGNORECASE),
    "private skill package": re.compile(r"\bs2a-magic\b", re.IGNORECASE),
    "private knowledge base": re.compile(r"zhi-consulting-knowledge-base", re.IGNORECASE),
    "Windows user path": re.compile(r"[A-Za-z]:\\Users\\"),
    "O2V website URL": re.compile(r"https?://(?:www\.)?o2vframework\.com", re.IGNORECASE),
}
REQUIRED_ASSETS = [
    "README.md",
    "README.zh-CN.md",
    "LICENSE",
    "NOTICE",
    "ATTRIBUTIONS.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "CHANGELOG.md",
    "catalog.yaml",
    "docs/installation.md",
    "docs/stage-gates.md",
    "docs/self-evolution.md",
    "evaluations/README.md",
    "evaluations/representative-cases.yaml",
    "examples/README.md",
    "scripts/sync-sdlc-team.ps1",
]


def read_utf8(path: Path, errors: list[str]) -> str:
    try:
        raw = path.read_bytes()
        text = raw.decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        errors.append(f"{path.relative_to(ROOT)}: not readable UTF-8 ({exc})")
        return ""
    if raw.startswith(b"\xef\xbb\xbf"):
        errors.append(f"{path.relative_to(ROOT)}: contains UTF-8 BOM")
    if "\ufffd" in text:
        errors.append(f"{path.relative_to(ROOT)}: contains replacement characters")
    return text


def validate_skill(path: Path, errors: list[str]) -> None:
    text = read_utf8(path, errors)
    name = path.parent.name
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        errors.append(f"{path.relative_to(ROOT)}: invalid skill directory name")

    frontmatter_match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.DOTALL)
    if not frontmatter_match:
        errors.append(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
        return
    try:
        frontmatter = yaml.safe_load(frontmatter_match.group(1))
    except yaml.YAMLError as exc:
        errors.append(f"{path.relative_to(ROOT)}: invalid frontmatter YAML ({exc})")
        return

    if set(frontmatter or {}) != {"name", "description", "license"}:
        errors.append(
            f"{path.relative_to(ROOT)}: frontmatter must contain name, description, and license"
        )
    if frontmatter.get("name") != name:
        errors.append(f"{path.relative_to(ROOT)}: frontmatter name does not match directory")
    if frontmatter.get("license") != "Apache-2.0":
        errors.append(f"{path.relative_to(ROOT)}: license must be Apache-2.0")
    if len(str(frontmatter.get("description", "")).strip()) < 80:
        errors.append(f"{path.relative_to(ROOT)}: description is too short for reliable triggering")

    missing = sorted(section for section in REQUIRED_SECTIONS if section not in text)
    if missing:
        errors.append(f"{path.relative_to(ROOT)}: missing required sections {missing}")
    if len(text.splitlines()) > 500:
        errors.append(f"{path.relative_to(ROOT)}: exceeds 500-line progressive-disclosure limit")

    openai_path = path.parent / "agents" / "openai.yaml"
    if not openai_path.is_file():
        errors.append(f"{openai_path.relative_to(ROOT)}: missing UI metadata")
    else:
        try:
            openai = yaml.safe_load(read_utf8(openai_path, errors))
        except yaml.YAMLError as exc:
            errors.append(f"{openai_path.relative_to(ROOT)}: invalid YAML ({exc})")
        else:
            interface = (openai or {}).get("interface", {})
            short = str(interface.get("short_description", ""))
            prompt = str(interface.get("default_prompt", ""))
            if not 25 <= len(short) <= 64:
                errors.append(
                    f"{openai_path.relative_to(ROOT)}: short_description must be 25-64 characters"
                )
            if f"${name}" not in prompt:
                errors.append(
                    f"{openai_path.relative_to(ROOT)}: default_prompt must mention ${name}"
                )


def validate_catalog(errors: list[str]) -> None:
    path = ROOT / "catalog.yaml"
    try:
        catalog = yaml.safe_load(read_utf8(path, errors))
    except yaml.YAMLError as exc:
        errors.append(f"catalog.yaml: invalid YAML ({exc})")
        return

    entries = (catalog or {}).get("skills", [])
    names = [entry.get("name") for entry in entries]
    if catalog.get("version") != "v0.6.0":
        errors.append("catalog.yaml: version must be v0.6.0")
    if catalog.get("skill_count") != 7:
        errors.append("catalog.yaml: skill_count must be 7")
    if len(names) != len(set(names)):
        errors.append("catalog.yaml: duplicate skill names")
    if set(names) != EXPECTED_SKILLS:
        errors.append("catalog.yaml: names do not match skill directories")
    for entry in entries:
        expected_source = f"skills/{entry.get('name')}/SKILL.md"
        if entry.get("source") != expected_source:
            errors.append(f"catalog.yaml: source mismatch for {entry.get('name')}")


def validate_contracts(errors: list[str]) -> None:
    found: dict[str, dict] = {}
    for path in sorted(CONTRACTS_DIR.glob("*.schema.yaml")):
        try:
            data = yaml.safe_load(read_utf8(path, errors))
        except yaml.YAMLError as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid YAML ({exc})")
            continue
        contract = (data or {}).get("contract")
        if not contract:
            errors.append(f"{path.relative_to(ROOT)}: missing contract name")
            continue
        found[contract] = data
        required = data.get("required", [])
        fields = data.get("fields", {})
        missing_fields = sorted(set(required) - set(fields))
        if missing_fields:
            errors.append(
                f"{path.relative_to(ROOT)}: required fields not declared {missing_fields}"
            )

    if set(found) != EXPECTED_CONTRACTS:
        errors.append(
            f"contracts: expected {sorted(EXPECTED_CONTRACTS)}, found {sorted(found)}"
        )
    gate = found.get("gate_decision", {})
    if gate.get("verdicts") != GATE_VERDICTS:
        errors.append("gate_decision: canonical verdicts do not match")


def validate_stage_mapping(errors: list[str]) -> None:
    readme = read_utf8(ROOT / "README.md", errors)
    stage_doc = read_utf8(ROOT / "docs" / "stage-gates.md", errors)
    for stage, owner, gatekeeper in STAGE_ROWS:
        readme_row = f"| {stage} | {owner} | {gatekeeper} |"
        if readme_row not in readme:
            errors.append(f"README.md: missing canonical Stage row for {stage}")
        expected_doc_fragment = f"| {stage} | {owner} | {gatekeeper} |"
        if expected_doc_fragment not in stage_doc:
            errors.append(f"docs/stage-gates.md: missing canonical Stage row for {stage}")
    for verdict in GATE_VERDICTS:
        if verdict not in readme or verdict not in stage_doc:
            errors.append(f"Stage-Gate documentation: missing verdict {verdict}")


def validate_examples_and_evaluations(errors: list[str]) -> None:
    examples = sorted((ROOT / "examples").glob("[0-9][0-9]-*.md"))
    if len(examples) != 5:
        errors.append(f"examples: expected 5 numbered examples, found {len(examples)}")

    cases_path = ROOT / "evaluations" / "representative-cases.yaml"
    try:
        cases = yaml.safe_load(read_utf8(cases_path, errors))
    except yaml.YAMLError as exc:
        errors.append(f"evaluations/representative-cases.yaml: invalid YAML ({exc})")
        return
    entries = (cases or {}).get("cases", [])
    ids = [entry.get("id") for entry in entries]
    if len(entries) != 14:
        errors.append(f"evaluations: expected 14 cases, found {len(entries)}")
    if len(ids) != len(set(ids)):
        errors.append("evaluations: duplicate case ids")
    represented = {entry.get("skill") for entry in entries}
    if represented != EXPECTED_SKILLS:
        errors.append("evaluations: every skill must have representative cases")


def validate_links(errors: list[str]) -> None:
    link_pattern = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
    for path in ROOT.rglob("*.md"):
        text = read_utf8(path, errors)
        for target in link_pattern.findall(text):
            target = target.strip().split("#", 1)[0]
            if not target or re.match(r"^(?:https?://|mailto:)", target):
                continue
            resolved = (path.parent / target).resolve()
            try:
                resolved.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{path.relative_to(ROOT)}: link escapes repository ({target})")
                continue
            if not resolved.exists():
                errors.append(f"{path.relative_to(ROOT)}: broken link ({target})")


def validate_public_boundary(errors: list[str]) -> None:
    text_suffixes = {".md", ".yaml", ".yml", ".py", ".ps1", ".txt", ""}
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix.lower() not in text_suffixes:
            continue
        if path == Path(__file__).resolve():
            continue
        text = read_utf8(path, errors)
        for label, pattern in FORBIDDEN_PATTERNS.items():
            if pattern.search(text):
                errors.append(f"{path.relative_to(ROOT)}: contains forbidden {label}")

    notice = read_utf8(ROOT / "NOTICE", errors)
    if "O2V Framework" not in notice or "Li Zhi" not in notice:
        errors.append("NOTICE: missing O2V Framework and Li Zhi boundary statement")


def validate_required_assets(errors: list[str]) -> None:
    for relative in REQUIRED_ASSETS:
        if not (ROOT / relative).is_file():
            errors.append(f"missing required repository asset: {relative}")


def main() -> int:
    errors: list[str] = []
    validate_required_assets(errors)

    skill_paths = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    names = {path.parent.name for path in skill_paths}
    if names != EXPECTED_SKILLS or len(skill_paths) != 7:
        errors.append(f"skills: expected {sorted(EXPECTED_SKILLS)}, found {sorted(names)}")
    for path in skill_paths:
        validate_skill(path, errors)

    validate_catalog(errors)
    validate_contracts(errors)
    validate_stage_mapping(errors)
    validate_examples_and_evaluations(errors)
    validate_links(errors)
    validate_public_boundary(errors)

    if errors:
        print("Repository validation failed:")
        for error in sorted(set(errors)):
            print(f"- {error}")
        return 1

    print(
        "Repository validation passed: 7 skills, 8 contracts, 5 examples, "
        "14 evaluation cases, canonical Gates, and public boundary intact"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
