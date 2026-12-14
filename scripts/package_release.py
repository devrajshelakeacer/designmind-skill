#!/usr/bin/env python3
"""Build a deterministic, version-checked DESIGNMIND source release."""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
import zipfile
from pathlib import Path

from validate import validate

ROOT = Path(__file__).resolve().parents[1]
PACKAGE_PATHS = (
    "README.md",
    "CHANGELOG.md",
    "LICENSE",
    "SKILL.md",
    "adapters",
    "docs",
    "examples",
    "references",
    "scripts/install.py",
    "scripts/audit_design_diversity.py",
    "templates",
)


def package_version() -> str:
    skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
    frontmatter = re.match(r"\A---\r?\n(.*?)\r?\n---", skill, re.S)
    if not frontmatter:
        raise ValueError("SKILL.md is missing YAML frontmatter")
    version = re.search(r'^  version:\s*"(\d+\.\d+\.\d+)"\s*$', frontmatter.group(1), re.M)
    if not version:
        raise ValueError('SKILL.md metadata.version must be a quoted MAJOR.MINOR.PATCH version')
    return version.group(1)


def release_files() -> list[Path]:
    files: list[Path] = []
    for item in PACKAGE_PATHS:
        path = ROOT / item
        if not path.exists():
            raise FileNotFoundError(f"Required release path is missing: {item}")
        candidates = [path] if path.is_file() else sorted(path.rglob("*"))
        for candidate in candidates:
            if candidate.is_symlink():
                raise ValueError(f"Release content must not include symlinks: {candidate.relative_to(ROOT)}")
            if candidate.is_file() and "__pycache__" not in candidate.parts and candidate.suffix != ".pyc":
                files.append(candidate)
    return sorted(files, key=lambda path: path.relative_to(ROOT).as_posix())


def create_release(output_dir: Path, tag: str) -> tuple[Path, Path]:
    errors = validate()
    if errors:
        raise ValueError("Package validation failed: " + "; ".join(errors))
    version = package_version()
    expected_tag = f"v{version}"
    if tag != expected_tag:
        raise ValueError(f"Release tag {tag!r} does not match package version {expected_tag!r}")

    output_dir.mkdir(parents=True, exist_ok=True)
    archive = output_dir / f"designmind-{version}.zip"
    checksum = output_dir / f"{archive.name}.sha256"
    prefix = f"designmind-{version}/"

    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_STORED) as bundle:
        for path in release_files():
            relative = path.relative_to(ROOT).as_posix()
            info = zipfile.ZipInfo(prefix + relative, date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_STORED
            info.external_attr = 0o100644 << 16
            bundle.writestr(info, path.read_bytes())

    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    checksum.write_text(f"{digest}  {archive.name}\n", encoding="ascii")
    return archive, checksum


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag", required=True, help="Git tag; must equal v<SKILL.md metadata.version>")
    parser.add_argument("--output", type=Path, default=Path(".dist"), help="Output directory (default: .dist)")
    args = parser.parse_args()
    output_dir = args.output.resolve()
    try:
        archive, checksum = create_release(output_dir, args.tag)
    except (OSError, ValueError) as error:
        print(f"Release packaging stopped: {error}", file=sys.stderr)
        return 1
    print(archive)
    print(checksum)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
