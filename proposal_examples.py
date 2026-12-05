from pathlib import Path


PROPOSAL_EXAMPLES_DIR = Path(__file__).resolve().parent / "user_data" / "examples"
PROPOSAL_TYPES = {
    "1": ("upwork", "Upwork"),
    "2": ("job_application", "Job application"),
}
SUPPORTED_PROPOSAL_TYPES = {proposal_type for proposal_type, _ in PROPOSAL_TYPES.values()}


def select_proposal_type() -> str:
    print("Select proposal type:")
    for choice, (_, label) in PROPOSAL_TYPES.items():
        print(f"{choice}. {label}")

    while True:
        selection = input("Enter choice: ").strip()
        if selection in PROPOSAL_TYPES:
            return PROPOSAL_TYPES[selection][0]
        print(f"Enter a number from 1 to {len(PROPOSAL_TYPES)}.")


def load_proposal_examples(
    proposal_type: str,
    examples_directory: Path = PROPOSAL_EXAMPLES_DIR,
) -> str:
    if proposal_type not in SUPPORTED_PROPOSAL_TYPES:
        raise ValueError(f"Unsupported proposal type: {proposal_type}")

    type_directory = examples_directory / proposal_type
    if not type_directory.is_dir():
        return ""

    examples = []
    for example_file in sorted(
        (
            path
            for path in type_directory.iterdir()
            if path.is_file() and path.suffix.lower() == ".txt"
        ),
        key=lambda path: path.name.lower(),
    ):
        content = example_file.read_text(encoding="utf-8").strip()
        if not content:
            raise ValueError(f"Example file is empty: {example_file.name}")
        examples.append(f"Example ({example_file.name}):\n{content}")

    return "\n\n".join(examples)
