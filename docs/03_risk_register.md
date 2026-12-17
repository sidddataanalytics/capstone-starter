# 03 — Risk register

> **What this page is for.** A list of what could go wrong, how likely
> and how bad it is, and what you are doing about it. You have kept
> RAID logs on projects before; this is the same, applied to an AI
> system.
>
> The rows below are generic starting points. Rate each one for your
> project, rewrite the mitigation in your own words, and delete rows
> that genuinely do not apply (say why in the notes).

Scale: Likelihood and Impact are each Low / Medium / High.

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
|----|------|------------|--------|------------|-------|
| R1 | **Privacy**: personal or confidential data reaches the model, the logs or the repository. | [L/M/H] | [L/M/H] | Public or synthetic data only (see `SECURITY.md`); no real names in test data; [FURTHER MITIGATION] | [OWNER] |
| R2 | **Hallucination**: the model states something false with confidence. | [L/M/H] | [L/M/H] | Return sources with every answer; measure faithfulness in `02_evaluation_plan.md`; allow "I don't know"; [FURTHER MITIGATION] | [OWNER] |
| R3 | **Prompt injection**: text in a document or question tells the model to ignore its instructions. | [L/M/H] | [L/M/H] | Treat retrieved text as data, not instructions; limit what tools an agent may call; include attack cases in the test set; [FURTHER MITIGATION] | [OWNER] |
| R4 | **Licensing of source documents**: the documents may not be used, stored or redistributed this way. | [L/M/H] | [L/M/H] | Record each source and its licence in `05_responsible_ai.md`; prefer openly licensed sources; [FURTHER MITIGATION] | [OWNER] |
| R5 | **Cost overrun**: usage or token counts exceed the budget. | [L/M/H] | [L/M/H] | Estimate in `04_cost_model.md`; set a spending limit on the account; cap MAX_TOKENS; use fakes in tests; [FURTHER MITIGATION] | [OWNER] |
| R6 | **Vendor lock-in**: the design depends on one provider's model or service. | [L/M/H] | [L/M/H] | Keep provider calls behind one module; record the choice in an ADR with alternatives; [FURTHER MITIGATION] | [OWNER] |
| R7 | [PROJECT-SPECIFIC RISK] | [L/M/H] | [L/M/H] | [MITIGATION] | [OWNER] |

Prompts for thinking:
- Which risk would end the demo if it happened live?
- Which mitigation have you actually tested, and which is only a hope?
