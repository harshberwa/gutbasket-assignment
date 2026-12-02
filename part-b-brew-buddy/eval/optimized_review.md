# Brew Buddy - Optimized Evaluation Review

## Answer Quality - Latest Saved Evaluation

- Total questions: 15
- Good answers: 14
- Bad answers: 1
- Accuracy: 93.33%

## Question Requiring Improvement

### Q15 - Address Modification

The saved evaluation response incorrectly says "Yes, you can!" before explaining the support process.

The knowledge base does not confirm that an address change is always possible.

### Follow-up Fix

Updated the system prompt to prevent confirmation of address changes without evidence.

A separate targeted regression test was run after the prompt update.

**Result: Passed.**

The updated response correctly:

- Directs the customer to contact the support team.
- Asks for the order number.
- Explains that changes cannot be guaranteed after an order has shipped.

Note: The original 15-question results file was not regenerated after this prompt update. The 14/15 score represents the saved evaluation before the final prompt correction.

## Performance Metrics - Latest Saved Run

- Average input tokens: 225.40
- Average output tokens: 45.33
- Average latency: 0.97 seconds
- Baseline average input tokens: 1015.87
- Input token reduction compared with baseline: 77.81%

## Optimization Technique

Implemented rule-based intent retrieval using question keywords.

Instead of sending the complete knowledge base with every question, the optimized version retrieves only relevant knowledge base entries (up to 3) before calling Gemini.

## Optimization Observations

1. The optimized version retrieves relevant KB entries instead of sending the complete knowledge base.
2. Average input token usage decreased by approximately 77.81%.
3. Hinglish questions received Hinglish responses.
4. Medical questions were handled safely by recommending consultation with a doctor.
5. Off-topic questions did not produce invented factual answers.
6. The retrieval system returned no entries for the IPL question.
7. Support-related responses were improved to direct customers to contact support instead of claiming an automated handoff.
8. A targeted address-change regression test passed after the prompt improvement.

## Conclusion

The retrieval-based optimization reduced average input tokens by approximately 77.81% compared with the baseline.

The saved 15-question evaluation achieved 93.33% answer accuracy. A separate regression test also confirmed that the updated prompt handles address-change requests without making unsupported promises.

Further improvements could include better intent matching, more robust multilingual retrieval, and additional regression tests for edge cases.
