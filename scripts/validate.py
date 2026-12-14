#!/usr/bin/env python3
"""Check the package's required files and skill metadata without dependencies."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    "README.md",
    "CHANGELOG.md",
    "SKILL.md",
    "LICENSE",
    "references/decision-engine.md",
    "references/workflows.md",
    "references/research-and-standards.md",
    "references/design-diversity.md",
    "references/stitch-method.md",
    "references/platform-matrix.md",
    "docs/PLATFORMS.md",
    "adapters/antigravity/designmind.md",
    "adapters/copilot/copilot-instructions.md",
    "templates/design-brief.md",
    "templates/DESIGN.md",
    "templates/design-decisions.md",
    "templates/design-versions.md",
    "templates/design-audit.md",
    "templates/design-diversity.json",
    "templates/style-history.json",
    "adapters/activation-guidance.md",
    "adapters/agents/AGENTS.md",
    "adapters/claude/CLAUDE.md",
    "adapters/gemini/GEMINI.md",
    "adapters/cursor/designmind.mdc",
    "examples/evaluation-projects.json",
    "examples/evaluation-rubric.md",
    "scripts/install.py",
    "scripts/audit_design_diversity.py",
    "scripts/package_release.py",
    "docs/EXTENSION_POINTS.md",
    "docs/RELEASING.md",
    ".github/workflows/ci.yml",
    ".github/workflows/release.yml",
    ".github/ISSUE_TEMPLATE/bug_report.yml",
    ".github/ISSUE_TEMPLATE/feature_request.yml",
    ".github/ISSUE_TEMPLATE/config.yml",
    ".github/PULL_REQUEST_TEMPLATE.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    ".gitignore",
)


def validate() -> list[str]:
    errors = [f"Missing required file: {path}" for path in REQUIRED if not (ROOT / path).is_file()]
    for template in ("templates/design-diversity.json", "templates/style-history.json"):
        path = ROOT / template
        if path.is_file():
            try:
                json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as error:
                errors.append(f"Invalid JSON template {template}: {error}")
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8") if (ROOT / "SKILL.md").exists() else ""
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n", skill, re.S)
    if not match:
        errors.append("SKILL.md must start with YAML frontmatter")
    else:
        frontmatter = match.group(1)
        for field in ("name: designmind", "description:", "license:", "metadata:"):
            if field not in frontmatter:
                errors.append(f"SKILL.md frontmatter missing {field}")
        description = re.search(r"^description:\s*(.+)$", frontmatter, re.M)
        if not description or len(description.group(1)) > 1024:
            errors.append("Skill description must be nonempty and at most 1024 characters")
    fixture_path = ROOT / "examples/evaluation-projects.json"
    if fixture_path.exists():
        try:
            data = json.loads(fixture_path.read_text(encoding="utf-8"))
            ids = [project["id"] for project in data["projects"]]
            expected = {"saas-dashboard", "ecommerce", "education", "healthcare", "android-productivity"}
            if set(ids) != expected or len(ids) != 5:
                errors.append("Evaluation fixtures must contain the five documented domains exactly once")
            for project_id in expected:
                brief = ROOT / "examples/test-projects" / project_id / "PROJECT.md"
                if not brief.is_file():
                    errors.append(f"Missing evaluation project brief: {brief.relative_to(ROOT)}")
        except (json.JSONDecodeError, KeyError, TypeError) as error:
            errors.append(f"Invalid evaluation fixtures: {error}")
    return errors


if __name__ == "__main__":
    problems = validate()
    if problems:
        print("\n".join(f"FAIL: {problem}" for problem in problems))
        raise SystemExit(1)
    print("DESIGNMIND package structure and metadata are valid.")
