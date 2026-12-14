import hashlib
import io
import json
import tempfile
import unittest
from pathlib import Path
import zipfile
from contextlib import redirect_stdout, redirect_stderr

import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import install
import package_release
import validate
import audit_design_diversity


class PackageTests(unittest.TestCase):
    def test_package_validator(self):
        self.assertEqual(validate.validate(), [])

    def test_diversity_audit_accepts_structurally_distinct_directions(self):
        axes = audit_design_diversity.AXES
        directions = [
            {"id": direction_id, **{axis: f"{axis}-{index}" for axis in axes}}
            for index, direction_id in enumerate(("A", "B", "C"))
        ]
        result = audit_design_diversity.audit({"directions": directions})
        self.assertEqual(result["status"], "distinctness_checks_passed")
        self.assertEqual(len(result["comparisons"]), 3)
        self.assertTrue(all(item["passed"] for item in result["comparisons"]))

    def test_diversity_audit_rejects_color_only_variations(self):
        directions = []
        for index, direction_id in enumerate(("A", "B", "C")):
            directions.append({
                "id": direction_id,
                **{axis: "same" for axis in audit_design_diversity.AXES},
                "palette_family": f"palette-{index}",
            })
        result = audit_design_diversity.audit({"directions": directions})
        self.assertEqual(result["status"], "needs_revision")
        self.assertEqual(len(result["findings"]), 3)
        self.assertTrue(
            all(item["code"] == "directions_too_similar" for item in result["findings"])
        )

    def test_diversity_audit_accepts_exact_minimum_axis_difference(self):
        axes = audit_design_diversity.AXES
        changed_for_b = {"palette_family", "typography_archetype", "layout_archetype", "navigation_archetype"}
        changed_for_c = {"palette_family", "typography_archetype", "component_density", "shape_language"}
        directions = []
        for direction_id, changed in (("A", set()), ("B", changed_for_b), ("C", changed_for_c)):
            directions.append({
                "id": direction_id,
                **{
                    axis: f"{axis}-alternate" if axis in changed else f"{axis}-base"
                    for axis in axes
                },
            })
        result = audit_design_diversity.audit({"directions": directions})
        self.assertEqual(result["status"], "distinctness_checks_passed")
        self.assertTrue(all(item["passed"] for item in result["comparisons"]))
        self.assertTrue(
            all(len(item["different_axes"]) == 4 for item in result["comparisons"])
        )

    def test_diversity_audit_warns_on_repeated_history_but_does_not_fail(self):
        current = [
            {"id": direction_id, **{axis: f"{axis}-{index}" for axis in audit_design_diversity.AXES}}
            for index, direction_id in enumerate(("A", "B", "C"))
        ]
        history = [
            {
                "id": "A",
                **{
                    axis: "recurring" if index < 3 else f"other-{index}"
                    for axis in audit_design_diversity.AXES
                },
            }
            for index in range(5)
        ]
        result = audit_design_diversity.audit(
            {"directions": current}, {"directions": history}
        )
        self.assertEqual(result["status"], "review_warnings")
        self.assertEqual(result["historical_direction_count"], 5)
        self.assertEqual(result["historical_comparison"], "checked")
        self.assertTrue(all(item["severity"] == "warning" for item in result["findings"]))

    def test_diversity_audit_skips_small_histories_and_rejects_incomplete_input(self):
        current = [
            {"id": direction_id, **{axis: f"{axis}-{index}" for axis in audit_design_diversity.AXES}}
            for index, direction_id in enumerate(("A", "B", "C"))
        ]
        history = {"directions": [current[0]] * 4}
        result = audit_design_diversity.audit({"directions": current}, history)
        self.assertEqual(result["status"], "distinctness_checks_passed")
        self.assertEqual(result["historical_comparison"], "insufficient_history")
        self.assertEqual(result["findings"], [])
        self.assertEqual(
            audit_design_diversity.audit({"directions": current})["historical_comparison"],
            "not_provided",
        )
        with self.assertRaises(audit_design_diversity.AuditInputError):
            audit_design_diversity.audit({"directions": current[:2]})
        incomplete = [dict(item) for item in current]
        del incomplete[0]["layout_archetype"]
        with self.assertRaises(audit_design_diversity.AuditInputError):
            audit_design_diversity.audit({"directions": incomplete})

    def test_diversity_audit_cli_reports_success_and_rejects_similar_directions(self):
        axes = audit_design_diversity.AXES
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "directions.json"
            distinct = {
                "directions": [
                    {"id": direction_id, **{axis: f"{axis}-{index}" for axis in axes}}
                    for index, direction_id in enumerate(("A", "B", "C"))
                ]
            }
            path.write_text(json.dumps(distinct), encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                self.assertEqual(
                    audit_design_diversity.main(["--directions", str(path)]), 0
                )

            similar = {
                "directions": [
                    {
                        "id": direction_id,
                        **{axis: "same" for axis in axes},
                        "palette_family": f"palette-{index}",
                    }
                    for index, direction_id in enumerate(("A", "B", "C"))
                ]
            }
            path.write_text(json.dumps(similar), encoding="utf-8")
            with redirect_stdout(io.StringIO()):
                self.assertEqual(
                    audit_design_diversity.main(["--directions", str(path)]), 1
                )

            path.write_text("not json", encoding="utf-8")
            with redirect_stderr(io.StringIO()):
                self.assertEqual(
                    audit_design_diversity.main(["--directions", str(path)]), 2
                )

            path.write_bytes(b"\xff")
            with redirect_stderr(io.StringIO()):
                self.assertEqual(
                    audit_design_diversity.main(["--directions", str(path)]), 2
                )

    def test_five_domain_fixtures_are_distinct(self):
        data = json.loads((ROOT / "examples/evaluation-projects.json").read_text(encoding="utf-8"))
        projects = data["projects"]
        self.assertEqual(len(projects), 5)
        self.assertEqual(len({item["id"] for item in projects}), 5)
        self.assertEqual({item["platform"] for item in projects}, {"website", "mobile", "android"})
        self.assertTrue(all(len(item["distinctnessAxes"]) >= 3 for item in projects))
        for item in projects:
            brief = ROOT / "examples/test-projects" / item["id"] / "PROJECT.md"
            self.assertTrue(brief.is_file(), item["id"])
            self.assertIn("Required journey", brief.read_text(encoding="utf-8"))
        rubric = (ROOT / "examples/evaluation-rubric.md").read_text(encoding="utf-8")
        self.assertIn("do not execute an LLM", rubric)

    def test_skill_enforces_three_directions_and_production_protection(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8").lower()
        self.assertIn("generate exactly three directions", skill)
        self.assertIn("do not select, merge, promote, or replace production ui", skill)
        self.assertIn("backend-only", skill)
        self.assertIn("does not fine-tune or train the host model", skill)
        self.assertIn("at least four of the seven recorded design axes", skill)

    def test_stitch_and_diversity_guidance_are_documented(self):
        diversity = (ROOT / "references/design-diversity.md").read_text(encoding="utf-8")
        stitch = (ROOT / "references/stitch-method.md").read_text(encoding="utf-8")
        self.assertIn("blind-first", diversity)
        self.assertIn("not a design ban", diversity)
        self.assertIn("Do not train or fine-tune", diversity)
        self.assertIn("MCP", stitch)
        self.assertIn("RICO", stitch)
        self.assertIn("WebSight", stitch)
        gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
        self.assertIn("**/.designmind/style-history.json", gitignore)

    def test_all_regeneration_modes_are_documented(self):
        workflows = (ROOT / "references/workflows.md").read_text(encoding="utf-8")
        for mode in (
            "Completely new exploration",
            "Same direction, new variations",
            "Improve one direction",
            "Combine directions",
            "Change visual identity",
            "UX-only improvement",
            "Custom change",
        ):
            with self.subTest(mode=mode):
                self.assertIn(mode, workflows)

    def test_release_workflow_is_tagged_and_actions_are_sha_pinned(self):
        ci = (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8")
        release = (ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")
        self.assertIn("pull_request:", ci)
        self.assertIn("contents: write", release)
        self.assertIn('      - "v*"', release)
        self.assertIn("scripts/package_release.py", release)
        self.assertNotIn("pull_request_target", release)
        for workflow in (ci, release):
            for line in workflow.splitlines():
                if "uses: actions/" in line:
                    ref = line.rsplit("@", 1)[1]
                    self.assertRegex(ref, r"^[0-9a-f]{40}$")

    def test_install_copies_skill_and_is_idempotent(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder)
            destination = install.install(target, "agents")
            self.assertTrue((destination / "SKILL.md").is_file())
            self.assertTrue((destination / "references/workflows.md").is_file())
            self.assertTrue((destination / "references/design-diversity.md").is_file())
            self.assertTrue((destination / "scripts/audit_design_diversity.py").is_file())
            self.assertEqual(install.install(target, "agents"), destination)
            (destination / "references/workflows.md").write_text("edited", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                install.install(target, "agents")

    def test_install_refuses_to_replace_different_skill(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder)
            destination = target / install.DESTINATIONS["agents"]
            destination.mkdir(parents=True)
            (destination / "SKILL.md").write_text("local customization", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                install.install(target, "agents")
            self.assertEqual((destination / "SKILL.md").read_text(encoding="utf-8"), "local customization")

    def test_antigravity_and_copilot_install_paths(self):
        project = Path("sample-project")
        user = Path("sample-home")
        self.assertEqual(
            install.destination_for(project, "antigravity", "project"),
            project / ".agents/skills/designmind",
        )
        self.assertEqual(
            install.destination_for(user, "antigravity", "user"),
            user / ".gemini/config/skills/designmind",
        )
        self.assertEqual(
            install.destination_for(project, "copilot", "project"),
            project / ".github/skills/designmind",
        )
        self.assertEqual(
            install.destination_for(user, "copilot", "user"),
            user / ".copilot/skills/designmind",
        )
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            self.assertTrue((install.install(root, "antigravity") / "SKILL.md").is_file())
            self.assertTrue((install.install(root, "copilot") / "SKILL.md").is_file())

    def test_platform_guide_documents_official_skill_surfaces(self):
        platforms = (ROOT / "docs/PLATFORMS.md").read_text(encoding="utf-8")
        for expected in (
            ".gemini/config/skills/designmind",
            ".github/skills/designmind",
            "~/.copilot/skills",
            "cloud agent",
            "antigravity.google/docs/skills",
        ):
            with self.subTest(expected=expected):
                self.assertIn(expected, platforms)

    def test_release_archive_is_version_checked_and_reproducible(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder)
            archive, checksum = package_release.create_release(output, "v1.1.0")
            first_archive = archive.read_bytes()
            package_release.create_release(output, "v1.1.0")
            self.assertEqual(archive.read_bytes(), first_archive)
            self.assertEqual(checksum.read_text(encoding="ascii").split()[0], hashlib.sha256(first_archive).hexdigest())

            with zipfile.ZipFile(archive) as release:
                names = set(release.namelist())
            self.assertIn("designmind-1.1.0/SKILL.md", names)
            self.assertIn("designmind-1.1.0/references/design-diversity.md", names)
            self.assertIn("designmind-1.1.0/scripts/audit_design_diversity.py", names)
            self.assertIn("designmind-1.1.0/docs/EXTENSION_POINTS.md", names)
            self.assertIn("designmind-1.1.0/scripts/install.py", names)
            self.assertNotIn("designmind-1.1.0/scripts/validate.py", names)
            self.assertNotIn("designmind-1.1.0/tests/test_package.py", names)
            self.assertNotIn("designmind-1.1.0/.github/workflows/release.yml", names)
            with self.assertRaisesRegex(ValueError, "does not match"):
                package_release.create_release(output, "v9.9.9")


if __name__ == "__main__":
    unittest.main()
