# AI Session 2 â€“ Gemini API Setup, Knowledge Base Check and Baseline Run

**Project:** Gutbasket Associate Software Engineer Assignment
**AI Assistant:** ChatGPT
**Log Type:** AI-Assisted Development Record (reconstructed summary from a PDF export; not a verbatim transcript)
**Date:** Not shown in the export. PDF printed 02-12-2026 12:14. The directory listing shows the knowledge base files last written on 01-12-2026 between 12:34 and 12:55. *Actual conversation date: requires confirmation.*
**Source:** "JD review and breakdown (1)" (uploaded as `jd_1.pdf`, mapping inferred), pages 1â€“12

> **Reading note:** ChatGPT's replies are blank in the export. AI assistance is *(inferred)* from the developer's messages.

## Objective

Get a Gemini API key on a free option, install the SDK, confirm the API connection, check the knowledge base and evaluation questions, and run the baseline version (full knowledge base in every request).

## Development Discussion

1. **Choosing the access route.** The developer asked what other options were available, said to use the "Compare" option for the Brew Buddy assignment with step-by-step guidance (what "Compare" refers to is not clear from the export), and asked which option was free so no cost would be incurred. The developer then asked what to select on the Google AI Studio onboarding screen ("Develop with Gemini API") (pp. 2â€“3).
2. **Account and API key.** The developer pasted the AI Studio "Make your first API call" text and reported that the expected options did not appear. Later the developer said they had switched accounts, then shared a screenshot with a "Copy cURL quickstart" button. The screenshots are small and partly redacted; one may contain a billing-related message but this is not legible (pp. 2â€“3). No API key appears in the logs.
3. **SDK install.** The developer pasted `python -m pip install google-genai`, asking to run it in the same terminal. `pip show` reported `google-genai` 3.6.1 (pp. 4â€“5).
4. **Connection test.** `test_gemini.py` returned "Brew Buddy connection successful!" with 10 input and 5 output tokens (p. 5).
5. **Evaluation question count.** A PowerShell command counting non-empty lines in `eval/questions.txt` returned 15, run twice (p. 1).
6. **Baseline run.** `python baseline.py` printed "done: 15 questions". The developer displayed `results_baseline.json` (pp. 6â€“10).
7. **Knowledge base check.** `Get-ChildItem .\kb` listed 15 JSON files. A `Get-Content` command for `kb-001-storage.json` failed because the file is actually named `storage.json`. The developer then displayed the content of entry `kb-001` (pp. 11â€“12).

## Developer Prompts

| # | Paraphrased prompt | Original (verbatim) |
|---|---|---|
| 1 | "What other options are there?" | bhai or konse konse options h |
| 2 | "Let's use Compare for the Brew Buddy assignment. Guide me one step at a time." | Let's use Compare for the Brew Buddy assignment. Guide me one step at a time. |
| 3 | "Which of these options is free, so I don't pay anything?" | bhai inme se free konsa h jisme single cost na jaye |
| 4 | "What should I select here? Should it be 'Develop with Gemini API'?" | what brings me select kar du develop with gemini api |
| 5 | "I don't see any options on this screen." (with screenshots) | bhai isme toh options hi ni aa rha h |
| 6 | "I switched my account." | are bro mene account switch kara h |
| 7 | "This is what I got." (screenshot showing a cURL quickstart button) | bhai ye aaaya |
| 8 | "Should I run the install in this same terminal?" (with `pip install google-genai`) | bhai isme hi karuna |
| 9 | (Pasted outputs: `pip show`, `test_gemini.py`, line count, `baseline.py`, `results_baseline.json`, `kb` listing) | â€“ |

## AI Assistance

Not visible. Inferred from the developer's follow-ups:

- Likely: step-by-step guidance through AI Studio and API key setup, and the install and test commands (author not confirmed).
- The author of `test_gemini.py` and `baseline.py` is not visible.
- An "Analyzed" label follows the baseline results. The averages later quoted in Session 6 match the data, which suggests someone computed them from the file. Who did this is not confirmed.

## Implementation and Testing

**Baseline results** (from `results_baseline.json` shown on pp. 6â€“10):

| Q | Input tokens | Output tokens | Latency (s) |
|---|---|---|---|
| 1 | 1014 | 97 | 0.94 |
| 2 | 1014 | 28 | 0.71 |
| 3 | 1014 | 24 | 0.61 |
| 4 | 1018 | 27 | 0.85 |
| 5 | 1018 | 60 | 0.86 |
| 6 | 1010 | 19 | 1.14 |
| 7 | 1023 | 79 | 1.32 |
| 8 | 1016 | 41 | 0.82 |
| 9 | 1017 | 24 | 1.02 |
| 10 | 1014 | 30 | 0.81 |
| 11 | 1016 | 70 | 0.82 |
| 12 | 1017 | 47 | 0.81 |
| 13 | 1012 | 29 | 0.72 |
| 14 | 1019 | 28 | 0.72 |
| 15 | 1016 | 31 | 0.71 |

Averages computed from this table: input **1015.87**, output **42.27**, latency **0.86 s**. The input and output averages match the cost estimate in Session 6. The latency average is not stated in the chats; it was computed from this table.

**Knowledge base:** 15 JSON files (brewing, caffeine-information, caffeine, coffee-beans, cold-brew-serving, cold-brew-strength, health-safety, instant-coffee, order-modification, orders, payment-information, promotional-offers, returns-policy, shipping-information, storage). Each entry has `id`, `topic` and `text` fields (shown for `kb-001`).

**Observations in the baseline answers (noticed here, addressed in Session 5):** the answers to Q5 and Q7 say the assistant will hand the customer over to the support team, and Q6, Q12 and Q14 offer to connect the customer to support.

**Display issue:** PowerShell `Get-Content` output shows garbled characters (for example "2Ã¢â‚¬â€œ6Ã‚Â°C" for "2â€“6Â°C"). Later Python `print` output (Session 4) shows correct characters, so this is probably a console display issue. This is not confirmed.

## Technical Decisions

- Use the free Gemini API route, chosen because the developer explicitly asked which option would not cost anything. The pasted cost output later states an actual free-tier API cost of $0 within limits (Session 6). No billing page is shown.
- Baseline design: send the whole knowledge base with every question (average about 1,016 input tokens per request).

## Outcome and Learnings

- The API connection works; the baseline ran on all 15 questions and produced the reference metrics.
- **Not visible in the PDFs:** the source of `baseline.py`, the prompt used for the baseline, and the conversation in which the knowledge base files and `eval/questions.txt` were written. Whether ChatGPT drafted any knowledge base text requires confirmation.
