#!/usr/bin/env python3
"""python3 tools/test_make.py"""
import json
import tempfile
import unittest
from pathlib import Path

import check
import make


class Make(unittest.TestCase):
    def test_keys_are_printed_as_people_read_them(self):
        self.assertEqual(make.keys_of("SUPER + SHIFT + bracketleft"), "Super + Shift + [")
        self.assertEqual(make.keys_of("SUPER + Prior"), "Super + Page Up")
        self.assertEqual(make.keys_of("SUPER + KP_{n}"), "Super + number pad 1 to 0")

    def test_upstream_authors_read_as_a_sentence(self):
        self.assertEqual(make.people(["a", "b", "c"]), "a, b and c")
        self.assertEqual(make.people(["a and b", "c"]), "a and b, with c")

    def test_a_pipe_does_not_break_a_table(self):
        self.assertEqual(make.cell("a | b\nc"), "a \\| b c")

    def test_ember_is_not_named_with_the_service_behind_it(self):
        self.assertEqual(make.without_service("No match. Ryoku Ember runs Some Model for you as part of your plan; OpenAI uses your key"),
                         "No match. Ryoku Ember does this for you as part of your plan; OpenAI uses your key")
        self.assertEqual(make.without_service(None), "")

    def test_a_block_is_replaced_between_its_marks_only(self):
        text = "head\n<!-- made: x -->\nold\n<!-- /made -->\ntail\n"
        self.assertEqual(make.replace_block(text, "x", "new\n"),
                         "head\n<!-- made: x -->\nnew\n<!-- /made -->\ntail\n")
        with self.assertRaises(SystemExit):
            make.replace_block("no marks", "x", "new")


class Check(unittest.TestCase):
    def site(self, files):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name).resolve()
        (root / "nav.json").write_text(json.dumps({"groups": [{"pages": [["a", "A"]]}]}))
        for name, text in files.items():
            (root / name).write_text(text)
        return check.check(root)

    def test_ember_beside_a_service_or_model(self):
        page = '---\ntitle: "A"\ndescription: "b"\n---\n'
        self.assertTrue(any("beside a service" in p for p in self.site({"a.md": page + "Ryoku Ember runs OpenAI for you.\n"})))
        self.assertFalse(any("beside a service" in p for p in self.site({"a.md": page + "Ember needs no key. OpenAI needs yours.\n"})))

    def test_a_good_page_passes(self):
        page = '---\ntitle: "A"\ndescription: "B."\n---\n\n## Go back\n\n[x](#go-back)\n'
        self.assertEqual(self.site({"a.md": page}), [])

    def test_broken_things_are_found(self):
        page = '---\ntitle: "A"\ndescription: "B."\n---\n\n[x](#gone) [y](no.md) <br> simply\n'
        found = " ".join(self.site({"a.md": page}))
        for part in ("no heading for #gone", "broken link no.md", "raw HTML", "'simply'"):
            self.assertIn(part, found)


if __name__ == "__main__":
    unittest.main()
