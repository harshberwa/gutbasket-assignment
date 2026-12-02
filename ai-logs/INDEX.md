# AI Usage Logs â€“ Gutbasket Associate Software Engineer Assignment

These logs document how ChatGPT was used while building **Part B (Brew Buddy)**.

## Important: what these logs are

- **Log type:** reconstructed summaries from PDF exports of ChatGPT conversations. They are **not verbatim transcripts**.
- **Developer prompts** are paraphrased into plain English. Short verbatim originals (often Hinglish) are shown beside them.
- **ChatGPT's replies are blank in all exported PDFs.** The "AI Assistance" sections are inferred from the developer's follow-up messages and are marked *(inferred)*. The developer's pasted commands, outputs, code and metrics are shown as they appear.
- Part A is **not evidenced** in the supplied PDFs. These logs record no Part A development history and do not claim it was planned or implemented.
- Actual API spend ($0, free tier, as stated in the pasted output) is kept separate from the estimated cost per 1,000 questions.

## Sessions

| # | Log | Summary | Source PDF (title, uploaded name inferred) |
|---|---|---|---|
| 1 | [Assignment intake and setup](01-assignment-intake-and-setup.md) | JD and notice shared, scope agreed (Parts B and A), tool versions, virtual environment | "JD review and breakdown" (`jd_0.pdf`) |
| 2 | [Gemini setup and baseline](02-gemini-setup-and-baseline.md) | Free Gemini API access, SDK install, connection test, 15 KB files and 15 questions checked, baseline run | "(1)" (`jd_1.pdf`) |
| 3 | [Retrieval development](03-retrieval-development.md) | Six stages of keyword retrieval, tested by printing retrieved IDs | "(2)" (`jd_2.pdf`) |
| 4 | [Optimized implementation and first evaluation](04-optimized-implementation-and-first-evaluation.md) | Indentation fix, optimized script, first run on 15 questions | "(3)" (`jd_3.pdf`) |
| 5 | [Evaluation review, prompt fix and regression](05-evaluation-review-prompt-fix-and-regression.md) | First review (13/15), prompt change, single-question targeted test, later run and second review (14/15), open issues | "(4)" (`jd_4.pdf`) |
| 6 | [Performance and cost analysis](06-performance-and-cost-analysis.md) | Token, latency and cost comparison with cross-check | "(4)" plus data from sessions 2 and 4 |
| 7 | [Observed issues, AI mistakes and technical decisions](07-ai-review-and-technical-decisions.md) | Developer contribution, AI assistance, observed issues split into three groups, decisions | Sessions 1â€“6 |
| 8 | [Final review and open items](08-final-review-and-open-items.md) | `ai-logs` folder discussion, claim cross-check, incomplete and unverified work | "(4)" p. 12 |

The mapping between uploaded file names and conversation titles is inferred from the order of the uploads. *Requires confirmation.*

## Original source conversations

| Link | Title shown on the page | Status |
|---|---|---|
| https://chatgpt.com/share/6b0eb463-3df0-83e8-a9c8-19fb82a677b0 | JD review and breakdown (1) | **Inaccessible**: only the page title loaded, no messages |
| https://chatgpt.com/share/6b0eb489-dac0-83ee-a412-26f0c3e5fec2 | JD review and breakdown (2) | **Inaccessible**: only the page title loaded |
| https://chatgpt.com/share/6b0eb498-69ac-83e8-a51d-51e3e02fdc7a | JD review and breakdown (3) | **Inaccessible**: only the page title loaded |
| https://chatgpt.com/share/6b0eb4a5-8508-83ee-b29a-b9f876ab09c7 | JD review and breakdown (4) | **Inaccessible**: only the page title loaded |
| https://chatgpt.com/share/6b0eb4af-ef94-83ee-81d2-1f1b347403f7 | JD review and breakdown (5) | **Inaccessible**, and **no PDF was supplied for this conversation** |

The logs were built from the PDF exports instead. The unnumbered conversation "JD review and breakdown" has no share link in the list.

## Summary of development contribution and AI assistance

See [Session 7](07-ai-review-and-technical-decisions.md). The developer set up the environment and API access, checked the 15 knowledge base files and 15 evaluation questions, ran the scripts locally, and tested retrieval changes. The developer also pasted results from a later 15-question run that the review associates with the prompt change; the run command and prompt version are not visible in the export. The authorship of the knowledge base content, evaluation questions and some code is not established by the supplied exports. ChatGPT likely provided step-by-step guidance and some code, but its replies are missing, so this remains inferred.

## Observed Issues, AI Mistakes and Debugging Corrections

See [Session 7](07-ai-review-and-technical-decisions.md#observed-issues-ai-mistakes-and-debugging-corrections). Issues are split into (A) confirmed Gemini/Brew Buddy response issues, (B) AI-assisted implementation or retrieval issues where AI involvement is plausible but not proven, and (C) general debugging incidents. Each issue states whether AI authorship is confirmed, inferred or unknown. The PDFs do not confirm any ChatGPT-authored mistake.

## Incomplete or unverified work

See [Session 8](08-final-review-and-open-items.md#incomplete-or-unverified-work). Most important: ChatGPT replies are missing from the exports, Part A is not evidenced, conversation "(5)" was not supplied, and the second evaluation review, as exported in the PDF, contains stale statements. The repository's review file may have been updated separately and should be checked before submission.
