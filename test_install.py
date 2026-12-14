"""Tests for the catalog and the extractor. No network needed.

    python -m unittest -v test_install
"""

import io
import json
import tarfile
import tempfile
import unittest
from pathlib import Path

from install import archive_prefix, extract_skill, find_entry, load_catalog

KNOWN_LICENCES = {"MIT", "Apache-2.0", "none"}


def make_tarball(entry, files):
    """Build an in-memory tarball shaped like a GitHub source archive."""
    buffer = io.BytesIO()
    prefix = archive_prefix(entry) + entry["path"].strip("/") + "/"
    with tarfile.open(fileobj=buffer, mode="w:gz") as tar:
        for name, text in files.items():
            data = text.encode("utf-8")
            info = tarfile.TarInfo(prefix + name)
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
        other = tarfile.TarInfo(archive_prefix(entry) + "README.md")
        data = b"not part of the skill"
        other.size = len(data)
        tar.addfile(other, io.BytesIO(data))
    buffer.seek(0)
    return buffer.read()


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.catalog = load_catalog()
        self.entries = self.catalog["skills"]

    def test_catalog_is_not_empty(self):
        self.assertGreater(len(self.entries), 0)

    def test_names_are_unique(self):
        names = [e["name"] for e in self.entries]
        self.assertEqual(len(names), len(set(names)))

    def test_required_fields(self):
        for entry in self.entries:
            for field in ("name", "category", "repo", "path", "ref", "licence", "install", "why"):
                self.assertIn(field, entry, "{} is missing {}".format(entry.get("name"), field))
            self.assertEqual(len(entry["ref"]), 40, "{} has no pinned commit".format(entry["name"]))
            self.assertIn(entry["licence"], KNOWN_LICENCES)
            self.assertIn(entry["install"], {"copy", "link-only"})

    def test_link_only_entries_have_no_licence(self):
        for entry in self.entries:
            if entry["install"] == "link-only":
                self.assertEqual(entry["licence"], "none", entry["name"])
            else:
                self.assertNotEqual(entry["licence"], "none", entry["name"])

    def test_find_entry(self):
        self.assertEqual(find_entry(self.catalog, "xlsx")["name"], "xlsx")
        self.assertIsNone(find_entry(self.catalog, "no-such-skill"))


class ExtractTests(unittest.TestCase):
    def setUp(self):
        self.catalog = load_catalog()
        self.entry = find_entry(self.catalog, "xlsx")

    def test_only_the_skill_folder_is_written(self):
        data = make_tarball(self.entry, {"SKILL.md": "# xlsx", "reference.md": "notes"})
        with tempfile.TemporaryDirectory() as tmp:
            written = extract_skill(data, self.entry, Path(tmp))
            self.assertEqual(sorted(written), ["SKILL.md", "reference.md"])
            self.assertTrue((Path(tmp) / "SKILL.md").exists())
            self.assertFalse((Path(tmp) / "README.md").exists())

    def test_traversal_is_refused(self):
        data = make_tarball(self.entry, {"../../escape.txt": "nope"})
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                extract_skill(data, self.entry, Path(tmp))


if __name__ == "__main__":
    unittest.main()
