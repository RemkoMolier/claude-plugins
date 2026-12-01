"""Tests that the notes in docs/reference/ have what requirement 17 looks at."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "plugins/repo-requirements/skills/document"
TEMPLATE = SKILL / "templates/reference.md"
NOTES = sorted((ROOT / "docs/reference").glob("*.md"))


def parts(text: str) -> dict[str, str]:
    """The fields of a document's front matter and its sections, with what each says."""
    front, body = re.match(
        r"---\n(.*?)^---\n(.*)", text, re.DOTALL | re.MULTILINE
    ).groups()
    fields = [line.partition(":")[::2] for line in front.splitlines()]
    sections = re.findall(
        r"^## (.+?)\n(.*?)(?=^## |\Z)", body, re.DOTALL | re.MULTILINE
    )
    return {name: value.strip() for name, value in fields + sections}


def lacks(note: str) -> set[str]:
    """What the template has and a note does not, or says nothing about."""
    said = parts(note)
    return {name for name in parts(TEMPLATE.read_text()) if not said.get(name)}


class ReferenceNotes(unittest.TestCase):
    def test_the_template(self):
        self.assertEqual(
            list(parts(TEMPLATE.read_text())),
            ["status", "date", "version", "Source", "What depends on it"],
        )

    def test_every_note_has_all_of_it(self):
        self.assertTrue(NOTES, "no note")
        for path in NOTES:
            with self.subTest(path.name):
                note = path.read_text()
                self.assertEqual(lacks(note), set())
                self.assertIn(parts(note)["status"], ("verified", "reported"))
                self.assertRegex(parts(note)["date"], r"\A\d{4}-\d\d-\d\d\Z")

    def test_a_note_that_lacks_a_part_is_found(self):
        for path in NOTES:
            note = path.read_text()
            for name, said in parts(note).items():
                with self.subTest(path.name, lacks=name):
                    without = note.replace(said, "", 1)
                    self.assertNotEqual(without, note)
                    self.assertIn(name, lacks(without))


if __name__ == "__main__":
    unittest.main()
