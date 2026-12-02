# AI Session 8 â€“ Final Review, AI Log Setup and Open Items

**Project:** Gutbasket Associate Software Engineer Assignment
**AI Assistant:** ChatGPT
**Log Type:** AI-Assisted Development Record (reconstructed summary from a PDF export) plus a final cross-check
**Date:** Not shown in the export. PDF printed 02-12-2026 12:15. *Actual conversation date: requires confirmation.*
**Source:** "JD review and breakdown (4)" (uploaded as `jd_4.pdf`, mapping inferred), page 12

## Objective

Record the discussion about creating the `ai-logs` folder, and list what is incomplete or unverified.

## Development Discussion

The last page of conversation (4) shows the developer running `Get-ChildItem .\ai-logs -Force` in the project folder. The command printed nothing, so the folder exists and is empty. The developer then asked where to create something, and said the suggestion did not seem right for the assignment and asked what to do if something different was needed. The AI messages are not visible, so the suggestion being questioned is unknown.

## Developer Prompts

| # | Paraphrased prompt | Original (verbatim) |
|---|---|---|
| 1 | (Pasted the `Get-ChildItem .\ai-logs -Force` result) | â€“ |
| 2 | "Where should I create this?" | bhai ye kaha banau |
| 3 | "This doesn't look right for the assignment. If I need to do something different, what should I do?" (meaning partly uncertain) | bhai ye toh shi nhi h assignment ke hisab se toh isse hatkar kuch karna ho toh |

## AI Assistance

Not visible.

## Implementation and Testing

### Cross-check of key claims against the source PDFs

| Claim | Source | Result |
|---|---|---|
| 15 knowledge base files | (1) p. 11â€“12; (2) p. 1 | Confirmed |
| 15 evaluation questions | (1) p. 1; (3) pp. 6â€“10 | Confirmed |
| Baseline avg input 1015.87 / output 42.27 | (1) pp. 6â€“10; (4) p. 11 | Recalculated, matches |
| Run 1: 201.40 / 50.07 / 0.88 s, 80.17% reduction | (3) pp. 6â€“10; (4) p. 1â€“2 | Recalculated, matches |
| Run 2: 225.40 / 45.33 / 0.97 s, 77.81% reduction | (4) pp. 3, 9 | Reduction recalculated, matches |
| Accuracy 13/15 = 86.67%; 14/15 = 93.33% | (4) pp. 1, 8 | Arithmetic correct; judging method not visible |
| Cost per 1,000: $0.410427 vs $0.180953, 55.91% | (4) p. 11 | Recalculated, consistent |
| Part A work completed | None of the PDFs | **Not evidenced** |

### Incomplete or unverified work

1. **ChatGPT's replies are missing from every export.** All "AI Assistance" statements are inferred. Re-exporting the chats with the replies visible would allow accurate summaries.
2. **Conversation dates are not shown.** Only the PDF print time (02-12-2026) and knowledge base file times (01-12-2026) appear.
3. **Part A (product page) is not evidenced** in the supplied conversations. No planning, JSON structure, components or code appear. Do not describe it as planned or built in the repository unless supported by other records.
4. **Conversation "(5)" is not supplied.** The five share links are titled (1) to (5), and PDFs were supplied for "JD review and breakdown" (no number) and (1) to (4). There is no PDF titled (5), and the unnumbered conversation has no link. If (5) contains later work (such as Part A), it is missing from these logs.
5. **The assignment brief is not in the PDFs**, so required deliverables are unverified, including whether the assignment has parts other than A and B.
6. **Source code not visible:** `baseline.py`, `test_gemini.py`, the system prompt before and after the change, and the knowledge base text authoring.
7. **Evaluation method:** how answers were scored good or bad is not visible, and the one bad answer in the second review is not named.
8. **Stale text in the second evaluation review as exported in PDF (4), pp. 8â€“9** (80.17% in the conclusion, Q5 and Q7 still listed, Hinglish statement). This refers to the exported review only. The review file in the repository may have been updated separately, so check it before submission.
9. **Language mismatches** (Q15 in run 1 and Q7 in the later run answered in Hinglish for English questions). Not discussed in the visible chats.
10. **Possible inconsistent outputs:** the address-change answer differs between the single-question targeted test and the later run's 15 recorded answers.
11. **Baseline comparability:** the baseline may have used the original prompt (see Session 6). Not confirmed.
12. **Latency** comes from a single run per version.
13. **Pricing** source, date and model require confirmation.
14. **Retrieval coverage:** `kb-015` is unreachable by the retrieval code shown, and the evaluation set has no payment question.
15. **Attachment not visible:** "Pasted text.txt" in conversation (3).
16. **Privacy:** the PDFs contain local folder paths with a username and the assignment submission email address. They are left out of these logs.

### Open questions (not resolved; not guessed)

| Question | Why it is open |
|---|---|
| Was the baseline re-run with the improved prompt? | Baseline numbers equal the first run, but the baseline code and prompt are not visible, so prompt comparability is not established |
| Do ChatGPT's replies exist anywhere? | They are blank in all five PDFs, so every statement about AI assistance is inferred |
| What does the assignment brief require? | It is not in the PDFs |
| Should `kb-015` (payment deduction) be reachable? | The retrieval code shown has no intent that maps to it, and no evaluation question covers payments. This was not discussed in the visible chats. |
| Was the later run (run 2) produced with the improved prompt? | The review text implies it, but the run command, completion message and prompt version are not visible |
| What is the source and date of the per-token prices used for the cost estimate? | Rates are only implied by the printed figures |
| Who authored each retrieval change, command and code fix? | ChatGPT's replies are blank |
| Do the uploaded file names (`jd_0` to `jd_4`) match the conversation titles as assumed? | Mapping is inferred from upload order |
| What is conversation "(5)", and what happened to the unnumbered conversation's link? | Links (1) to (5) were titled, but no PDF titled (5) was supplied |
| Which answer was the single bad answer in the second review? | The review does not name it |
| Does Part A work exist? | Not evidenced in the supplied PDFs. No development history is recorded here. |

## Technical Decisions

None new in this session.

## Outcome and Learnings

- The log set reflects what the PDFs support and lists gaps instead of filling them.
- Resolve items 1, 3, 4, 8 and 11 first; they have the largest effect on how accurate the final documentation is.
