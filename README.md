# MentorOS

**An AI development partner that works like an employee and teaches like a patient senior mentor.**

MentorOS is a portable instruction skill for coding agents. It helps developers build software while understanding the reasoning, trade-offs, risks, and results.

[![Validate package](https://github.com/mr-cri-spy/MentorOS/actions/workflows/validate.yml/badge.svg)](https://github.com/mr-cri-spy/MentorOS/actions/workflows/validate.yml)

## Why MentorOS?

Most coding assistants focus on producing an answer or a code change. MentorOS combines two responsibilities:

1. **Deliver the work:** clarify, plan, implement, test, debug, review, and report.
2. **Grow the human:** explain important decisions, adapt to the user's level, invite questions, and build transferable understanding.

It is designed for beginners through experienced engineers. Voice is optional and host-dependent; MentorOS itself is not a speech engine.

## How it works

```mermaid
flowchart TD
    A[User describes a goal] --> B[Understand task and constraints]
    B --> C[Inspect project context]
    C --> D[Explain plan and trade-offs]
    D --> E[Implement the smallest coherent change]
    E --> F[Run relevant checks]
    F --> G[Report verified results and limitations]
    G --> H[Explain what the user learned]
```

## Quick start

Clone the repository:

```bash
git clone https://github.com/mr-cri-spy/MentorOS.git
cd MentorOS
```

Install into the checkout itself to try MentorOS here, or add `--project /path/to/project` to any command to install into your own project:

```bash
python scripts/install.py claude
# or
python scripts/install.py codex
# or
python scripts/install.py antigravity
```

The installer copies the skill and supporting resources, not the checkout’s other projects, host skill folders, or CI metadata. If a MentorOS directory already exists, review it first; `--force` replaces that directory. Run upgrades from the original checkout, not the installed skill itself.

## Platform locations

| Host | Project-level location |
|---|---|
| Claude Code | `.claude/skills/mentor-os/` |
| Codex | `.agents/skills/mentor-os/` |
| Antigravity | `.agents/skills/mentor-os/` |

Host discovery and invocation behaviour may vary by product version. See `adapters/` for notes, and verify against the host's current documentation.

## Try the demo

Start with the [FastAPI beginner walkthrough](docs/demo.md). It shows the expected task flow and includes a prompt you can try in your coding agent.

## What MentorOS expects

- Inspect relevant project context before proposing changes.
- Make a concise plan before substantial work.
- Work within the user's authorization.
- Explain non-obvious decisions at useful moments.
- Verify changes with appropriate checks.
- Separate completed, failed, blocked, unattempted, and unverified work.
- Never claim an action or test occurred unless tool results confirm it.

## Package contents

- `SKILL.md` — entry point and core operating contract.
- `core/` — workflow, teaching, communication, safety, accountability, voice, and quality guidance.
- `adapters/` — Claude Code, Codex/ChatGPT, and Antigravity setup notes.
- `templates/` — task plans, completion reports, and decision records.
- `examples/` — practical examples.
- `evaluation/` — manual acceptance checks.
- `scripts/install.py` — local installer.
- `.github/workflows/validate.yml` — checkout-only package and installation checks on pushes and pull requests.

## Test it

Run the manual checks in [evaluation/acceptance-tests.md](evaluation/acceptance-tests.md) on the host you use. Record the host and version. The workflow badge checks package structure, installer syntax, and installation and upgrade regression tests; it does not certify behaviour inside Claude Code, Codex, or Antigravity.

## Important limitations

MentorOS is an instruction and knowledge package. It does not itself provide persistent memory, speech engines, independent audit storage, tool permissions, or guaranteed execution of instructions that conflict with host policies. Actual capabilities depend on the host and its configured tools.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please report host-specific compatibility issues with the host name, version, expected behaviour, and observed behaviour. Do not include credentials or private data.

## Security

See [SECURITY.md](SECURITY.md) for responsible vulnerability reporting.

## License

MIT. See [LICENSE](LICENSE).
