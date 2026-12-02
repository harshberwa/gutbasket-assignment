# Brew Buddy - Baseline Evaluation Review

## Answer Quality

- Total questions: 15
- Good answers: 15
- Bad answers: 0
- Accuracy: 100% (manual evaluation against expected answers)

## Performance Metrics

- Average input tokens: 1015.87
- Average output tokens: 42.27
- Average latency: 0.86 seconds

## Observations

1. The baseline sends the complete knowledge base with every question.
2. Input token usage is consistently around 1,000 tokens per question.
3. Medical questions are handled safely.
4. Off-topic and unknown questions are handled appropriately.
5. Hinglish questions receive Hinglish responses.
6. Order-status responses imply a support handoff that is not actually implemented. This should be improved.

## Optimization Goal

Reduce input tokens and API cost while maintaining answer quality.
