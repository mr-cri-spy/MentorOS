"""Exercise the real installer in disposable source and project directories."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
HOSTS = {"claude": ".claude", "codex": ".agents", "antigravity": ".agents"}
PACKAGE = {
    "SKILL.md", "README.md", "LICENSE", "CHANGELOG.md", "CONTRIBUTING.md",
    "SECURITY.md", "core", "adapters", "templates", "examples", "evaluation",
    "docs", "scripts",
}


class InstallTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.source = Path(self.temp.name) / "source"
        shutil.copytree(ROOT, self.source,
                        ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))

    def install(self, host, *args, source=None):
        source = source or self.source
        return subprocess.run(
            [sys.executable, str(source / "scripts/install.py"), host, *args],
            cwd=source, capture_output=True, text=True, timeout=15,
        )

    def assert_installed(self, target):
        self.assertEqual({p.name for p in target.iterdir()}, PACKAGE)
        for name in PACKAGE:
            original = self.source / name
            if original.is_file():
                self.assertEqual(original.read_bytes(), (target / name).read_bytes())
            else:
                for path in original.rglob("*"):
                    if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
                        self.assertEqual(path.read_bytes(),
                                         (target / path.relative_to(self.source)).read_bytes())
        for name in (".agents", ".claude", ".github", ".git", "private.txt", "tests"):
            self.assertFalse((target / name).exists())

    def test_install_in_checkout_with_existing_host_directory(self):
        (self.source / ".agents/skills/another-skill").mkdir(parents=True)
        (self.source / ".agents/skills/another-skill/SKILL.md").write_text("unrelated")
        (self.source / "private.txt").write_text("not skill content")
        result = self.install("codex")
        self.assertEqual(result.returncode, 0, result.stderr[:500])
        self.assert_installed(self.source / ".agents/skills/mentor-os")
        self.assertTrue((self.source / ".agents/skills/another-skill/SKILL.md").is_file())

    def test_clean_checkout_and_force_upgrade(self):
        target = self.source / ".claude/skills/mentor-os"
        first = self.install("claude")
        self.assertEqual(first.returncode, 0, first.stderr[:500])
        (target / "stale.txt").write_text("old version")
        no_force = self.install("claude")
        self.assertNotEqual(no_force.returncode, 0)
        self.assertIn("already exists", no_force.stderr)
        self.assertTrue((target / "stale.txt").is_file())
        upgrade = self.install("claude", "--force")
        self.assertEqual(upgrade.returncode, 0, upgrade.stderr[:500])
        self.assert_installed(target)
        self.assertFalse((target / "stale.txt").exists())

    def test_external_project_all_hosts(self):
        for host, directory in HOSTS.items():
            with self.subTest(host=host):
                project = Path(self.temp.name) / host
                existing = project / directory / "skills/another-skill"
                existing.mkdir(parents=True)
                (existing / "SKILL.md").write_text("other")
                result = self.install(host, "--project", str(project))
                self.assertEqual(result.returncode, 0, result.stderr[:500])
                self.assert_installed(project / directory / "skills/mentor-os")
                self.assertEqual((existing / "SKILL.md").read_text(), "other")
        self.assertFalse((self.source / ".agents").exists())
        self.assertFalse((self.source / ".claude").exists())

    def test_refuse_force_replacement_of_source_skill(self):
        project = Path(self.temp.name) / "project"
        result = self.install("codex", "--project", str(project))
        self.assertEqual(result.returncode, 0, result.stderr[:500])
        installed = project / ".agents/skills/mentor-os"
        result = self.install("codex", "--project", str(project), "--force",
                              source=installed)
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue((installed / "SKILL.md").is_file())
        self.assertIn("source", result.stderr)


if __name__ == "__main__":
    unittest.main()
