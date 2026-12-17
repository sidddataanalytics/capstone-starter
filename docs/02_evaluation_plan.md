# 02 — Evaluation plan

> **What this page is for.** How you will prove the system works, with
> numbers, before you demo it. AS400 analogy: the test plan and the
> expected results you compared against the spool file before sign-off.
> Alteryx analogy: a Test tool that checks the output against what you
> expected.
>
> Language-model output varies from run to run, so "I tried it and it
> looked fine" is not evidence. A fixed question set, scored the same
> way every time, is.

## 1. Test questions

Write the questions *before* you tune the system, so you do not tune to
them. Include easy, hard, and "should refuse" cases.

| ID | Question | Expected answer (short) | Expected source | Type |
|----|----------|-------------------------|-----------------|------|
| Q1 | [QUESTION] | [EXPECTED ANSWER] | [DOCUMENT OR SECTION] | [EASY / HARD / SHOULD REFUSE] |
| Q2 | [QUESTION] | [EXPECTED ANSWER] | [DOCUMENT OR SECTION] | [TYPE] |

Target size of the set: [NUMBER OF QUESTIONS].

## 2. Metrics

Keep the ones the brief needs; delete the rest.

| Metric | Plain meaning | How it is scored |
|--------|---------------|------------------|
| Hit rate | Did retrieval bring back the right source among the top results? | Share of questions where the expected source is in the top [K] results |
| Answer correctness | Is the answer right? | [HUMAN 1-5 SCORE / MATCH AGAINST EXPECTED / LLM-AS-JUDGE] |
| Faithfulness | Is every claim backed by the returned sources? | [SCORING METHOD] |
| Refusal accuracy | Does it decline when it should? | Share of "should refuse" questions declined |
| Latency | How long a reply takes | Median and slowest, in seconds |
| Cost per question | See `04_cost_model.md` | Currency per question |

## 3. Acceptance thresholds

| Metric | Threshold to pass | Source of threshold |
|--------|-------------------|---------------------|
| [METRIC] | [THRESHOLD] | [BRIEF OR OWN JUDGEMENT] |

## 4. How results are recorded

- Each run writes one row per question to [RESULTS FILE, E.G. EVAL/RESULTS.CSV]
  with: run date, commit id, question id, answer, sources, scores.
- Summary numbers for each run go in the table below and the commit is
  linked in `evidence_log.md`.

| Run date | Commit | [METRIC 1] | [METRIC 2] | Pass? | Notes |
|----------|--------|------------|------------|-------|-------|
| [DATE] | [COMMIT] | [VALUE] | [VALUE] | [YES/NO] | [NOTES] |

Prompts for thinking:
- Who scores answer correctness, and how do you stop that person (you) being generous?
- What change would make a metric look better without the system being better?
