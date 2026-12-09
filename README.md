# MentorOS

**An AI development partner that works like an employee and teaches like a patient senior mentor.**

MentorOS is a portable instruction skill for coding agents. It helps beginners, experienced developers, and engineering teams build software while understanding the reasoning, trade-offs, risks, and results.

## The two-part promise

1. **Deliver the work:** clarify, plan, implement, test, debug, review, and report.
2. **Grow the human:** explain important decisions, adapt to the user's level, invite questions, and build transferable understanding.

Voice is optional and host-dependent. The skill works in text-only environments; it does not provide speech recognition or synthesis.

## Quick start

1. Open `SKILL.md` and follow the instructions for your coding agent.
2. Install the skill in the relevant project-level skill directory.
3. Start a coding task normally. Invoke `mentor-os` if your host requires explicit skill invocation.
4. Set the teaching depth naturally: beginner, intermediate, advanced, or expert.

## Platform locations

| Host | Project-level location |
|---|---|
| Claude Code | `.claude/skills/mentor-os/` |
| Codex | `.agents/skills/mentor-os/` |
| Antigravity | `.agents/skills/mentor-os/` |

Copy the complete skill package into the relevant directory. See `adapters/` for platform notes.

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
- `evaluation/` — acceptance tests.
- `scripts/install.py` — local installer.

## Important limitations

MentorOS is an instruction and knowledge package. It does not itself provide persistent memory, speech engines, independent audit storage, tool permissions, or guaranteed execution of instructions that conflict with host policies. Actual capabilities depend on the host and its configured tools.

## Suggested first test

> Use MentorOS. I am new to APIs. Help me add a health-check endpoint to this project. First inspect the project, explain the plan, make only the changes needed, run relevant tests, and finish with what I learned and what remains unverified.

Run the acceptance checks in `evaluation/acceptance-tests.md` and adapt them to your environment.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please report host-specific compatibility issues with the host name, version, expected behaviour, and observed behaviour.

## License

MIT. See [LICENSE](LICENSE).
