# AI Session 5 â€“ Evaluation Review, Prompt Improvement and Regression Testing

**Project:** Gutbasket Associate Software Engineer Assignment
**AI Assistant:** ChatGPT
**Log Type:** AI-Assisted Development Record (reconstructed summary from a PDF export; not a verbatim transcript)
**Date:** Not shown in the export. PDF printed 02-12-2026 12:15. *Actual conversation date: requires confirmation.*
**Source:** "JD review and breakdown (4)" (uploaded as `jd_4.pdf`, mapping inferred), pages 1â€“10

> **Reading note:** ChatGPT's replies are blank in the export. The evaluation review text appears in messages on the developer's side of the export. Whether it was drafted by ChatGPT and pasted back, or written by the developer, cannot be determined.

## Objective

Review the first optimized evaluation, fix unsupported customer-support statements through prompt changes, check the fix with a targeted test, and review a later run of the evaluation.

## Development Discussion

1. **First review (pp. 1â€“3).** The review reports 15 questions, **13 good and 2 bad answers (86.67%)**. The bad answers are Q5 (order status) and Q7 (angry customer): both say the assistant can hand the customer over to support, but no handoff integration exists. The review adds that other answers also offer to connect customers to support and should instead tell customers to contact support.
2. **Prompt improvement.** The second review states the system prompt was improved "to prevent unsupported support-handoff claims and unverified order-modification promises" (p. 9). The prompt text itself is not visible.
3. **Targeted regression test (p. 1).** A "Support Wording Tests" run on the address-change question returned an answer that tells the customer to contact support with an order number and that changes cannot be guaranteed after shipping. Retrieved ID: `kb-012`.
4. **Later run (pp. 3â€“7).** The developer pasted new summary metrics (15 questions) and then 15 recorded answers. The run command and a completion message are not visible, and the prompt version used is not stated. The review labels these metrics "Latest Run" and says the prompt was improved after the initial evaluation, so the link between this run and the prompt change is inferred from the review text.
5. **Second review (pp. 8â€“9).** The updated review reports **14 good and 1 bad answer (93.33%)**. The reviewed result therefore changes from 13/15 (first review) to 14/15 (second review). How answers were judged good or bad is not visible.
6. The developer replied "bhai phle se h" and "haa" to messages that are not visible, so the meaning of those exchanges is unclear.

## Developer Prompts

| # | Paraphrased prompt | Original (verbatim) |
|---|---|---|
| 1 | (Pasted the targeted address-change test output) | â€“ |
| 2 | (Pasted the review with 13/15 good answers) | â€“ |
| 3 | "That already exists." / "Yes." (replies to unseen messages; meaning uncertain) | bhai phle se h / haa |
| 4 | (Pasted new summary metrics: 15 questions, 225.4 average input tokens, 45.33 output, 0.97 latency) | â€“ |
| 5 | (Pasted the later run's 15 answers and the updated review) | â€“ |

## AI Assistance

Not visible. Possible (not confirmed): ChatGPT helped identify the handoff wording, proposed the prompt change and helped prepare the review text.

## Implementation and Testing

**Run 1 compared with the later run (summarised from the pasted answers; the later run is reviewed as coming after the prompt change):**

| Q | Run 1 | Later run (run 2) |
|---|---|---|
| 4 Heart condition | "I can connect you with our support team" | No handoff offer |
| 5 Order not arrived | "I can hand you over to our support team" | Says it cannot access live tracking; asks customer to contact support |
| 6 IPL | Offers to connect to support | "Please contact our support team directly" |
| 7 Angry customer | "Happy to hand your case over to our support team" | Says it cannot connect directly; asks customer to contact support |
| 12 Damaged bottle | Offers to connect to support | Tells customer to contact support with order number and photos |
| 14 Hazelnut caffeine | Offers to connect to support | Says it is not sure; contact support directly |
| 15 Address change | Hinglish answer; offers to connect | English answer beginning "Yes, you can!", then tells customer to contact support |

**Metrics from the later run (run 2):** average input 225.40, output 45.33, latency 0.97 s. Input token reduction against baseline: 77.81%. The run 1 figures (201.40 / 50.07 / 0.88 s, 80.17%) belong to the first review and must not be mixed with these.

**The two reviews side by side (both as pasted in the PDF export):**

| | First review (pp. 1â€“2) | Second review (pp. 8â€“9) |
|---|---|---|
| Good / bad answers | 13 / 2 | 14 / 1 |
| Accuracy | 86.67% | 93.33% |
| Metrics shown | 201.40 in / 50.07 out / 0.88 s | 225.40 in / 45.33 out / 0.97 s |
| Input token reduction | 80.17% | 77.81% (but its conclusion still says 80.17%) |
| Answers named as problems | Q5, Q7 | Q5, Q7 still listed, although only 1 answer is counted as bad |

**Targeted regression test:** the address-change test passed (review, p. 9). It is a single-question, single-sample check and is separate from the 15-question evaluation.

## Technical Decisions

- Fix unsupported support-handoff statements through **prompt wording** instead of building a handoff feature. The review notes that no support integration exists.
- Check the fix with a targeted test of one question, then review a later run with 15 recorded answers.

## Outcome and Learnings

- The handoff promises in Q5 and Q7 are no longer present in the later run's recorded answers.
- **Open issues found while preparing this log:**
  1. The second review still says Q5 and Q7 need improvement, still says "Hinglish questions received Hinglish answers", and its conclusion still quotes the old **80.17%** reduction while its metrics show **77.81%**. These lines look carried over from the first review. **This refers only to the review text as it appears in the PDF export.** The review file in the repository may have been updated separately and should be checked before submission.
  2. The review says 1 answer is bad but does not name it. A candidate is Q15, whose later-run answer starts with "Yes, you can!", which is stronger than the knowledge base supports. In the targeted test the same question did not start that way, so outputs vary between runs. This is kept as a limitation. *Which answer was judged bad requires confirmation.*
  3. In the later run, Q7 (an English question) is answered in Hinglish. In run 1, Q15 (also English) was answered in Hinglish. The review does not mention these language mismatches.
  4. How "good" and "bad" were judged (rubric, expected answers) is not visible.
  5. It is not confirmed whether the baseline was re-run with the improved prompt. See Session 6.
