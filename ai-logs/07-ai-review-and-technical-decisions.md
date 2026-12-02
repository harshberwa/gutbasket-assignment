# AI Session 7 â€“ Observed Issues, AI Mistakes, Debugging Corrections and Technical Decisions

**Project:** Gutbasket Associate Software Engineer Assignment
**AI Assistant:** ChatGPT
**Log Type:** Consolidated review prepared from Sessions 1â€“6 (reconstructed summary; not a transcript of a separate conversation)
**Date:** Not applicable. Based on conversations whose dates are not shown in the exports.

> **Reading note:** ChatGPT's replies are blank in all exported PDFs. Everything below comes from the developer's messages, pasted commands, pasted outputs and code. Where authorship of a command or code change is unknown, it is marked *(author not confirmed)* or *(inferred)*.

## Objective

Summarise who did what, separate the different kinds of issues seen in the conversations, and record the technical decisions.

## Development Discussion

### Developer contribution (supported by the exports)

- Set up the local environment: VS Code, virtual environment, `python-dotenv`, `google-genai` (Sessions 1â€“2). The terminal prompts show the developer running these commands.
- Used Google AI Studio to get access to the Gemini API, asked for a free option, and switched accounts when options did not appear (Session 2).
- The project contains 15 knowledge base JSON files and a 15-question evaluation file. Their existence and counts were checked with terminal commands (Sessions 2â€“3). **Who wrote their content is not visible**, and the conversation that created them is not in the PDFs.
- Ran the baseline and optimized scripts and pasted the outputs back (Sessions 2â€“5).
- Tested retrieval repeatedly, pasting the retrieved IDs after each change (Session 3).
- Reported errors (indentation error, PowerShell error, empty file) (Sessions 3â€“5).
- Pasted a targeted test and a later run's results after the prompt change (Session 5). The prompt change itself is not visible, so its author is not confirmed.

### AI assistance (inferred; replies are blank)

- Likely: step-by-step guidance (the developer asked for this and replied "done" after steps).
- Likely: code for the scripts and retrieval logic, because the developer repeatedly asked for "the full updated file". This is not confirmed.
- Possible: analysis of results, the evaluation review text and the cost estimate.

## Developer Prompts

Examples of developer behaviour that the exports actually show:

| Behaviour | Evidence | Original (verbatim) |
|---|---|---|
| Asked for clarification on options | Session 2 | bhai or konse konse options h |
| Cost-conscious choice | Session 2 | bhai inme se free konsa h jisme single cost na jaye |
| Reported that the screen did not match the instructions | Session 2 | bhai isme toh options hi ni aa rha h |
| Reported an error with the code | Session 4 | bhai indentation error aa rha h |
| Reported wrong file state | Session 3 | that file is empty optimized one |
| Pasted test output after every change | Sessions 2â€“5 | â€“ |
| Questioned a suggested approach | Session 8 | bhai ye toh shi nhi h assignment ke hisab se toh isse hatkar kuch karna ho toh |

## AI Assistance

See the summary above and the per-session logs.

## Observed Issues, AI Mistakes and Debugging Corrections

### What the PDFs prove and do not prove

**They prove:** the visible outputs, error messages and pasted code, and that the developer ran commands on a local machine (terminal prompts are visible).

**They do not prove:**

- Who wrote any command or code change. ChatGPT's replies are blank.
- That any ChatGPT suggestion was wrong. The suggestions themselves are not visible.
- What the system prompt said before or after the change.

Only the group A response issues are confirmed observations, and they come from the Gemini-powered Brew Buddy app, not from ChatGPT. For groups B and C, AI authorship is inferred or unknown, so **none of them is a confirmed ChatGPT mistake**.

**Authorship labels used below:** *Confirmed* (established by the evidence), *Inferred* (plausible from the developer's messages), *Unknown* (not established).

### A. Confirmed AI-generated response issues (Gemini / Brew Buddy)

"Confirmed" means the answer text is visible in the pasted results and was produced by the app's Gemini call. It does not show whether the cause was the prompt, the knowledge base wording or the model.

| # | What happened | Evidence | AI authorship | Corrected or investigated | Tested? |
|---|---|---|---|---|---|
| A1 | **Unsupported "hand over / connect to support" statements.** Q5 and Q7 say the assistant can hand the customer to support. Other answers (Q4, Q6, Q11, Q12, Q14, Q15) offer to connect to support. No support integration exists. The same wording appears in the baseline answers. | Run 1 answers (Session 4); baseline answers (Session 2); first review, which states no integration exists (Session 5) | Confirmed that the answers came from the Gemini-powered app. The system prompt text is not visible. | System prompt improved. Text of the change and its author are not visible. | A single-question targeted test, then a later run with 15 recorded answers where Q5 and Q7 no longer promise a handoff. The reviewed result changes from 13/15 to 14/15 (Session 5). One answer is still judged bad but is not named. |
| A2 | **Response inconsistency: language.** An English question was answered in Hinglish: Q15 in run 1, and Q7 in the later run. | Session 4 and Session 5 answers | Confirmed (app output) | None visible | No. Not mentioned in the review. Kept as a limitation. |
| A3 | **Response inconsistency: possible overstatement.** The Q15 later-run answer begins "Yes, you can!" although the knowledge base only says to contact support and that changes cannot be guaranteed after shipping. The targeted test answer for the same question did not start this way. | Session 5 answers | Confirmed (app output) | None visible | No. Unconfirmed whether this is the "1 bad answer" in the second review. Kept as a limitation. |

### B. AI-assisted implementation or retrieval issues (AI involvement plausible, not proven)

| # | What happened | Evidence | AI authorship | Corrected or investigated | Tested? |
|---|---|---|---|---|---|
| B1 | **Retrieval versions returned unrelated or missing entries.** Examples: the pregnancy question missing the health-safety entry, the IPL question returning three entries, and "brew" pulling brewing entries into most cold-brew questions. | Retrieval test output across six stages (Session 3) | **Inferred**, not confirmed. The developer repeatedly asked for "the full updated file", which suggests ChatGPT supplied code. Who proposed each change is unknown. | Word-overlap scoring was replaced by keyword intents mapped to knowledge base IDs, then by a priority order with one intent per question. | Yes. Retrieved IDs for 14 evaluation questions were printed after each stage. The final stage matched the intended topics and returned nothing for the IPL question. The angry-customer question was not in that test list. |
| B2 | **Possible contributing cause of A1.** Knowledge base entry `kb-004` contains the wording "hand over to the support team", and the original system prompt text is not visible. | `kb-004` text in Session 3; handoff answers in Sessions 2 and 4 | **Unknown.** This link is an inference by the log author and was not discussed in the visible chats. | Only the system prompt change is mentioned. No knowledge base change is visible. | Not separately tested |

### C. General debugging incidents

| # | What happened | Evidence | AI authorship | Corrected or investigated | Tested? |
|---|---|---|---|---|---|
| C1 | **PowerShell command failed** with "ScriptBlock should only be specified as a value of the Command parameter" for a `python -c` one-liner that prints `results_optimized.json`. | Pasted command and error (PDF (4) p. 4) | **Unknown.** The command may have come from ChatGPT, but this is not established. | The correction is not visible. | Formatted results for all 15 questions appear in the next message, but the command that produced them is not visible. |
| C2 | **Python indentation error** in the optimized script. The pasted `__main__` block mixes indentation levels. The pasted text also uses `SYSTEM_PROMPT` without defining it. | Developer's report and pasted script (Session 4) | **Unknown** for the faulty version. **Inferred** that the corrected full file came from ChatGPT, since the developer asked for it. | A complete updated file was requested. | Yes. The script then ran and printed results for 15 questions. |
| C3 | **A `Get-Content` command used a file name that does not exist** (`kb-001-storage.json`; the real file is `storage.json`). | PDF (1) p. 11 | **Unknown** | The developer listed the folder and displayed the entry. | Yes (directory listing and file content shown) |
| C4 | **Developer reported the optimized file was empty.** | PDF (2) p. 1 | Unknown | Not visible. Later runs show a working script. | Not applicable |
| C5 | **Expected AI Studio options did not appear;** the developer switched accounts. | PDF (1) pp. 2â€“3 | Not applicable | A "Copy cURL quickstart" screen and a successful connection test follow. The cause is not shown. | Yes (connection test output) |
| C6 | **Garbled characters** (for example "2Ã¢â‚¬â€œ6Ã‚Â°C") in PowerShell `Get-Content` output of JSON files. | Session 2 | Not applicable | Not confirmed. Later Python `print` output shows correct characters, so this is probably a console display issue. | No |

**Not claimed:** a rejected ChatGPT recommendation. The only visible pushback is in Session 8, and the suggestion it refers to is not visible.

## Technical Decisions

| Decision | Evidence | Decision-maker |
|---|---|---|
| Use a free Gemini API route | The developer asked which option would not cost anything | Developer (clear from the message) |
| Work on Part B and Part A | "bhai part b + a hi karenge" | Developer |
| Keep a full-knowledge-base baseline to compare against | Baseline results file and metrics | Not visible |
| Use keyword/intent retrieval, simplified to one priority intent per question | Code and test outputs in Sessions 3â€“4 | Not visible. Requires confirmation. |
| Fix handoff wording with prompt changes rather than a new feature | Review text in Session 5 | Not visible |

**Simpler-approach example:** the move from scoring with synonyms to a fixed priority list of intents mapped to knowledge base IDs is the clearest case of choosing a simpler design. The exports do not show who proposed it.

## Outcome and Learnings

- Test output was used to spot retrieval and answer problems.
- Several fixes needed more than one round.
- Some problems (language mismatches, an unnamed bad answer, stale review text) are not mentioned in the visible parts of the chats. The AI replies are blank, so it cannot be said whether they were discussed there.
- Single-run results and a single-question regression test are weak evidence of stability.
