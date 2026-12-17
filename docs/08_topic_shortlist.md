# 08 — Topic shortlist

> **What this page is for.** A quick way to choose a capstone topic once
> the official brief arrives. It holds a scoring rubric and five
> candidate ideas.
>
> **These are ideas to test against the brief, not recommendations.**
> They were written before the brief was known. The brief decides what
> is allowed and what is required; nothing on this page is a
> requirement. If an idea does not fit the brief, drop it.
>
> AS400 analogy: a feasibility study you take to the steering committee
> before you raise the change request. Alteryx analogy: running several
> small sample workflows on test data before you build the real one.

## 1. Scoring rubric

Score each candidate from 1 (poor) to 5 (strong) on each criterion.
Then multiply each score by its weight and add up the results. Choose
the weights yourself once you have read the brief; they should add up
to 100%.

| # | Criterion | What a 5 looks like | What a 1 looks like | Weight |
|---|-----------|---------------------|---------------------|--------|
| C1 | Fit to the brief | Covers every mandatory item in the brief directly | Needs stretching to match the brief | [WEIGHT] |
| C2 | Data is public or synthetic | Openly licensed public data, or data you can generate yourself | Needs data you cannot share or whose licence is unclear | [WEIGHT] |
| C3 | Easy to evaluate with test questions | Right answers are clear and can be written down in advance | "Good" is a matter of opinion | [WEIGHT] |
| C4 | Risk and responsible-AI exposure | Low harm if it is wrong; easy to add guardrails and human review | Wrong answers could cause real harm or unfair outcomes | [WEIGHT] |
| C5 | Demo-able in 10 minutes | A clear story with two or three questions and visible results | Needs long setup or explanation before it shows anything | [WEIGHT] |
| C6 | Can reuse earlier work | Most parts come from earlier learning projects | Almost everything must be built from scratch | [WEIGHT] |

Note on C4: a **higher** score means **lower** risk, so that higher is
always better on every row.

### Scoring sheet

One row per candidate. The weighted total is the sum of score times
weight. Leave a row blank if you rule a candidate out early, and say
why in the notes.

| Candidate | C1 | C2 | C3 | C4 | C5 | C6 | Weighted total | Notes |
|-----------|----|----|----|----|----|----|----------------|-------|
| A. Data-policy question answering | | | | | | | | |
| B. Ask the data in plain English | | | | | | | | |
| C. Data-quality triage assistant | | | | | | | | |
| D. Dataset documentation drafter | | | | | | | | |
| E. Data-governance review crew | | | | | | | | |
| [YOUR OWN IDEA] | | | | | | | | |

## 2. Candidate ideas

### Reusable building blocks

The ideas below refer to earlier learning projects by these short names:

| Short name | What it gave you |
|------------|------------------|
| **RAG project** | Chunking, retrieval, evaluation, guardrails, hybrid search and cost tracking |
| **Text-to-SQL agent** | Turns a plain-English question into a database query and runs it |
| **Data-quality agent** | Checks a dataset for problems such as missing or out-of-range values |
| **Planner-workers-aggregator agent** | One agent splits a task, several agents do the parts, one combines the results |
| **Tool server** | Exposes functions that an agent can call, such as a search or a query |

---

### A. Data-policy question answering

**One line.** Answer questions about published data-protection and
data-governance guidance, quoting the paragraph each answer came from.

- **Data needed.** Public documents such as government or regulator
  guidance on data protection, published standards summaries, or
  openly licensed data-management handbooks. Check each document's
  licence allows reuse. Chosen sources: [DOCUMENT SOURCES].
- **Reuse.** RAG project almost entirely: chunking, hybrid search,
  guardrails, evaluation and cost tracking. Tool server optional, to
  expose search as a tool.
- **Main risks.** Users may treat answers as legal advice; documents go
  out of date; the model may blend two sources into a claim neither
  makes. Needs a clear "not legal advice" limit and source citations.
- **How success is measured.** A fixed set of test questions with
  expected source paragraphs. Hit rate of retrieval, answer
  correctness, faithfulness to sources, and refusal accuracy on
  out-of-scope questions. Targets: [TARGETS].

AS400 analogy: like an online help panel that jumps you to the right
page of the manual, but you ask in your own words.

---

### B. Ask the data in plain English

**One line.** A business user asks a question in English; an agent
writes the SQL, runs it on a public dataset and explains the answer and
the query it used.

- **Data needed.** A public, tabular dataset with several related
  tables, such as open government statistics, public transport records
  or an openly licensed sample sales database. Or a synthetic database
  you generate yourself. Chosen dataset: [DATASET].
- **Reuse.** Text-to-SQL agent as the core. Tool server to expose
  "run query" and "describe table". RAG project for retrieving table
  and column descriptions, plus guardrails and cost tracking.
- **Main risks.** Wrong but plausible SQL, such as a wrong join that
  double-counts; queries that change data; very slow queries. Needs
  read-only access, a row limit and showing the SQL to the user.
- **How success is measured.** Test questions with known correct
  result sets. Share of questions where the result matches exactly,
  share of queries that run without error, and refusal of questions
  the data cannot answer. Targets: [TARGETS].

AS400 analogy: Query/400 or SQL on green screen, but the user types the
question and the agent writes the query for them.

---

### C. Data-quality triage assistant

**One line.** An agent profiles a dataset, finds data-quality issues,
explains each in plain language and suggests a likely cause and fix.

- **Data needed.** A public tabular dataset, or a synthetic one into
  which you deliberately plant known errors: missing values, duplicates,
  out-of-range numbers, inconsistent codes. Planted errors give you an
  answer key. Chosen dataset: [DATASET].
- **Reuse.** Data-quality agent as the core. Tool server for profiling
  functions. Optional RAG project to look up a data-quality rulebook or
  data dictionary. Text-to-SQL agent optional for drill-down queries.
- **Main risks.** Flagging false problems or missing real ones; making
  up a cause it cannot know. Suggested fixes should be proposals that a
  person approves, never applied automatically.
- **How success is measured.** On the planted-error dataset: share of
  planted errors found, share of flags that are real errors, and a
  human 1-5 score of explanation quality. Targets: [TARGETS].

Alteryx analogy: the Data Investigation tools, plus someone who writes
up what the results mean and what to do next.

---

### D. Dataset documentation drafter

**One line.** Given a dataset and its schema, draft a data dictionary
and a dataset card: column meanings, units, sensitivity class and known
limits, for a data steward to review.

- **Data needed.** Public datasets that already have good published
  documentation, so you can compare your draft with the real thing. Or
  a synthetic dataset with a hand-written reference dictionary.
  Chosen datasets: [DATASETS].
- **Reuse.** Data-quality agent for profiling columns. RAG project to
  retrieve naming standards or a classification policy, plus
  evaluation and cost tracking. Tool server for "profile column".
- **Main risks.** Confidently wrong column meanings; marking sensitive
  data as non-sensitive. Must be shown as a draft for human review.
- **How success is measured.** Compare drafts with the reference
  documentation: share of columns described correctly, share of
  sensitivity classes correct, and reviewer edit effort on a 1-5 scale.
  Targets: [TARGETS].

AS400 analogy: like the field text in DDS, but written for you and
checked by a person before it goes live.

---

### E. Data-governance review crew

**One line.** For a proposed new dataset or data feed, a planner agent
splits the review into checks: quality, policy, documentation and cost;
worker agents do each; an aggregator writes one review summary.

- **Data needed.** Synthetic "data feed request" forms you write
  yourself, a public or synthetic sample of each feed's data, and
  public policy guidance documents. Number of requests: [NUMBER].
- **Reuse.** Planner-workers-aggregator agent as the frame. Workers
  reuse the data-quality agent, the RAG project for policy look-ups and
  the text-to-SQL agent for checks. Tool server ties them together.
- **Main risks.** The most moving parts of the five ideas, so the
  highest build and demo risk; errors in one worker carry into the
  summary; higher cost per run. Plan a simpler fallback demo.
- **How success is measured.** For each synthetic request, an expected
  verdict and list of issues written in advance. Share of verdicts
  matching, share of expected issues found, cost and time per review.
  Targets: [TARGETS].

AS400 analogy: a batch job stream where one control job submits
several jobs and a final job prints the combined report.

---

### [YOUR OWN IDEA]

Use the same headings: one line, data needed, reuse, main risks, how
success is measured.

## 3. How to decide

1. **Check the brief's mandatory items first.** List them here:
   [MANDATORY ITEMS FROM THE BRIEF]. Rule out any candidate that cannot
   meet all of them, whatever its score. This is a pass or fail gate,
   not a score.
2. **Set the weights** in the rubric, based on what the brief and the
   marking scheme stress.
3. **Score the remaining candidates** in the scoring sheet. Score
   quickly; the point is to compare, not to be precise. If two
   candidates are close, prefer the one that is easier to evaluate
   (C3) and to demo (C5).
4. **Sanity-check the winner.** Can you write five test questions with
   known answers today? Can you name the data source? If not, look
   again at the runner-up.
5. **Record the decision as an ADR.** Copy `docs/adr/template.md` to
   `docs/adr/[NNNN]-choose-capstone-topic.md`. Put the candidates in
   "Options considered", the scoring sheet in "Context", and the reason
   for the choice in "Decision". Then fill in `docs/00_brief.md` for
   the chosen topic.

Decision: [CHOSEN CANDIDATE], recorded in ADR [ADR NUMBER] on [DATE].
