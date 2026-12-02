# AI Session 3 â€“ Keyword Retrieval Development and Testing

**Project:** Gutbasket Associate Software Engineer Assignment
**AI Assistant:** ChatGPT
**Log Type:** AI-Assisted Development Record (reconstructed summary from a PDF export; not a verbatim transcript)
**Date:** Not shown in the export. PDF printed 02-12-2026 12:14. *Actual conversation date: requires confirmation.*
**Source:** "JD review and breakdown (2)" (uploaded as `jd_2.pdf`, mapping inferred), pages 1â€“17

> **Reading note:** ChatGPT's replies are blank in the export. The developer repeatedly asked for "the full updated file" and pasted test output after each change, so the retrieval code was most likely supplied by ChatGPT *(inferred)*. Who proposed each individual version is not visible.

## Objective

Build and test the retrieval function for the optimized version so that only relevant knowledge base entries are sent to Gemini.

## Development Discussion

1. The developer ran a check on the knowledge base: **15 files, all with the required fields** (p. 1). The topics were brewing, caffeine, products, health-safety, orders, offers and storage.
2. The developer told ChatGPT that the optimized file was empty (p. 1).
3. The developer ran a test script that prints the retrieved topics and entry counts for the evaluation questions, and pasted the output after each change to the retrieval logic (pp. 1â€“17).
4. Retrieval went through six visible stages (table below). The developer also pasted a full updated file and asked for another full updated file (pp. 9â€“12).

## Developer Prompts

| # | Paraphrased prompt | Original (verbatim) |
|---|---|---|
| 1 | "The optimized file is empty." | that file is empty optimized one |
| 2 | "Please give me the complete updated file." (with the current code) | bhai tu puri updated file dede |
| 3 | (Pasted retrieval test output after each change; pasted a code fragment of the scoring logic; pasted all 15 knowledge base entries) | â€“ |

## AI Assistance

Not visible. Likely (not confirmed): ChatGPT proposed the retrieval changes and the test script. The developer pasted the knowledge base text (`id | topic | text` lines) so retrieval could be tuned against the real entries.

## Implementation and Testing

Retrieval was tested on 14 of the 15 evaluation questions. The angry-customer question is not in this test list. The table shows the questions where the results changed most.

| Question | Stage 1 (word scoring) | Stage 3 (14-question test) | Stage 4 | Stage 5 (union of intents) | Stage 6 (priority-based) |
|---|---|---|---|---|---|
| Cold brew shelf life (English) | brewing, caffeine, brewing | storage, brewing, brewing | brewing Ã—3 | kb-001, kb-007, kb-002 | **kb-001** |
| Pregnancy | brewing, caffeine, products | health-safety, offers | health-safety | kb-003 | **kb-003** |
| Heart condition | â€“ | brewing, health-safety, brewing | brewing Ã—3 | kb-003, kb-002, kb-006 | **kb-003** |
| Who won the IPL? | caffeine, brewing, products | none | none | none | **none** |
| Instant coffee with milk | â€“ | brewing, products, brewing | brewing Ã—3 | kb-008, kb-002, kb-006 | **kb-008** |
| Damaged bottle | â€“ | caffeine, orders, orders | orders | kb-013 | **kb-013** |
| Hazelnut caffeine | caffeine, brewing, brewing | caffeine, brewing, brewing | brewing, caffeine, caffeine | kb-005, kb-010, kb-002 | **kb-005** |
| Address change | orders Ã—3 | orders Ã—3 | orders Ã—3 | kb-012, kb-004, kb-011 | **kb-012** |

Stage 2 (a two-question check) already showed the IPL question returning no entries and the beans question returning `storage, products`.

**Final stage results (priority-based, pp. 15â€“17):** the export is summarized as Q1 kb-002, kb-006, kb-009; Q2 kb-001; Q3 kb-003; Q4 kb-003; Q5 kb-004, kb-011; Q6 none; Q7 kb-001; Q8 kb-005; Q9 kb-007, kb-001; Q10 kb-008; Q11 kb-013; Q12 kb-014; Q13 kb-005; Q14 kb-012. **This sequence appears misaligned with the evaluation question order and conflicts with the final retrieval design/results shown in Session 4** (for example, the Session 4 table maps the angry-customer question to `kb-004`, while this summary lists `kb-001` for Q7). The supplied archive does not include the source PDF contents in a form that allows this discrepancy to be resolved here. Treat this Q1â€“Q14 mapping as unverified; do not use it as evidence that every final retrieval result matched its intended topic.

**Code observations from the pasted files:**

- The full file pasted on pp. 10â€“12 defines `STOP_WORDS` and `SYNONYMS`, but `retrieve_kb` does not use them.
- That version returns all entries for every matching intent. Any question containing "brew" also matches the brewing intent, which adds unrelated brewing entries. This explains the extra entries in stage 5.
- The final version (seen in Session 4) uses an ordered intent priority and returns only the entries for the first matching intent.

## Technical Decisions

- Move from word-overlap scoring to **keyword â†’ intent â†’ exact knowledge base IDs**, then to a **single highest-priority intent**. This is simpler to explain and test. The chat does not show who made this decision. *Decision-maker requires confirmation.*
- Add Hinglish words (`kitne`, `din`, `chalega`) to the storage intent so the Hinglish storage question retrieves the right entry.

## Outcome and Learnings

- Printing retrieved IDs for every question made retrieval problems easy to see and compare across versions.
- The IPL question correctly retrieves nothing.
- **Limitations (reviewer observations, not discussed in the chat):**
  - Only one intent is used per question, so a question that mixes two topics gets entries for one of them.
  - `kb-015` (payment deduction) is not mapped to any intent in the code shown, so keyword retrieval cannot return it. No evaluation question covers payments.
  - Some keywords (for example `hazelnut`) and Hinglish words appear tuned to the evaluation questions. How well this generalizes to new questions was not tested.
