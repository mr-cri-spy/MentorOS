# MentorOS v1.0.1 — Release notes draft

> Prepared for the first public release. Publish the GitHub Release after host-specific smoke tests are complete.

## Highlights

- Combines practical engineering execution with adaptive, step-by-step teaching.
- Adds explicit action accountability: attempted, completed, failed, blocked, not attempted, and unverified.
- Defines permission boundaries for publishing, deployment, destructive operations, production changes, and cost-incurring actions.
- Includes platform setup notes for Claude Code, Codex, and Antigravity.
- Includes an installer, task templates, examples, and manual acceptance checks.
- Adds a demo walkthrough, security policy, contribution guidance, and GitHub Actions package validation.
- Improves the README with a workflow diagram and quick-start instructions.

## Validation status

- **GitHub Actions:** Passed. The `Validate package` workflow completed successfully on the latest checked `main` commit, `a8278539579b2df6bd550f625436e6755fe65724`.
- **Repository structure:** Required files and launch documentation are present.
- **Host runtime checks:** Claude Code, Codex, and Antigravity have not yet been independently smoke-tested. Do not describe the package as certified or fully tested across those hosts.

## Before publishing the GitHub Release

1. Run `python -m py_compile scripts/install.py`.
2. Run the installer into a disposable test project for each supported host.
3. Confirm each host discovers and invokes the skill as expected.
4. Complete the manual checks in `evaluation/acceptance-tests.md`.
5. Review the Actions workflow result.
6. Tag the verified commit as `v1.0.1` and publish these notes as the GitHub Release.

## Suggested repository topics

`ai-agent`, `agent-skills`, `developer-tools`, `coding-assistant`, `claude-code`, `codex`, `antigravity`, `software-engineering`, `developer-mentorship`.

