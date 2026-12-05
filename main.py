from proposal_agent import app
from profile_documents import (
    PROFILE_DOCUMENTS_DIR,
    list_profile_documents,
    load_profile_document,
    select_profile_document,
)
from proposal_examples import (
    PROPOSAL_EXAMPLES_DIR,
    load_proposal_examples,
    select_proposal_type,
)


def main():
    proposal_type = select_proposal_type()
    try:
        proposal_examples = load_proposal_examples(proposal_type)
    except (OSError, ValueError) as error:
        raise SystemExit(f"Could not read proposal examples: {error}") from error

    if not proposal_examples:
        print(
            f"No examples found for {proposal_type} in "
            f"{PROPOSAL_EXAMPLES_DIR / proposal_type}; continuing without examples."
        )

    profile_documents = list_profile_documents()
    if not profile_documents:
        raise SystemExit(
            f"No PDF or TXT profile documents found in {PROFILE_DOCUMENTS_DIR}. "
            "Add a document and run the app again."
        )

    profile_document = select_profile_document(profile_documents)
    try:
        user_profile = load_profile_document(profile_document)
    except (OSError, ValueError) as error:
        raise SystemExit(f"Could not read {profile_document.name}: {error}") from error

    job_description = input("Enter job details: ")

    user_input = "Please help me to make proposal for the given details."

    while user_input != "exit":
        result = app.invoke({
            "job_description": job_description,
            "user_input": user_input,
            "user_profile": user_profile,
            "proposal_type": proposal_type,
            "proposal_examples": proposal_examples,
        })
        print("ai: ", result["result"])
        user_input = input("you: ")


if __name__ == "__main__":
    main()

