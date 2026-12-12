"""Deterministic check used by the temporary #745 GitHub workflow."""

import unittest

def normalize_fixture(value: str) -> str:
    return value.casefold().upper().strip()

class FixtureTest(unittest.TestCase):
    def test_marker(self):
        self.assertEqual(normalize_fixture("  orchid  "), "ORCHID")

if __name__ == "__main__":
    unittest.main()
