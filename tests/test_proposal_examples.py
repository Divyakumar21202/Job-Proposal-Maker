import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from proposal_examples import load_proposal_examples, select_proposal_type


class ProposalExamplesTests(unittest.TestCase):
    def test_selects_type_after_invalid_input(self):
        with patch("builtins.input", side_effect=["3", "2"]):
            self.assertEqual(select_proposal_type(), "job_application")

    def test_loads_only_selected_type_examples_in_name_order(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            examples_directory = Path(temporary_directory)
            upwork_directory = examples_directory / "upwork"
            job_directory = examples_directory / "job_application"
            upwork_directory.mkdir()
            job_directory.mkdir()
            (upwork_directory / "b.txt").write_text("Upwork example B", encoding="utf-8")
            (upwork_directory / "a.txt").write_text("Upwork example A", encoding="utf-8")
            (upwork_directory / "ignored.md").write_text("Not loaded", encoding="utf-8")
            (job_directory / "job.txt").write_text("Job example", encoding="utf-8")

            examples = load_proposal_examples("upwork", examples_directory)

            self.assertLess(examples.index("a.txt"), examples.index("b.txt"))
            self.assertIn("Upwork example A", examples)
            self.assertIn("Upwork example B", examples)
            self.assertNotIn("Job example", examples)
            self.assertNotIn("Not loaded", examples)

    def test_missing_examples_returns_empty_text(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            self.assertEqual(
                load_proposal_examples("upwork", Path(temporary_directory)),
                "",
            )

    def test_rejects_unknown_proposal_type(self):
        with self.assertRaises(ValueError):
            load_proposal_examples("../other")


if __name__ == "__main__":
    unittest.main()
