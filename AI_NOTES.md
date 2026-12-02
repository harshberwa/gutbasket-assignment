# AI Usage Notes – Gutbasket Assignment

## 1. Observed AI Mistakes and Suboptimal Outputs

The following cases were identified while reviewing the Gemini-powered Brew Buddy responses and the development process. They are distinguished by what the available evidence actually establishes.

### Case 1: Unsupported Support Handoff Claims

**What happened:**

Some Brew Buddy responses suggested that the assistant could connect or hand customers over to the support team.

**Why it was a problem:**

The application does not have an actual support integration. Such wording could mislead customers into believing that a support handoff had occurred.

**How I caught it:**

I manually reviewed the baseline and optimized responses and identified unsupported support-handoff claims.

**How I addressed it:**

The system prompt was updated to instruct the assistant to direct customers to contact the support team themselves instead of claiming an automated handoff.

In the final 15-question evaluation, the reviewed support-related answers directed customers to contact the support team themselves and did not make the same unsupported handoff promises.

### Case 2: English Questions Receiving Hinglish Responses

**What happened:**

Some English questions received Hinglish responses. For example, Q15 in the first optimized run and Q7 in a later recorded run. The final evaluation also showed a Hinglish response to the English Q14 question.

**Why it was a problem:**

The response language was inconsistent with the customer's question and could make the experience less predictable.

**How I identified it:**

I reviewed the saved evaluation outputs and noticed the language mismatch.

**How I addressed it:**

This issue was recorded as a limitation. The available evidence does not establish that a specific language-handling correction was implemented and fully tested.

### Case 3: Inconsistent Address-Change Answers

**What happened:**

An earlier targeted address-change test and a later recorded evaluation produced different answers. The later answer began with "Yes, you can!", although the knowledge base only says to contact support and that changes cannot be guaranteed after shipping.

**Why it was a problem:**

The answer could create an unsupported expectation that an order address change would be possible.

**How I identified it:**

I compared the targeted test response and the later evaluation response against knowledge base entry `kb-012`.

**How I addressed it:**

An explicit prompt rule was added to prevent the assistant from confirming that an address change is possible without evidence.

The targeted regression test passed after this correction. The final 15-question evaluation was also rerun, and Q15 correctly instructed customers to contact the support team and explained that changes cannot be guaranteed after shipping.

The earlier inconsistent output is retained here as an observed issue, while the latest test results provide evidence that the correction worked in the final evaluation.

## 2. AI-Assisted Implementation and Debugging Observations

During retrieval development, some versions returned irrelevant entries or missed relevant knowledge base entries. The retrieval logic was refined through multiple stages of testing.

Other debugging incidents included a PowerShell command failure and a Python indentation error.

These issues were investigated during development, but the exported conversation PDFs do not show ChatGPT's replies. Therefore, the authorship of the specific faulty commands, code changes and proposed fixes cannot be confirmed.

I have not labelled these incidents as confirmed ChatGPT mistakes.

## 3. Technical Decision: Choosing Simpler Rule-Based Retrieval

I used a deterministic keyword-based intent retrieval approach, mapping recognized intents to specific knowledge base IDs.

The final approach was simpler to inspect and debug than the earlier retrieval versions and reduced the amount of knowledge base content sent to Gemini.

**Reasons for this approach:**

1. It avoided introducing additional paid services or infrastructure.
2. The intent-to-entry mapping was straightforward to understand and inspect.
3. It made the retrieved knowledge base entries easier to verify.
4. It reduced the input tokens sent to the model.

**Trade-off:**

Keyword matching is less flexible than semantic retrieval. It can miss relevant entries when customers use unexpected wording or language variations.

**Evidence limitation:**

The exported PDFs show the retrieval versions and their test outputs, but ChatGPT's replies are blank. Therefore, they do not establish that I explicitly rejected a particular AI suggestion or who proposed each retrieval change. I am documenting this as a technical approach used in the project, not as a confirmed decision against an AI recommendation.

## 4. Independent Decision: Selecting an AI Agent

Before starting the implementation, I compared the three available AI agents by reviewing their usage and cost.

I considered both factors before selecting one agent for the assignment rather than choosing one without evaluating the alternatives.

**Why I made this decision:**

1. I wanted to understand the cost implications before using an AI agent.
2. I compared the usage of all three options.
3. I selected one based on that comparison instead of blindly following a default choice.

This was my own tool-selection decision. It was not a rejection of a specific code or implementation suggestion from AI.

## 5. How I Verified AI-Assisted Work

- Manually reviewed the baseline and optimized responses to identify incorrect, incomplete, or unsupported answers.
- Compared generated responses with the expected answers in `eval/expected.md`.
- Inspected the retrieved knowledge base IDs to check whether the relevant information was being selected.
- Validated the knowledge base JSON files to ensure they contained valid, structured data.
- Compared token usage and latency using the saved baseline and final optimized evaluation results.
- Ran targeted regression tests for address-change handling and support-related wording.
- Reran the complete 15-question optimized evaluation after the latest prompt updates.
- Reviewed responses for unsupported claims, especially claims that Brew Buddy could perform actions such as directly transferring customers to the support team.

These checks involved manual review and targeted testing. The reported evaluation score is based on manual assessment, not an automated accuracy benchmark.

## 6. Overall Reflection

AI-assisted development helped with implementation, debugging and improving the Brew Buddy workflow. However, generated responses and code needed manual review and testing.

The most important lesson was to verify model answers against the available knowledge base instead of accepting confident-sounding responses automatically.

The available conversation exports do not contain ChatGPT's replies, so some details about AI-generated code and suggestions remain unverified. This document distinguishes observed application issues from inferred AI assistance rather than making unsupported claims about authorship.
