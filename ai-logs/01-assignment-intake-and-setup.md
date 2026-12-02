# AI Session 1 â€“ Assignment Intake and Environment Setup

**Project:** Gutbasket Associate Software Engineer Assignment
**AI Assistant:** ChatGPT
**Log Type:** AI-Assisted Development Record (reconstructed summary from a PDF export; not a verbatim transcript)
**Date:** Not shown in the export. PDF printed 02-12-2026 12:13 (dd-mm-yyyy). *Actual conversation date: requires confirmation.*
**Source:** "JD review and breakdown" (uploaded as `jd_0.pdf`, mapping inferred), pages 1â€“4

> **Reading note:** The exported PDF shows the developer's messages and pasted terminal output. ChatGPT's replies appear as blank "ChatGPT" labels. Statements about AI assistance are therefore *(inferred)* from the developer's follow-up messages. Prompts below are paraphrased from the original (often Hinglish) messages; short verbatim originals are shown for reference.

## Objective

Share the job description and assignment notice with ChatGPT, agree which parts to build, and prepare the local development environment.

## Development Discussion

1. The developer uploaded the job description PDF and asked ChatGPT to review it before sharing the assignment (p. 1).
2. The developer pasted the pre-interview assignment notice. It says the shortlisted candidates must complete the assigned assessment and submit it before **05/12/2026, 2:00 PM**. The notice says the technical assignment itself was sent by email, so the assignment brief is **not** in the supplied PDFs (p. 1).
3. The developer decided to work on **Part B and Part A** (p. 2).
4. ChatGPT appears to have asked about the editor and tool versions *(inferred)*. The developer answered "VS Code" and pasted version output (p. 2).
5. The developer asked how to check which user is logged in to Git, then confirmed everything was set up (p. 2).
6. Later in the conversation the terminal prompt shows an active virtual environment in a `part-b-brewbuddy` folder. The developer pasted the Python version and a `pip show python-dotenv` result (pp. 3â€“4).

## Developer Prompts

| # | Paraphrased prompt | Original (verbatim) |
|---|---|---|
| 1 | "Please review this job description first. I will send the assignment after that." | bhai phle ye jd dekh phir assignment bhejta hu |
| 2 | "I need to complete this assignment and submit it before 5 December. Here is the notice." | bhai ye mereko karke bhejna h 5 december se phle |
| 3 | "We will work on Part B and Part A." | bhai part b + a hi karenge |
| 4 | "I am using VS Code." | ha bhai vs code |
| 5 | (Pasted `node -v`, `npm -v`, `python --version`, `git --version` output) | â€“ |
| 6 | "How do I check which user is logged in to Git?" | bhai git me kon user login h check kese karte h |
| 7 | "Everything is set up." | ha bhai sab set h |
| 8 | (Pasted `python --version` and `python -m pip show python-dotenv` from the virtual environment) | â€“ |

The export also contains many one-word "done" messages. They are consistent with a step-by-step workflow where the developer reported finishing each instruction. The instructions themselves are not visible.

## AI Assistance

Not visible in the export. Based on the developer's replies *(inferred)*:

- Likely: a review of the job description and notice, questions about the editor and tool versions, an explanation of how to check the Git user, and step-by-step guidance for the project folder and virtual environment.
- None of this is confirmed because the replies are blank.

## Implementation and Testing

Confirmed by pasted output:

| Check | Result | Page |
|---|---|---|
| Node.js | v24.12.0 | 2 |
| npm | 11.6.2 | 2 |
| Python | 3.14.0 | 2, 3 |
| Git | 2.50.0.windows.1 | 2 |
| `python-dotenv` in the project's `.venv` | 1.2.4 | 3â€“4 |

Not visible: the Git user check command and result, and how the project folder and virtual environment were created. The prompt prefix `(.venv)` shows the environment was active.

## Technical Decisions

- Scope: Part B (Brew Buddy) and Part A (product page), stated by the developer.
- Python is the language for Part B (Python 3.14.0 in the virtual environment).

## Outcome and Learnings

- The development environment was ready and verified by version commands.
- **Limitations:** the assignment brief is not in the PDFs, so its exact requirements are unverified here. No Part A planning or implementation appears in this session. The Node/npm check may be preparation for Part A, but the chat does not say so.
