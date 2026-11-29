"""Tests that scripts/isolated keeps what it runs away from the owner's files and settings."""

import os
import pwd
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ISOLATED = ROOT / "plugins/repo-requirements/scripts/isolated"


def can_isolate() -> bool:
    """Whether this computer has bubblewrap and lets it run."""
    if not shutil.which("bwrap"):
        return False
    probe = ["bwrap", "--unshare-all", "--share-net", "--ro-bind", "/", "/", "true"]
    return subprocess.run(probe, check=False, capture_output=True).returncode == 0


class InCI(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("CI"), "only CI has to")
    def test_nothing_below_is_skipped(self):
        self.assertTrue(can_isolate(), "bubblewrap cannot run here")


@unittest.skipUnless(can_isolate(), "bubblewrap cannot run here")
class Isolated(unittest.TestCase):
    def setUp(self):
        self.folder = Path(tempfile.mkdtemp(prefix="isolated-"))
        self.addCleanup(shutil.rmtree, self.folder)

    def run_in(self, script: str, **environment) -> subprocess.CompletedProcess:
        return subprocess.run(
            [str(ISOLATED), str(self.folder), "sh", "-c", script],
            check=False,
            capture_output=True,
            text=True,
            timeout=60,
            env={**os.environ, **environment},
        )

    def ok(self, script: str, **environment) -> str:
        result = self.run_in(script, **environment)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def test_a_folder_that_is_not_there(self):
        missing = self.folder / "missing"
        result = subprocess.run(
            [str(ISOLATED), str(missing), "true"],
            check=False,
            capture_output=True,
            timeout=60,
        )
        self.assertEqual(result.returncode, 66)
        self.assertFalse(missing.exists())

    def test_a_worktree_is_refused(self):
        (self.folder / ".git").write_text("gitdir: /somewhere\n")
        self.assertEqual(self.run_in("true").returncode, 64)

    def test_what_a_sandbox_leaves_is_no_repository(self):
        for make in (Path.touch, Path.mkdir):
            with self.subTest(make.__name__):
                folder = Path(tempfile.mkdtemp(dir=self.folder))
                make(folder / ".git")
                result = subprocess.run(
                    [str(ISOLATED), str(folder), "true"], check=False, timeout=60
                )
                self.assertEqual(result.returncode, 0)

    def test_a_folder_in_a_repository(self):
        (self.folder / ".git").mkdir()
        (self.folder / ".git/HEAD").write_text("ref: refs/heads/main\n")
        inner = self.folder / "inner"
        inner.mkdir()
        result = subprocess.run(
            [str(ISOLATED), str(inner), "true"],
            check=False,
            capture_output=True,
            text=True,
            timeout=60,
        )
        self.assertEqual(result.returncode, 64)
        self.assertIn("a copy inside", result.stderr)

    def test_the_home_of_the_user_counts_whatever_the_environment_says(self):
        home = Path(pwd.getpwuid(os.getuid()).pw_dir).resolve()
        if not home.exists():
            self.skipTest("the home is not there, as inside isolated itself")
        for environment in ({}, {"HOME": "/nonexistent"}):
            for path in (home.parent, home):
                with self.subTest(path, environment=environment):
                    result = subprocess.run(
                        [str(ISOLATED), str(path), "true"],
                        check=False,
                        capture_output=True,
                        timeout=60,
                        env={"PATH": os.environ["PATH"], **environment},
                    )
                    self.assertEqual(result.returncode, 64)

    def test_a_repository_is_refused(self):
        (self.folder / ".git").mkdir()
        (self.folder / ".git/HEAD").write_text("ref: refs/heads/main\n")
        result = self.run_in("true")
        self.assertEqual(result.returncode, 64)
        self.assertIn("is a repository or in one", result.stderr)
        self.assertFalse((self.folder / "home").exists())

    def test_a_folder_around_the_callers_home_is_refused(self):
        home = self.folder / "someone"
        home.mkdir()
        for path in (home, self.folder):
            with self.subTest(path):
                result = subprocess.run(
                    [str(ISOLATED), str(path), "true"],
                    check=False,
                    capture_output=True,
                    text=True,
                    timeout=60,
                    env={**os.environ, "HOME": str(home)},
                )
                self.assertEqual(result.returncode, 64)
                self.assertIn("holds your home", result.stderr)
                self.assertFalse((path / "home").exists())

    def test_the_owners_home_is_not_there(self):
        home = Path.home()
        self.ok(
            f'test ! -e "{home}/.config" && test ! -e "{home}/.ssh" && test ! -e "{home}/.gnupg"'
        )

    def test_nothing_of_the_environment_comes_along(self):
        seen = self.ok(
            "env", GH_TOKEN="dummy", SSH_AUTH_SOCK="/dummy", MY_SECRET="dummy"
        )
        for name in (
            "GH_TOKEN",
            "SSH_AUTH_SOCK",
            "MY_SECRET",
            "DBUS_SESSION_BUS_ADDRESS",
        ):
            self.assertNotIn(f"{name}=", seen)

    def test_no_agent_or_key_reader(self):
        self.ok('test -z "$(ls -A /run | grep -v systemd)"')
        self.ok("test ! -e /dev/bus/usb && test ! -e /dev/hidraw0")

    def test_git_signs_nothing(self):
        script = (
            'cd "$HOME" && git init -q r && cd r && git commit -q --allow-empty -m x'
            " && git cat-file -p HEAD | grep -c gpgsig; test $? -eq 1"
        )
        self.assertEqual(self.ok(script).splitlines()[-1], "0")

    def test_only_the_folder_can_be_written(self):
        self.ok('touch "$HOME/x"')
        for place in ("/usr/x", "/etc/x", str(Path.home() / "x")):
            self.assertNotEqual(self.run_in(f'touch "{place}"').returncode, 0, place)

    def test_it_starts_in_the_folder(self):
        self.assertEqual(self.ok("pwd"), str(self.folder.resolve()))

    def test_the_exit_code_comes_through(self):
        self.assertEqual(self.run_in("exit 7").returncode, 7)


class WithoutBubblewrap(unittest.TestCase):
    def test_it_refuses(self):
        with tempfile.TemporaryDirectory() as folder:
            tools = Path(folder) / "bin"
            tools.mkdir()
            for tool in ("sh", "realpath", "mkdir", "env"):
                (tools / tool).symlink_to(shutil.which(tool))
            result = subprocess.run(
                [str(ISOLATED), folder, "true"],
                check=False,
                capture_output=True,
                text=True,
                env={"PATH": str(tools)},
            )
        self.assertEqual(result.returncode, 69)
        self.assertIn("bubblewrap", result.stderr)


if __name__ == "__main__":
    unittest.main()
