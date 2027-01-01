#!/usr/bin/env python3
"""Install the MentorOS skill into a supported project-level directory."""
from pathlib import Path
import argparse
import shutil

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {
    "claude": Path(".claude/skills/mentor-os"),
    "codex": Path(".agents/skills/mentor-os"),
    "antigravity": Path(".agents/skills/mentor-os"),
}

# Install the skill, not the containing project or checkout metadata. In
# particular, host directories can contain the destination of this copy.
PACKAGE_ENTRIES = {
    "SKILL.md", "README.md", "LICENSE", "CHANGELOG.md", "CONTRIBUTING.md",
    "SECURITY.md", "core", "adapters", "templates", "examples", "evaluation",
    "docs", "scripts",
}
IGNORE_LOCAL = shutil.ignore_patterns("__pycache__", "*.pyc", ".git",
                                      ".agents", ".claude")


def ignore_unbundled(directory, names):
    ignored = set(IGNORE_LOCAL(directory, names))
    if Path(directory) == ROOT:
        ignored.update(set(names) - PACKAGE_ENTRIES)
    return ignored


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", choices=TARGETS)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--force", action="store_true", help="replace an existing MentorOS directory")
    args = parser.parse_args()
    target = args.project.resolve() / TARGETS[args.host]
    # Running an installed copy with --force must not remove its own source.
    if target.resolve() in (ROOT, *ROOT.parents):
        parser.error("cannot replace the source skill; use the original checkout")
    if target.exists():
        if not args.force:
            parser.error(f"{target} already exists; use --force to replace it")
        shutil.rmtree(target)
    shutil.copytree(ROOT, target, ignore=ignore_unbundled)
    print(f"Installed MentorOS to {target}")

if __name__ == "__main__":
    main()
