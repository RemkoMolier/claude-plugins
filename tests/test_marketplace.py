"""Tests that what the marketplace lists can be installed, and comes with its licence.

`claude plugin validate` passes a source that does not exist and a version that is none.
"""

import json
import shutil
import subprocess
import tempfile
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKETPLACE = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
REPOSITORY = "https://github.com/RemkoMolier/claude-plugins.git"


def folder(entry: dict) -> str:
    """An entry's folder here: its source's path, also when it names a release on GitHub."""
    source = entry["source"]
    return source["path"] if isinstance(source, dict) else source.removeprefix("./")


class Marketplace(unittest.TestCase):
    def test_every_plugin_is_listed_once(self):
        listed = [plugin["name"] for plugin in MARKETPLACE["plugins"]]
        folders = [path.name for path in (ROOT / "plugins").glob("[!.]*/")]
        self.assertEqual(sorted(listed), sorted(folders))

    def test_every_entry_is_the_plugin_it_names(self):
        for entry in MARKETPLACE["plugins"]:
            with self.subTest(entry["name"]):
                plugin = json.loads(
                    (ROOT / folder(entry) / ".claude-plugin/plugin.json").read_text()
                )
                self.assertEqual(plugin["name"], entry["name"])
                self.assertEqual(plugin["license"], "MIT")
                self.assertRegex(plugin["version"], r"\A\d+\.\d+\.\d+\Z")
                tag = f"{plugin['name']}--v{plugin['version']}"
                self.assertEqual(entry["source"]["source"], "git-subdir")
                self.assertEqual(entry["source"]["ref"], tag)
                self.assertEqual(entry["source"]["url"], REPOSITORY)

    def test_a_release_moves_the_version_and_the_tag(self):
        cog = tomllib.loads((ROOT / "cog.toml").read_text())
        for entry in MARKETPLACE["plugins"]:
            package = cog["monorepo"]["packages"][entry["name"]]
            with tempfile.TemporaryDirectory() as folder:
                copy = Path(folder)
                for path in (
                    ".claude-plugin/marketplace.json",
                    f"{package['path']}/.claude-plugin/plugin.json",
                ):
                    (copy / path).parent.mkdir(parents=True)
                    shutil.copy(ROOT / path, copy / path)
                (copy / package["path"] / "CHANGELOG.md").write_text("# x\n")
                for hook in package["pre_bump_hooks"]:
                    if hook.startswith("sed "):
                        hook = hook.replace("{{version}}", "9.8.7")
                        subprocess.run(
                            ["sh", "-c", hook], cwd=copy / package["path"], check=True
                        )
                plugin = copy / package["path"] / ".claude-plugin/plugin.json"
                self.assertEqual(json.loads(plugin.read_text())["version"], "9.8.7")
                listed = json.loads(
                    (copy / ".claude-plugin/marketplace.json").read_text()
                )
                found = {e["name"]: e["source"]["ref"] for e in listed["plugins"]}
                self.assertEqual(found[entry["name"]], f"{entry['name']}--v9.8.7")

    def test_a_release_is_set_up_for_every_plugin(self):
        cog = tomllib.loads((ROOT / "cog.toml").read_text())
        for entry in MARKETPLACE["plugins"]:
            package = cog["monorepo"]["packages"][entry["name"]]
            self.assertEqual(package["path"], folder(entry))
            hooks = " ".join(package["pre_bump_hooks"])
            self.assertIn(f'"ref": "{entry["name"]}--v', hooks)
            self.assertIn("marketplace.json", hooks)

    def test_every_plugin_brings_the_licence(self):
        # Only the plugin's folder is installed, without the repository's own LICENSE.
        for entry in MARKETPLACE["plugins"]:
            with self.subTest(entry["name"]):
                copy = ROOT / folder(entry) / "LICENSE"
                self.assertEqual(copy.read_text(), (ROOT / "LICENSE").read_text())

    def test_this_repository_uses_its_own_plugins(self):
        settings = json.loads((ROOT / ".claude/settings.json").read_text())
        ((name, marketplace),) = settings["extraKnownMarketplaces"].items()
        self.assertEqual(
            marketplace["source"], {"source": "directory", "path": "./plugins"}
        )
        local = json.loads(
            (ROOT / "plugins/.claude-plugin/marketplace.json").read_text()
        )
        self.assertEqual(local["name"], name)
        self.assertNotEqual(name, MARKETPLACE["name"])
        published = {
            (entry["name"], f"plugins/{entry['name']}", entry["description"])
            for entry in MARKETPLACE["plugins"]
        }
        here = {
            (entry["name"], "plugins/" + folder(entry), entry["description"])
            for entry in local["plugins"]
        }
        self.assertEqual(here, published)
        enabled = {f"{entry['name']}@{name}": True for entry in local["plugins"]}
        self.assertEqual(settings["enabledPlugins"], enabled)

    def test_the_check_validates_every_plugin(self):
        mise = (ROOT / "mise.toml").read_text()
        for entry in MARKETPLACE["plugins"]:
            line = f"claude plugin validate --strict {folder(entry)}"
            self.assertIn(f'"{line}"', mise)


if __name__ == "__main__":
    unittest.main()
