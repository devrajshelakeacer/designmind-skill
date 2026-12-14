# Releasing DESIGNMIND

## Repository setup

Before the first public release:

1. Publish this package in the intended GitHub repository and confirm the default branch and Actions policy.
2. Replace the placeholder repository link in `.github/ISSUE_TEMPLATE/config.yml` with that repository's Security Advisories URL.
3. Review the security settings, enable private vulnerability reporting, confirm maintainers and license, and verify README installation paths and host compatibility claims.
4. Ensure GitHub Actions are enabled. The workflows use read-only permissions for CI and only grant `contents: write` to the tag-triggered release job.

## Cut a release

1. Update `metadata.version` in `SKILL.md` and the matching entry in `CHANGELOG.md`.
2. Run package validation and tests. Build the archive locally with a matching `vMAJOR.MINOR.PATCH` tag to inspect its contents.
3. Commit and merge the release changes to the intended default branch.
4. Create and push an annotated tag from that commit: `git tag -a v1.1.0 -m "DESIGNMIND 1.1.0"` then `git push origin v1.1.0`.
5. The release workflow rechecks the tag/version match, runs tests, creates a deterministic ZIP and SHA-256 file, then publishes a GitHub Release with generated notes.
6. Verify the release page, downloadable archive, checksum, and clean extraction/install into a disposable project.

Do not reuse a released tag or silently overwrite an existing release. Correct the source, increment the version, and publish a new tag. If a release must be withdrawn, follow the repository's incident policy and explain the replacement.

## Release asset

The archive root is `designmind-<version>/`. It contains the skill, adapters, references, templates, examples, and the installer and runtime diversity-audit scripts. Repository-only validators, packaging tools, tests, contribution/security guidance, and `.github` governance/workflows are intentionally not part of the end-user skill archive.

The SHA-256 sidecar covers the exact ZIP bytes. Publish it beside the archive; consumers should verify it after downloading. The checksum detects transfer mismatch, not malicious release provenance.
