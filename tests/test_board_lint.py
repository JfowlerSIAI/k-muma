"""Check the linter's exit status on personal tasks and verified requests."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class BoardLintTest(unittest.TestCase):
    def check_card(self, fields, exit_code=0):
        script = Path(__file__).resolve().parents[1] / "scripts/board-lint.py"
        with tempfile.TemporaryDirectory() as folder:
            card = Path(folder) / "Travel" / "Register.md"
            card.parent.mkdir()
            if not fields.startswith("Last update:"):
                fields = "Last update: 2026-01-05\n" + fields
            card.write_text(
                "---\nStatus: Human to do\nOwner:\n- Human\nSummary: Register\n" + fields + "\n---\n",
                encoding="utf-8",
            )
            result = subprocess.run([sys.executable, script, folder], capture_output=True, text=True)
        self.assertEqual(result.returncode, exit_code, result.stdout + result.stderr)
        self.assertIn("1 card checked", result.stdout)
        return result.stdout

    def test_missing_verification_warns(self):
        for fields in ("", "Deferred until: 2099-01-01", "Verified against: Source"):
            self.assertIn("Warning: Needs verification", self.check_card(fields))

    def test_source_text(self):
        def check(source):
            return self.check_card("Verified: 2026-01-05\nVerified against: " + source)

        for value in ('"#412 on the tracker"', "https://example.com/#412", "'[[Tracker]]' # checked"):
            self.assertNotIn("Warning", check(value))
        for value in ("null # todo", "false", "true", "412", "''", "[]"):
            self.assertIn("Missing Verified against", check(value))

    def test_dates(self):
        for key in ("Verified", "Deferred until", "Do by", "Last update"):
            self.assertIn(key + " needs a date", self.check_card(key + ": 2026-02-29", 1))
        self.assertIn("future", self.check_card("Verified: 2099-01-01", 1))
        fields = "Verified: 2024-02-29\nVerified against: File\nDeferred until: 2024-03-01"
        self.assertIn("Recheck source", self.check_card(fields))
        self.assertIn("Deferred past", self.check_card("Do by: 2099-01-07\nDeferred until: 2099-01-08"))
