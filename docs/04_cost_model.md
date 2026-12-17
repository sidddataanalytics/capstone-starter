# 04 — Cost model

> **What this page is for.** An estimate of what the system costs to
> build, test and run. Language-model providers charge per **token**
> (roughly three-quarters of an English word), counted separately for
> input (your prompt plus retrieved text) and output (the reply).
> AS400 analogy: like CPU-second chargeback, but billed per call by an
> outside supplier.
>
> Formula: **calls x tokens per call x price per token = cost**.

## 1. Example (FICTIONAL NUMBERS — replace them)

> **These numbers are made up to show the arithmetic.** They are not
> real prices for any provider. Look up current prices on the provider's
> own pricing page and record the date you checked.

| Activity | Calls | Input tokens per call | Output tokens per call | Price per 1M input (example) | Price per 1M output (example) | Cost (example) |
|----------|-------|-----------------------|------------------------|------------------------------|-------------------------------|----------------|
| Example: evaluation run | 50 | 2,000 | 300 | 1.00 | 4.00 | 50 x 2,000 / 1M x 1.00 + 50 x 300 / 1M x 4.00 = 0.10 + 0.06 = **0.16** |
| Example: demo day | 20 | 2,000 | 300 | 1.00 | 4.00 | **0.064** |

## 2. Your estimate

Prices checked on: [DATE]. Currency: [CURRENCY]. Provider and model: [PROVIDER AND MODEL, SEE ADR].

| Activity | Calls | Input tokens per call | Output tokens per call | Price per 1M input | Price per 1M output | Cost |
|----------|-------|-----------------------|------------------------|--------------------|---------------------|------|
| Development and debugging | [CALLS] | [TOKENS] | [TOKENS] | [PRICE] | [PRICE] | [COST] |
| Evaluation runs | [CALLS] | [TOKENS] | [TOKENS] | [PRICE] | [PRICE] | [COST] |
| Embeddings, if used | [CALLS] | [TOKENS] | n/a | [PRICE] | n/a | [COST] |
| Demo | [CALLS] | [TOKENS] | [TOKENS] | [PRICE] | [PRICE] | [COST] |
| **Total** | | | | | | [TOTAL] |

Budget from the brief: [BUDGET]. Spending limit set on the account: [YES/NO AND AMOUNT].

Prompts for thinking:
- What is the cost of one question, and of the most expensive question?
- How much does the cost change if retrieval returns twice as many chunks?
- Tests use fakes and cost nothing; how many real calls does one evaluation run make?
