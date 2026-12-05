# Job Proposal Maker

- AI Agent Application which helps to create job proposal based on given information and data in form of .txt/.pdf files.

## Setup

1. Install the dependencies with `pip install -r requirements.txt`.
2. Set `OPENAI_API_KEY` in a `.env` file in the project directory.
3. Create a `user_data` folder next to `main.py` and place PDF or TXT profile documents in it.
4. Optionally add proposal examples as `.txt` files under
   `user_data/examples/upwork/` or `user_data/examples/job_application/`.
   Each file should contain a sample job description and its ideal proposal.
   Keep the examples short and use only examples you have permission to use.
5. Run `python main.py`.

The `user_data` folder is ignored by Git because it may contain private profile information.
If no examples exist for the selected type, the app continues without them.

## Contribution

- Contributions are welcome. Feel free to open an issue or fix the issue.


