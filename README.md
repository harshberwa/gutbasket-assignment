# Gutbasket Associate Software Engineer Assignment

This repository contains my implementation of the Gutbasket Associate Software Engineer assignment.

## Project Overview

The assignment includes two parts:

- **Part A – Product Page:** A responsive, JSON-driven product page for Daily Brew Classic Cold Brew, with a second Hazelnut product and a date-based promotional banner.
- **Part B – Brew Buddy:** A coffee customer-support assistant built with Python and the Google Gemini API, using a JSON knowledge base and optimized retrieval.

## Part A – Daily Brew Product Page

A responsive React product page built around reusable components and JSON product data.

### Features

- JSON-driven product content for Classic and Hazelnut Cold Brew.
- Reusable product page component.
- Product switching without duplicating the page layout.
- Promotional banner controlled by a separate JSON configuration.
- Automatic banner visibility based on configured start and end dates.
- Product pricing, MRP, savings and discount calculation.
- Product benefits, ingredients and serving instructions.
- Four FAQs per product.
- Ratings and sample review cards.
- Responsive layout designed for mobile and desktop.
- Custom page title, description and favicon.

### Technology Stack

- React
- Vite
- JavaScript
- CSS
- JSON

### Running Part A

Open PowerShell in the repository root:

```powershell
cd part-a-product-page
npm install
npm run dev
```

Open the local URL printed by Vite.

To create a production build:

```powershell
npm run build
```

To run ESLint:

```powershell
npm run lint
```

**Sample data note:** Product descriptions, ratings and review content are illustrative assignment data. They are not verified product claims or actual customer testimonials.

## Part B – Brew Buddy

Brew Buddy answers customer questions using a predefined JSON knowledge base and the Google Gemini API.

### Features

- JSON-based knowledge base containing 15 entries.
- Baseline implementation that sends the complete knowledge base to Gemini.
- Optimized implementation using keyword-based intent retrieval.
- English and Hinglish question handling.
- Instructions for handling medical and unsupported questions safely.
- Input/output token usage and response latency measurement.
- Evaluation using 15 customer questions.
- Estimated token-based cost comparison.

### Evaluation Results

| Metric                             | Baseline | Optimized |
| ---------------------------------- | -------: | --------: |
| Average input tokens               | 1,015.87 |    431.73 |
| Average output tokens              |    42.27 |     30.07 |
| Estimated cost per 1,000 questions |   ₹34.89 |    ₹17.40 |
| Average latency                    | 0.86 sec |  0.84 sec |
| Good answers                       |    13/15 |     15/15 |

The optimized retrieval approach reduced estimated cost by **50.13%** while improving manually reviewed answer quality from **13/15 (86.67%)** to **15/15 (100%)**.

- **Input token reduction:** 57.50%.
- **Estimated cost reduction:** 50.13% per 1,000 questions.
- **Answer quality:** 15/15 answers met the documented expectations in the final manual review.

**Evaluation note:** The final 15-question optimized evaluation was run after the latest prompt updates. A separate targeted support-wording test was also run for an angry delivery complaint. Answers were manually reviewed against `eval/expected.md`; the quality score is not an automated evaluator score.

The cost figures are estimates based on the pricing assumptions documented in `eval/cost_comparison.md`. They use assumed rates of $0.30 per million input tokens and $2.50 per million output tokens, with an illustrative exchange rate of ₹85 per USD. Actual API spend during free-tier testing was $0.

### Technology Stack

- Python
- Google Gemini API
- JSON
- python-dotenv

### Running Part B

Open a separate PowerShell terminal in the repository root:

```powershell
cd part-b-brew-buddy

python -m venv .venv
.venv\Scripts\Activate.ps1

pip install -r requirements.txt

Copy-Item .env.example .env
```

Add your Gemini API key to the `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Run the baseline implementation:

```powershell
python baseline.py
```

Run the optimized implementation:

```powershell
python optimized.py
```

Run the targeted support regression tests:

```powershell
python optimized.py --support-tests
```

Compare the saved evaluation results:

```powershell
python compare_results.py
```

Do not commit your actual `.env` file or API key.

## Project Structure

```text
gutbasket-assignment/
├── ai-logs/
│   ├── INDEX.md
│   ├── 01-assignment-intake-and-setup.md
│   ├── 02-gemini-setup-and-baseline.md
│   ├── 03-retrieval-development.md
│   ├── 04-optimized-implementation-and-first-evaluation.md
│   ├── 05-evaluation-review-prompt-fix-and-regression.md
│   ├── 06-performance-and-cost-analysis.md
│   ├── 07-ai-review-and-technical-decisions.md
│   └── 08-final-review-and-open-items.md
├── part-a-product-page/
│   ├── public/
│   │   └── favicon.svg
│   ├── src/
│   │   ├── components/
│   │   │   ├── OfferBanner.jsx
│   │   │   └── ProductPage.jsx
│   │   ├── data/
│   │   │   ├── classic.json
│   │   │   ├── hazelnut.json
│   │   │   └── offer.json
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   ├── vite.config.js
│   ├── eslint.config.js
│   └── README.md
├── part-b-brew-buddy/
│   ├── eval/
│   │   ├── baseline_review.md
│   │   ├── cost_comparison.md
│   │   ├── expected.md
│   │   ├── optimized_review.md
│   │   └── questions.txt
│   ├── kb/
│   │   └── [15 knowledge-base JSON files]
│   ├── baseline.py
│   ├── optimized.py
│   ├── compare_results.py
│   ├── review_results.py
│   ├── test_gemini.py
│   ├── results_baseline.json
│   ├── results_optimized.json
│   ├── requirements.txt
│   └── .env.example
├── AGENTS.md
├── AI_NOTES.md
├── .gitignore
└── README.md
```

## AI Usage

AI tools were used for implementation guidance, debugging, evaluation review and documentation.

The `ai-logs/` directory contains eight session logs reconstructed from the available conversation PDF exports. Since ChatGPT's replies were blank in those exports, inferred assistance is explicitly identified and is not presented as a verbatim transcript.

`AI_NOTES.md` documents observed model-output issues, debugging incidents, technical decisions and verification limitations.

## Limitations and Future Improvements

- Brew Buddy uses keyword-based retrieval, which may miss relevant knowledge-base entries or misunderstand less common phrasings.
- Multilingual intent matching and response consistency can be improved.
- Payment knowledge-base retrieval coverage needs improvement.
- Response latency can be optimized further.

## Safe Release Plan – Part A

1. **Preview:** Deploy the product page to a preview environment before production.
2. **Validation:** Check both products, offer start/end date behavior, pricing, FAQs and reviews.
3. **Responsive testing:** Verify the layout at mobile widths, including 375px, and at desktop sizes.
4. **Production release:** Deploy only after the preview checks pass.
5. **Rollback:** Keep the previous production build available so the deployment can be reverted if a release introduces a critical issue.

## Next Week Plan

- Expand Brew Buddy's evaluation dataset with more varied customer questions.
- Improve retrieval coverage and multilingual intent handling.
- Add regression tests for unsupported and ambiguous questions.
- Reassess response quality and latency after retrieval improvements.
