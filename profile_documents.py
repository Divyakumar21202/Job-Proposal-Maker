from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader


PROFILE_DOCUMENTS_DIR = Path(__file__).resolve().parent / "user_data"
SUPPORTED_SUFFIXES = {".pdf", ".txt"}


def list_profile_documents(directory: Path = PROFILE_DOCUMENTS_DIR) -> list[Path]:
    if not directory.is_dir():
        return []

    return sorted(
        (
            path
            for path in directory.iterdir()
            if path.is_file() and path.suffix.lower() in SUPPORTED_SUFFIXES
        ),
        key=lambda path: path.name.lower(),
    )


def select_profile_document(documents: list[Path]) -> Path:
    if not documents:
        raise ValueError("No profile documents are available to select.")

    print("Available profile documents:")
    for index, document in enumerate(documents, start=1):
        print(f"{index}. {document.name}")

    while True:
        selection = input("Select a document by number: ").strip()
        if selection.isdigit():
            index = int(selection)
            if 1 <= index <= len(documents):
                return documents[index - 1]
        print(f"Enter a number from 1 to {len(documents)}.")


def load_profile_document(document: Path) -> str:
    suffix = document.suffix.lower()
    if suffix == ".pdf":
        content = "\n".join(
            page.page_content for page in PyPDFLoader(str(document)).load()
        )
    elif suffix == ".txt":
        content = document.read_text(encoding="utf-8")
    else:
        raise ValueError(f"Unsupported profile document type: {suffix or 'unknown'}")

    if not content.strip():
        raise ValueError("The document contains no extractable text.")

    return content
