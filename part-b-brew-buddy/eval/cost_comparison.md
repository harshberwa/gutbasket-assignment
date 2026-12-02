# Brew Buddy - Cost Comparison

## Model

- Model: `gemini-3.5-flash-lite`
- Pricing basis: Standard paid-tier text token pricing
- Input price: $0.30 per 1 million tokens
- Output price: $2.50 per 1 million tokens
- Actual API usage: Gemini free tier
- Billing enabled: No

## Estimated Cost Per 1,000 Questions

| Metric                              |  Baseline | Optimized |
| ----------------------------------- | --------: | --------: |
| Average input tokens/question       |  1,015.87 |    431.73 |
| Average output tokens/question      |     42.27 |     30.07 |
| Input cost                          | $0.304760 | $0.129519 |
| Output cost                         | $0.105667 | $0.075175 |
| Total estimated cost (USD)          | $0.410427 | $0.204694 |
| Total estimated cost (INR, approx.) |    ₹34.89 |    ₹17.40 |

## Cost Reduction

- Baseline estimated cost: $0.410427 (approximately ₹34.89)
- Optimized estimated cost: $0.204694 (approximately ₹17.40)
- **Estimated saving: 50.13%**
- **Input token reduction: 57.50%**

## Calculation Formula

Input cost:

Average input tokens × 1,000 × input price / 1,000,000

Output cost:

Average output tokens × 1,000 × output price / 1,000,000

Total estimated cost = Input cost + Output cost.

Cost reduction:

((Baseline cost - Optimized cost) / Baseline cost) × 100

Input token reduction:

((Baseline input tokens - Optimized input tokens) / Baseline input tokens) × 100

INR conversion uses an illustrative exchange rate of ₹85 per USD. Actual exchange rates may vary.

## Important Note

These are estimated costs using assumed standard paid-tier token prices, not actual charges.

The project used Gemini's free tier. Actual API spending remained ₹0 while usage stayed within free-tier limits. No billing was enabled.

## Conclusion

The keyword-based retrieval optimization reduced estimated API cost by approximately **50.13% per 1,000 questions**.

It reduced both average input and output token usage compared with the baseline, resulting in lower estimated overall cost. The final optimized evaluation also improved manually reviewed answer quality from 13/15 to 15/15.
