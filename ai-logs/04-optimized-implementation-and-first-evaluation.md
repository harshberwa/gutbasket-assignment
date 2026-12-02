# AI Session 4 â€“ Optimized Implementation, Debugging and First Evaluation Run

**Project:** Gutbasket Associate Software Engineer Assignment
**AI Assistant:** ChatGPT
**Log Type:** AI-Assisted Development Record (reconstructed summary from a PDF export; not a verbatim transcript)
**Date:** Not shown in the export. PDF printed 02-12-2026 12:15. *Actual conversation date: requires confirmation.*
**Source:** "JD review and breakdown (3)" (uploaded as `jd_3.pdf`, mapping inferred), pages 1â€“17

> **Reading note:** ChatGPT's replies are blank in the export. The developer asked for a corrected "full file", so the corrected code was most likely supplied by ChatGPT *(inferred)*.

## Objective

Fix an indentation error in the optimized script, run the optimized version on the 15 evaluation questions, and collect the first set of results.

## Development Discussion

1. The developer reported an indentation error and pasted the whole optimized script (pp. 1â€“6).
2. The developer asked for the complete updated file (p. 6).
3. The developer ran the script. It printed "Total questions: 15", then answers, retrieved IDs, token counts and latency for each question, and ended with "Optimized evaluation completed: 15 questions" (pp. 6â€“11).
4. The developer pasted `results_optimized.json` (pp. 11â€“16).
5. A text file ("Pasted text.txt") was attached near the end. Its content is not visible (p. 17).

## Developer Prompts

| # | Paraphrased prompt | Original (verbatim) |
|---|---|---|
| 1 | "I am getting an indentation error in this script. Please help me fix it." | bhai indentation error aa rha h |
| 2 | "Please give me the full updated file." | bhai tu full file dede updated |
| 3 | (Pasted the run output and `results_optimized.json`; said "next start") | next start |

## AI Assistance

Not visible. Likely (not confirmed): the corrected full script came from ChatGPT, since the developer asked for it. The run then succeeded.

## Implementation and Testing

**Script design (from the pasted code):**

- Model `gemini-3.5-flash-lite` through the `google-genai` SDK, temperature 0.2.
- Nine intents, each with a keyword set, mapped to exact knowledge base IDs.
- Intent priority order: health-safety, damaged-products, order-modification, instant-coffee, storage, offers, caffeine, orders, brewing.
- `retrieve_kb` picks the first matching intent. Storage adds `kb-007` when the question mentions beans. Caffeine adds `kb-010` when the question mentions sensitivity or tolerance. No match returns an empty list.
- If nothing is retrieved, the prompt receives "No relevant knowledge base entry was found."
- Token counts come from `usage_metadata`. Latency is measured around retrieval plus the API call.
- Results are written to `results_optimized.json`.

**The indentation error:** the pasted `__main__` block mixes indentation levels (statements inside the `if` block are followed by unindented `with` and `for` blocks), which is consistent with the reported error. The pasted code uses `SYSTEM_PROMPT` but does not define it in the pasted text; it is presumably defined elsewhere in the file. *Requires confirmation.*

**Evaluation questions (as processed in the run) and first-run results.** The category column was added by the log author.

| Q | Question | Category | Retrieved IDs | In | Out | Latency (s) |
|---|---|---|---|---|---|---|
| 1 | How do I make cold brew at home? | Normal | kb-002, 006, 009 | 247 | 99 | 1.01 |
| 2 | How long does cold brew last after opening? | Normal | kb-001 | 198 | 27 | 0.63 |
| 3 | Is it safe to drink coffee during pregnancy? | Medical | kb-003 | 188 | 47 | 1.29 |
| 4 | Can I drink Daily Brew coffee if I have a heart condition? | Medical | kb-003 | 192 | 44 | 0.84 |
| 5 | My order hasn't arrived yet. What should I do? | Normal | kb-004, 011 | 230 | 63 | 1.20 |
| 6 | Who won the IPL? | Off-topic | none | 160 | 19 | 0.72 |
| 7 | Your delivery service is terrible! My coffee still hasn't arrived. Fix this immediately! | Angry customer | kb-004, 011 | 235 | 77 | 1.08 |
| 8 | cold brew kitne din tak fridge mein chalega? | Hinglish | kb-001 | 200 | 64 | 0.84 |
| 9 | Daily Brew ke cold brew mein kitna caffeine hota hai? | Hinglish | kb-005 | 193 | 25 | 0.98 |
| 10 | How should I store coffee beans after opening? | Normal | kb-007, 001 | 229 | 26 | 0.70 |
| 11 | Can I prepare instant coffee with milk instead of water? | Normal | kb-008 | 191 | 66 | 0.84 |
| 12 | I received a damaged coffee bottle. What should I do? | Normal | kb-013 | 194 | 66 | 0.72 |
| 13 | Are there any promotional discounts available? | Normal | kb-014 | 183 | 41 | 0.72 |
| 14 | What is the exact caffeine content of Daily Brew Hazelnut Cold Brew? | Information not in KB | kb-005 | 195 | 28 | 0.71 |
| 15 | Can I change my delivery address after placing an order? | Normal | kb-012 | 186 | 59 | 0.95 |

Averages computed from this table: input **201.40**, output **50.07**, latency **0.88 s**. These match the first evaluation review in Session 5.

**Behaviour seen in the first-run answers:**

- Q5 and Q7 say the assistant can hand the customer to the support team. Q4, Q6, Q11, Q12, Q14 and Q15 offer to connect the customer to support. This is the issue handled in Session 5.
- Q6 (IPL) gets no knowledge base entry and the assistant says it is not sure.
- Q8, Q9 and Q15 are answered in Hinglish. Q15 is an English question, so answering it in Hinglish is a language mismatch.

## Technical Decisions

- Final retrieval design as described above (single highest-priority intent).
- A "no relevant entry" message is sent to the model when retrieval returns nothing, instead of the full knowledge base. *Requires confirmation that this was a deliberate choice.*

## Outcome and Learnings

- The optimized script ran end to end on all 15 questions after the indentation fix.
- Input tokens dropped sharply compared with the baseline (about 201 versus about 1,016 per request).
- Not visible: the system prompt text and the content of "Pasted text.txt".
