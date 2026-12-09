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

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", choices=TARGETS)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--force", action="store_true", help="replace an existing MentorOS directory")
    args = parser.parse_args()
    target = args.project.resolve() / TARGETS[args.host]
    if target.exists():
        if not args.force:
            parser.error(f"{target} already exists; use --force to replace it")
        shutil.rmtree(target)
    shutil.copytree(ROOT, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".git"))
    print(f"Installed MentorOS to {target}")

if __name__ == "__main__":
    main()
