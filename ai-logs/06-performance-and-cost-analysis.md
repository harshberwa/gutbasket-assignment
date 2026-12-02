# AI Session 6 â€“ Performance and Cost Analysis

**Project:** Gutbasket Associate Software Engineer Assignment
**AI Assistant:** ChatGPT
**Log Type:** AI-Assisted Development Record (reconstructed summary from a PDF export; not a verbatim transcript)
**Date:** Not shown in the export. PDF printed 02-12-2026 12:15. *Actual conversation date: requires confirmation.*
**Source:** "JD review and breakdown (4)" (uploaded as `jd_4.pdf`, mapping inferred), pages 1â€“3, 10â€“11; supporting data from Sessions 2 and 4

> **Reading note:** ChatGPT's replies are blank in the export. The cost output on p. 11 is pasted by the developer, so who ran the calculation is not visible.

## Objective

Compare the baseline and optimized versions on token usage, latency and estimated API cost.

## Development Discussion

1. The developer pasted summary metrics for the improved optimized run (p. 3).
2. The developer pasted the baseline JSON again with a request for an updated file; the export shows only its first record, with 1014 input tokens (p. 10).
3. The developer pasted a cost estimate per 1,000 questions for both versions (p. 11).

## Developer Prompts

| # | Paraphrased prompt | Original (verbatim) |
|---|---|---|
| 1 | "Please give me the updated file." | bhai tu updated file dede |
| 2 | (Pasted summary metrics and the cost estimate) | â€“ |

## AI Assistance

Not visible. Possible (not confirmed): ChatGPT helped produce the cost estimate and the comparison wording.

## Implementation and Testing

| Metric | Baseline | Optimized, run 1 | Optimized, run 2 (later run, reviewed as after the prompt change) |
|---|---|---|---|
| Questions | 15 | 15 | 15 |
| Average input tokens | 1015.87 | 201.40 | 225.40 |
| Average output tokens | 42.27 | 50.07 | 45.33 |
| Average latency (s) | 0.86 (computed from Session 2 data) | 0.88 | 0.97 |
| Input token reduction vs baseline | â€“ | 80.17% | 77.81% |

**Estimated cost per 1,000 questions (as printed on p. 11):**

| | Baseline | Optimized (run 2) |
|---|---|---|
| Input cost | $0.30476 | $0.06762 |
| Output cost | $0.105667 | $0.113333 |
| **Total** | **$0.410427** | **$0.180953** |

Estimated cost reduction: **55.91%**.

**Actual spend versus estimate (kept separate):**

- **Actual API spend:** the pasted output states **$0** because the free tier was used within its limits. No billing page or usage dashboard is shown, so this is the developer's pasted statement only.
- **Estimated cost per 1,000 questions:** a calculation from token counts at assumed per-token prices. It shows what the workload would cost at those prices. It is not money that was spent.

**Cross-check done while preparing this log** (recalculated from the per-question data in Sessions 2 and 4 and the printed figures):

- Baseline averages (1015.87 input, 42.27 output) and run 1 averages (201.40, 50.07, 0.88 s) match.
- 80.17% and 77.81% match `1 âˆ’ optimized/baseline` input tokens.
- The cost figures are consistent with prices of about $0.30 per million input tokens and $2.50 per million output tokens. These rates are implied by the numbers; the chats do not state where they came from, and **they have not been independently verified**. Any pricing assumptions documented in the repository are not visible in the PDFs and should be compared with these figures.
- 55.91% matches the printed totals.

## Technical Decisions

- The printed cost figures are estimates from token counts per 1,000 questions. The only actual spend stated is $0 (free tier).
- Compare against a baseline that sends the full knowledge base.

## Outcome and Learnings

- Average input tokens fell by about 78â€“80%. Estimated cost fell by about 56%. The cost saving is smaller because output tokens are priced higher and the optimized version produced slightly more of them in these runs.
- Average latency did not improve in these runs (0.88 s and 0.97 s versus 0.86 s computed for baseline). Each figure comes from a single run of 15 questions, so differences of this size may be noise.
- Average input tokens rose from 201.40 (run 1) to 225.40 (run 2) (about +12%). Run 2 is reviewed as following the prompt change. A longer system prompt is a plausible reason *(inferred; not stated in the chat)*.
- **Limitations:**
  - The baseline numbers match the first baseline run exactly. This suggests the baseline was not re-run with the improved prompt, but that is **not confirmed**. If it was not, the comparison mixes two prompts. The baseline answers in Session 2 contain the handoff wording. *Requires confirmation.*
  - The pricing source, pricing date and exact model used for pricing require confirmation.
