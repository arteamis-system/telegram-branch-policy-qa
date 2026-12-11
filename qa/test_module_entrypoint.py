import os
import subprocess
import unittest
from pathlib import Path


class ModuleEntrypointTest(unittest.TestCase):
    def test_discovers_fixture_from_another_working_directory(self):
        qa_dir = Path(__file__).resolve().parent
        result = subprocess.run(
            ["python3", "-m", "qa", "-p", "test_fixture.py", "-v"],
            cwd=qa_dir,
            env={**os.environ, "PYTHONPATH": str(qa_dir.parent)},
            capture_output=True,
            text=True,
        )

        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertIn("test_trim_and_uppercase (test_fixture.LabelTest", output)
        self.assertIn("test_normalize_to_nfc (test_fixture.LabelTest", output)
        self.assertIn("Ran 2 tests", output)
