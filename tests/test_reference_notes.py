"""Tests that the notes in docs/reference/ have the fields and sections requirement 17 asks for."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = (
    ROOT / "plugins/repo-requirements/skills/document/templates/reference.md"
).read_text()
NOTES = sorted((ROOT / "docs/reference").glob("*.md"))
PARTS = {
    "status": "verified",
    "date": "2026-01-01",
    "version": "a program 1",
    "Source": "- it says so",
    "What depends on it": "- a test",
}


def parts(text: str) -> dict[str, str]:
    """The fields of a document's front matter and its sections, with what each says."""
    if not text.startswith("---\n"):
        return {}
    front, _, body = text.removeprefix("---\n").partition("\n---\n")
    fields = [line.partition(":")[::2] for line in front.splitlines()]
    sections = re.findall(
        r"^## ([^\n]+)\n(.*?)(?=^## |\Z)", body, re.MULTILINE | re.DOTALL
    )
    return {name: value.strip() for name, value in fields + sections}


def lacks(note: str) -> set[str]:
    """The template's parts that a note does not have, or has empty or not filled in."""
    said, template = parts(note), parts(TEMPLATE)
    return {name for name in template if said.get(name, "") in ("", template[name])}


def written(said: dict[str, str]) -> str:
    """A note with these parts."""
    fields = [f"{name}: {text}\n" for name, text in said.items() if name[0].islower()]
    sections = [
        f"## {name}\n\n{text}\n" for name, text in said.items() if name[0].isupper()
    ]
    return "---\n" + "".join(fields) + "---\n\n# A note\n\n" + "\n".join(sections)


class ReferenceNotes(unittest.TestCase):
    def test_every_note_has_all_of_it(self):
        for path in NOTES:
            with self.subTest(path.name):
                note = path.read_text()
                self.assertEqual(lacks(note), set())
                self.assertIn(parts(note)["status"], ("verified", "reported"))
                self.assertRegex(parts(note)["date"], r"\A\d{4}-\d\d-\d\d\Z")

    def test_a_note_that_lacks_a_part_is_found(self):
        self.assertEqual(lacks(written(PARTS)), set())
        self.assertEqual(lacks(TEMPLATE), set(PARTS))
        self.assertEqual(lacks("\n" + written(PARTS)), set(PARTS))
        for name in PARTS:
            with self.subTest(name):
                without = {
                    other: said for other, said in PARTS.items() if other != name
                }
                self.assertEqual(lacks(written(without)), {name})
                self.assertEqual(lacks(written(PARTS | {name: ""})), {name})


if __name__ == "__main__":
    unittest.main()
