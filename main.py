from proposal_agent import app
from profile_documents import (
    PROFILE_DOCUMENTS_DIR,
    list_profile_documents,
    load_profile_document,
    select_profile_document,
)


def main():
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
        })
        print("ai: ", result["result"])
        user_input = input("you: ")


if __name__ == "__main__":
    main()

