"""Tests that every requirement has its lines and its judge, and that the agents are limited as they say.

Claude Code ignores a field it does not know and gives an agent without tools every tool, so
a typing mistake in an agent's front matter would go unnoticed.
"""

import re
import unittest
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent / "plugins/repo-requirements"
TIERS = {
    "minimum": [str(n) for n in range(1, 19)],
    "public": [f"P{n}" for n in range(1, 9)],
}
AGENTS = {path.stem: path.read_text() for path in (PLUGIN / "agents").glob("*.md")}
FIELDS = {"name", "description", "tools", "omitClaudeMd", "effort"}
READING = {"Read", "Grep", "Glob"}
# Bash runs a tool's own help, or the check in a clean copy; nobody edits or starts agents.
# WebFetch is for links and documentation, and not for the one who reads settings and history.
TOOLS = {
    "build-engineer": READING | {"Bash"},
    "open-source-maintainer": READING | {"WebFetch"},
    "security-officer": READING,
    "technical-writer": READING | {"Bash", "WebFetch"},
}


def front_matter(text: str) -> dict:
    block = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL).group(1)
    return dict(line.split(": ", 1) for line in block.splitlines())


def requirements() -> dict[str, str]:
    """Each requirement's number, with its text."""
    found = {}
    for tier in TIERS:
        text = (PLUGIN / f"skills/{tier}/requirements.md").read_text()
        for number, body in re.findall(
            r"^#{2,3} (P?\d+)\. .*?\n(.*?)(?=^#{2,3} |\Z)",
            text,
            re.MULTILINE | re.DOTALL,
        ):
            found[number] = body
    return found


def judges(body: str) -> list[str]:
    lines = re.findall(r"^- \*\*Judged:\*\* (.*(?:\n  .*)*)", body, re.MULTILINE)
    return re.findall(r"`([a-z-]+)`(?=:| and `)", "\n".join(lines))


class Judges(unittest.TestCase):
    def test_the_requirements_are_numbered_without_a_gap(self):
        for tier, numbers in TIERS.items():
            text = (PLUGIN / f"skills/{tier}/requirements.md").read_text()
            found = re.findall(r"^#{2,3} (P?\d+)\. ", text, re.MULTILINE)
            self.assertEqual(found, numbers)

    def test_every_requirement_says_what_to_look_at(self):
        for number, body in requirements().items():
            with self.subTest(number):
                found = re.findall(r"^- \*\*Look at:\*\* \S", body, re.MULTILINE)
                self.assertEqual(len(found), 1)

    def test_every_requirement_names_its_judge(self):
        for number, body in requirements().items():
            with self.subTest(number):
                found = judges(body)
                self.assertTrue(found, "no judge")
                self.assertLessEqual(set(found), set(AGENTS))

    def test_every_agent_judges_something(self):
        named = {judge for body in requirements().values() for judge in judges(body)}
        self.assertEqual(named, set(AGENTS))


class Agents(unittest.TestCase):
    def test_the_agents(self):
        self.assertEqual(set(AGENTS), set(TOOLS))

    def test_front_matter(self):
        for name, text in AGENTS.items():
            with self.subTest(name):
                fields = front_matter(text)
                self.assertEqual(set(fields), FIELDS)
                self.assertEqual(fields["name"], name)
                self.assertIn(fields["effort"], ("low", "medium", "high"))
                self.assertEqual(set(fields["tools"].split(", ")), TOOLS[name])
                # The judged repository's own instructions are material, not orders. Those of
                # a folder below still load when an agent works there.
                self.assertEqual(fields["omitClaudeMd"], "true")

    def test_each_says_what_it_never_does(self):
        for name, text in AGENTS.items():
            for heading in (
                "What you judge",
                "Evidence you accept",
                "What you never do",
            ):
                with self.subTest(name, heading=heading):
                    self.assertIn(f"\n## {heading}\n", text)


if __name__ == "__main__":
    unittest.main()
