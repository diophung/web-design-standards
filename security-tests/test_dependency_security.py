"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def locked_gems(path, name):
    text = (ROOT / path).read_text(encoding="utf-8")
    return re.findall(rf"^    {re.escape(name)} \(([^)]+)\)$", text, re.MULTILINE)


class DependencySecurity(unittest.TestCase):
    def test_redcarpet(self):
        values = locked_gems("Gemfile.lock", "redcarpet")
        self.assertTrue(values, "Missing redcarpet")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.5.1"))

    def test_jekyll(self):
        values = locked_gems("Gemfile.lock", "jekyll")
        self.assertTrue(values, "Missing jekyll")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.6.3"))

    def test_ffi(self):
        values = locked_gems("Gemfile.lock", "ffi")
        self.assertTrue(values, "Missing ffi")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.13.1"))


if __name__ == "__main__":
    unittest.main()
