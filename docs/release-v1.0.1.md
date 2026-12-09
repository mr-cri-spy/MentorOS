# MentorOS v1.0.1 — Release notes draft

> Prepared for the first public release. Create the Git tag and GitHub Release after host-specific smoke tests are complete.

## Highlights

- Combined practical engineering execution with adaptive, step-by-step teaching.
- Added explicit action accountability: attempted, completed, failed, blocked, not attempted, and unverified.
- Added permission boundaries for publishing, deployment, destructive operations, production changes, and cost-incurring actions.
- Added platform setup notes for Claude Code, Codex, and Antigravity.
- Added an installer, task templates, examples, and manual acceptance checks.
- Added a demo walkthrough, security policy, contribution guidance, and a basic GitHub Actions package validation workflow.
- Improved README with workflow diagram and quick-start instructions.

## Validation status

The repository contents and required files have been checked through GitHub. The GitHub Actions **Validate package** workflow completed successfully on the latest `main` commit (`a8278539579b2df6bd550f625436e6755fe65724`).

Claude Code, Codex, and Antigravity runtime compatibility has not yet been independently smoke-tested. Do not describe this release as certified or fully tested across those hosts until those checks are completed.

## Before publishing the GitHub Release

1. Run `python -m py_compile scripts/install.py`.
2. Run the installer into a disposable test project for each supported host.
3. Confirm each host discovers and invokes the skill as expected.
4. Complete the manual checks in `evaluation/acceptance-tests.md`.
5. Review the Actions workflow result.
6. Tag the verified commit as `v1.0.1` and publish these notes as the GitHub Release.
