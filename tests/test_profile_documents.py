import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from profile_documents import (
    list_profile_documents,
    load_profile_document,
    select_profile_document,
)


class ProfileDocumentsTests(unittest.TestCase):
    def test_lists_supported_documents_in_name_order(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory)
            (directory / "resume.TXT").write_text("profile", encoding="utf-8")
            (directory / "portfolio.pdf").touch()
            (directory / "notes.md").touch()

            self.assertEqual(
                [path.name for path in list_profile_documents(directory)],
                ["portfolio.pdf", "resume.TXT"],
            )

    def test_selects_requested_document_after_invalid_input(self):
        documents = [Path("one.pdf"), Path("two.txt")]
        with patch("builtins.input", side_effect=["0", "2"]):
            self.assertEqual(select_profile_document(documents), documents[1])

    def test_rejects_selection_when_no_documents_are_available(self):
        with self.assertRaises(ValueError):
            select_profile_document([])

    def test_reads_text_profile_document(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            document = Path(temporary_directory) / "resume.txt"
            document.write_text("Python developer", encoding="utf-8")

            self.assertEqual(load_profile_document(document), "Python developer")

    def test_reads_pdf_profile_document_pages(self):
        document = Path("resume.pdf")
        pages = [Mock(page_content="Python"), Mock(page_content="developer")]
        with patch("profile_documents.PyPDFLoader") as pdf_loader:
            pdf_loader.return_value.load.return_value = pages

            self.assertEqual(
                load_profile_document(document),
                "Python\ndeveloper",
            )

        pdf_loader.assert_called_once_with(str(document))


if __name__ == "__main__":
    unittest.main()
