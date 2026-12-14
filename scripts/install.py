#!/usr/bin/env python3
"""Install DESIGNMIND into a project without replacing an existing skill."""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
DESTINATIONS = {
    "agents": Path(".agents/skills/designmind"),
    "antigravity": Path(".agents/skills/designmind"),
    "copilot": Path(".github/skills/designmind"),
    "claude": Path(".claude/skills/designmind"),
    "cursor": Path(".cursor/skills/designmind"),
    "gemini": Path(".gemini/skills/designmind"),
}
USER_DESTINATIONS = {
    "agents": Path(".agents/skills/designmind"),
    "antigravity": Path(".gemini/config/skills/designmind"),
    "copilot": Path(".copilot/skills/designmind"),
    "claude": Path(".claude/skills/designmind"),
    "cursor": Path(".cursor/skills/designmind"),
    "gemini": Path(".gemini/skills/designmind"),
}
SKILL_CONTENT = (
    "SKILL.md",
    "references",
    "templates",
    "scripts/audit_design_diversity.py",
)


def destination_for(base: Path, platform: str, scope: str) -> Path:
    locations = DESTINATIONS if scope == "project" else USER_DESTINATIONS
    return base / locations[platform]


def identical_tree(source: Path, destination: Path) -> bool:
    if not destination.is_dir():
        return False
    expected_files = {
        relative
        for item in SKILL_CONTENT
        for relative in ((Path(item),) if (source / item).is_file() else
                         (Path(item) / path.relative_to(source / item)
                          for path in (source / item).rglob("*") if path.is_file()))
    }
    actual_files = {
        relative
        for item in SKILL_CONTENT
        for relative in ((Path(item),) if (destination / item).is_file() else
                         (Path(item) / path.relative_to(destination / item)
                          for path in (destination / item).rglob("*") if path.is_file()))
    }
    if expected_files != actual_files:
        return False
    for relative in expected_files:
        if (source / relative).read_bytes() != (destination / relative).read_bytes():
            return False
    return True


def install(target: Path, platform: str, scope: str = "project") -> Path:
    source = PACKAGE_ROOT
    destination = destination_for(target, platform, scope)
    if destination.exists():
        if identical_tree(source, destination):
            return destination
        raise FileExistsError(
            f"{destination} already exists and differs; back it up and compare changes before upgrading."
        )
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.mkdir()
    try:
        for item in SKILL_CONTENT:
            src = source / item
            dst = destination / item
            if src.is_dir():
                shutil.copytree(src, dst)
            else:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
    except Exception:
        shutil.rmtree(destination)
        raise
    return destination


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, help="Existing project directory (required for project scope)")
    parser.add_argument("--scope", choices=("project", "user"), default="project")
    parser.add_argument("--platform", choices=(*DESTINATIONS, "all"), default="agents")
    args = parser.parse_args()
    if args.scope == "project":
        if args.target is None:
            parser.error("--target is required for project scope")
        base = args.target.expanduser().resolve()
        if not base.is_dir():
            parser.error(f"target must be an existing directory: {base}")
    else:
        if args.target is not None:
            parser.error("--target cannot be used with user scope; the current user's home directory is used")
        base = Path.home()
    platforms = list(DESTINATIONS) if args.platform == "all" else [args.platform]
    try:
        destinations = []
        seen = set()
        for platform in platforms:
            destination = destination_for(base, platform, args.scope)
            if destination not in seen:
                destinations.append((platform, destination))
                seen.add(destination)
        conflicts = [
            destination
            for _, destination in destinations
            if destination.exists() and not identical_tree(PACKAGE_ROOT, destination)
        ]
        if conflicts:
            raise FileExistsError(
                "Existing skill differs; back it up and compare changes before upgrading: "
                + ", ".join(str(path) for path in conflicts)
            )
        for platform, _ in destinations:
            installed = install(base, platform, args.scope)
            print(f"{platform}: {installed}")
    except (OSError, FileExistsError) as error:
        print(f"Install stopped: {error}", file=sys.stderr)
        return 1
    print("Automatic activation is host-dependent. Merge the matching adapter guidance into existing project instructions when needed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
